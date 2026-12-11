/**
 * sinnbilder_querschnittsanalyse.js -- die Zeichen der Querschnittsanalyse.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): ihr Knopf links, ihre Kacheln, die Werkzeuge ihres
 * Zeichenfensters und die Bilder der Stellungen ihrer Schalter. Was mehr als
 * eine App zeigt, steht dort.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

// Was ein Stab ohne Imperfektion trüge, χ über λ̄ bis 2.5: eins bis λ̄ = 1,
// dann nach Euler 1/λ̄² -- die Grenze, unter der jede Knickspannungskurve liegt.
const EULER = 'M4 5L10.4 5L11.7 9.6L13 12.3L14.2 14.1L15.5 15.4L16.8 16.2L18.1 16.9L20 17.6';

export const ZEICHEN = {
  // -- Der Knopf links ------------------------------------------------------

  // Ein gezeichneter Querschnitt: ein T mit Stäben.
  analyse: {
    pfade: ['M4 4h16v5h-5v11H9V9H4z'],
    kreise: [[11, 17.5, 0.9], [13, 17.5, 0.9], [6.5, 6.5, 0.9], [17.5, 6.5, 0.9]],
  },

  // -- Die Kacheln ----------------------------------------------------------

  // Ein Stahlträger im Schnitt, der seitlich ausweicht und sich dabei
  // verdreht -- gestrichelt, wo er stand: Knicken und Kippen.
  stabilitaet: {
    pfade: ['M13.6 4.1L21.2 6.8 M8.8 17.2L16.4 19.9 M17.4 5.4L12.6 18.6'],
    strich: ['M4 5h8 M4 19h8 M8 5v14'],
  },
  // Aus dem Balkensystem: ein Träger auf zwei Lagern, darauf eine Stelle;
  // ein Pfeil führt von ihr zum Querschnitt darunter.
  aus_system: {
    pfade: ['M3 6h18', 'M5 6l-2 3h4z M19 6l-2 3h4z', 'M12 8.5v5 M10.2 11.7l1.8 1.8 1.8-1.8',
      'M9 16h6v6H9z'],
    kreise: [[12, 6, 1.4]],
  },
  // Der Schubfluss: ein Plattenbalken im Schnitt, gestrichelt die Schnitte
  // am Steg, aus ihnen die Pfeile in die Flanschen, die sie abtrennen.
  schubfluss: {
    pfade: ['M2.5 4h19v5h-6.5v11h-5V9H2.5z', 'M8.5 6.5H4.6 M5.9 5.2L4.6 6.5l1.3 1.3',
      'M15.5 6.5h3.9 M18.1 5.2l1.3 1.3-1.3 1.3'],
    strich: ['M10 4v5 M14 4v5'],
  },
  // Der Längsschub der Blechverbunddecke: die Decke in der Ansicht, unten
  // voll ihr Blech -- darüber und darunter je ein Pfeil, wie Beton und Blech
  // gegeneinander gleiten wollen.
  laengsschub: {
    pfade: ['M3 7h18v8H3z', 'M6 4h10 M14 2.5l2 1.5-2 1.5', 'M18 19.5H8 M10 18l-2 1.5 2 1.5'],
    flaechen: ['M3 15h18v1.6H3z'],
  },

  // -- Die Werkzeuge des Zeichenfensters ------------------------------------

  // Ein T-Balken, dessen Umriss noch offen ist: der Querschnitt, wie man ihn
  // zeichnet -- Ecke um Ecke, der Stift unten rechts am Steg.
  'cad-querschnitt': {
    pfade: ['M9.5 20V9H3V4h18v5h-4.5v6'],
    voll: [[9.5, 20, 1.3], [16.5, 15, 1.7]],
  },
  // Ein Walzprofil im Schnitt -- ein I.
  'cad-stahlprofil': {
    pfade: ['M5.5 4h13v3h-5v10h5v3h-13v-3h5V7h-5z'],
  },
  // Eine Blechverbunddecke im Schnitt: der Beton über seinem Trapezblech.
  'cad-blechdecke': {
    pfade: ['M2.5 5.5h19 M2.5 5.5v12 M21.5 5.5v6',
      'M2.5 17.5h3l2.5-6h4l2.5 6h3l2.5-6h1.5'],
  },
  // Ein Balken im Schnitt, unten seine Stäbe.
  'cad-bewehrung': {
    pfade: ['M6 3h12v18H6z'],
    voll: [[9.2, 16.6, 1.6], [14.8, 16.6, 1.6], [9.2, 7.4, 1.2], [14.8, 7.4, 1.2]],
  },
  // Stäbe auf einer Linie -- eine Linienbewehrung.
  'cad-linienbewehrung': {
    pfade: ['M3 12h18'],
    voll: [[6, 12, 2], [12, 12, 2], [18, 12, 2]],
  },
  // Ein einzelner Stab.
  'cad-punktbewehrung': {
    pfade: ['M12 3.5v3.5 M12 17v3.5 M3.5 12H7 M17 12h3.5'],
    voll: [[12, 12, 3]],
  },
  // Ein Spannglied im Schnitt: das Hüllrohr mit seinen Litzen.
  'cad-spannglied': {
    kreise: [[12, 12, 7.5]],
    voll: [[12, 9.2, 2], [9.6, 13.6, 2], [14.4, 13.6, 2]],
  },
  // Eine Wand als Band, gestrichelt ihre Achse -- wie in der Zeichnung.
  'cad-schubwand': {
    pfade: ['M3 7.5h18v9H3z'],
    strich: ['M5 12h14'],
  },
  // Ein Schnitt für den Schubfluss: ein Querschnitt, strichpunktiert die
  // Strecke quer durch ihn, aus ihrer Mitte der Pfeil zum Teil, den sie abtrennt.
  'cad-schubschnitt': {
    pfade: ['M5 4h14v16H5z', 'M2.5 13h3 M7.5 13h2 M11.5 13h1 M14.5 13h2 M18.5 13h3',
      'M12 12V6.5 M10.3 8.2L12 6.5l1.7 1.7'],
  },
  // Eine Linie, die nicht mitrechnet: gestrichelt, mit ihren Enden.
  'cad-hilfslinie': {
    strich: ['M5.5 18.5l13-13'],
    kreise: [[4.5, 19.5, 1.6], [19.5, 4.5, 1.6]],
  },
  // Eine Vorlage: ein Blatt mit einem T-Balken.
  'cad-vorlage': {
    pfade: ['M4 3.5h16v17H4z', 'M7.5 8h9 M12 8v8.5'],
  },

  // -- Die Stellungen der Schalter ------------------------------------------

  // Wie die Stäbe auf einer Linie liegen: verschmiert ein Band; n Stäbe
  // gleich verteilt, das Mass über die ganze Linie; im Abstand s, das Mass
  // zwischen zweien.
  'linie-flaeche': {
    flaechen: ['M3 10.5h18v3H3z'],
  },
  'linie-anzahl': {
    pfade: ['M4 13.5h16', 'M4 7.5h16 M4 6v3 M20 6v3'],
    voll: [[4, 13.5, 1.8], [9.33, 13.5, 1.8], [14.67, 13.5, 1.8], [20, 13.5, 1.8]],
  },
  'linie-teilung': {
    pfade: ['M4 13.5h16', 'M9.33 7.5h5.34 M9.33 6v3 M14.67 6v3'],
    voll: [[4, 13.5, 1.8], [9.33, 13.5, 1.8], [14.67, 13.5, 1.8], [20, 13.5, 1.8]],
  },
  // Die Linie mit ihren Enden: ein Stab genau am Anfang, das Ende frei -- und
  // umgekehrt. Der Strich steht nur am freien Ende; mit einem an beiden Enden
  // sahen sich die zwei Bilder in 18 px zu ähnlich.
  'linie-starteisen': {
    pfade: ['M4 12h16', 'M20 8v8'],
    voll: [[4, 12, 2.3], [9.33, 12, 1.6], [14.67, 12, 1.6]],
  },
  'linie-endeisen': {
    pfade: ['M4 12h16', 'M4 8v8'],
    voll: [[9.33, 12, 1.6], [14.67, 12, 1.6], [20, 12, 2.3]],
  },
  // Wie ein Spannglied zählt, als Spannung über der Dehnung des Betons an
  // seiner Stelle: mit Vordehnung trägt es schon bei null, der volle Punkt;
  // schlaff beginnt es bei null und bleibt um σ_p∞ tiefer -- gestrichelt,
  // was es mit Vordehnung trüge.
  'wirkung-vordehnung': {
    achsen: true,
    pfade: ['M4 11.5L8.5 6H20'],
    voll: [[4, 11.5, 1.8]],
  },
  'wirkung-restfestigkeit': {
    achsen: true,
    pfade: ['M4 20L8.5 14.5H20'],
    strich: ['M8.5 6H20'],
  },
  // Der Querschnitt mit seiner Druckzone, voll: über einer waagrechten
  // Nulllinie, wenn er nur um y gebogen wird, sonst über einer schiefen.
  'biegung-einachsig': {
    pfade: ['M7 3h10v18H7z', 'M3 10h18'],
    flaechen: ['M7 3h10v7H7z'],
  },
  'biegung-zweiachsig': {
    pfade: ['M7 3h10v18H7z', 'M3 14L21 6'],
    flaechen: ['M7 3h10v4.78L7 12.22z'],
  },
  // Die Knickspannungskurve: aus dem Profil das I, dessen Form nach Figur 7
  // die Kurve bestimmt; sonst χ über λ̄ nach (8), mit dem α_K der Kurve
  // gerechnet, unter der Grenze ohne Imperfektion (gestrichelt). Je
  // grösser α_K, desto tiefer die Kurve.
  'knickkurve-profil': {
    pfade: ['M5 4h14v3h-5.5v10H19v3H5v-3h5.5V7H5z'],
  },
  'knickkurve-a': {
    achsen: true,
    pfade: ['M4 5L5.3 5L6.6 5.7L7.8 6.7L9.1 8.1L10.4 10L11.7 12.1L13 13.7L14.2 15L15.5 15.9'
      + 'L16.8 16.7L18.1 17.2L19.4 17.6'],
    strich: [EULER],
  },
  'knickkurve-b': {
    achsen: true,
    pfade: ['M4 5L5.3 5L6.6 6.1L7.8 7.4L9.1 9.1L10.4 11L11.7 12.8L13 14.3L14.2 15.4L15.5 16.2'
      + 'L16.8 16.9L18.1 17.4L19.4 17.7'],
    strich: [EULER],
  },
  'knickkurve-c': {
    achsen: true,
    pfade: ['M4 5L5.3 5L6.6 6.5L7.8 8.2L9.1 10.1L10.4 11.9L11.7 13.5L13 14.8L14.2 15.7'
      + 'L15.5 16.5L16.8 17.1L18.1 17.5L19.4 17.9'],
    strich: [EULER],
  },
  'knickkurve-d': {
    achsen: true,
    pfade: ['M4 5L5.3 5L6.6 7.2L7.8 9.3L9.1 11.3L10.4 13L11.7 14.4L13 15.4L14.2 16.2'
      + 'L15.5 16.9L16.8 17.4L18.1 17.7L19.4 18'],
    strich: [EULER],
  },
  // Die Feuchteklasse des Holzes: auf der Kachel ein Tropfen. Je Klasse, wo
  // der Balken (voll) steht: im Haus; unter einem offenen Dach, der Regen
  // von der Seite; halb im Wasser.
  feuchteklasse: {
    pfade: ['M12 3.5C10 7 6.5 10.5 6.5 14.5a5.5 5.5 0 0 0 11 0C17.5 10.5 14 7 12 3.5z'],
  },
  'feuchteklasse-1': {
    pfade: ['M3 11L12 4l9 7', 'M5 9.5V20h14V9.5'],
    flaechen: ['M8.5 14h7v4h-7z'],
  },
  'feuchteklasse-2': {
    pfade: ['M2.5 9.5L11 4l8.5 5.5', 'M19.5 11.5l-2 3.5 M22.5 12.5l-2 3.5 M21 17.5l-2 3.5'],
    flaechen: ['M4.5 12.5h9v4h-9z'],
  },
  'feuchteklasse-3': {
    pfade: ['M3 13q2.25-1.8 4.5 0t4.5 0t4.5 0t4.5 0', 'M3 18q2.25-1.8 4.5 0t4.5 0t4.5 0t4.5 0'],
    flaechen: ['M7 7h10v7H7z'],
  },
  // Die Verdübelung im Verbund: auf der Kachel Platte und Träger in der
  // Ansicht, dazwischen die Kopfbolzendübel. Je Stellung der Querschnitt mit
  // seiner Dehnung daneben: voll verdübelt eine Gerade über Beton und Stahl;
  // mit Dübeln springt sie an der Fuge (gestrichelt, der Schlupf), und Beton
  // und Stahl haben je ihre Nulllinie.
  verduebelung: {
    pfade: ['M2 3.5h20v7H2z', 'M6 10.5V6.5 M4.8 6.5h2.4', 'M12 10.5V6.5 M10.8 6.5h2.4',
      'M18 10.5V6.5 M16.8 6.5h2.4', 'M2 13v5.5 M22 13v5.5'],
    flaechen: ['M2 10.5h20V13H2z', 'M2 18.5h20V21H2z'],
  },
  'verduebelung-voll': {
    pfade: ['M2 3.5h9v5H2z', 'M3.5 9.3h6 M6.5 9.3v10.4 M3.5 19.7h6', 'M16.5 3.5v16.2',
      'M19.5 3.5L13.5 19.7'],
  },
  'verduebelung-kopfbolzen': {
    pfade: ['M2 3.5h9v5H2z', 'M3.5 9.3h6 M6.5 9.3v10.4 M3.5 19.7h6', 'M6.5 8.5V5.8 M5.3 5.8h2.4',
      'M16.5 3.5v16.2', 'M19.5 3.5L15 8.9', 'M19 8.9L13.5 19.7'],
    strich: ['M15 8.9h4'],
  },
  // Wo das Feld der Decke liegt: ein Einfeld auf zwei Lagern; das End- und
  // ein Innenfeld einer durchlaufenden Decke, gestrichelt ihre Nachbarfelder.
  'blechfeld-einfeld': {
    pfade: ['M4 11h16', 'M4 11l-1.6 2.8h3.2z', 'M20 11l-1.6 2.8h3.2z'],
  },
  'blechfeld-endfeld': {
    pfade: ['M3 11h10', 'M3 11l-1.6 2.8h3.2z', 'M13 11l-1.6 2.8h3.2z', 'M21 11l-1.6 2.8h3.2z'],
    strich: ['M13 11h8'],
  },
  'blechfeld-innenfeld': {
    pfade: ['M8 11h8', 'M2.5 11l-1.6 2.8h3.2z', 'M8 11l-1.6 2.8h3.2z', 'M16 11l-1.6 2.8h3.2z',
      'M21.5 11l-1.6 2.8h3.2z'],
    strich: ['M2.5 11H8 M16 11h5.5'],
  },
  // Wie die Last auf dem Feld steht: gleichmässig verteilt, oder zwei
  // Einzellasten, je im Abstand a von ihrem Lager -- unten sein Mass.
  'blechlast-gleichmaessig': {
    pfade: ['M4 14h16', 'M4 14l-1.6 2.8h3.2z', 'M20 14l-1.6 2.8h3.2z', 'M4 5.5h16',
      'M6 5.5v6 M10 5.5v6 M14 5.5v6 M18 5.5v6',
      'M5 10.3l1 1.2 1-1.2 M9 10.3l1 1.2 1-1.2 M13 10.3l1 1.2 1-1.2 M17 10.3l1 1.2 1-1.2'],
  },
  'blechlast-einzellasten': {
    pfade: ['M4 14h16', 'M4 14l-1.6 2.8h3.2z', 'M20 14l-1.6 2.8h3.2z',
      'M9 4v8 M7.6 10.6L9 12l1.4-1.4', 'M15 4v8 M13.6 10.6L15 12l1.4-1.4',
      'M4 20h5 M4 18.8v2.4 M9 18.8v2.4'],
  },
};
