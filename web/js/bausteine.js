/**
 * bausteine.js -- kleine Bedienteile, die mehr als eine Tafel braucht.
 *
 * Hier steht, was Editor und Nachweistafel gemeinsam benutzen: die
 * Feldzeile, der Ja/Nein-Schalter, die Richtungswahl. Sie lagen vorher in
 * `editor.js`, und als die Nachweise ein eigenes Modul bekamen, hätten die
 * beiden sich gegenseitig importieren müssen. Ein drittes Modul, das keines
 * von beiden kennt, ist der Ausweg -- und der richtige Ort für Teile, die
 * ohnehin niemandem im Besonderen gehören.
 */

import { api } from './api.js';
import { beispieleZeigen } from './beispiele.js';
import {
  auswahl, el, melden, undListe, zahlfeld,
} from './dom.js';
import { span } from './mathe.js';
import { sinnbild } from './sinnbilder.js';
import {
  feldangabe, istSandbox, katalog, materialien, panelUmschalten, vormerken, zustand,
} from './zustand.js';

/**
 * Mehrere zugleich (Benutzer, 2026-10-24): was die gewählten gemeinsam
 * haben, steht da -- unterscheiden sie sich, steht «Var», und was man dann
 * wählt oder tippt, gilt für alle. Bis 2026-11-19 in cad_app.js; hier, weil
 * auch die Materialliste es braucht, die nicht nur Zeichenfenster haben.
 */
export const VAR = '*var*';

/** Der gemeinsame Wert der gewählten -- oder VAR. */
export function gemeinsam(werte) {
  return werte.every((w) => w === werte[0]) ? werte[0] : VAR;
}

/** Die Stellungen eines Schalters oder einer Liste -- bei VAR mit «Var» vorneweg. */
export function mitVar(werte, gewaehlt) {
  return gewaehlt === VAR ? [{
    wert: VAR, beschriftung: 'Var', titel: 'Die gewählten unterscheiden sich – was man wählt, gilt für alle',
  }, ...werte] : werte;
}

/**
 * Die Wahl eines Materials des Projekts -- eine Liste, weil ihre Zahl mit
 * dem Projekt wächst. Was es nicht (mehr) gibt, steht als «– Beton wählen
 * –» da, eine leere Liste als «– noch kein Beton im Projekt –», mehrere
 * verschiedene als «Var». `zusatz` sind Stellungen, die kein Material sind
 * («Aussparung»). Bis 2026-11-19 stand diese Liste fünfmal da, jede mit
 * einem anderen Teil davon: der Pfahl zeigte bei einem gelöschten Beton
 * still den ersten, die Decke bei zwei verschiedenen «– Beton wählen –».
 *
 * `art` ist eine Art oder eine Liste von Arten, wie das Feld sie nimmt --
 * eine Fläche Beton, Baustahl oder Holz (Benutzer, 2026-11-25): dann steht
 * jedes Material unter seiner Art.
 */
export function materialliste({
  art, gewaehlt, setzen, titel = '', zusatz = [],
}) {
  const arten = [].concat(art);
  const namen = arten.map((a) => katalog('materialarten', a, 'titel'));
  const stoffe = arten.flatMap((a, i) => materialien(a).map((m) => ({
    wert: m.kennung, beschriftung: m.name || m.sorte, gruppe: arten.length > 1 ? namen[i] : '',
  })));
  const werte = [...stoffe, ...zusatz];
  const name = arten.length > 1 ? 'Material' : namen[0];
  const fehlt = stoffe.length ? `– ${name} wählen –` : `– noch ${keines(arten)} im Projekt –`;
  return auswahl({
    werte: gewaehlt === VAR || werte.some((x) => x.wert === gewaehlt) ? mitVar(werte, gewaehlt)
      : [{ wert: gewaehlt, beschriftung: fehlt }, ...werte],
    gewaehlt,
    titel,
    beiAenderung: setzen,
  });
}

/**
 * Was fehlt, im Nominativ: «keine Flüssigkeit», «kein Beton, Baustahl oder
 * Holz», bei verschiedenen Geschlechtern je mit dem eigenen Wort: «kein Beton
 * oder keine Flüssigkeit». Dieselbe Regel wie `keines` im Kern
 * (opencivil/material/arten.py), mit dem Wort der Art aus dem Katalog.
 */
function keines(arten) {
  const wort = (a) => katalog('materialarten', a, 'kein_wort');
  const woerter = new Set(arten.map(wort));
  return woerter.size === 1
    ? `${wort(arten[0])} ${undListe(arten.map((a) => katalog('materialarten', a, 'titel')), 'oder')}`
    : undListe(arten.map((a) => katalog('materialarten', a, 'kein')), 'oder');
}

