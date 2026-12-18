/**
 * grundbruch.js -- Mittlere Tafel: Eingaben eines Grundbruchs.
 *
 * Von oben nach unten:
 *
 *     Grundbruch   Bezeichnung und Beschreibung
 *     Eingaben     je eine Kachel mit Sinnbild und dem Wichtigsten
 *                  (Benutzer, 2026-11-25), ein Klick öffnet ihr Fenster:
 *                  Boden – drainiert oder undrainiert, drainiert mit dem
 *                  Abscheren –, Fundament – Rechteck oder Streifen –,
 *                  Gelände und Grundwasser, drainiert die Sohlreibung,
 *                  der Nachweis mit γ_R, die Einwirkungen: N_Ed normal
 *                  zur Sohle, T_Ed in ihrer Richtung, die Momente M_b und,
 *                  am Rechteck, M_L, je Kombination mit Schalter
 *
 * Gerechnet wird nichts: φ_eff, c_eff, γ_w und γ' – undrainiert s_u,d – unter
 * den Feldern des Bodens kommen aus der Lösung, die Widerstände rechts ebenso.
 *
 * DAS WASSER ist seit 2026-11-27 ein Material des Projekts, eine Flüssigkeit:
 * drainiert wählt der Boden sie aus der Liste, γ_w ist ihre Raumlast. Bis
 * dahin stand γ_w = 10 kN/m³ als Zahl unter den Feldern.
 *
 * DER BODEN ebenso, seit 2026-12-18: seine Raumlasten und seine Festigkeit
 * stehen am Material, hier nur seine Wahl, wie er trägt und die
 * Partialfaktoren. Bis dahin standen γ, φ'_k, c'_k und s_u,k hier.
 *
 * DIE FORM UND DAS ABSCHEREN seit 2026-12-18: am Streifen gelten die Zahlen
 * einer Kombination je Meter, ihre Einheiten sagt der Kern je Form
 * (`katalog.grundbruch.formen`). Aus den Momenten rechnet der Kern die
 * wirksamen Masse b' und L' und das Kippen; bis dahin gab man b' und L'
 * als b und L ein.
 *
 * WINKEL wie in Bild 9.2.15 des Kapitels: T zeigt zur Seite, auf der das
 * Gelände um β abfällt, und die Sohle steigt um α in Richtung von T an. Das
 * Bild der Situation rechts unter «Diagramme» zeigt beides.
 *
 * EINHEITEN UND GRENZEN kommen aus dem Katalog (`katalog.felder`): in
 * welcher Einheit der Kern eine Zahl meint, steht an ihrem Feld im Kern und
 * nur dort. Bis 2026-10-18 stand sie auch hier -- wich sie ab, galt eine
 * Zahl still um 10³ anders, als die Maske sagte. Die Kacheln mit ihren
 * Feldern, Zeichen und Hinweisen sind die Gruppen der Herleitung
 * (`katalog.vorgaben`, opencivil/geotechnik/fundament.py); bis 2026-11-20
 * standen sie hier ein zweites Mal.
 */

import {
  beschreibung, feld, materialname, materialwahl, panel, verhaltenSchalter, wahlSchalter,
} from './bausteine.js';
import { bezeichnung, eingabegruppen } from './maske.js';
import { el, zahlfeld } from './dom.js';
import { anfuegenKnopf, fallkopf, fallzeile } from './faelle.js';
import {
  gruppenkapitel, kapitelFenster, kapitelPanel, zeilenstand,
} from './kapitel.js';
import { span } from './mathe.js';
import {
  ausVorlage, eintragAendern, feldangabe, katalog, stellungWort, zustand,
} from './zustand.js';
import { t } from './sprache.js';

