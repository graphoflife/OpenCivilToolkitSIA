/**
 * durchstanzen.js -- Mittlere Tafel: Eingaben eines Durchstanznachweises.
 *
 * Von oben nach unten:
 *
 *     Durchstanzstelle   Bezeichnung; Decke oder Bodenplatte; Beschreibung
 *     Grundriss          das Zeichenfenster: Aussparungen (ds_zeichnung.js),
 *                        offen über den Kacheln
 *     Eingaben           je eine Kachel mit Sinnbild und dem Wichtigsten
 *                        (Benutzer, 2026-11-25), ein Klick öffnet ihr
 *                        Fenster:
 *       Gestützte Fläche   Lage, Form und Masse, Randabstände
 *       Platte             Dicke, Überdeckung, Grösstkorn, Beton und Stahl
 *       Biegebewehrung     ⌀ und Abstand je Richtung, welche Lage aussen liegt
 *       Plattenrotation    Näherungsstufe; Spannweiten oder r_s und m_sd
 *       Einwirkung         V_d, die Flächenlast im Schnitt, k_e
 *       Durchstanzbewehrung  das System -- ancoPLUS, HALFEN HDB oder Bügel -- und c_v;
 *                        bemessen wird sie vom Werkzeug
 *
 * Gerechnet wird nichts: Nachweisschnitt, Rotation und Widerstand stehen
 * rechts in der Zusammenfassung, Grundriss und Leiste unter «Diagramme». Die Felder
 * mit Zeichen und Hinweisen kommen aus dem Kern, je Gruppe der Herleitung
 * (`katalog.vorgaben`, opencivil/durchstanzen/stelle.py); hier steht nur,
 * auf welcher Kachel eine Gruppe steht. Einheiten und Grenzen kommen aus dem
 * Katalog (`katalog.felder.durchstanz`), die Stellungen der Schalter ebenso
 * (`katalog.durchstanzen`) -- und mit ihnen, welche Felder der Kern je
 * Stellung liest: die Maske zeigt genau die. Bis 2026-11-20 standen die
 * Felder hier ein zweites Mal.
 */

import {
  beschreibung, erklaerung, feld, karte, materialwahl, panel, wahlBlock, wahlSchalter,
} from './bausteine.js';
import { bezeichnung, eingabegruppen } from './maske.js';
import { el } from './dom.js';
import { zeichenbereich } from './ds_zeichnung.js';
import { gruppenkapitel, kapitelFenster, kapitelPanel } from './kapitel.js';
import { t } from './sprache.js';
import { eintragAendern, katalog, stellung, stellungWort } from './zustand.js';

const HILFE = {
  platte: {
    zeilen: [
      [t('Decke'), t('die Zugbewehrung liegt über der Stütze oben')],
      [t('Bodenplatte'), t('die Bodenpressung drückt von unten: die Zugbewehrung liegt unten')],
    ],
  },
  stelle: {
    zeilen: [
      [t('Rand, Ecke'), t('der Plattenrand liegt unten, an der Ecke auch links; a ist der Abstand '
        + 'von der Stütze zum Rand')],
      [t('Wandende'), t('die Wand läuft nach rechts weiter; gezählt werden 1.5·d_v entlang der Wand')],
      [t('Wandecke'), t('die äussere Ecke zweier Wände, die nach rechts und oben laufen')],
    ],
    formel: 'u_0 = 2·(b_x + b_y) + π·d_v;  u = k_e · u_red',
  },
  bewehrung: {
    zeilen: [
      [t('Lage'), t('die Biegebewehrung auf der Zugseite über der Stütze')],
      [t('aussen'), t('welche Richtung näher am Rand liegt – sie hat das grössere d')],
      ['d', t('das Mittel der beiden Lagen; d_v = d, solange die Stütze nicht in die Platte reicht')],
    ],
    formel: 'd = (d_x + d_y) / 2',
  },
  rotation: {
    zeilen: [
      [t('Stufe 1'), t('m_sd/m_Rd = 1, für regelmässige Flachdecken mit 0.5 ≤ l_x/l_y ≤ 2')],
      [t('Stufe 2'), t('die Momente im Stützstreifen aus V_d und e_u, Gleichungen (62) bis (65); '
        + 'ebenfalls nur mit 0.5 ≤ l_x/l_y ≤ 2')],
      [t('Stufe 3'), t('r_s und m_sd aus einer Berechnung nach der Elastizitätstheorie; '
        + 'in ψ steht 1.2 statt 1.5')],
      ['l', t('die grössere der angrenzenden Spannweiten; r_s = 0.22·l')],
    ],
    formel: 'ψ = 1.5 · r_s/d · f_yd/E_s · (m_sd/m_Rd)^1.5',
  },
  einwirkung: {
    zeilen: [
      ['V_d', t('der Bemessungswert der Auflagerkraft')],
      ['q_d', t('Flächenlast, die innerhalb des Nachweisschnitts abgezogen wird: bei der Decke '
        + 'Eigengewicht und Nutzlast, bei der Bodenplatte die Bodenpressung – je als '
        + 'Bemessungswert')],
      ['k_e', t('die Näherung gilt für regelmässige Flachdecken; sonst aus der Exzentrizität')],
      ['e', t('wie weit die Auflagerkraft neben der Stützenachse angreift')],
    ],
    formel: 'V_Rd,c = k_r · τ_cd · d_v · u',
  },
  durchstanzbewehrung: {
    zeilen: [
      ['ancoPLUS', t('Doppelkopfanker auf Leisten; Typen, Höhen und Abstände nach dem Hersteller')],
      ['HALFEN HDB', t('Doppelkopfanker auf Leisten; Durchmesser nach dem Hersteller, Abstände '
        + 'nach Tabelle 21 wie bei Bügeln – in (70) die 2 der Norm, nicht die 3.5 des Herstellers')],
      [t('Bügel'), t('senkrechte Bügel um die Biegebewehrung; Durchmesser und Abstände nach Tabelle 21')],
      ['c_v', t('von der Oberfläche der Druckseite bis zum Kopf des Ankers oder zur Biegung des Bügels')],
      [t('Bemessung'), t('Durchmesser, Anzahl und Abstände wählt das Werkzeug selbst, wo es '
        + 'Durchstanzbewehrung braucht')],
    ],
    formel: 'V_Rd,s = ΣA_sw · k_e · σ_sd ≥ V_d − V_Rd,c',
  },
};

