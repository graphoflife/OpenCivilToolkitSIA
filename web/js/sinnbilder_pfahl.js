/**
 * sinnbilder_pfahl.js -- die Zeichen des Pfahls.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): sein Knopf links, seine Kacheln und die Bilder der Stellungen
 * seiner Schalter. Was mehr als eine App zeigt, steht dort.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // -- Der Knopf links ------------------------------------------------------

  // Ein Pfahl durch zwei Schichten, gestrichelt ihre Grenze, darauf die Last.
  pfahl: {
    pfade: ['M10 6h4v15.5h-4z', 'M12 1v3.6 M10.5 3.2l1.5 1.5 1.5-1.5', 'M2.5 8h7.5 M14 8h7.5'],
    strich: ['M2.5 14.5h7.5 M14 14.5h7.5'],
  },

  // -- Die Kacheln ----------------------------------------------------------

  // Der Spiegel des Grundwassers: das Dreieck über der Linie.
  grundwasser: {
    pfade: ['M8 5.5h8l-4 6z', 'M2.5 12.5h19', 'M6 16h12 M8.5 19.5h7'],
  },
  // Der Pfahl im Schnitt: der Kreis, darin die Längsstäbe.
  pfahlquerschnitt: {
    kreise: [[12, 12, 9]],
    voll: [[18, 12, 1.2], [16.2, 16.2, 1.2], [12, 18, 1.2], [7.8, 16.2, 1.2], [6, 12, 1.2],
      [7.8, 7.8, 1.2], [12, 6, 1.2], [16.2, 7.8, 1.2]],
  },
  // Der äussere Widerstand: der Boden trägt den Pfahl am Mantel und am Fuss.
  widerstand: {
    pfade: ['M10 3h4v15h-4z', 'M2.5 5.5h7.5 M14 5.5h7.5', 'M6.5 16V9 M5.1 10.4 6.5 9l1.4 1.4',
      'M17.5 16V9 M16.1 10.4 17.5 9l1.4 1.4', 'M12 22.5v-3 M10.6 20.9 12 19.5l1.4 1.4'],
  },
  // Der Fuss des Pfahls: der Boden drückt von unten gegen ihn.
  pfahlfuss: {
    pfade: ['M9 2.5V13h6V2.5', 'M9 21.5V16 M7.6 17.4 9 16l1.4 1.4',
      'M12 21.5V16 M10.6 17.4 12 16l1.4 1.4', 'M15 21.5V16 M13.6 17.4 15 16l1.4 1.4'],
  },
  // Eine Kraft quer auf den Kopf des Pfahls.
  querlast: {
    pfade: ['M10.5 4h3v17.5h-3z', 'M2.5 10h8 M13.5 10h8', 'M2.5 6h6 M6.9 4.4 8.5 6l-1.6 1.6'],
  },

  // -- Die Stellungen der Schalter ------------------------------------------

  // Der Kopf eines Pfahls: frei drehbar auf einem Gelenk, eingespannt in einer
  // Platte -- gestrichelt, wie weit er in ihr steckt.
  'kopf-frei': {
    pfade: ['M10 7.5v14h4v-14'],
    kreise: [[12, 5, 2.5]],
  },
  'kopf-eingespannt': {
    pfade: ['M3 3h18v6H3z', 'M10 9v12.5h4V9'],
    strich: ['M10 9V5 M14 9V5'],
  },
  // Das Tragglied im Schnitt: das Rohr ein Ring, der Vollstab eine Scheibe.
  'tragglied-rohr': {
    flaechen: ['M4.5 12a7.5 7.5 0 1 0 15 0a7.5 7.5 0 1 0-15 0z M7.5 12a4.5 4.5 0 1 0 9 0a4.5 4.5 0 1 0-9 0z'],
  },
  'tragglied-stab': {
    voll: [[12, 12, 7.5]],
  },
};
