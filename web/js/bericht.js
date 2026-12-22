/**
 * bericht.js -- Rechte Tafel: das Rechenergebnis.
 *
 * Drei Sichten auf dieselbe Lösung:
 *   Zusammenfassung  je Bauteil ein Panel mit seinen Karten, wie der Kern
 *                    sie legt: Angaben, Bewehrung, die Tabelle der Urteile
 *                    und Erfüllungsgrade, Kennzahlen …; das Auge je Zeile
 *                    zeigt genau diesen Nachweis
 *   Diagramme        oben eine Leiste mit einer Vorschau je Diagramm,
 *                    darunter das gewählte gross
 *   Herleitung       die Mitschrift des Rechenkerns, je Abschnitt ein Panel;
 *                    jede Formel führt zu ihrer Seite in der Dokumentation
 *
 * Gebaut aus denselben Panels und Karten wie die Eingaben (`panel`, `karte`
 * in bausteine.js): graue Fläche, weisse Karten mit blauer Kante, ein Klick
 * auf den Kopf klappt zu (Benutzer, 2026-10-16).
 *
 * Sämtliche Zahlen und Formeln stammen unverändert aus der Lösung. Die
 * Oberfläche formatiert nichts nach -- sonst stünde am Bildschirm etwas
 * anderes als im Bericht.
 */

import { bildDer, karte, panel, titelDer, unfertigHinweis } from './bausteine.js';
import { el, ersetzen, leerzustand, svgEl } from './dom.js';
import { setzen } from './mathe.js';
import { formelnLeiste, werkzeugleiste } from './kopierleiste.js';
import { adresse, seiteVorhanden } from './notizbuch.js';
import { kurveZeichnen } from './diagramm.js';
import { appVon } from './apps.js';
import { ARTEN } from './arten.js';
import { projektuebersicht } from './projektstand.js';
import { aufzaehlen, t } from './sprache.js';
import {
  aendern, eintragVon, gebundeneIn, inSandbox, namensraum, zeigen, zustand,
} from './zustand.js';

// ===========================================================================
// Bausteine
// ===========================================================================

function gleichungBlock(block) {
  // Ein Block kann mehrere Werte tragen (siehe `gruppenBilden`).
  const ids = block.wert_ids || (block.wert_id ? [block.wert_id] : []);
  const latex = block.latex;

  const huelle = el('div.gleichung', {
    dataset: { wertId: ids.join(' ') },
  }, [
    (block.titel || block.referenz)
      ? el('div.gleichung-kopf', {}, [
        block.titel ? el('span.gleichung-titel', { text: block.titel }) : null,
        block.referenz ? el('span.gleichung-ref', { text: block.referenz }) : null,
      ])
      : null,
    el('div.gleichung-mathe'),
    werkzeugleiste(block),
  ]);
  // Zur Seite der Formel im Notizbuch: Theorie, Normstelle, Grössen.
  if (block.formelseite && seiteVorhanden(block.formelseite)) {
    huelle.querySelector('.gleichung-werkzeug').prepend(el('a.knopf.knopf-zart', {
      href: adresse(block.formelseite), text: t('Formel'),
      title: t('In der Formelsammlung: {seite}', { seite: block.formelseite }),
    }));
  }

  setzen(latex, huelle.querySelector('.gleichung-mathe'));
  return huelle;
}

/**
 * Setzt eine Tabellenzelle: Text als Text, nur eine Formel mit KaTeX.
 *
 * Welche Art eine Zelle hat, sagt der Kern (`{text}` oder `{mathe}`). Früher
 * war jede Zelle LaTeX, und reiner Text musste per regulärem Ausdruck aus
 * `\text{…}` zurückgelesen werden.
 */
function zelleSetzen(zelle, knoten) {
  if (zelle.mathe !== undefined) setzen(zelle.mathe, knoten, { displayMode: false });
  else knoten.textContent = zelle.text;
  return knoten;
}

/**
 * Wie eine Spalte ausgerichtet ist -- so, wie der Kern es angibt, in der
 * Schreibweise von LaTeX (``L`` ist links und darf umbrechen). Ohne Angabe
 * bleibt es beim Stil: Zahlen rechts, die erste Spalte links.
 */
function spaltenausrichtung(ausrichtung, i) {
  return { l: 'left', L: 'left', c: 'center', r: 'right' }[(ausrichtung || '')[i]] || '';
}

function tabellenBlock(block) {
  // Eine Spalte rechts trägt Werte: «1.60 m» oder «37 kg» bricht nicht um.
  // Umbrechen darf, was der Kern dafür vorsieht, Text links (Plan vom 2026-11-27).
  const zelle = (inhalt, art, i) => {
    const ausrichtung = spaltenausrichtung(block.ausrichtung, i);
    return zelleSetzen(inhalt, el(art, {
      style: { textAlign: ausrichtung, whiteSpace: ausrichtung === 'right' ? 'nowrap' : '' },
    }));
  };
  return el('div.tabelle-block', {}, [
    block.titel
      ? el('div.gleichung-kopf', {}, [
        el('span.gleichung-titel', { text: block.titel }),
      ])
      : null,
    el('div.tabelle-huelle', {}, [
      el('table.gitter', {}, [
        el('thead', {}, [
          el('tr', {}, block.kopf.map((inhalt, i) => zelle(inhalt, 'th', i))),
        ]),
        el('tbody', {}, block.zeilen.map((zeile) => el('tr', {},
          zeile.map((inhalt, i) => zelle(inhalt, 'td', i))))),
      ]),
    ]),
    block.latex ? werkzeugleiste(block) : null,
  ]);
}

