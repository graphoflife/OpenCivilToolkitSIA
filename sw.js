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
    "web/css/10-grundlage.css?v=1aa63acbccb3",
    "web/css/20-seite.css?v=b2798e1d3b26",
    "web/css/30-eingaben.css?v=4ca513b97309",
    "web/css/40-bericht.css?v=ffaccbe66077",
    "web/css/50-schmal.css?v=23494b1865c9",
    "web/css/60-zeichenfenster.css?v=db90813cf4c3",
    "web/css/70-notizbuch.css?v=573f05bdf891",
    "web/css/80-skizzen.css?v=6edad3badb43",
    "web/css/90-python.css?v=bec24d055c16",
    "web/js/ablage.js?v=0f46d913d5f6",
    "web/js/achsen.js?v=532931fd730a",
    "web/js/aktualisierung.js?v=3b107c9492f3",
    "web/js/api.js?v=5b2103d1c970",
    "web/js/app.js?v=764d992c2b68",
    "web/js/apps.js?v=f635443a67ab",
    "web/js/arten.js?v=5ccba1073a48",
    "web/js/balkensystem.js?v=8344770d6965",
    "web/js/baum.js?v=97b983cbbf34",
    "web/js/bausteine.js?v=4cab8e4ad097",
    "web/js/beispiele.js?v=7967aab86f5b",
    "web/js/bericht.js?v=513474ce1dba",
    "web/js/bewehrungssuche.js?v=d43efaa2a751",
    "web/js/bo_bild.js?v=4c4bac7bbc39",
    "web/js/bo_hang.js?v=9a4ad261508f",
    "web/js/bo_zeichnung.js?v=3dbb49f631c1",
    "web/js/boeschung.js?v=f4702f5a9c13",
    "web/js/bs_diagramme.js?v=1e3523bf99e1",
    "web/js/bs_eigenschaften.js?v=73594839f3f7",
    "web/js/bs_symbole.js?v=56886c0f34f3",
    "web/js/bs_teile.js?v=98918604592c",
    "web/js/bs_texte.js?v=7646659b6401",
    "web/js/bs_zeichnung.js?v=31b9d06247fe",
    "web/js/cad_ansicht.js?v=435930be32d7",
    "web/js/cad_app.js?v=3f42e962c137",
    "web/js/cad_auswahl.js?v=3a4dbb892982",
    "web/js/cad_befehle.js?v=45df1834edf8",
    "web/js/cad_eingabe.js?v=66c000c875b7",
    "web/js/cad_fenster.js?v=6b6725688c9c",
    "web/js/cad_modell.js?v=90ed2c2a1bbd",
    "web/js/cad_palette.js?v=a239cc396576",
    "web/js/cad_raum.js?v=38dacdb9ed9b",
    "web/js/cad_verlauf.js?v=7603b772b8be",
    "web/js/darstellung.js?v=23b2a92f2ce4",
    "web/js/decke.js?v=282945c54056",
    "web/js/diagramm.js?v=058655bb856a",
    "web/js/dk_eigenschaften.js?v=94d639cd3ace",
    "web/js/dk_ergebnis.js?v=52e56a53f7f5",
    "web/js/dk_grundriss.js?v=9fd88df934d1",
    "web/js/dk_schnitt.js?v=82c762dcf95b",
    "web/js/dk_zeichnung.js?v=8b43039ca032",
    "web/js/dom.js?v=087d7e1f4499",
    "web/js/ds_ansicht.js?v=865a1afb705c",
    "web/js/ds_grundriss.js?v=255ac0753a82",
    "web/js/ds_zeichnung.js?v=298bd3175ff7",
    "web/js/durchstanzen.js?v=041b16496f88",
    "web/js/eb_verlauf.js?v=75d42b0bab7c",
    "web/js/eb_zeichnung.js?v=ee4e558053b0",
    "web/js/editor.js?v=97f3abad7a0d",
    "web/js/einrichtung.js?v=58140ba0af68",
    "web/js/einstellungen.js?v=33ba9c999b3c",
    "web/js/erdbeben.js?v=134c54fa68a5",
    "web/js/fachwerkmodell.js?v=f7b0fefa5ee3",
    "web/js/faelle.js?v=1c1de3cf7146",
    "web/js/fallantwort.js?v=cab91f08ea3e",
    "web/js/fassung.js?v=7262d9127bba",
    "web/js/fenster.js?v=fea9cd66752a",
    "web/js/fw_bild.js?v=2a2a881eab45",
    "web/js/fw_suche.js?v=08c6baa9beb7",
    "web/js/fw_zeichnung.js?v=d125eac12a7c",
    "web/js/gb_skizze.js?v=1ea3ed3b71b2",
    "web/js/gb_zeichnung.js?v=9fa96246a230",
    "web/js/grundbruch.js?v=565ba41a3f1f",
    "web/js/haftung.js?v=83ea6ba9aad2",
    "web/js/kapitel.js?v=fb4e63ec4b08",
    "web/js/kern.js?v=1ba987699356",
    "web/js/kern_arbeiter.js?v=ee8603262c6b",
    "web/js/konsole.js?v=25434f6b739d",
    "web/js/kopierleiste.js?v=2af7c8ead463",
    "web/js/lagen.js?v=d1de89b1b40b",
    "web/js/lastfaelle.js?v=c641706fc6cf",
    "web/js/markdown.js?v=95b8ac3d60df",
    "web/js/material.js?v=6207ac358f98",
    "web/js/materialwahl.js?v=610f4cd09315",
    "web/js/mathe.js?v=f218656b8dbb",
    "web/js/mauerwerk.js?v=9689f5c79ad1",
    "web/js/mw_bild.js?v=492710b9c01b",
    "web/js/mw_querlasten.js?v=b3fa5f0b5e94",
    "web/js/mw_zeichnung.js?v=ed0d1d00d0d5",
    "web/js/nachweise.js?v=ffde63d3b312",
    "web/js/notizbuch.js?v=5079698154ff",
    "web/js/notizbuch_seite.js?v=639209806e79",
    "web/js/offline.js?v=1b6f6c615c08",
    "web/js/pf_querschnitt.js?v=62fc3206c74b",
    "web/js/pf_verlauf.js?v=7e01b39063a8",
    "web/js/pf_zeichnung.js?v=b505b6f3c884",
    "web/js/pfahl.js?v=2690ce83f65a",
    "web/js/platte.js?v=388db2f0d474",
    "web/js/platte_bilder.js?v=9593b50cad99",
    "web/js/plattenkapitel.js?v=f9c1fae81c60",
    "web/js/profilwahl.js?v=509ceecac884",
    "web/js/programm.js?v=c901081931d1",
    "web/js/projekte.js?v=1f602f0766d3",
    "web/js/python.js?v=6bf27e517723",
    "web/js/qa_aktionen.js?v=4702c1e51190",
    "web/js/qa_aus_system.js?v=6299d0d8ef77",
    "web/js/qa_blechdecke.js?v=e391d25b1258",
    "web/js/qa_diagramme.js?v=64397951142b",
    "web/js/qa_elemente.js?v=b959852d0ff2",
    "web/js/qa_fallteile.js?v=e1a42355460c",
    "web/js/qa_laengsschub.js?v=bd5de87c2a02",
    "web/js/qa_profile.js?v=e95a80494c5a",
    "web/js/qa_schnitt.js?v=1e7f50e0ad64",
    "web/js/qa_schubfluss.js?v=5e57b5d1587b",
    "web/js/qa_skizze.js?v=cb2c5d98d26a",
    "web/js/qa_spannglied.js?v=c12ae3494689",
    "web/js/qa_stabilitaet.js?v=1cd38d21338f",
    "web/js/qa_uebersicht.js?v=4b4c723a5d87",
    "web/js/qa_umriss.js?v=1b2bff30c505",
    "web/js/qa_vorlagen.js?v=4882ebb58daf",
    "web/js/qa_zeichnung.js?v=11d2d8e8a61a",
    "web/js/querschnittsanalyse.js?v=8d34a0a11c65",
    "web/js/setzung.js?v=d5f93ec68f81",
    "web/js/sinnbilder.js?v=b52972698262",
    "web/js/sinnbilder_boeschung.js?v=e375c2d6f083",
    "web/js/sinnbilder_mauerwerk.js?v=7ad7af700972",
    "web/js/spannungsbild.js?v=7c181ad7b08f",
    "web/js/standort.js?v=c5ca99ee78d1",
    "web/js/sz_zeichnung.js?v=078212bb5b86",
    "web/js/variablen.js?v=7d43b6f38cd9",
    "web/js/zeichnen.js?v=c8061ef1dbc1",
    "web/js/zustand.js?v=6982c2ce2fc2",
    "web/kern/notizbuch.json?v=b0448ebcb2e5",
    "web/kern/quellen.json?v=80af2df411f7"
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
