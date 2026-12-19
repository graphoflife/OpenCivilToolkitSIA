/**
 * sw.js -- Die Seite auch ohne Netz: ein Service Worker.
 *
 * Wer die Seite einmal geöffnet hat, öffnet sie danach auch ohne Netz -- und
 * schneller: was sie zum Starten braucht, liegt in einem Speicher des
 * Browsers (Cache Storage) und kommt von dort, ohne zu fragen. Gerechnet wird
 * ohnehin im Browser. Angemeldet wird er von `web/js/offline.js`, nur wo kein
 * Server rechnet.
 *
 * Er liegt im Wurzelverzeichnis, nicht unter web/: ein Service Worker gilt
 * nur für Seiten unter seinem Ordner, und auch die Wurzel soll ohne Netz
 * aufgehen -- sie ist die veröffentlichte Adresse und leitet auf web/ weiter.
 *
 * WAS WOHER KOMMT:
 * - Was eine Marke trägt (`?v=…`): aus dem Speicher. Eine geänderte Datei
 *   hat eine neue Marke, also eine neue Adresse; eine alte Fassung kann so
 *   nie kommen.
 * - Was unter web/vendor/ liegt -- Pyodide, KaTeX, die Schrift --: aus dem
 *   Speicher, je Ordner einem, benannt nach der Marke seines Inhalts. Eine
 *   Veröffentlichung, die Pyodide nicht anrührt, lässt seine 13 MB liegen.
 * - Die Seiten selbst, das Manifest und das Zeichen: zuerst aus dem Netz,
 *   ohne Netz aus dem Speicher. So kommt nach einer Veröffentlichung die neue
 *   Seite mit den neuen Marken.
 * - Das Notizbuch ebenso; in den Speicher kommt eine Seite, sobald man sie
 *   einmal geöffnet hat.
 * - Alles andere, etwa die Anfragen an einen Server: wie ohne ihn.
 *
 * NEUE FASSUNG:
 * Was in den Speicher gehört, schreibt die Brücke unten zwischen die beiden
 * Kommentare (`opencivil/web/bruecke.py`). Ändert sich etwas, ändert sich
 * diese Datei, und der Browser installiert sie neu: sie legt nach, was
 * fehlt, und räumt weg, was nicht mehr dazugehört. Nur ihre eigenen Speicher
 * (`opencivil-…`): auf github.io teilen sich alle Seiten eines Kontos einen
 * Ursprung, und damit die Speicher. Einen davon füllt der Faden des Kerns
 * selbst, mit dem, was Python übersetzt hat (`web/js/kern_arbeiter.js`).
 */

