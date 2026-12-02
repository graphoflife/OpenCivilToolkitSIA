/**
 * bo_zeichnung.js -- das Zeichenfenster einer Böschung: Adapter und Seitenleiste.
 *
 * Gezeichnet wird die Böschung im Schnitt, in Metern, x nach rechts und y
 * nach oben: je Schicht die Linie ihrer Oberkante, als Linienzug Punkt um
 * Punkt von einem Rand des Schnitts zum anderen, und der
 * Grundwasserspiegel ebenso -- dazu, für eine rasche Absenkung, der Spiegel,
 * wie das Wasser danach steht. Senkrecht springen darf eine Linie, zurück
 * laufen nicht -- das sagt der Kern. Alles hängt an Knoten (`verbunden`):
 * wer den Fuss der Böschung verschiebt, verschiebt ihn in jeder Linie, die
 * durch ihn geht.
 *
 * DER BODEN steht an der Schicht: wählt man ihre Linie, zeigt die Leiste
 * ihr Verhalten -- drainiert oder undrainiert -- und darunter die Werte, die
 * dieses liest (`katalog.boeschung.boden`); vor dem Zeichnen dieselben
 * Felder für die nächste Schicht.
 *
 * DER GLEITKREIS: ein Klick setzt seinen Mittelpunkt, an einen Knoten oder
 * an eine freie Stelle, und der neue Kreis ist gewählt; seinen Radius gibt
 * das Feld r in der Leiste -- vor dem Klick für den nächsten Kreis, danach
 * für den gewählten. Ein Schalter macht aus ihm einen, der ausschliesst:
 * er wird nicht nachgewiesen, sein Gleitkörper begrenzt die Suche.
 *
 * DAS GLEITPOLYGON: eine Gleitfläche als Linienzug, Punkt um Punkt, etwa
 * längs einer weichen Schicht; beide Enden auf oder über dem Gelände.
 * Gerechnet wird es nach Janbu, Felder hat es keine.
 *
 * DAS SUCHRASTER: ein Viereck aus zwei Ecken -- oder Ecke um Ecke --, darin
 * die Mittelpunkte der Kreise; ihre Zahl, die Radien und t_min gibt die
 * Leiste, dazu zwei Schalter: ob vom ungünstigsten Kreis aus weiter
 * gesucht wird und ob von ihm aus ein Gleitpolygon. Den Kreis, den es
 * fand, schliesst ein Knopf dort aus: er legt einen Gleitkreis an, der
 * ausschliesst, so wie der Kern ihn vorschlägt (`ausschluss`,
 * boeschungsdaten.py) -- gerechnet wird er nicht hier.
 *
 * DIE LAST: eine Strecke von einem Ende zum anderen; sie liegt lotrecht auf
 * dem Gelände zwischen deren x, mit q und ihrer Art -- ständig oder
 * veränderlich. DIE WAND: eine Strecke, ihr oberes Ende ist ihr Kopf; ihr
 * Widerstand gerechnet, aus M_Rd und V_Rd, oder von Hand. DER ANKER: eine
 * Strecke vom Kopf bis zum Ende seines Verankerungskörpers, mit seinen
 * Werten nach SIA 267. Gewählt sagt die Leiste bei Wand und Anker, welche
 * Gleitkörper sie halten und mit wie viel -- so, wie der Kern es fand.
 *
 * WAS DER KERN SAGT:
 * Anfrage `boeschung_zeichnung`: die Meldungen, je Schicht ihre Fläche --
 * wie weit sie hinunter reicht, weiss nur er --, je Gleitkreis und
 * Gleitpolygon sein Gleitkörper mit F und je Suchraster sein Farbfeld, der
 * Kreis, den es fand, und das Gleitpolygon seiner Polygonsuche. Sie gelten
 * nur, solange die Zeichnung dieselbe ist, nach der gefragt wurde; bis die
 * nächste Antwort da ist, stehen sie blass.
 *
 * Das Bild steht in `bo_bild.js`. Gerechnet wird hier nichts; Einheiten und
 * Grenzen der Felder sagt der Kern (`katalog.felder`).
 */

import { api } from './api.js';
import {
  VAR, mitVar, verhaltenSchalter, wahlBlock, wahlSchalter,
} from './bausteine.js';
import { zahlText } from './cad_ansicht.js';
import {
  auswahlEigenschaften, cadApp, cadBereichMitListe, jaNein, meldungenJe, meldungszeilen, teilname, umrissVon,
  vorgabe, zahlfeldMitVar, zugleich,
} from './cad_app.js';
import { rechteckBefehl } from './cad_befehle.js';
import { cadZeile, schalterzeile } from './cad_palette.js';
import { boeschung, kreisText } from './bo_bild.js';
import { el } from './dom.js';
import {
  eintragVon, feldangabe, katalog, zustand,
} from './zustand.js';

