/**
 * sinnbilder.js -- die Zeichen auf den Knöpfen: die Kapitel eines Bauteils,
 * die Apps links, die Werkzeuge des Zeichenfensters, die Rechenarten und die
 * Stellungen der Schalter, wo Wörter allein nicht sagen, was gemeint ist.
 *
 * Einfache Linienbilder, 24 × 24, in der Farbe der Schrift: was das Kapitel
 * zeigt oder prüft, auf einen Blick -- die Interaktionslinie, der geknickte
 * Stab, die Druckzone, der Riss; bei den Apps, was sie bearbeiten; bei den
 * Werkzeugen, was sie zeichnen. Selbst gezeichnet; keine fremde Bibliothek
 * und keine Bilddatei.
 *
 * Jedes Zeichen ist eine Liste von Pfaden (`d`), Kreisen (`[cx, cy, r]`),
 * vollen Punkten (`voll`, ebenso) und vollen Flächen (`flaechen`, Pfade,
 * mit Loch nach der Regel evenodd) -- ein Stab ist ein voller Punkt, eine
 * Stütze im Grundriss eine volle Fläche, ein Rohr im Schnitt ein Ring.
 * Gestrichelt wird, was eine Grenze meint oder nicht mitrechnet. Ein
 * Diagramm hat `achsen`, unten und links, in jedem Zeichen dieselben.
 *
 * Hier steht, was mehr als eine App zeigt: die Kacheln der Nachweise in
 * Platte und Querschnittsanalyse, die Knöpfe links und in der Kopfleiste,
 * die Werkzeuge, die mehr als ein Zeichenfenster hat, die Rechenarten. Was
 * nur eine App zeigt -- ihr Knopf links, ihre Kacheln, die Werkzeuge ihres
 * Zeichenfensters, die Bilder der Stellungen ihrer Schalter --, steht in
 * ihrer Datei, `sinnbilder_<app>.js`, gebaut wie die hier. Bis 2026-12-11
 * hatten nur Mauerwerk und Böschung eine, und diese Datei wuchs gegen 1000
 * Zeilen.
 *
 * Eine Stellung zeigt ihr Bild unter `art-wert` (Benutzer, 2026-11-19: die
 * Bedienung erklärt sich selbst); dass jede Stellung des Katalogs eines
 * hat, prüft tests/test_bauteilarten.py.
 */

import { svgEl } from './dom.js';
import { ZEICHEN as BALKENSYSTEM } from './sinnbilder_balkensystem.js';
import { ZEICHEN as BOESCHUNG } from './sinnbilder_boeschung.js';
import { ZEICHEN as DECKE } from './sinnbilder_decke.js';
import { ZEICHEN as DURCHSTANZEN } from './sinnbilder_durchstanzen.js';
import { ZEICHEN as ERDBEBEN } from './sinnbilder_erdbeben.js';
import { ZEICHEN as ERDDRUCK } from './sinnbilder_erddruck.js';
import { ZEICHEN as FACHWERKMODELL } from './sinnbilder_fachwerkmodell.js';
import { ZEICHEN as FUNDAMENT } from './sinnbilder_fundament.js';
import { ZEICHEN as GRUNDBRUCH } from './sinnbilder_grundbruch.js';
import { ZEICHEN as MAUERWERK } from './sinnbilder_mauerwerk.js';
import { ZEICHEN as PFAHL } from './sinnbilder_pfahl.js';
import { ZEICHEN as PLATTE } from './sinnbilder_platte.js';
import { ZEICHEN as QUERSCHNITTSANALYSE } from './sinnbilder_querschnittsanalyse.js';
import { ZEICHEN as SCHNEE_WIND } from './sinnbilder_schnee_wind.js';
import { ZEICHEN as SETZUNG } from './sinnbilder_setzung.js';
import { ZEICHEN as STUETZMAUER } from './sinnbilder_stuetzmauer.js';
import { ZEICHEN as VERBINDUNG } from './sinnbilder_verbindung.js';

/** Die Achsen eines Diagramms, unten und links (`achsen`). */
const ACHSEN = 'M4 20h16 M4 20V4';