/**
 * Legt aufeinanderfolgende Blöcke derselben Gruppe zu **einem** Block zusammen.
 *
 * Vier Zeilen `h = 300 mm`, `b = 1000 mm`, … untereinander sind kein Nachweis,
 * sondern eine Liste. Der zusammengelegte Block ist eine gewöhnliche Gleichung
 * wie jede andere -- gleiche Gestalt, gleiche Kopierknöpfe. Ein eigenes
 * Aussehen wäre ein zweites Konzept für dieselbe Sache gewesen.
 *
 * Zusammengelegt wird erst **hier**, nicht im Kern. Das ist der Punkt: bei
 * einer Rückverfolgung läuft nur, was gebraucht wird, also entstehen dort auch
 * nur die Blöcke der gebrauchten Werte. Der zusammengelegte Block enthält
 * damit von selbst genau sie -- und `wert_ids` hält fest, welche.
 */
function gruppenBilden(bloecke) {
  const heraus = [];
  for (const block of bloecke) {
    const letzte = heraus[heraus.length - 1];
    if (block.art !== 'gleichung' || !block.gruppe) {
      heraus.push(block);
    } else if (letzte?.gruppe === block.gruppe) {
      letzte.latex += ` \\qquad ${block.latex}`;
      // Im Markdown-Bericht stehen die Angaben einzeln; zusammengelegt wird
      // nur hier. Der MD-Knopf liefert darum die Blöcke, wie sie dort stehen.
      letzte.markdown += `\n\n${block.markdown}`;
      letzte.wert_ids.push(block.wert_id);
    } else {
      heraus.push({
        art: 'gleichung',
        gruppe: block.gruppe,
        titel: block.gruppe,
        referenz: block.referenz,
        latex: block.latex,
        markdown: block.markdown,
        wert_ids: [block.wert_id],
      });
    }
  }
  return heraus;
}

function bloeckeZeichnen(rohbloecke) {
  const knoten = [];
  for (const block of gruppenBilden(rohbloecke)) {
    if (block.art === 'titel') {
      knoten.push(titelZeichnen(block));
    } else if (block.art === 'text') {
      knoten.push(el('p.b-text', { text: block.text }));
    } else if (block.art === 'gleichung') {
      knoten.push(gleichungBlock(block));
    } else if (block.art === 'tabelle') {
      knoten.push(tabellenBlock(block));
    } else if (block.art === 'hinweis') {
      knoten.push(el(`div.hinweis.hinweis-${block.hinweisart}`, {}, [
        el('b', { text: `${t('{wort}:', { wort: block.beschriftung })} ` }),
        block.text,
      ]));
    }
  }
  return knoten;
}

/**
 * Eine Überschrift innerhalb eines Abschnitts der Mitschrift.
 *
 * Ein Titel mit Namensraum -- ein neuer Bestandteil, ein Baustoff, eine
 * Platte -- steht hier nie: er ist der Kopf seines Panels (`abschnitte`).
 * Die Ebene sagt nur noch die Tiefe *innerhalb* eines Abschnitts.
 */
function titelZeichnen(block) {
  return el(`div.b-untertitel${block.ebene >= 3 ? '.ist-tief' : ''}`,
    { text: block.text });
}

/**
 * Was zum Rechnen fehlt. Auf einer Seite alles -- was dort fehlt, kann auch
 * in einem Baustoff ausserhalb liegen --, in «Gesamt» ohne die Sandboxen.
 */
function luecken(loesung, raum) {
  return (loesung.fehlende || []).filter((f) => raum || imRaum(raum, f.id));
}

function lueckenPanel(fehlende) {
  if (!fehlende.length) return null;
  return panel({ schluessel: 'bericht/fehlende', titel: t('Fehlende Eingaben') }, [karte(null, [
    el('p.b-text', { text: t('Es fehlen:') }),
    ...fehlende.map((f) => el('div.luecke', {}, [
      el('div', {}, [
        el('b', { text: f.beschreibung }),
        f.einheit ? ` [${f.einheit}]` : '',
      ]),
      el('div', {}, [el('code', { text: f.id })]),
      f.pfad?.length
        ? el('div.pfad', { text: t('benötigt für: {pfad}', { pfad: f.pfad.join(' → ') }) })
        : null,
    ])),
  ])]);
}

/**
 * Die Panels der rechten Tafel, untereinander wie die der mittleren und so
 * breit wie `--berichtbreite` (Stilblatt). `klasse` trägt in den Diagrammen,
 * wie viele nebeneinander stehen.
 */