/** Was die Arten heissen, je Liste -- einzeln und mehrere. */
const NAMEN = {
  gleitkreise: ['Gleitkreis', 'Gleitkreise'],
  polygone: ['Gleitpolygon', 'Gleitpolygone'],
  grundwasser: ['Grundwasserspiegel', 'Grundwasserspiegel'],
  absenkung: ['Absenkung', 'Absenkungen'],
  schichten: ['Schicht', 'Schichten'],
  raster: ['Suchraster', 'Suchraster'],
  lasten: ['Last', 'Lasten'],
  waende: ['Wand', 'Wände'],
  anker: ['Anker', 'Anker'],
};

/**
 * Die Arten der Böschung, ihre Vorsilben vom Kern (`VORSILBEN` in
 * opencivil/projekt/boeschung.py). Der Gleitkreis zuerst: ein Klick auf
 * seinen Mittelpunkt wählt ihn, auch wo dieser auf einer Linie liegt.
 * Lasten, Wände, Anker, das Gleitpolygon, der Grundwasserspiegel und die
 * Absenkung vor den Schichten: liegen sie auf einer ihrer Linien, trifft
 * ein Klick sie.
 * Das Suchraster zuletzt: eine Fläche trifft ein Klick nur, wo kein Punkt
 * und keine Linie liegt.
 */
function arten() {
  const vorsilben = katalog('boeschung', 'vorsilben');
  return [['gleitkreise', 'punkt'], ['lasten', 'linie'], ['waende', 'linie'], ['anker', 'linie'],
    ['polygone', 'zug'], ['grundwasser', 'zug'], ['absenkung', 'zug'], ['schichten', 'zug'], ['raster', 'flaeche']]
    .map(([liste, form], rang) => ({
      liste, form, rang, vorsilbe: vorsilben[liste], heisst: NAMEN[liste][0], mehrzahl: NAMEN[liste][1],
    }));
}

/** Meter und ein Raster bis 5 m: ein Hang ist grösser als eine Wand. */
const EINSTELLUNG = {
  werkzeuge: [
    { name: 'schicht', text: 'Schicht', zeichen: 'cad-schicht', taste: 's', form: 'zug',
      titel: 'Schicht – die Linie ihrer Oberkante, Punkt um Punkt von einem Rand des Schnitts zum anderen; '
        + 'die oberste ist das Gelände' },
    { name: 'grundwasser', text: 'Grundwasser', zeichen: 'cad-grundwasser', taste: 'w', form: 'zug',
      titel: 'Grundwasser – der Spiegel, Punkt um Punkt von einem Rand des Schnitts zum anderen' },
    { name: 'absenkung', text: 'Absenkung', zeichen: 'cad-absenkung', taste: 'n', form: 'zug',
      titel: 'Absenkung – der Spiegel nach einer raschen Absenkung, Punkt um Punkt von Rand zu Rand, '
        + 'nirgends höher als das Grundwasser' },
    { name: 'gleitkreis', text: 'Gleitkreis', zeichen: 'cad-gleitkreis', taste: 'g', form: 'knoten',
      titel: 'Gleitkreis – seinen Mittelpunkt setzen; den Radius gibt das Feld r in der Leiste' },
    { name: 'gleitpolygon', text: 'Gleitpolygon', zeichen: 'cad-gleitpolygon', taste: 'p', form: 'zug',
      titel: 'Gleitpolygon – die Gleitfläche Punkt um Punkt, etwa längs einer weichen Schicht; gerechnet '
        + 'nach Janbu. Beide Enden auf oder über dem Gelände' },
    { name: 'raster', text: 'Suchraster', zeichen: 'cad-raster', taste: 'r', form: 'polygon',
      befehl: rechteckBefehl('raster'),
      titel: 'Suchraster – ein Viereck aus zwei Ecken, darin die Mittelpunkte der Kreise; '
        + 'ihre Zahl und die Radien gibt die Leiste' },
    { name: 'last', text: 'Last', zeichen: 'cad-gelaendelast', taste: 'l', form: 'linie',
      titel: 'Last – von einem Ende zum anderen; sie liegt lotrecht auf dem Gelände zwischen ihnen, '
        + 'q und ihre Art gibt die Leiste' },
    { name: 'wand', text: 'Wand', zeichen: 'cad-baugrubenwand', taste: 'b', form: 'linie',
      titel: 'Wand – etwa ein Baugrubenabschluss, vom Kopf zum Fuss; ihren Widerstand gibt die Leiste' },
    { name: 'anker', text: 'Anker', zeichen: 'cad-anker', taste: 'a', form: 'linie',
      titel: 'Anker – vom Kopf bis zum Ende seines Verankerungskörpers; seine Werte gibt die Leiste' },
    { name: 'knoten', text: 'Knoten', zeichen: 'cad-knoten', taste: 'k', form: 'knoten' },
  ],
  einheit: 'm',
  raster: { stufen: [0.1, 0.25, 0.5, 1, 2, 5], vorgabe: 0.5 },
  stellen: 2,
  massstab: [0.2, 20000],
  verbunden: true,
};

