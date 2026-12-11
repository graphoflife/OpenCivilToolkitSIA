/**
 * sinnbilder_fachwerkmodell.js -- die Zeichen des Fachwerkmodells.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): sein Knopf links, seine Kacheln, die Werkzeuge seines
 * Zeichenfensters und die Bilder der Stellungen seiner Schalter. Was mehr als
 * eine App zeigt, steht dort.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // -- Der Knopf links ------------------------------------------------------

  // Eine Wandscheibe, gestrichelt, darin ihr Fachwerk: zwei Streben, oben
  // der Druckgurt, unten das Zugband -- auf zwei Lagern.
  fachwerkmodell: {
    strich: ['M3 3.5h18v13H3z'],
    pfade: ['M5 16.5L9 7h6l4 9.5z', 'M5 16.5l-2 3.5h4z M19 16.5l-2 3.5h4z'],
  },

  // -- Die Kacheln ----------------------------------------------------------

  // Das Verfahren: Knoten im Raster, gestrichelt Stäbe, die möglich sind,
  // kräftig die gewählten -- ein Bogen mit Zugband.
  'fw-verfahren': {
    strich: ['M4.5 5h15 M4.5 5l7.5 7 M19.5 5l-7.5 7 M4.5 12h15'],
    pfade: ['M4.5 19L12 5l7.5 14z'],
    voll: [[4.5, 5, 1.3], [12, 5, 1.3], [19.5, 5, 1.3], [4.5, 12, 1.3], [12, 12, 1.3],
      [19.5, 12, 1.3], [4.5, 19, 1.3], [12, 19, 1.3], [19.5, 19, 1.3]],
  },

  // -- Die Werkzeuge des Zeichenfensters ------------------------------------

  // Eine Scheibe: ein Umriss aus vier Ecken.
  'cad-scheibe': {
    pfade: ['M3.5 20V4h17v16z'],
    voll: [[3.5, 20, 1.5], [3.5, 4, 1.5], [20.5, 4, 1.5], [20.5, 20, 1.5]],
  },
  // Ein Loch in einer Scheibe: gestrichelt, mit seinen Ecken.
  'cad-loch': {
    pfade: ['M3.5 20V4h17v16z'],
    strich: ['M8.5 8.5h7v7h-7z'],
    voll: [[8.5, 8.5, 1.3], [15.5, 8.5, 1.3], [15.5, 15.5, 1.3], [8.5, 15.5, 1.3]],
  },

  // -- Die Stellungen der Schalter ------------------------------------------

  // Die Stellungen des Schalters: Ground Structure -- das Raster der Knoten,
  // gestrichelt, was möglich ist, kräftig der Bogen mit Zugband, den die
  // Optimierung wählt --, und SIMP: in der Scheibe, gestrichelt, voll die
  // Form, die das Material annimmt, ein Bogen auf einem Band.
  'fw-verfahren-ground_structure': {
    strich: ['M4.5 12h15 M4.5 5l15 14 M19.5 5l-15 14'],
    pfade: ['M4.5 19L12 5l7.5 14z'],
    voll: [[4.5, 5, 1.3], [12, 5, 1.3], [19.5, 5, 1.3], [4.5, 12, 1.3], [12, 12, 1.3],
      [19.5, 12, 1.3], [4.5, 19, 1.3], [12, 19, 1.3], [19.5, 19, 1.3]],
  },
  'fw-verfahren-simp': {
    strich: ['M3.5 4.5h17v15h-17z'],
    flaechen: ['M3.5 19.5Q12 -1.5 20.5 19.5h-4Q12 7.5 7.5 19.5z', 'M3.5 17h17v2.5h-17z'],
  },
  // Wie ein Lager eine Scheibe hält, im Punkt oben: fest in x und y ein
  // Dreieck auf schraffiertem Grund, nur in y auf Rollen, nur in x dasselbe
  // gedreht, links vom Punkt -- wie im Bild (fw_bild.js).
  'halt-xy': {
    pfade: ['M12 5l-5 9h10z', 'M4.5 14h15', 'M7 14l-2.5 4 M11 14l-2.5 4 M15 14l-2.5 4 M19 14l-2.5 4'],
    voll: [[12, 5, 1.6]],
  },
  'halt-y': {
    pfade: ['M12 4l-5 9h10z', 'M4.5 17.3h15',
      'M7 17.3l-2.5 3.5 M11 17.3l-2.5 3.5 M15 17.3l-2.5 3.5 M19 17.3l-2.5 3.5'],
    kreise: [[9.5, 15.1, 2], [14.5, 15.1, 2]],
    voll: [[12, 4, 1.6]],
  },
  'halt-x': {
    pfade: ['M20 12l-9-5v10z', 'M6.7 4.5v15', 'M6.7 7l-3.5-2.5 M6.7 11l-3.5-2.5 M6.7 15l-3.5-2.5 M6.7 19l-3.5-2.5'],
    kreise: [[8.9, 9.5, 2], [8.9, 14.5, 2]],
    voll: [[20, 12, 1.6]],
  },
};