/**
 * Die Wahl eines Bauteils des Projekts, auf das ein anderes zeigt -- eine
 * Platte oder Querschnittsanalyse für den Querschnitt eines Stabs, eine
 * Analyse für eine Wand: eine Liste, weil ihre Zahl mit dem Projekt wächst.
 * Eine Sandbox nur in der Sandbox (`inSandbox`): sie beginnt nach jedem
 * Laden der Seite neu, und ein anderes Bauteil rechnete dann still mit
 * anderem. Steht sie doch da -- in der Kopie einer Sandbox --, zeigt die
 * Liste sie, und der Kern sagt, was zu tun ist. Ohne eines im Projekt sagt
 * es schon die erste Zeile; eines, das es nicht mehr gibt, steht als «–
 * gelöscht, neu wählen –» da, wie in der Decke.
 */
export function bauteilliste({
  alle, gewaehlt, setzen, titel = '', inSandbox = false,
}) {
  const liste = alle.filter((x) => !istSandbox(x.kennung) || inSandbox || x.kennung === gewaehlt);
  const leer = liste.length ? '– wählen –'
    : alle.length ? '– nur die Sandbox: erst kopieren (⧉) –' : '– noch keine im Projekt –';
  const werte = [{ wert: '', beschriftung: leer },
    ...liste.map((x) => ({ wert: x.kennung, beschriftung: x.name }))];
  return auswahl({
    werte: !gewaehlt || alle.some((x) => x.kennung === gewaehlt) ? werte
      : [{ wert: gewaehlt, beschriftung: '– gelöscht, neu wählen –' }, ...werte],
    gewaehlt,
    titel,
    beiAenderung: setzen,
  });
}

/**
 * Das Feld für den Namen eines Eintrags -- eines Bauteils, eines Lastfalls,
 * einer Schicht, eines Materials. Leer nimmt es nicht an: es sagt es und
 * behält den bisherigen (Benutzer, 2026-11-19: die Bedienung erklärt sich
 * selbst). Bis dahin galt ein leerer Name: bei den meisten Bauteilen hielt
 * er das ganze Projekt an, ein Lastfall ohne Namen liess sein Diagramm
 * ewig «wird gerechnet» sagen.
 *
 * Was getippt ist, gilt, wie getippt. `pruefen` sagt, was ein Name sonst
 * nicht sein darf, und gibt den Grund zurück -- leer heisst: er darf; auch
 * als Versprechen, wenn erst der Kern es weiss (ein Fallname, `fallzeile`).
 * Gleiche Namen von Bauteilen meldet der Kern beim Eintrag, der sie hat.
 */
export function namensfeld({
  wert, setzen, titel, klasse = '', gesperrt = false, pruefen = () => '',
}) {
  return el(`input${klasse}`, {
    type: 'text', value: wert ?? '', title: titel, disabled: gesperrt,
    on: { change: (e) => nameUebernehmen(e.target, wert ?? '', { pruefen, setzen }) },
  });
}

/**
 * Die Bezeichnung eines Eintrags einer App: `aendern` ändert ihn, `hilfe`
 * steht daneben. Bei der Sandbox gesperrt (`sandboxName`).
 */
export function bezeichnung(eintrag, aendern, hilfe) {
  return feld('Bezeichnung', namensfeld({
    wert: eintrag.name, setzen: (name) => aendern((x) => { x.name = name; }), ...sandboxName(eintrag),
  }), hilfe);
}

/**
 * Die Beschreibung eines Eintrags: freier Text, der in keine Rechnung
 * eingeht. `zeilen` hoch; `stil` für die Stelle, an der sie steht.
 */
export function beschreibung(eintrag, aendern, { zeilen = 2, stil = {} } = {}) {
  return el('div.beschreibung', { style: stil }, [
    el('label', { text: 'Beschreibung' }),
    el('textarea', {
      rows: zeilen, value: eintrag.beschreibung || '',
      on: { change: (e) => aendern((x) => { x.beschreibung = e.target.value; }) },
    }),
  ]);
}

/**
 * Was der Kachel fehlt, wenn ein Eintrag ein Material einer der Arten `art`
 * wählen muss: «kein Beton», «keine Flüssigkeit», solange es das gewählte im
 * Projekt nicht gibt -- sonst nichts. Dieselbe Frage wie die Materialliste,
 * wenn sie «– Beton wählen –» zeigt.
 */
export function fehlendesMaterial(art, gewaehlt) {
  return materialien(art).some((m) => m.kennung === gewaehlt) ? '' : keines([].concat(art));
}