/** Welche Liste ein Werkzeug füllt -- der Knoten keine. */
const LISTE_VON = {
  schicht: 'schichten', grundwasser: 'grundwasser', absenkung: 'absenkung', gleitkreis: 'gleitkreise',
  gleitpolygon: 'polygone', raster: 'raster', last: 'lasten', wand: 'waende', anker: 'anker',
};

/** Um wie viel die Pfeile eines Feldes des Bodens die Zahl ändern. */
const SCHRITT = {
  gamma: 0.5, gamma_g: 0.5, phi_k: 1, c_k: 1, s_u: 5,
};

/** Was beim Darüberfahren über einem Feld des Bodens steht, wo sein Name nicht alles sagt. */
const TITEL = { gamma: 'Über dem Grundwasserspiegel, feucht', gamma_g: 'Unter dem Grundwasserspiegel' };

// ===========================================================================
// Das Fenster einer Böschung
// ===========================================================================

/** Die Zeichenfenster der Böschungen, je Kennung eines (cad_app.js); ihr Zustand hängt als `a.bo` daran. */
const fensterVon = cadApp('bo', adapter, (a) => { a.bo = a.adapter.bo; });

/** Das Zeichenfenster einer Böschung, samt der Liste darunter. Die Tafel ruft das bei jedem Neubau. */
export function zeichenbereich(eintrag, listeBauen) {
  return cadBereichMitListe(fensterVon(eintrag.kennung), listeBauen);
}

/** Was die Werkzeuge als Nächstes anlegen, je Liste: die Vorlage des Kerns. */
function vorgabenNeu() {
  const vorlage = (klasse) => structuredClone(katalog('vorlagen', klasse));
  return {
    schichten: vorlage('boeschungsschicht'),
    grundwasser: vorlage('grundwasser'),
    absenkung: vorlage('absenkung'),
    gleitkreise: vorlage('gleitkreis'),
    polygone: vorlage('gleitpolygon'),
    raster: vorlage('suchraster'),
    lasten: vorlage('boeschungslast'),
    waende: vorlage('boeschungswand'),
    anker: vorlage('boeschungsanker'),
  };
}

/**
 * Was der Adapter einer Böschung über die gemeinsame Grundlage hinaus weiss
 * (cad_app.js). Den Kern fragt er nach der Zeichnung (Anfrage
 * `boeschung_zeichnung`).
 */
function adapter(kennung) {
  const bo = { kennung, vorgaben: vorgabenNeu(), vorsilben: katalog('boeschung', 'vorsilben') };
  return {
    bo,
    einstellung: EINSTELLUNG,
    achsen: ['x', 'y'],
    arten: arten(),
    name: teilname,
    neuText: (a, werkzeug) => EINSTELLUNG.werkzeuge.find((w) => w.name === werkzeug)?.text || '',
    punktAnlegen,
    linieAnlegen,
    zugAnlegen: listeAnlegen,
    flaecheAnlegen: listeAnlegen,
    zeichnen,
    umriss: () => umrissVon((eintragVon(kennung)?.knoten || []).map((k) => [k.x, k.y]), [[0, 0], [30, 15]]),
    fragen: () => api.boeschungZeichnung(zustand.projekt, kennung),
    nehmen: (_, antwort) => antwort.uebersicht,
    eigenschaften,
    neuEigenschaften,
  };
}

/** Ein neuer Eintrag der Liste nach der Vorlage seines Werkzeugs, an den Knoten `orte` -- seine Kennung. */
function anlegen(a, z, liste, orte) {
  const kennung = a.modell.naechsteKennung(z, a.bo.vorsilben[liste]);
  z[liste].push({ ...structuredClone(a.bo.vorgaben[liste]), kennung, ...orte });
  return kennung;
}

/** Ein Gleitkreis um den Knoten, gewählt -- ein Klick mit dem Werkzeug «Knoten» legt nur ihn an. */
function punktAnlegen(a, z, knoten, werkzeug) {
  return werkzeug === 'gleitkreis' ? anlegen(a, z, 'gleitkreise', { knoten }) : null;
}

/** Eine Strecke wird eine Last, eine Wand oder ein Anker -- nach der Vorlage des Werkzeugs. */
function linieAnlegen(a, z, von, bis, werkzeug) {
  return anlegen(a, z, LISTE_VON[werkzeug], { von, bis });
}

