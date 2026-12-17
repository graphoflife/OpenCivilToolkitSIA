/**
 * ablage.js -- Wo die Eingaben bleiben.
 *
 * Drei Wege, und alle drei mit derselben Beschreibung: dem JSON, das
 * `Mappe.als_dict()` im Kern liefert -- alle Projekte zusammen, mit der
 * Nummer ihrer Form: `{datenfassung: 1, projekte: [...]}`.
 *
 *   1. Im Browser. Jede Änderung landet im localStorage, das Fenster darf
 *      also zugehen. Das ist kein Speichern im eigentlichen Sinn -- es ist
 *      das Netz darunter. Dazu, welches Projekt gezeigt war. Die Sandboxen
 *      beginnen beim Laden der Seite trotzdem neu (Benutzer, 2026-11-20).
 *      Im Programm auf dem eigenen Rechner liegt die Mappe statt dessen als
 *      Datei auf der Platte (`aufDiePlatte`, programm.js); der Browser
 *      merkt sich nur noch, welches Projekt gezeigt war und ob gesichert.
 *   2. Als Datei auf die Platte, über den Download des Browsers.
 *   3. Von der Platte zurück, über einen Dateiwähler. Eine Datei aus einer
 *      älteren Fassung bringt der Kern in die Form von heute und sagt, was
 *      er dabei angepasst hat (`Mappe.oeffnen`, datenfassung.py).
 *
 * GEPRÜFT WIRD IM KERN:
 * Was aus der Ablage oder von der Platte kommt, geht durch
 * `api.mappeOeffnen()` -- also durch `Mappe.oeffnen()` in Python. Damit
 * greifen dieselben Prüfungen wie überall sonst. Eine zweite, nachgebaute
 * Prüfung in JavaScript gäbe es hier fast geschenkt, und sie wäre genau
 * darum falsch: sie würde irgendwann von der echten abweichen.
 *
 * WAS SICH NICHT ÖFFNEN LÄSST, BLEIBT:
 * Lehnt der Kern den abgelegten Stand ab -- oder ist er gar kein JSON --,
 * startet die Oberfläche mit dem Beispiel. Die erste Änderung legt das
 * Beispiel auf denselben Platz; darum wird der Stand vorher als Rohtext unter
 * eigenem Schlüssel aufbewahrt, bis der Benutzer ihn herunterlädt oder
 * verwirft (`gerettete`). Bis 2026-10-17 hiess es hier «Nicht gelöscht», und
 * die erste Änderung löschte ihn doch.
 *
 * WAS DER KERN ANGEPASST HAT, BLEIBT AUCH:
 * Stammt der abgelegte Stand aus einer älteren Datenfassung, und hat der
 * Kern beim Öffnen etwas angepasst, bleibt der Stand davor ebenso
 * aufbewahrt, mit den Sätzen des Kerns (`angepasst`) -- bis der Benutzer
 * speichert oder ihn verwirft (seit 2026-12-04).
 */

import { api } from './api.js';
import { arbeitsstandAblegen, arbeitsstandLesen, arbeitsstandLoeschen } from './programm.js';
import { t } from './sprache.js';

const SCHLUESSEL = 'opencivil.mappe';

/**
 * Bis 2026-11-20 lag im Browser ein einzelnes Projekt, unter diesem
 * Schlüssel. Fehlt die Mappe, wird es ihr erstes Projekt; sobald sie
 * abgelegt ist, geht er weg.
 */
const FRUEHER = 'opencivil.projekt';

/**
 * Die Stände, die sich nicht öffnen liessen, und die vor einer Anpassung --
 * eine Liste, als Rohtext.
 */
const GERETTET = 'opencivil.projekt.unlesbar';

/**
 * Was sich nicht öffnen liess und im Browser nicht aufbewahrt werden konnte
 * (voller Speicher). Solange etwas darin steht, legt die Ablage nichts ab:
 * sie überschriebe den einzigen Stand.
 */
const nichtAufbewahrt = [];

/**
 * Im Programm (`aufDiePlatte`) der Pfad des Arbeitsstands auf der Platte --
 * sonst leer: der Arbeitsstand liegt im Browser.
 */
let platte = '';