// Versionsmarken: geschrieben von «python3 -m opencivil.web.bruecke», nicht von Hand ändern
const VORRAT = {
  "seiten": [
    "./",
    "web/",
    "web/manifest.webmanifest",
    "web/favicon.svg"
  ],
  "dateien": [
    "web/css/10-grundlage.css?v=264c88e89426",
    "web/css/15-bausteine.css?v=cc9fa49b0d36",
    "web/css/20-seite.css?v=92c18d401e20",
    "web/css/30-eingaben.css?v=7f32de0b1226",
    "web/css/40-bericht.css?v=2a03da925c78",
    "web/css/60-zeichenfenster.css?v=46ced8ce8fcb",
    "web/css/70-notizbuch.css?v=3522d0ea3707",
    "web/css/80-skizzen.css?v=aade8a76de6d",
    "web/css/90-python.css?v=bec24d055c16",
    "web/js/ablage.js?v=810a9a5c3a67",
    "web/js/achsen.js?v=d285a714a777",
    "web/js/aktualisierung.js?v=69eeef2cedfc",
    "web/js/an_diagramme.js?v=f81a78c26daf",
    "web/js/analytisch.js?v=cabc2024eb45",
    "web/js/api.js?v=e42e90bc909a",
    "web/js/app.js?v=b392b5083744",
    "web/js/apps.js?v=4985f877f75e",
    "web/js/arten.js?v=3dbb3ccab202",
    "web/js/balkensystem.js?v=f41be7c654f4",
    "web/js/baum.js?v=012c3a709ac9",
    "web/js/bausteine.js?v=930a1037359f",
    "web/js/beispiele.js?v=9bbf9e0ace6c",
    "web/js/bericht.js?v=7a4686396c94",
    "web/js/bewehrungssuche.js?v=894c3c635bfd",
    "web/js/bo_bild.js?v=66af495baac4",
    "web/js/bo_hang.js?v=3e68d3a382ec",
    "web/js/bo_zeichnung.js?v=16203cdf48ef",
    "web/js/boeschung.js?v=498103642bc3",
    "web/js/bs_diagramme.js?v=ed2b10bb44d9",
    "web/js/bs_eigenschaften.js?v=25a479ab26e3",
    "web/js/bs_symbole.js?v=dd8d358d2110",
    "web/js/bs_teile.js?v=c69802a77e0a",
    "web/js/bs_texte.js?v=89e321ca73ba",
    "web/js/bs_zahlen.js?v=3b8a380990d2",
    "web/js/bs_zeichnung.js?v=eaf5f37d413f",
    "web/js/cad_ansicht.js?v=7c6243e96b9e",
    "web/js/cad_app.js?v=076db8865e1e",
    "web/js/cad_auswahl.js?v=7989bb862654",
    "web/js/cad_befehle.js?v=8f597510a093",
    "web/js/cad_eingabe.js?v=bff1a28d6b04",
    "web/js/cad_fenster.js?v=fac3735b9b60",
    "web/js/cad_modell.js?v=ac4ec70565e2",
    "web/js/cad_palette.js?v=053e0667f39e",
    "web/js/cad_raum.js?v=62df51b30a6a",
    "web/js/cad_verlauf.js?v=7603b772b8be",
    "web/js/darstellung.js?v=23b2a92f2ce4",
    "web/js/decke.js?v=c9830f36db43",
    "web/js/diagramm.js?v=3e17c62c28e5",
    "web/js/dk_eigenschaften.js?v=c5b7b163ac67",
    "web/js/dk_ergebnis.js?v=f769f1b4f91a",
    "web/js/dk_grundriss.js?v=3906d7405b8a",
    "web/js/dk_schnitt.js?v=c525dbb2fcfa",
    "web/js/dk_zeichnung.js?v=f3d041c9cceb",
    "web/js/dom.js?v=1082bad0dc7e",
    "web/js/ds_ansicht.js?v=72c5a77eab26",
    "web/js/ds_grundriss.js?v=5bf61ff45899",
    "web/js/ds_zeichnung.js?v=4013e1799772",
    "web/js/durchstanzen.js?v=e33d9efaa7ea",
    "web/js/eb_verlauf.js?v=704e418f0efb",
    "web/js/eb_zeichnung.js?v=88ee964e8942",
    "web/js/ed_zeichnung.js?v=adb824cd8d5e",
    "web/js/editor.js?v=98beaecad4eb",
    "web/js/einrichtung.js?v=60b4b499e7ad",
    "web/js/einstellungen.js?v=2c849806c799",
    "web/js/erdbeben.js?v=fefe30ae80ae",
    "web/js/erddruck.js?v=e0dce0e08c98",
    "web/js/fachwerkmodell.js?v=832ad210eae1",
    "web/js/faelle.js?v=4a0e0285e050",
    "web/js/fallantwort.js?v=cab91f08ea3e",
    "web/js/fassung.js?v=279beeab3c42",
    "web/js/fenster.js?v=7827628c1a05",
    "web/js/fu_zeichnung.js?v=89b55a00edd3",
    "web/js/fundament.js?v=fc7f14dff74e",
    "web/js/fw_bild.js?v=35cf78bd4269",
    "web/js/fw_suche.js?v=08c6baa9beb7",
    "web/js/fw_zeichnung.js?v=2864dcef2958",
    "web/js/gb_skizze.js?v=ad775ac7076b",
    "web/js/gb_zeichnung.js?v=99cdbaa6a448",
    "web/js/grundbruch.js?v=0dcbd2fcf6fc",
    "web/js/haftung.js?v=a9627a033b55",
    "web/js/kapitel.js?v=1b882d6c1821",
    "web/js/kern.js?v=f021e31f33f4",
    "web/js/kern_arbeiter.js?v=3280d187e883",
    "web/js/konsole.js?v=1ab1521c8c01",
    "web/js/kopierleiste.js?v=b4f0783311f8",
    "web/js/lagen.js?v=d1de89b1b40b",
    "web/js/lastfaelle.js?v=75c545b8301a",
    "web/js/markdown.js?v=95b8ac3d60df",
    "web/js/maske.js?v=6f6e69253537",
    "web/js/material.js?v=e119f06e4a3b",
    "web/js/materialwahl.js?v=80e8537f169f",
    "web/js/mathe.js?v=5e7843836a7c",
    "web/js/mauerwerk.js?v=fbb4fb36e469",
    "web/js/mw_bild.js?v=d9a6f082c40c",
    "web/js/mw_querlasten.js?v=2a4644e9435a",
    "web/js/mw_zeichnung.js?v=df09ed2d2fd1",
    "web/js/nachweise.js?v=3ed84b3d4508",
    "web/js/notizbuch.js?v=b841c6a9d553",
    "web/js/notizbuch_seite.js?v=3fc6e5543bcf",
    "web/js/offline.js?v=1b6f6c615c08",
    "web/js/pf_querschnitt.js?v=1ddaf0d23931",
    "web/js/pf_verlauf.js?v=b8022d1853cf",
    "web/js/pf_zeichnung.js?v=b23bdf2527dd",
    "web/js/pfahl.js?v=b4cf8a942961",
    "web/js/platte.js?v=98c4ad2a899f",
    "web/js/platte_bilder.js?v=983e7d629ed4",
    "web/js/plattenkapitel.js?v=b3578fd7cea3",
    "web/js/profilwahl.js?v=9ecfd88d341f",
    "web/js/programm.js?v=cf789b50c399",
    "web/js/projekte.js?v=eea98302f26e",
    "web/js/python.js?v=9493796fd74e",
    "web/js/qa_aktionen.js?v=81cc3986ebfe",
    "web/js/qa_aus_system.js?v=fc0720b3729c",
    "web/js/qa_blechdecke.js?v=54607bd53f8b",
    "web/js/qa_diagramme.js?v=1ae0a2ee65e2",
    "web/js/qa_elemente.js?v=449e60afbf13",
    "web/js/qa_fallteile.js?v=6cab41a4700a",
    "web/js/qa_laengsschub.js?v=50e189c5f9fa",
    "web/js/qa_profile.js?v=3233d5540c83",
    "web/js/qa_schnitt.js?v=0683aeb9408b",
    "web/js/qa_schubfluss.js?v=75e69ba2f42f",
    "web/js/qa_skizze.js?v=864f1990bed4",
    "web/js/qa_spannglied.js?v=c3d2a4046b22",
    "web/js/qa_stabilitaet.js?v=f9b5c0e355bd",
    "web/js/qa_uebersicht.js?v=0526459cc8f4",
    "web/js/qa_umriss.js?v=1b2bff30c505",
    "web/js/qa_vorlagen.js?v=ee2bd0bd03a6",
    "web/js/qa_zeichnung.js?v=fcfc1bec059d",
    "web/js/querschnittsanalyse.js?v=b419d66619da",
    "web/js/setzung.js?v=877e2de3eb33",
    "web/js/sinnbilder.js?v=5a805684b2a0",
    "web/js/sinnbilder_balkensystem.js?v=5dd5e79f5dd3",
    "web/js/sinnbilder_boeschung.js?v=e375c2d6f083",
    "web/js/sinnbilder_decke.js?v=6a92cfbfa94f",
    "web/js/sinnbilder_durchstanzen.js?v=5a9278407d2a",
    "web/js/sinnbilder_erdbeben.js?v=ae84ad42d2e6",
    "web/js/sinnbilder_erddruck.js?v=7c09f8637785",
    "web/js/sinnbilder_fachwerkmodell.js?v=e5790ed04867",
    "web/js/sinnbilder_fundament.js?v=5e6e70f89b93",
    "web/js/sinnbilder_grundbruch.js?v=caf36b09761c",
    "web/js/sinnbilder_mauerwerk.js?v=7ad7af700972",
    "web/js/sinnbilder_pfahl.js?v=16e0fb0c83d1",
    "web/js/sinnbilder_platte.js?v=c32d77f9d165",
    "web/js/sinnbilder_querschnittsanalyse.js?v=5952695b3b0b",
    "web/js/sinnbilder_setzung.js?v=bcf09064d076",
    "web/js/spannungsbild.js?v=5db293e554a8",
    "web/js/sprache.js?v=bfd6b0eafa96",
    "web/js/standort.js?v=76c1d602582d",
    "web/js/sz_zeichnung.js?v=fb1c7cc7efaf",
    "web/js/variablen.js?v=7af545f1ee32",
    "web/js/zeichnen.js?v=82915fe1c068",
    "web/js/zustand.js?v=23246df4d139",
    "web/kern/notizbuch.json?v=98d326843333",
    "web/kern/quellen.json?v=329951e9b150",
    "web/sprachen/en.json?v=5012660e06d2",
    "web/sprachen/fr.json?v=8f33e54813d5",
    "web/sprachen/it.json?v=d6050125349b"
  ],
  "fremd": {
    "web/vendor/jetbrains-mono/": {
      "marke": "cd30e5f41e08",
      "dateien": [
        "web/vendor/jetbrains-mono/JetBrainsMono-Variable.woff2"
      ]
    },
    "web/vendor/katex/": {
      "marke": "f8d5d22b3057",
      "dateien": [
        "web/vendor/katex/fonts/KaTeX_AMS-Regular.woff2",
        "web/vendor/katex/fonts/KaTeX_Caligraphic-Bold.woff2",
        "web/vendor/katex/fonts/KaTeX_Caligraphic-Regular.woff2",
        "web/vendor/katex/fonts/KaTeX_Fraktur-Bold.woff2",
        "web/vendor/katex/fonts/KaTeX_Fraktur-Regular.woff2",
        "web/vendor/katex/fonts/KaTeX_Main-Bold.woff2",
        "web/vendor/katex/fonts/KaTeX_Main-BoldItalic.woff2",
        "web/vendor/katex/fonts/KaTeX_Main-Italic.woff2",
        "web/vendor/katex/fonts/KaTeX_Main-Regular.woff2",
        "web/vendor/katex/fonts/KaTeX_Math-BoldItalic.woff2",
        "web/vendor/katex/fonts/KaTeX_Math-Italic.woff2",
        "web/vendor/katex/fonts/KaTeX_SansSerif-Bold.woff2",
        "web/vendor/katex/fonts/KaTeX_SansSerif-Italic.woff2",
        "web/vendor/katex/fonts/KaTeX_SansSerif-Regular.woff2",
        "web/vendor/katex/fonts/KaTeX_Script-Regular.woff2",
        "web/vendor/katex/fonts/KaTeX_Size1-Regular.woff2",
        "web/vendor/katex/fonts/KaTeX_Size2-Regular.woff2",
        "web/vendor/katex/fonts/KaTeX_Size3-Regular.woff2",
        "web/vendor/katex/fonts/KaTeX_Size4-Regular.woff2",
        "web/vendor/katex/fonts/KaTeX_Typewriter-Regular.woff2",
        "web/vendor/katex/katex.min.css",
        "web/vendor/katex/katex.min.js"
      ]
    },
    "web/vendor/pyodide/": {
      "marke": "94b0be0c39de",
      "dateien": [
        "web/vendor/pyodide/pyodide-lock.json",
        "web/vendor/pyodide/pyodide.asm.mjs",
        "web/vendor/pyodide/pyodide.asm.wasm",
        "web/vendor/pyodide/pyodide.mjs",
        "web/vendor/pyodide/python_stdlib.zip"
      ]
    }
  }
};
// Ende der Versionsmarken

