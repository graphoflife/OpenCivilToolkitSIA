/**
 * lastfaelle.js -- Lastfälle und Kombinationen, für Balkensystem, Decke und Wand dieselben.
 *
 * Die Fenster «Lastfälle» und «Lastkombinationen» (`lastenKapitel`), und
 * was ein Zeichenfenster mit ihnen tut: welchen Lastfall es zeigt und in
 * welchen es zeichnet (`aktiverLastfall`) -- zu wählen neben den Werkzeugen
 * (`lastfallLeiste`) und im Fenster einer Last (`lastfallZeile`) --, und die
 * Punktlast an einem Knoten, die man in dessen Fenster setzt
 * (`punktlastFelder`). Dazu die Zeilen der Diagramme, je ein Fall und eine
 * Grösse (`diagrammzeilen`), und wie ein Fall heisst (`fallname`). Was beim
 * Rechnen gilt -- verschiedene Namen, ein Eigengewicht --, prüft der Kern
 * (opencivil/projekt/aufbau/faelle.py).
 *
 * Wo ein Bauteil den Schalter `automatisch` hat, sagt jeder Lastfall, welche
 * Einwirkung er ist, und der Kern bildet daraus die Kombinationen
 * (opencivil/einwirkungen/kombinationen.py). Sie sind nirgends gespeichert:
 * sie kommen mit den Zeichendaten (`automatik`), stehen unter denen von Hand,
 * nur zum Lesen, und ⧉ macht aus einer eine von Hand. Bis 2026-11-13 stand das im
 * Balkensystem allein, die Punktlast am Knoten bis 2026-11-28 in der Decke.
 *
 * Ein Zeichenfenster gibt dazu seinen Zustand `ansicht`: die Kennung seines
 * Bauteils und den gewählten Lastfall (`{kennung, lastfall}`) --
 * Ansichtssache, nicht Teil des Projekts. Eine neue Last legt es an wie
 * jedes Teil (`teilAnlegen`, `amKnoten` in cad_app.js), in den gezeigten
 * Lastfall (`lastAnlegen`).
 */

import { api } from './api.js';
import {
  gemeinsam, hakenSchalter, mitVar, wahlBlock, wahlSchalter,
} from './bausteine.js';
import { namensfeld } from './maske.js';
import {
  amKnoten, jaNein, meldungszeilen, teilAnlegen, zugleich,
} from './cad_app.js';
import { zahlText } from './cad_ansicht.js';
import { cadZeile, schalterzeile } from './cad_palette.js';
import {
  auswahl, el, melden, zahlfeld,
} from './dom.js';
import { anfuegenKnopf } from './faelle.js';
import { zeilenstand } from './kapitel.js';
import { t } from './sprache.js';
import {
  ausVorlage, eintragAendern, eintragVon, feldangabe, katalog, kernTat, mitteAendern, zustand,
} from './zustand.js';

const lastenText = (n) => t('{n} {n:Last|Lasten}', { n });

/**
 * «+» und × der Fälle eines Bauteils tut der Kern (`kernTat`; die Fälle in
 * opencivil/projekt/faelle.py): wie ein neuer Fall heisst, welche Beiwerte
 * eine neue Kombination hat und was ein Löschen verhindert -- eine Last im
 * Lastfall, das Eigengewicht. Was er nicht tut, sagt seine Meldung, rot.
 * Bis 2026-12-11 stand das hier.
 */
const fallTat = (frage, wie) => kernTat(frage)
  .catch((fehler) => melden(wie(fehler.message), true));

/** Die Sätze, mit denen `fallTat` sagt, was nicht ging. */
const NICHT_GELOESCHT = (meldung) => t('Nicht gelöscht: {meldung}', { meldung });
const NICHT_ANGELEGT = (meldung) => t('Nicht angelegt: {meldung}', { meldung });

// ===========================================================================
// Die Fenster
// ===========================================================================