/**
 * Die Wahl des Materials im Feld `name` eines Eintrags der Klasse `klasse`,
 * als Zeile mit der Beschriftung `text`, und was der Kachel fehlt -- oder
 * null, wo das Material nicht wirkt. Welche Arten das Feld nimmt und wann
 * es wirkt, sagt der Kern (`materialfeld` in opencivil/projekt/materialfelder.py);
 * bis 2026-12-11 nannte jede Maske die Art selbst, und Böschung, Grundbruch
 * und Pfahl entschieden selbst, wann sie die Wahl zeigen.
 */
export function materialwahl(klasse, eintrag, name, { text, titel = text, setzen }) {
  const { stoffe, wirkt } = feldangabe(klasse, name);
  if (wirkt && !wirkt.some((fall) => Object.entries(fall)
    .every(([weg, werte]) => werte.includes(stellung(eintrag, weg))))) return null;
  return {
    zeile: feld(text, materialliste({ art: stoffe, gewaehlt: eintrag[name], titel, setzen }), ''),
    fehlt: fehlendesMaterial(stoffe, eintrag[name]),
  };
}

/**
 * Der Wert auf dem Weg `weg` eines Eintrags («hang/grundwasser») -- eine
 * Liste als ja, sobald sie Einträge hat; wie `stellung` im Kern.
 */
function stellung(eintrag, weg) {
  const wert = weg.split('/').reduce((ziel, schritt) => ziel?.[schritt], eintrag);
  return Array.isArray(wert) ? wert.length > 0 : wert;
}

/**
 * Was das Namensfeld der Sandbox anders macht: es ist gesperrt, und sein
 * Titel sagt warum -- sie heisst immer so (Benutzer, 2026-11-20), und eine
 * Kopie bekommt einen eigenen Namen.
 */
export function sandboxName(eintrag) {
  return istSandbox(eintrag.kennung)
    ? { gesperrt: true, titel: 'Die Sandbox heisst immer so – eine Kopie (⧉) bekommt einen eigenen Namen' }
    : {};
}

/**
 * Über den Eingaben der Sandbox: wozu sie da ist, und rechts ein Knopf, der
 * ein Beispiel ihrer App in sie lädt (Benutzer, 2026-12-03) -- `app` sagt
 * welcher: ihre Liste im Projekt, ihr Titel und ihr Zeichen.
 */
export function sandboxHinweis(eintrag, app) {
  return istSandbox(eintrag.kennung)
    ? el('div.hinweis.hinweis-sandbox', {}, [
      el('span', {}, [
        el('b', { text: 'Sandbox: ' }),
        'zum Ausprobieren. Sie steht nicht im Bericht und beginnt nach jedem Laden der Seite neu – '
          + 'was bleiben soll, kopieren (⧉).',
      ]),
      el('button.knopf', {
        type: 'button',
        text: 'Beispiel laden …',
        title: 'Ein Beispiel in die Sandbox laden – zu jedem steht, was es zeigt',
        on: { click: () => beispieleZeigen(app) },
      }),
    ])
    : null;
}

/**
 * Was ein Namensfeld tut, wenn ein Name getippt ist: ihn mit `setzen`
 * übernehmen, wenn er darf -- sonst sagen, warum nicht, und `bisher` wieder
 * hinschreiben. Auch für ein Feld, das bleibt, statt neu gezeichnet zu
 * werden: den Namen des Projekts (index.html).
 */
export async function nameUebernehmen(feld, bisher, { pruefen = () => '', setzen }) {
  const name = feld.value;
  const grund = name.trim() ? (await pruefen(name)) || (await geprueftTun(() => setzen(name)))
    : 'Ein Name kann nicht leer sein';
  if (!grund) return;
  melden(`${grund}: «${bisher}» bleibt.`, true);
  feld.value = bisher;
}

/**
 * Ein Panel der Eingaben: Kopf mit Titel, darunter der Inhalt.
 *
 * Ein Klick auf den Kopf klappt es zu oder auf -- nur nicht auf einen Knopf
 * darin, der hat seine eigene Aufgabe. `schluessel` sagt, unter welchem
 * Namen das gemerkt wird, «App/Titel», etwa `platte/Bewehrung`. `zusatz`
 * steht rechts im Kopf: ein kurzer Hinweis oder ein Knopf.
 *
 * Die Breite bestimmt nicht das Panel, sondern der Stapel, in dem es steht
 * (`.panelstapel` im Stilblatt). Nur ein Panel mit `breit` -- das der
 * Zeichnung -- wächst mit dem Fenster.
 */