/** Die Gruppe der Vorgaben mit der Exzentrizität: eine eigene Karte, wo der Nachweis sie liest. */
const EXZENTRIZITAET = 'Exzentrizität der Auflagerkraft';

/** Die Lage der Stelle, wie der Katalog sie beschreibt. */
function lageVon(d) {
  return stellung(katalog('durchstanzen', 'lagen'), d.lage);
}

/**
 * Die Masse der gestützten Fläche nach der Vorlage des Katalogs für ihre
 * Lage und Form: «300×300 mm», «⌀400 mm» -- in der Liste und auf der Kachel.
 */
export function stellenmass(d) {
  return lageVon(d).kurz[d.form].replace(/\{(\w+)\}/g, (_, k) => d[k]);
}

/**
 * Was der Kern an dieser Stelle liest: die festen Felder, die Masse der Lage
 * in ihrer Form, die Felder der Näherungsstufe an dieser Lage und die von
 * k_e -- je aus dem Katalog.
 */
function gelesen(d) {
  const lage = lageVon(d);
  const ke = stellung(katalog('durchstanzen', 'ke'), d.ke);
  return new Set([...katalog('durchstanzen', 'fest'), ...lage.masse[d.form],
    ...lage.stufen[d.stufe], ...ke.eingaben]);
}

/**
 * Die Stelle, deren Art eben zwischen Decke und Bodenplatte umgeschaltet
 * wurde: bis zur nächsten Änderung sagt der Schalter, welche Zahlen jetzt
 * für die andere Seite gelten (Benutzer, 2026-11-19).
 */
let umgeschaltet = null;

function aenderer(d) {
  return (veraenderer) => eintragAendern(d.kennung, (x) => {
    const vorher = x.plattenart;
    veraenderer(x);
    umgeschaltet = x.plattenart !== vorher ? x.kennung : null;
  });
}

/**
 * Ein Schalter mit den Stellungen aus dem Katalog -- und, wo er es nennt,
 * je ihrem Sinnbild (sinnbilder.js): etwa, wo der Plattenrand liegt.
 */
function schalter(d, schluessel, liste, titel = '') {
  return wahlSchalter({
    werte: katalog('durchstanzen', liste).map((w) => ({
      wert: w.wert, beschriftung: w.beschriftung, titel: w.beschriftung, zeichen: w.zeichen,
    })),
    gewaehlt: d[schluessel],
    setzen: (w) => aenderer(d)((x) => { x[schluessel] = w; }),
    titel,
  });
}

function kopfPanel(d) {
  return panel({
    schluessel: 'durchstanzen/Stelle', titel: t('Durchstanzstelle'),
    zusatz: erklaerung(HILFE.platte.zeilen),
  }, [
    el('div.unterkapitel', {}, [
      bezeichnung(d, aenderer(d)),
      feld(t('Platte'), schalter(d, 'plattenart', 'plattenarten',
        t('Decke: Zug oben – Bodenplatte: Zug unten, gegen die Bodenpressung')), ''),
      umgeschaltet === d.kennung ? el('p.hinweis', {
        text: stellung(katalog('durchstanzen', 'plattenarten'), d.plattenart).umgeschaltet,
      }) : null,
      beschreibung(d, aenderer(d)),
    ]),
  ]);
}

/**
 * Das Zeichenfenster: Aussparungen und Plattenbereiche zeichnen, darunter
 * Stütze, Rand und Schnitte der letzten Rechnung.
 */