/**
 * Jede Last eines Eintrags der Klasse `klasse`, gleich wo sie steht: auf
 * den Pfaden, die der Kern nennt (`LASTEN` in opencivil/projekt/faelle.py,
 * über den Katalog) -- «platten.lasten» heisst je Platte ihre Lasten. Bis
 * 2026-12-11 zählte jede App selbst.
 */
function lastenIn(eintrag, klasse) {
  return katalog('lastorte', klasse).flatMap((pfad) => pfad.split('.')
    .reduce((teile, name) => teile.flatMap((teil) => teil[name]), [eintrag]));
}

/**
 * Was sich an einem Bauteil selbst bildete -- `{grund, lastfaelle,
 * kombinationen}` des Kerns --, oder null: alle von Hand, oder die Antwort
 * fehlt noch.
 */
const automatik = (eintrag) => (eintrag.automatisch
  ? zustand.loesung?.zeichendaten?.[eintrag.kennung]?.automatik ?? null : null);

/** Die Felder, die eine Einwirkung mehr hat -- je eine Zahl des Lastfalls. */
const EIGENE_BEIWERTE = [['gamma', 'γ'], ['psi_0', 'ψ₀'], ['psi_1', 'ψ₁'], ['psi_2', 'ψ₂']];

/**
 * Welche Einwirkung ein Lastfall ist, und was sie dazu braucht: die
 * Nutzlast ihre Kategorie, der Schnee seine Höhe, solange kein Gebäude sie
 * gibt. Darunter die Beiwerte, die daraus folgen. Das Eigengewicht ist
 * ständig, dort gibt es nichts zu wählen.
 */
function einwirkungFelder(eintrag, lf, aendern) {
  const gebildet = automatik(eintrag)?.lastfaelle[lf.kennung];
  const setzen = (feld) => (w) => aendern((fall) => { fall[feld] = w; });
  const zahl = (feld, zeichen, schritt) => cadZeile(zeichen, zahlfeld({
    wert: lf[feld], schritt, angabe: feldangabe('einwirkungsfall', feld), beiAenderung: setzen(feld),
  }), feldangabe('einwirkungsfall', feld).einheit);
  const beiwerte = gebildet ? el('p.cad-hinweis-klein', { text: gebildet.text }) : null;
  if (lf.eigengewicht) return [beiwerte];
  return [
    wahlSchalter({
      werte: katalog('faelle', 'einwirkungen'), gewaehlt: lf.einwirkung, setzen: setzen('einwirkung'),
      titel: t('Welche Einwirkung der Lastfall ist'), klasse: '.ist-umbruch',
    }),
    lf.einwirkung === 'offen' ? el('p.cad-hinweis-klein', { text: t('Noch wählen, welche Einwirkung es ist.') }) : null,
    lf.einwirkung === 'nutzlast' ? wahlBlock(t('Kategorie'), wahlSchalter({
      werte: katalog('faelle', 'kategorien'), gewaehlt: lf.kategorie, setzen: setzen('kategorie'),
      titel: t('Wofür die Fläche genutzt wird'), klasse: '.ist-umbruch',
    })) : null,
    lf.einwirkung === 'schnee' && !gebildet?.gebaeude ? zahl('h_0', 'h₀', 50) : null,
    ...(lf.einwirkung === 'eigen' ? EIGENE_BEIWERTE.map(([feld, zeichen]) => zahl(feld, zeichen, 0.05)) : []),
    beiwerte,
  ];
}

/**
 * Je Lastfall sein Name und wie viele Lasten er hat -- `klasse` sagt, wo
 * sie stehen (`lastenIn`) --, und mit `eigengewicht` als `{text, titel}`,
 * wie das Eigengewicht von selbst kommt. Bilden sich die Kombinationen
 * selbst, dazu welche Einwirkung er ist.
 */