export function panel({
  schluessel, titel, zusatz, breit = false,
}, inhalt) {
  const knopf = el('button.panel-knopf', {
    type: 'button',
    'aria-expanded': String(!zustand.zugeklappt.has(schluessel)),
  }, [el('span.pfeil', { text: '▼' }), titel]);
  const gruppe = el('div.feldgruppe', {
    class: [zustand.zugeklappt.has(schluessel) ? 'ist-zu' : '', breit ? 'ist-breit' : ''].join(' '),
  }, [
    el('h3', {
      on: {
        click: (e) => {
          const anderes = e.target.closest('button, input, select, a');
          if (anderes && anderes !== knopf) return;
          const zu = panelUmschalten(schluessel);
          gruppe.classList.toggle('ist-zu', zu);
          knopf.setAttribute('aria-expanded', String(!zu));
        },
      },
    }, [
      knopf,
      typeof zusatz === 'string' ? el('span', { text: zusatz }) : zusatz,
    ]),
    ...inhalt,
  ]);
  return gruppe;
}

/**
 * Eine Karte in einem Panel: weiss, gerahmt, mit der blauen Kante links,
 * darüber klein ihr Titel -- wie die Kapitel der Eingaben. Die rechte Tafel
 * baut ihre Panels aus denselben Karten wie die mittlere (Benutzer,
 * 2026-10-16). Ohne `titel` keine Kopfzeile: eine Karte allein im Panel
 * hätte sonst denselben Titel zweimal. `zusatz` steht rechts im Kopf.
 *
 * `bild` sagt, wo eine Karte ihr Diagramm zeigt: das SVG selbst oder was an
 * seiner Stelle steht -- eine Hülle darum oder ein Leerzustand, der sagt,
 * warum es (noch) keines gibt. Der Bericht liest es mit `bildDer`.
 */
export function karte(titel, inhalt, { zusatz = null, klasse = '', bild = null } = {}) {
  const k = el('div.unterkapitel', { class: klasse }, [
    titel ? el('div.unterkapitel-kopf', {}, [el('span', { text: titel }), zusatz]) : null,
    ...inhalt,
  ]);
  KARTEN.set(k, { titel: titel || '', bild });
  return k;
}

/** Titel und Bild jeder Karte, wie `karte` sie bekam -- gehen mit der Karte. */
const KARTEN = new WeakMap();

/** Der Titel einer Karte aus `karte` -- leer, wenn sie keinen hat. */
export function titelDer(k) {
  return KARTEN.get(k).titel;
}

/**
 * Das Diagramm einer Karte: das SVG, das sie als `bild` nennt, oder das
 * erste in dem, was sie nennt. `null`, wenn sie keines nennt oder dort noch
 * keines steht -- dann ist sie ein Hinweis, kein Diagramm. Bis 2026-11-20
 * galt jede Karte mit irgendeinem SVG als Diagramm, und das erste wurde die
 * Vorschau: auch ein Schalter mit Sinnbild im Kopf der Karte.
 */
export function bildDer(k) {
  const bild = KARTEN.get(k)?.bild;
  if (!bild) return null;
  return bild.localName === 'svg' ? bild : bild.querySelector('svg');
}

/**
 * Was einem Bauteil noch fehlt, an seiner Stelle: über seinem Editor und in
 * der Zusammenfassung. `unfertig` ist sein Eintrag in `loesung.unfertige`
 * (Name, Grund und ob er falsch ist) oder nichts -- dann auch kein Hinweis.
 * Ein unfertiger Zustand ist kein Fehler des Projekts (Benutzer, 2026-11-19):
 * er sagt, was fehlt, und der Rest rechnet weiter. Darum steht er grau wie
 * jede Meldung, der nur etwas fehlt; bis 2026-11-21 stand er gelb wie eine
 * Warnung. Widerspricht sich der Eintrag (`falsch`) -- ein Stahl, wo ein
 * Beton hingehört, eine Platte dünner, als ihre Bewehrung braucht --, steht
 * er wie jede Meldung von etwas Falschem (`meldungshinweise`).
 */
export function unfertigHinweis(unfertig) {
  return unfertig
    ? el(unfertig.falsch ? 'div.hinweis.hinweis-warnung' : 'div.hinweis', {},
      [el('b', { text: 'Nichts zu rechnen: ' }), `${unfertig.grund}.`])
    : null;
}

/** Die Meldungen des Kerns (`{text, fehler}`) als Hinweise auf einer Karte: rot, was falsch ist, sonst grau. */
export function meldungshinweise(meldungen) {
  return (meldungen || []).map((m) => el('p', {
    class: m.fehler ? 'hinweis hinweis-warnung' : 'hinweis', text: m.text,
  }));
}