/**
 * Ein Linienzug wird eine Schicht, ein Grundwasserspiegel, eine Absenkung
 * oder ein Gleitpolygon, ein Viereck ein Suchraster -- nach der Vorlage
 * des Werkzeugs.
 */
function listeAnlegen(a, z, knoten, werkzeug) {
  return anlegen(a, z, LISTE_VON[werkzeug], { knoten });
}

/**
 * Die Böschung, darüber rot, was der Kern an einer Linie, einem Kreis oder
 * einem Polygon beanstandet -- mit den Flächen und Gleitkörpern der letzten
 * Antwort, blass, solange sie zu einer früheren Zeichnung gehört.
 */
function zeichnen(a, g) {
  const z = eintragVon(a.bo.kennung);
  if (!z) return;
  const { antwort } = a.adapter.kern;
  g.append(boeschung(a.v, z, {
    ...meldungenJe(a), flaechen: antwort?.flaechen || [], koerper: antwort?.koerper || [],
    raster: antwort?.raster || [], ausgeschlossen: antwort?.ausgeschlossen || [], lasten: antwort?.lasten || [],
    alt: antwort?.fassung !== zustand.fassung, worte: WORTE, gewaehlt: (k) => a.auswahl.has(k),
  }));
}

/** Was der Kern zum Gleitkreis oder Gleitpolygon `kennung` sagt -- null, solange er keinen Gleitkörper hat. */
export function koerperVomKern(a, kennung) {
  return a.adapter.kern.antwort?.koerper?.find((k) => k.name === kennung) || null;
}

/** Was der Kern zum Suchraster `kennung` sagt -- null vor seiner ersten Antwort. */
export function rasterVomKern(a, kennung) {
  return a.adapter.kern.antwort?.raster?.find((r) => r.name === kennung) || null;
}

/**
 * Die Gleitkörper der letzten Antwort, die nachgewiesen werden: die der
 * Kreise und Polygone von Hand und die der Suchraster mit ihrer
 * Polygonsuche.
 */
function koerperDesKerns(a) {
  const antwort = a.adapter.kern.antwort;
  return [...(antwort?.koerper || []),
    ...(antwort?.raster || []).flatMap((r) => [r.kreis, r.polygon]).filter(Boolean)];
}

/** Wie eine Stellung eines Schalters der Böschung heisst, in den Worten des Kerns. */
const stellungWort = (liste, wert) => katalog('boeschung', liste).find((x) => x.wert === wert)?.beschriftung ?? wert;

/** Wie das Bild einen Boden, eine Last und eine Wand beschreibt (bo_bild.js). */
export const WORTE = {
  boden: (s) => bodenText(s),
  lastart: (w) => stellungWort('lastarten', w),
  widerstand: (w) => stellungWort('wandwiderstaende', w),
};

// ===========================================================================
// Der Boden einer Schicht
// ===========================================================================

/** Welche Werte der Boden mit diesem Verhalten liest, in der Folge des Kerns. */
const werteVon = (verhalten) => katalog('boeschung', 'boden')[verhalten] || [];

/**
 * Der Boden einer Schicht in Worten, mit den Zeichen und Einheiten des
 * Kerns: «drainiert, γ = 20 kN/m³, γ_g = 21 kN/m³, φ'_k = 30°, c'_k = 0 kPa»
 * -- nur die Werte, die ihr Verhalten liest; Grad ohne Abstand, wie auf
 * den Kacheln (kapitel.js). Ebenso der eines Hangs, mit `klasse` «hang».
 */
export function bodenText(s, klasse = 'boeschungsschicht') {
  const verhalten = katalog('verhalten').find((v) => v.wert === s.verhalten)?.beschriftung ?? s.verhalten;
  return [verhalten, ...werteVon(s.verhalten).map((feld) => {
    const angabe = feldangabe(klasse, feld);
    return `${angabe.zeichen} = ${zahlText(s[feld], 1)}${angabe.einheit === '°' ? '' : ' '}${angabe.einheit}`;
  })].join(', ');
}

/**
 * Wogegen ein Feld mehrerer gewählter Schichten prüft: gegen die Zahl, die
 * alle zugleich einhalten -- die kleinste, wo ein anderes Feld es nach oben
 * begrenzt (`bis_feld`), die grösste, wo nach unten (`ab_felder`). So weist
 * schon das Feld γ eine Zahl über einem der γ_g ab.
 */
function nebenDer(angabe, gewaehlt) {
  const je = (feld, f) => ({ [feld]: f(...gewaehlt.map((e) => e[feld])) });
  return Object.assign({}, angabe.bis_feld ? je(angabe.bis_feld.feld, Math.min) : {},
    ...(angabe.ab_felder || []).map((g) => je(g.feld, Math.max)));
}