function grundrissPanel(d) {
  return panel({
    schluessel: 'durchstanzen/Grundriss', titel: t('Grundriss, Aussparungen und Bereiche'),
    zusatz: t('x nach rechts, y nach oben, mm'), breit: true,
  }, [zeichenbereich(d)]);
}

/** Das Wort einer Stellung, wie der Katalog es nennt: «Näherungsstufe 2». */
function wortVon(liste, wert) {
  return stellungWort(katalog('durchstanzen', liste), wert);
}

/**
 * Die Kacheln: je Gruppe der Vorgaben eine; welche Felder sie zeigt, sagt
 * der Kern. Die Exzentrizität steht im Fenster der Einwirkung, unter k_e,
 * das nach ihr fragt -- eine eigene Kachel erschiene hinter dem Fenster.
 */
function kapitel(d) {
  const aendern = aenderer(d);
  const vorgaben = eingabegruppen('durchstanz', d, aendern, { gelesen: gelesen(d) });
  const lage = lageVon(d);
  const exzentrizitaet = vorgaben.zeilen(EXZENTRIZITAET);
  const material = (schluessel, text) => materialwahl('durchstanz', d, schluessel, {
    text, setzen: (k) => aendern((x) => { x[schluessel] = k; }),
  });
  const [beton, stahl] = [material('beton', t('Beton')), material('stahl', t('Betonstahl'))];
  const kacheln = [
    gruppenkapitel(vorgaben, 'Gestützte Fläche', {
      zeichen: 'stuetze', wort: `${lage.beschriftung} ${stellenmass(d)}`, hilfe: HILFE.stelle,
      vor: [
        wahlBlock(t('Lage', {}, 'stuetze'), schalter(d, 'lage', 'lagen', t('Wo die gestützte Fläche in der Platte liegt'))),
        lage.hat_form ? feld(t('Form'), schalter(d, 'form', 'formen', t('Die Form der Stütze im Grundriss')), '')
          : null,
      ],
    }),
    gruppenkapitel(vorgaben, 'Platte', {
      zeichen: 'platte', werte: ['h'],
      nach: [beton.zeile, stahl.zeile],
      fehlt: beton.fehlt || stahl.fehlt,
    }),
    gruppenkapitel(vorgaben, 'Biegebewehrung', {
      zeichen: 'biegebewehrung', name: t('Biege\u00adbewehrung'), hilfe: HILFE.bewehrung,
      fenster: d.plattenart === 'bodenplatte' ? t('Biegebewehrung unten') : t('Biegebewehrung oben'),
      // Umbruch nur nach dem Komma: «x ⌀16@150,» und «y ⌀16@150» bleiben je beisammen.
      wort: `x\u00a0⌀${d.phi_x}@${d.s_x}, y\u00a0⌀${d.phi_y}@${d.s_y}`,
      nach: [feld(t('Aussen liegt'), wahlSchalter({
        werte: [{ wert: 'x', beschriftung: 'x' }, { wert: 'y', beschriftung: 'y' }],
        gewaehlt: d.aussen,
        setzen: (w) => aendern((x) => { x.aussen = w; }),
        titel: t('Welche Lage näher am Rand liegt'),
      }), '')],
    }),
    gruppenkapitel(vorgaben, 'Plattenrotation', {
      zeichen: 'rotation', name: t('Platten\u00adrotation'), wort: wortVon('stufen', d.stufe),
      hilfe: HILFE.rotation,
      vor: [wahlBlock(t('Näherungsstufe'), schalter(d, 'stufe', 'stufen', 'SIA 262:2025, 4.3.6.4.2'))],
    }),
    gruppenkapitel(vorgaben, 'Einwirkung', {
      zeichen: 'einwirkung', werte: ['V_d'], hilfe: HILFE.einwirkung,
      nach: [wahlBlock('k_e', schalter(d, 'ke', 'ke', 'SIA 262:2025, 4.3.6.2.4 und 4.3.6.2.5')),
        exzentrizitaet.length ? karte(vorgaben.titel(EXZENTRIZITAET), exzentrizitaet) : null],
    }),
    gruppenkapitel(vorgaben, 'Durchstanzbewehrung', {
      zeichen: 'durchstanzbewehrung', name: t('Durchstanz\u00adbewehrung'),
      wort: wortVon('systeme', d.system), hilfe: HILFE.durchstanzbewehrung,
      vor: [wahlBlock(t('System'), schalter(d, 'system', 'systeme',
        t('Woraus die Durchstanzbewehrung besteht, wo es eine braucht')))],
    }),
  ];
  vorgaben.vollstaendig();
  return [{ titel: '', kapitel: kacheln.filter(Boolean) }];
}

export function durchstanzEditor(d) {
  return [kopfPanel(d), grundrissPanel(d),
    kapitelPanel(d, kapitel(d), { schluessel: 'durchstanzen/Kapitel', titel: t('Eingaben') })];
}

/** Das offene Fenster einer Durchstanzstelle -- oder null. */
export function durchstanzFenster(d, schluessel) {
  return kapitelFenster(d, kapitel(d), schluessel);
}