/** Dieser Ordner: alle Pfade in `VORRAT` gehen von ihm aus. */
const BASIS = new URL('./', self.location);

const VORSILBE = 'opencivil-';
const SPEICHER = {
  dateien: `${VORSILBE}dateien`,
  seiten: `${VORSILBE}seiten`,
  notizbuch: `${VORSILBE}notizbuch`,
  // Den füllt der Faden des Kerns; hier steht er, damit ihn das Aufräumen
  // stehen lässt.
  uebersetzt: `${VORSILBE}uebersetzt`,
};

const adresse = (pfad) => new URL(pfad, BASIS).href;

/** Der Speicher eines Ordners unter web/vendor/, benannt nach der Marke seines Inhalts. */
const fremdSpeicher = (ordner) => `${VORSILBE}${ordner.split('/').at(-2)}-${VORRAT.fremd[ordner].marke}`;

/** Unter welcher Adresse eine Seite im Speicher liegt: «web/index.html» ist «web/». */
const seitenSchluessel = (url) => url.origin + url.pathname.replace(/index\.html$/, '');

// ===========================================================================
// Installieren und aufräumen
// ===========================================================================

self.addEventListener('install', (ereignis) => {
  // Sofort an die Stelle des alten: der hat nichts, was die Seite noch braucht.
  ereignis.waitUntil(anlegen().then(() => self.skipWaiting()));
});