/**
 * Die Felder des Bodens, für die Vorlage des Werkzeugs wie für gewählte
 * Schichten (`gewaehlt`): das Verhalten, darunter die Werte, die es liest --
 * bei verschiedenem Verhalten nur die, die alle lesen. Der Hang einer
 * unendlich langen Böschung (bo_hang.js) hat dieselben, unter `klasse`
 * «hang»: sein Boden sieht aus wie der einer Schicht.
 */
export function bodenFelder(gewaehlt, wert, setzen, klasse = 'boeschungsschicht') {
  const verhalten = wert('verhalten');
  const felder = verhalten === VAR
    ? werteVon(gewaehlt[0].verhalten).filter((f) => gewaehlt.every((s) => werteVon(s.verhalten).includes(f)))
    : werteVon(verhalten);
  return [
    wahlBlock('Verhalten', verhaltenSchalter(verhalten, setzen('verhalten'))),
    ...felder.map((feld) => {
      const angabe = feldangabe(klasse, feld);
      return cadZeile(angabe.zeichen, zahlfeldMitVar({
        wert: wert(feld), schritt: SCHRITT[feld], angabe, titel: TITEL[feld] || angabe.heisst,
        neben: nebenDer(angabe, gewaehlt), beiAenderung: setzen(feld),
      }), angabe.einheit || '');
    }),
  ];
}

// ===========================================================================
// Die Seitenleiste
// ===========================================================================

/** Das Feld r der Gleitkreise, für die Vorlage des Werkzeugs wie für gewählte Kreise. */
function radiusFelder(_, wert, setzen) {
  const angabe = feldangabe('gleitkreis', 'r');
  return [cadZeile(angabe.zeichen, zahlfeldMitVar({
    wert: wert('r'), schritt: 0.5, angabe, titel: 'Der Radius um den Mittelpunkt', beiAenderung: setzen('r'),
  }), angabe.einheit || '')];
}

/** Die Felder eines Suchrasters, je mit dem Schritt seiner Pfeile. */
const RASTERFELDER = [['n_x', 1], ['n_y', 1], ['r_min', 0.5], ['r_max', 0.5], ['n_r', 1], ['t_min', 0.1]];

/**
 * Die Felder der Suchraster, für die Vorlage des Werkzeugs wie für gewählte
 * Raster: die Zahl der Mittelpunkte, die Radien, t_min, ob gesucht wird und
 * ob ein Gleitpolygon.
 */
function rasterFelder(gewaehlt, wert, setzen) {
  return [
    ...RASTERFELDER.map(([feld, schritt]) => {
      const angabe = feldangabe('suchraster', feld);
      return cadZeile(angabe.zeichen, zahlfeldMitVar({
        wert: wert(feld), schritt, angabe, titel: angabe.heisst, neben: nebenDer(angabe, gewaehlt),
        beiAenderung: setzen(feld),
      }), angabe.einheit || '');
    }),
    schalterzeile('Suche', jaNein(wert('suchen'), setzen('suchen'),
      'Ob vom ungünstigsten Kreis des Rasters aus Mittelpunkt und Radius verschoben werden, '
      + 'bis kein Kreis daneben ungünstiger ist')),
    schalterzeile('Polygon', jaNein(wert('polygon'), setzen('polygon'),
      'Ob vom ungünstigsten Kreis aus auch ein Gleitpolygon gesucht wird, nach Janbu – in geschichtetem '
      + 'Boden lässt SIA 267, 14.4.3.4 Kreise allein nicht gelten')),
  ];
}

/** Ein Zahlenfeld des Eintrags der Klasse `klasse`, mit Zeichen, Einheit und Grenzen des Kerns. */
export function zahlzeile(klasse, feld, schritt, wert, setzen, titel = '') {
  const angabe = feldangabe(klasse, feld);
  return cadZeile(angabe.zeichen, zahlfeldMitVar({
    wert: wert(feld), schritt, angabe, titel: titel || angabe.heisst, beiAenderung: setzen(feld),
  }), angabe.einheit || '');
}

/** Die Felder der Lasten: q und ihre Art. */
function lastFelder(_, wert, setzen) {
  const art = wert('art');
  return [
    zahlzeile('boeschungslast', 'q', 5, wert, setzen, 'Lotrecht, gleichmässig verteilt, je m² Grundriss'),
    wahlBlock('Art', wahlSchalter({
      werte: mitVar(katalog('boeschung', 'lastarten'), art), gewaehlt: art, setzen: setzen('art'),
      titel: 'Wie lange die Last liegt – und so, wie sie zählt',
    })),
  ];
}

