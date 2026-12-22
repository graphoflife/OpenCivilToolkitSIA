/**
 * qa_aus_system.js -- die Kachel «Aus dem Balkensystem» der Querschnittsanalyse.
 *
 * Ein ebenes oder räumliches Balkensystem und seine Stäbe: alle, deren
 * Querschnitt diese Analyse ist, oder gewählte. Je Kombination nimmt der
 * Kern ihre massgebenden Stellen -- grösstes und kleinstes M_y, M_z und N,
 * grösstes |V_z|, |V_y| und |T|, je mit den übrigen Schnittgrössen dort --,
 * und jede ist ein Lastfall der Nachweise, für die ihre Kombination gilt,
 * neben den eigenen (opencivil/projekt/aufbau/aus_system.py). Was sich
 * wählen lässt, welche Stäbe zählen und die Stellen je Art sagt der Kern
 * (`zeichendaten`); hier stehen sie nur da, und nur, solange sie zum
 * gewählten System gehören. Gezeigt sind je Art die äussersten.
 */

import {
  bauteilliste, hakenSchalter, tabelle, wahlBlock, wahlSchalter,
} from './bausteine.js';
import { el } from './dom.js';
import { t } from './sprache.js';
import { eintragAendern, istSandbox, katalog, stellung, zustand } from './zustand.js';

/** Die Systeme des Projekts zur Wahl, erst die ebenen, dann die räumlichen. */
function systeme() {
  const art = (liste, benennen) => (zustand.projekt[liste] || [])
    .map((s) => ({ kennung: s.kennung, name: benennen(s.name) }));
  return [...art('balkensysteme', (name) => t('{name} – eben', { name })),
    ...art('balkensysteme3d', (name) => t('{name} – räumlich', { name }))];
}

/** Was der Kern dazu sagt -- nur, wenn es zum jetzigen System gehört: nach einer anderen Wahl gilt es nicht mehr. */
function befund(analyse) {
  const d = zustand.loesung?.zeichendaten?.[analyse.kennung]?.aus_system;
  return d && d.system === analyse.aus_system.system ? d : null;
}

/** Ändert die Wahl der Analyse. */
function setzen(analyse, veraenderer) {
  eintragAendern(analyse.kennung, (a) => veraenderer(a.aus_system));
}

/** Die Wahl der Stäbe: der Schalter, darunter, was die gewählte Stellung heisst. */
function stabwahl(analyse) {
  const werte = katalog('querschnittsanalyse', 'stabwahlen');
  const wahl = analyse.aus_system.stabwahl;
  return [
    wahlBlock(t('Stäbe'), wahlSchalter({
      werte, gewaehlt: wahl, titel: t('Welche Stäbe des Systems ihre Stellen geben'),
      setzen: (v) => setzen(analyse, (x) => { x.stabwahl = v; }),
    })),
    el('p.qa-erlaeuterung', { text: stellung(werte, wahl).titel }),
  ];
}

/** Je Stab des Systems ein Schalter: zählt er oder nicht -- bei «gewählte». */
function stabschalter(analyse, d) {
  if (!d.kandidaten.length) return el('div.leer', { text: t('Das System hat noch keinen Stab.') });
  const gewaehlt = new Set(analyse.aus_system.staebe);
  return el('div.qa-stabwahl', {}, d.kandidaten.map((k) => el('span.qa-stab', {}, [
    hakenSchalter(gewaehlt.has(k.kennung), (an) => setzen(analyse, (x) => {
      x.staebe = an ? [...x.staebe, k.kennung] : x.staebe.filter((s) => s !== k.kennung);
    }), t('Stab {kennung}', { kennung: k.kennung })),
    el('span', { text: k.querschnitt ? `${k.kennung} – ${k.querschnitt}` : k.kennung }),
  ])));
}

/** Die Spalten der Stellen: das Feld eines Lastfalls und sein Kopf. */
const SPALTEN = [
  ['N_Ed', 'N [kN]'], ['V_y_Ed', 'V_y [kN]'], ['V_z_Ed', 'V_z [kN]'],
  ['T_Ed', 'T [kNm]'], ['M_y_Ed', 'M_y [kNm]'], ['M_z_Ed', 'M_z [kNm]'],
];

/** Was der Kern sagt: die Sätze grau, welche Stäbe zählen und die Stellen als Lastfälle. */
function ergebnis(analyse, d) {
  if (!d) {
    const da = zustand.loesung?.zeichendaten?.[analyse.kennung];
    return [el('p.hinweis', {
      text: da ? t('Wird gerechnet …') : t('Die Stellen stehen da, sobald die Analyse rechnet.'),
    })];
  }
  return [
    ...d.hinweise.map((text) => el('p.hinweis', { text })),
    d.staebe.length ? el('p.qa-erlaeuterung', { text: t('Gerechnet: {staebe}.', { staebe: d.staebe.join(', ') }) }) : null,
    ...d.gruppen.flatMap(gruppe),
  ];
}