const HILFE = {
  boden: {
    zeilen: [
      ['φ_eff', t('arctan(tan φ\'_k / γ_φ) nach SIA 267:2013, 5.3.2.1; γ_φ nach 5.3.2.2, Tabelle 1')],
      ['c_eff', t('c\'_k / γ_c – die Kohäsion nur, wo sie dauerhaft wirkt (SIA 267:2013, 8.5.1.6)')],
      ['s_u,d', t('s_u,k / γ_cu, undrainiert; γ_cu nach SIA 267:2013, 5.3.2.2, Tabelle 1')],
      [t('Feinkörnig'), t('kurzzeitig undrainiert, langfristig drainiert: je ein Grundbruch für beide (SIA 267:2013, 8.5.1.5, 8.5.1.6)')],
      [t('Boden'), t('ein Boden aus den Materialien: seine Raumlasten und seine Festigkeit gelten unter dem Fundament')],
      ['γ, γ_g', t('die Raumlasten des Bodens über und unter dem Grundwasser; unter ihm zählt die gesättigte (Kap. 1.4)')],
      [t('Wasser'), t('drainiert: das Grundwasser, eine Flüssigkeit aus den Materialien; γ_w ist ihre Raumlast, beim Wasser 10 kN/m³')],
    ],
    formel: "γ' = γ_g − γ_w",
  },
  fundament: {
    zeilen: [
      ['b, L', t('b ist die kürzere Seite; die Masse des ganzen Fundaments – steht die Last ausmittig, rechnet das Werkzeug die wirksamen b\' und L\' aus den Momenten der Kombination')],
      [t('Streifen', {}, 'fundament'), t('so lang, dass die Enden nicht zählen: ohne L, Kräfte und Momente je Meter (Kap. 9.2.11)')],
      ['t', t('ab Oberkante Terrain bis zur Sohle')],
      ['α', t('Neigung der Sohle, positiv, wenn sie in Richtung von T ansteigt (Bild 9.2.15)')],
    ],
  },
  gelaende: {
    zeilen: [
      ['t₁', t('ab Oberkante Terrain bis zum höchsten Grundwasserspiegel')],
      ['β', t('Neigung des Geländes, positiv, wenn es auf der Seite von T abfällt')],
    ],
  },
  sohlreibung: {
    zeilen: [
      ['δ_k', t('k_δ · φ\'_k, höchstens 35° (SIA 267:2013, 8.4.1.1)')],
      [t('undrainiert'), t('gleitet das Fundament im Boden: T_Rd = A\' · s_u,d / γ_R, Gl. (32), A\' die wirksame Fläche – ohne Sohlreibung')],
    ],
    formel: 'tan δ_d = tan δ_k / γ_φ',
  },
  nachweis: {
    zeilen: [
      ['γ_R', t('teilt beide Widerstände; in der Regel 1.0 bis 1.2, 1.0 nur bei bewährten, zuverlässigen Verfahren (SIA 267:2013, 8.5.2.1) – die Tragfähigkeitsformel ist eine Näherung (Kap. 9.2.9)')],
      [t('Grundbruch'), 'N_Ed ≤ N_Rd = σ_f · b\' · L\' / γ_R (SIA 267:2013, 8.5.3.5)'],
      [t('Gleiten'), t('T_Ed ≤ T_Rd = N_Ed · tan δ_d / γ_R, undrainiert A\' · s_u,d / γ_R (SIA 267:2013, 8.5.2.2)')],
      [t('Kippen', {}, 'fundament'), t('|e| höchstens die Grenzausmitte, die doppelte Kernweite; ein Grenzzustand Typ 1 – die Kombination dafür nach Typ 1 bilden (SIA 267:2013, 8.5.3.6; SIA 260:2013, Tabelle 1)')],
    ],
  },
  einwirkungen: {
    zeilen: [
      ['N_Ed', t('normal zur Sohle, Druck positiv; das günstige Eigengewicht von Fundament und Hinterfüllung mit γ_G,inf = 1.0 (SIA 267:2013, 8.5.2.4)')],
      ['T_Ed', t('in der Sohle, zur Seite, auf der das Gelände abfällt')],
      ['M_b, M_L', t('an der Sohle, um die Längs- und die Querachse: e = M / N_Ed schiebt die Last aus der Mitte, gerechnet wird auf b\' = b − 2·|e_b| und L\' = L − 2·|e_L| (SIA 267:2013, Figur 4; Kap. 9.2.11); am Streifen nur M_b')],
    ],
    formel: 'δ_R = arctan(T_Ed / N_Ed)',
  },
};

/**
 * Die Bemessungswerte des Bodens, wie der Kern sie gerechnet hat -- oder
 * nichts. Ging die letzte Rechnung nicht, gehören sie zur Eingabe davor:
 * dann stehen sie blass und sagen es (bis 2026-11-19 ohne Kennzeichen).
 */