/**
 * Die Felder der Wände: ihr Widerstand, darunter die Werte, die er liest
 * (`katalog.boeschung.wand`) -- bei verschiedenem keine.
 */
function wandFelder(_, wert, setzen) {
  const widerstand = wert('widerstand');
  return [
    wahlBlock('Widerstand', wahlSchalter({
      werte: mitVar(katalog('boeschung', 'wandwiderstaende'), widerstand), gewaehlt: widerstand,
      setzen: setzen('widerstand'), titel: 'Woher der Widerstand der Wand gegen einen Gleitkörper kommt',
    })),
    ...(katalog('boeschung', 'wand')[widerstand] || []).map((feld) => zahlzeile('boeschungswand', feld, 10, wert,
      setzen)),
  ];
}

/** Die Felder der Anker, je mit dem Schritt seiner Pfeile und, wo es hilft, einem eigenen Titel. */
const ANKERFELDER = [
  ['P_0', 10, 'Die Festsetzkraft, mit der der Anker vorgespannt wird'],
  ['gamma_A', 0.05, 'In der Regel 0.8 bis 1.1 (SIA 267, Gl. (59)): wie viel von P_0 im Grenzzustand im Anker steckt'],
  ['R_k', 10, 'Der Tragwiderstand, charakteristisch – der kleinere von innerem und äusserem'],
  ['gamma_M', 0.05, 'Nie unter 1.35 (SIA 267, Gl. (57))'],
  ['abstand', 0.25, 'Wie weit die Anker einer Reihe auseinander liegen, quer zum Schnitt'],
  ['l_v', 0.5, 'Wie lang sein Verankerungskörper ist: das letzte Stück des Ankers'],
];

/** Die Felder der Anker -- siehe `ANKERFELDER`. */
function ankerFelder(_, wert, setzen) {
  return ANKERFELDER.map(([feld, schritt, titel]) => zahlzeile('boeschungsanker', feld, schritt, wert, setzen, titel));
}

/** Die Felder je Werkzeug für das, was es als Nächstes anlegt -- die Spiegel des Wassers haben keine. */
const NEU = {
  schicht: bodenFelder, gleitkreis: radiusFelder, raster: rasterFelder, last: lastFelder, wand: wandFelder,
  anker: ankerFelder,
};

/**
 * Die Felder für das, was ein Werkzeug als Nächstes anlegt: den Boden der
 * nächsten Schicht, den Radius des nächsten Kreises.
 */
function neuEigenschaften(a, werkzeug) {
  if (!NEU[werkzeug]) return { inhalt: [], schluessel: werkzeug };
  const v = a.bo.vorgaben[LISTE_VON[werkzeug]];
  const { wert, setzen } = vorgabe(a, v);
  return { inhalt: NEU[werkzeug]([v], wert, setzen), schluessel: JSON.stringify([werkzeug, v]) };
}

/**
 * Was gewählt ist (cad_app.js): Knoten mit ihrer Lage, Schichten mit ihrem
 * Boden, der Grundwasserspiegel und die Absenkung, Gleitkreise mit ihrem Radius,
 * Gleitpolygone, Suchraster mit ihren Mittelpunkten und Radien, Lasten,
 * Wände und Anker mit ihren Werten.
 */
function eigenschaften(a) {
  return auswahlEigenschaften(a, {
    schichten: schichtEigenschaften, grundwasser: spiegelEigenschaften('grundwasser', GRUNDWASSER),
    absenkung: spiegelEigenschaften('absenkung', ABSENKUNG), gleitkreise: kreisEigenschaften,
    polygone: polygonEigenschaften, raster: rasterEigenschaften, lasten: lastEigenschaften,
    waende: wandEigenschaften, anker: ankerEigenschaften,
  });
}

/**
 * Gewählte Lasten, Wände oder Anker der Liste `liste`: ihre Felder, bei
 * Wand und Anker dazu, welche Gleitkörper sie halten (`haltText`), darunter
 * ihre Meldungen und `hinweis`.
 */
function teilEigenschaften(a, z, kennungen, liste, felder, hinweis) {
  const { gewaehlt, wert, setzen } = zugleich(a, z, liste, kennungen);
  const halt = liste === 'lasten' ? null : haltText(a, kennungen, liste);
  return {
    titel: kennungen.length === 1 ? a.adapter.name(a, kennungen[0]) : `${kennungen.length} ${NAMEN[liste][1]}`,
    inhalt: [
      ...felder(gewaehlt, wert, setzen),
      halt ? el('p.cad-hinweis-klein', { text: halt }) : null,
      ...meldungszeilen(a, kennungen),
      el('p.cad-hinweis-klein', { text: hinweis }),
    ].filter(Boolean),
  };
}