/**
 * Eine Zeile Beschriftung – Eingabe – Einheit.
 *
 * `beschriftung` ist entweder Klartext oder eine Liste von Knoten. Letzteres
 * für Symbole, die tiefgestellte Teile haben: `D_max` als blosser Text gelesen
 * hiesse, den Index zu unterschlagen.
 */
export function feld(beschriftung, eingabe, einheit, titel) {
  const istText = typeof beschriftung === 'string';
  return el('div.feld', {}, [
    istText
      ? el('label', { text: beschriftung, title: titel || beschriftung })
      : el('label', { title: titel || '' }, beschriftung),
    eingabe,
    // Statt einer Einheit darf hier ein Element stehen -- etwa ein «?». Im
    // Label hätte es keinen Platz: das schneidet ab, was übersteht, und mit
    // ihm die Blase der Erklärung.
    einheit instanceof Node
      ? el('span.einheit', {}, [einheit])
      : el('span.einheit', { text: einheit || '' }),
  ]);
}

/**
 * Die Zeilen einer Maske aus den Vorgaben des Kerns (`katalog.vorgaben`,
 * opencivil/core/vorgaben.py), eine nach der anderen -- für einen Eintrag,
 * der schon seine Karte hat, etwa eine Schicht des Pfahls: je Feld eine
 * Zeile, die kurze Beschriftung mit dem Zeichen, darüber im Titel die
 * Beschreibung, der Hinweis und die Normstelle. Welche Felder eine Gruppe
 * hat, richtet sich nach den Wahlen des Eintrags, die sie nennt. `klasse`
 * ist der Name der Klasse im Katalog, `aendern(veraenderer)` schreibt.
 *
 * Die Gruppen sagen hier nur, wohin `dazu` Teile der Maske setzt, vor oder
 * hinter ihre Felder: `{ Festigkeit: { vor: [...], nach: [...] } }`. Einen
 * Titel, den es nicht gibt, meldet es, statt die Teile still zu verlieren.
 */
export function eingabezeilen(klasse, eintrag, aendern, { dazu = {} } = {}) {
  const gruppen = katalog('vorgaben', klasse);
  for (const titel of Object.keys(dazu)) {
    if (!gruppen.some((g) => g.titel === titel)) throw keineGruppe(klasse, titel);
  }
  return gruppen.flatMap((g) => {
    const { vor = [], nach = [] } = dazu[g.titel] || {};
    return [...vor, ...gruppenzeilen(klasse, eintrag, g, aendern, null), ...nach];
  }).filter(Boolean);
}

/**
 * Die Gruppen der Vorgaben einzeln, für eine Maske, die sie auf ihre
 * Kacheln verteilt (`gruppenkapitel` in kapitel.js): `zeilen(titel)` gibt
 * die Zeilen einer Gruppe, `werte(titel, felder)` die Werte der Felder
 * `felder` daraus für ihre Kachel, `vollstaendig()` meldet jede Gruppe,
 * nach der die Maske nicht fragte -- eine neue Gruppe des Kerns fehlte
 * sonst still. `gelesen`, wo es eine solche Menge gibt, lässt nur die
 * Felder stehen, die der Nachweis liest.
 */
export function eingabegruppen(klasse, eintrag, aendern, { gelesen = null } = {}) {
  const gruppen = new Map(katalog('vorgaben', klasse).map((g) => [g.titel, g]));
  const gefragt = new Set();
  const gruppe = (titel) => {
    if (!gruppen.has(titel)) throw keineGruppe(klasse, titel);
    gefragt.add(titel);
    return gruppen.get(titel);
  };
  return {
    zeilen: (titel) => gruppenzeilen(klasse, eintrag, gruppe(titel), aendern, gelesen),
    /**
     * Je Feld aus `felder`, das gilt und gelesen wird, sein Zeichen, der
     * Wert, der gilt (`vorgabewert`), und die Einheit des Kerns -- in der
     * Folge der Gruppe.
     */
    werte: (titel, felder) => felderDer(gruppe(titel), eintrag)
      .filter((f) => felder.includes(f.feld) && (!gelesen || gelesen.has(f.feld)))
      .map((f) => ({
        zeichen: f.zeichen, wert: vorgabewert(f, eintrag), einheit: feldangabe(klasse, f.feld).einheit || '',
      })),
    vollstaendig() {
      const fehlt = [...gruppen.keys()].filter((titel) => !gefragt.has(titel));
      if (fehlt.length) {
        throw new Error(`Die Maske von «${klasse}» zeigt die Vorgaben «${fehlt.join('», «')}» nirgends.`);
      }
    },
  };
}

