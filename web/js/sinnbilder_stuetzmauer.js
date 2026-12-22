/**
 * sinnbilder_stuetzmauer.js -- die Zeichen der Stützmauer.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): ihr Knopf links und ihre Kacheln. Was mehr als eine App
 * zeigt, steht dort.
 *
 * Wie in der Zeichnung steht vorn links und der Boden rechts der Mauer.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // Der Knopf links: die Winkelstützmauer, dahinter das Gelände, vorn das
  // tiefere; gestrichelt die gedachte Ebene am Ende der Fussplatte.
  stuetzmauer: {
    pfade: ['M8 3h3v14h8v4H4v-4h4z', 'M11 3h10.5', 'M1.5 14h6.5'],
    strich: ['M19 3v14'],
  },
  // Die Form: die Mauer allein, unten das Mass ihrer Breite.
  'sm-form': {
    pfade: ['M8.5 2.5h2.5v11h8.5v3.5h-15v-3.5h4z',
      'M4.5 20.5h15 M6 19.2l-1.5 1.3L6 21.8 M18 19.2l1.5 1.3-1.5 1.3'],
  },
  // Die Bauarten: die Wand auf ihrer Fussplatte, der dicke Klotz, je mit dem
  // Gelände dahinter und davor.
  'mauerart-winkel': {
    pfade: ['M8 4h2.5v13H18v3.5H4.5V17H8z', 'M10.5 4h11', 'M1.5 14.5H8'],
  },
  'mauerart-gewicht': {
    pfade: ['M10 4h4l3 16.5H4.5z', 'M14 4h7.5', 'M1.5 14.5h5'],
  },
  // Das Gelände hinter der Mauer, ansteigend, darauf zwei Pfeile der Auflast.
  'sm-gelaende': {
    pfade: ['M6 9h2.5v8.5h8V21H3v-3.5h3z', 'M8.5 9l13-3.5', 'M1.5 15.5H6',
      'M12.5 2.5v4.8 M11.2 6l1.3 1.3L13.8 6', 'M17.5 1.2V6 M16.2 4.7 17.5 6l1.3-1.3'],
  },
  // Die Last am Kopf der Wand: eine Kraft nach unten, eine nach vorn.
  'sm-kopf': {
    pfade: ['M11.5 10h4v11.5h-4z', 'M13.5 2v6.5 M11.8 6.8l1.7 1.7 1.7-1.7',
      'M9.5 12.5H3 M4.8 10.8 3 12.5l1.8 1.7'],
  },
};