const lastEigenschaften = (a, z, kennungen) => teilEigenschaften(a, z, kennungen, 'lasten', lastFelder,
  'Sie liegt auf dem Gelände zwischen den x ihrer Enden, wo immer diese stehen. Die Enden verschiebt man mit V.');
const wandEigenschaften = (a, z, kennungen) => teilEigenschaften(a, z, kennungen, 'waende', wandFelder,
  'Ihr oberes Ende ist ihr Kopf. Kreuzt eine Gleitfläche sie, hält ihr Teil darunter. '
    + 'Die Enden verschiebt man mit V.');
const ankerEigenschaften = (a, z, kennungen) => teilEigenschaften(a, z, kennungen, 'anker', ankerFelder,
  'Er hält einen Gleitkörper, an dem sein Kopf liegt und dessen Gleitfläche ihn kreuzt: ganz vor dem '
    + 'Verankerungskörper, in ihm linear weniger. Die Enden verschiebt man mit V.');

/** Warum eine Wand oder ein Anker keinen Gleitkörper hält, je Liste. */
const OHNE_HALT = {
  waende: 'Hält keinen der gerechneten Gleitkörper – dazu muss eine Gleitfläche sie kreuzen.',
  anker: 'Hält keinen der gerechneten Gleitkörper – dazu muss sein Kopf an einem liegen und dessen '
    + 'Gleitfläche ihn kreuzen.',
};

/**
 * Welche Gleitkörper der letzten Antwort die gewählten Wände oder Anker der
 * Liste `liste` halten und mit wie viel, als Satz -- null, solange keiner
 * gerechnet ist.
 */
function haltText(a, kennungen, liste) {
  const koerper = koerperDesKerns(a);
  if (!koerper.length) return null;
  const zeilen = koerper.flatMap((k) => (k.halt || []).filter((h) => kennungen.includes(h.name))
    .map((h) => `${kennungen.length > 1 ? `${h.name} ` : ''}${k.name} mit ΔR_d = `
      + `${zahlText(h.delta_R, 1).replace('-', '−')} kN/m`));
  return zeilen.length ? `Hält ${zeilen.join(', ')}.` : OHNE_HALT[liste];
}

/** Was ein Gleitkreis soll: nachgewiesen werden oder die Suche begrenzen. */
const ZWECK = [
  { wert: false, beschriftung: 'nachweisen', titel: 'Der Kreis wird nachgewiesen' },
  {
    wert: true, beschriftung: 'ausschliessen',
    titel: 'Der Kreis wird nicht nachgewiesen: jeder Gleitkörper eines Suchrasters, der zur Hälfte oder mehr '
      + 'in seinem liegt, fällt aus der Suche',
  },
];

/**
 * Gewählte Gleitkreise: ihr Radius und ob sie nachgewiesen werden oder
 * ausschliessen, bei einem dazu, was der Kern zu ihm sagt.
 */
function kreisEigenschaften(a, z, kennungen) {
  const { gewaehlt, wert, setzen } = zugleich(a, z, 'gleitkreise', kennungen);
  const kern = kennungen.length === 1 ? koerperVomKern(a, kennungen[0]) : null;
  const zweck = wert('ausschliessen') === VAR ? VAR : Boolean(wert('ausschliessen'));
  return {
    titel: kennungen.length === 1 ? a.adapter.name(a, kennungen[0]) : `${kennungen.length} Gleitkreise`,
    inhalt: [
      ...radiusFelder(gewaehlt, wert, setzen),
      wahlBlock('Zweck', wahlSchalter({
        werte: mitVar(ZWECK, zweck), gewaehlt: zweck, setzen: setzen('ausschliessen'),
        titel: 'Ob der Kreis nachgewiesen wird oder die Suche der Suchraster begrenzt',
      })),
      kern ? el('p.cad-hinweis-klein', { text: kreisText(kern) }) : null,
      zweck === true ? el('p.cad-hinweis-klein', {
        text: 'Nicht nachgewiesen: jeder Gleitkörper eines Suchrasters, der zur Hälfte oder mehr in seinem '
          + 'liegt, fällt aus der Suche.',
      }) : null,
      ...meldungszeilen(a, kennungen),
      el('p.cad-hinweis-klein', { text: 'Den Mittelpunkt verschiebt man mit V.' }),
    ].filter(Boolean),
  };
}

/**
 * Gewählte Gleitpolygone: ohne Felder; bei einem, was der Kern zu ihm sagt,
 * darunter seine Meldungen.
 */