function stapel(inhalt, klasse = '') {
  return el('div.berichtstapel', { class: klasse }, inhalt);
}

// ===========================================================================
// Sichten
// ===========================================================================

/**
 * Schneidet die Mitschrift auf einen Namensraum zu.
 *
 * Die Blöcke liegen flach hintereinander; ein Abschnitt reicht von seinem Titel
 * bis zum nächsten. Welcher Titel einen eröffnet und zu welchem Bestandteil er
 * gehört, sagt der Kern selbst mit `raum` -- ein Vergleich über Anzeigetexte
 * bräche, sobald jemand eine Überschrift umformuliert, und zwar stumm.
 * In «Gesamt» (`raum` null) alles bis auf die Abschnitte der Sandboxen.
 */
function nurAbschnitt(bloecke, raum) {
  const gewaehlt = [];
  let drin = !raum;
  for (const block of bloecke) {
    if (block.art === 'titel' && block.raum) drin = imRaum(raum, block.raum);
    if (drin) gewaehlt.push(block);
  }
  return gewaehlt;
}

/**
 * Die Herleitung -- ganz, oder nur der eine Nachweis, den das Auge in der
 * Zusammenfassung gewählt hat (`zustand.verfolgung`). Der zeigt alles, was er
 * braucht, auch die Baustoffe ausserhalb der gewählten Platte; darum gilt
 * dann kein Seitenfilter -- auch keiner gegen die Sandbox: verfolgen lässt
 * sich ein Nachweis von ihr, wenn sie gewählt ist.
 */
function herleitung(gesamt) {
  const verfolgung = zustand.verfolgung;
  // Gewählt, aber noch nicht (neu) gerechnet -- siehe `verfolgen` in app.js --
  // oder gescheitert: dann mit dem Grund.
  if (verfolgung?.fehler) {
    return stapel([verfolgungskopf(verfolgung), el('div.hinweis.hinweis-warnung', {}, [
      el('b', { text: `${t('Nicht gerechnet:')} ` }), verfolgung.fehler])]);
  }
  if (verfolgung && !verfolgung.loesung) return leerzustand(t('rechnet …'), verfolgung.name);
  const loesung = verfolgung?.loesung || gesamt;
  if (!loesung.protokoll?.length) {
    return leerzustand(t('Noch nichts gerechnet.'), t('Oben rechts der blaue Knopf «Rechnen».'));
  }
  const leer = !verfolgung && ohneAuswahl();
  if (leer) return leer;
  const raum = eingrenzung();
  const bloecke = verfolgung ? loesung.protokoll : nurAbschnitt(loesung.protokoll, raum);
  if (!bloecke.length) {
    return leerzustand(t('Nichts gerechnet für diesen Bestandteil.'));
  }

  return stapel([
    verfolgung ? verfolgungskopf(verfolgung, loesung.reihenfolge.length) : null,
    ...warnungenDer(loesung, raum, verfolgung).map((w) => el('div.hinweis.hinweis-warnung', {}, [
      el('b', { text: `${t('Warnung:')} ` }), w.text,
    ])),
    verfolgung ? kurzform(loesung.kurzform) : null,
    ...abschnitte(bloecke).map((a) => panel({
      schluessel: `bericht/herleitung/${a.raum || 'Herleitung'}`, titel: a.titel,
    }, kapitelkarten(a.bloecke))),
    lueckenPanel(verfolgung ? loesung.fehlende : luecken(loesung, raum)),
  ]);
}

/**
 * Über dem verfolgten Nachweis: sein Name, wie viele Schritte er braucht --
 * ohne Zahl, wo er nicht gerechnet ist -- und der Weg zur ganzen Herleitung.
 */
function verfolgungskopf(verfolgung, schritte) {
  return el('div.hinweis.hinweis-annahme.verfolgung', {}, [
    el('b', { text: verfolgung.name }),
    schritte === undefined ? null
      : el('span', { text: ` · ${t('{n} Rechenschritte', { n: schritte })}` }),
    el('button.knopf.knopf-klein', {
      text: t('ganze Herleitung'),
      on: { click: () => aendern({ verfolgung: null }) },
    }),
  ]);
}

/**
 * Die Warnungen über der Herleitung, eingegrenzt wie sie: die des gewählten
 * Eintrags, unter «Gesamt» alle ausser denen der Sandboxen -- beim
 * verfolgten Nachweis die seines Eintrags.
 */
function warnungenDer(loesung, raum, verfolgung) {
  return (loesung.warnungen || []).filter((w) => (verfolgung
    ? imRaum(w.raum, verfolgung.ziel) : imRaum(raum, w.raum)));
}

/**
 * Die Kurzform des verfolgten Nachweises: seine Formeln in zwei, drei
 * Zeilen, eingesetzt, wo es kurz bleibt -- so, wie der Kern sie aus der
 * Herleitung darunter baut (opencivil/core/kurzform.py). Rechts im Kopf die
 * Knöpfe für alle zusammen, zum Einfügen in einen Bericht. Ohne Kurzform --
 * der Nachweis lässt sich nicht kürzer schreiben -- nichts.
 */
