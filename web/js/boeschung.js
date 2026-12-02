/**
 * boeschung.js -- Mittlere Tafel: Eingaben einer Böschung, und was rechts von ihr steht.
 *
 * Oben der Schnitt: Bezeichnung, die Art der Böschung, Zeichnung samt
 * Liste, Beschreibung. Die
 * Werte des Bodens stehen an seiner Schicht, der Radius am Gleitkreis, die
 * Mittelpunkte und Radien am Suchraster, q an der Last, die Widerstände an
 * Wand und Anker, in der Leiste neben der Zeichnung (bo_zeichnung.js); ein
 * Gleitpolygon hat keine. Als unendlich lange Böschung steht statt der
 * Zeichnung der Hang: seine Skizze und seine Felder (bo_hang.js). Darunter
 * die Kachel
 * «Nachweis»: das Verfahren der Kreise -- der Hang braucht keines --, die
 * Partialfaktoren und γ_R aus den Vorgaben des Kerns, wo es Wasser gibt,
 * das Wasser; daneben die
 * Kachel «Erdbeben»: ob mit, und wenn ja, Standort und Bauwerk wie im
 * Erdbeben eines Gebäudes, q_a, dann q_h und ψ_2 aus den Vorgaben.
 *
 * Rechts im Reiter «Diagramme» der Schnitt mit seinen Schichten, je in ihrer
 * Farbe, dem Grundwasserspiegel, Lasten, Wänden, Ankern, den Gleitflächen
 * und den Farbfeldern der Suchraster -- oder die Skizze des Hangs; die
 * Zusammenfassung
 * ist die jedes Bauteils mit Nachweisen -- solange weder Gleitfläche noch
 * Suchraster gezeichnet ist, sagt sie, dass es noch keine gibt. Gerechnet wird im
 * Kern (opencivil/boeschung); hier stehen nur seine Zahlen.
 */

import {
  beschreibung, bezeichnung, eingabegruppen, erklaerung, feld, fehlendesMaterial, karte, materialliste,
  meldungshinweise, mitBild, panel, wahlBlock, wahlSchalter,
} from './bausteine.js';
import { boeschungBild, boeschungLegende } from './bo_bild.js';
import { HILFE_HANG, hangBereich, hangKarte } from './bo_hang.js';
import {
  WORTE, bodenText, koerperVomKern, rasterVomKern, zeichenbereich,
} from './bo_zeichnung.js';
import { zahlText } from './cad_ansicht.js';
import { listengruppen, listenzeilen, meldungsliste } from './cad_app.js';
import { el, leerzustand } from './dom.js';
import { gruppenkapitel, kapitelFenster, kapitelPanel } from './kapitel.js';
import { span } from './mathe.js';
import {
  eintragAendern, eintragVon, katalog, zustand,
} from './zustand.js';

