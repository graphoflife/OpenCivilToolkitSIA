/**
 * boeschung.js -- Mittlere Tafel: Eingaben einer Böschung, und was rechts von ihr steht.
 *
 * Oben der Schnitt: Bezeichnung, Zeichnung samt Liste, Beschreibung. Die
 * Werte des Bodens stehen an seiner Schicht, der Radius am Gleitkreis, in
 * der Leiste neben der Zeichnung (bo_zeichnung.js). Darunter die Kachel
 * «Nachweis»: das Verfahren, die Partialfaktoren und γ_R aus den Vorgaben
 * des Kerns, mit Grundwasserspiegel das Wasser.
 *
 * Rechts im Reiter «Diagramme» der Schnitt mit seinen Schichten, je in ihrer
 * Farbe, dem Grundwasserspiegel und den Gleitflächen; die Zusammenfassung
 * ist die jedes Bauteils mit Nachweisen -- solange kein Gleitkreis
 * gezeichnet ist, sagt sie, dass es noch keinen gibt. Gerechnet wird im
 * Kern (opencivil/boeschung); hier stehen nur seine Zahlen.
 */

import {
  beschreibung, bezeichnung, eingabegruppen, erklaerung, feld, fehlendesMaterial, karte, materialliste,
  meldungshinweise, mitBild, panel, wahlBlock, wahlSchalter,
} from './bausteine.js';
import { boeschungBild, boeschungLegende } from './bo_bild.js';
import { bodenText, kreisVomKern, zeichenbereich } from './bo_zeichnung.js';
import { zahlText } from './cad_ansicht.js';
import { listengruppen, listenzeilen, meldungsliste } from './cad_app.js';
import { el, leerzustand } from './dom.js';
import { gruppenkapitel, kapitelFenster, kapitelPanel } from './kapitel.js';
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
    ['Gleitkreis', 'ein Klick setzt seinen Mittelpunkt, den Radius r gibt die Leiste; der Kreis zählt, wo er unter dem Gelände liegt – sein Gleitkörper ist der Boden zwischen ihm und dem Gelände'],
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
    ['Partialfaktoren', 'SIA 267, Tabelle 1: tan φ\' durch γ_φ, c\' durch γ_c, s_u durch γ_cu'],
    ['Wasser', 'nur mit Grundwasserspiegel: eine Flüssigkeit aus den Materialien, ihre Raumlast γ_w gibt den Porenwasserdruck'],
  ],
};

/** Was die letzte Rechnung zu einer Böschung zeichnet -- oder null. */
const zeichendaten = (kennung) => zustand.loesung?.zeichendaten?.[kennung] || null;

// ===========================================================================
// Unter der Zeichnung
// ===========================================================================

/** Rechts in der Zeile eines Gleitkreises: F, wie der Kern ihn fand -- leer ohne Gleitkörper. */
function kreisWert(a, kennung) {
  const k = kreisVomKern(a, kennung);
  if (!k) return '';
  return k.F === null ? 'keine Einwirkung' : `F = ${zahlText(k.F, 2)}`;
}

/** Meldungen des Kerns und je Linie und Kreis eine Zeile (cad_app.js): ein Klick wählt sie im Fenster. */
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
      ['Gleitkreise', b.gleitkreise.map((k) => zeile({
        kennung: k.kennung, was: `r = ${zahlText(k.r, 2)} m`, wert: kreisWert(a, k.kennung),
      }))],
    ]),
  ];
}

// ===========================================================================
// Der Schnitt
// ===========================================================================

function schnittGruppe(b) {
  const aendern = (veraenderer) => eintragAendern(b.kennung, veraenderer);
  return panel({
    schluessel: 'boeschung/Schnitt', titel: 'Schnitt', zusatz: 'quer zum Hang, x nach rechts, y nach oben, m',
    breit: true,
  }, [
    bezeichnung(b, aendern, erklaerung(HILFE.zeilen)),
    zeichenbereich(b, liste),
    el('div.unterkapitel', {}, [beschreibung(b, aendern)]),
  ]);
}

// ===========================================================================
// Der Nachweis
// ===========================================================================

/**
 * Die Kachel «Nachweis» aus der Gruppe der Vorgaben des Kerns: davor der
 * Schalter des Verfahrens, danach mit Grundwasserspiegel die Wahl des
 * Wassers -- ohne ihn sagt ein Satz, wann es sie gibt.
 */
function kapitel(b) {
  const aendern = (veraenderer) => eintragAendern(b.kennung, veraenderer);
  const vorgaben = eingabegruppen('boeschung', b, aendern);
  const verfahren = katalog('boeschung', 'verfahren');
  const mitWasser = b.grundwasser.length > 0;
  const kacheln = [gruppenkapitel(vorgaben, 'Nachweis', {
    zeichen: 'bo-nachweis', hilfe: HILFE_NACHWEIS, werte: ['gamma_R'],
    wort: verfahren.find((v) => v.wert === b.verfahren)?.beschriftung ?? '',
    vor: [wahlBlock('Verfahren', wahlSchalter({
      werte: mitBild(verfahren, 'bo-verfahren'), gewaehlt: b.verfahren,
      titel: 'Wie die Sicherheit eines Gleitkreises gerechnet wird',
      setzen: (w) => aendern((x) => { x.verfahren = w; }),
    }))],
    nach: [mitWasser ? feld('Wasser', materialliste({
      art: 'fluessigkeit', gewaehlt: b.wasser, titel: 'Das Grundwasser: seine Raumlast γ_w gibt den Porenwasserdruck',
      setzen: (k) => aendern((x) => { x.wasser = k; }),
    }), '') : el('p.karte-hinweis', {
      text: 'Das Wasser wählt man hier, sobald ein Grundwasserspiegel gezeichnet ist.',
    })],
    fehlt: mitWasser ? fehlendesMaterial('fluessigkeit', b.wasser) : '',
  })];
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
 * Schichten, dem Grundwasserspiegel und den Gleitflächen -- darüber, was
 * der Kern meldet, darunter, was die Farben heissen. Das Panel darum baut
 * bericht.js.
 */
export function boeschungKarten(kennung) {
  const b = eintragVon(kennung);
  if (!b?.schichten.length) return [ohneSchicht()];
  const daten = zeichendaten(kennung);
  const bild = boeschungBild(b, daten, bodenText);
  return [karte('Schnitt', [
    ...meldungshinweise(daten?.meldungen), el('div.gb-bildhuelle', {}, [bild]),
    boeschungLegende(b, bodenText, daten?.kreise || []),
  ], { bild, klasse: 'ist-breit' })];
}