function kurzform(bloecke) {
  if (!bloecke?.length) return null;
  return panel({ schluessel: 'bericht/kurzform', titel: t('Kurzform'), zusatz: formelnLeiste(bloecke) },
    [karte(null, bloecke.map(gleichungBlock))]);
}

/**
 * Ein Abschnitt der Mitschrift in Karten: je Kapitel -- ein Titel der Ebene
 * 2, etwa «Querkraft – x-Richtung» -- eine Karte mit ihm im Kopf, wie die
 * Kapitel der Eingaben. Was vor dem ersten steht, die Angaben des
 * Bestandteils, bekommt eine Karte ohne Kopf.
 */
function kapitelkarten(bloecke) {
  const kapitel = [];
  for (const block of bloecke) {
    if (block.art === 'titel' && block.ebene <= 2) {
      kapitel.push({ titel: block.text, bloecke: [] });
    } else {
      if (!kapitel.length) kapitel.push({ titel: null, bloecke: [] });
      kapitel.at(-1).bloecke.push(block);
    }
  }
  return kapitel.map((k) => karte(k.titel, bloeckeZeichnen(k.bloecke)));
}

/**
 * Die Mitschrift in Abschnitte geteilt: je Bestandteil einer -- ein Baustoff,
 * eine Platte --, eröffnet von einem Titel mit Namensraum. Der Titel wird
 * zum Kopf des Panels; was vor dem ersten steht, bildet einen Abschnitt
 * «Herleitung».
 */
function abschnitte(bloecke) {
  const heraus = [];
  for (const block of bloecke) {
    if (block.art === 'titel' && block.raum) {
      heraus.push({ titel: block.text, raum: block.raum, bloecke: [] });
    } else {
      if (!heraus.length) heraus.push({ titel: t('Herleitung'), raum: null, bloecke: [] });
      heraus.at(-1).bloecke.push(block);
    }
  }
  return heraus;
}

/**
 * Die Bauteile der Lösung im Raum `raum`, in der Reihenfolge der `arten` und
 * des Projekts: gerechnete mit ihrem `eintrag` aus der Zuordnung, und die,
 * denen noch etwas fehlt, mit `unfertig` (Name und Grund). Die stehen an
 * ihrer Stelle und sagen, was (Benutzer, 2026-11-19) -- bis dahin fehlten
 * sie in Zusammenfassung und Diagrammen einfach.
 */
function bauteileDer(loesung, raum, arten = ARTEN) {
  // Hinter den eigenen, was ein Fundament an die Art bindet: es steht im Bericht wie sie.
  const eintraege = (a) => [...(zustand.projekt[a.liste] || []), ...gebundeneIn(a.liste)];
  return arten.flatMap((a) => eintraege(a).map(({ kennung }) => ({
    art: a, kennung,
    eintrag: loesung.zuordnung?.[a.liste]?.[kennung],
    unfertig: loesung.unfertige?.[a.liste]?.[kennung],
  })))
    .filter(({ eintrag, unfertig }) => eintrag || unfertig)
    .filter(({ art, kennung }) => imRaum(raum, namensraum(art.art, kennung)));
}

/** Ein Bauteil, dem noch etwas fehlt, in Zusammenfassung und Diagrammen: nur was. */
const unfertigKarten = (unfertig) => [karte(null, [unfertigHinweis(unfertig)])];

/**
 * Die Zusammenfassung: je Bauteil seine Karten, in der Reihenfolge von ARTEN
 * und des Projekts -- wie im Bericht.
 *
 * Welche Bauteile erscheinen, steuert der Schalter *Gesamt / Aktuelle Seite*.
 * Ist ein Material gewählt und "Aktuelle Seite" aktiv, bleibt sie leer -- ein
 * Baustoff hat keine Nachweise, und ein willkürlich herausgegriffenes Bauteil
 * zu zeigen wäre irreführend.
 *
 * Unter «Gesamt» steht zuoberst die Übersicht des Projekts. Ist links nichts
 * gewählt, wie beim Start, steht sie allein da -- bis 2026-12-21 stand dann
 * jedes Bauteil da, neben dem Schalter auf «Aktuelle Seite».
 */