const HILFE = {
  zeilen: [
    ['Achsen', 'der Schnitt quer zum Hang: x nach rechts, y nach oben, in m'],
    ['Schicht', 'die Linie ihrer Oberkante, Punkt um Punkt von einem Rand des Schnitts zum anderen – Enter beendet sie; die Schicht reicht von ihr hinunter bis zur nächsten Linie, die unterste ohne Ende'],
    ['Gelände', 'die oberste Linie an jeder Stelle'],
    ['Sprung', 'senkrecht springen darf eine Linie, etwa an einer Mauer; zurück laufen darf sie nicht – einen Überhang rechnet das Werkzeug nicht'],
    ['Auskeilen', 'eine Schicht endet, wo ihre Linie auf die der nächsten trifft und mit ihr weiterläuft, durch dieselben Knoten – kreuzt sie diese, liegt sie dahinter über ihr'],
    ['Boden', 'je Schicht drainiert mit φ\'_k und c\'_k oder undrainiert mit s_u,k, dazu γ über und γ_g unter dem Grundwasser – in der Leiste neben der Zeichnung, wenn ihre Linie gewählt ist'],
    ['Grundwasser', 'der Spiegel, ebenso von Rand zu Rand'],
    ['Absenkung', 'der Spiegel nach einer raschen Absenkung, ebenso von Rand zu Rand und nirgends höher als das Grundwasser: das freie Wasser sinkt bis dorthin, im Boden folgt es nicht so rasch – der Porenwasserdruck gilt dort vom Gelände an, höchstens vom Grundwasserspiegel; gerechnet wird nur der Zustand danach'],
    ['Gleitkreis', 'ein Klick setzt seinen Mittelpunkt, den Radius r gibt die Leiste; der Kreis zählt, wo er unter dem Gelände liegt – sein Gleitkörper ist der Boden zwischen ihm und dem Gelände'],
    ['Gleitpolygon', 'eine Gleitfläche Punkt um Punkt, etwa längs einer weichen Schicht – Enter beendet sie; beide Enden auf oder über dem Gelände, nach unten gewölbt muss sie nicht sein; gerechnet nach Janbu'],
    ['Suchraster', 'ein Viereck aus zwei Ecken, darin n_x × n_y Mittelpunkte; je Mittelpunkt n_r Radien von r_min bis r_max – jeder Kreis wird gerechnet, ein Gleitkörper zählt ab der Tiefe t_min'],
    ['Farbfeld', 'je Mittelpunkt das kleinste F seiner Radien, kräftig, wo es am kleinsten ist, dazu die Linien gleichen F'],
    ['Suche', 'vom ungünstigsten Kreis des Rasters aus verschiebt das Werkzeug Mittelpunkt und Radius gemeinsam, bis kein Kreis daneben ungünstiger ist; liegt jener am Rand des Rasters oder reicht der gefundene Gleitkörper bis an ein Ende der Schichten, sagt es das'],
    ['Polygon', 'vom Kreis, den die Suche fand, geht das Werkzeug zu einem Polygonzug durch dieselben Enden und 6 Punkte auf seinem Bogen und verschiebt diese, solange der Zug nach unten gewölbt bleibt und F nach Janbu kleiner wird – in geschichtetem Boden lässt SIA 267, 14.4.3.4 Kreise allein nicht gelten; der Polygonzug steht als eigener Nachweis da'],
    ['Last', 'eine Strecke von einem Ende zum anderen: sie liegt lotrecht auf dem Gelände zwischen den x ihrer Enden, gleichmässig je m² Grundriss – ständig zählt sie 1.0-fach wie das Gewicht des Bodens, veränderlich γ_Q-fach'],
    ['Wand', 'etwa ein Baugrubenabschluss, als Strecke von Knoten zu Knoten, ihr oberes Ende ist ihr Kopf; kreuzt eine Gleitfläche sie, hält ihr Teil darunter als Dübel – gerechnet aus dem Erdwiderstand vor ihr und M_Rd, höchstens V_Rd, oder von Hand mit R_d'],
    ['Anker', 'vorgespannt, als Strecke vom Kopf bis zum Ende seines Verankerungskörpers, dieser die letzten l_v; er hält mit R_d = γ_A · P_0, höchstens R_k / γ_M, je Meter durch den Abstand s – einen Gleitkörper, an dem sein Kopf liegt und dessen Gleitfläche ihn kreuzt: ganz vor dem Verankerungskörper, in ihm linear weniger'],
    ['Ausschliessen', 'ein Kreis, der ausschliesst, wird nicht nachgewiesen: jeder Gleitkörper, der zur Hälfte oder mehr in seinem liegt, fällt aus der Suche – so steht der nächste ungünstigste da; den gefundenen schliesst ein Knopf in der Leiste des Rasters aus'],
    ['Knoten', 'gehen zwei Linien durch denselben Punkt, teilen sie ihn: wer ihn verschiebt, verschiebt beide'],
  ],
};