function lastfaelleInhalt(eintrag, { klasse, eigengewicht }) {
  const aendern = (veraenderer) => eintragAendern(eintrag.kennung, veraenderer);
  const lasten = lastenIn(eintrag, klasse);
  // Das Eigengewicht kommt von selbst und bleibt: es lässt sich umbenennen,
  // nicht löschen (Benutzer, 2026-10-23).
  const fall = (lf, i) => {
    const n = lasten.filter((last) => last.lastfall === lf.kennung).length;
    const zeile = el('div.bs-fall', {}, [
      namensfeld({
        wert: lf.name, titel: t('Name des Lastfalls – so steht er im Bericht'),
        setzen: (name) => aendern((s) => { s.lastfaelle[i].name = name; }),
      }),
      el('span.bs-fall-zahl', {
        text: lf.eigengewicht
          ? (n ? t('von selbst, {formel} · dazu {n} {n:Last|Lasten}', { formel: eigengewicht.text, n })
            : t('von selbst, {formel}', { formel: eigengewicht.text }))
          : lastenText(n),
        title: lf.eigengewicht ? eigengewicht.titel : '',
      }),
      lf.eigengewicht ? el('span') : el('button.weg', {
        type: 'button', text: '×', title: t('Lastfall löschen'),
        on: { click: () => fallTat((p) => api.fallLoeschen(p, eintrag.kennung, lf.kennung), NICHT_GELOESCHT) },
      }),
    ]);
    return eintrag.automatisch ? el('div.bs-einwirkungsfall', {}, [zeile,
      ...einwirkungFelder(eintrag, lf, (veraenderer) => aendern((s) => veraenderer(s.lastfaelle[i])))]) : zeile;
  };
  const neuerFall = () => fallTat((p) => api.lastfallAnlegen(p, eintrag.kennung), NICHT_ANGELEGT);
  return [
    ...eintrag.lastfaelle.map(fall),
    el('button.knopf.knopf-klein', { type: 'button', text: t('+ Lastfall'), on: { click: neuerFall } }),
  ];
}

/**
 * Der Schalter, ob sich die Kombinationen selbst bilden, und warum sie es
 * nicht tun, wo etwas fehlt.
 */
function automatikSchalter(eintrag, aendern) {
  const gebildet = automatik(eintrag);
  const grund = eintrag.automatisch && !gebildet ? t('Sie bilden sich, sobald das Bauteil rechnet.')
    : gebildet?.grund;
  return [
    wahlBlock(t('Automatisch nach SIA 260'), wahlSchalter({
      werte: [{ wert: true, beschriftung: t('ein', {}, 'schalter') }, { wert: false, beschriftung: t('aus', {}, 'schalter') }],
      gewaehlt: eintrag.automatisch, setzen: (w) => aendern((s) => { s.automatisch = w; }),
      titel: t('Alle Kombinationen bilden sich selbst, aus der Einwirkung jedes Lastfalls. Die von Hand zählen dazu.'),
    })),
    grund ? el('p.hinweis', { text: grund }) : null,
  ];
}

/** Die Kombinationen, die sich selbst bildeten: je Grenzzustand eine Tabelle, nur zum Lesen, mit ⧉ zum Übernehmen. */
function gebildeteKombinationen(eintrag) {
  const alle = automatik(eintrag)?.kombinationen ?? [];
  const uebernehmen = (k) => fallTat((p) => api.kombinationUebernehmen(p, eintrag.kennung, k), NICHT_ANGELEGT);
  const zeile = (k) => el('tr', {}, [
    el('td', { text: k.name }),
    ...eintrag.lastfaelle.map((lf) => el('td.zahl', {
      text: k.faktoren[lf.kennung] === undefined ? '–' : zahlText(k.faktoren[lf.kennung], 2),
    })),
    el('td', {}, [el('button.weg.ist-kopie', {
      type: 'button', text: '⧉', title: t('Als eigene Kombination übernehmen, zum Ändern'),
      on: { click: () => uebernehmen(k) },
    })]),
  ]);
  return [...new Set(alle.map((k) => k.gruppe))].flatMap((gruppe) => {
    const zeilen = alle.filter((k) => k.gruppe === gruppe);
    return [
      el('h4.bs-kombinationen-titel', { text: t('Automatisch, {gruppe}: {n}', { gruppe, n: zeilen.length }) }),
      el('div.tabelle-huelle', {}, [el('table.bs-kombinationen', {}, [
        el('thead', {}, [el('tr', {}, [
          el('th', { text: t('Kombination') }), ...eintrag.lastfaelle.map((lf) => el('th', { text: lf.name })), el('th'),
        ])]),
        el('tbody', {}, zeilen.map(zeile)),
      ])]),
    ];
  });
}