function zusammenfassung(loesung, verfolgen) {
  const raum = eingrenzung();
  const uebersicht = raum ? null : projektuebersicht(loesung.stand);
  if (uebersicht && zustand.umfang === 'seite') {
    return stapel([uebersicht, lueckenPanel(luecken(loesung, raum))]);
  }
  // Die mit Nachweisen zuerst, die ohne danach -- ein Balkensystem führt
  // keine, aber seine Grenzwerte und Lagerkräfte gehören in die Übersicht.
  const bauteile = bauteileDer(loesung, raum, [
    ...ARTEN.filter((a) => a.nachweise), ...ARTEN.filter((a) => !a.nachweise)]);

  if (raum && !bauteile.length) {
    const arten = aufzaehlen(ARTEN.map((a) => a.einzahl), 'oder');
    return leerzustand(t('Kein Bauteil gewählt.'),
      t('Links {arten} wählen oder oben «Gesamt».', { arten }));
  }
  if (!bauteile.length) {
    return stapel([leerzustand(t('Kein Bauteil vorhanden.'),
      t('Die Sandboxen stehen nicht unter «Gesamt», nur unter «Aktuelle Seite».')),
    lueckenPanel(luecken(loesung, raum))]);
  }

  // Je Bauteil ein Panel, wie in den Eingaben: darin seine Karten, wie der
  // Kern sie legt -- dieselben wie im Bericht. Eine Art ohne Nachweise
  // zeigt ihre Übersicht davor; Karten des Kerns hat sie nur, wo sie
  // Kennzahlen hat, wie der Erddruck seine Bemessungswerte.
  const karten = loesung.zusammenfassungen || {};
  return stapel([
    uebersicht,
    ...bauteile.map(({ art, kennung, eintrag, unfertig }) => panel({
      schluessel: `bericht/zusammenfassung/${kennung}`,
      titel: t('Zusammenfassung – {name}', { name: (eintrag || unfertig).name }),
    }, unfertig ? unfertigKarten(unfertig) : [
      ...(art.nachweise ? [] : appVon(art.art).uebersicht(kennung)),
      ...(karten[kennung] || []).map((k) => karteZeichnen(k, verfolgen, kennung)),
    ])),
    lueckenPanel(luecken(loesung, raum)),
  ]);
}

/**
 * Eine Karte der Zusammenfassung, wie der Kern sie legt
 * (opencivil/bericht/zusammenfassung.py, `karten`): ihre Gleichung oder
 * Tabelle, deren Titel im Kopf der Karte steht, darunter ihre Sätze. Zeilen,
 * LaTeX und Markdown kommen fertig; sie hier ein zweites Mal
 * zusammenzustellen hiesse, dieselbe Tabelle zweimal zu pflegen -- einmal
 * fürs Auge, einmal für den Kopierknopf. Bis 2026-12-11 legte die Seite die
 * Karten selbst, aus fünf Teilen der Antwort.
 */
function karteZeichnen(k, verfolgen, kennung) {
  const bloecke = k.bloecke.map((b) => {
    if (b.art === 'gleichung') return gleichungBlock({ ...b, titel: '' });
    return k.augen.length ? augenblock(b, k, verfolgen, kennung) : tabellenBlock({ ...b, titel: '' });
  });
  return karte(k.titel, [...bloecke, ...k.saetze.map(satzZeichnen).filter(Boolean)], {
    // Eine Gleichung über der Tabelle steht links, wie eine Zeile Text.
    klasse: k.bloecke.some((b) => b.art === 'gleichung') ? 'ist-links' : '',
  });
}

/**
 * Je Art eines Satzes unter einer Karte (`Satzart` im Kern), wie er
 * dasteht. Ein nicht erfüllter Nachweis fehlt: seine Zeile ist rot und trägt
 * die Begründung im Tooltip -- auf Papier gibt es beides nicht, darum sagt
 * der Kern ihn dort als Satz. Ein ausgeschalteter, der nicht aufgeht, steht
 * leise da, denn geführt wird er ja nicht.
 */
const SAETZE = {
  hinweis: (text) => el('p.hinweis', { text }),
  warnung: (text) => el('p.hinweis.hinweis-falsch', { text }),
  verfehlt: () => null,
  still: (text) => el('p.stiller-hinweis', { text }),
  leer: (text) => el('div.leer', { text }),
};

function satzZeichnen({ text, art }) {
  if (!(art in SAETZE)) throw new Error(`bericht.js: unbekannte Art eines Satzes «${art}».`);
  return SAETZE[art](text);
}

/**
 * Eine Tabelle mit einem Auge je Zeile und den Kopierknöpfen darunter: die
 * Nachweise eines Bauteils, seine Kennzahlen, sein Schubfluss.
 */
function augenblock(tabelle, k, verfolgen, kennung) {
  return el('div.tabelle-block', {}, [
    el('div.tabelle-huelle', {}, [augentabelle(tabelle, k, verfolgen, kennung)]),
    werkzeugleiste(tabelle),
  ]);
}

/**
 * Die Tabelle einer Karte mit Augen: keine Zelle mit mehr als zwei Zeilen.
 *
 * Widerstand und Einwirkung stehen übereinander in einer Zelle -- welche
 * Spalten das sind, sagt der Kern (`stapel_spalten`); der Bericht und der
 * Kopierknopf behalten beide Spalten. Texte werden an der ausgewogensten
 * Wortgrenze in zwei Zeilen geteilt, und keine Zeile bricht weiter um. Die
 * Tabelle ist darum nie schmaler als dieser Inhalt; ist die Tafel schmaler,
 * rollt die Hülle.
 *
 * Zuletzt je Zeile ein Auge (`augen`, eines je Zeile): genau dieser
 * Nachweis oder dieser Wert in der Herleitung. Nur eine Zeile mit Urteil
 * bekommt die Farbe ihres Stands, grau, wenn er sich nicht führen liess;
 * eine Kennzahl hat keinen.
 *
 * Gehört ein Nachweis einem anderen Eintrag als dem der Karte (`kennung`)
 * -- beim Fundament Grundbruch, Gleiten und Setzung, beim gebundenen
 * Grundbruch das Kippen des Fundaments --, führt ↗ neben dem Auge zu ihm.
 */
