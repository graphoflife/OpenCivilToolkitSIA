/**
 * vb_maske.js -- was die Masken aller Arten einer Verbindung teilen: die
 * Schalter aus dem Katalog, die Wahl eines I-Profils und die Hilfe ihrer Kapitel.
 */

import { feld, wahlBlock, wahlSchalter } from './bausteine.js';
import { groessenZeilen, reihenSchalter } from './profilwahl.js';
import { t } from './sprache.js';
import { katalog } from './zustand.js';

/** Was hinter dem Fragezeichen eines Kapitels einer Art steht (opencivil/verbindungen/hilfe.py). */
export const hilfeVon = (art, kapitel) => katalog('verbindung', 'hilfe', art, kapitel);

/** Ein Schalter aus den Stellungen des Katalogs. */
export const schalter = (liste, gewaehlt, setzen, titel) => wahlSchalter({
  werte: katalog('verbindung', liste), gewaehlt, setzen, titel,
});

/** Ein Profil: seine Reihe als Schalter, seine Grösse als Liste -- nur I-Profile. */
export const profilZeilen = (profil, setzen) => [
  wahlBlock(t('Reihe'), reihenSchalter(profil, setzen, '', katalog('verbindung', 'reihen'))),
  ...groessenZeilen(profil, setzen, feld),
];
