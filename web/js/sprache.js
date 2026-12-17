/**
 * sprache.js -- in welcher Sprache die Seite spricht, und `t()`.
 *
 * Die Sprache gilt für einen Besuch: ein Wechsel lädt die Seite neu
 * (einstellungen.js). Sie kommt aus der Wahl, die sich der Browser merkt,
 * sonst aus der ersten Sprache des Browsers, die die Seite anbietet, sonst
 * Deutsch. Angeboten wird, was fertig ist (`FERTIG`) -- mit `?sprachen=alle`
 * an der Adresse jede, auch eine halbfertige: so lässt sich jeder Stand
 * freigeben, auch mitten in der Arbeit an den Sprachen (Benutzer,
 * 2026-12-12).
 *
 * `t(satz, werte)` gibt einen Satz der Seite in dieser Sprache: aus ihrer
 * Tafel (`web/sprachen/<sprache>.json`), sonst deutsch. Die Tafeln schreibt
 * die Brücke aus den Übersetzungen im Kern (opencivil/core/sprache/), für
 * jeden Satz, den die Seite mit `t('…')` nennt (opencivil/web/seitensprache.py)
 * -- eine Übersetzung steht so an einer Stelle, für Kern und Seite. Der
 * erste Wert von `t` ist darum immer ein fester Text.
 *
 * Eingesetzt wird nur, was die Seite braucht, und gleich wie im Kern: `{name}`
 * setzt den Wert, `{n:Last|Lasten}` die Form, die die Zahl `n` verlangt --
 * nach der Regel der Sprache, in der der Satz steht; ein Satz ohne
 * Übersetzung bleibt bei der deutschen. Zahlen setzt die Seite vorher selbst
 * (`zahl`, `fest`); `t` schreibt einen Wert, wie er kommt. Dieselben Fälle
 * laufen im Kern und hier (tests/test_seitensprache.py).
 *
 * In node, für die Tests, ist die Sprache Deutsch.
 */


// Sprachen: geschrieben von «python3 -m opencivil.web.bruecke», nicht von Hand ändern
export const SPRACHEN = {"de": "Deutsch", "en": "English", "fr": "Français", "it": "Italiano"};
export const FERTIG = ["de", "en", "fr", "it"];
// Ende der Sprachen

/** Wo sich der Browser die Wahl merkt -- unter der Vorsilbe von ablage.js. */
const GEWAEHLT = 'opencivil.sprache';

/** Wann ein Wort in der Einzahl steht, je Regel -- wie `EINZAHL` im Kern. */
const EINZAHL = {
  eins: (n) => Math.abs(n) === 1,
  unter_zwei: (n) => Math.abs(n) < 2,
};

/** Ein Feld eines Satzes: `{name}` oder `{n:Last|Lasten}`. */
const FELD = /\{([\p{L}_][\p{L}\p{N}_]*)(?::([^{}|]*)\|([^{}|]*))?\}/gu;

/** Die Regel des Deutschen: sie gilt für jeden Satz ohne Übersetzung. */
const DEUTSCH = { einzahl: 'eins', saetze: {} };

/** Ob die Seite in einem Browser läuft -- in node nicht. */
const IM_BROWSER = typeof window !== 'undefined';

/** Die Sprachen, die der Schalter anbietet: die fertigen, mit `?sprachen=alle` jede. */
export function angeboten() {
  const alle = IM_BROWSER && new URLSearchParams(location.search).get('sprachen') === 'alle';
  return alle ? Object.keys(SPRACHEN) : [...FERTIG];
}

/** Die Sprache dieses Besuchs: die gewählte, sonst die erste des Browsers, die es gibt. */
function bestimmen() {
  if (!IM_BROWSER) return 'de';
  const angebot = angeboten();
  let gewaehlt = null;
  try {
    gewaehlt = localStorage.getItem(GEWAEHLT);
  } catch {
    // Ohne Ablage gilt, was der Browser sagt.
  }
  if (angebot.includes(gewaehlt)) return gewaehlt;
  const browser = (navigator.languages || [navigator.language || ''])
    .map((s) => s.slice(0, 2).toLowerCase());
  return browser.find((s) => angebot.includes(s)) || 'de';
}

