/**
 * sinnbilder_durchstanzen.js -- die Zeichen des Durchstanzens.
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

  // Eine Platte auf einer Stütze, darin gestrichelt der Kegel, der durchstanzt.
  durchstanzen: {
    pfade: ['M2.5 7h19v5h-19z', 'M10 12h4v9h-4z'],
    strich: ['M6 7l4 5 M18 7l-4 5'],
  },

  // -- Die Kacheln ----------------------------------------------------------

  // Die Stütze von oben, gestrichelt um sie herum der Nachweisschnitt.
  stuetze: {
    flaechen: ['M9.5 9.5h5v5h-5z'],
    strich: ['M4.5 8.5a4 4 0 0 1 4-4h7a4 4 0 0 1 4 4v7a4 4 0 0 1-4 4h-7a4 4 0 0 1-4-4z'],
  },
  // Die Biegebewehrung von oben: Stäbe in beiden Richtungen.
  biegebewehrung: {
    pfade: ['M3 7h18 M3 12h18 M3 17h18', 'M7 3v18 M12 3v18 M17 3v18'],
  },
  // Die Platte dreht sich um die Stütze: gestrichelt, wo sie unverformt läge.
  rotation: {
    pfade: ['M10 12.5L2.5 15.5 M14 12.5l7.5 3', 'M10 12.5v9 M14 12.5v9'],
    strich: ['M2.5 12.5h19'],
  },
  // Die Auflagerkraft: eine Kraft auf die Platte über der Stütze.
  einwirkung: {
    pfade: ['M3 10.5h18v4H3z', 'M10 14.5v7 M14 14.5v7', 'M12 2.5v5.5 M10.3 6.3 12 8l1.7-1.7'],
  },
  // Die Platte im Schnitt über der Stütze, daneben zwei Anker mit ihren Köpfen.
  durchstanzbewehrung: {
    pfade: ['M2 4.5h20v9.5H2z', 'M12 7v4.5 M10.4 7h3.2 M10.4 11.5h3.2',
      'M17.5 7v4.5 M15.9 7h3.2 M15.9 11.5h3.2'],
    flaechen: ['M3 14h5v7.5H3z'],
  },
  // Woraus die Durchstanzbewehrung besteht: Doppelkopfanker -- bei HDB mit
  // der Montageleiste unter den Köpfen, wie er auf der Schalung steht --,
  // oder ein Bügel um vier Stäbe der Biegebewehrung, im Schnitt.
  'system-ancoplus': {
    pfade: ['M8 6v12 M16 6v12'],
    flaechen: ['M5 4h6v2.2H5z M5 17.8h6V20H5z M13 4h6v2.2h-6z M13 17.8h6V20h-6z'],
  },
  'system-hdb': {
    pfade: ['M8 5v11 M16 5v11'],
    flaechen: ['M5 3h6v2.2H5z M5 15.8h6V18H5z M13 3h6v2.2h-6z M13 15.8h6V18h-6z',
      'M2.5 18h19v2.2h-19z'],
  },
  'system-buegel': {
    pfade: [
      'M8.5 4h7a2.5 2.5 0 0 1 2.5 2.5v11a2.5 2.5 0 0 1-2.5 2.5h-7A2.5 2.5 0 0 1 6 17.5v-11A2.5 2.5 0 0 1 8.5 4z',
    ],
    voll: [[9, 7, 1.5], [15, 7, 1.5], [9, 17, 1.5], [15, 17, 1.5]],
  },

  // -- Die Werkzeuge des Zeichenfensters ------------------------------------

  // Ein Plattenbereich im Grundriss: ein Umriss um die Stütze, die ein Quadrat mit Kreuz ist.
  'cad-plattenbereich': {
    pfade: ['M3.5 3.5h17v17h-17z', 'M9.5 9.5h5v5h-5z', 'M9.5 9.5l5 5 M14.5 9.5l-5 5'],
  },
  // Die Seite der Stufe eines Plattenbereichs, im Schnitt durch eine Decke,
  // die Stütze unten: dicker zur Stütze hin, wie ein Stützenkopf (Figur 24a) …
  'seite-stuetze': {
    pfade: ['M2 8.5h20', 'M2 13h5.5v4h9v-4H22', 'M10 17v4.5 M14 17v4.5'],
  },
  // … oder auf der Gegenseite, oben (Figur 24c). Bei einer Bodenplatte steht
  // das Bild auf dem Kopf (.ds-seite-boden).
  'seite-gegenseite': {
    pfade: ['M2 8.5h5.5v-4h9v4H22', 'M2 13h20', 'M10 13v8.5 M14 13v8.5'],
  },

  // -- Die Stellungen der Schalter ------------------------------------------

  // Wo die Stütze in der Platte steht, von oben: gestrichelt läuft die Platte
  // weiter, ausgezogen ist ihr Rand -- wie im Kern unten (y negativ), bei der
  // Ecke dazu links. Die Wand läuft nach rechts, die Wandecke nach rechts und
  // oben (durchstanzen/flaeche.py).
  'lage-innen': {
    strich: ['M3 3h18v18H3z'],
    flaechen: ['M9 9h6v6H9z'],
  },
  'lage-rand': {
    strich: ['M3 21V3h18v18'],
    pfade: ['M3 21h18'],
    flaechen: ['M9 11h6v6H9z'],
  },
  'lage-ecke': {
    strich: ['M3 3h18v18'],
    pfade: ['M3 3v18h18'],
    flaechen: ['M7 11h6v6H7z'],
  },
  'lage-wandende': {
    strich: ['M3 3h18v18H3z'],
    flaechen: ['M21 10.5H10v3h11z'],
  },
  'lage-wandecke': {
    strich: ['M3 3h18v18H3z'],
    flaechen: ['M21 15H9V3h3v9h9z'],
  },
  // Die Form der Stütze im Grundriss; das Oval ist ein Rechteck mit halbrunden Enden.
  'stuetzenform-rechteck': {
    pfade: ['M6 8h12v8H6z'],
  },
  'stuetzenform-rund': {
    kreise: [[12, 12, 6]],
  },
  'stuetzenform-oval': {
    pfade: ['M10 8h4a4 4 0 0 1 0 8h-4a4 4 0 0 1 0-8z'],
  },
};