/** Die Stellen einer Art: ihr Name, die äussersten als Tabelle und wie viele darüber hinaus gerechnet sind. */
function gruppe(g) {
  return [
    el('h4.qa-stellenart', { text: g.titel }),
    tabelle([t('Lastfall'), t('massgebend für'), ...SPALTEN.map(([, kopf]) => kopf)],
      g.stellen.map((s) => [s.name, s.gruende, ...SPALTEN.map(([feld]) => s[feld].toFixed(1))]),
      { textspalten: 2 }),
    g.anzahl > g.stellen.length ? el('p.qa-erlaeuterung', {
      text: t('Das sind die äussersten Werte. Gerechnet sind alle {n} Stellen.', { n: g.anzahl }),
    }) : null,
  ];
}

/** Das Fenster: was es tut, das System, die Stäbe und was daraus wird. */
function inhalt(analyse) {
  const wahl = analyse.aus_system;
  const d = befund(analyse);
  return [
    el('p.qa-erlaeuterung', {
      text: t('Je Kombination des Systems die massgebenden Stellen der Stäbe: grösstes und '
        + 'kleinstes M_y, M_z und N, grösstes |V_z|, |V_y| und |T|, je mit den übrigen '
        + 'Schnittgrössen dort. Jede ist ein Lastfall der Nachweise, für die ihre Kombination '
        + 'gilt, neben den eigenen; gezeigt wird der massgebende.'),
    }),
    wahlBlock(t('Balkensystem'), bauteilliste({
      alle: systeme(), gewaehlt: wahl.system, inSandbox: istSandbox(analyse.kennung),
      titel: t('Das System, dessen Stellen Lastfälle dieser Analyse sind – leer: keines'),
      setzen: (v) => setzen(analyse, (x) => { x.system = v; }),
    })),
    ...(wahl.system ? [
      ...stabwahl(analyse),
      wahl.stabwahl === 'gewaehlt' && d ? stabschalter(analyse, d) : null,
      ...ergebnis(analyse, d),
    ] : [el('div.leer', {
      text: systeme().length ? t('Kein System gewählt – die Analyse rechnet nur ihre eigenen Lastfälle.')
        : t('Noch kein Balkensystem im Projekt.'),
    })]),
  ].filter(Boolean);
}

/** Was auf der Kachel steht: wie viele Stellen -- grau, was fehlt. */
function stand(analyse) {
  if (!analyse.aus_system.system) return { an: false, text: t('kein System') };
  const d = befund(analyse);
  if (!d) return { an: false, text: t('wird gerechnet') };
  const n = d.gruppen.reduce((summe, g) => summe + g.anzahl, 0);
  return n ? { an: true, text: t('{n} {n:Stelle|Stellen}', { n }) }
    : { an: false, text: t('keine Stelle') };
}

/** Die Kachel, für jede Bauweise mit Nachweisen dieselbe. */
export const AUS_SYSTEM = {
  schluessel: 'aus_system',
  name: t('Aus dem Balken­system'),
  titel: t('Lastfälle aus dem Balkensystem'),
  breit: 6,
  bezug: () => t('N, V in kN · M, T in kNm'),
  hilfe: {
    zeilen: [
      [t('Stäbe'), t('alle mit dieser Analyse als Querschnitt – auch einer, der später dazukommt – oder gewählte, mit welchem Querschnitt auch immer')],
      [t('Stellen'), t('je Kombination über die Stäbe zusammen; was überall null ist, gibt keine, und eine Stelle, die mehreres zugleich ist, steht einmal da')],
      [t('Sprung'), t('wo eine Schnittgrösse springt, sagt der Name die Seite: links zum Anfang des Stabs hin, rechts zu seinem Ende; gilt der Extremwert auf beiden Seiten, zählen beide')],
      [t('Vorzeichen'), t('der Querschnitt vom Anfang des Stabs her gesehen, unten auf der gestrichelten Faser: M_z und V_y kehren sich um')],
      [t('Lastfälle'), t('nur die Kombinationen des Systems, nicht seine einzelnen Lastfälle')],
      [t('Tragsicherheit'), t('ihre Stellen sind Lastfälle jedes Nachweises der Tragsicherheit')],
      [t('Gebrauch'), t('häufige Stellen gehen in das Fliessen, quasi-ständige in die Stahlspannung aus der Rissbreite; seltene zählen am Querschnitt nicht. Hat das System eine Art nicht, bleibt der Anteil der Tragsicherheit')],
    ],
  },
  inhalt,
  stand,
};

/** Wie viele Stellen des Systems in die Gebrauchsliste `feld` gehen -- `null`: es hat keine dieser Art. */
export function gebrauchsstellen(analyse, feld) {
  return befund(analyse)?.gebrauch[feld] ?? null;
}

/**
 * Woraus die Gebrauchsliste `feld` ihren Anteil ableitet: die Lastfälle der
 * Analyse und die Stellen der Tragsicherheit -- diese nur, solange das
 * System die Art nicht selbst hat.
 */
export function abgeleitetAus(analyse, feld) {
  const d = befund(analyse);
  const stellen = d?.gruppen.find((g) => g.art === 'tragsicherheit')?.stellen || [];
  return gebrauchsstellen(analyse, feld) === null ? [...analyse.lastfaelle, ...stellen] : analyse.lastfaelle;
}
