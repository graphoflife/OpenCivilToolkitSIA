/**
 * sinnbilder_decke.js -- die Zeichen der Decke.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): ihr Knopf links, ihre Kacheln, die Werkzeuge ihres
 * Zeichenfensters und die Bilder der Stellungen ihrer Schalter. Was mehr als
 * eine App zeigt, steht dort.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // -- Der Knopf links ------------------------------------------------------

  // Eine Decke im Grundriss: ein L, gestrichelt geteilt in Streifen beider Richtungen.
  decke: {
    pfade: ['M3.5 3.5h17v8h-8v9h-9z'],
    strich: ['M8 3.5v17 M3.5 8h17 M3.5 16h9'],
  },

  // -- Die Kacheln ----------------------------------------------------------

  // Das Verfahren: eine Platte, links in Streifen geteilt (gestrichelt),
  // rechts in Dreiecke -- die zwei Wege, sie zu rechnen.
  verfahren: {
    pfade: ['M3.5 3.5h17v17h-17z', 'M12 3.5v17', 'M12 12h8.5 M12 3.5l8.5 8.5 M12 12l8.5 8.5'],
    strich: ['M7.75 3.5v17 M3.5 7.75h8.5 M3.5 16.25h8.5'],
  },
  // Die Ergebnisse: die Platte, gestrichelt ein Schnitt durch sie und
  // darüber der Verlauf längs ihm -- wie beim Werkzeug, das ihn zeichnet.
  ergebnisse: {
    pfade: ['M3.5 3.5h17v17h-17z', 'M3.5 16C7 5 17 5 20.5 16'],
    strich: ['M3.5 16h17'],
  },

  // -- Die Werkzeuge des Zeichenfensters ------------------------------------

  // Eine Wand unter der Platte: eine Linie, auf der einen Seite schraffiert.
  'cad-wand': {
    pfade: ['M3 9h18', 'M5 9l-2 3 M9 9l-2 3 M13 9l-2 3 M17 9l-2 3 M21 9l-2 3'],
    voll: [[3, 9, 1.6], [21, 9, 1.6]],
  },
  // Ein Träger: ein breites Band, gestrichelt seine Achse.
  'cad-traeger': {
    pfade: ['M3 8.5h18 M3 15.5h18'],
    strich: ['M3 12h18'],
  },
  // Ein Schnitt: oben die Linie, gestrichelt, mit ihren Enden -- darunter der Verlauf längs ihr.
  'cad-schnitt': {
    strich: ['M5 5h14'],
    pfade: ['M3 3v4 M21 3v4', 'M3 12h18', 'M3 12c3.5 9.5 14.5 9.5 18 0'],
  },
  // Eine Stütze im Grundriss: ein Quadrat mit Kreuz.
  'cad-stuetze': {
    pfade: ['M7 7h10v10H7z', 'M7 7l10 10 M17 7L7 17'],
  },
  // Eine Zone: ein Umriss, darin die Last zu Teilen in die zwei Richtungen.
  'cad-zone': {
    pfade: ['M4 4.5h16v15H4z', 'M8 12h8 M14 10l2 2-2 2', 'M12 8v8 M10 14l2 2 2-2'],
  },
  // Eine Flächenlast: ein gestrichelter Umriss, darin Pfeile nach unten.
  'cad-flaechenlast': {
    strich: ['M3.5 4.5h17v15h-17z'],
    pfade: ['M8 8v7 M6.3 13.3L8 15l1.7-1.7', 'M12 8v7 M10.3 13.3L12 15l1.7-1.7',
      'M16 8v7 M14.3 13.3L16 15l1.7-1.7'],
  },

  // -- Die Stellungen der Schalter ------------------------------------------

  // Die Stellungen des Schalters: die Streifenmethode -- die Platte
  // gestrichelt in beide Richtungen geteilt -- und die FEM, ein Netz aus
  // Dreiecken.
  'verfahren-streifen': {
    pfade: ['M3.5 3.5h17v17h-17z'],
    strich: ['M9 3.5v17 M15 3.5v17 M3.5 9h17 M3.5 15h17'],
  },
  'verfahren-fem': {
    pfade: ['M3.5 3.5h17v17h-17z', 'M12 3.5v17 M3.5 12h17',
      'M3.5 3.5L20.5 20.5 M12 3.5L20.5 12 M3.5 12L12 20.5'],
  },
};
