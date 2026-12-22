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
import { SPRACHE, t } from './sprache.js';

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
let stand = t('Rechenkern wird gesucht …');
let anzeige = () => {};

function fortschritt(text) {
  stand = text;
  anzeige(text);
}

// ===========================================================================
// Weg 1: ein laufender Server
// ===========================================================================

async function ueberHttp(name, rumpf = {}, sprache = 'de') {
  let antwort;
  try {
    antwort = await fetch(new URL(`api/${name}?sprache=${sprache}`, WURZEL), {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(rumpf),
    });
  } catch (ursache) {
    throw new KernFehler(t('Rechenkern nicht erreichbar.'), String(ursache));
  }

  const text = await antwort.text();
  let daten;
  try {
    daten = text ? JSON.parse(text) : {};
  } catch {
    throw new KernFehler(
      t('Unlesbare Antwort ({status})', { status: antwort.status }), text.slice(0, 500));
  }
  if (!antwort.ok) {
    throw new KernFehler(daten.fehler || t('Fehler {status}', { status: antwort.status }), daten.spur, daten);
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
  fortschritt(t('Rechenkern wird gesucht …'));

  const da = await serverDa();
  performance.mark('Server gesucht');
  if (da) {
    kern = { ruf: ueberHttp, art: 'server' };
    fortschritt('');
    return { art: 'server', beschriftung: t('Kern: lokaler Server') };
  }

  const imBrowser = await kernStarten(fortschritt);
  kern = imBrowser;
  // Die Uhr des Fadens, umgerechnet auf die der Seite.
  for (const [name, zeit] of Object.entries(imBrowser.zeiten)) {
    performance.mark(name, { startTime: zeit - performance.timeOrigin });
  }
  return {
    art: 'pyodide',
    beschriftung: t('Kern: Python {fassung} im Browser', { fassung: imBrowser.fassung }),
  };
}

function ruf(name, rumpf) {
  if (kern === null) {
    throw new KernFehler(t('Rechenkern noch nicht bereit.'));
  }
  // Beide Wege antworten mit einem Versprechen: der Server über das Netz,
  // Pyodide aus seinem eigenen Faden -- in der Sprache der Seite.
  return kern.ruf(name, rumpf, SPRACHE);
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
  // Je eine Tat am Projekt -- «+», ⧉, ×, ↺ --, zurück das Projekt danach und die
  // Kennung, die danach gewählt ist (`kernTat` in zustand.js).
  eintragAnlegen: (projekt, liste) => ruf('eintrag_anlegen', { projekt, liste }),
  /** Eine Normsorte der Art `art` -- mit `eigen` ein eigenes Material nach ihr. */
  materialAnlegen: (projekt, art, sorte, eigen) => ruf('material_anlegen', {
    projekt, art, sorte, eigen,
  }),
  eintragKopieren: (projekt, kennung) => ruf('eintrag_kopieren', { projekt, kennung }),
  eintragLoeschen: (projekt, kennung) => ruf('eintrag_loeschen', { projekt, kennung }),
  /** Die Sandbox der Liste `liste`, frisch -- mit ihrer Kennung, an ihrem Platz. */
  sandboxZuruecksetzen: (projekt, liste) => ruf('sandbox_zuruecksetzen', { projekt, liste }),
  /** «+ Lastfall» und «+ Kombination» am Bauteil `kennung`, × an seinem Fall `fall`. */
  lastfallAnlegen: (projekt, kennung) => ruf('lastfall_anlegen', { projekt, kennung }),
  kombinationAnlegen: (projekt, kennung) => ruf('kombination_anlegen', { projekt, kennung }),
  /** ⧉ an einer Kombination, die sich selbst bildete, `{name, art, faktoren}`: dieselbe von Hand. */
  kombinationUebernehmen: (projekt, kennung, { name, art, faktoren }) => ruf('kombination_uebernehmen',
    { projekt, kennung, name, art, faktoren }),
  /** «+ Schicht» an der Setzung oder dem Pfahl `kennung`, mit dem ersten Boden des Projekts. */
  schichtAnlegen: (projekt, kennung) => ruf('schicht_anlegen', { projekt, kennung }),
  fallLoeschen: (projekt, kennung, fall) => ruf('fall_loeschen', { projekt, kennung, fall }),
  /**
   * Die Beispiele der Sandbox einer App: je Schlüssel, Titel, Beschreibung
   * und welche Sandboxen es mit füllt.
   */
  sandboxbeispiele: (liste) => ruf('sandboxbeispiele', { liste }),
  /**
   * Das Beispiel mit dem Schlüssel `beispiel` in die Sandbox der Liste
   * `liste`: je App die neue Sandbox, die neuen Materialien und die
   * vergebenen Nummern.
   */
  sandboxbeispielLaden: (projekt, liste, beispiel) => ruf('sandboxbeispiel_laden',
    { projekt, liste, beispiel }),
  /**
   * Was an einem Eintrag falsch würde, wenn ein Feld ihn so änderte --
   * `{grund}`, leer, wenn nichts Neues: `liste` ist die Liste des Projekts,
   * in der er steht, `alt` er, wie er ist, `neu`, wie er würde.
   */
  eintragPruefen: (liste, alt, neu) => ruf('eintrag_pruefen', { liste, alt, neu }),
  // Eine genaue Zahl, gekürzt: «0.25» → «1/4» -- oder warum sie keine ist.
  genaueZahl: (text, unendlich) => ruf('genaue_zahl', { text, unendlich }),
  /** Ohne `ziele` alles; mit `ziele` genau diese samt dem, was sie brauchen. */
  rechnen: (projekt, ziele) => ruf('rechnen', { projekt, ziele }),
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
   * Was ein Zeichenfenster unter seine Teile legt (`zeichnung`): dieselben
   * Zeichendaten wie in der Rechnung, nur für dieses Bauteil -- leer, mit
   * dem, was fehlt, solange ihm etwas fehlt. Mit `fall` dazu die Bilder in
   * diesem Fall (`im_fall`): die Verläufe eines Balkensystems, die
   * Schnittkräfte und Lager einer Decke.
   */
  zeichnung: (projekt, kennung, fall = '') => ruf('zeichnung', { projekt, kennung, fall }),
  /**
   * Die Umhüllende `umfang` eines Balkensystems (`huelle`): je Stab die
   * kleinste und die grösste Linie jeder Grösse in `groessen` -- bei der
   * eigenen Wahl aus den Kombinationen mit den Namen `auswahl`.
   */
  umhuellende: (projekt, kennung, umfang, groessen, auswahl) => ruf('umhuellende', {
    projekt, kennung, umfang, groessen, auswahl,
  }),
  /** Teilt Linien oder kehrt sie um -- `auftrag` = {aktion, linie, anteil|punkt|stelle} oder {aktion, linien}. */
  balkensystemBearbeiten: (projekt, kennung, auftrag) =>
    ruf('balkensystem_bearbeiten', { projekt, kennung, ...auftrag }),
  /**
   * Eine Runde der Suche nach einem Fachwerk: den Zustand der letzten hinein
   * -- null für die erste --, den nächsten, das Fachwerk und den Stand heraus.
   */
  fachwerkSuchen: (projekt, kennung, zustand, abschliessen = false) => ruf('fachwerk_suchen', {
    projekt, kennung, zustand, abschliessen,
  }),
};

export { KernFehler };
