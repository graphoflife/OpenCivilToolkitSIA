/**
 * analytisch.js -- Mittlere Tafel: Eingaben eines Balkensystems analytisch.
 *
 * Von oben nach unten, wie beim Balkensystem (balkensystem.js), mit dessen
 * Teilen:
 *
 *     System          Bezeichnung, Zeichnung samt Liste, Beschreibung
 *     Eingaben        Lastfälle, Lastkombinationen, die Statik-Analyse und
 *                     «Vereinfachen»
 *
 * Material und Querschnitte gibt es nicht: ein Stab hat ein Vielfaches von
 * EI und EA, eine Last eines von q, F oder M (Benutzer, 2026-12-17). Was
 * die Formeln einfacher macht -- alle Steifigkeiten in EI oder in EA, alle
 * Lasten in q, F oder M, mit welchen Verhältnissen --, wählt das Fenster
 * «Vereinfachen». Bleibt es allgemein, gelten die Verhältnisse nur für die
 * Zeichnung, und das Fenster sagt es. Welche Verhältnisse im System
 * vorkommen und was daraus folgt, sagt der Kern mit jeder Rechnung
 * (`verhaeltnisse`, `gleichungen`); gerechnet wird hier nichts.
 */

import { feld, wahlBlock, wahlSchalter } from './bausteine.js';
import { statikInhalt, systemGruppe } from './balkensystem.js';
import { systemkatalog } from './bs_teile.js';
import { texte } from './bs_texte.js';
import { bruchfeld, el } from './dom.js';
import { kapitelFenster, kapitelPanel, zeilenstand } from './kapitel.js';
import { lastenKapitel } from './lastfaelle.js';
import { t } from './sprache.js';
import { eintragAendern, katalog, zustand } from './zustand.js';

const ART = 'balkensystem_analytisch';

/** Zu welcher Wahl ein Verhältnis gehört, je Feld des Systems. */
const VERHAELTNISSE = {
  ea: 'steifigkeit_in', k: 'steifigkeit_in', k_phi: 'steifigkeit_in', f: 'lasten_in', m: 'lasten_in',
};

/**
 * Worin die Steifigkeiten oder die Lasten stehen -- ein Schalter -- und die
 * Verhältnisse, die dafür gelten: festgelegt, wo der Schalter nicht auf
 * «allgemein» steht, sonst nur für die Zeichnung. Ein Verhältnis steht nur
 * da, wo es im System vorkommt -- ohne Rechnung alle.
 */
function bezugszeilen(system, wahl, { titel, schalter, fest, offen }) {
  const setzen = (name) => (wert) => eintragAendern(system.kennung, (s) => { s[name] = wert; });
  const felder = katalog('felder', systemkatalog(ART, 'klassen', 'system'));
  const vorkommen = zustand.loesung?.zeichendaten?.[system.kennung]?.uebersicht?.verhaeltnisse
    ?? Object.keys(VERHAELTNISSE);
  const verhaeltnisse = vorkommen.filter((name) => VERHAELTNISSE[name] === wahl);
  return [
    wahlBlock(titel, wahlSchalter({
      werte: systemkatalog(ART, wahl), gewaehlt: system[wahl], setzen: setzen(wahl), titel: schalter,
    })),
    verhaeltnisse.length
      ? el('p.hinweis', { text: system[wahl] === 'allgemein' ? offen : fest }) : null,
    ...verhaeltnisse.map((name) => feld(felder[name].heisst, bruchfeld({
      wert: system[name], beiAenderung: setzen(name),
      titel: t('Das Verhältnis {verhaeltnis} – eine genaue Zahl, etwa 1000 oder 1/2', { verhaeltnis: felder[name].heisst }),
    }))),
  ];
}

/** Das Fenster «Vereinfachen»: die beiden Bezüge mit ihren Verhältnissen, darunter, was daraus folgt. */
function vereinfachenInhalt(system) {
  const u = zustand.loesung?.zeichendaten?.[system.kennung]?.uebersicht;
  return [
    ...bezugszeilen(system, 'steifigkeit_in', {
      titel: t('Steifigkeiten in'),
      schalter: t('Allgemein behält jede Formel EI und EA; in EI oder in EA steht alles in diesem einen Zeichen'),
      fest: t('Die Formeln setzen diese Verhältnisse ein:'),
      offen: t('Die Formeln bleiben allgemein – diese Verhältnisse gelten nur für die Zeichnung:'),
    }),
    ...bezugszeilen(system, 'lasten_in', {
      titel: t('Lasten in'),
      schalter: t('Allgemein behält jede Formel q, F und M; in q, F oder M steht jede Last in diesem einen Zeichen'),
      fest: t('Die Formeln setzen diese Verhältnisse ein:'),
      offen: t('Die Formeln bleiben allgemein – diese Verhältnisse gelten nur für die Zeichnung:'),
    }),
    u?.gleichungen?.length
      ? el('p.bs-einheiten', { text: t('Damit: {gleichungen}', { gleichungen: u.gleichungen.join(' · ') }) }) : null,
  ];
}

/** Was der Knopf «Vereinfachen» unter seinem Namen sagt: «allgemein» oder «in EI, q». */
function vereinfachungsstand(s) {
  const bezuege = [s.steifigkeit_in, s.lasten_in].filter((x) => x !== 'allgemein');
  return { an: bezuege.length > 0, text: bezuege.length ? t('in {bezuege}', { bezuege: bezuege.join(', ') }) : t('allgemein') };
}

/** Die Knöpfe der Eingaben: Lastfälle und Kombinationen, die Statik-Analyse und «Vereinfachen». */
const kapitelVon = () => [
  lastenKapitel({ klasse: systemkatalog(ART, 'klassen', 'system'), eigengewicht: null }),
  {
    titel: t('Analyse'),
    kapitel: [
      {
        schluessel: 'statik', name: t('Statik-Analyse'), titel: t('Statik-Analyse'), hilfe: texte(ART).hilfe.statik,
        inhalt: statikInhalt,
        stand: (s) => zeilenstand(s.diagramme, (n) => t('{n} {n:Diagramm|Diagramme}', { n }), t('kein Diagramm')),
      },
      {
        schluessel: 'vereinfachen', name: t('Vereinfachen'), titel: t('Vereinfachen'),
        hilfe: texte(ART).hilfe.vereinfachen, inhalt: vereinfachenInhalt, stand: vereinfachungsstand,
      },
    ],
  },
];

/** Die Fenster des Systems, nach ihrem Schlüssel. */
export function analytischFenster(system, schluessel) {
  return kapitelFenster(system, kapitelVon(), schluessel);
}

export function analytischEditor(system) {
  return [systemGruppe(system), kapitelPanel(system, kapitelVon(), { schluessel: `${ART}/Eingaben`, titel: t('Eingaben') })];
}