/**
 * Ab jetzt liegt der Arbeitsstand auf der Platte, in der Datei `pfad` des
 * Programms auf dem eigenen Rechner -- app.js sagt es, bevor es ihn holt.
 */
export function aufDiePlatte(pfad) {
  platte = pfad;
}

/** Wo der Arbeitsstand auf der Platte liegt -- leer, wenn er im Browser liegt. */
export function arbeitsstandAufDerPlatte() {
  return platte;
}

// ===========================================================================
// Browser
// ===========================================================================

/**
 * Legt die Mappe ab, mit der Stelle des gezeigten Projekts (`gewaehlt`):
 * im Browser, im Programm auf der Platte. Scheitert still -- es ist nur das
 * Netz.
 *
 * `gesichert` merkt sich, ob dieser Stand schon als Datei auf der Platte liegt.
 * Dadurch stimmt der Punkt am Speichern-Knopf auch nach einem Neuladen noch:
 * ohne diese Notiz sähe jeder frisch geöffnete Tab so aus, als wäre alles
 * gesichert -- und das wäre schlicht gelogen.
 */
export function ablegen(mappe, gewaehlt, gesichert) {
  if (zurueckgesetzt || nichtAufbewahrt.length) return false;
  if (platte) arbeitsstandAblegen(mappe);
  try {
    localStorage.setItem(SCHLUESSEL, JSON.stringify(
      platte ? { gesichert, gewaehlt } : { gesichert, gewaehlt, mappe }));
    localStorage.removeItem(FRUEHER);
    return true;
  } catch (fehler) {
    // Privater Modus oder voller Speicher. Kein Grund, die Arbeit anzuhalten:
    // als Datei kommt sie mit "Speichern" auf die Platte, im Programm schon
    // vorher als Arbeitsstand.
    console.warn('Ablegen im Browser nicht möglich:', fehler);
    return false;
  }
}

/**
 * Was im Browser liegt -- oder null. Wirft nicht.
 *
 * Dabei steht immer der Rohtext, wie er dalag: lässt sich der Stand nicht
 * öffnen, wird genau er aufbewahrt. Ist er kein JSON, sagt `fehler` es.
 * Liegt nur das einzelne Projekt von früher da, ist `mappe` dieses Projekt.
 * Seit 2026-12-17 öffnet der Kern es nicht mehr -- es trägt keine
 * Datenfassung --, und es bleibt aufbewahrt wie jeder Stand, der sich nicht
 * öffnen lässt: als Datei heruntergeladen, öffnet es Fassung 1.2.
 *
 * @returns {{roh: string, mappe?: Object, gewaehlt?: number, gesichert?: boolean,
 *   fehler?: string}|null}
 */
function ausDemBrowser() {
  let roh;
  let frueher = false;
  try {
    roh = localStorage.getItem(SCHLUESSEL);
    if (!roh) {
      roh = localStorage.getItem(FRUEHER);
      frueher = true;
    }
  } catch (fehler) {
    console.warn('Die Ablage im Browser ist nicht erreichbar:', fehler);
    return null;
  }
  if (!roh) return null;
  try {
    const inhalt = JSON.parse(roh);
    return frueher
      ? { roh, mappe: inhalt?.projekt, gewaehlt: 0, gesichert: !!inhalt?.gesichert }
      : { roh, mappe: inhalt?.mappe, gewaehlt: inhalt?.gewaehlt, gesichert: !!inhalt?.gesichert };
  } catch (fehler) {
    return { roh, fehler: t('Kein lesbares JSON ({meldung}).', { meldung: fehler.message }) };
  }
}

// ===========================================================================
// Zurücksetzen
// ===========================================================================

/**
 * Was die Seite im Browser ablegt, liegt unter Schlüsseln mit dieser
 * Vorsilbe: die Mappe, die aufbewahrten Stände, die Lage der Werkzeuge im
 * Zeichenfenster, zugeklappte Bereiche. `allesZuruecksetzen` nimmt alle weg,
 * die so beginnen -- ein Schlüssel ohne sie überlebte es still; darüber
 * wacht test_ablage_js.py.
 */
const VORSILBE = 'opencivil.';

/**
 * Ob die Seite in diesem Browser schon etwas abgelegt hat -- ein Projekt,
 * eine Einstellung, eine Bestätigung: ob jemand sie hier schon benutzt hat
 * (fassung.js).
 */