/**
 * Je Kombination von Hand ihr Name, je Lastfall ein Beiwert, und wofür sie
 * gilt, wo ein Bauteil das unterscheidet -- mit den Stellungen `arten`,
 * die Wand hat ihre eigenen. Eine neue hat, was der Kern vorgibt. Darunter
 * die, die sich selbst bildeten.
 */
function kombinationenInhalt(eintrag, { arten: eigene } = {}) {
  const kannSelbst = 'automatisch' in eintrag;
  const arten = eigene ?? (kannSelbst ? katalog('faelle', 'arten') : null);
  const aendern = (veraenderer) => eintragAendern(eintrag.kennung, veraenderer);
  // Je eine Zeile für den Namen, die Beiwerte und die Art: in einer schöben sie sich aus dem Fenster.
  const breit = { colSpan: eintrag.lastfaelle.length };
  const kombination = (k, i) => [
    el('tr.bs-kombination', {}, [
      el('td', breit, [namensfeld({
        wert: k.name, setzen: (name) => aendern((s) => { s.kombinationen[i].name = name; }),
      })]),
      el('td', {}, [el('button.weg', {
        type: 'button', text: '×', title: t('Kombination löschen'),
        on: { click: () => fallTat((p) => api.fallLoeschen(p, eintrag.kennung, k.kennung), NICHT_GELOESCHT) },
      })]),
    ]),
    el('tr', {}, eintrag.lastfaelle.map((lf) => el('td', {}, [zahlfeld({
      wert: k.faktoren[lf.kennung] ?? 0, schritt: 0.05,
      titel: t('Beiwert für «{name}» – 0: zählt nicht', { name: lf.name }),
      beiAenderung: (w) => aendern((s) => { s.kombinationen[i].faktoren[lf.kennung] = w; }),
    })]))),
    arten ? el('tr', {}, [el('td', breit, [wahlSchalter({
      werte: arten, gewaehlt: k.art, titel: t('Wofür die Kombination gilt'),
      setzen: (wert) => aendern((s) => { s.kombinationen[i].art = wert; }),
    })])]) : null,
  ];
  const neueKombination = () => fallTat((p) => api.kombinationAnlegen(p, eintrag.kennung),
    NICHT_ANGELEGT);
  if (!eintrag.lastfaelle.length) return [el('p.leer-zeile', { text: t('Zuerst einen Lastfall anlegen.') })];
  return [
    ...(kannSelbst ? [...automatikSchalter(eintrag, aendern),
      el('h4.bs-kombinationen-titel', { text: t('Von Hand') })] : []),
    eintrag.kombinationen.length ? el('div.tabelle-huelle', {}, [el('table.bs-kombinationen', {}, [
      el('thead', {}, [el('tr', {}, [
        ...eintrag.lastfaelle.map((lf) => el('th', { text: lf.name })), el('th'),
      ])]),
      el('tbody', {}, eintrag.kombinationen.flatMap(kombination)),
    ])]) : el('p.leer-zeile', { text: t('Noch keine Kombination.') }),
    el('button.knopf.knopf-klein', { type: 'button', text: t('+ Kombination'), on: { click: neueKombination } }),
    ...gebildeteKombinationen(eintrag),
  ];
}

