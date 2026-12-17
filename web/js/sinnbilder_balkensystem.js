/**
 * sinnbilder_balkensystem.js -- die Zeichen der Balkensysteme, eben, im Raum und analytisch.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): ihre Knöpfe links, ihre Kacheln und die Werkzeuge ihres
 * Zeichenfensters. Was mehr als eine App zeigt, steht dort.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // -- Der Knopf links ------------------------------------------------------

  // Ein Rahmen, links eingespannt, rechts gelenkig.
  balkensystem: {
    pfade: ['M6 18V6h12v12', 'M3.5 18h5 M3.5 20l1-2 M5.5 20l1-2 M7.5 20l1-2',
      'M18 18l-2 3h4z'],
  },
  // Ein Rahmen im Raum, schräg von oben: vier Stützen, oben ein Rost --
  // gestrichelt die Stütze hinten links, die hinter dem Rahmen steht.
  balkensystem3d: {
    pfade: ['M3.5 20V10h11v10', 'M3.5 10l6-5h11l-6 5', 'M20.5 5v10'],
    strich: ['M9.5 5v10'],
  },
  // Ein Balken auf zwei Lagern, darüber ein L mit seinem Mass: ein System in
  // Vielfachen von L, ohne Zahlen.
  balkensystem_analytisch: {
    pfade: ['M3 15h18', 'M3 15l-1.6 2.6h3.2z M21 15l-1.6 2.6h3.2z', 'M3 9h18 M3 7.5v3 M21 7.5v3',
      'M10.5 3v4h3'],
  },

  // -- Die Kacheln ----------------------------------------------------------

  // Ein Walzprofil im Schnitt.
  querschnitte: {
    pfade: ['M5 4h14v3.2h-5.4v9.6H19V20H5v-3.2h5.4V7.2H5z'],
  },
  // Ein Träger auf zwei Lagern, darunter sein Moment.
  statik: {
    pfade: ['M3 7h18', 'M3 7l-1.6 2.6h3.2z M21 7l-1.6 2.6h3.2z', 'M3 7Q12 25 21 7'],
  },
  // Ein Bruch, ein Pfeil, ein einziger Strich: aus vielen Zeichen wird
  // eines -- «Vereinfachen» des Balkensystems analytisch.
  vereinfachen: {
    pfade: ['M3 7h5 M2 12h7 M3 17h5', 'M11 12h6 M15 10l2 2-2 2', 'M20 8v8'],
  },

  // -- Die Werkzeuge des Zeichenfensters ------------------------------------

  // Ein Stab des Rahmens zwischen zwei Knoten.
  'cad-linie': {
    pfade: ['M6 18L18 6'],
    voll: [[5, 19, 2], [19, 5, 2]],
  },
  // Eine Last: drei Pfeile auf einen Stab.
  'cad-last': {
    pfade: ['M3 19.5h18', 'M5 4.5h14',
      'M6 4.5v10 M3.8 12.3L6 14.5l2.2-2.2', 'M12 4.5v10 M9.8 12.3L12 14.5l2.2-2.2',
      'M18 4.5v10 M15.8 12.3L18 14.5l2.2-2.2'],
  },
};
