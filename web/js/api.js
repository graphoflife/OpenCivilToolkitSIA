/**
 * api.js -- Zugriff auf den Rechenkern.
 *
 * Die Oberfläche rechnet nichts. Sie schickt die Projektbeschreibung hin und
 * bekommt Werte, Herleitung und Urteile zurück -- fertig formatiert und als
 * fertige LaTeX-Zeichenketten. Das ist der ganze Vertrag.
 *
 * ZWEI WEGE ZUM SELBEN KERN:
 * Läuft `python3 start_ui.py`, geht die Anfrage über HTTP an das dortige
 * CPython. Sonst -- etwa auf GitHub Pages, wo es keinen Server gibt -- startet
 * `kern.js` Python im Browser. Beide Wege landen in derselben Funktion
 * `opencivil.web.dienst.bearbeite_json`; die Oberfläche merkt keinen
 * Unterschied und darf keinen merken.
 *
 * Welcher Weg es wird, entscheidet ein einziger Versuch: antwortet ein Server,
 * nehmen wir ihn (er startet ohne Ladezeit und kann PDF). Antwortet keiner,
 * rechnet der Browser selbst.
 *
 * SOFORT:
 * Den Versuch stösst schon die Seite an (index.html), bevor die Oberfläche
 * geladen ist -- Python braucht von allem am längsten, und auf die
 * Oberfläche muss es nicht warten. `kernBereitstellen` startet darum nur
 * einmal; wer später fragt, bekommt dasselbe Versprechen.
 */

import { kernStarten, KernFehler } from './kern.js';

/** Das Projektverzeichnis, von dieser Datei aus gesehen (web/js/ -> ../../). */
const WURZEL = new URL('../../', import.meta.url);

/** Wie lange auf einen Server gewartet wird, bevor Pyodide übernimmt. */
const PROBE_MS = 1500;

let kern = null;

/** Der Start des Kerns: einmal, beim ersten Aufruf von `kernBereitstellen`. */
let bereitstellung = null;

/**
 * Was der Start zuletzt meldete, und wer es anzeigt. Die Anzeige kommt erst
 * mit der Oberfläche; was vorher gemeldet wurde, bekommt sie nachgereicht.
 * Der erste Stand ist der, mit dem die Seite den Ladeschirm zeigt.
 */
let stand = 'Rechenkern wird gesucht …';
let anzeige = () => {};

function fortschritt(text) {
  stand = text;
  anzeige(text);
}

// ===========================================================================
// Weg 1: ein laufender Server
// ===========================================================================

async function ueberHttp(name, rumpf = {}) {
  let antwort;
  try {
    antwort = await fetch(new URL(`api/${name}`, WURZEL), {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(rumpf),
    });
  } catch (ursache) {
    throw new KernFehler('Rechenkern nicht erreichbar.', String(ursache));
  }

  const text = await antwort.text();
  let daten;
  try {
    daten = text ? JSON.parse(text) : {};
  } catch {
    throw new KernFehler(
      `Unlesbare Antwort (${antwort.status})`, text.slice(0, 500));
  }
  if (!antwort.ok) {
    throw new KernFehler(daten.fehler || `Fehler ${antwort.status}`, daten.spur);
  }
  return daten;
}

/** Horcht kurz, ob ein Server da ist. Wirft nie -- liefert nur ja oder nein. */
async function serverDa() {
  const abbruch = new AbortController();
  const uhr = setTimeout(() => abbruch.abort(), PROBE_MS);
  try {
    const antwort = await fetch(new URL('api/katalog', WURZEL), {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: '{}',
      signal: abbruch.signal,
    });
    if (!antwort.ok) return false;
    // GitHub Pages antwortet auf alles -- notfalls mit einer 404-Seite in HTML.
    // Erst wenn wirklich der Katalog zurückkommt, ist es unser Server.
    const daten = await antwort.json();
    return Array.isArray(daten.betonsorten);
  } catch {
    return false;
  } finally {
    clearTimeout(uhr);
  }
}

// ===========================================================================
// Start
// ===========================================================================

