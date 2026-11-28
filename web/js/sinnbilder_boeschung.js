/**
 * sinnbilder_boeschung.js -- die Zeichen der Böschung.
 *
 * Gebaut wie die Zeichen in sinnbilder.js -- 24 × 24, Pfade, Kreise, volle
 * Flächen, gestrichelt, was nur eine Grenze meint --, und dort unter ihrem
 * Namen zu haben (`sinnbild`). Eine eigene Datei, damit sinnbilder.js nicht
 * über 1000 Zeilen wächst: ihr Knopf links und die Werkzeuge ihres
 * Zeichenfensters. Eine Böschung sieht man im Schnitt, quer zum Hang.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // -- Der Knopf links ------------------------------------------------------

  // Ein Hang im Schnitt, oben und unten eben, darunter der Boden --
  // gestrichelt ein Gleitkreis durch den Fuss.
  boeschung: {
    pfade: ['M2.5 6.5h6.5l7 9h5.5', 'M2.5 20.5h19'],
    strich: ['M6 6.5C6.5 15.5 14 19.5 19.5 15.5'],
  },

  // -- Die Werkzeuge ------------------------------------------------------

  // Eine Schicht: die Linie ihrer Oberkante, Punkt um Punkt von Rand zu
  // Rand -- gestrichelt die nächste Grenze darunter.
  'cad-schicht': {
    pfade: ['M3 8h6l6 7h6'],
    voll: [[3, 8, 1.5], [9, 8, 1.5], [15, 15, 1.5], [21, 15, 1.5]],
    strich: ['M3 19.5h18'],
  },
  // Der Grundwasserspiegel: eine Linie, darauf das Dreieck des Wassers,
  // darunter zwei kurze Striche.
  'cad-grundwasser': {
    pfade: ['M3 13h18', 'M9 8.5h6L12 13z', 'M9.5 15.5h5 M10.8 17.8h2.4'],
  },
};