export function schonBenutzt() {
  try {
    return Object.keys(localStorage).some((schluessel) => schluessel.startsWith(VORSILBE));
  } catch {
    return false;
  }
}

/** Gesetzt, sobald zurückgesetzt ist: bis zum Neuladen legt die Seite nichts mehr ab. */
let zurueckgesetzt = false;

/**
 * Nimmt alles weg, was die Seite im Browser abgelegt hat -- im Programm auch
 * den Arbeitsstand auf der Platte --, und lädt sie neu: sie beginnt wie beim
 * ersten Besuch, mit dem Beispiel (das Zahnrad, einstellungen.js). Bis dahin
 * legt sie nichts mehr ab -- sonst brächte die nächste Änderung den alten
 * Stand zurück. Den Vorrat für den Betrieb ohne Netz (sw.js) lässt es
 * stehen: er ist das Programm, nicht die Arbeit.
 */
export async function allesZuruecksetzen() {
  zurueckgesetzt = true;
  nichtAufbewahrt.length = 0;
  // Erst wenn er weg ist: sonst holte ihn die neu geladene Seite zurück.
  if (platte) await arbeitsstandLoeschen();
  try {
    for (const schluessel of Object.keys(localStorage)) {
      if (schluessel.startsWith(VORSILBE)) localStorage.removeItem(schluessel);
    }
  } catch (fehler) {
    console.warn('Die Ablage im Browser liess sich nicht ganz leeren:', fehler);
  }
  // Ohne die Adresse dahinter: auch ein offenes Notizbuch beginnt neu.
  if (location.hash) location.replace(location.pathname + location.search);
  else location.reload();
}

// ===========================================================================
// Was sich nicht öffnen liess
// ===========================================================================

/** Die aufbewahrten Stände im Browser -- leer, wenn es keine gibt. */
function aufbewahrte() {
  try {
    const liste = JSON.parse(localStorage.getItem(GERETTET) || '[]');
    return Array.isArray(liste) ? liste : [];
  } catch {
    return [];
  }
}

/**
 * Bewahrt einen Stand auf, der sich nicht öffnen liess -- `grund` sagt,
 * warum -- oder den der Kern beim Öffnen angepasst hat -- `angepasst` sagt,
 * was --, bevor irgendetwas seinen Platz überschreibt. Derselbe Rohtext
 * steht nur einmal da. Gelingt es nicht, bleibt er im Speicher der Seite,
 * und die Ablage schreibt nichts mehr, bis er verworfen ist.
 */
function retten(roh, { grund = '', angepasst = null }) {
  const eintrag = { zeit: new Date().toISOString(), grund, roh, ...(angepasst && { angepasst }) };
  try {
    const liste = aufbewahrte();
    if (liste.some((e) => e.roh === roh)) return;
    localStorage.setItem(GERETTET, JSON.stringify([...liste, eintrag]));
  } catch (fehler) {
    console.warn('Der unlesbare Stand liess sich im Browser nicht aufbewahren:', fehler);
    nichtAufbewahrt.push(eintrag);
  }
}

/**
 * Die Stände, die sich nicht öffnen liessen oder angepasst wurden, älteste
 * zuerst. `aufbewahrt` sagt, ob einer im Browser liegt oder nur in dieser
 * Seite; `angepasst`, wo es ihn gibt, was der Kern angepasst hat.
 *
 * @returns {Array<{zeit: string, grund: string, roh: string, aufbewahrt: boolean,
 *   angepasst?: string[]}>}
 */
export function gerettete() {
  return [
    ...aufbewahrte().map((e) => ({ ...e, aufbewahrt: true })),
    ...nichtAufbewahrt.map((e) => ({ ...e, aufbewahrt: false })),
  ];
}

/**
 * Bietet einen geretteten Stand als Datei an, die «Öffnen» wieder liest:
 * die Mappe darin, wie sie dalag, ohne was nur die Ablage braucht (welches
 * Projekt gezeigt war, ob gesichert). Ist er kein JSON, kommt der Rohtext.
 */