/**
 * Sucht den Rechenkern und macht ihn bereit -- beim ersten Aufruf; jeder
 * weitere bekommt dasselbe Versprechen. Muss vor jedem Aufruf laufen.
 *
 * @param {(text: string) => void} [zeigen]  bekommt den Stand des Starts:
 *   gleich den letzten, dann jeden neuen; leer, sobald der Kern bereit ist
 * @returns {Promise<{art: 'server'|'pyodide', beschriftung: string}>}
 */
export function kernBereitstellen(zeigen) {
  if (zeigen) {
    anzeige = zeigen;
    zeigen(stand);
  }
  bereitstellung ??= bereitstellen();
  return bereitstellung;
}

async function bereitstellen() {
  fortschritt('Rechenkern wird gesucht …');

  const da = await serverDa();
  performance.mark('Server gesucht');
  if (da) {
    kern = { ruf: ueberHttp, art: 'server' };
    fortschritt('');
    return { art: 'server', beschriftung: 'Kern: lokaler Server' };
  }

  const imBrowser = await kernStarten(fortschritt);
  kern = imBrowser;
  // Die Uhr des Fadens, umgerechnet auf die der Seite.
  for (const [name, zeit] of Object.entries(imBrowser.zeiten)) {
    performance.mark(name, { startTime: zeit - performance.timeOrigin });
  }
  return {
    art: 'pyodide',
    beschriftung: `Kern: Python ${imBrowser.fassung} im Browser`,
  };
}

function ruf(name, rumpf) {
  if (kern === null) {
    throw new KernFehler('Rechenkern noch nicht bereit.');
  }
  // Beide Wege antworten mit einem Versprechen: der Server über das Netz,
  // Pyodide aus seinem eigenen Faden.
  return kern.ruf(name, rumpf);
}