/** Die Sprache der Seite, für diesen Besuch. */
export const SPRACHE = bestimmen();

/**
 * Die Tafel der Sprache -- `{einzahl, saetze}`. Fehlt sie, etwa ohne Netz
 * vor dem ersten Besuch, spricht die Seite deutsch, statt nicht zu starten.
 */
async function tafelLaden(sprache) {
  if (sprache === 'de') return DEUTSCH;
  try {
    const antwort = await fetch(import.meta.resolve(`../sprachen/${sprache}.json`));
    if (antwort.ok) return await antwort.json();
  } catch {
    // Unten: deutsch.
  }
  console.warn(`Keine Tafel für «${sprache}» -- die Seite spricht deutsch.`);
  return DEUTSCH;
}

const TAFEL = await tafelLaden(SPRACHE);

if (IM_BROWSER) document.documentElement.lang = SPRACHE;

/**
 * Setzt `werte` in `satz`, nach `tafel` (`{einzahl, saetze}`) -- ohne
 * Übersetzung dort der deutsche Satz mit der deutschen Regel. Für `t` und
 * die Tests, die jede Sprache prüfen.
 */
export function einsetzen(satz, werte, tafel, zusammenhang = '') {
  const uebersetzt = (zusammenhang ? tafel.saetze[`${satz}|${zusammenhang}`] : undefined)
    ?? tafel.saetze[satz];
  const vorlage = uebersetzt ?? satz;
  const einzahl = EINZAHL[uebersetzt === undefined ? DEUTSCH.einzahl : tafel.einzahl];
  return vorlage.replace(FELD, (_, name, eins, viele) => {
    if (!(name in werte)) throw new Error(`«${satz}»: kein Wert für «${name}».`);
    const wert = werte[name];
    if (eins === undefined) return String(wert);
    if (typeof wert !== 'number') throw new Error(`«${satz}»: «${name}» braucht eine Zahl.`);
    return einzahl(wert) ? eins : viele;
  });
}

/**
 * Ein Satz der Seite in ihrer Sprache, mit `werte` eingesetzt. Hat ein Wort
 * an zwei Stellen zwei Bedeutungen, sagt `zusammenhang` an einer, welche:
 * `t('Feld', {}, 'maske')` (`opencivil/core/sprache/text.py`, ZUSAMMENHANG).
 */
export function t(satz, werte = {}, zusammenhang = '') {
  return einsetzen(satz, werte, TAFEL, zusammenhang);
}

/**
 * Die festen Texte von index.html in der Sprache der Seite: ein Element mit
 * `data-t="text title"` bekommt seinen Text und die genannten Attribute
 * übersetzt (opencivil/web/seitensprache.py liest sie für die Tafeln). Auf
 * Deutsch bleibt alles, wie es im HTML steht.
 */
function seiteUebersetzen() {
  if (!IM_BROWSER || SPRACHE === 'de') return;
  for (const knoten of document.querySelectorAll('[data-t]')) {
    for (const was of knoten.dataset.t.split(/\s+/).filter(Boolean)) {
      if (was === 'text') knoten.textContent = t(knoten.textContent.trim());
      else if (knoten.hasAttribute(was)) knoten.setAttribute(was, t(knoten.getAttribute(was)));
    }
  }
}

seiteUebersetzen();

/**
 * «A», «A und B», «A, B und C» -- mit `wort` 'oder': «A, B oder C». In
 * jeder Sprache mit ihrem Wort, wie `aufgezaehlt` im Kern
 * (opencivil/core/sprache/text.py). Die Teile sind schon übersetzt.
 */
export function aufzaehlen(teile, wort = 'und') {
  const verbinder = wort === 'oder' ? t('oder') : t('und');
  return [teile.slice(0, -1).join(', '), teile[teile.length - 1] ?? '']
    .filter(Boolean).join(` ${verbinder} `);
}

/**
 * Wählt die Sprache: der Browser merkt sie sich, ab dem nächsten Laden
 * gilt sie. False, wenn er sich nichts merken kann.
 */
export function spracheMerken(sprache) {
  try {
    localStorage.setItem(GEWAEHLT, sprache);
    return true;
  } catch {
    return false;
  }
}
