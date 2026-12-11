/**
 * standort.js -- der Standort im Erdbeben: Zone, Baugrund und Bauwerksklasse,
 * je ein Schalter, und ihr Wort in einer Zeile. Gleich im Gebäude, an der
 * Böschung und an der Querlast einer Wand; die Stellungen und ihre Titel
 * kommen aus dem Katalog (`katalog.erdbeben`, opencivil/erdbeben/standort.py).
 *
 * Bis 2026-12-11 baute jede der drei Masken ihre Schalter selbst, mit
 * eigenen Titeln.
 */

import { wahlBlock, wahlSchalter } from './bausteine.js';
import { katalog } from './zustand.js';

/** Das Wort einer Stellung, wie der Katalog sie nennt: «Z2». */
const wort = (liste, wert) => katalog('erdbeben', liste).find((w) => w.wert === wert)?.beschriftung || '';

/**
 * Die drei Schalter des Standorts. `aendern` nimmt, was den Eintrag ändert;
 * `klassentitel` sagt, um welches Bauwerk es bei der Bauwerksklasse geht.
 */
export function standortWahl(eintrag, aendern, klassentitel = 'Wie wichtig das Gebäude nach einem Beben ist') {
  const schalter = (liste, feld, titel) => wahlSchalter({
    werte: katalog('erdbeben', liste), gewaehlt: eintrag[feld], titel,
    setzen: (w) => aendern((x) => { x[feld] = w; }),
  });
  return [
    wahlBlock('Erdbebenzone', schalter('zonen', 'zone', 'Die Zone des Standorts')),
    wahlBlock('Baugrundklasse', schalter('baugrund', 'baugrund', 'Die Klasse des Baugrunds am Standort')),
    wahlBlock('Bauwerksklasse', schalter('bauwerksklassen', 'bauwerksklasse', klassentitel)),
  ];
}

/** Der Standort in einer Zeile: «Zone Z2, Baugrund C, BWK II». */
export function standortWort(eintrag) {
  return `Zone ${wort('zonen', eintrag.zone)}, Baugrund ${wort('baugrund', eintrag.baugrund)}, `
    + `BWK ${wort('bauwerksklassen', eintrag.bauwerksklasse)}`;
}