function keineGruppe(klasse, titel) {
  return new Error(`Unter den Vorgaben von «${klasse}» gibt es keine Gruppe «${titel}».`);
}

/** Die Zeilen einer Gruppe für einen Eintrag -- mit `gelesen` nur, was der Nachweis liest. */
function gruppenzeilen(klasse, eintrag, g, aendern, gelesen) {
  return felderDer(g, eintrag).filter((f) => !gelesen || gelesen.has(f.feld))
    .map((f) => vorgabezeile(klasse, eintrag, f, aendern));
}

/**
 * Die Felder einer Gruppe der Vorgaben für einen Eintrag -- nach den Wahlen,
 * die sie nennt. Eine Stellung, die die Wahl nicht kennt, kann nur aus einer
 * Datei kommen; die Prüfung des Kerns meldet sie am Ort, und die Gruppe
 * bleibt leer, bis der Schalter eine Stellung hat.
 */
function felderDer(g, eintrag) {
  return g.felder[g.nach.map((n) => eintrag[n]).join('|')] || [];
}

/**
 * Alle Felder der Vorgaben eines Eintrags, über die Gruppen hinweg -- für
 * eine Maske ohne Karten, etwa eine Zeile je Schicht. Mit `gruppe` nur die
 * Felder dieser Gruppe: ein Geschoss hat seine Lasten unter «Geschosse» und
 * sein η_EI unter «Kern».
 */
export function vorgabefelder(klasse, eintrag, gruppe = null) {
  return katalog('vorgaben', klasse).filter((g) => gruppe === null || g.titel === gruppe)
    .flatMap((g) => felderDer(g, eintrag));
}

/** Der Titel über einem Feld der Vorgaben: Beschreibung und Hinweis, dahinter die Normstelle. */
export function vorgabetitel(f) {
  return [f.beschreibung, f.hinweis].filter(Boolean).join(' – ') + (f.referenz ? ` (${f.referenz})` : '');
}

/**
 * Der Titel einer Spalte von Fällen der Klasse `klasse`: was sie ist, in der
 * Einheit ihres Feldes, und wie sie gemeint ist -- «Druckkraft in kN –
 * negativ».
 */
export function spaltentitel(klasse, s) {
  return vorgabetitel({ ...s, beschreibung: `${s.beschreibung} in ${feldangabe(klasse, s.feld).einheit}` });
}

/**
 * Die Zahl eines Feldes der Vorgaben, die gilt: die des Eintrags -- oder,
 * legen die Wahlen sie fest (`fest`, opencivil/core/vorgaben.py), ihre
 * Grenze, etwa η_a aus der Grundlage eines Pfahls.
 */
function vorgabewert(f, eintrag) {
  return f.fest ? f.bis : eintrag[f.feld];
}

/**
 * Tut `tat`, wenn der Kern nimmt, was sie an den Einträgen ändert -- sonst
 * der Satz, warum nicht, und sie unterbleibt. Gefragt wird je Eintrag, den
 * sie ändert (`vormerken` in zustand.js; `eintrag_pruefen` im Dienst), mit
 * denselben Regeln wie vor dem Rechnen: eine Zahl ausserhalb ihres
 * Bereichs, α_min über α_max, eine Platte, die Überdeckung und Stäbe nicht
 * fasst, ein Fall, dessen Name in seiner Liste schon steht. Jedes Zahlen-
 * und Namensfeld fragt so (`eingabenPruefen` in dom.js).
 *
 * Antwortet der Kern nicht, gilt die Änderung: vor dem Rechnen prüft er
 * ohnehin. Ist inzwischen ein anderes Projekt da, unterbleibt sie still --
 * das Feld, das sie wollte, gibt es nicht mehr.
 */
export async function geprueftTun(tat) {
  const aenderungen = vormerken(tat);
  if (!aenderungen) return '';
  const projekt = zustand.projekt;
  const gruende = await Promise.all(aenderungen
    .filter(({ alt, neu }) => JSON.stringify(alt) !== JSON.stringify(neu))
    .map(({ liste, alt, neu }) => api.eintragPruefen(liste, alt, neu).then((a) => a.grund, () => '')));
  const grund = gruende.find(Boolean);
  if (grund) return grund;
  if (zustand.projekt === projekt) tat();
  return '';
}

/**
 * Ein Feld der Vorgaben als Zeile: die Beschriftung mit dem Zeichen, Einheit
 * und Grenzen aus dem Katalog (`katalog.felder[klasse]`) -- in welcher
 * Einheit der Kern eine Zahl meint, steht an ihrem Feld im Kern und nur dort.
 * Begrenzen die Wahlen die Zahl enger (`bis`), gehen die Pfeile nur bis
 * dahin, und eine grössere weist der Kern mit seiner Regel ab; legen sie sie
 * fest, steht sie grau da.
 */