self.addEventListener('activate', (ereignis) => {
  ereignis.waitUntil(aufraeumen().then(() => self.clients.claim()));
});

/**
 * Legt in den Speicher, was dort fehlt -- die Seiten jedes Mal neu. Scheitert
 * eine Anfrage, scheitert die Installation, und der Browser versucht es beim
 * nächsten Besuch wieder: halb angelegt hiesse, ohne Netz fehlte etwas.
 */
async function anlegen() {
  const seiten = await caches.open(SPEICHER.seiten);
  await seiten.addAll(VORRAT.seiten.map(adresse));
  await nachlegen(SPEICHER.dateien, VORRAT.dateien);
  for (const [ordner, { dateien }] of Object.entries(VORRAT.fremd)) {
    await nachlegen(fremdSpeicher(ordner), dateien);
  }
}

async function nachlegen(name, pfade) {
  const speicher = await caches.open(name);
  const fehlt = [];
  for (const pfad of pfade) {
    if (!(await speicher.match(adresse(pfad)))) fehlt.push(adresse(pfad));
  }
  await speicher.addAll(fehlt);
}

/** Löscht die eigenen Speicher, die nicht mehr dazugehören, und die Dateien mit alten Marken. */
async function aufraeumen() {
  const gueltig = new Set([
    ...Object.values(SPEICHER), ...Object.keys(VORRAT.fremd).map(fremdSpeicher)]);
  for (const name of await caches.keys()) {
    if (name.startsWith(VORSILBE) && !gueltig.has(name)) await caches.delete(name);
  }
  const dateien = await caches.open(SPEICHER.dateien);
  const heute = new Set(VORRAT.dateien.map(adresse));
  for (const anfrage of await dateien.keys()) {
    if (!heute.has(anfrage.url)) await dateien.delete(anfrage);
  }
}

