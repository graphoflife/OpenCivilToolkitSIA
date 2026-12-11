/**
 * sinnbilder_setzung.js -- die Zeichen der Setzung.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): ihr Knopf links, ihre Kachel und die Bilder der Stellungen
 * ihres Schalters. Was mehr als eine App zeigt, steht dort.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // -- Der Knopf links ------------------------------------------------------

  // Ein Fundament auf zwei Schichten, darunter gestrichelt, wie es sich setzt.
  setzung: {
    pfade: ['M8 3.5h8v4.5H8z', 'M2.5 8h19 M2.5 13.5h19 M2.5 19h19'],
    strich: ['M5 10.5Q12 16.5 19 10.5'],
  },

  // -- Die Kacheln ----------------------------------------------------------

  // Die Pressung in der Sohle: der Boden drückt von unten gegen das Fundament.
  pressung: {
    pfade: ['M4 4.5h16v5H4z', 'M4 18.5h16', 'M7 18.5v-7 M5.6 12.9 7 11.5l1.4 1.4',
      'M12 18.5v-7 M10.6 12.9 12 11.5l1.4 1.4', 'M17 18.5v-7 M15.6 12.9 17 11.5l1.4 1.4'],
  },

  // -- Die Stellungen der Schalter ------------------------------------------

  // Das Fundament im Grundriss und wo die Setzung gilt: starr im Punkt K,
  // 0.13 L und 0.13 B von einer Ecke (gestrichelt die Abstände, hier
  // grösser, damit man sie sieht), schlaff in der Mitte.
  'setzung-starr': {
    pfade: ['M3 6h18v12H3z'],
    strich: ['M3 14.5h3.5 M7 18v-3'],
    voll: [[7.2, 14.4, 1.9]],
  },
  'setzung-schlaff': {
    pfade: ['M3 6h18v12H3z'],
    voll: [[12, 12, 1.9]],
  },
};
