/**
 * programm.js -- Die Seite im Fenster des Programms.
 *
 * Das Programm auf dem eigenen Rechner (`python3 -m opencivil.programm`)
 * öffnet die Seite in einem eigenen Fenster und beendet sich, wenn keines
 * mehr offen ist. Ob eines offen ist, weiss nur die Seite: sie meldet sich
 * dort, solange sie offen ist, und meldet sich ab, wenn sie geht
 * (opencivil/programm/anwesenheit.py).
 *
 * Neben `start_ui.py` antwortet auf die erste Meldung niemand -- dann tut die
 * Seite nichts weiter.
 */

/** Das Projektverzeichnis, von dieser Datei aus gesehen (web/js/ -> ../../). */
const WURZEL = new URL('../../', import.meta.url);

/**
 * Wie oft sich die Seite meldet. Im Hintergrund drosselt der Browser ihre Uhr
 * bis auf einmal je Minute; das Programm hält eine Seite darum erst nach fünf
 * Minuten ohne Meldung für geschlossen.
 */
const TAKT_MS = 30_000;

/** Woran das Programm diese Seite erkennt -- jedes Fenster hat seine. */
const SEITE = `${Date.now().toString(36)}-${Math.random().toString(36).slice(2)}`;

const RUMPF = JSON.stringify({ seite: SEITE });

async function melden() {
  try {
    const antwort = await fetch(new URL('programm/hier', WURZEL), { method: 'POST', body: RUMPF });
    return antwort.ok;
  } catch {
    return false;
  }
}

/**
 * Meldet die Seite beim Programm an, wenn eines sie zeigt, und hält sie
 * angemeldet, bis sie geht.
 *
 * @returns {Promise<boolean>} ob ein Programm die Seite zeigt
 */
export async function programmEinrichten() {
  if (!(await melden())) return false;
  setInterval(melden, TAKT_MS);
  // Beim Schliessen und Neuladen. Ein Beacon kommt auch noch an, wenn die
  // Seite schon weg ist.
  addEventListener('pagehide', () => navigator.sendBeacon(new URL('programm/weg', WURZEL), RUMPF));
  // Zurück aus dem Zwischenspeicher des Browsers: wieder da.
  addEventListener('pageshow', (ereignis) => { if (ereignis.persisted) melden(); });
  return true;
}