/** Was das Fenster «Nachweis» erklärt. */
const HILFE_NACHWEIS = {
  zeilen: [
    ['Geländebruch', 'Grenzzustand Typ 3 nach SIA 267, 5.2.1: was den Gleitkörper treibt, E_d, gegen den Widerstand längs seiner Gleitfläche, R_d'],
    ['F', 'um diesen Faktor liessen sich die Bemessungswerte der Festigkeit noch abmindern, bis der Gleitkörper rutscht – nachgewiesen ist der Erfüllungsgrad F / γ_R ≥ 1'],
    ['Bishop', 'vereinfacht: die Lamellen stützen einander waagrecht; F folgt in Schritten aus sich selbst'],
    ['Fellenius', 'jede Lamelle für sich, ohne Kräfte zwischen ihnen – F ohne Schritte, meist etwas kleiner; das Ergebnis des anderen Verfahrens steht zum Vergleich in der Herleitung'],
    ['Janbu', 'für jedes Gleitpolygon: das Gleichgewicht der Kräfte waagrecht, die Lamellen stützen einander waagrecht wie bei Bishop; F folgt in Schritten aus sich selbst – ohne den Korrekturfaktor f_0, auf der sicheren Seite'],
    ['Partialfaktoren', 'SIA 267, Tabelle 1: tan φ\' durch γ_φ, c\' durch γ_c, s_u durch γ_cu'],
    ['Lasten', 'ständige 1.0-fach, veränderliche γ_Q-fach (SIA 260, Tabelle 1); ist ein Gleitkörper ohne die veränderlichen ungünstiger, etwa wo sie auf seinem Fuss liegen, gilt das – ein zweiter Lastfall ohne sie'],
    ['Wände und Anker', 'was sie halten, ΔR_d, zieht sich vom Treiben ab: F = Σ R_i / (E − ΔR_d), nachgewiesen ist E_d − ΔR_d ≤ R_d'],
    ['unendlich lang', 'eine Lamelle genügt, denn die Kräfte zwischen den Lamellen heben sich auf – ein Verfahren braucht es nicht: F ist ihr Scherwiderstand R durch das, was sie treibt, T'],
    ['Wasser', 'nur mit Grundwasserspiegel, beim unendlich langen Hang nur mit hangparallelem Wasser: eine Flüssigkeit aus den Materialien, ihre Raumlast γ_w gibt den Porenwasserdruck'],
  ],
};

/** Was das Fenster «Erdbeben» erklärt. */
const HILFE_ERDBEBEN = {
  zeilen: [
    ['mit', 'jeder Gleitkörper rechnet auch in der Bemessungssituation Erdbeben, mit denselben Partialfaktoren und demselben γ_R (SIA 267, 7.5.3.1) – das kleinste F aller Lastfälle zählt'],
    ['Ersatzkraft', 'je Lamelle waagrecht A = k_h · G, in der Richtung, in die der Gleitkörper rutscht, mit k_h = γ_f · a_gd · S / (g · q_a · q_h) nach SIA 267, Gl. (23); den lotrechten Anteil lässt das Werkzeug weg'],
    ['Standort', 'Zone, Baugrund und Bauwerksklasse wie im Erdbeben eines Gebäudes, nach SIA 261'],
    ['q_a', 'SIA 267, Tabelle 2: je nachdem, wie weit sich Böschung oder Wand verschieben dürfen'],
    ['q_h', 'SIA 267, Tabelle 3: je nach Grösse des Bruchkörpers'],
    ['ψ_2', 'so zählen die veränderlichen Lasten im Erdbeben (SIA 260, Anhang A); wo es welche gibt, rechnet jeder Gleitkörper auch ohne sie'],
    ['Erdwiderstand', 'vor einer Wand rechnet das Werkzeug ihn wie ohne Erdbeben, obwohl er dann kleiner ist (SIA 267, 7.5.3.4) – ein grauer Hinweis an der Wand sagt es'],
  ],
};

/** Was die letzte Rechnung zu einer Böschung zeichnet -- oder null. */
const zeichendaten = (kennung) => zustand.loesung?.zeichendaten?.[kennung] || null;