function bemessungswerte(g) {
  const ids = zustand.loesung?.zuordnung?.grundbrueche?.[g.kennung]?.werte;
  const werte = zustand.loesung?.werte || {};
  const gerechnet = ['phi_eff', 'c_eff', 's_u_d', 'gamma_w', 'gamma_auftrieb']
    .map((k) => werte[ids?.[k]]).filter(Boolean);
  if (!gerechnet.length) return null;
  const alt = Boolean(zustand.rechenfehler);
  return el(alt ? 'p.gb-bemessung.ist-ohne-wirkung' : 'p.gb-bemessung', {}, [
    ...gerechnet.flatMap((w, i) => [
      i ? el('span.gb-trenner', { text: '·' }) : null,
      span(`${w.symbol} = ${w.latex}`),
    ]),
    alt ? el('span.gb-trenner', { text: t('· aus der Rechnung davor') }) : null,
  ]);
}

function kopfPanel(g) {
  const aendern = (veraenderer) => eintragAendern(g.kennung, veraenderer);
  return panel({ schluessel: 'grundbruch/Situation', titel: t('Grundbruch') }, [
    el('div.unterkapitel', {}, [bezeichnung(g, aendern), beschreibung(g, aendern)]),
  ]);
}

/** Ob das Fundament ein Streifen ist: ohne L, alles je Meter. */
const istStreifen = (g) => g.form === 'streifen';

/**
 * Die Zahlen einer Kombination, in der Folge der Spalten: am Streifen ohne
 * M_L -- er hat keine Länge.
 */
const ZAHLEN = [
  ['N_Ed', 'N_{Ed}', t('Normal zur Sohle, Druck positiv')],
  ['T_Ed', 'T_{Ed}', t('In der Sohle, zur Seite, auf der das Gelände abfällt')],
  ['M_b', 'M_b', t('Um die Längsachse: schiebt die Last quer, e_b = M_b / N_Ed')],
  ['M_L', 'M_L', t('Um die Querachse: schiebt die Last längs, e_L = M_L / N_Ed')],
];
const zahlenVon = (g) => ZAHLEN.filter(([s]) => s !== 'M_L' || !istStreifen(g));

/**
 * Die Einheit einer Zahl der Kombination, wie der Kern sie je Form meint:
 * am Streifen je Meter, kN/m und kNm/m (`katalog.grundbruch.formen`).
 */
function einheitVon(g, schluessel) {
  const form = katalog('grundbruch', 'formen').find((f) => f.wert === g.form);
  return form?.einheiten?.[schluessel] ?? feldangabe('grundbruchkombination', schluessel).einheit;
}

function kombinationZeile(g, i) {
  const k = g.kombinationen[i];
  const aendern = (veraenderer) => eintragAendern(g.kennung, (x) => veraenderer(x.kombinationen[i]));
  const zahl = (schluessel, titel) => zahlfeld({
    wert: k[schluessel], schritt: 10, angabe: feldangabe('grundbruchkombination', schluessel),
    titel, leer: 0, beiAenderung: (v) => aendern((x) => { x[schluessel] = v; }),
  });
  return fallzeile({
    fall: k, aendern, was: t('Kombination'), nameTitel: t('Bezeichnung der Kombination'),
    zahlen: zahlenVon(g).map(([schluessel, , titel]) => zahl(schluessel, titel)),
    entfernenTitel: t('Kombination entfernen'),
    entfernen: () => eintragAendern(g.kennung, (x) => { x.kombinationen.splice(i, 1); }),
  });
}

/** Die Kombinationen: je eine Zeile, darunter der Knopf für eine weitere. */
const EINWIRKUNGEN = {
  schluessel: 'kombinationen',
  name: t('Einwirkungen'), titel: t('Einwirkungen'),
  hilfe: HILFE.einwirkungen,
  inhalt: (g) => [el('div.unterkapitel', {}, [
    g.kombinationen.length
      ? fallkopf(zahlenVon(g).map(([s, zeichen]) => [zeichen, einheitVon(g, s)]))
      : el('div.leer', { text: t('Ohne Kombination kein Nachweis.') }),
    ...g.kombinationen.map((_, i) => kombinationZeile(g, i)),
    anfuegenKnopf(t('Kombination'), (name) => eintragAendern(g.kennung, (x) => {
      x.kombinationen.push(ausVorlage('grundbruchkombination', { name: name(x.kombinationen) }));
    })),
  ])],
  stand: (g) => zeilenstand(g.kombinationen, (n) => t('{n} {n:Kombination|Kombinationen}', { n }), t('keine Kombination')),
};