function polygonEigenschaften(a, z, kennungen) {
  const kern = kennungen.length === 1 ? koerperVomKern(a, kennungen[0]) : null;
  return {
    titel: kennungen.length === 1 ? a.adapter.name(a, kennungen[0]) : `${kennungen.length} Gleitpolygone`,
    inhalt: [
      kern ? el('p.cad-hinweis-klein', { text: kreisText(kern) }) : null,
      ...meldungszeilen(a, kennungen),
      el('p.cad-hinweis-klein', { text: 'Gerechnet nach Janbu. Die Punkte verschiebt man mit V.' }),
    ].filter(Boolean),
  };
}

/**
 * Gewählte Suchraster: ihre Felder, bei einem dazu, was der Kern zu ihm
 * sagt, der Kreis, den es fand, das Gleitpolygon seiner Polygonsuche und
 * der Knopf, der den Kreis ausschliesst -- gewählt bleibt das Raster, so
 * sieht man gleich den nächsten.
 */
function rasterEigenschaften(a, z, kennungen) {
  const { gewaehlt, wert, setzen } = zugleich(a, z, 'raster', kennungen);
  const kern = kennungen.length === 1 ? rasterVomKern(a, kennungen[0]) : null;
  const aus = kern?.ausschluss;
  return {
    titel: kennungen.length === 1 ? a.adapter.name(a, kennungen[0]) : `${kennungen.length} Suchraster`,
    inhalt: [
      ...rasterFelder(gewaehlt, wert, setzen),
      kern?.text ? el('p.cad-hinweis-klein', { text: kern.text }) : null,
      kern?.kreis ? el('p.cad-hinweis-klein', {
        text: `Der ungünstigste Kreis: Mittelpunkt (${zahlText(kern.kreis.mitte[0], 2)}, `
          + `${zahlText(kern.kreis.mitte[1], 2)}), r = ${zahlText(kern.kreis.r, 2)} m. ${kreisText(kern.kreis)}`,
      }) : null,
      kern?.polygon ? el('p.cad-hinweis-klein', {
        text: `Das ungünstigste Gleitpolygon von dort aus, nach Janbu: ${kreisText(kern.polygon)}`,
      }) : null,
      aus ? el('button.knopf.knopf-klein', {
        type: 'button', text: 'Diesen Kreis ausschliessen',
        title: 'Legt einen Gleitkreis an, der ausschliesst: der nächste ungünstigste Kreis des Rasters steht da',
        on: { click: () => kreisAusschliessen(a, aus) },
      }) : null,
      ...meldungszeilen(a, kennungen),
      el('p.cad-hinweis-klein', { text: 'Die Ecken verschiebt man mit V.' }),
    ].filter(Boolean),
  };
}

/** Ein Gleitkreis, der ausschliesst, wie der Kern ihn vorschlägt (`ausschluss`, boeschungsdaten.py). */
function kreisAusschliessen(a, { mitte, r }) {
  a.aendern((z) => {
    const kennung = anlegen(a, z, 'gleitkreise', { knoten: a.modell.knotenAn(z, mitte) });
    Object.assign(z.gleitkreise.find((k) => k.kennung === kennung), { r, ausschliessen: true });
  });
}

/** Gewählte Schichten: ihr Boden, darunter, was der Kern zu ihnen sagt. */
function schichtEigenschaften(a, z, kennungen) {
  const { gewaehlt, wert, setzen } = zugleich(a, z, 'schichten', kennungen);
  return {
    titel: kennungen.length === 1 ? a.adapter.name(a, kennungen[0]) : `${kennungen.length} Schichten`,
    inhalt: [...bodenFelder(gewaehlt, wert, setzen), ...meldungszeilen(a, kennungen)],
  };
}

/** Was unter einem gewählten Grundwasserspiegel steht, solange der Kern nichts zu ihm sagt. */
const GRUNDWASSER = 'Unter dem Spiegel zählt jede Schicht gesättigt, mit γ_g. Seine Punkte verschiebt man mit V.';

/** Ebenso unter einer Absenkung -- wie der Kern sie rechnet (opencivil/boeschung/modell.py). */
const ABSENKUNG = 'Nach einer raschen Absenkung steht das freie Wasser bis hier; im Boden darüber folgt es nicht so '
  + 'rasch, der Porenwasserdruck gilt dort vom Gelände an. Ihre Punkte verschiebt man mit V.';

/** Gewählte Spiegel der Liste `liste`: ohne Felder, nur was der Kern zu ihnen sagt -- sonst `hinweis`. */
const spiegelEigenschaften = (liste, hinweis) => (a, z, kennungen) => {
  const meldungen = meldungszeilen(a, kennungen);
  return {
    titel: kennungen.length === 1 ? a.adapter.name(a, kennungen[0]) : `${kennungen.length} ${NAMEN[liste][1]}`,
    inhalt: meldungen.length ? meldungen : [el('p.cad-hinweis-klein', { text: hinweis })],
  };
};
