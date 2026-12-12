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
 *
 * Im Programm liegt auch der Arbeitsstand nicht im Browser, sondern als Datei
 * (opencivil/programm/arbeitsstand.py). Hier steht, wie er hin- und
 * zurückkommt; wann, sagt ablage.js. Ebenso, wie die Seite fragt und ändert,
 * was das Programm im Menü und in Claude eingerichtet hat
 * (opencivil/programm/einrichtung.py) und wie es neue Fassungen holt
 * (opencivil/programm/aktualisieren.py), je Tat ein Weg
 * (opencivil/programm/einstellungen.py); wie es aussieht, sagen
 * einrichtung.js und aktualisierung.js. Was das Programm in Sätzen sagt,
 * kommt in der Sprache der Seite.
 */

import { SPRACHE } from './sprache.js';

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

/** Eine Ablage bis zu dieser Grösse überlebt, dass die Seite geht (`keepalive`, höchstens 64 KiB). */
const KEEPALIVE_BYTES = 60_000;

/** Was das Programm beim Anmelden über sich gesagt hat -- null, solange keines die Seite zeigt. */
let steckbrief = null;

/** Ob ein Programm die Seite zeigt -- erst, wenn es sich gemeldet hat (`programmEinrichten`). */
export function imProgramm() {
  return steckbrief !== null;
}

/** Was das Programm über sich sagt, wenn die Seite sich meldet -- null, wo keines antwortet. */
async function melden() {
  try {
    const antwort = await fetch(new URL('programm/hier', WURZEL), { method: 'POST', body: RUMPF });
    return antwort.ok ? await antwort.json() : null;
  } catch {
    return null;
  }
}

/**
 * Meldet die Seite beim Programm an, wenn eines sie zeigt, und hält sie
 * angemeldet, bis sie geht.
 *
 * @returns {Promise<{programm: string, arbeitsstand: string}|null>} was das
 *   Programm über sich sagt, mit dem Pfad des Arbeitsstands -- null, wenn
 *   keines die Seite zeigt
 */
export async function programmEinrichten() {
  steckbrief = await melden();
  if (!steckbrief) return null;
  setInterval(melden, TAKT_MS);
  // Beim Schliessen und Neuladen. Ein Beacon kommt auch noch an, wenn die
  // Seite schon weg ist.
  addEventListener('pagehide', () => {
    // Wartet noch eine Ablage, geht sie jetzt -- später ginge sie nie mehr.
    if (wartet) senden(wartet);
    wartet = null;
    navigator.sendBeacon(new URL('programm/weg', WURZEL), RUMPF);
  });
  // Zurück aus dem Zwischenspeicher des Browsers: wieder da.
  addEventListener('pageshow', (ereignis) => { if (ereignis.persisted) melden(); });
  return steckbrief;
}

// ===========================================================================
// Der Arbeitsstand
// ===========================================================================

/**
 * Der Arbeitsstand auf der Platte, als Text, wie er dasteht -- `null`, wo es
 * noch keinen gibt. Wirft, wenn er sich nicht lesen lässt: dann darf ihn die
 * Seite auch nicht überschreiben.
 *
 * @returns {Promise<string|null>}
 */
export async function arbeitsstandLesen() {
  let antwort;
  try {
    antwort = await fetch(new URL('programm/arbeitsstand', WURZEL), { cache: 'no-store' });
  } catch (ursache) {
    throw new Error(`Der Arbeitsstand ist nicht erreichbar: ${ursache.message}`);
  }
  const daten = await antwort.json();
  if (!antwort.ok) throw new Error(daten.fehler);
  return daten.roh;
}

/** Wie viele Ablagen diese Seite gemacht hat: das Programm nimmt keine ältere nach einer neueren. */
let nummer = 0;

/** Die neueste Ablage, solange eine frühere noch unterwegs ist -- sonst null. */
let wartet = null;
let unterwegs = false;

/**
 * Legt die Mappe als Arbeitsstand auf die Platte. Immer nur eine Ablage ist
 * unterwegs; was während ihr kommt, wartet, und nur das Neueste.
 */
export function arbeitsstandAblegen(mappe) {
  wartet = { mappe, nummer: ++nummer, seite: SEITE };
  if (!unterwegs) abarbeiten();
}

/** Löscht den Arbeitsstand («Alles zurücksetzen») -- erfüllt, wenn das Programm es getan hat. */
export async function arbeitsstandLoeschen() {
  wartet = null;
  await senden({ mappe: null, nummer: ++nummer, seite: SEITE });
}

async function abarbeiten() {
  unterwegs = true;
  while (wartet) {
    const ablage = wartet;
    wartet = null;
    await senden(ablage);
  }
  unterwegs = false;
}

/**
 * Schickt eine Ablage. Scheitert sie, sagt es nur die Konsole: es ist das
 * Netz darunter, gespeichert wird mit «Speichern» -- wie im Browser.
 */
async function senden(ablage) {
  const rumpf = new TextEncoder().encode(JSON.stringify(ablage));
  try {
    const antwort = await fetch(new URL('programm/arbeitsstand', WURZEL), {
      method: 'POST', body: rumpf, keepalive: rumpf.length <= KEEPALIVE_BYTES,
    });
    if (!antwort.ok) console.warn('Arbeitsstand nicht abgelegt:', (await antwort.json()).fehler);
  } catch (fehler) {
    console.warn('Arbeitsstand nicht abgelegt:', fehler);
  }
}

// ===========================================================================
// Im Menü und in Claude, neue Fassungen
// ===========================================================================

/**
 * Sagt dem Programm die Sprache, die die Seite gewählt hat: es merkt sie
 * sich in seinen Einstellungen, und Claude antwortet ab dann in ihr
 * (opencivil/programm/starter.py). Scheitert still -- die Seite selbst
 * merkt sich die Wahl im Browser.
 */
export async function spracheSagen(sprache) {
  try {
    await fetch(new URL('programm/sprache', WURZEL), {
      method: 'POST', body: JSON.stringify({ sprache }),
    });
  } catch (fehler) {
    console.warn('Die Sprache kam nicht beim Programm an:', fehler);
  }
}

/**
 * Was das Programm unter `programm/<teil>` sagt -- `einrichtung`: was es im
 * Menü und in Claude eingerichtet hat; `aktualisierung`: welche Fassung
 * läuft und was GitHub zuletzt gesagt hat. Je Eintrag in Sätzen; `{paket:
 * null, satz}`, wenn es aus dem Quellcode läuft.
 */
export async function programmLesen(teil) {
  const antwort = await fetch(new URL(`programm/${teil}?sprache=${SPRACHE}`, WURZEL),
    { cache: 'no-store' });
  return antwort.json();
}

/**
 * Tut `tat` in `teil`, mit den Feldern ihrer Unterschrift im Rumpf -- etwa
 * `('einrichtung', 'ins_menue', {an: true})`, `('aktualisierung', 'holen',
 * {nummer: '1.2'})`, `('aktualisierung', 'pruefen')`. Gibt den neuen Stand
 * mit `meldung` zurück, was geschehen ist, sonst `fehler`. Bis 2026-12-11
 * hatte jeder Teil einen Weg für alle Taten, mit einem Objekt aus einem
 * Schlüssel.
 */
export async function programmTun(teil, tat, rumpf = {}) {
  const antwort = await fetch(new URL(`programm/${teil}/${tat}?sprache=${SPRACHE}`, WURZEL), {
    method: 'POST', body: JSON.stringify(rumpf),
  });
  return antwort.json();
}