/**
 * Die Gruppe «Lasten» unter den Eingaben eines Bauteils: die Knöpfe
 * Lastfälle und Lastkombinationen (kapitel.js). `optionen` wie bei
 * `lastfaelleInhalt`, `arten` wie bei `kombinationenInhalt`; `dazu` sind
 * Kapitel, die ein Bauteil zwischen beiden mehr hat -- die Querlasten der
 * Wand, die man nicht zeichnet.
 */
export function lastenKapitel({ dazu = [], arten, ...optionen }) {
  return {
    titel: t('Lasten'),
    kapitel: [
      {
        schluessel: 'lastfaelle', name: t('Lastfälle'), titel: t('Lastfälle'),
        inhalt: (e) => lastfaelleInhalt(e, optionen),
        stand: (e) => zeilenstand(e.lastfaelle, (n) => t('{n} {n:Lastfall|Lastfälle}', { n }), t('kein Lastfall')),
      },
      ...dazu,
      {
        schluessel: 'kombinationen', name: t('Lastkombi­nationen'), titel: t('Lastkombinationen'),
        inhalt: (e) => kombinationenInhalt(e, { arten }),
        stand: (e) => zeilenstand(alleKombinationen(e), (n) => t('{n} {n:Kombination|Kombinationen}', { n }), t('keine')),
      },
    ],
  };
}

// ===========================================================================
// Im Zeichenfenster
// ===========================================================================

/**
 * Der Lastfall, dessen Lasten das Fenster zeigt und bearbeitet -- der
 * gewählte, solange es ihn gibt, sonst der mit dem Eigengewicht, sonst der
 * erste. '' heisst keiner: dann zeigt es keine Lasten.
 */
export function aktiverLastfall(ansicht) {
  const faelle = eintragVon(ansicht.kennung)?.lastfaelle || [];
  if (ansicht.lastfall === '') return null;
  if (faelle.some((lf) => lf.kennung === ansicht.lastfall)) return ansicht.lastfall;
  // Zuerst das Eigengewicht (Benutzer, 2026-10-24).
  return (faelle.find((lf) => lf.eigengewicht) || faelle[0])?.kennung || null;
}

/** Zeigt im Fenster die Lasten dieses Lastfalls -- '' heisst keine. */
export function lastfallWaehlen(a, ansicht, lastfall) {
  ansicht.lastfall = lastfall;
  a.neuZeichnen();
  mitteAendern();
}

/** Der Lastfall für eine neue Last -- ohne einen sagt eine Meldung, wo er zu wählen ist. */
export function lastfallFuerNeue(ansicht) {
  const lf = aktiverLastfall(ansicht);
  if (!lf) melden(t('Für eine Last zuerst oben in der Leiste einen Lastfall wählen.'), true);
  return lf;
}

/** Eine neue Last der Liste `liste` im gezeigten Lastfall, mit `felder` -- ohne einen keine (null). */
export function lastAnlegen(a, ansicht, z, liste, felder) {
  const lastfall = lastfallFuerNeue(ansicht);
  return lastfall ? teilAnlegen(a, z, liste, { ...felder, lastfall }) : null;
}

/**
 * Die Wahl des Lastfalls in der Leiste des Fensters (Benutzer, 2026-10-24):
 * dessen Lasten zeigt und bearbeitet die Zeichnung -- oder «– kein
 * Lastfall –». Neu bei jedem Neubau der Tafel, damit sie jeden Lastfall
 * kennt. Eine Wahl aus dem Projekt, darum eine Liste.
 */
