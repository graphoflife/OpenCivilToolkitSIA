/**
 * sinnbilder_erdbeben.js -- die Zeichen des Erdbebens.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): sein Knopf links und seine Kacheln. Was mehr als eine App
 * zeigt, steht dort.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // -- Der Knopf links ------------------------------------------------------

  // Ein Gebäude mit drei Geschossen, links eine Kraft auf das oberste,
  // darunter der Boden, der bebt.
  erdbeben: {
    pfade: ['M9 4h9v14H9z', 'M9 8.7h9 M9 13.3h9', 'M2.5 6.3h4.5 M5.3 4.6l1.7 1.7-1.7 1.7',
      'M2.5 18h19', 'M3 21.3l2-1.6 2 1.6 2-1.6 2 1.6 2-1.6 2 1.6 2-1.6 2 1.6'],
  },

  // -- Die Kacheln ----------------------------------------------------------

  // Der Standort: eine Marke auf der Karte.
  standort: {
    pfade: ['M12 21.5s6.5-6.4 6.5-11.5a6.5 6.5 0 0 0-13 0c0 5.1 6.5 11.5 6.5 11.5z'],
    kreise: [[12, 10, 2.3]],
  },
  // Kraft über Verschiebung: elastisch, dann plastisch -- gestrichelt, wie
  // weit es elastisch ginge.
  verhaltensbeiwert: {
    achsen: true,
    pfade: ['M4 20l5-9h11'],
    strich: ['M9 11l4-7'],
  },
  // Eine Schwingung über eine Periode, darunter ihre Dauer T.
  schwingzeit: {
    pfade: ['M3 11C5.5 3 9.5 3 12 11s6.5 8 9 0', 'M3 20.5h18 M3 19v3 M21 19v3'],
  },
  // Ein Gebäude in der Ansicht, gestrichelt seine Symmetrieachse.
  regelmaessigkeit: {
    pfade: ['M5 21V6h14v15', 'M5 11h14 M5 16h14', 'M2.5 21h19'],
    strich: ['M12 2.5v20'],
  },
  // Die Geschosse: Decken übereinander, von unten gezählt.
  geschosse: {
    pfade: ['M4 4.5h16 M4 10h16 M4 15.5h16', 'M6 4.5V21 M18 4.5V21', 'M2.5 21h19'],
  },
  // Ein Kern im Grundriss: ein U aus drei Wänden und daneben eine Wand für
  // sich -- ein Teil, der sich um seinen eigenen Schwerpunkt biegt.
  // Gestrichelt der Umriss des Geschosses.
  kern: {
    strich: ['M3 3h18v18H3z'],
    flaechen: ['M5.5 5.5h8v2.3H7.8v6.4h5.7v2.3h-8z', 'M16.5 9H19v10h-2.5z'],
  },
};