// ===========================================================================
// Anfragen
// ===========================================================================

self.addEventListener('fetch', (ereignis) => {
  const anfrage = ereignis.request;
  const url = new URL(anfrage.url);
  if (anfrage.method !== 'GET' || !url.href.startsWith(BASIS.href)) return;
  const pfad = url.pathname.slice(BASIS.pathname.length);
  const fremd = Object.keys(VORRAT.fremd).find((ordner) => pfad.startsWith(ordner));
  if (url.searchParams.has('v')) {
    ereignis.respondWith(ausDemSpeicher(ereignis, SPEICHER.dateien));
  } else if (fremd) {
    ereignis.respondWith(ausDemSpeicher(ereignis, fremdSpeicher(fremd)));
  } else if (anfrage.mode === 'navigate' || VORRAT.seiten.includes(pfad)) {
    ereignis.respondWith(ausDemNetz(ereignis, SPEICHER.seiten, seitenSchluessel(url)));
  } else if (pfad.startsWith('notizbuch/')) {
    ereignis.respondWith(ausDemNetz(ereignis, SPEICHER.notizbuch, url.href));
  }
});

/**
 * Legt eine Antwort in den Speicher, ohne sie aufzuhalten: die Seite bekommt
 * sie sofort, Stück für Stück, während die Kopie in den Speicher läuft --
 * Pyodide übersetzt seine 9.6 MB schon, während sie noch kommen.
 */
function ablegen(ereignis, speicher, schluessel, antwort) {
  if (antwort.ok) ereignis.waitUntil(speicher.put(schluessel, antwort.clone()));
  return antwort;
}

/** Aus dem Speicher; fehlt es dort, aus dem Netz -- und dann in den Speicher. */
async function ausDemSpeicher(ereignis, name) {
  const speicher = await caches.open(name);
  const gespeichert = await speicher.match(ereignis.request);
  if (gespeichert) return gespeichert;
  return ablegen(ereignis, speicher, ereignis.request, await fetch(ereignis.request));
}

/** Aus dem Netz, und dann in den Speicher; ohne Netz aus dem Speicher. */
async function ausDemNetz(ereignis, name, schluessel) {
  const speicher = await caches.open(name);
  try {
    return ablegen(ereignis, speicher, schluessel, await fetch(ereignis.request));
  } catch (fehler) {
    const gespeichert = await speicher.match(schluessel);
    if (gespeichert) return gespeichert;
    throw fehler;
  }
}