// ===========================================================================
// Unter der Zeichnung
// ===========================================================================

/** F, wie der Kern es fand -- leer ohne Gleitkörper. */
const fWert = (k) => {
  if (!k) return '';
  if (k.F !== null) return `F = ${zahlText(k.F, 2)}`;
  return k.gehalten ? 'gehalten' : 'keine Einwirkung';
};

/** Eine Strecke von Knoten zu Knoten in der Liste: «von K1 bis K2». */
const strecke = (e) => `von ${e.von} bis ${e.bis}`;

/** Rechts in der Zeile eines Gleitkreises: F -- oder dass er ausschliesst. */
const kreisWert = (a, k) => (k.ausschliessen ? 'ausgeschlossen' : fWert(koerperVomKern(a, k.kennung)));

/** Rechts in der Zeile eines Suchrasters: F des Kreises, den es fand, dazu das seines Gleitpolygons. */
const rasterWert = (kern) => [fWert(kern?.kreis), kern?.polygon ? `Polygon ${fWert(kern.polygon)}` : '']
  .filter(Boolean).join(', ');

/**
 * Meldungen des Kerns und je Linie, Kreis, Polygon und Raster eine Zeile
 * (cad_app.js): ein Klick wählt sie im Fenster.
 */
function liste(a) {
  const b = eintragVon(a.bo.kennung);
  if (!b) return [];
  const zeile = listenzeilen(a);
  const punkte = (e) => `${e.knoten.length} ${e.knoten.length === 1 ? 'Punkt' : 'Punkte'}`;
  return [
    meldungsliste(a),
    ...listengruppen(a, [
      ['Schichten', b.schichten.map((s) => zeile({ kennung: s.kennung, was: punkte(s), wert: bodenText(s) }))],
      ['Grundwasser', b.grundwasser.map((w) => zeile({ kennung: w.kennung, was: punkte(w) }))],
      ['Absenkung', b.absenkung.map((w) => zeile({ kennung: w.kennung, was: punkte(w) }))],
      ['Gleitkreise', b.gleitkreise.map((k) => zeile({
        kennung: k.kennung, was: `r = ${zahlText(k.r, 2)} m`, wert: kreisWert(a, k),
      }))],
      ['Gleitpolygone', b.polygone.map((z) => zeile({
        kennung: z.kennung, was: punkte(z), wert: fWert(koerperVomKern(a, z.kennung)),
      }))],
      ['Suchraster', b.raster.map((r) => zeile({
        kennung: r.kennung, was: `${r.n_x} × ${r.n_y} Mittelpunkte, ${r.n_r} ${r.n_r === 1 ? 'Radius' : 'Radien'}`,
        wert: rasterWert(rasterVomKern(a, r.kennung)),
      }))],
      ['Lasten', b.lasten.map((l) => zeile({
        kennung: l.kennung, was: strecke(l), wert: `q = ${zahlText(l.q, 1)} kPa, ${WORTE.lastart(l.art)}`,
      }))],
      ['Wände', b.waende.map((w) => zeile({
        kennung: w.kennung, was: strecke(w), wert: WORTE.widerstand(w.widerstand),
      }))],
      ['Anker', b.anker.map((z) => zeile({
        kennung: z.kennung, was: strecke(z), wert: `P_0 = ${zahlText(z.P_0, 1)} kN, s = ${zahlText(z.abstand, 2)} m`,
      }))],
    ]),
  ];
}

// ===========================================================================
// Der Schnitt
// ===========================================================================

/**
 * Oben die Art der Böschung, darunter ihre Zeichnung -- oder, unendlich
 * lang, ihr Hang. Was die andere Art braucht, bleibt und wartet.
 */
