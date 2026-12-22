/**
 * sinnbilder_verbindung.js -- die Zeichen der Verbindungen.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): ihr Knopf links, ihre Kacheln und die Stellungen des
 * Anschlusses. Das tragende Bauteil steht links, der Träger rechts.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // Der Knopf links: die Stütze, das Blech mit drei Schrauben, der Träger.
  verbindung: {
    pfade: ['M3 2v20 M6.5 2v20', 'M9 5h12.5 M9 19h12.5 M9 5v14', 'M6.5 7.5h8v9h-8',
      'M11.3 9.4v.01 M11.3 12v.01 M11.3 14.6v.01'],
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