function vorgabezeile(klasse, eintrag, f, aendern) {
  const angabe = feldangabe(klasse, f.feld);
  const titel = vorgabetitel(f);
  return feld([`${f.beschriftung} `, span(f.zeichen)], zahlfeld({
    wert: vorgabewert(f, eintrag), schritt: f.schritt, titel, readonly: f.fest, angabe, max: f.bis,
    beiAenderung: (v) => aendern((x) => { x[f.feld] = v; }),
  }), angabe.einheit || '', titel);
}

/**
 * Ein Schalter mit zwei Stellungen: ein einziger Knopf, die gewählte Hälfte
 * farbig. Ein Klick irgendwo darauf schaltet um, nicht nur einer auf die
 * andere Hälfte (Benutzer, 2026-10-16). `stellungen` sind zwei
 * `[wert, text, klasse]`; `klasse` trägt die Farbe der Hälfte. `aus`:
 * es gibt noch nichts zu wählen, `titel` sagt warum.
 */
export function zweiSchalter({ stellungen, gewaehlt, setzen, titel, klasse = '', aus = false }) {
  const [[a], [b]] = stellungen;
  return el(`button.schalter${klasse}`, {
    type: 'button', title: titel, disabled: aus,
    on: { click: () => setzen(gewaehlt === a ? b : a) },
  }, stellungen.map(([wert, text, k]) => el('span.schalter-halb', {
    text, class: `${k || ''} ${wert === gewaehlt ? 'ist-an' : ''}`,
  })));
}

/**
 * Ein Schalter mit mehreren Stellungen -- ein Klick wählt seine. Er steht,
 * wo sonst eine Auswahlliste stünde: Auswahllisten gibt es nur für die Wahl
 * eines Materials (Benutzer, 2026-10-23). `werte` sind `{wert, beschriftung,
 * titel?, zeichen?, bild?}`; `zeichen` ist ein Sinnbild vor der Beschriftung
 * -- eine Wahl mit Bild, wo Wörter nicht reichen (Benutzer, 2026-11-19);
 * bei den Stellungen des Katalogs nennt es der Kern (`stellungen(…, bild=…)`).
 * `bild` ist ein fertiges an seiner Stelle -- etwa der Umriss einer Reihe von
 * Stahlprofilen (profilwahl.js). `titel` sagt, was der ganze Schalter wählt.
 */
export function wahlSchalter({ werte, gewaehlt, setzen, titel = '', klasse = '' }) {
  return el(`span.schalter${klasse}`, { title: titel }, werte.map((w) => el('button.schalter-halb', {
    type: 'button', title: w.titel || w.beschriftung,
    class: w.wert === gewaehlt ? 'ist-an' : '',
    on: { click: () => { if (w.wert !== gewaehlt) setzen(w.wert); } },
  }, [w.bild || (w.zeichen ? sinnbild(w.zeichen) : null), w.beschriftung])));
}

/**
 * Wie der Boden trägt, drainiert oder undrainiert -- derselbe Schalter im
 * Pfahl, im Grundbruch und in der Böschung (Benutzer, 2026-11-19). Die
 * Stellungen und was sie heissen, kommen aus dem Kern (`katalog.verhalten`);
 * für mehrere Schichten mit verschiedenem Verhalten mit «Var».
 */
export function verhaltenSchalter(gewaehlt, setzen) {
  return wahlSchalter({
    werte: mitVar(katalog('verhalten'), gewaehlt), gewaehlt, setzen,
    titel: 'Drainiert mit wirksamen Spannungen, undrainiert mit totalen',
  });
}

/**
 * Eine Gruppe einer Liste, die auf- und zuklappt -- zu Beginn zu (Benutzer,
 * 2026-10-24). `offen` merkt sich die Titel der aufgeklappten; das ist
 * Ansichtssache, nicht Teil des Projekts. `klasse` gibt die Namen: die
 * Gruppe, ihr `-titel` und ihre `-zeilen`.
 */
export function klappgruppe(titel, zeilen, offen, klasse) {
  const gruppe = el(`details.${klasse}`, {}, [
    el(`summary.${klasse}-titel`, { text: `${titel} (${zeilen.length})` }),
    el(`div.${klasse}-zeilen`, {}, zeilen),
  ]);
  gruppe.open = offen.has(titel);
  gruppe.addEventListener('toggle', () => { if (gruppe.open) offen.add(titel); else offen.delete(titel); });
  return gruppe;
}

