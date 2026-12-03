/**
 * darstellung.js -- hell oder dunkel.
 *
 * Die Seite ist hell, bis man unter dem Zahnrad «dunkel» wählt (Benutzer,
 * 2026-12-03, einstellungen.js). Die Wahl gilt in diesem Browser: sie liegt
 * im localStorage, und «Alles zurücksetzen» nimmt sie mit. Dunkel heisst:
 * `<html>` trägt `data-darstellung="dunkel"`, und der Stil gibt jeder Farbe
 * ihren dunklen Wert (10-grundlage.css) -- dieselben Namen, kein zweiter Stil.
 *
 * Gesetzt wird schon beim Laden dieses Moduls. Bis dahin ist nur der
 * Ladeschirm zu sehen, und der ist in beiden Darstellungen gleich.
 */

const SCHLUESSEL = 'opencivil.darstellung';

/** Die gezeigte Darstellung: 'hell' oder 'dunkel'. */
export function darstellung() {
  return document.documentElement.dataset.darstellung === 'dunkel' ? 'dunkel' : 'hell';
}

function zeigen(wert) {
  if (wert === 'dunkel') document.documentElement.dataset.darstellung = 'dunkel';
  else delete document.documentElement.dataset.darstellung;
}

/**
 * Zeigt die Seite hell oder dunkel und merkt es sich im Browser. Hell ist die
 * Vorgabe und liegt darum nicht ab. Lässt der Browser nichts ablegen, etwa im
 * privaten Modus, gilt die Wahl bis zum Neuladen.
 */
export function darstellungWaehlen(wert) {
  zeigen(wert);
  try {
    if (wert === 'dunkel') localStorage.setItem(SCHLUESSEL, wert);
    else localStorage.removeItem(SCHLUESSEL);
  } catch (fehler) {
    console.warn('Die Darstellung liess sich im Browser nicht ablegen:', fehler);
  }
}

try {
  zeigen(localStorage.getItem(SCHLUESSEL));
} catch {
  // Kein Zugriff auf die Ablage: hell.
}
