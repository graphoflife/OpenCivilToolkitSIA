/**
 * sinnbilder_schnee_wind.js -- die Zeichen von Schnee und Wind.
 *
 * Gebaut wie die Zeichen in sinnbilder.js und dort unter ihrem Namen zu haben
 * (`sinnbild`): ihr Knopf links, ihre Kacheln und die Bilder der Dachformen.
 *
 * Ohne Imports: tests/test_bauteilarten.py liest die Namen aus dem Text.
 */

export const ZEICHEN = {
  // Der Knopf links: ein Haus, darauf der Schnee, links der Wind.
  schnee_wind: {
    pfade: ['M9 21V12.5L15 8l6 4.5V21z', 'M8.5 9.5 15 4.6l6.5 4.9',
      'M1.5 14h5 M4.9 12.4 6.5 14l-1.6 1.6', 'M2.5 18.5h4 M4.9 16.9l1.6 1.6-1.6 1.6'],
  },
  // Der Ort: ein Berg, daneben das Mass seiner Höhe, gestrichelt das Meer.
  'sw-ort': {
    pfade: ['M6 20 13.5 5 21 20', 'M10.8 10.4l1.8 1.5 1.4-1.5 2.2 1.5', 'M3 5v15 M1.6 6.6 3 5l1.4 1.6 M1.6 18.4 3 20l1.4-1.6'],
    strich: ['M2 20h20'],
  },
  // Der Grundriss, gestrichelt der First.
  'sw-gebaeude': {
    pfade: ['M4 5h16v14H4z'],
    strich: ['M4 12h16'],
  },
  // Links der höhere Bau, rechts das Dach mit dem Dreieck.
  'sw-sprung': {
    pfade: ['M2.5 21V3H9v18', 'M9 13.5h12.5V21', 'M9 6.5 18 13.5'],
    strich: ['M2 21h20'],
  },
  // Drei Böen gegen eine Wand.
  'sw-wind': {
    pfade: ['M17 3v18h4.5V3z', 'M2 7h11 M11 5l2 2-2 2', 'M4.5 12H13 M11 10l2 2-2 2', 'M2 17h11 M11 15l2 2-2 2'],
  },
  'dachform-flach': { pfade: ['M4 20V8h16v12z'] },
  'dachform-sattel': { pfade: ['M4 20v-8l8-6 8 6v8z'] },
  'dachform-pult': { pfade: ['M4 20V6l16 6v8z'] },
};