/**
 * Ein Schalter mit vielen oder langen Stellungen unter seiner Beschriftung
 * -- neben ihr fände er keinen Platz, und seine Stellungen brechen um --,
 * ebenso eine Liste mit langer Beschriftung, etwa die Querschnittsanalyse
 * einer Wand. Ein «div», kein «label»: ein Klick auf den Text löste sonst
 * die erste Stellung aus. Die Beschriftung ist Text oder, wie bei `feld`,
 * eine Liste mit einem Zeichen darin: `[span('\\eta_a')]`.
 */
export function wahlBlock(beschriftung, wahl) {
  const titel = typeof beschriftung === 'string'
    ? el('span.wahlblock-titel', { text: beschriftung })
    : el('span.wahlblock-titel', {}, beschriftung);
  return el('div.wahlblock', {}, [titel, wahl]);
}

/**
 * Zweistellungs-Schalter ja/nein -- grüner Haken, rotes Kreuz.
 *
 * Beide Hälften gleich breit und die Zeichen mittig: ✓ und ✗ sind verschieden
 * breit, und bei symmetrischem Innenabstand wurde der Schalter dadurch schief.
 */
export function hakenSchalter(an, setzen, was = 'Nachweis') {
  // Ein oder aus: «wird geführt» passte zum Nachweis, nicht zu «Bügel
  // mitsuchen» oder «Längszugkraft» (bis 2026-11-19).
  return zweiSchalter({
    stellungen: [[true, '✓', 'ist-ja'], [false, '✗', 'ist-nein']],
    gewaehlt: !!an, setzen, klasse: '.schalter-haken',
    titel: `${was}: ${an ? 'ein – Klicken schaltet aus' : 'aus – Klicken schaltet ein'}`,
  });
}

/**
 * Ein Fragezeichen, das seine Erklärung zeigt -- beim Darüberfahren oder auf
 * Tipp.
 *
 * Die Erklärungen standen vorher offen neben den Kapitelüberschriften --
 * «x / d ≤ 0.35 bei M_Ed = 0» und ähnliches. Richtig, aber laut: wer die
 * Maske bedient, liest sie beim ersten Mal und danach nie wieder, und
 * breiter machen sie die Tafel jedes Mal.
 *
 * Ein Knopf und kein `span`: auf dem Telefon gibt es kein Darüberfahren, und
 * ohne Klick wäre die Erklärung dort gar nicht zu bekommen. Das `title`-
 * Attribut ist weg -- es zeigte dieselbe Erklärung ein zweites Mal, als
 * Systemblase über der eigenen.
 *
 * `zeilen` sind Stichwortzeilen `[[schluessel, text], …]`, `formel` die
 * Bedingung in einer Zeile.
 */
export function erklaerung(zeilen, formel = '') {
  const blase = el('span.erklaerung-blase', {}, [
    el('span.erklaerung-zeilen', {}, zeilen.map(([schluessel, text]) =>
      el('span', {}, [el('b', { text: `${schluessel}: ` }), text]))),
    formel ? el('code', { text: formel }) : null,
  ]);
  const zeichen = el('button.erklaerung-zeichen', {
    text: '?', type: 'button',
    'aria-label': 'Erklärung anzeigen', 'aria-expanded': 'false',
  });
  const zettel = el('span.erklaerung', {}, [zeichen, blase]);

  zeichen.addEventListener('click', (e) => {
    e.stopPropagation();
    const offen = zettel.classList.toggle('ist-offen');
    zeichen.setAttribute('aria-expanded', String(offen));
    // Immer nur eine offen -- sonst stapeln sich die Blasen übereinander und
    // man weiss nicht mehr, welche zu welchem Titel gehört.
    if (offen) {
      for (const andere of document.querySelectorAll('.erklaerung.ist-offen')) {
        if (andere !== zettel) andere.classList.remove('ist-offen');
      }
    }
  });
  return zettel;
}

/**
 * Eine Tabelle: Kopf und Zeilen, je Zelle ein Text. Die ersten
 * `textspalten` Spalten -- Vorgabe eine -- stehen links, die übrigen
 * rechtsbündig, für Zahlen.
 */
export function tabelle(kopf, zeilen, { textspalten = 1 } = {}) {
  const text = (i) => i < textspalten;
  return el('div.tabelle-huelle', {}, [el('table.bs-tabelle', {}, [
    el('thead', {}, [el('tr', {}, kopf.map((t, i) => el(text(i) ? 'th.bs-text' : 'th', { text: t })))]),
    el('tbody', {}, zeilen.map((z) => el('tr', {}, z.map((t, i) => el(text(i) ? 'td' : 'td.bs-zahl', { text: t }))))),
  ])]);
}