export function geretteteHerunterladen(eintrag) {
  let text = eintrag.roh;
  let name = '';
  try {
    const inhalt = JSON.parse(eintrag.roh);
    // Bis 2026-11-20 lag ein einzelnes Projekt unter `projekt` (FRUEHER); von
    // der Platte kommt die Mappe allein.
    const mappe = inhalt?.mappe ?? inhalt?.projekt ?? inhalt;
    if (mappe !== undefined) text = JSON.stringify(mappe, null, 2);
    name = (mappe?.projekte?.[0] ?? mappe)?.name || '';
  } catch {
    /* kein JSON: der Rohtext, ohne Namen */
  }
  const zeit = eintrag.zeit.slice(0, 16).replace(/[-:T]/g, '');
  // Die Wörter im Namen in der Sprache der Seite, so gesäubert wie der Name.
  const wie = eintrag.angepasst ? t('vor-anpassung', {}, 'datei') : t('unlesbar', {}, 'datei');
  herunterladen(text, `${dateiname(name)}-${dateiname(wie)}-${zeit}.json`);
}

/** Verwirft einen geretteten Stand -- danach darf die Ablage wieder schreiben. */
export function geretteteVerwerfen(eintrag) {
  const i = nichtAufbewahrt.findIndex((e) => e.zeit === eintrag.zeit && e.roh === eintrag.roh);
  if (i >= 0) {
    nichtAufbewahrt.splice(i, 1);
    return;
  }
  try {
    const liste = aufbewahrte().filter((e) => e.zeit !== eintrag.zeit || e.roh !== eintrag.roh);
    if (liste.length) localStorage.setItem(GERETTET, JSON.stringify(liste));
    else localStorage.removeItem(GERETTET);
  } catch (fehler) {
    console.warn('Verwerfen nicht möglich:', fehler);
  }
}

/**
 * Holt die Mappe, mit der die Oberfläche startet, und welches ihrer
 * Projekte gezeigt war.
 *
 * Erst was abgelegt ist -- im Browser, im Programm auf der Platte --, sonst
 * das Beispiel. Lässt sich das Abgelegte nicht öffnen, wird es aufbewahrt
 * (`gerettete`), bevor das Beispiel kommt -- die Oberfläche zeigt es an,
 * solange es da ist. Ebenso, wo der Kern es beim Öffnen angepasst hat: dann
 * mit seinen Sätzen. Jede Sandbox beginnt neu. Wirft nur, wenn sich der
 * Arbeitsstand auf der Platte nicht lesen lässt.
 *
 * @returns {Promise<{mappe: Object, gewaehlt: number, gesichert: boolean}>}
 */
export async function mappeHolen() {
  const abgelegt = platte ? await vonDerPlatte() : ausDemBrowser();
  if (!abgelegt) return beispiel();
  let grund = abgelegt.fehler;
  if (!grund) {
    try {
      const { mappe, angepasst } = await api.mappeOeffnen(abgelegt.mappe, true);
      const { gewaehlt } = abgelegt;
      if (angepasst.length) retten(abgelegt.roh, { angepasst });
      return {
        mappe,
        gewaehlt: Number.isInteger(gewaehlt) && gewaehlt < mappe.projekte.length ? gewaehlt : 0,
        // Angepasst ist der Stand nicht mehr der, der auf der Platte liegt.
        gesichert: abgelegt.gesichert && !angepasst.length,
      };
    } catch (fehler) {
      grund = fehler.message;
    }
  }
  retten(abgelegt.roh, { grund });
  return beispiel();
}

/**
 * Was im Programm auf der Platte liegt, wie `ausDemBrowser`: der Rohtext der
 * Datei, die Mappe darin und, aus dem Browser, welches Projekt gezeigt war
 * und ob gesichert -- oder null, wenn es noch keinen Arbeitsstand gibt.
 */
async function vonDerPlatte() {
  const roh = await arbeitsstandLesen();
  if (roh === null) return null;
  const { gewaehlt, gesichert } = ausDemBrowser() ?? {};
  try {
    return { roh, mappe: JSON.parse(roh), gewaehlt, gesichert: !!gesichert };
  } catch (fehler) {
    return { roh, fehler: t('Kein lesbares JSON ({meldung}).', { meldung: fehler.message }) };
  }
}

