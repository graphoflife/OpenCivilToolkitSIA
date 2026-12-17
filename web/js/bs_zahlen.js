/**
 * bs_zahlen.js -- wie ein Balkensystem seine Zahlen schreibt: mit Einheit
 * oder genau, als Vielfache von Zeichen.
 *
 * Ein Balkensystem mit Zahlen hat Meter, kN und kNm: ein Feld nimmt eine
 * Zahl, an einer Last steht «10 kN/m», eine Stelle zählt in % der Linie. Das
 * Balkensystem analytisch hat keine Einheiten (Benutzer, 2026-12-17): jede
 * Zahl ist ein Bruch, den der Kern genau liest -- «1/3», «0.25», auch «∞»
 * bei EI und EA --, eine Lage ein Vielfaches von L, eine Last eines von q, F
 * oder M; an der Last steht «q/2», und eine Stelle ist ein Anteil der
 * Stablänge ℓ. Welche Art ein System hat, sagt sein Katalog (`genau`), und
 * die Module des Balkensystems fragen `zahlen(art)` statt der Art.
 *
 * GEKÜRZT:
 * Was ein Bruchfeld nimmt, kürzt der Kern, bevor es ins Projekt kommt
 * (Anfrage `genaue_zahl`, dom.js): «0.25» steht danach als «1/4» da. So
 * kennt die Seite nur «n», «p/q» mit Vorzeichen und «∞», und um eine Zahl
 * fürs Auge zu haben, teilt sie bloss (`bruchWert`). Gerechnet wird damit
 * nichts, was in eine Rechnung geht.
 *
 * KOORDINATEN:
 * Ein Klick liegt auf einer Gleitkommazahl. Das Zeichenfenster schreibt sie
 * als den einfachsten Bruch, der höchstens 5·10⁻⁷ L daneben liegt
 * (`bruchAus`): das Raster in Achteln, Sechsteln und Dritteln gibt so genau
 * seine Brüche, und ein getippter Bruch mit einem Nenner bis 1400 kommt
 * auch nach dem Verschieben genau zurück -- so genau, wie das Fenster mit
 * Zahlen auf einen Millionstel rundet (`rund` in cad_modell.js).
 */

import { zahlText } from './cad_ansicht.js';
import { zahlfeldMitVar, bruchfeldMitVar } from './cad_app.js';
import { rund } from './cad_modell.js';
import { systemkatalog } from './bs_teile.js';

/** Wie ein unendlicher Wert dasteht -- ein Stab, der dehn- oder biegestarr ist. */
export const UNENDLICH = '∞';

/** Wie weit ein Bruch aus einem Klick höchstens von ihm liegt, in L. */
const TOLERANZ = 5.1e-7;

/** Eine genaue Zahl als Zahl fürs Auge: «1/3» → 0.333…, «∞» → Infinity. */
export function bruchWert(text) {
  const s = String(text ?? '').trim();
  if (s === UNENDLICH) return Infinity;
  const [p, q] = s.split('/');
  return q === undefined ? Number(p) : Number(p) / Number(q);
}

/**
 * Der Bruch mit dem kleinsten Nenner in [lo, hi], 0 ≤ lo ≤ hi -- über die
 * Kettenbruchentwicklung, als [p, q]. Nach 64 Stufen gibt es auf: dann ist
 * das Intervall so eng, dass kein kleiner Nenner hineinpasst.
 */
function einfachster(lo, hi, tiefe = 0) {
  const n = Math.floor(lo);
  if (n === lo) return [n, 1];
  if (n + 1 <= hi) return [n + 1, 1];
  if (tiefe > 64) return null;
  const innen = einfachster(1 / (hi - n), 1 / (lo - n), tiefe + 1);
  return innen && [n * innen[0] + innen[1], innen[0]];
}

/**
 * Eine Zahl als genaue Zahl, gekürzt wie der Kern sie schreibt: «2»,
 * «-1/3», «0» -- der einfachste Bruch innerhalb von 5·10⁻⁷ (KOORDINATEN).
 */
