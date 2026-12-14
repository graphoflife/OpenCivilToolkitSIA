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
import { t } from './sprache.js';
import { katalog, stellungWort } from './zustand.js';

/** Das Wort einer Stellung, wie der Katalog sie nennt: «Z2». */
const wort = (liste, wert) => stellungWort(katalog('erdbeben', liste), wert);

/**
 * Die drei Schalter des Standorts. `aendern` nimmt, was den Eintrag ändert;
 * `klassentitel` sagt, um welches Bauwerk es bei der Bauwerksklasse geht.
 */
export function standortWahl(eintrag, aendern,
  klassentitel = t('Wie wichtig das Gebäude nach einem Beben ist')) {
  const schalter = (liste, feld, titel) => wahlSchalter({
    werte: katalog('erdbeben', liste), gewaehlt: eintrag[feld], titel,
    setzen: (w) => aendern((x) => { x[feld] = w; }),
  });
  return [
    wahlBlock(t('Erdbebenzone'), schalter('zonen', 'zone', t('Die Zone des Standorts'))),
    wahlBlock(t('Baugrundklasse'),
      schalter('baugrund', 'baugrund', t('Die Klasse des Baugrunds am Standort'))),
    wahlBlock(t('Bauwerksklasse'), schalter('bauwerksklassen', 'bauwerksklasse', klassentitel)),
  ];
}

/** Der Standort in einer Zeile: «Zone Z2, Baugrund C, BWK II». */
export function standortWort(eintrag) {
  return t('Zone {zone}, Baugrund {baugrund}, BWK {klasse}', {
    zone: wort('zonen', eintrag.zone),
    baugrund: wort('baugrund', eintrag.baugrund),
    klasse: wort('bauwerksklassen', eintrag.bauwerksklasse),
  });
}