/**
 * Die Kacheln: je Gruppe der Vorgaben eine, dazu die Einwirkungen. Welche
 * Felder das Verhalten liest, sagt der Kern (Benutzer, 2026-11-19: was
 * nicht gilt, steht nicht da) -- bis dahin hiess φ = 0 undrainiert.
 * Undrainiert hat die Sohlreibung nichts zu zeigen und keine Kachel, und
 * das Wasser wirkt nicht -- dort gelten totale Spannungen; das sagt der
 * Kern am Feld.
 */
function kapitel(g) {
  const aendern = (veraenderer) => eintragAendern(g.kennung, veraenderer);
  const vorgaben = eingabegruppen('grundbruch', g, aendern);
  const wasser = materialwahl('grundbruch', g, 'wasser', {
    text: t('Wasser'), titel: t('Das Grundwasser: seine Raumlast ist γ_w'),
    setzen: (w) => aendern((x) => { x.wasser = w; }),
  });
  const boden = materialwahl('grundbruch', g, 'boden', {
    text: t('Boden'),
    titel: t('Der Boden unter dem Fundament – seine Raumlasten und seine Festigkeit gelten hier'),
    setzen: (w) => aendern((x) => { x.boden = w; }),
  });
  // Wie der Boden bricht, nur drainiert: undrainiert gibt es keinen
  // Reibungswinkel, den das örtliche Abscheren mindern könnte.
  const drainiert = g.verhalten === 'drainiert';
  const oertlich = drainiert && g.abscheren === 'oertlich';
  const abscheren = drainiert ? [
    feld(t('Abscheren'), wahlSchalter({
      werte: katalog('grundbruch', 'abscheren'), gewaehlt: g.abscheren,
      setzen: (w) => aendern((x) => { x.abscheren = w; }),
      titel: t('Wie der Boden unter dem Fundament bricht'),
    }), ''),
    oertlich ? null : el('p.hinweis', { text: katalog('grundbruch', 'hinweis_abscheren') }),
  ] : [];
  const kacheln = [
    gruppenkapitel(vorgaben, 'Boden', {
      zeichen: 'boden', hilfe: HILFE.boden,
      wort: [materialname('boden', g.boden), stellungWort(katalog('verhalten'), g.verhalten),
        oertlich ? t('örtliches Abscheren') : null],
      vor: [boden.zeile, feld(t('Verhalten'), verhaltenSchalter(g.verhalten,
        (w) => aendern((x) => { x.verhalten = w; })), ''), ...abscheren],
      nach: [wasser?.zeile, bemessungswerte(g)],
      fehlt: boden.fehlt || wasser?.fehlt || '',
    }),
    gruppenkapitel(vorgaben, 'Fundament', {
      zeichen: 'fundament', werte: ['b', 'L'], hilfe: HILFE.fundament,
      wort: istStreifen(g) ? stellungWort(katalog('grundbruch', 'formen'), g.form) : '',
      vor: [feld(t('Form'), wahlSchalter({
        werte: katalog('grundbruch', 'formen'), gewaehlt: g.form,
        setzen: (w) => aendern((x) => { x.form = w; }),
        titel: t('Rechteck b × L, oder ein Streifen, gerechnet je Meter'),
      }), '')],
    }),
    gruppenkapitel(vorgaben, 'Gelände und Grundwasser', {
      zeichen: 'gelaende', werte: ['t1', 'beta'], hilfe: HILFE.gelaende,
    }),
    gruppenkapitel(vorgaben, 'Sohlreibung', {
      zeichen: 'sohlreibung', werte: ['delta_faktor'], hilfe: HILFE.sohlreibung,
    }),
    gruppenkapitel(vorgaben, 'Nachweis', {
      zeichen: 'gb-nachweis', werte: ['gamma_R'], hilfe: HILFE.nachweis,
    }),
    EINWIRKUNGEN,
  ];
  vorgaben.vollstaendig();
  return [{ titel: '', kapitel: kacheln.filter(Boolean) }];
}

export function grundbruchEditor(g) {
  return [kopfPanel(g),
    kapitelPanel(g, kapitel(g), { schluessel: 'grundbruch/Kapitel', titel: t('Eingaben') })];
}

/** Das offene Fenster eines Grundbruchs -- oder null. */
export function grundbruchFenster(g, schluessel) {
  return kapitelFenster(g, kapitel(g), schluessel);
}