export function bruchAus(x) {
  if (!Number.isFinite(x)) return UNENDLICH;
  if (Math.abs(x) <= TOLERANZ) return '0';
  const b = einfachster(Math.abs(x) - TOLERANZ, Math.abs(x) + TOLERANZ);
  if (!b) return String(rund(x));
  const [p, q] = b;
  return `${x < 0 ? '-' : ''}${p}${q === 1 ? '' : `/${q}`}`;
}

/** Ob ein Zeichen eine Einheit ist -- «rad» --, die hinter der Zahl steht statt in ihr. */
const istEinheit = (zeichen) => /^[a-z]{2,}$/.test(zeichen);

/**
 * Eine genaue Zahl als Vielfaches eines Zeichens: «1» → «q», «1/2» →
 * «q/2», «-2/3» → «-2q/3», «2» → «2F»; vor einer Einheit wie rad steht die
 * Zahl: «1/1000 rad». Eine Kommazahl, die noch niemand gekürzt hat, steht
 * davor, wie sie ist.
 */
export function vielfaches(text, zeichen) {
  const s = String(text ?? '').trim();
  const m = /^(-?)(\d+)(?:\/(\d+))?$/.exec(s);
  if (m && m[2] === '0') return '0';
  if (!m || istEinheit(zeichen)) return istEinheit(zeichen) ? `${s} ${zeichen}` : `${s}${zeichen}`;
  const [, minus, p, q] = m;
  const kopf = p === '1' ? zeichen : `${p}${zeichen}`;
  return `${minus}${q ? `${kopf}/${q}` : kopf}`;
}

/** Ohne Vorzeichen -- der Betrag, wie er an einem Pfeil steht. */
const betrag = (text) => String(text ?? '').trim().replace(/^-/, '');

// ===========================================================================
// Die zwei Arten
// ===========================================================================

/**
 * Das Balkensystem mit Zahlen: Felder mit Pfeilen, Werte mit Einheit, die
 * Stelle einer Last in % der Linie, auf ein Zehntel.
 */
const MIT_ZAHLEN = {
  genau: false,
  wert: Number,
  feld: zahlfeldMitVar,
  text: (w, einheit) => `${zahlText(w, 2)} ${einheit}`,
  betragText: (w, einheit) => `${zahlText(Math.abs(w), 2)} ${einheit}`,
  bereich: (a, b, einheit) => `${zahlText(a, 2)} … ${zahlText(b, 2)} ${einheit}`,
  einheit: (e) => e,
  stelle: {
    anteil: (s) => s / 100,
    aus: (anteil) => Math.round(anteil * 1000) / 10,
    text: (s) => `${s} %`,
    einheit: '%',
  },
};

/**
 * Das Balkensystem analytisch: Bruchfelder, Werte als Vielfache ihres
 * Zeichens, die Stelle einer Last als Anteil der Stablänge -- ein Klick auf
 * Vierundzwanzigstel gerundet, so trifft er Hälften, Drittel, Viertel,
 * Sechstel und Achtel.
 */
const GENAU = {
  genau: true,
  wert: bruchWert,
  feld: bruchfeldMitVar,
  text: vielfaches,
  betragText: (w, zeichen) => vielfaches(betrag(w), zeichen),
  bereich: (a, b, zeichen) => `${vielfaches(a, zeichen)} … ${vielfaches(b, zeichen)}`,
  einheit: (zeichen) => (istEinheit(zeichen) ? zeichen : `· ${zeichen}`),
  stelle: {
    anteil: bruchWert,
    aus: (anteil) => bruchAus(Math.round(anteil * 24) / 24),
    text: (s) => vielfaches(s, 'ℓ'),
    einheit: '· ℓ',
  },
};

/** Wie das Zeichenfenster eines Systems analytisch seine Koordinaten liest und schreibt (cad_modell.js). */
export const KOORDINATEN_GENAU = {
  lesen: bruchWert,
  schreiben: bruchAus,
  feld: bruchfeldMitVar,
  /** Eine Stufe des Rasters: «L/8». */
  text: (r, einheit) => vielfaches(bruchAus(r), einheit),
};

/** Wie ein System seine Zahlen schreibt -- nach dem Katalog seiner Art. */
export function zahlen(art) {
  return systemkatalog(art, 'genau') ? GENAU : MIT_ZAHLEN;
}
