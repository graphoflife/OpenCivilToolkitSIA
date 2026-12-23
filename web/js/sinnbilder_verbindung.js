/**
 * sinnbilder_verbindung.js -- die Zeichen der Verbindungen.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): ihr Knopf links, ihre Kacheln, die Wahl der Art und die
 * Stellungen des Anschlusses. Das tragende Bauteil steht links, was
 * angeschlossen wird, rechts. Holz trägt eine Maserung, Stahl keine.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // Der Knopf links: die Stütze, das Blech mit drei Schrauben, der Träger.
  verbindung: {
    pfade: ['M3 2v20 M6.5 2v20', 'M9 5h12.5 M9 19h12.5 M9 5v14', 'M6.5 7.5h8v9h-8',
      'M11.3 9.4v.01 M11.3 12v.01 M11.3 14.6v.01'],
  },
  // Was verbunden wird und wie: zwei Teile, die ineinandergreifen.
  'vb-art': {
    pfade: ['M2.5 6h9v4h4v4h-4v4h-9z', 'M15.5 6h6v12h-6v-4 M15.5 10V6'],
  },
  'vb-paarung-stahl_stahl': {
    pfade: ['M4 3v18 M10 3v18 M7 3v18', 'M10 7h11.5 M10 17h11.5 M10 7v10'],
  },
  'vb-paarung-stahl_holz': {
    pfade: ['M4 3v18 M4 9h6 M4 15h6', 'M10 5h11.5v14H10z', 'M12.5 9.5h6.5 M14.5 12h6 M12.5 14.5h6.5'],
  },
  'vb-art-fahnenblech': {
    pfade: ['M3 2v20 M6.5 2v20', 'M9 5h12.5 M9 19h12.5 M9 5v14', 'M6.5 7.5h8v9h-8',
      'M11.3 9.4v.01 M11.3 12v.01 M11.3 14.6v.01'],
  },
  // Im waagrechten Schnitt: das Blech im Schlitz, zwei Stabdübel quer durch.
  'vb-art-schlitzblech': {
    pfade: ['M8 3.5h13.5v17H8z', 'M11.5 3.5v17 M15.5 3.5v17'],
    flaechen: ['M2 10.6h16v2.8H2z'],
  },
  // Das Holz von der Stirn, mit seinen Jahrringen.
  'vb-holz': {
    pfade: ['M5 3h14v18H5z', 'M10 21c0-4 .7-6 2-6s2 2 2 6', 'M7.3 21c0-8 1.7-12.5 4.7-12.5s4.7 4.5 4.7 12.5'],
  },
  // Stabdübel: glatte Stifte ohne Kopf, von der Seite und im Raster.
  'vb-stabduebel': {
    pfade: ['M3 5h18v4H3z', 'M6 14a2 2 0 1 0 .01 0z M12 14a2 2 0 1 0 .01 0z M18 14a2 2 0 1 0 .01 0z'],
  },
  // Zwei Bleche in ihren Schlitzen, von der Stirn.
  'vb-schlitzbleche': {
    pfade: ['M3 5h18v14H3z'],
    flaechen: ['M7.8 2.5h2v19h-2z', 'M14.2 2.5h2v19h-2z'],
  },
  // Die Bauteile: Stütze und Träger allein.
  'vb-bauteile': {
    pfade: ['M4 2v20 M9 2v20', 'M11 6h10.5 M11 18h10.5 M11 6v12', 'M11 8h10.5 M11 16h10.5'],
  },
  // Eine Schraube von der Seite: Kopf, Schaft, Mutter.
  'vb-schrauben': {
    pfade: ['M3 7.5h4v9H3z', 'M7 10h14.5v4H7z', 'M14.5 8h3.5v8h-3.5z'],
  },
  // Die Abstände: zwei Schrauben am Rand, dazwischen das Mass.
  'vb-abstaende': {
    pfade: ['M3 3h11v18H3z', 'M8.5 6.3a1.7 1.7 0 1 0 .01 0z M8.5 14.3a1.7 1.7 0 1 0 .01 0z',
      'M19 8v8 M17.7 9.5 19 8l1.3 1.5 M17.7 14.5 19 16l1.3-1.5'],
  },
  // Blech und Naht: das Blech auf seiner Unterlage, beidseits der Keil.
  'vb-blech': {
    pfade: ['M2.5 20.5h19v-4h-19z', 'M10 16.5V3h4v13.5', 'M10 12.5l-4 4 M14 12.5l4 4'],
  },
  // Woran angeschlossen wird, im waagrechten Schnitt: am Flansch der
  // Stütze, an ihrem Steg, am Steg eines Hauptträgers.
  'vb-anschluss-stuetzenflansch': {
    pfade: ['M3 5v14 M12 5v14 M3 12h9', 'M12 12h9.5'],
  },
  'vb-anschluss-stuetzensteg': {
    pfade: ['M2.5 4h14 M2.5 20h14 M9.5 4v16', 'M9.5 12h12'],
  },
  'vb-anschluss-traegersteg': {
    pfade: ['M7 2v20', 'M7 12h14.5'],
    strich: ['M2.5 2v20 M11.5 2v20'],
  },
};
