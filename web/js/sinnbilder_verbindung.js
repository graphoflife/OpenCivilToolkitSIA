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
  // Zwei Hölzer übereinander, beide mit Maserung.
  'vb-paarung-holz_holz': {
    pfade: ['M2.5 4h12v7h-12z M9.5 13h12v7h-12z', 'M5 7.5h7 M12 16.5h7', 'M12 2.5v19'],
  },
  'vb-paarung-stahl_beton': {
    pfade: ['M9 2v10 M15 2v10 M12 2v10', 'M5.5 12h13v2.5h-13z', 'M2.5 14.5h19v7h-19z',
      'M6 18.4v.01 M11 17.6v.01 M14.5 19.4v.01 M18.5 17.8v.01'],
  },
  // Ein Holz mit Maserung, darunter der Beton.
  'vb-paarung-holz_beton': {
    pfade: ['M8 2h8v10H8z', 'M10.7 4v6 M13.3 5v7', 'M2.5 12h19v9.5h-19z',
      'M6 16v.01 M11 18.6v.01 M14.5 15.4v.01 M18.5 18.8v.01'],
  },
  // Beton auf Beton, die Fuge dazwischen rau.
  'vb-paarung-beton_beton': {
    pfade: ['M6 2.5h12v9H6z', 'M2.5 11.5h19v10h-19z',
      'M9 6v.01 M13 8.5v.01 M15.5 5v.01 M6 15.4v.01 M11 18.6v.01 M14.5 15.4v.01 M18.5 18.8v.01'],
  },
  'vb-art-fahnenblech': {
    pfade: ['M3 2v20 M6.5 2v20', 'M9 5h12.5 M9 19h12.5 M9 5v14', 'M6.5 7.5h8v9h-8',
      'M11.3 9.4v.01 M11.3 12v.01 M11.3 14.6v.01'],
  },
  // Der Träger biegesteif an der Stütze, in ihr die beiden Rippen.
  'vb-art-rahmenknoten': {
    pfade: ['M3 2v20 M9.5 2v20', 'M9.5 6h12 M9.5 18h12', 'M3 6h6.5 M3 18h6.5'],
    flaechen: ['M9.5 6V3.4L12.1 6z', 'M9.5 18v2.6l2.6-2.6z'],
  },
  // Zwei Stücke eines Trägers, mit Laschen an Flanschen und Steg.
  'vb-art-traegerstoss': {
    pfade: ['M1.5 6h9.3v12H1.5 M22.5 6h-9.3v12h9.3', 'M7.5 9.5h9v5h-9z'],
    flaechen: ['M5.5 3.4h13v2.6h-13z', 'M5.5 18h13v2.6h-13z'],
  },
  // Zwei Stücke einer Stütze übereinander, mit Laschen.
  'vb-art-stuetzenstoss': {
    pfade: ['M6 1.5v9.3h12V1.5 M6 22.5v-9.3h12v9.3', 'M9.5 7.5v9h5v-9z'],
    flaechen: ['M3.4 5.5h2.6v13H3.4z', 'M18 5.5h2.6v13H18z'],
  },
  // Der Weg des Drucks über die Fuge: durch die Laschen daneben oder von Stück zu Stück.
  'vb-stossdruck': { pfade: ['M8 1.5v10h8v-10 M8 22.5v-10h8v10', 'M12 3v6 M10 7l2 2 2-2 M12 21v-6 M10 17l2-2 2 2'] },
  'vb-stossdruck-kontakt': { pfade: ['M8 1.5v10h8v-10 M8 22.5v-10h8v10', 'M12 3v6 M10 7l2 2 2-2 M12 21v-6 M10 17l2-2 2 2'] },
  'vb-stossdruck-laschen': {
    pfade: ['M8 1.5V10h8V1.5 M8 22.5V14h8v8.5', 'M4.7 8v7 M19.3 8v7'],
    flaechen: ['M3.4 5h2.6v14H3.4z', 'M18 5h2.6v14H18z'],
  },
  // Die Laschen am Flansch, von der Seite: Flansch, Lasche und die Schraube durch beide.
  'vb-laschenflansch': {
    pfade: ['M1.5 11h9.3v3.4H1.5 M22.5 11h-9.3v3.4h9.3', 'M7 5v12 M17 5v12'],
    flaechen: ['M3.5 7.6h17V11h-17z'],
  },
  // Die Laschen am Steg, mit ihren Schrauben.
  'vb-laschensteg': {
    pfade: ['M1.5 3h9.3v18H1.5 M22.5 3h-9.3v18h9.3', 'M5 6.5h14v11H5z'],
    voll: [[8, 9.5, 1], [8, 14.5, 1], [16, 9.5, 1], [16, 14.5, 1]],
  },
  // Ob innen am Flansch auch Laschen liegen, im Schnitt.
  'vb-flanschlaschen-aussen': {
    pfade: ['M4 9h16v3h-6.6v9 M10.6 21v-9H4V9'],
    flaechen: ['M4 5.4h16V9H4z'],
  },
  'vb-flanschlaschen-beidseits': {
    pfade: ['M4 9h16v3h-6.6v9 M10.6 21v-9H4V9'],
    flaechen: ['M4 5.4h16V9H4z', 'M4 12h4.6v3H4z', 'M15.4 12H20v3h-4.6z'],
  },
  // Die Nähte an Flansch und Steg.
  'vb-rahmennaht': {
    pfade: ['M4 2v20', 'M4 8h17.5 M4 12h17.5'],
    flaechen: ['M4 8V3.5L8.5 8z', 'M4 12v4.5L8.5 12z'],
  },
  // Ob die Stütze über dem Träger weitergeht.
  'vb-stuetzenende': {
    pfade: ['M4 6v16 M11 6v16 M4 6h7', 'M11 10h10.5 M11 18h10.5', 'M7.5 4V1.5 M6.2 2.8l1.3-1.3 1.3 1.3'],
  },
  'vb-stuetzenende-durch': {
    pfade: ['M4 2v20 M11 2v20', 'M11 8h10.5 M11 16h10.5'],
  },
  'vb-stuetzenende-endet': {
    pfade: ['M4 5v17 M11 5v17 M4 5h7', 'M11 8h10.5 M11 16h10.5'],
  },
  // Die Rippen in der Stütze.
  'vb-rippen': {
    pfade: ['M5 2v20 M19 2v20'],
    flaechen: ['M5 6h14v2.4H5z', 'M5 15.6h14V18H5z'],
  },
  'vb-rippen-keine': {
    pfade: ['M4 2v20 M11 2v20', 'M11 8h10.5 M11 16h10.5'],
  },
  'vb-rippen-beide': {
    pfade: ['M4 2v20 M11 2v20', 'M11 8h10.5 M11 16h10.5'],
    flaechen: ['M4 7h7v2H4z', 'M4 15h7v2H4z'],
  },
  // Das Schubfeld, von der Seite; seine Verstärkung im waagrechten Schnitt.
  'vb-schubfeld': {
    pfade: ['M5 2v20 M19 2v20', 'M5 6h14v12H5z', 'M8.5 14.5l7-5 M12.6 9.2l2.9.3-.7 2.8'],
  },
  'vb-schubfeld-keine': {
    pfade: ['M4 5v14 M20 5v14 M4 12h16'],
  },
  'vb-schubfeld-ein_blech': {
    pfade: ['M4 5v14 M20 5v14 M4 12h16'],
    flaechen: ['M7 8.6h10v2H7z'],
  },
  'vb-schubfeld-zwei_bleche': {
    pfade: ['M4 5v14 M20 5v14 M4 12h16'],
    flaechen: ['M7 8.6h10v2H7z', 'M7 13.4h10v2H7z'],
  },
  // Ein schräger Stab an seinem Blech in der Ecke von Gurt und Pfosten.
  'vb-art-knotenblech': {
    pfade: ['M2.5 17.5h19 M2.5 21.5h19', 'M4 17.5V9l6-4.5 8 8v5', 'M8.2 13.2 18 3.4 M11.8 16.8 21.6 7',
      'M8.2 13.2l3.6 3.6', 'M12.4 12.6v.01 M15 10v.01'],
  },
  // Ein schräges Rohr, über das Blech in der Ecke geschoben, mit seinen Nähten.
  'vb-art-rohranschluss': {
    pfade: ['M2.5 17.5h19 M2.5 21.5h19', 'M4 17.5V9.5l6-5 8.5 8.5v4.5', 'M9.2 11.2 17.4 3 M13.8 15.8 22 7.6',
      'M9.2 11.2l4.6 4.6'],
    strich: ['M11.5 13.5 21 4'],
  },
  // Der Träger mit der Platte an seinem Ende, zwei Schrauben in den Flansch.
  'vb-art-stirnplatte': {
    pfade: ['M2.5 2v20 M7 2v20', 'M10 6.5h11.5 M10 17.5h11.5', 'M4.5 9.5h7 M4.5 14.5h7'],
    flaechen: ['M7 7.5h2.6v9H7z'],
  },
  // Im waagrechten Schnitt: zwei Winkel, beidseits des Trägerstegs.
  'vb-art-winkelanschluss': {
    pfade: ['M2.5 2v20 M6 2v20', 'M8 10.8h13.5 M8 13.2h13.5', 'M4 5.5h6.5 M4 18.5h6.5 M14.5 7.2v9.6'],
    flaechen: ['M6 3h2.2v5.6H17v2.2H6z', 'M6 21h2.2v-5.6H17v-2.2H6z'],
  },
  // Wie viele Winkel am Steg.
  'vb-winkelzahl-einer': {
    pfade: ['M3 11h18.5 M3 13h18.5', 'M3 2v20'],
    flaechen: ['M3 3.5h2.2v5.3H15V11H3z'],
  },
  'vb-winkelzahl-zwei': {
    pfade: ['M3 11h18.5 M3 13h18.5', 'M3 2v20'],
    flaechen: ['M3 3.5h2.2v5.3H15V11H3z', 'M3 20.5h2.2v-5.3H15V13H3z'],
  },
  // Im waagrechten Schnitt: das Blech im Schlitz, zwei Stabdübel quer durch.
  'vb-art-schlitzblech': {
    pfade: ['M8 3.5h13.5v17H8z', 'M11.5 3.5v17 M15.5 3.5v17'],
    flaechen: ['M2 10.6h16v2.8H2z'],
  },
  // Das Holz von der Seite, davor das Blech mit vier Bolzen.
  'vb-art-aussenbleche': {
    pfade: ['M8 3.5h13.5v17H8z', 'M2 8h15v8H2z',
      'M11 10.5v.01 M14.5 10.5v.01 M11 13.5v.01 M14.5 13.5v.01'],
  },
  // Das Holz von der Seite, davor das Lochblech, überall mit Löchern.
  'vb-art-lochblech': {
    pfade: ['M8 3.5h13.5v17H8z', 'M2 7h15v10H2z',
      'M4.5 9.5v.01 M7.5 9.5v.01 M10.5 9.5v.01 M13.5 9.5v.01 M4.5 12v.01 M7.5 12v.01 M10.5 12v.01 M13.5 12v.01',
      'M4.5 14.5v.01 M7.5 14.5v.01 M10.5 14.5v.01 M13.5 14.5v.01'],
  },
  // Im waagrechten Schnitt: zwei Stäbe stossen aneinander, oben und unten eine Lasche.
  'vb-art-laschenstoss': {
    pfade: ['M2 8.5h20v7H2z M12 8.5v7', 'M5 4.5h14v4H5z M5 15.5h14v4H5z',
      'M8 2.5v19 M16 2.5v19'],
  },
  // Dasselbe genagelt: von oben und unten Nägel, die im Stab stecken bleiben.
  'vb-art-nagelstoss': {
    pfade: ['M2 8.5h20v7H2z M12 8.5v7', 'M5 4.5h14v4H5z M5 15.5h14v4H5z',
      'M7 4.5v6 M9.5 4.5v6 M14.5 4.5v6 M17 4.5v6 M7 19.5v-6 M9.5 19.5v-6 M14.5 19.5v-6 M17 19.5v-6'],
  },
  // Das Holz von der Stirn zwischen zwei Laschen, der Bolzen durch alle drei.
  'vb-laschen': {
    pfade: ['M8.5 4h7v16h-7z', 'M4 4h4.5v16H4z M15.5 4H20v16h-4.5z', 'M1.5 12h21'],
  },
  // Ein Stab endet an einem durchlaufenden Holz, zwei Bolzen im Kreuz.
  'vb-art-gekreuzt': {
    pfade: ['M8 2v5 M16 2v5 M8 17v5 M16 17v5', 'M4 7h18v10H4z', 'M10 10v.01 M14 14v.01 M10 14v.01 M14 10v.01'],
  },
  // Das zweite Holz steht, der Stab läuft daran vorbei.
  'vb-holz2': {
    pfade: ['M8 2h8v20H8z', 'M2 9h6 M2 15h6 M16 9h6 M16 15h6'],
  },
  // Die Hölzer von der Stirn, der Bolzen durch alle: zwei, der Stab doppelt, der Stab einfach.
  'vb-kreuz-einzeln': {
    pfade: ['M5 7h7v10H5z', 'M12 2.5h7v19h-7z', 'M2 12h20'],
  },
  'vb-kreuz-zange': {
    pfade: ['M4 7h4.5v10H4z M15.5 7H20v10h-4.5z', 'M8.5 2.5h7v19h-7z', 'M1.5 12h21'],
  },
  'vb-kreuz-mitte': {
    pfade: ['M8.5 7h7v10h-7z', 'M4 2.5h4.5v19H4z M15.5 2.5H20v19h-4.5z', 'M1.5 12h21'],
  },
  // Die Stütze auf dem liegenden Holz.
  'vb-art-schwelle': {
    pfade: ['M8.5 2v12h7V2', 'M2 14h20v7H2z', 'M5 17.5h14'],
  },
  // Der Träger liegt auf, unten ausgeklinkt.
  'vb-art-holzauflager': {
    pfade: ['M4 4h18v11H12v-4H4z', 'M4 11h7v10H4z'],
  },
  'vb-holzstuetze': {
    pfade: ['M7.5 2v20h9V2', 'M10.5 5v14 M13.5 5v14'],
  },
  'vb-schwelle': {
    pfade: ['M2 11h20v9H2z', 'M9 3v8 M15 3v8', 'M5 15.5h14'],
  },
  'vb-auflager': {
    pfade: ['M4 4h18v8H4z', 'M4 12h7v9H4z'],
  },
  // Worauf der Träger liegt: auf einem Holz von der Stirn, auf einer Stütze.
  'vb-unterlage-unterzug': {
    pfade: ['M2 4h20v6H2z', 'M7.5 10h9v9h-9z', 'M7.5 10l9 9 M16.5 10l-9 9'],
  },
  'vb-unterlage-stuetze': {
    pfade: ['M2 4h20v6H2z', 'M7.5 10v12 M16.5 10v12', 'M10.5 13v8 M13.5 13v8'],
  },
  // Das Ende des Trägers auf seinem Auflager.
  'vb-kerbe-keine': {
    pfade: ['M4 5h18v9H4z', 'M4 14h6v7H4z'],
  },
  'vb-kerbe-unten': {
    pfade: ['M4 5h18v11H12v-4H4z', 'M4 12h6v9H4z'],
  },
  'vb-kerbe-oben': {
    pfade: ['M4 9h8V5h10v9H4z', 'M4 14h6v7H4z'],
  },
  // Die Strebe kommt von rechts oben und drückt in den Einschnitt des Gurts.
  'vb-art-versatz': {
    pfade: ['M2 13h5l1.6 3.4L16 13h6v8H2z', 'M7 13L16.5 3.5 M16 13l6-6'],
  },
  'vb-strebe': {
    pfade: ['M2 16L16 2 M8 22L22 8 M2 16l6 6', 'M8.5 15.5l7-7'],
  },
  'vb-gurt': {
    pfade: ['M2 7h6l2 4.5L18 7h4v11H2z', 'M5 14.5h14'],
  },
  'vb-einschnitt': {
    pfade: ['M2 8h5l3 8 9-8h3', 'M2 21h20'],
  },
  // Der Einschnitt im Gurt: einer, oder zwei hintereinander, der hintere tiefer.
  'vb-versatz-einfach': {
    pfade: ['M2 8h5l2.5 6L18 8h4v12H2z'],
  },
  'vb-versatz-doppelt': {
    pfade: ['M2 8h4l1.8 4L12 8l3.5 6.5L19 8h3v12H2z'],
  },
  // Der Nebenträger stösst rechts an den Hauptträger, schräge Schrauben gehen durch die Fuge.
  'vb-art-vollgewinde': {
    pfade: ['M2.5 3.5H9v17H2.5z M9 5.5h12.5v13H9', 'M4 7l11 10 M4 17L15 7'],
  },
  'vb-haupttraeger': {
    pfade: ['M4 3h8v18H4z M12 7h9 M12 17h9', 'M6 7h4 M6 11h4 M6 15h4'],
  },
  // Von vorn: der Nebenträger im Schuh, die Lappen links und rechts mit Nägeln.
  'vb-art-balkenschuh': {
    pfade: ['M8 3h8v15H8z', 'M3.5 7.5H8 M16 7.5h4.5 M3.5 7.5V18H8 M20.5 7.5V18H16 M7 19.5h10',
      'M5.7 10v.01 M5.7 13v.01 M5.7 16v.01 M18.3 10v.01 M18.3 13v.01 M18.3 16v.01'],
  },
  // Der Schuh allein, von schräg vorn: Boden, zwei Wangen, zwei Lappen.
  'vb-balkenschuh': {
    pfade: ['M3 6h5v13H3z M16 6h5v13h-5z', 'M8 19h8 M8 6v13 M16 6v13', 'M5.5 9v.01 M5.5 12.5v.01 M5.5 16v.01 M18.5 9v.01 M18.5 12.5v.01 M18.5 16v.01'],
  },
  // Oben ein Holz, darunter das andere, in beiden Ecken ein Winkel.
  'vb-art-winkelverbinder': {
    pfade: ['M8.5 2.5h7V13h-7z M2 13h20v8.5H2z', 'M6.5 6.5V11H3 M17.5 6.5V11H21'],
  },
  // Ein Winkel allein, mit seinen Löchern.
  'vb-winkelverbinder': {
    pfade: ['M5 3h4v12h12v4H5z', 'M7 6v.01 M7 10v.01 M13 17v.01 M17.5 17v.01'],
  },
  // Eine Schraube mit Gewinde bis zum Kopf.
  'vb-vollgewinde': {
    pfade: ['M4 4l3-1.5 M4 4l-1.5 3 M4.5 4.5L20 20', 'M9.5 6l-3.5 3.5 M12.5 9L9 12.5 M15.5 12L12 15.5 M18.5 15L15 18.5'],
  },
  'vb-schraeg-gekreuzt': {
    pfade: ['M12 2v20', 'M4 5l16 14 M4 19L20 5'],
  },
  'vb-schraeg-zug': {
    pfade: ['M12 2v20', 'M4 3l16 11 M4 9.5l16 11'],
  },
  // Die Stütze auf ihrer Platte, darunter Mörtel und Beton.
  'vb-art-stuetzenfuss': {
    pfade: ['M8.5 2v11 M15.5 2v11', 'M2.5 17h19v5h-19z'],
    flaechen: ['M4.5 13h15v2.4h-15z'],
  },
  // Derselbe Fuss mit einem Anker auf jeder Seite der Stütze.
  'vb-art-einspannung': {
    pfade: ['M9 2v9 M15 2v9', 'M2 15h20v7H2z', 'M5 8.5V20 M19 8.5V20', 'M3.4 20h3.2 M17.4 20h3.2'],
    flaechen: ['M3 11h18v2.4H3z'],
  },
  // Eine Platte mit zwei Kopfbolzen in der Wand, daran ein Blech.
  'vb-art-ankerplatte': {
    pfade: ['M2 2h10v20H2z', 'M12 5h2v14h-2z', 'M14 8h8v8h-8z', 'M12 8H6 M12 16H6', 'M6 6v4 M6 14v4'],
  },
  'vb-ankerplatte': {
    pfade: ['M6 3h12v18H6z', 'M11 6h2v12h-2z', 'M8.5 7v.01 M15.5 7v.01 M8.5 17v.01 M15.5 17v.01'],
  },
  'vb-zustand-gerissen': {
    pfade: ['M3 3h18v18H3z', 'M13 3l-3 6l4 5l-3 7'],
  },
  'vb-zustand-ungerissen': {
    pfade: ['M3 3h18v18H3z'],
  },
  // Ein Träger auf seiner Lagerplatte, die Wand darunter.
  'vb-art-stahlauflager': {
    pfade: ['M3 3h19v8H3z', 'M3 5h19 M3 9h19', 'M2 15h11v7H2z'],
    flaechen: ['M4 12h7v2H4z'],
  },
  'vb-lagerplatte': {
    pfade: ['M12 3v9 M5 12h14', 'M4 17h16v5H4z'],
    flaechen: ['M6 13.5h12v2.4H6z'],
  },
  // Eine Holzstütze auf ihrer Platte.
  'vb-art-holzstuetze': {
    pfade: ['M7.5 2h9v11h-9z', 'M10.5 4.5v6 M13.5 4v7', 'M2.5 17h19v5h-19z'],
    flaechen: ['M5 13h14v2.4H5z'],
  },
  // Eine Schwelle mit zwei Ankern.
  'vb-art-schwellebeton': {
    pfade: ['M2 7h20v6H2z', 'M9 10h6', 'M2 15.5h20V22H2z', 'M6 4v15 M18 4v15', 'M4.6 4h2.8 M16.6 4h2.8'],
  },
  // Eine Fuge, in der sich zwei Betone gegeneinander schieben.
  'vb-art-betonierfuge': {
    pfade: ['M3 3h18v7H3z', 'M3 14h18v7H3z', 'M3 12l2-1 2 2 2-2 2 2 2-2 2 2 2-2 2 2 2-1', 'M8 6.5h8 M13.8 4.8l2.2 1.7-2.2 1.7',
      'M16 17.5H8 M10.2 15.8 8 17.5l2.2 1.7'],
  },
  // Eine Wand auf dem Fundament, die Stäbe unten mit Haken.
  'vb-art-bewehrungsanschluss': {
    pfade: ['M7 2v12 M17 2v12', 'M2 14h20v8H2z', 'M9.5 5v14.5H5 M14.5 5v14.5H19'],
  },
  // Eine Stütze mit einer Konsole, darauf die Last.
  'vb-art-konsole': {
    pfade: ['M3 2h7v20H3z', 'M10 9h10v5l-10 6', 'M5 11.5h13', 'M15.5 1.5v5 M13.8 5l1.7 1.8L17.2 5'],
    flaechen: ['M12.5 7.2h6V9h-6z'],
  },
  // Ein Träger, der mit seiner Nase auf einem Lager liegt.
  'vb-art-betonauflager': {
    pfade: ['M2 3h19v8h-7v9H2z', 'M7.5 5.5v12 M10.5 5.5v12', 'M14 16h8v6h-8z'],
    flaechen: ['M15.8 12h4v3h-4z'],
  },
  // Eine Stütze mit Trägern von beiden Seiten und einer Strebe.
  'vb-art-stahlknoten': {
    pfade: ['M9.5 1.5v21 M14.5 1.5v21', 'M1.5 7h8 M1.5 12h8', 'M14.5 7h8 M14.5 12h8', 'M14.5 21.5l7-6'],
  },
  // Bleche und ein Stab, frei zusammengesetzt, dazwischen ihre Schrauben.
  'vb-art-freierknoten': {
    pfade: ['M4.5 1.5v21', 'M4.5 6.5h9l4 5.5-4 5.5h-9', 'M11 10.5l9.5-6 M12.5 13l9.5-6', 'M11 13.5l9.5 6 M12.5 11l0 0',
      'M8 9.5v.01 M8 14.5v.01'],
  },
  'vb-teile': {
    pfade: ['M3 3v18 M7 3v18 M3 3h4 M3 21h4', 'M11 5h10v6H11z', 'M11 15h10v4H11z'],
  },
  'vb-fugen': {
    pfade: ['M2 15h20', 'M10 3v12 M14 3v12', 'M10 11l-4 4 M14 11l4 4', 'M7 19v.01 M12 19v.01 M17 19v.01'],
  },
  'vb-enden': {
    pfade: ['M2 5v14', 'M2 8L.8 10 M2 12l-1.2 2 M2 16l-1.2 2', 'M2 12h13', 'M22 12h-6 M18.2 9.8 16 12l2.2 2.2'],
  },
  'vb-anschluesse': {
    pfade: ['M9.5 1.5v21 M14.5 1.5v21', 'M1.5 9h8 M1.5 14h8', 'M14.5 9h8 M14.5 14h8'],
  },
  // Zwei Streben an der Stütze, ein Pfeil nach unten in die Fussplatte.
  'vb-vom-knoten': {
    pfade: ['M12 1.5v14 M9.8 13.3l2.2 2.2 2.2-2.2', 'M12 8L4 2 M12 8l8-6', 'M4 19h16v2.5H4z'],
  },
  // Von oben auf die Stütze geschaut, der Anschluss auf seiner Seite.
  'vb-seite-links': {
    pfade: ['M10 6v12 M18 6v12 M10 12h8', 'M2 12h8'],
  },
  'vb-seite-rechts': {
    pfade: ['M6 6v12 M14 6v12 M6 12h8', 'M14 12h8'],
  },
  'vb-seite-vorn': {
    pfade: ['M7 3v12 M17 3v12 M7 9h10', 'M12 9v13'],
  },
  'vb-seite-hinten': {
    pfade: ['M7 9v12 M17 9v12 M7 15h10', 'M12 15V2'],
  },
  // Eine Stütze, die in ihrem Köcher steckt.
  'vb-art-koecher': {
    pfade: ['M9 2h6v14H9z', 'M3 8h4v10h10V8h4v14H3z'],
  },
  'vb-koecher': {
    pfade: ['M3 5h5v12h8V5h5v16H3z', 'M8 8.5h8'],
  },
  'vb-ringe': {
    pfade: ['M3 3h18v18H3z', 'M8.5 8.5h7v7h-7z', 'M5.6 5.6h12.8v12.8H5.6z'],
  },
  'vb-senkrecht': {
    pfade: ['M3 3h18v18H3z', 'M8.5 8.5h7v7h-7z', 'M5.7 5.7v.01 M5.7 10v.01 M5.7 14v.01 M5.7 18.3v.01',
      'M18.3 5.7v.01 M18.3 10v.01 M18.3 14v.01 M18.3 18.3v.01'],
  },
  'vb-schalung-glatt': {
    pfade: ['M4 3h6v18H4z', 'M14 3h6v18h-6z'],
  },
  'vb-schalung-rau': {
    pfade: ['M4 3h6l-2 3 2 3-2 3 2 3-2 3 2 3H4z', 'M20 3h-6l2 3-2 3 2 3-2 3 2 3-2 3h6z'],
  },
  'vb-nase': {
    pfade: ['M2 3h19v8h-7v9H2z', 'M5 8.5h13.5v-3'],
  },
  'vb-aufhaengung': {
    pfade: ['M2 3h19v8h-7v9H2z', 'M5.5 5.5v12 M8.5 5.5v12 M11.5 5.5v12'],
  },
  'vb-staebe-unten': {
    pfade: ['M2 3h19v8h-7v9H2z', 'M2 17.5h9.5v-3.5'],
  },
  'vb-konsole': {
    pfade: ['M3 2h7v20H3z', 'M10 7h11v6l-11 7'],
  },
  'vb-last': {
    pfade: ['M12 2v9 M8.8 8l3.2 3.4L15.2 8', 'M3 16.5h18V22H3z'],
    flaechen: ['M6 13.4h12v3H6z'],
  },
  'vb-zugband': {
    pfade: ['M4 13V6h16v7', 'M7 9.5v.01 M17 9.5v.01', 'M4 17h16 M6.5 14.8 4 17l2.5 2.2 M17.5 14.8 20 17l-2.5 2.2'],
  },
  'vb-fuge': {
    pfade: ['M5 3h14v7H5z', 'M5 14h14v7H5z', 'M5 12l2-1 2 2 2-2 2 2 2-2 2 2 2-1'],
  },
  'vb-fugenstaebe': {
    pfade: ['M3 12h18', 'M8 3v18 M16 3v18', 'M6.6 6.5l2.8-1 M6.6 17l2.8-1 M14.6 6.5l2.8-1 M14.6 17l2.8-1'],
  },
  // Die Dicke von oben: je Seite eine Lage, oder eine in der Mitte.
  'vb-lage-beidseits': {
    pfade: ['M5 3h14v18H5z', 'M8 7v.01 M8 12v.01 M8 17v.01 M16 7v.01 M16 12v.01 M16 17v.01'],
  },
  'vb-lage-mitte': {
    pfade: ['M5 3h14v18H5z', 'M12 7v.01 M12 12v.01 M12 17v.01'],
  },
  'vb-stabende-haken': {
    pfade: ['M3 6h18', 'M10 2.5V19h7'],
  },
  'vb-stabende-gerade': {
    pfade: ['M3 6h18', 'M12 2.5V20'],
  },
  // Die Anker: Mutter, Platte und Schaft; dann, was sie im Beton hält.
  'vb-anker': {
    pfade: ['M12 2.5V21', 'M2 11.5h20', 'M8.5 21h7', 'M5 15v.01 M18.5 14.5v.01 M7 19v.01 M17 18.5v.01'],
    flaechen: ['M8.5 5h7v3h-7z', 'M4 8.6h16v2H4z'],
  },
  'vb-anker-stoss': {
    pfade: ['M10 2v17 M14 8v14', 'M8.6 7l2.8-1 M8.6 11l2.8-1 M8.6 15l2.8-1 M12.6 12l2.8-1 M12.6 16l2.8-1 M12.6 20l2.8-1', 'M2 5h6 M16 5h6'],
  },
  'vb-anker-produkt': {
    pfade: ['M12 2v7', 'M2 5h7 M15 5h7', 'M9 9h6v11H9z', 'M9 12.5h6 M9 16h6'],
  },
  'vb-anker-kopf': {
    pfade: ['M12 2v16', 'M2 5h7 M15 5h7'],
    flaechen: ['M7.5 18h9v3h-9z'],
  },
  // Die Stütze von oben, dann die Fussplatte und der Beton unter ihr.
  'vb-stuetze': {
    pfade: ['M4 5h16 M4 19h16 M12 5v14'],
  },
  'vb-fussplatte': {
    pfade: ['M3 3h18v18H3z', 'M7 7.5h10 M7 16.5h10 M12 7.5v9'],
  },
  'vb-beton': {
    pfade: ['M6 7h12 M2.5 11h19v10.5h-19z', 'M7 15v.01 M11.5 18.5v.01 M16 14.5v.01 M18 18.6v.01 M6.5 18.8v.01'],
    flaechen: ['M6 3.6h12V7H6z'],
  },
  // Was V hält: die Fläche, auf der die Platte reibt, oder die Knagge im Beton.
  'vb-schub': {
    pfade: ['M4 8h16v4H4z', 'M3 15h18', 'M5 18.5l-2 3 M10 18.5l-2 3 M15 18.5l-2 3 M20 18.5l-2 3', 'M8 4h8 M13.5 2 16 4l-2.5 2'],
  },
  'vb-schub-reibung': {
    pfade: ['M4 7h16v4H4z', 'M3 14h18', 'M5 17l-2 3 M10 17l-2 3 M15 17l-2 3 M20 17l-2 3'],
  },
  'vb-schub-knagge': {
    pfade: ['M4 4h16v4H4z', 'M9 8v9h6V8', 'M2.5 11H9 M15 11h6.5'],
  },
  'vb-halt-reibung': {
    pfade: ['M4 7h16v4H4z', 'M3 14h18', 'M5 17l-2 3 M10 17l-2 3 M15 17l-2 3 M20 17l-2 3'],
  },
  'vb-halt-produkt': {
    pfade: ['M8 2h8v9H8z', 'M8 5H5v8H2 M16 5h3v8h3', 'M2 13h20', 'M3.5 11v8 M20.5 11v8'],
  },
  // Die Richtung von V am Grundriss der Stütze: längs des Stegs, längs der Flansche.
  'vb-richtung-steg': {
    pfade: ['M4 5v10 M20 5v10 M4 10h16', 'M6 20h12 M15.5 18 18 20l-2.5 2'],
  },
  'vb-richtung-flansch': {
    pfade: ['M6 3h12 M6 15h12 M12 3v12', 'M6 20h12 M15.5 18 18 20l-2.5 2'],
  },
  // Das Holz von der Stirn, mit seinen Jahrringen.
  'vb-holz': {
    pfade: ['M5 3h14v18H5z', 'M10 21c0-4 .7-6 2-6s2 2 2 6', 'M7.3 21c0-8 1.7-12.5 4.7-12.5s4.7 4.5 4.7 12.5'],
  },
  // Stabdübel: glatte Stifte ohne Kopf, von der Seite und im Raster.
  'vb-stabduebel': {
    pfade: ['M3 5h18v4H3z', 'M6 14a2 2 0 1 0 .01 0z M12 14a2 2 0 1 0 .01 0z M18 14a2 2 0 1 0 .01 0z'],
  },
  // Ein Bolzen von der Seite: Kopf, Schaft und Mutter.
  'vb-bolzen': {
    pfade: ['M3 7.5h3.5v9H3z', 'M6.5 10h14.5v4H6.5z', 'M15.5 7.5h3.5v9h-3.5z'],
  },
  // Das Holz von der Stirn zwischen zwei Blechen, der Bolzen durch alles.
  'vb-aussenbleche': {
    pfade: ['M7 4h10v16H7z', 'M2.5 12h19'],
    flaechen: ['M4.6 6h2.4v12H4.6z', 'M17 6h2.4v12H17z'],
  },
  // Ein Nagel mit Kopf und Spitze, darunter einer von hinten gesehen.
  'vb-naegel': {
    pfade: ['M3 4.5v7 M3 7h14l3.5 1L17 9H3 M7 7v2 M10 7v2 M13 7v2', 'M12 13.5a3.5 3.5 0 1 0 .01 0z M12 17v.01'],
  },
  // Ein Lochblech von vorn.
  'vb-lochblech': {
    pfade: ['M3 5h18v14H3z',
      'M7 8.5v.01 M12 8.5v.01 M17 8.5v.01 M7 12v.01 M12 12v.01 M17 12v.01 M7 15.5v.01 M12 15.5v.01 M17 15.5v.01'],
  },
  // Zwei Bleche in ihren Schlitzen, von der Stirn.
  'vb-schlitzbleche': {
    pfade: ['M3 5h18v14H3z'],
    flaechen: ['M7.8 2.5h2v19h-2z', 'M14.2 2.5h2v19h-2z'],
  },
  // Der Stab im Schnitt: ein Winkel.
  'vb-stab': {
    pfade: ['M5 3h4v12h12v4H5z'],
  },
  // Die Platte von vorn: der Steg dahinter, zwei Spalten Schrauben.
  'vb-stirnplatte': {
    pfade: ['M4 3h16v18H4z', 'M8 7v.01 M8 12v.01 M8 17v.01 M16 7v.01 M16 12v.01 M16 17v.01'],
    strich: ['M11 3v18 M13 3v18'],
  },
  // Das Knotenblech auf seiner Naht.
  'vb-knotenblech': {
    pfade: ['M2.5 18.5h19 M2.5 22h19', 'M5 18.5V10l7-6.5L19 10v8.5'],
    flaechen: ['M5 18.5l-2.6 0L5 15.6z', 'M19 18.5l2.6 0L19 15.6z'],
  },
  // Das Rohr von seiner Stirn, der Schlitz in der Mitte und das Blech darin.
  'vb-rohr': {
    pfade: ['M7 4h10a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z',
      'M8.5 7h7v10h-7z'],
    flaechen: ['M11 1.5h2v21h-2z'],
  },
  // Der Schlitz im Rohr von der Seite, mit den Nähten längs.
  'vb-rohrschlitz': {
    pfade: ['M4 6h17.5 M4 18h17.5 M4 6v12'],
    flaechen: ['M4 4.4h10V6H4z', 'M4 18h10v1.6H4z'],
    strich: ['M14 2v20'],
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
  // Ein Träger am Hauptträger, oben ausgeklinkt.
  'vb-ausklinkung': {
    pfade: ['M3 2.5v19 M3 5h5 M3 19h5', 'M6 11h6V5h9.5 M6 11v7h15.5'],
  },
  // Das Ende eines Trägers von der Seite: voll, oben und beidseits ausgeklinkt.
  'vb-ende-keine': {
    pfade: ['M4 5v14 M4 5h17 M4 19h17', 'M4 7.5h17 M4 16.5h17'],
  },
  'vb-ende-oben': {
    pfade: ['M4 10h7V5h10 M4 10v9h17', 'M11 7.5h10 M4 16.5h17'],
  },
  'vb-ende-beidseits': {
    pfade: ['M4 10h7V5h10 M4 10v4h7v5h10', 'M11 7.5h10 M11 16.5h10'],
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