function schnittGruppe(b) {
  const aendern = (veraenderer) => eintragAendern(b.kennung, veraenderer);
  const hang = b.art === 'unendlich';
  return panel({
    schluessel: 'boeschung/Schnitt', titel: hang ? 'Hang' : 'Schnitt',
    zusatz: hang ? 'unendlich lang, Tiefen lotrecht, m' : 'quer zum Hang, x nach rechts, y nach oben, m',
    breit: true,
  }, [
    bezeichnung(b, aendern, erklaerung((hang ? HILFE_HANG : HILFE).zeilen)),
    wahlBlock('Böschung', wahlSchalter({
      werte: mitBild(katalog('boeschung', 'arten'), 'bo-art'), gewaehlt: b.art,
      titel: 'Im Schnitt gezeichnet – oder ein Hang, der sich ohne Ende gleich fortsetzt',
      setzen: (w) => aendern((x) => { x.art = w; }),
    })),
    ...(hang ? hangBereich(b, zeichendaten(b.kennung), aendern) : [zeichenbereich(b, liste)]),
    el('div.unterkapitel', {}, [beschreibung(b, aendern)]),
  ]);
}

// ===========================================================================
// Der Nachweis
// ===========================================================================

/** Das Wort einer Stellung des Erdbebens, wie der Katalog es nennt: «Z2». */
const bebenwort = (liste, wert) => katalog('erdbeben', liste).find((w) => w.wert === wert)?.beschriftung || '';

/**
 * Die Kachel «Erdbeben» aus der Gruppe der Vorgaben des Kerns: davor ob
 * mit Erdbeben und, wenn ja, Zone, Baugrund und Bauwerksklasse wie im
 * Erdbeben eines Gebäudes und q_a -- die Zahlen q_h und ψ_2 gibt die
 * Gruppe nur mit Erdbeben.
 */
function erdbebenKachel(b, vorgaben, aendern) {
  const mit = b.erdbeben === 'mit';
  const schalter = (werte, feld, titel) => wahlSchalter({
    werte, gewaehlt: b[feld], titel, setzen: (w) => aendern((x) => { x[feld] = w; }),
  });
  return gruppenkapitel(vorgaben, 'Erdbeben', {
    zeichen: 'bo-erdbeben', hilfe: HILFE_ERDBEBEN,
    wort: mit ? `Zone ${bebenwort('zonen', b.zone)}, Baugrund ${bebenwort('baugrund', b.baugrund)}, `
      + `BWK ${bebenwort('bauwerksklassen', b.bauwerksklasse)}, q_a = ${b.q_a}` : 'ohne',
    vor: [
      wahlBlock('Erdbeben', schalter(katalog('boeschung', 'erdbeben'), 'erdbeben',
        'Ob die Böschung auch in der Bemessungssituation Erdbeben nachgewiesen wird')),
      ...(mit ? [
        wahlBlock('Erdbebenzone', schalter(katalog('erdbeben', 'zonen'), 'zone', 'Die Zone des Standorts')),
        wahlBlock('Baugrundklasse', schalter(katalog('erdbeben', 'baugrund'), 'baugrund',
          'Die Klasse des Baugrunds')),
        wahlBlock('Bauwerksklasse', schalter(katalog('erdbeben', 'bauwerksklassen'), 'bauwerksklasse',
          'Wie wichtig das Bauwerk nach einem Beben ist, das die Böschung trägt oder schützt')),
        wahlBlock(['Verhaltensbeiwert ', span('q_a')], schalter(katalog('boeschung', 'verhaltensbeiwerte'), 'q_a',
          'SIA 267, Tabelle 2: je nachdem, wie weit sich Böschung oder Wand verschieben dürfen')),
      ] : []),
    ],
  });
}

/**
 * Ob die Böschung Wasser braucht -- wie `mit_wasser` im Kern: gezeichnet
 * mit Grundwasserspiegel, unendlich lang mit hangparallelem Wasser. Nur, ob
 * die Wahl des Wassers dasteht; ob es zählt, sagt der Kern.
 */
const brauchtWasser = (b) => (b.art === 'unendlich' ? b.hang.grundwasser === 'hangparallel'
  : b.grundwasser.length > 0);