function augentabelle(tabelle, k, verfolgen, kennung) {
  const [oben, unten] = k.stapel_spalten;
  const zelle = (inhalte, art, i) => {
    // Links oder rechts sagt der Kern -- dieselbe Ausrichtung, die auch das
    // LaTeX bekommt.
    const rechts = spaltenausrichtung(tabelle.ausrichtung, i) !== 'left';
    // Welche Spalte der Erfüllungsgrad ist, sagt der Kern. Sie trägt das
    // Urteil allein.
    const istGrad = art === 'td' && i === k.grad_spalte;
    const knoten = el(art, {
      class: [rechts ? 'zahl' : 'links', istGrad ? 'grad' : ''].filter(Boolean).join(' '),
    });
    knoten.append(...inhalte.flatMap(zeilenVon).map((z) => zelleSetzen(z, el('span.zeile'))));
    return knoten;
  };
  const reihe = (zellen, art) => zellen.flatMap((inhalt, i) => {
    if (i === unten) return [];
    return [zelle(i === oben ? [inhalt, zellen[unten]] : [inhalt], art, i)];
  });

  const sprung = (a) => {
    const andere = String(a.ziel).split('.')[1];
    const ziel = andere !== kennung ? eintragVon(andere) : null;
    return ziel ? el('button.auge.sprung', {
      type: 'button', text: '↗', title: t('Zu «{name}»', { name: ziel.name }),
      on: { click: () => zeigen(andere) },
    }) : null;
  };
  const auge = (a) => {
    // Ein Urteil zeigt genau seinen Nachweis, eine Kennzahl die Herleitung ihres Werts.
    const titel = a.stand ? t('Spezifischen Nachweis zeigen') : t('Herleitung dieses Werts zeigen');
    return el('td.auge-zelle', {}, [el('button.auge', {
      title: titel,
      'aria-label': t('{wort}: {wert}', { wort: titel, wert: a.bezeichnung }),
      class: zustand.verfolgung?.ziel === a.ziel ? 'ist-an' : '',
      on: { click: () => verfolgen(a.ziel, a.bezeichnung) },
    }, [augenbild()]), sprung(a)]);
  };

  return el('table.augen-tabelle', {}, [
    el('thead', {}, [el('tr', {}, [...reihe(tabelle.kopf, 'th'), el('th')])]),
    el('tbody', {}, tabelle.zeilen.map((zellen, n) => {
      const a = k.augen[n];
      return el('tr', {
        // Die Farbe nach dem Stand des Urteils -- eine Zeile ohne Urteil hat keinen.
        class: a.stand ? `ist-${a.stand}` : '',
        title: a.erklaerung,
      }, [...reihe(zellen, 'td'), a.ziel ? auge(a) : el('td')]);
    })),
  ]);
}

/** Ein Auge als Strichzeichnung -- in der Schriftfarbe, also auch dunkel lesbar. */
function augenbild() {
  const bild = svgEl('svg', {
    viewBox: '0 0 24 24', width: 16, height: 16, 'aria-hidden': 'true',
    fill: 'none', stroke: 'currentColor', 'stroke-width': 1.8,
    'stroke-linecap': 'round', 'stroke-linejoin': 'round',
  });
  bild.append(
    svgEl('path', { d: 'M1.5 12S5.5 5 12 5s10.5 7 10.5 7-4 7-10.5 7S1.5 12 1.5 12z' }),
    svgEl('circle', { cx: 12, cy: 12, r: 3 }),
  );
  return bild;
}

/**
 * Eine Zelle als Zeilen: Formeln bleiben ganz, Text wird an der
 * ausgewogensten Wortgrenze geteilt -- aber nur, wenn das die Spalte
 * spürbar schmaler macht. «Tragsicherheit 1» bleibt beisammen,
 * «Biegung und Normalkraft» wird «Biegung und / Normalkraft».
 */
function zeilenVon(zelle) {
  if (zelle.mathe !== undefined) return [zelle];
  const woerter = zelle.text.split(' ');
  let beste = null;
  for (let i = 1; i < woerter.length; i += 1) {
    const zeilen = [woerter.slice(0, i).join(' '), woerter.slice(i).join(' ')];
    const breite = Math.max(...zeilen.map((z) => z.length));
    if (!beste || breite < beste.breite) beste = { breite, zeilen };
  }
  if (!beste || beste.breite > 0.75 * zelle.text.length) return [zelle];
  return beste.zeilen.map((text) => ({ text }));
}

/**
 * Was der Reiter «Diagramme» zeigt, in Gruppen: die Werkstoffgesetze und je
 * Bauteil seine Karten -- eingegrenzt wie die anderen Sichten. Welche Karten
 * ein Bauteil hat, sagt die Zeile seiner Art (`karten`, apps.js).
 */