export const api = {
  katalog: () => ruf('katalog', {}),
  /** Das Beispielprojekt, mit seinen Sandboxen -- der Start, wenn nichts abgelegt ist. */
  beispiel: () => ruf('beispiel', {}),
  /**
   * Eine Mappe, alle Projekte zusammen (aus der Ablage oder aus einer
   * Datei), geprüft und mit allen Sandboxen -- auch ein einzelnes Projekt,
   * wie bis 2026-11-20 gespeichert. Mit `frisch` beginnt jede Sandbox neu.
   */
  mappeOeffnen: (mappe, frisch = false) => ruf('mappe_oeffnen', { mappe, frisch }),
  /** Die Sandbox der Liste `liste`, frisch -- mit ihrer Kennung, an ihrem Platz. */
  sandboxZuruecksetzen: (projekt, liste) => ruf('sandbox_zuruecksetzen', { projekt, liste }),
  /** Die Beispiele der Sandbox einer App: je Titel, Beschreibung und welche Sandboxen es mit füllt. */
  sandboxbeispiele: (liste) => ruf('sandboxbeispiele', { liste }),
  /**
   * Das Beispiel `titel` in die Sandbox der Liste `liste`: je App die neue
   * Sandbox, die neuen Materialien und die vergebenen Nummern.
   */
  sandboxbeispielLaden: (projekt, liste, titel) => ruf('sandboxbeispiel_laden',
    { projekt, liste, titel }),
  /** Die Bauteile, die auf diese Kennung zeigen -- als Material oder als Querschnitt. */
  verweise: (projekt, kennung) => ruf('verweise', { projekt, kennung }),
  /**
   * Warum ein Fall nicht so heissen darf -- `{grund}`, leer, wenn er darf: der
   * Fall `index` der Liste `pfad` («knickfaelle») im Bauteil `kennung`.
   */
  fallname: (projekt, kennung, pfad, index, name) =>
    ruf('fallname', { projekt, kennung, pfad, index, name }),
  /**
   * Was sich am Bauteil widerspräche, wenn ein Feld es so änderte -- `{grund}`,
   * leer, wenn nichts Neues: `eintrag` ist das Bauteil mit der neuen Zahl.
   */
  eintragPruefen: (projekt, eintrag) => ruf('eintrag_pruefen', { projekt, eintrag }),
  /** Ohne `ziele` alles; mit `ziele` genau diese samt dem, was sie brauchen. */
  rechnen: (projekt, ziele) => ruf('rechnen', { projekt, ziele }),
  /** M-V-Kurven für selbst gewählte Normalkräfte: {Kennung: N_Ed in kN}. */
  /** Sucht die kleinste Bewehrung und gibt das geänderte Projekt zurück. */
  bewehrungSuchen: (projekt, kennung) =>
    ruf('bewehrung_suchen', { projekt, kennung }),
  /**
   * Die Zeichnung einer Querschnittsanalyse, wie der Kern sie sieht: Stäbe
   * der Linien, Schwerpunkt, Zellen und jede Meldung -- ohne Nachweise.
   */
  geometrie: (projekt, kennung) => ruf('geometrie', { projekt, kennung }),
  /**
   * Die Diagramme einer Querschnittsanalyse -- erst, wenn jemand sie sehen
   * will. `schnitt`: wo das Interaktionsdiagramm schneidet, {fest, wert}.
   */
  analysediagramme: (projekt, kennung, schnitt) =>
    ruf('analysediagramme', { projekt, kennung, schnitt }),
  /**
   * Die Teile einer Vorlage zu ihren Massen, für die Skizze --
   * `wahl` = {art, masse, bewehrung, schubwaende, stoffe}; `masse` trägt
   * auch Überdeckung, Lagen und Bügel.
   */
  vorlage: (wahl) => ruf('vorlage', { wahl }),
  /**
   * Setzt eine Vorlage ein, ihre Flächen aus `material` -- ein zweites
   * Material, wo sie eines zur Wahl stellt, aus `wahl.stoffe` --, ihre
   * Bewehrung aus `stahl`; zurück kommen die Elementlisten der Analyse und
   * was neu ist.
   */
  vorlageEinsetzen: (projekt, kennung, wahl, ursprung, material, stahl) =>
    ruf('vorlage_einsetzen', {
      projekt, kennung, wahl, ursprung, material, stahl,
    }),
  /**
   * Ein Balkensystem: ohne `fall` die Übersicht -- Meldungen, Knoten ohne
   * Drehsteifigkeit, was sich bewegt --, mit `fall` dazu dessen Verläufe.
   */
  balkensystemVerlauf: (projekt, kennung, fall = '') =>
    ruf('balkensystem_verlauf', { projekt, kennung, fall }),
  /** Teilt Linien oder kehrt sie um -- `auftrag` = {aktion, linie, anteil|punkt|stelle} oder {aktion, linien}. */
  balkensystemBearbeiten: (projekt, kennung, auftrag) =>
    ruf('balkensystem_bearbeiten', { projekt, kennung, ...auftrag }),
  /** Was das Zeichenfenster einer Decke unter ihre Teile legt: Streifen, Aufteilung, Meldungen. */
  deckeZeichnung: (projekt, kennung) => ruf('decke_zeichnung', { projekt, kennung }),
  /** Die Bilder einer Decke in einem Fall: Momente und Querkräfte in Zellen, die grössten Werte, die Lager. */
  deckeErgebnis: (projekt, kennung, fall) => ruf('decke_ergebnis', { projekt, kennung, fall }),
  /** Was das Zeichenfenster eines Fachwerkmodells unter seine Teile legt: die Meldungen, ob es bereit ist. */
  fachwerkZeichnung: (projekt, kennung) => ruf('fachwerk_zeichnung', { projekt, kennung }),
  /**
   * Eine Runde der Suche nach einem Fachwerk: den Zustand der letzten hinein
   * -- null für die erste --, den nächsten, das Fachwerk und den Stand heraus.
   */
  fachwerkSuchen: (projekt, kennung, zustand, abschliessen = false) => ruf('fachwerk_suchen', {
    projekt, kennung, zustand, abschliessen,
  }),
  /** Was das Zeichenfenster einer Wand unter die Teile legt: Meldungen, Pfeiler, Stürze. */
  mauerwerkZeichnung: (projekt, kennung) => ruf('mauerwerk_zeichnung', { projekt, kennung }),
  /** Was das Zeichenfenster einer Böschung unter ihre Linien legt: Meldungen und die Flächen der Schichten. */
  boeschungZeichnung: (projekt, kennung) => ruf('boeschung_zeichnung', { projekt, kennung }),
};

export { KernFehler };