const ZEICHEN = {
  // -- Die Kacheln der Nachweise und Analysen: Platte und Querschnittsanalyse ---

  // M-N-Interaktionslinie: Achsen, die geschlossene Linie, ein Punkt darin.
  tragsicherheit: {
    pfade: ['M3 12h18 M12 3v18',
      'M12 4.5c4.6.6 7 3.8 7 7.5s-2.4 6.9-7 7.5c-4.6-.6-7-3.8-7-7.5s2.4-6.9 7-7.5z'],
    kreise: [[14.5, 10, 1.3]],
  },
  // Ein Stab unter Druck, der ausweicht.
  knicken: {
    pfade: ['M12 2v4 M10 4.2l2 1.8 2-1.8', 'M12 7c4 3.5 4 9.5 0 13', 'M8 21h8'],
    strich: ['M12 7v13'],
  },
  // Querschnitt mit Druckzone oben und ihrer Höhe x daneben.
  duktilitaet: {
    pfade: ['M6 3h11v18H6z', 'M6 8.5h11', 'M7.5 8.5l3-5.5 M11.5 8.5l3-5.5 M15.5 8.5l1.5-2.8',
      'M20 3v5.5 M19 3h2 M19 8.5h2'],
  },
  // Querschnitt, von unten gerissen.
  sproede: {
    pfade: ['M6 3h12v18H6z', 'M12 21l-1.6-3.2 2.2-2.6-1.8-3.2 1.4-2.6'],
  },
  // Ein Stab zwischen zwei Wänden, in der Mitte gerissen.
  zwang: {
    pfade: ['M4 5v14 M20 5v14', 'M2 7l2-2 M2 11l2-2 M2 15l2-2 M2 19l2-2',
      'M20 9l2-2 M20 13l2-2 M20 17l2-2 M20 21l2-2',
      'M4 10h7 M13 10h7 M4 14h7 M13 14h7', 'M11.2 9l1.6 2.4-1.6 2.6'],
  },
  // Ein Balken mit Rissen über der Bewehrung.
  quasistaendig: {
    pfade: ['M3 7h18v10H3z', 'M7 17v-3.5 M12 17v-4.5 M17 17v-3.5'],
    strich: ['M3 14.5h18'],
  },
  // Spannung über Dehnung: gerade, dann das Fliessplateau -- und die Grenze.
  haeufig: {
    achsen: true,
    pfade: ['M4 20l6-11h10'],
    strich: ['M4 12.5h16'],
  },
  // Querschnitt und daneben die Spannung aus N und M.
  schnittgroessen: {
    pfade: ['M4 4h5v16H4z', 'M13 4v16', 'M13 4h7l-7 11'],
  },
  // Querschnitt und daneben die Dehnung, gegeben am Rand.
  dehnungen: {
    pfade: ['M4 4h5v16H4z', 'M14 4v16', 'M14 4h5 M14 20h-3', 'M19 4L11 20'],
  },
  // Moment über Krümmung: steil, dann flacher.
  moment_kruemmung: {
    achsen: true,
    pfade: ['M4 20c2-6 4-8.5 7-9.5s6-1.2 9-1.2'],
  },
  // Normalkraft über Dehnung: gerade, dann geknickt.
  normalkraft_dehnung: {
    achsen: true,
    pfade: ['M4 20l4-9 3.5-3H20'],
  },
  // E-Modul über dem Moment: oben flach, dann fallend.
  moment_emodul: {
    achsen: true,
    pfade: ['M4 6h3c3 0 4 3 5 6s3 4 8 4'],
  },
  // E-Modul über der Normalkraft: ein Sprung beim Riss.
  normalkraft_emodul: {
    achsen: true,
    pfade: ['M4 6h6v8h10'],
  },

  // -- Die Knöpfe links -----------------------------------------------------

  // Ein Würfel Beton mit Kies darin.
  material: {
    pfade: ['M12 3l8 4.5v9L12 21l-8-4.5v-9z', 'M4 7.5l8 4.5 8-4.5 M12 12v9'],
    kreise: [[7.5, 13.5, 0.8], [9, 16.5, 0.8], [15.5, 15, 0.8]],
  },
  // Eine Platte im Schnitt, die Bewehrung unten -- auch auf der Kachel «Platte»
  // des Durchstanzens.
  platte: {
    pfade: ['M3 8.5h18v7H3z'],
    kreise: [[6.5, 13, 0.9], [10.5, 13, 0.9], [14.5, 13, 0.9], [18.5, 13, 0.9]],
  },
  // Eine Mappe: die Projekte einer Datei.
  projekte: {
    pfade: ['M3 6h6l2 2.5h10V19H3z', 'M3 11h18'],
  },
  // Eine Konsole: die Aufforderung und eine Zeile dahinter.
  python: {
    pfade: ['M3 4.5h18v15H3z', 'M6.5 9l3 3-3 3', 'M11.5 15.5h5'],
  },
  // Ein Zahnrad mit acht Zähnen: die Einstellungen oben rechts.
  einstellungen: {
    pfade: ['M10.1 5 10.6 2.5 13.4 2.5 13.9 5 15.6 5.8 17.7 4.3 19.7 6.3 18.2 8.4 19 10.1 '
      + '21.5 10.6 21.5 13.4 19 13.9 18.2 15.6 19.7 17.7 17.7 19.7 15.6 18.2 13.9 19 '
      + '13.4 21.5 10.6 21.5 10.1 19 8.4 18.2 6.3 19.7 4.3 17.7 5.8 15.6 5 13.9 2.5 13.4 '
      + '2.5 10.6 5 10.1 5.8 8.4 4.3 6.3 6.3 4.3 8.4 5.8z'],
    kreise: [[12, 12, 3]],
  },

  // -- Die Knöpfe der Kopfleiste: ein Zeichen statt eines Worts (Benutzer,
  //    2026-12-03); wie sie heissen, sagt ihr Titel. ----------------------

  // Ein Taschenrechner: Anzeige und sechs Tasten -- alle Nachweise rechnen.
  rechnen: {
    pfade: ['M6 2.5h12a1.5 1.5 0 0 1 1.5 1.5v16a1.5 1.5 0 0 1-1.5 1.5H6A1.5 1.5 0 0 1 4.5 20V4'
      + 'A1.5 1.5 0 0 1 6 2.5z', 'M8 6h8v3.5H8z'],
    voll: [[8.5, 13.5, 1.1], [12, 13.5, 1.1], [15.5, 13.5, 1.1],
      [8.5, 17.5, 1.1], [12, 17.5, 1.1], [15.5, 17.5, 1.1]],
  },
  // Ein offenes Buch: die Dokumentation, das Notizbuch.
  dokumentation: {
    pfade: ['M12 6.5C10 5 7 4.5 3 4.5v14c4 0 7 .5 9 2', 'M12 6.5c2-1.5 5-2 9-2v14c-4 0-7 .5-9 2',
      'M12 6.5v14'],
  },
  // Ein Roboter mit Antenne: die Anleitung, wie eine KI mit dem Werkzeug arbeitet.
  'ki-agenten': {
    pfade: ['M6 8h12a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2z',
      'M12 8V5', 'M10 17h4', 'M2 12.5v3 M22 12.5v3'],
    voll: [[12, 3.6, 1.3], [9.5, 13, 1.4], [14.5, 13, 1.4]],
  },
  // Eine Diskette: alle Projekte in eine Datei.
  speichern: {
    pfade: ['M5 3.5h11.5l4 4V19a1.5 1.5 0 0 1-1.5 1.5H5A1.5 1.5 0 0 1 3.5 19V5A1.5 1.5 0 0 1 5 3.5z',
      'M7.5 3.5V8h7V3.5', 'M7 20.5v-6h10v6'],
  },
  // Ein offener Ordner: Projekte aus einer Datei holen.
  oeffnen: {
    pfade: ['M3.5 18.5v-13H9l2 2.5h7.5v2.5', 'M3.5 18.5l3-8h15l-3 8z'],
  },
  // Über und Haftung: ein i im Kreis -- was man wissen muss, bevor man rechnet.
  haftung: {
    pfade: ['M12 10.5v7'],
    kreise: [[12, 12, 9.5]],
    voll: [[12, 7, 1.3]],
  },

  // -- Kacheln, die mehr als eine App zeigt ---------------------------------

  // Ein Fundament im Schnitt: die Stütze darauf, das Gelände daneben.
  fundament: {
    pfade: ['M10.5 3v8.5 M13.5 3v8.5', 'M5 11.5h14v5H5z', 'M2.5 8h8 M13.5 8h8'],
  },
  // Die Form eines Fundaments im Grundriss, Grundbruch und Setzung: ein
  // Rechteck b × L -- oder ein Streifen, dessen Kanten gestrichelt weiter
  // laufen, weil seine Enden nicht zählen.
  'form-rechteck': {
    pfade: ['M5 7h14v10H5z'],
  },
  'form-streifen': {
    pfade: ['M6 8.5h12 M6 15.5h12'],
    strich: ['M1.5 8.5h3 M19.5 8.5h3 M1.5 15.5h3 M19.5 15.5h3'],
  },
  // Schichten übereinander: Sand, Silt, Kies.
  schichten: {
    pfade: ['M2.5 3.5h19 M2.5 9.5h19 M2.5 15.5h19 M2.5 21.5h19',
      'M4.5 14l3-3 M10 14l3-3 M15.5 14l3-3'],
    voll: [[6, 6.5, 0.8], [10, 6.5, 0.8], [14, 6.5, 0.8], [18, 6.5, 0.8]],
    kreise: [[6.5, 18.5, 1.4], [12, 18.5, 1.4], [17.5, 18.5, 1.4]],
  },
  // Ein Balken, darauf drei Lasten.
  lastfaelle: {
    pfade: ['M3 17h18', 'M6 4v9 M4.5 11.2L6 13l1.5-1.8', 'M12 4v9 M10.5 11.2L12 13l1.5-1.8',
      'M18 4v9 M16.5 11.2L18 13l1.5-1.8'],
  },
  // Das Summenzeichen: Lastfälle mal Beiwert, zusammengezählt.
  kombinationen: {
    pfade: ['M17.5 5H7l5.5 7L7 19h10.5'],
  },

  // -- Die Werkzeuge, die mehr als ein Zeichenfenster hat -------------------

  // Ein Umriss mit seinen Ecken.
  'cad-polygon': {
    pfade: ['M5 19L3.5 7.5l9-4 8 6.5-4.5 9z'],
  },
  // Ein Punkt zum Konstruieren: klein, gestrichelt umkreist -- er rechnet nicht mit.
  'cad-hilfspunkt': {
    strich: ['M12 5a7 7 0 1 1 0 14a7 7 0 1 1 0-14'],
    voll: [[12, 12, 2]],
  },
  // Ein Knoten.
  'cad-knoten': {
    kreise: [[12, 12, 6]],
    voll: [[12, 12, 2.2]],
  },
  // Eine Linienlast: Pfeile auf eine kräftige Linie.
  'cad-linienlast': {
    pfade: ['M3 18.5h18', 'M3 17.5h18', 'M6 4v10 M4.3 12.3L6 14l1.7-1.7', 'M12 4v10 M10.3 12.3L12 14l1.7-1.7',
      'M18 4v10 M16.3 12.3L18 14l1.7-1.7'],
  },
  // Eine Punktlast: ein Pfeil auf einen Punkt.
  'cad-punktlast': {
    pfade: ['M12 3v13 M8.5 12.5L12 16l3.5-3.5'],
    voll: [[12, 19.5, 2]],
  },
  // Rückgängig und wiederholen: ein Pfeil zurück, einer vor.
  'cad-rueckgaengig': {
    pfade: ['M8.5 5.5L4 10l4.5 4.5', 'M4 10h11a5 5 0 0 1 0 10h-4'],
  },
  'cad-wiederholen': {
    pfade: ['M15.5 5.5L20 10l-4.5 4.5', 'M20 10H9a5 5 0 0 0 0 10h4'],
  },
  // Alles ins Bild: vier Ecken um ein Stück Zeichnung.
  'cad-alles': {
    pfade: ['M4 9V4h5 M15 4h5v5 M20 15v5h-5 M9 20H4v-5', 'M9 9h6v6H9z'],
  },
  'cad-vollbild': {
    pfade: ['M14 4h6v6 M20 4l-6 6 M10 20H4v-6 M4 20l6-6'],
  },

  // -- Die Rechenarten ------------------------------------------------------

  // Wie eine Rechenart den Beton rechnet: Spannung über Dehnung auf Druck,
  // die Dehnung nach rechts (Benutzer, 2026-11-18: die Wörter allein sagen
  // es nicht). Die Gesetze in querschnitt/werkstoffgesetz.py; das Bild
  // zeichnet sie nach, mit ε_c1d = 2 ‰ und ε_c2d = 3 ‰ an der Achse.

  // Der Spannungsblock: keine Spannung bis 0.15 · ε_c2d, dann f_cd bis ε_c2d.
  'rechenart-block': {
    achsen: true,
    pfade: ['M4 20H6.1V8H18'],
  },
  // Parabel bis ε_c1d, dann waagrecht bis ε_c2d.
  'rechenart-parabel': {
    achsen: true,
    pfade: ['M4 20Q8.67 8 13.33 8H18'],
  },
  // Die Handrechnung: eine Hand, die eine Formel hält. Sie rechnet mit dem
  // Block, aber in geschlossenen Formeln.
  'rechenart-handrechnung': {
    pfade: ['M2.5 13h2.5v8.5H2.5z', 'M5 14h5.5a1.8 1.8 0 0 1 0 3.6H8',
      'M5 20.5h8.5l6.3-3.6a1.5 1.5 0 0 0-1.5-2.6l-4.6 2.6',
      'M7.5 3.5l3.5 5 M11 3.5l-3.5 5', 'M13.5 5h4 M13.5 7h4'],
  },
};