function diagrammgruppen(loesung) {
  const raum = eingrenzung();
  const gruppen = [];
  const gesetzkarten = Object.entries(loesung.werkstoffgesetze || {})
    .filter(([kennung, gesetz]) => imRaum(raum, `${gesetz.art}.${kennung}`))
    .map(([, gesetz]) => {
      const bild = kurveZeichnen(gesetz, {
        zeigeZweite: zustand.zeigeZweite,
        beiUmschalten: (an) => aendern({ zeigeZweite: an }),
      });
      return karte(`${gesetz.titel} – ${gesetz.name}`, [
        gesetz.referenz ? el('p.karte-hinweis', { text: gesetz.referenz }) : null, bild,
        gesetz.hinweis ? el('p.karte-hinweis', { text: gesetz.hinweis }) : null,
      ], { bild });
    });
  if (gesetzkarten.length) {
    gruppen.push({ schluessel: 'werkstoffe', name: t('Werkstoffe'), titel: t('Werkstoffgesetze'),
      karten: gesetzkarten });
  }
  for (const { art, kennung, eintrag, unfertig } of bauteileDer(loesung, raum)) {
    const { name } = eintrag || unfertig;
    // Manche Bauteile zeigt der Kern, auch wenn sie nicht rechnen: eine
    // Verbindung, deren Abstände zu klein sind (opencivil/web/zeichendaten.py).
    const nurSatz = unfertig && !loesung.zeichendaten?.[kennung];
    gruppen.push({ schluessel: kennung, name, titel: t('Diagramme – {name}', { name }),
      karten: nurSatz ? unfertigKarten(unfertig) : appVon(art.art).karten(kennung, eintrag, loesung) });
  }
  return gruppen;
}

/**
 * Die Diagramme, je eines gross (Benutzer, 2026-10-16). Zuoberst eine Leiste,
 * die quer rollt, mit einer kleinen Vorschau je Diagramm -- ein Knopf; der
 * gewählte steht darunter in voller Breite.
 *
 * Ein Diagramm ist jede Karte, deren Bild gezeichnet ist (`bildDer`). Die
 * übrigen Karten eines Bauteils -- die Wahl des Falls, ein Hinweis, ein
 * Bild, das an seiner Stelle sagt, warum es fehlt -- stehen über dem
 * Diagramm, das gross gezeigt wird, wenn es zu diesem Bauteil gehört. Hat
 * ein Bauteil (noch) kein Bild, bekommt es einen Knopf ohne Vorschau, der
 * seine Hinweise zeigt. Gemerkt wird die Wahl als Gruppe und Titel; fehlt dieser Titel,
 * gilt dieselbe Stelle in der Gruppe, sonst das erste Diagramm.
 */
function diagrammSicht(loesung) {
  const eintraege = [];
  for (const gruppe of diagrammgruppen(loesung)) {
    const bilder = gruppe.karten.filter((k) => bildDer(k));
    if (!bilder.length) {
      eintraege.push({ gruppe, karte: null, titel: t('ohne Bild'), index: 0,
        schluessel: `${gruppe.schluessel}|` });
      continue;
    }
    const gesehen = {};
    bilder.forEach((k, index) => {
      const titel = titelDer(k);
      const n = gesehen[titel] = (gesehen[titel] || 0) + 1;
      eintraege.push({ gruppe, karte: k, titel, index,
        schluessel: `${gruppe.schluessel}|${titel}|${n}` });
    });
  }
  if (!eintraege.length) return leerzustand(t('Noch nichts zu zeichnen.'));

  const wahl = zustand.diagrammWahl;
  const gewaehlt = eintraege.find((e) => e.schluessel === wahl?.schluessel)
    || eintraege.find((e) => e.gruppe.schluessel === wahl?.gruppe && e.index === wahl?.index)
    || eintraege[0];
  const mitGruppe = new Set(eintraege.map((e) => e.gruppe.schluessel)).size > 1;
  const { gruppe } = gewaehlt;
  return stapel([
    vorschauleiste(eintraege, gewaehlt, mitGruppe),
    panel({ schluessel: `bericht/diagramm/${gruppe.schluessel}`, titel: gruppe.titel }, [
      ...gruppe.karten.filter((k) => !bildDer(k)),
      gewaehlt.karte,
    ].filter(Boolean)),
  ], 'ist-diagramm');
}

/** Wie weit die Leiste gerollt war -- sie wird bei jedem Zeichnen neu gebaut. */
let leistenstand = 0;

function vorschauleiste(eintraege, gewaehlt, mitGruppe) {
  const leiste = el('div.vorschauleiste', {
    role: 'tablist', 'aria-label': t('Diagramme'),
    on: { scroll: (ev) => { leistenstand = ev.target.scrollLeft; } },
  }, eintraege.map((e) => vorschauknopf(e, e === gewaehlt, mitGruppe)));
  // Erst wenn sie im Dokument steht, hat sie eine Breite: dann den alten
  // Stand wiederherstellen und den gewählten Knopf ins Bild holen.
  requestAnimationFrame(() => {
    leiste.scrollLeft = leistenstand;
    const aktiv = leiste.querySelector('.ist-gewaehlt');
    if (aktiv) {
      const links = aktiv.getBoundingClientRect().left - leiste.getBoundingClientRect().left
        + leiste.scrollLeft;
      if (links < leiste.scrollLeft) leiste.scrollLeft = links;
      else if (links + aktiv.offsetWidth > leiste.scrollLeft + leiste.clientWidth) {
        leiste.scrollLeft = links + aktiv.offsetWidth - leiste.clientWidth;
      }
    }
  });
  return leiste;
}

