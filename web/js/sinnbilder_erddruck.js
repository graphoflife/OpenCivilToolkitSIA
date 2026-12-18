/**
 * sinnbilder_erddruck.js -- die Zeichen des Erddrucks.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): sein Knopf links, seine Kacheln und die Bilder der Stellungen
 * seines Schalters. Was mehr als eine App zeigt, steht dort.
 *
 * Wie in der Zeichnung steht die Wand links und der Boden rechts von ihr.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // -- Der Knopf links ------------------------------------------------------

  // Eine Wand, rechts der Boden bis zum Gelände, gestrichelt die Gleitfläche
  // vom Fuss an; links die Druckfigur, nach unten breiter.
  erddruck: {
    pfade: ['M8 3h3v18H8z', 'M11 3h10.5', 'M8 4.5 3 19.5h5'],
    strich: ['M11 21 20.5 3'],
  },

  // -- Die Kacheln ----------------------------------------------------------

  // Die Wand, geneigt: gestrichelt die Lotrechte am Fuss, der Bogen
  // dazwischen ist α.
  'ed-wand': {
    pfade: ['M5.5 21h4.5l4-17H9.5z', 'M2.5 21h19', 'M10 14.5a6.5 6.5 0 0 0 1.5-.2'],
    strich: ['M10 21V4'],
  },
  // Das Gelände hinter der Wand, ansteigend, darauf drei Pfeile der Auflast.
  'ed-auflast': {
    pfade: ['M3 21V9h3v12', 'M6 9l15.5-4',
      'M10 2.5v4.4 M8.7 5.6 10 6.9l1.3-1.3', 'M14 1.5v4.4 M12.7 4.6 14 5.9l1.3-1.3',
      'M18 1v3.9 M16.7 3.6 18 4.9l1.3-1.3'],
  },
  // Die Wand und der Boden dahinter, gestrichelt die Gleitfläche; links der
  // Pfeil hin und her: wie weit die Wand nachgibt, sagt die Art.
  'ed-art': {
    pfade: ['M9.5 3h3v18h-3z', 'M12.5 3h9', 'M2 12h5.5 M3.6 10.4 2 12l1.6 1.6 M5.9 10.4 7.5 12l-1.6 1.6'],
    strich: ['M12.5 21 21 5.5'],
  },
  // Die Bemessung: gestrichelt die charakteristische Kraft gegen die Wand,
  // darüber ausgezogen die grössere der Bemessung.
  'ed-bemessung': {
    pfade: ['M3 3h3v18H3z', 'M6 3h15.5', 'M20.5 9.5H7.5 M9.3 7.8 7.5 9.5l1.8 1.7',
      'M9.3 14.3 7.5 16l1.8 1.7'],
    strich: ['M15 16H7.5'],
  },

  // -- Die Stellungen des Schalters «Erddruck» --------------------------------

  // Aktiv: die Wand weicht weit vom Boden weg, der Keil dahinter gleitet --
  // die Gleitfläche steil, ausgezogen.
  'erddruckart-aktiv': {
    pfade: ['M8 4h3v17H8z', 'M11 4h10.5', 'M11 21 20.8 4', 'M6.5 7.5h-4.5 M3.7 5.8 2 7.5l1.7 1.7'],
  },
  // Erhöht aktiv: sie weicht nur ein wenig, der Keil gleitet nicht ganz --
  // die Gleitfläche gestrichelt.
  'erddruckart-erhoeht': {
    pfade: ['M8 4h3v17H8z', 'M11 4h10.5', 'M6.5 7.5H4.5 M5.8 6.2 4.5 7.5l1.3 1.3'],
    strich: ['M11 21 20.8 4'],
  },
  // In Ruhe: die Wand ist links gehalten und gibt nicht nach -- ohne Keil.
  'erddruckart-ruhe': {
    pfade: ['M8 4h3v17H8z', 'M11 4h10.5', 'M8 6 5.5 8.5 M8 10.5 5.5 13 M8 15 5.5 17.5 M8 19.5 5.5 22'],
  },
  // Passiv: die Wand drückt in den Boden, der Keil vor ihr gleitet nach
  // oben -- die Gleitfläche flach.
  'erddruckart-passiv': {
    pfade: ['M8 4h3v17H8z', 'M11 4h10.5', 'M11 21 21.5 14.5', 'M1.5 12.5h5 M4.8 10.8 6.5 12.5l-1.7 1.7'],
  },
};
