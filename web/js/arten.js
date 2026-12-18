/**
 * arten.js -- die Bauteilarten der Oberfläche, je einmal.
 *
 * Was man von einer Art wissen muss, ohne ihre App zu kennen: ihre Liste im
 * Projekt, wie Auswahl und Rechenkern sie nennen, ihr Knopf links und wie
 * ein neuer Eintrag heisst. Wer alle Bauteile durchgeht -- Kennungen,
 * Baum, Editor, Zusammenfassung, Diagramme --, geht diese Liste durch; eine
 * neue Art kommt hier dazu und in ihre eigenen Module.
 *
 * Liste, Vorsilbe und Namensraum stehen ebenso im Kern, im Steckbrief
 * `BAUTEILE` (opencivil/projekt/aufbau/__init__.py); tests/test_arten_js.py hält
 * beide gleich.
 *
 * Die Wörter stehen in der Sprache der Seite; `plus` ist der ganze Satz auf
 * dem Knopf für einen neuen Eintrag, nicht aus `einzahl` zusammengesetzt.
 */

import { t } from './sprache.js';

export const ARTEN = [
  {
    /** Wie die Auswahl sie nennt -- und der Anfang ihres Namensraums: querschnitt.q1. */
    art: 'querschnitt',
    /** Ihre Liste im Projekt. */
    liste: 'querschnitte',
    /** Womit ihre Kennungen beginnen. */
    vorsilbe: 'q',
    /** Ihr Knopf links: das Zeichen (sinnbilder.js) und der Name, mit weichem Trennstrich. */
    zeichen: 'platte',
    knopf: t('Stahl\u00ADbeton-Platten'),
    titel: t('Stahlbeton-Platten'),
    /** Was über ihrem Editor steht, wie ein Eintrag heisst, der Knopf für einen neuen. */
    bezeichnung: t('Stahlbeton-Platte'),
    einzahl: t('Platte'),
    plus: t('Platte hinzufügen'),
    leer: t('keine Platte'),
    /** Ob sie Nachweise führt -- dann steht in der Zusammenfassung ihre Tabelle. */
    nachweise: true,
  },
  {
    art: 'querschnittsanalyse',
    liste: 'querschnittsanalysen',
    vorsilbe: 'a',
    zeichen: 'analyse',
    knopf: t('Quer\u00ADschnitts\u00ADanalyse'),
    titel: t('Querschnittsanalyse'),
    bezeichnung: t('Querschnittsanalyse'),
    einzahl: t('Querschnittsanalyse'),
    plus: t('Querschnittsanalyse hinzufügen'),
    leer: t('keine Querschnittsanalyse'),
    nachweise: true,
  },
  {
    art: 'balkensystem',
    liste: 'balkensysteme',
    vorsilbe: 'r',
    zeichen: 'balkensystem',
    knopf: t('2D Balken\u00ADsysteme'),
    titel: t('2D Balkensysteme'),
    bezeichnung: t('2D-Balkensystem'),
    einzahl: t('Balkensystem'),
    plus: t('Balkensystem hinzufügen'),
    leer: t('kein Balkensystem'),
    nachweise: false,
  },
  {
    art: 'balkensystem3d',
    liste: 'balkensysteme3d',
    vorsilbe: 'u',
    zeichen: 'balkensystem3d',
    knopf: t('3D Balken\u00ADsysteme'),
    titel: t('3D Balkensysteme'),
    bezeichnung: t('3D-Balkensystem'),
    einzahl: t('3D-Balkensystem'),
    plus: t('3D-Balkensystem hinzufügen'),
    leer: t('kein 3D-Balkensystem'),
    nachweise: false,
  },
  {
    art: 'balkensystem_analytisch',
    liste: 'balkensysteme_analytisch',
    vorsilbe: 'y',
    zeichen: 'balkensystem_analytisch',
    knopf: t('Balken\u00ADsystem analytisch'),
    titel: t('Balkensysteme analytisch'),
    bezeichnung: t('Balkensystem analytisch'),
    einzahl: t('Balkensystem analytisch'),
    plus: t('Balkensystem analytisch hinzufügen'),
    leer: t('kein Balkensystem analytisch'),
    nachweise: false,
  },
  {
    art: 'decke',
    liste: 'decken',
    vorsilbe: 'e',
    zeichen: 'decke',
    knopf: t('Decken'),
    titel: t('Decken'),
    bezeichnung: t('Stahlbetondecke'),
    einzahl: t('Decke'),
    plus: t('Decke hinzufügen'),
    leer: t('keine Decke'),
    nachweise: false,
  },
  {
    art: 'durchstanzen',
    liste: 'durchstanzstellen',
    vorsilbe: 'd',
    zeichen: 'durchstanzen',
    knopf: t('Durch\u00ADstanzen'),
    titel: t('Durchstanzen'),
    bezeichnung: t('Durchstanznachweis'),
    einzahl: t('Durchstanzstelle'),
    plus: t('Durchstanzstelle hinzufügen'),
    leer: t('keine Durchstanzstelle'),
    nachweise: true,
  },
  {
    art: 'fachwerkmodell',
    liste: 'fachwerkmodelle',
    vorsilbe: 'f',
    zeichen: 'fachwerkmodell',
    knopf: t('Fach\u00ADwerk\u00ADmodelle'),
    titel: t('Fachwerkmodelle'),
    bezeichnung: t('Fachwerkmodell einer Scheibe'),
    einzahl: t('Fachwerkmodell'),
    plus: t('Fachwerkmodell hinzufügen'),
    leer: t('kein Fachwerkmodell'),
    nachweise: false,
  },
  {
    art: 'mauerwerk',
    liste: 'mauerwerke',
    vorsilbe: 'm',
    zeichen: 'mauerwerk',
    knopf: t('Mauer\u00ADwerk'),
    titel: t('Mauerwerk'),
    bezeichnung: t('Wand aus Mauerwerk'),
    einzahl: t('Wand'),
    plus: t('Wand hinzufügen'),
    leer: t('keine Wand'),
    nachweise: true,
  },
  {
    art: 'grundbruch',
    liste: 'grundbrueche',
    vorsilbe: 'g',
    zeichen: 'grundbruch',
    knopf: t('Grund\u00ADbruch'),
    titel: t('Grundbruch'),
    bezeichnung: t('Grundbruch und Gleiten'),
    einzahl: t('Grundbruch'),
    plus: t('Grundbruch hinzufügen'),
    leer: t('kein Grundbruch'),
    nachweise: true,
  },
  {
    art: 'setzung',
    liste: 'setzungen',
    vorsilbe: 'w',
    zeichen: 'setzung',
    knopf: t('Setzung'),
    titel: t('Setzung'),
    bezeichnung: t('Setzungsberechnung'),
    einzahl: t('Setzung'),
    plus: t('Setzung hinzufügen'),
    leer: t('keine Setzung'),
    nachweise: true,
  },
  {
    art: 'pfahl',
    liste: 'pfaehle',
    vorsilbe: 't',
    zeichen: 'pfahl',
    knopf: t('Pfähle'),
    titel: t('Pfähle'),
    bezeichnung: t('Pfahl'),
    einzahl: t('Pfahl'),
    plus: t('Pfahl hinzufügen'),
    leer: t('kein Pfahl'),
    nachweise: true,
  },
  {
    art: 'boeschung',
    liste: 'boeschungen',
    vorsilbe: 'n',
    zeichen: 'boeschung',
    knopf: t('Böschungs\u00ADstabilität'),
    titel: t('Böschungsstabilität'),
    bezeichnung: t('Böschung'),
    einzahl: t('Böschung'),
    plus: t('Böschung hinzufügen'),
    leer: t('keine Böschung'),
    nachweise: true,
  },
  {
    // Ohne Nachweis: die Bemessungswerte stehen als Kennzahlen in der
    // Zusammenfassung, für den Nachweis der Wand, der anderswo geführt wird.
    art: 'erddruck',
    liste: 'erddruecke',
    vorsilbe: 'k',
    zeichen: 'erddruck',
    knopf: t('Erddruck'),
    titel: t('Erddruck'),
    bezeichnung: t('Erddruck auf eine Wand'),
    einzahl: t('Erddruck'),
    plus: t('Erddruck hinzufügen'),
    leer: t('kein Erddruck'),
    nachweise: false,
  },
  {
    art: 'erdbeben',
    liste: 'erdbeben',
    vorsilbe: 'h',
    zeichen: 'erdbeben',
    knopf: t('Erdbeben'),
    titel: t('Erdbeben'),
    bezeichnung: t('Erdbeben – Ersatzkraftverfahren'),
    einzahl: t('Gebäude'),
    plus: t('Gebäude hinzufügen'),
    leer: t('kein Gebäude'),
    nachweise: true,
  },
];

/** Die Art, die die Auswahl so nennt -- `undefined` beim Material. */
export function artVon(name) {
  return ARTEN.find((a) => a.art === name);
}