/**
 * Die Kachel «Nachweis» aus der Gruppe der Vorgaben des Kerns: davor der
 * Schalter des Verfahrens -- nicht beim unendlich langen Hang --, danach,
 * wo es Wasser gibt, dessen Wahl -- sonst sagt ein Satz, wann es sie gibt.
 * Daneben die Kachel «Erdbeben».
 */
function kapitel(b) {
  const aendern = (veraenderer) => eintragAendern(b.kennung, veraenderer);
  const vorgaben = eingabegruppen('boeschung', b, aendern);
  const verfahren = katalog('boeschung', 'verfahren');
  const hang = b.art === 'unendlich';
  const mitWasser = brauchtWasser(b);
  const kacheln = [gruppenkapitel(vorgaben, 'Nachweis', {
    zeichen: 'bo-nachweis', hilfe: HILFE_NACHWEIS, werte: ['gamma_R'],
    wort: hang ? 'unendlich lang' : verfahren.find((v) => v.wert === b.verfahren)?.beschriftung ?? '',
    vor: hang ? [] : [wahlBlock('Verfahren', wahlSchalter({
      werte: mitBild(verfahren, 'bo-verfahren'), gewaehlt: b.verfahren,
      titel: 'Wie die Sicherheit eines Gleitkreises gerechnet wird – ein Gleitpolygon rechnet nach Janbu',
      setzen: (w) => aendern((x) => { x.verfahren = w; }),
    }))],
    nach: [mitWasser ? feld('Wasser', materialliste({
      art: 'fluessigkeit', gewaehlt: b.wasser, titel: 'Das Grundwasser: seine Raumlast γ_w gibt den Porenwasserdruck',
      setzen: (k) => aendern((x) => { x.wasser = k; }),
    }), '') : el('p.karte-hinweis', {
      text: hang ? 'Das Wasser wählt man hier, sobald es im Hang hangparallel strömt.'
        : 'Das Wasser wählt man hier, sobald ein Grundwasserspiegel gezeichnet ist.',
    })],
    fehlt: mitWasser ? fehlendesMaterial('fluessigkeit', b.wasser) : '',
  }), erdbebenKachel(b, vorgaben, aendern)];
  vorgaben.vollstaendig();
  return [{ titel: '', kapitel: kacheln.filter(Boolean) }];
}

export function boeschungEditor(b) {
  return [schnittGruppe(b), kapitelPanel(b, kapitel(b), { schluessel: 'boeschung/Eingaben', titel: 'Eingaben' })];
}

/** Das offene Fenster einer Böschung -- oder null. */
export function boeschungFenster(b, schluessel) {
  return kapitelFenster(b, kapitel(b), schluessel);
}

// ===========================================================================
// Rechts: Diagramme
// ===========================================================================

/** Eine frische Böschung, in den Diagrammen. */
function ohneSchicht() {
  return karte(null, [leerzustand('Noch keine Schicht.', 'Zeichnen im Fenster mit «Schicht».')]);
}

/**
 * Die Karte einer Böschung im Reiter «Diagramme»: der Schnitt mit seinen
 * Schichten, dem Grundwasserspiegel, den Gleitflächen und Suchrastern -- darüber, was
 * der Kern meldet, darunter, was die Farben heissen; unendlich lang die
 * Skizze des Hangs. Das Panel darum baut bericht.js.
 */
export function boeschungKarten(kennung) {
  const b = eintragVon(kennung);
  if (b?.art === 'unendlich') return [hangKarte(b, zeichendaten(kennung))];
  if (!b?.schichten.length) return [ohneSchicht()];
  const daten = zeichendaten(kennung);
  const bild = boeschungBild(b, daten, WORTE);
  return [karte('Schnitt', [
    ...meldungshinweise(daten?.meldungen), el('div.gb-bildhuelle', {}, [bild]),
    boeschungLegende(b, WORTE, daten),
  ], { bild, klasse: 'ist-breit' })];
}
