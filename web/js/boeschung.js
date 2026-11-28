/**
 * boeschung.js -- Mittlere Tafel: Eingaben einer Böschung, und was rechts von ihr steht.
 *
 * Oben der Schnitt: Bezeichnung, Zeichnung samt Liste, Beschreibung. Die
 * Werte des Bodens stehen an seiner Schicht, in der Leiste neben der
 * Zeichnung (bo_zeichnung.js).
 *
 * Rechts im Reiter «Diagramme» der Schnitt mit seinen Schichten, je in ihrer
 * Farbe, und dem Grundwasserspiegel; die Zusammenfassung ist die jedes
 * Bauteils mit Nachweisen -- solange die Gleitkreise fehlen, sagt sie, dass
 * es noch keinen gibt. Gerechnet wird im Kern (opencivil/boeschung); hier
 * stehen nur seine Zahlen.
 */

import {
  beschreibung, bezeichnung, erklaerung, karte, meldungshinweise, panel,
} from './bausteine.js';
import { boeschungBild, boeschungLegende } from './bo_bild.js';
import { bodenText, zeichenbereich } from './bo_zeichnung.js';
import { listengruppen, listenzeilen, meldungsliste } from './cad_app.js';
import { el, leerzustand } from './dom.js';
import { eintragAendern, eintragVon, zustand } from './zustand.js';

const HILFE = {
  zeilen: [
    ['Achsen', 'der Schnitt quer zum Hang: x nach rechts, y nach oben, in m'],
    ['Schicht', 'die Linie ihrer Oberkante, Punkt um Punkt von einem Rand des Schnitts zum anderen – Enter beendet sie; die Schicht reicht von ihr hinunter bis zur nächsten Linie, die unterste ohne Ende'],
    ['Gelände', 'die oberste Linie an jeder Stelle'],
    ['Sprung', 'senkrecht springen darf eine Linie, etwa an einer Mauer; zurück laufen darf sie nicht – einen Überhang rechnet das Werkzeug nicht'],
    ['Auskeilen', 'eine Schicht endet, wo ihre Linie auf die der nächsten trifft und mit ihr weiterläuft, durch dieselben Knoten – kreuzt sie diese, liegt sie dahinter über ihr'],
    ['Boden', 'je Schicht drainiert mit φ\'_k und c\'_k oder undrainiert mit s_u,k, dazu γ über und γ_g unter dem Grundwasser – in der Leiste neben der Zeichnung, wenn ihre Linie gewählt ist'],
    ['Grundwasser', 'der Spiegel, ebenso von Rand zu Rand'],
    ['Knoten', 'gehen zwei Linien durch denselben Punkt, teilen sie ihn: wer ihn verschiebt, verschiebt beide'],
  ],
};

/** Was die letzte Rechnung zu einer Böschung zeichnet -- oder null. */
const zeichendaten = (kennung) => zustand.loesung?.zeichendaten?.[kennung] || null;

// ===========================================================================
// Unter der Zeichnung
// ===========================================================================

/** Meldungen des Kerns und je Linie eine Zeile (cad_app.js): ein Klick wählt sie im Fenster. */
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

export function boeschungEditor(b) {
  return [schnittGruppe(b)];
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
 * Schichten und dem Grundwasserspiegel -- darüber, was der Kern meldet,
 * darunter, was die Farben heissen. Das Panel darum baut bericht.js.
 */
export function boeschungKarten(kennung) {
  const b = eintragVon(kennung);
  if (!b?.schichten.length) return [ohneSchicht()];
  const daten = zeichendaten(kennung);
  const bild = boeschungBild(b, daten, bodenText);
  return [karte('Schnitt', [
    ...meldungshinweise(daten?.meldungen), el('div.gb-bildhuelle', {}, [bild]), boeschungLegende(b, bodenText),
  ], { bild, klasse: 'ist-breit' })];
}
