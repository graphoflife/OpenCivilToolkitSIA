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
    "web/css/10-grundlage.css?v=a62d44198c9b",
    "web/css/15-bausteine.css?v=69526fb1001b",
    "web/css/20-seite.css?v=8a8140bc6cac",
    "web/css/30-eingaben.css?v=21ffa631f5f8",
    "web/css/40-bericht.css?v=d3056883ca47",
    "web/css/60-zeichenfenster.css?v=057c8e93dd32",
    "web/css/70-notizbuch.css?v=3522d0ea3707",
    "web/css/80-skizzen.css?v=1d1f9e643a5f",
    "web/css/90-python.css?v=bec24d055c16",
    "web/js/ablage.js?v=810a9a5c3a67",
    "web/js/achsen.js?v=a3644e4421cb",
    "web/js/aktualisierung.js?v=69eeef2cedfc",
    "web/js/an_diagramme.js?v=f429e0e8246e",
    "web/js/analytisch.js?v=6baaba5c5d46",
    "web/js/api.js?v=f083d972c3b9",
    "web/js/app.js?v=bfdf03223490",
    "web/js/apps.js?v=0574e49f4091",
    "web/js/arten.js?v=67e5485d2de2",
    "web/js/balkensystem.js?v=ada31db1e8ac",
    "web/js/baum.js?v=bffd1880a985",
    "web/js/bausteine.js?v=4abde3a7635d",
    "web/js/beispiele.js?v=9bbf9e0ace6c",
    "web/js/bericht.js?v=22a59050f089",
    "web/js/bewehrungssuche.js?v=894c3c635bfd",
    "web/js/bo_bild.js?v=4ed4b52ad244",
    "web/js/bo_hang.js?v=ae10d7c9a4d7",
    "web/js/bo_zeichnung.js?v=16203cdf48ef",
    "web/js/boeschung.js?v=fb81927637ba",
    "web/js/bs_diagramme.js?v=2f8735949b04",
    "web/js/bs_eigenschaften.js?v=b6da68e7539e",
    "web/js/bs_symbole.js?v=30194343b894",
    "web/js/bs_teile.js?v=c69802a77e0a",
    "web/js/bs_texte.js?v=47a4799c29f0",
    "web/js/bs_zahlen.js?v=3b8a380990d2",
    "web/js/bs_zeichnung.js?v=3c472178db55",
    "web/js/cad_ansicht.js?v=3c9b6958f05d",
    "web/js/cad_app.js?v=fd323409e7d1",
    "web/js/cad_auswahl.js?v=7989bb862654",
    "web/js/cad_befehle.js?v=8f597510a093",
    "web/js/cad_eingabe.js?v=bff1a28d6b04",
    "web/js/cad_fenster.js?v=fac3735b9b60",
    "web/js/cad_modell.js?v=ac4ec70565e2",
    "web/js/cad_palette.js?v=053e0667f39e",
    "web/js/cad_raum.js?v=6eda4fa920f3",
    "web/js/cad_verlauf.js?v=7603b772b8be",
    "web/js/darstellung.js?v=23b2a92f2ce4",
    "web/js/decke.js?v=f97d87cf1a34",
    "web/js/diagramm.js?v=ef5c16ea14a5",
    "web/js/dk_eigenschaften.js?v=8203378a34d5",
    "web/js/dk_ergebnis.js?v=3c2847f874d9",
    "web/js/dk_grundriss.js?v=a8ed92417e2f",
    "web/js/dk_schnitt.js?v=a3d5e5c86402",
    "web/js/dk_zeichnung.js?v=f3d041c9cceb",
    "web/js/dom.js?v=07ff21c0e787",
    "web/js/ds_ansicht.js?v=965453c1c8de",
    "web/js/ds_grundriss.js?v=9f61aac9fc6b",
    "web/js/ds_zeichnung.js?v=4013e1799772",
    "web/js/durchstanzen.js?v=b65f007d176c",
    "web/js/eb_verlauf.js?v=0c81ee7105fe",
    "web/js/eb_zeichnung.js?v=ba82d39d8b27",
    "web/js/ed_zeichnung.js?v=6b41d81ae424",
    "web/js/editor.js?v=98beaecad4eb",
    "web/js/einrichtung.js?v=60b4b499e7ad",
    "web/js/einstellungen.js?v=2c849806c799",
    "web/js/erdbeben.js?v=4f6bfdfc52dd",
    "web/js/erddruck.js?v=206d1b01071e",
    "web/js/fachwerkmodell.js?v=976528f59f18",
    "web/js/faelle.js?v=c5d5a02ace52",
    "web/js/fallantwort.js?v=cab91f08ea3e",
    "web/js/fassung.js?v=279beeab3c42",
    "web/js/fenster.js?v=7827628c1a05",
    "web/js/fu_zeichnung.js?v=cc729df97dbe",
    "web/js/fundament.js?v=0025e174f613",
    "web/js/fw_bild.js?v=3e2c1fe97b45",
    "web/js/fw_suche.js?v=08c6baa9beb7",
    "web/js/fw_zeichnung.js?v=2864dcef2958",
    "web/js/gb_skizze.js?v=76ebdfeea825",
    "web/js/gb_zeichnung.js?v=fd7620391cf0",
    "web/js/grundbruch.js?v=a247c1384cb3",
    "web/js/haftung.js?v=a9627a033b55",
    "web/js/kapitel.js?v=fc3d66c6c0f1",
    "web/js/kern.js?v=f021e31f33f4",
    "web/js/kern_arbeiter.js?v=3280d187e883",
    "web/js/konsole.js?v=1ab1521c8c01",
    "web/js/kopierleiste.js?v=b4f0783311f8",
    "web/js/lagen.js?v=d1de89b1b40b",
    "web/js/lastfaelle.js?v=8837b7a7fedd",
    "web/js/markdown.js?v=95b8ac3d60df",
    "web/js/maske.js?v=942e2a9b8f2d",
    "web/js/material.js?v=e119f06e4a3b",
    "web/js/materialwahl.js?v=80e8537f169f",
    "web/js/mathe.js?v=5e7843836a7c",
    "web/js/mauerwerk.js?v=642145488be0",
    "web/js/mw_bild.js?v=da3b74271475",
    "web/js/mw_querlasten.js?v=2a4644e9435a",
    "web/js/mw_zeichnung.js?v=df09ed2d2fd1",
    "web/js/nachweise.js?v=ec3543d22ac5",
    "web/js/notizbuch.js?v=b841c6a9d553",
    "web/js/notizbuch_seite.js?v=3fc6e5543bcf",
    "web/js/offline.js?v=1b6f6c615c08",
    "web/js/pf_querschnitt.js?v=011fff734fda",
    "web/js/pf_verlauf.js?v=a29d616b053e",
    "web/js/pf_zeichnung.js?v=c624714f60db",
    "web/js/pfahl.js?v=ce2129ac84dc",
    "web/js/platte.js?v=98c4ad2a899f",
    "web/js/platte_bilder.js?v=1770f64c9264",
    "web/js/plattenkapitel.js?v=e4f4c2cc587a",
    "web/js/profilwahl.js?v=89eb480fd2d2",
    "web/js/programm.js?v=cf789b50c399",
    "web/js/projekte.js?v=eea98302f26e",
    "web/js/projektstand.js?v=12b822c85a9c",
    "web/js/python.js?v=9493796fd74e",
    "web/js/qa_aktionen.js?v=81cc3986ebfe",
    "web/js/qa_aus_system.js?v=26c4e7fe56df",
    "web/js/qa_blechdecke.js?v=54607bd53f8b",
    "web/js/qa_diagramme.js?v=80980dfc2be5",
    "web/js/qa_elemente.js?v=7e38b06d886c",
    "web/js/qa_fallteile.js?v=6cab41a4700a",
    "web/js/qa_laengsschub.js?v=50e189c5f9fa",
    "web/js/qa_profile.js?v=3233d5540c83",
    "web/js/qa_schnitt.js?v=a2622aa9e70a",
    "web/js/qa_schubfluss.js?v=75e69ba2f42f",
    "web/js/qa_skizze.js?v=40b7c0ce6be7",
    "web/js/qa_spannglied.js?v=f5b868caab19",
    "web/js/qa_stabilitaet.js?v=f9b5c0e355bd",
    "web/js/qa_uebersicht.js?v=0526459cc8f4",
    "web/js/qa_umriss.js?v=b15b0bf80cee",
    "web/js/qa_vorlagen.js?v=ee2bd0bd03a6",
    "web/js/qa_zeichnung.js?v=b93f3099a755",
    "web/js/querschnittsanalyse.js?v=74580064ebe8",
    "web/js/schnee_wind.js?v=25faaa1202e4",
    "web/js/setzung.js?v=666133b64242",
    "web/js/sinnbilder.js?v=184e4f9aca8f",
    "web/js/sinnbilder_balkensystem.js?v=5dd5e79f5dd3",
    "web/js/sinnbilder_boeschung.js?v=e375c2d6f083",
    "web/js/sinnbilder_decke.js?v=6a92cfbfa94f",
    "web/js/sinnbilder_durchstanzen.js?v=5a9278407d2a",
    "web/js/sinnbilder_erdbeben.js?v=ae84ad42d2e6",
    "web/js/sinnbilder_erddruck.js?v=7c09f8637785",
    "web/js/sinnbilder_fachwerkmodell.js?v=e5790ed04867",
    "web/js/sinnbilder_fundament.js?v=619dc9a3137d",
    "web/js/sinnbilder_grundbruch.js?v=caf36b09761c",
    "web/js/sinnbilder_mauerwerk.js?v=7ad7af700972",
    "web/js/sinnbilder_pfahl.js?v=16e0fb0c83d1",
    "web/js/sinnbilder_platte.js?v=c32d77f9d165",
    "web/js/sinnbilder_querschnittsanalyse.js?v=5952695b3b0b",
    "web/js/sinnbilder_schnee_wind.js?v=a83767f97c6d",
    "web/js/sinnbilder_setzung.js?v=bcf09064d076",
    "web/js/sinnbilder_stuetzmauer.js?v=0d71ca6db1d6",
    "web/js/sinnbilder_verbindung.js?v=e138245d14ef",
    "web/js/sm_zeichnung.js?v=85279e8c2a6b",
    "web/js/spannungsbild.js?v=92b5e19c7031",
    "web/js/sprache.js?v=bfd6b0eafa96",
    "web/js/standort.js?v=76c1d602582d",
    "web/js/stuetzmauer.js?v=4a36ad963daf",
    "web/js/sw_last.js?v=9befaf43cf20",
    "web/js/sw_wind.js?v=2e00ba9b723d",
    "web/js/sw_zeichnung.js?v=98ca7fc327e3",
    "web/js/systemwahl.js?v=b9a5077a89ed",
    "web/js/sz_zeichnung.js?v=f65d61727b3c",
    "web/js/variablen.js?v=7af545f1ee32",
    "web/js/vb_aus_system.js?v=064485367cd3",
    "web/js/vb_druck.js?v=21e2dfbab3ed",
    "web/js/vb_fahnenblech.js?v=35df9d2daf9e",
    "web/js/vb_formteil.js?v=ff82155d8c22",
    "web/js/vb_freierknoten.js?v=f1438a1f915e",
    "web/js/vb_fuge.js?v=f9a907d518ee",
    "web/js/vb_holz_beton.js?v=b19ff0e25277",
    "web/js/vb_holzbleche.js?v=09daca816b6e",
    "web/js/vb_knotenblech.js?v=64cbaf42574e",
    "web/js/vb_konsole.js?v=142b299e8df7",
    "web/js/vb_maske.js?v=cd0b53a57068",
    "web/js/vb_profilstoss.js?v=2c133fda29de",
    "web/js/vb_rahmenknoten.js?v=7c7b70ff0bcd",
    "web/js/vb_raum.js?v=64c5d15463e4",
    "web/js/vb_rohr.js?v=b622430dfd67",
    "web/js/vb_stahlknoten.js?v=a42b601c3345",
    "web/js/vb_stirnplatte.js?v=ec2625ed103a",
    "web/js/vb_stuetzenfuss.js?v=d2c14d812595",
    "web/js/vb_vollgewinde.js?v=9de541a022d0",
    "web/js/vb_vom_knoten.js?v=b822c05ca86c",
    "web/js/vb_winkelanschluss.js?v=e857f82834fb",
    "web/js/vb_zeichnung.js?v=d7ac19bd84f1",
    "web/js/verbindung.js?v=9d13f350fac9",
    "web/js/zeichnen.js?v=d91a92918ea8",
    "web/js/zustand.js?v=576f897ee775",
    "web/kern/notizbuch.json?v=a9b760215071",
    "web/kern/quellen.json?v=5482e9b1eeda",
    "web/sprachen/en.json?v=c3c0dc2f1999",
    "web/sprachen/fr.json?v=f586aff210ec",
    "web/sprachen/it.json?v=ceddfb3ccc1a"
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