/** Ein Knopf der Leiste: die Vorschau -- eine verkleinerte Kopie des Bildes -- und der Titel. */
function vorschauknopf(e, aktiv, mitGruppe) {
  const bild = e.karte ? bildDer(e.karte).cloneNode(true) : null;
  if (bild) {
    bild.removeAttribute('width');
    bild.removeAttribute('height');
    bild.removeAttribute('style');
    bild.setAttribute('aria-hidden', 'true');
  }
  const name = e.titel || e.gruppe.name;
  return el('button.vorschau', {
    type: 'button', role: 'tab', 'aria-selected': String(aktiv),
    class: aktiv ? 'ist-gewaehlt' : '',
    title: mitGruppe ? `${e.gruppe.name} – ${name}` : name,
    on: {
      click: () => aendern({
        diagrammWahl: { schluessel: e.schluessel, gruppe: e.gruppe.schluessel, index: e.index },
      }),
    },
  }, [
    el('span.vorschau-bild', {}, [bild || el('span.vorschau-leer', { text: '…' })]),
    mitGruppe ? el('span.vorschau-gruppe', { text: e.gruppe.name }) : null,
    el('span.vorschau-titel', { text: name }),
  ]);
}

/**
 * Der Namensraum des links gewählten Bestandteils -- `beton.b1`,
 * `querschnitt.q1`, `querschnittsanalyse.a1`. Null, wenn nichts gewählt ist.
 * Bauteile heissen im Rechenwerk wie ihre Art in der Auswahl (ARTEN).
 */
function raumDerAuswahl() {
  const wahl = zustand.auswahl;
  if (!wahl) return null;
  if (wahl.art === 'material') {
    const m = eintragVon(wahl.kennung);
    return m ? namensraum(m.art, m.kennung) : null;
  }
  return namensraum(wahl.art, wahl.kennung);
}

/**
 * Auf welchen Namensraum die Ansicht eingegrenzt ist -- null heisst: alles.
 *
 * Die eine Stelle, an der «Gesamt / Aktuelle Seite» gelesen wird. Vorher stand
 * dieselbe Frage fünfmal da, jede Sicht mit einem anderen Schlüssel: einmal
 * über den Abschnittstitel, einmal über die Querschnittskennung, zweimal über
 * `auswahl.art` und einmal über den Namensraum. Ein sechster Bestandteil hätte
 * fünf Stellen gebraucht.
 */
function eingrenzung() {
  return zustand.umfang === 'seite' ? raumDerAuswahl() : null;
}

/** «Aktuelle Seite», aber links nichts gewählt: der Hinweis dazu, sonst null. */
function ohneAuswahl() {
  return zustand.umfang === 'seite' && !raumDerAuswahl()
    ? leerzustand(t('Nichts ausgewählt.'), t('Links Bestandteil wählen oder oben «Gesamt».'))
    : null;
}

/**
 * Gehört etwas mit diesem Namensraum in die Ansicht? In «Gesamt» alles ausser
 * den Sandboxen: sie sind zum Ausprobieren da und stehen auch nicht im
 * Bericht.
 */
function imRaum(raum, id) {
  if (!raum) return !inSandbox(id);
  return id === raum || id.startsWith(`${raum}.`);
}

// ===========================================================================

export function berichtZeichnen(behaelter, { verfolgen }) {
  const loesung = zustand.loesung;
  const sichten = {
    nachweise: () => zusammenfassung(loesung, verfolgen),
    diagramm: () => diagrammSicht(loesung),
    herleitung: () => herleitung(loesung),
  };
  const sicht = sichten[zustand.reiter] || sichten.nachweise;
  // Liess sich die letzte Eingabe nicht rechnen, steht es über allem: was
  // darunter steht, gehört zur Eingabe davor.
  const fehler = zustand.rechenfehler
    ? el('div.hinweis.hinweis-warnung', {}, [
      el('b', { text: `${t('Nicht gerechnet:')} ` }), zustand.rechenfehler,
      loesung ? ` ${t('Darunter steht das Ergebnis zur Eingabe davor.')}` : '',
    ])
    : null;
  if (!loesung) {
    // Ein anderes Projekt zeigt nicht die Zahlen des vorigen (`projektSetzen`).
    return ersetzen(behaelter, fehler, zustand.rechnetGerade ? leerzustand(t('rechnet …'))
      : leerzustand(t('Noch nichts gerechnet.'), t('Oben rechts der blaue Knopf «Rechnen».')));
  }
  return ersetzen(behaelter, fehler, sicht());
}
