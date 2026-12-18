/**
 * sinnbilder_fundament.js -- die Zeichen der Einzel- und Streifenfundamente.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): ihre Knöpfe links, ihre Kacheln und die Bilder der Stellungen
 * ihrer Schalter -- die Form, die Seiten der Vertiefung, wo die Bodenplatte
 * am Streifen liegt und wie die Stäbe am Rand enden. Was mehr als eine App
 * zeigt -- das Fundament im Schnitt, die Stütze, die Schichten --, steht
 * dort.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // -- Die Knöpfe links -----------------------------------------------------

  // Das Einzelfundament im Grundriss: die Stütze in der Mitte, gestrichelt
  // der Nachweisschnitt des Durchstanzens um sie.
  einzelfundament: {
    pfade: ['M3.5 3.5h17v17h-17z'],
    flaechen: ['M10.2 10.2h3.6v3.6h-3.6z'],
    strich: ['M7 9a2 2 0 0 1 2-2h6a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2z'],
  },
  // Der Streifen im Grundriss: die Wand auf ihm, beide laufen weiter --
  // gestrichelt, wo das Bild sie abschneidet.
  streifenfundament: {
    pfade: ['M3 5h18 M3 19h18'],
    flaechen: ['M3 10.3h18v3.4H3z'],
    strich: ['M3 5v14 M21 5v14'],
  },

  // -- Die Kacheln ----------------------------------------------------------

  // Die Wand auf dem Streifen, im Schnitt.
  'fu-wand': {
    flaechen: ['M10 2.5h4v13h-4z'],
    pfade: ['M4 15.5h16v5H4z'],
  },
  // Die Auflast: Boden über dem Fundament, bis ans Terrain.
  'fu-auflast': {
    pfade: ['M10.5 2.5v13 M13.5 2.5v13', 'M4 15.5h16v5H4z', 'M2.5 7.5h8 M13.5 7.5h8'],
    voll: [[5.5, 10.5, 0.8], [8.2, 13, 0.8], [6, 13.6, 0.6], [16, 10.8, 0.8], [18.6, 13.2, 0.8],
      [17, 13.8, 0.6]],
  },
  // Die Bewehrung unten, im Schnitt: die Stäbe der einen Richtung als
  // Punkte über dem Stab der anderen.
  'fu-bewehrung': {
    pfade: ['M3 6h18v12H3z', 'M5 15.2h14'],
    voll: [[6.5, 13.4, 1], [10, 13.4, 1], [13.5, 13.4, 1], [17, 13.4, 1]],
  },
  // Die Bodenplatte mit der Vertiefung unter der Stütze, im Schnitt.
  'fu-bodenplatte': {
    pfade: ['M2.5 7.5h19', 'M2.5 11.5h5.5l2 6h4l2-6h5.5', 'M10.5 3v4.5 M13.5 3v4.5'],
  },
  // Die Beiwerte: eine Waage -- günstig und ungünstig gewogen.
  'fu-beiwerte': {
    pfade: ['M12 3.5v16 M8 19.5h8', 'M4.5 6.5h15', 'M4.5 6.5 2.5 12h4z', 'M19.5 6.5 17.5 12h4z'],
  },
  // Der Baugrund: das Terrain, darunter das Fundament in der Tiefe t, rechts
  // der Spiegel des Grundwassers.
  'fu-baugrund': {
    pfade: ['M2.5 5h19', 'M8.5 12.5h8v4.5h-8z', 'M5 5.5v11.5 M3.8 17h2.4',
      'M17.6 8h3.2l-1.6 2.6z'],
  },

  // -- Die Stellungen der Schalter ------------------------------------------

  // Die Form, im Schnitt mit der Stütze: ein Quader, ein Trog -- oben
  // breiter als die Sohle --, ein Anzug -- die Oberseite fällt gegen den
  // Rand -- und die Vertiefung einer Bodenplatte.
  'fundament-quader': {
    pfade: ['M10.5 3v6 M13.5 3v6', 'M4 9h16v8H4z'],
  },
  'fundament-trog': {
    pfade: ['M10.5 3v6 M13.5 3v6', 'M3 9h18l-4 8H7z'],
  },
  'fundament-anzug': {
    pfade: ['M10.5 3v5.5 M13.5 3v5.5', 'M4 17h16v-4l-5.5-4.5h-5L4 13z'],
  },
  'fundament-vertiefung': {
    pfade: ['M10.5 3v5 M13.5 3v5', 'M2 8h20', 'M2 11.5h5l2 5.5h6l2-5.5h5'],
  },
  // Die Seiten der Vertiefung: senkrecht oder geneigt.
  'fuseiten-senkrecht': {
    pfade: ['M2 8h20', 'M2 11.5h5V17h10v-5.5h5'],
  },
  'fuseiten-geneigt': {
    pfade: ['M2 8h20', 'M2 11.5h5l2.5 5.5h5l2.5-5.5h5'],
  },
  // Wo am Streifen die Bodenplatte liegt: auf beiden Seiten der Wand oder
  // nur auf einer -- die andere ist frei, die Aussenwand.
  'plattenseiten-beide': {
    pfade: ['M2 8h20', 'M2 11.5h5l2 5.5h6l2-5.5h5'],
    flaechen: ['M11 2.5h2V8h-2z'],
  },
  'plattenseiten-eine': {
    pfade: ['M8 8h14', 'M8 8v9h7l2-5.5h5'],
    flaechen: ['M11 2.5h2V8h-2z'],
  },
  // Wie die Stäbe am Rand enden, im Schnitt bei der Kante: gerade, mit
  // einem Endhaken oder nach oben gebogen.
  'endausbildung-gerade': {
    pfade: ['M19.5 5v14H3', 'M3 15h14.5'],
  },
  'endausbildung-haken': {
    pfade: ['M19.5 5v14H3', 'M3 15h12.5a2.2 2.2 0 0 0 0-4.4H13'],
  },
  'endausbildung-aufgebogen': {
    pfade: ['M19.5 5v14H3', 'M3 15h14.5V7'],
  },
};