export function lastfallLeiste(a, ansicht, huelle) {
  if (!huelle) return;
  const faelle = eintragVon(ansicht.kennung)?.lastfaelle || [];
  huelle.replaceChildren(auswahl({
    werte: [{ wert: '', beschriftung: t('– kein Lastfall –') },
      ...faelle.map((x) => ({ wert: x.kennung, beschriftung: x.name }))],
    gewaehlt: aktiverLastfall(ansicht) || '',
    titel: t('Dessen Lasten zeigt und bearbeitet die Zeichnung'),
    beiAenderung: (w) => lastfallWaehlen(a, ansicht, w),
  }));
}

/** Was dort steht, wo Lasten hingehören, das Bauteil aber noch keinen Lastfall hat. */
export function ohneLastfall() {
  return el('p.cad-hinweis-klein', { text: t('Für Lasten zuerst unter «Lastfälle» einen Lastfall anlegen.') });
}

/**
 * Der Lastfall gewählter Lasten in der Seitenleiste -- mit «Var», wenn
 * sie sich unterscheiden. `eintrag` ist das Bauteil, `setzen(lastfall)`
 * schreibt.
 */
export function lastfallZeile(eintrag, gewaehlt, setzen, titel) {
  if (!eintrag.lastfaelle.length) return ohneLastfall();
  return cadZeile(t('Lastfall'), auswahl({
    werte: mitVar(eintrag.lastfaelle.map((x) => ({ wert: x.kennung, beschriftung: x.name })), gewaehlt),
    gewaehlt, titel, beiAenderung: setzen,
  }));
}

/** Der Lastfall, den das Fenster zeigt, als Eintrag -- oder null. */
export function gezeigterLastfall(ansicht) {
  const lf = aktiverLastfall(ansicht);
  return eintragVon(ansicht.kennung)?.lastfaelle.find((x) => x.kennung === lf) || null;
}

/**
 * In welchen Lastfall die Lasten gehen -- eine Zeile über ihren Feldern --,
 * oder was fehlt: keiner gewählt, oder es gibt noch keinen. Ohne Lastfall
 * fehlten in der Decke «q überall» und die Punktlast bis 2026-11-19 ohne ein Wort.
 */
export function lastfallText(ansicht) {
  const lf = gezeigterLastfall(ansicht);
  if (lf) return el('p.cad-info', { text: t('Lastfall «{name}»', { name: lf.name }) });
  return eintragVon(ansicht.kennung)?.lastfaelle.length
    ? el('p.cad-hinweis-klein', { text: t('Kein Lastfall gewählt – oben in der Leiste einen wählen.') })
    : ohneLastfall();
}

// ===========================================================================
// Die Punktlast an einem Knoten
// ===========================================================================

/**
 * Die Punktlast der gewählten Knoten im gezeigten Lastfall, im Fenster der
 * Knoten: ein Schalter, dann -- hat jeder gewählte Knoten eine -- ihre Felder,
 * `felder(wert, setzen)`. Man wählt sie nicht für sich, wie eine Stütze in
 * der Decke oder ein Lager im Balkensystem.
 */
export function punktlastFelder(a, ansicht, z, knoten, felder) {
  const lf = gezeigterLastfall(ansicht);
  if (!lf) return [lastfallText(ansicht)];
  const lasten = knoten.map((k) => z.punktlasten.find((e) => e.knoten === k && e.lastfall === lf.kennung) || null);
  const schalten = (w) => a.aendern((zz) => {
    for (const k of knoten) amKnoten(a, zz, 'punktlasten', k, w, { lastfall: lf.kennung });
  });
  const zeilen = [lastfallText(ansicht), schalterzeile(t('Punktlast'), jaNein(gemeinsam(lasten.map(Boolean)), schalten,
    t('Eine Punktlast an diesem Knoten im Lastfall «{name}»', { name: lf.name })))];
  if (lasten.some((e) => !e)) return zeilen;
  const kennungen = lasten.map((e) => e.kennung);
  const { wert, setzen } = zugleich(a, z, 'punktlasten', kennungen);
  return [...zeilen, ...felder(wert, setzen), ...meldungszeilen(a, kennungen)];
}

// ===========================================================================
// Die Diagramme
// ===========================================================================

