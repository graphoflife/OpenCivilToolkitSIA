/**
 * vb_maske.js -- was die Masken aller Arten einer Verbindung teilen: die
 * Schalter aus dem Katalog und die Hilfe ihrer Kapitel.
 */

import { wahlSchalter } from './bausteine.js';
import { katalog } from './zustand.js';

/** Was hinter dem Fragezeichen eines Kapitels einer Art steht (opencivil/verbindungen/hilfe.py). */
export const hilfeVon = (art, kapitel) => katalog('verbindung', 'hilfe', art, kapitel);

/** Ein Schalter aus den Stellungen des Katalogs. */
export const schalter = (liste, gewaehlt, setzen, titel) => wahlSchalter({
  werte: katalog('verbindung', liste), gewaehlt, setzen, titel,
});