/** Die Mappe mit dem Beispiel des Kerns -- der Start, wenn nichts abgelegt ist. */
async function beispiel() {
  const { mappe } = await api.beispiel();
  return { mappe, gewaehlt: 0, gesichert: true };
}

// ===========================================================================
// Platte
// ===========================================================================

/** Macht aus einem Projektnamen einen brauchbaren Dateinamen. */
export function dateiname(name) {
  const gesaeubert = [...(name || '')]
    .map((z) => (/[\p{L}\p{N}\-_]/u.test(z) ? z : '_'))
    .join('')
    .replace(/_+/g, '_')
    .replace(/^_|_$/g, '');
  return gesaeubert || 'projekt';
}

/**
 * Bietet die Mappe als .json zum Herunterladen an: mit einem Projekt unter
 * seinem Namen, mit mehreren als «Projekte 2026-11-20». Ein Stand vor einer
 * Anpassung des Kerns ist damit nicht mehr nötig: er geht weg.
 *
 * Eingerückt geschrieben: die Datei soll sich lesen und in einer Versions-
 * verwaltung vernünftig vergleichen lassen, nicht bloss klein sein.
 */
export function alsDateiSichern(mappe, gewaehlt) {
  const { projekte } = mappe;
  const heute = new Date();
  const datum = [heute.getFullYear(), heute.getMonth() + 1, heute.getDate()]
    .map((z) => String(z).padStart(2, '0')).join('-');
  const name = herunterladen(JSON.stringify(mappe, null, 2),
    `${dateiname(projekte.length === 1 ? projekte[0].name : t('Projekte {datum}', { datum }))}.json`);
  // Dieser Stand liegt jetzt auf der Platte -- das merkt sich die Ablage, damit
  // der Punkt am Speichern-Knopf auch morgen noch die Wahrheit sagt. Erst
  // weg mit dem Stand vor einer Anpassung: liess er sich nicht aufbewahren,
  // hielte er sonst die Ablage an.
  gerettete().filter((e) => e.angepasst).forEach(geretteteVerwerfen);
  ablegen(mappe, gewaehlt, true);
  return name;
}

/** Bietet einen Text als Datei zum Herunterladen an und gibt ihren Namen zurück. */
function herunterladen(text, name) {
  const adresse = URL.createObjectURL(
    new Blob([text], { type: 'application/json' }));
  const verweis = document.createElement('a');
  verweis.href = adresse;
  verweis.download = name;
  document.body.append(verweis);
  verweis.click();
  verweis.remove();
  // Erst freigeben, wenn der Browser den Download angenommen hat.
  setTimeout(() => URL.revokeObjectURL(adresse), 30000);
  return name;
}

/**
 * Lässt eine Datei wählen und gibt die geprüfte Mappe zurück, mit dem Namen
 * der Datei und dem, was der Kern beim Öffnen angepasst hat.
 *
 * @returns {Promise<{mappe: Object, datei: string, angepasst: string[]}|null>}
 *   null, wenn abgebrochen wurde
 */
export function ausDateiLaden() {
  return new Promise((erfuellen, ablehnen) => {
    const waehler = document.createElement('input');
    waehler.type = 'file';
    waehler.accept = 'application/json,.json';

    waehler.addEventListener('change', async () => {
      const datei = waehler.files?.[0];
      waehler.remove();
      if (!datei) return erfuellen(null);

      try {
        const roh = JSON.parse(await datei.text());
        // Die Sandboxen wie gespeichert; fehlt eine, legt der Kern sie an.
        const { mappe, angepasst } = await api.mappeOeffnen(roh);
        erfuellen({ mappe, datei: datei.name, angepasst });
      } catch (fehler) {
        // Die Meldung landet beim Benutzer (melden) -- darum übersetzt.
        ablehnen(new Error(t('«{name}» ist keine brauchbare Projektdatei: {grund}',
          { name: datei.name, grund: fehler.message })));
      }
    });

    // Bricht der Benutzer den Dateiwähler ab, kommt gar kein Ereignis -- in
    // den meisten Browsern jedenfalls. Das Versprechen bliebe dann offen, was
    // niemandem schadet: es hängt keine Sperre daran.
    waehler.addEventListener('cancel', () => {
      waehler.remove();
      erfuellen(null);
    });

    document.body.append(waehler);
    waehler.click();
  });
}