/** Alle Kombinationen eines Bauteils: die von Hand und die, die sich selbst bildeten. */
const alleKombinationen = (eintrag) => [...eintrag.kombinationen, ...(automatik(eintrag)?.kombinationen ?? [])];

/** Der Name eines Falls -- Lastfall oder Kombination -- aus seiner Kennung; `null`, wenn es ihn nicht gibt. */
export function fallname(eintrag, kennung) {
  return [...eintrag.lastfaelle, ...alleKombinationen(eintrag)].find((f) => f.kennung === kennung)?.name ?? null;
}

/**
 * Was eine Diagrammzeile ohne ihren Fall sagt: es gibt ihn nicht mehr -- er
 * ist gelöscht, oder er bildet sich nicht mehr von selbst --, oder es ist
 * keiner gewählt. Eine Kennung kommt nie wieder (`neueKennung`): die
 * Zeile zeigt ins Leere, bis man einen anderen wählt, und sagt es am Ort
 * (Benutzer, 2026-11-19).
 */
export function ohneFall(zeile, eintrag) {
  if (zeile.fall && eintrag.automatisch && !automatik(eintrag)) return t('Der gewählte Fall ist noch nicht gerechnet.');
  return zeile.fall ? t('Den gewählten Fall gibt es nicht mehr.') : t('Kein Fall gewählt.');
}

/**
 * Die Umhüllende, die eine Diagrammzeile statt eines Falls zeigt -- ihre
 * Stellung aus dem Katalog --, oder null.
 */
export const huelleVon = (zeile) => katalog('faelle', 'umhuellende').find((u) => u.wert === zeile.fall) ?? null;

/** Bei der eigenen Wahl die Namen ihrer Kombinationen -- ohne die, die es nicht mehr gibt. */
export const gewaehlteNamen = (zeile, eintrag) => zeile.auswahl.map((k) => fallname(eintrag, k)).filter((n) => n !== null);

/** Was sich als Fall wählen lässt, in Gruppen -- eine Umhüllende nur, wo es Kombinationen dafür gibt. */
function fallwahl(eintrag, zeile, huellen) {
  const alle = alleKombinationen(eintrag);
  const gruppe = (name, faelle) => faelle.map((f) => ({ wert: f.kennung, beschriftung: f.name, gruppe: name ?? f.gruppe }));
  return [
    ...gruppe(t('Lastfälle'), eintrag.lastfaelle),
    ...huellen.filter((u) => u.wert === zeile.fall || (u.eigen ? alle.length : alle.some((k) => u.arten.includes(k.art))))
      .map((u) => ({ wert: u.wert, beschriftung: u.beschriftung, gruppe: t('Umhüllende') })),
    ...gruppe(t('Kombinationen'), eintrag.kombinationen),
    ...gruppe(null, automatik(eintrag)?.kombinationen ?? []),
  ];
}

/** Bei der eigenen Wahl je Kombination ein Schalter: zählt sie oder nicht. */
function huellwahl(eintrag, zeile, aendern) {
  const gewaehlt = new Set(zeile.auswahl);
  const fehlen = zeile.auswahl.filter((k) => fallname(eintrag, k) === null);
  const fertig = !eintrag.automatisch || automatik(eintrag);
  return el('div.bs-huellwahl', {}, [
    ...alleKombinationen(eintrag).map((k) => el('span.qa-stab', {}, [
      hakenSchalter(gewaehlt.has(k.kennung), (an) => aendern((d) => {
        d.auswahl = an ? [...d.auswahl, k.kennung] : d.auswahl.filter((x) => x !== k.kennung);
      }), k.name),
      el('span', { text: k.name }),
    ])),
    fehlen.length && fertig ? el('span.qa-stab', {}, [
      el('button.weg', {
        type: 'button', text: '×', title: t('Aus der Wahl nehmen'),
        on: { click: () => aendern((d) => { d.auswahl = d.auswahl.filter((x) => !fehlen.includes(x)); }) },
      }),
      el('span.cad-hinweis-klein', {
        text: t('{n} {n:gewählte Kombination gibt es|gewählte Kombinationen gibt es} nicht mehr.', { n: fehlen.length }),
      }),
    ]) : null,
  ]);
}

