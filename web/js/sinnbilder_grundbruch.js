/**
 * sinnbilder_grundbruch.js -- die Zeichen des Grundbruchs.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): sein Knopf links und seine Kacheln. Was mehr als eine App
 * zeigt, steht dort.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // -- Der Knopf links ------------------------------------------------------

  // Ein Fundament im Boden, darauf die Last, darunter gestrichelt der
  // Gleitkörper bis ins Gelände daneben.
  grundbruch: {
    pfade: ['M9.5 6h6v6.5h-6z', 'M12.5 1.5v3.2 M11 3.4l1.5 1.5 1.5-1.5', 'M2.5 9.5h7 M15.5 9.5h6'],
    strich: ['M15.5 12.5C14.5 20 6 19.5 3 9.5'],
  },

  // -- Die Kacheln ----------------------------------------------------------

  // Der Boden: Körner unter dem Gelände.
  boden: {
    pfade: ['M3 6h18'],
    kreise: [[6.5, 10.5, 1.6], [12, 10, 1.1], [17.5, 11, 1.8], [8.8, 15.8, 1.3],
      [14.6, 16, 1.6], [19.2, 18.6, 1], [4.6, 19.2, 1.1], [11.2, 20.2, 0.9]],
  },
  // Das Gelände, das abfällt, und tiefer der Spiegel des Grundwassers.
  gelaende: {
    pfade: ['M2.5 6.5h8l11 5', 'M6 13.8h3l-1.5 2.6z', 'M6.3 19.6h2.4 M6.9 21.2h1.2'],
    strich: ['M2.5 17.5h19'],
  },
  // Ein Fundament, das in seiner Sohle gleitet: die Kraft T, darunter die Fuge.
  sohlreibung: {
    pfade: ['M8 6h11v7H8z', 'M2.5 13h19', 'M3.5 16l2.5-3 M8 16l2.5-3 M12.5 16l2.5-3 M17 16l2.5-3',
      'M2 9.5h5 M5.3 7.8 7 9.5l-1.7 1.7'],
  },
  // Der Nachweis des Fundaments: die Last darauf, darunter der Gleitkörper.
  'gb-nachweis': {
    pfade: ['M12 1.5v4.5 M10.3 4.3 12 6l1.7-1.7', 'M7 6h10v4.5H7z', 'M2.5 10.5h19',
      'M7 10.5A7 7 0 0 0 21 10.5'],
    strich: ['M7 10.5l5 4 5-4'],
  },
};