/**
 * Die Zeichen der Apps aus ihren Dateien. Einen Namen, den es schon gibt,
 * meldet es: in JavaScript gälte sonst wortlos der zweite.
 */
for (const tafel of [BALKENSYSTEM, BOESCHUNG, DECKE, DURCHSTANZEN, ERDBEBEN, ERDDRUCK, FACHWERKMODELL,
  FUNDAMENT, GRUNDBRUCH, MAUERWERK, PFAHL, PLATTE, QUERSCHNITTSANALYSE, SCHNEE_WIND, SETZUNG,
  STUETZMAUER, VERBINDUNG]) {
  for (const [name, zeichen] of Object.entries(tafel)) {
    if (ZEICHEN[name]) throw new Error(`sinnbilder.js: das Zeichen «${name}» gibt es schon.`);
    ZEICHEN[name] = zeichen;
  }
}

/**
 * Ein Zeichen als SVG -- `name` aus der Tafel oben oder der Datei einer App.
 * Einen unbekannten Namen meldet es laut: bis 2026-11-20 stand dann ein
 * leerer Knopf da, und keiner merkte es (die Kachel «Ergebnisse» der Decke).
 */
export function sinnbild(name) {
  const z = ZEICHEN[name];
  if (!z) throw new Error(`sinnbilder.js: kein Zeichen «${name}».`);
  const svg = svgEl('svg', {
    viewBox: '0 0 24 24', class: 'sinnbild', 'aria-hidden': 'true',
    fill: 'none', stroke: 'currentColor', 'stroke-width': 1.6,
    'stroke-linecap': 'round', 'stroke-linejoin': 'round',
  });
  if (z.achsen) svg.append(svgEl('path', { d: ACHSEN }));
  for (const d of z.pfade || []) svg.append(svgEl('path', { d }));
  for (const d of z.strich || []) svg.append(svgEl('path', { d, 'stroke-dasharray': '2 2' }));
  for (const [cx, cy, r] of z.kreise || []) svg.append(svgEl('circle', { cx, cy, r }));
  for (const [cx, cy, r] of z.voll || []) {
    svg.append(svgEl('circle', { cx, cy, r, fill: 'currentColor', stroke: 'none' }));
  }
  for (const d of z.flaechen || []) {
    svg.append(svgEl('path', { d, fill: 'currentColor', 'fill-rule': 'evenodd' }));
  }
  return svg;
}
