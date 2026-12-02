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
  // Die rasche Absenkung: gestrichelt der Spiegel davor, darunter der
  // tiefere mit dem Dreieck des Wassers, links ein Pfeil nach unten.
  'cad-absenkung': {
    pfade: ['M3 15h18', 'M13 10.5h6L16 15z', 'M13.5 17.5h5 M14.8 19.8h2.4', 'M7 7.5v6 M5.5 12l1.5 1.5 1.5-1.5'],
    strich: ['M3 5h18'],
  },
  // Ein Gleitkreis: ein Hang, durch ihn die Gleitfläche von der Krone zum
  // Fuss, darüber ihr Mittelpunkt -- gestrichelt der Radius zum Fuss.
  'cad-gleitkreis': {
    pfade: ['M2 8h6l7 9h7', 'M5 8A10.3 10.3 0 0 0 19 17'],
    voll: [[15.3, 7.5, 1.4]],
    strich: ['M15.3 7.5L19 17'],
  },
  // Ein Gleitpolygon: derselbe Hang, durch ihn die Gleitfläche als
  // Linienzug von der Krone zum Fuss, Punkt um Punkt.
  'cad-gleitpolygon': {
    pfade: ['M2 8h6l7 9h7', 'M4.5 8L7.5 14.5L15 19.5L20 17'],
    voll: [[4.5, 8, 1.3], [7.5, 14.5, 1.3], [15, 19.5, 1.3], [20, 17, 1.3]],
  },
  // Ein Suchraster: ein Viereck gestrichelt, darin drei mal drei
  // Mittelpunkte, darunter der Hang mit einer Gleitfläche.
  'cad-raster': {
    pfade: ['M2 13h5l7 7h8', 'M4.5 13A9 9 0 0 0 18 20'],
    voll: [[8, 3.5, 1.1], [12, 3.5, 1.1], [16, 3.5, 1.1], [8, 6.5, 1.1], [12, 6.5, 1.1], [16, 6.5, 1.1],
      [8, 9.5, 1.1], [12, 9.5, 1.1], [16, 9.5, 1.1]],
    strich: ['M5.5 1.5h13v10h-13z'],
  },
  // Eine Last auf dem Gelände: der Hang, auf seiner Krone drei Pfeile unter
  // einem Balken.
  'cad-gelaendelast': {
    pfade: ['M2 20h5l6-7h9', 'M14 3.5h7.5',
      'M14.5 3.5v8 M13.1 10.1l1.4 1.4 1.4-1.4', 'M18 3.5v8 M16.6 10.1l1.4 1.4 1.4-1.4',
      'M21.5 3.5v8 M20.1 10.1l1.4 1.4 1.4-1.4'],
  },
  // Eine Wand, etwa ein Baugrubenabschluss: links das Gelände, rechts tiefer
  // die Sohle der Baugrube, dazwischen die Wand, tief in den Boden.
  'cad-baugrubenwand': {
    pfade: ['M2 8h8', 'M13 15h9'],
    flaechen: ['M10 4.5h3v16h-3z'],
  },
  // Ein Anker: sein Kopf, schräg in den Boden, am Ende dick sein
  // Verankerungskörper.
  'cad-anker': {
    pfade: ['M4 5v8', 'M4 9l9 4.5'],
    flaechen: ['M12.5 14.6L20.5 18.6L21.5 16.4L13.5 12.4z'],
  },

  // -- Die Art der Böschung und das Wasser im Hang ---------------------------

  // Beliebig: ein Hang, wie man ihn zeichnet, mit Knicken, gestrichelt die
  // Grenze einer Schicht darunter.
  'bo-art-beliebig': {
    pfade: ['M2 7h5l3.5 4.5 2.5.5 3 5h6'],
    strich: ['M2 13.5l8 1 12 4'],
  },
  // Unendlich lang: Gelände und Gleitfläche parallel über das ganze Bild,
  // dazwischen eine Lamelle.
  'bo-art-unendlich': {
    pfade: ['M1.5 4L22.5 17', 'M10 9.3V14.8 M14 11.7V17.2'],
    strich: ['M1.5 9.5L22.5 22.5'],
  },
  // Ohne Wasser: Gelände und Gleitfläche, sonst nichts.
  'bo-hangwasser-ohne': {
    pfade: ['M1.5 3L22.5 14'],
    strich: ['M1.5 11L22.5 22'],
  },
  // Hangparallel: dazwischen der Spiegel als Pfeil hangabwärts.
  'bo-hangwasser-hangparallel': {
    pfade: ['M1.5 3L22.5 14', 'M1.5 7L21 17.2 M19.7 15.1L21 17.2L18.5 17.3'],
    strich: ['M1.5 11L22.5 22'],
  },

  // -- Die Kachel «Nachweis» und ihr Schalter --------------------------------

  // Das Erdbeben: der Hang, darüber ein Pfeil hin und her, unter ihm der
  // Boden, der bebt.
  'bo-erdbeben': {
    pfade: ['M2 9h6l7 8h7', 'M6 4.5h12 M8 3l-2 1.5L8 6 M16 3l2 1.5L16 6',
      'M2.5 21l2-1.5 2 1.5 2-1.5 2 1.5 2-1.5 2 1.5 2-1.5 2 1.5 2-1.5'],
  },
  // Der Nachweis: der Hang mit Gleitfläche und zwei Grenzen von Lamellen.
  'bo-nachweis': {
    pfade: ['M2 8h6l7 9h7', 'M5 8A10.3 10.3 0 0 0 19 17'],
    strich: ['M9 9.3v6.3 M13 14.4v3'],
  },
  // Die Verfahren an einer Lamelle mit ihrem Gewicht: Fellenius -- jede für
  // sich, die Nachbarn gestrichelt daneben --, Bishop -- die Nachbarn
  // drücken waagrecht gegen sie.
  'bo-verfahren-fellenius': {
    pfade: ['M8.5 4.5L15.5 8v7l-7 3z', 'M12 8.5v6 M10.5 13l1.5 1.5 1.5-1.5'],
    strich: ['M5 3v16.5 M19 6.5v10'],
  },
  'bo-verfahren-bishop': {
    pfade: ['M8.5 4.5L15.5 8v7l-7 3z', 'M12 8.5v6 M10.5 13l1.5 1.5 1.5-1.5',
      'M2.5 12.5h5 M6 11l1.5 1.5L6 14', 'M21.5 11.5h-5 M18 10l-1.5 1.5L18 13'],
  },
};