/**
 * Welche Diagramme rechts stehen -- wie in der Spannung-Dehnung-Analyse: je
 * Zeile ein Fall, Lastfall, Kombination oder im Balkensystem eine Umhüllende
 * (`huellen`, ihre Stellungen), und was das Diagramm von ihm zeigt
 * (Benutzer, 2026-10-23), im Balkensystem wie in der Decke. Gerechnet wird
 * damit nichts, das Bauteil rechnet jeden Fall. Ein Fall, den es nicht mehr
 * gibt, steht als «– gibt es nicht mehr, einen Fall wählen –» da.
 * `groessen(zeile)` gibt die Stellungen des Schalters aus dem Katalog -- je
 * Zeile, denn in der Decke hat ein Träger andere als die Platte --,
 * `vorlage` die Art einer neuen Zeile.
 * `zusatz(zeile, aendern)` gibt, was ein Bauteil unter dem Fall mehr
 * wählen lässt -- die Decke, wo das Bild hinsieht --, oder null.
 */
export function diagrammzeilen(eintrag, {
  groessen, vorlage, huellen = [], zusatz = () => null,
}) {
  const aendern = (veraenderer) => eintragAendern(eintrag.kennung, veraenderer);
  const zeile = (d, i) => {
    const faelle = fallwahl(eintrag, d, huellen);
    const hier = (veraenderer) => aendern((s) => veraenderer(s.diagramme[i]));
    return el('div.bs-diagrammzeile', {}, [
      el('div.bs-diagrammzeile-kopf', {}, [
        auswahl({
          werte: faelle.some((f) => f.wert === d.fall) ? faelle
            : [{ wert: d.fall, beschriftung: d.fall ? t('– gibt es nicht mehr, einen Fall wählen –') : t('– Fall wählen –') },
              ...faelle],
          gewaehlt: d.fall,
          titel: huellen.length ? t('Welcher Lastfall, welche Kombination oder welche Umhüllende')
            : t('Welcher Lastfall oder welche Kombination'),
          beiAenderung: (w) => hier((x) => { x.fall = w; }),
        }),
        el('button.weg', {
          type: 'button', text: '×', title: t('Diagramm löschen'),
          on: { click: () => aendern((s) => { s.diagramme.splice(i, 1); }) },
        }),
      ]),
      huellen.length && huelleVon(d)?.eigen ? huellwahl(eintrag, d, hier) : null,
      zusatz(d, hier),
      wahlSchalter({
        werte: groessen(d).map((g) => ({ wert: g.wert, beschriftung: g.beschriftung, titel: g.titel })),
        gewaehlt: d.groesse, titel: t('Was das Diagramm zeigt'),
        setzen: (w) => hier((x) => { x.groesse = w; }),
        klasse: '.ist-umbruch',
      }),
    ]);
  };
  return [
    ...(eintrag.diagramme.length ? eintrag.diagramme.map(zeile)
      : [el('div.leer', { text: t('Noch kein Diagramm.') })]),
    anfuegenKnopf(t('Diagramm'), () => aendern((s) => {
      s.diagramme.push(ausVorlage(vorlage, {
        fall: neuerFall(s, huellen) || s.lastfaelle[0]?.kennung || '',
      }));
    })),
  ];
}

/**
 * Was ein neues Diagramm zeigt: die erste Kombination -- bilden sie sich
 * selbst, die erste Umhüllende.
 */
const neuerFall = (eintrag, huellen) => (eintrag.automatisch && huellen[0]?.wert)
  || alleKombinationen(eintrag)[0]?.kennung;
