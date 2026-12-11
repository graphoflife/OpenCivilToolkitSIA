/**
 * sinnbilder_platte.js -- die Zeichen der Platte.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): die Kacheln, die nur sie hat, und die Bilder der Stellungen
 * ihrer Schalter. Was mehr als eine App zeigt, steht dort -- auch ihr Knopf
 * links, den das Durchstanzen auf seiner Kachel «Platte» zeigt.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // -- Die Kacheln ----------------------------------------------------------

  // Eine Platte im Schnitt, drei Stäbe darin und darüber ihr Abstand
  // bemasst: Teilung und lichter Abstand, die konstruktiven Regeln.
  konstruktion: {
    pfade: ['M3 10h18v8H3z', 'M7.5 6h9 M7.5 4.6v2.8 M12 4.6v2.8 M16.5 4.6v2.8'],
    voll: [[7.5, 14, 1.3], [12, 14, 1.3], [16.5, 14, 1.3]],
  },
  // Ein Träger auf zwei Lagern, gestrichelt seine Biegelinie, dazu der Pfeil w.
  verformung: {
    pfade: ['M3 8h18', 'M4.5 8l-1.6 2.8h3.2z', 'M19.5 8l-1.6 2.8h3.2z',
      'M12 9.5v4.5 M10.8 12.8l1.2 1.2 1.2-1.2'],
    strich: ['M4.5 8Q12 22 19.5 8'],
  },
  // Eine Lupe über zwei Stäben.
  automatik: {
    pfade: ['M14.6 14.6L20.5 20.5'],
    kreise: [[10, 10, 6.2], [8, 11, 1.2], [12, 11, 1.2]],
  },

  // -- Die Stellungen der Schalter ------------------------------------------

  // Grund und Zulage einer Lage im Schnitt: ausgezogen die Seite der Platte,
  // gestrichelt die Kante, an der beide Stäbe bündig liegen. Ungünstig rückt
  // der dünnere von der Seite weg, günstig liegen beide an der Überdeckung.
  'zulage-unten-unguenstig': {
    pfade: ['M2 21h20'], strich: ['M2 7h20'], voll: [[8, 11, 4], [16.5, 9.2, 2.2]],
  },
  'zulage-unten-guenstig': {
    pfade: ['M2 21h20'], strich: ['M2 15h20'], voll: [[8, 11, 4], [16.5, 12.8, 2.2]],
  },
  'zulage-oben-unguenstig': {
    pfade: ['M2 3h20'], strich: ['M2 17h20'], voll: [[8, 13, 4], [16.5, 14.8, 2.2]],
  },
  'zulage-oben-guenstig': {
    pfade: ['M2 3h20'], strich: ['M2 9h20'], voll: [[8, 13, 4], [16.5, 11.2, 2.2]],
  },
  // Eine Einlage in der Platte, im Schnitt, darüber ihr grösstes Mass.
  einlage: {
    pfade: ['M2 4h20 M2 20h20', 'M7 12.5h10v4.5H7z', 'M7 6.5v3 M17 6.5v3 M7 8h10'],
  },
};
