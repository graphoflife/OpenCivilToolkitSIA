/**
 * ds_grundriss.js -- der Grundriss einer Durchstanzstelle als Bild.
 *
 * Von oben gesehen, x nach rechts, y nach oben, in mm: die Stütze oder Wand,
 * die Plattenränder -- was jenseits liegt, grau --, die Aussparungen mit
 * einem Kreuz, die Plattenbereiche getönt mit ihrer Dicke und der
 * Nachweisschnitt im Abstand d_v/2. Was von ihm zählt, ist ausgezogen, was
 * nicht zählt, gestrichelt: neben den Ecken grosser Stützen und im Schatten
 * der Aussparungen. An jeder Stufe eines Bereichs ihr Schnitt, je in seiner
 * Farbe -- welche, sagt die Legende des Kerns --, und der schwächste Schnitt
 * durch verschiedene Dicken, wo ein Bereich neben der Stütze liegt. Braucht es
 * Durchstanzbewehrung, stehen ihre Leisten mit den Ankern da und der äussere
 * Schnitt um sie.
 *
 * Alles kommt aus der Lösung, wie der Kern es gerechnet hat
 * (opencivil/web/durchstanzdaten.py) -- auch der Umriss der Stütze. Steht im
 * Bild etwas anderes als in den Eingaben, ist die Rechnung noch nicht
 * zurück. Zwei Bilder zeichnen damit: die Karte im Reiter «Diagramme» und
 * das Zeichenfenster, in dem Aussparungen und Bereiche entstehen
 * (ds_zeichnung.js) -- beide über `grundrissTeile`; das Zeichenfenster gibt
 * ihm Aussparungen und Bereiche, wie sie gerade gezeichnet sind.
 */

import { karte } from './bausteine.js';
import { el, svgEl } from './dom.js';
import { ansichtKarte } from './ds_ansicht.js';
import { BREITE, legende, linie, text } from './gb_skizze.js';
import { zustand } from './zustand.js';

/** So hoch wird das Bild höchstens und mindestens, in px. */
const HOEHE = [260, 520];
const RAND = 18;

/** `[x, y]` -> «M… L…», geschlossen oder offen. */
function pfadVon(punkte, zu) {
  const d = punkte.map(([x, y], i) => `${i ? 'L' : 'M'}${x.toFixed(1)} ${y.toFixed(1)}`).join(' ');
  return zu ? `${d} Z` : d;
}

/**
 * Was vom Rechteck `sicht` jenseits eines Plattenrands liegt: das Rechteck,
 * an der Geraden des Rands abgeschnitten. Nur fürs Bild -- welcher Teil des
 * Schnitts in der Platte liegt, sagt der Kern.
 */
function jenseits([[x0, y0], [x1, y1]], { punkt, richtung }) {
  const n = [Math.cos(richtung), Math.sin(richtung)];
  const seite = (p) => (p[0] - punkt[0]) * n[0] + (p[1] - punkt[1]) * n[1];
  const ecken = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
  const aussen = [];
  ecken.forEach((p, i) => {
    const q = ecken[(i + 1) % 4];
    const [sp, sq] = [seite(p), seite(q)];
    if (sp <= 0) aussen.push(p);
    if ((sp < 0 && sq > 0) || (sp > 0 && sq < 0)) {
      const t = sp / (sp - sq);
      aussen.push([p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])]);
    }
  });
  return aussen;
}

/**
 * Die Teile des Grundrisses als SVG, für ein Bild mit der Abbildung `bild`
 * (mm -> px) und dem sichtbaren Ausschnitt `sicht` in mm -- bis dorthin
 * reichen die Plattenränder. `aussparungen` in mm und `bereiche` -- je
 * `{name, h, punkte}` --, unter Stütze und Schnitt: die der Lösung, oder im
 * Zeichenfenster die, wie sie gerade gezeichnet sind.
 */
export function grundrissTeile(s, bild, sicht, aussparungen = s.aussparungen,
  bereiche = s.bereiche) {
  const px = (punkte) => punkte.map(bild);
  const teile = [];
  for (const b of bereiche) teile.push(...bereichTeile(b, bild));
  for (const r of s.raender) {
    const aussen = jenseits(sicht, r);
    if (aussen.length >= 3) teile.push(svgEl('path', { d: pfadVon(px(aussen), true), class: 'ds-jenseits' }));
  }
  for (const r of s.raender) {
    const t = [-Math.sin(r.richtung), Math.cos(r.richtung)];
    const weit = Math.hypot(sicht[1][0] - sicht[0][0], sicht[1][1] - sicht[0][1]) * 2;
    teile.push(linie(px([
      [r.punkt[0] - weit * t[0], r.punkt[1] - weit * t[1]],
      [r.punkt[0] + weit * t[0], r.punkt[1] + weit * t[1]],
    ]), 'ds-rand'));
  }
  for (const a of aussparungen) teile.push(...aussparungTeile(px(a)));
  teile.push(svgEl('path', { d: pfadVon(px(s.umriss), true), class: 'ds-stuetze' }));
  if (s.pilz) teile.push(...pilzTeile(s.pilz, px));
  for (const b of [s.leisten, ...s.stufen.map((st) => st.leisten)]) {
    if (b) teile.push(...leistenTeile(b, px));
  }
  for (const l of s.schnitt) {
    teile.push(linie(px(l.punkte), l.zaehlt ? 'ds-schnitt' : 'ds-schnitt-nicht'));
  }
  for (const st of s.stufen) {
    for (const l of st.schnitt) {
      const klasse = `ds-stufe ds-stufe-${st.farbe}${l.zaehlt ? '' : ' ds-stufe-nicht'}`;
      teile.push(linie(px(l.punkte), klasse));
    }
  }
  for (const l of s.weg) {
    teile.push(linie(px(l.punkte), `ds-weg${l.zaehlt ? '' : ' ds-weg-nicht'}`));
  }
  return teile;
}

/**
 * Ein Plattenbereich: getönt -- ineinander liegende dunkler --, oben links
 * in ihm sein Name und seine Dicke.
 */
export function bereichTeile(b, bild) {
  const punkte = b.punkte.map(bild);
  const x = Math.min(...punkte.map((p) => p[0]));
  const y = Math.min(...punkte.map((p) => p[1]));
  const schrift = svgEl('text', {
    x: (x + 5).toFixed(1), y: (y + 13).toFixed(1), class: 'ds-bereich-text',
  });
  schrift.textContent = `${b.name} · h = ${b.h} mm`;
  return [svgEl('path', { d: pfadVon(punkte, true), class: 'ds-bereich' }), schrift];
}

/** Der Stahlpilz: seine Stege, seine gestützte Fläche und der Schnitt um sie. */
function pilzTeile(pilz, px) {
  return [
    svgEl('path', { d: pfadVon(px(pilz.umriss), true), class: 'ds-pilzflaeche' }),
    ...pilz.stege.map((steg) => linie(px(steg), 'ds-steg')),
    ...pilz.schnitt.map((l) => linie(px(l.punkte), l.zaehlt ? 'ds-pilzschnitt' : 'ds-pilzschnitt-nicht')),
  ];
}

/**
 * Eine Durchstanzbewehrung -- an der Stütze oder an der Stufe eines Bereichs:
 * je Leiste eine Linie vom Rand der gestützten Fläche bis zum letzten Anker,
 * die Anker als Punkte, und der äussere Schnitt um sie (Figur 26) -- was
 * nicht zählt, gestrichelt. Eine Leiste, die in (68) nicht zählt (Figur 23a),
 * steht blass, ihre Anker hohl.
 */
function leistenTeile(b, px) {
  const teile = b.aussen.map((l) => linie(px(l.punkte), l.zaehlt ? 'ds-aussen' : 'ds-aussen-nicht'));
  for (const l of b.leisten) {
    const punkte = px([l.wurzel, ...l.anker]);
    const nicht = l.zaehlt ? '' : ' ds-nicht';
    teile.push(linie(punkte, `ds-leiste${nicht}`));
    for (const [x, y] of punkte.slice(1)) {
      teile.push(svgEl('circle', {
        cx: x.toFixed(1), cy: y.toFixed(1), r: 2.6, class: `ds-anker${nicht}`,
      }));
    }
  }
  return teile;
}

/** Eine Aussparung: der Umriss und ein Kreuz zwischen den äussersten Ecken, wie im Plan. */
export function aussparungTeile(punkte, klasse = '') {
  const xs = punkte.map((p) => p[0]);
  const ys = punkte.map((p) => p[1]);
  const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
  return [
    svgEl('path', { d: pfadVon(punkte, true), class: `ds-aussparung ${klasse}` }),
    svgEl('path', {
      d: `M${x0.toFixed(1)} ${y0.toFixed(1)} L${x1.toFixed(1)} ${y1.toFixed(1)} `
        + `M${x0.toFixed(1)} ${y1.toFixed(1)} L${x1.toFixed(1)} ${y0.toFixed(1)}`,
      class: 'ds-aussparung-kreuz',
    }),
  ];
}

/**
 * Was im Bild sein soll, in mm: Stütze, Schnitte, Bewehrung, Pilz,
 * Aussparungen und Bereiche, mit Rand.
 */
export function grundrissUmfang(s) {
  const linien = (schnitt) => schnitt.flatMap((l) => l.punkte);
  const punkte = [...s.umriss, ...linien(s.schnitt), ...s.aussparungen.flat(),
    ...s.bereiche.flatMap((b) => b.punkte), ...s.stufen.flatMap((st) => linien(st.schnitt)),
    ...linien(s.weg),
    ...[s.leisten, ...s.stufen.map((st) => st.leisten)].flatMap((b) => (b ? linien(b.aussen) : [])),
    ...(s.pilz ? linien(s.pilz.schnitt) : [])];
  const xs = punkte.map((p) => p[0]);
  const ys = punkte.map((p) => p[1]);
  const rand = Math.max(s.d_v, 0.08 * Math.max(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys)));
  return [[Math.min(...xs) - rand, Math.min(...ys) - rand], [Math.max(...xs) + rand, Math.max(...ys) + rand]];
}

/** Das Bild für den Reiter «Diagramme»: fest im Massstab, so breit wie die Bilder des Grundbaus. */
function grundrissBild(s) {
  const sicht = grundrissUmfang(s);
  const [[x0, y0], [x1, y1]] = sicht;
  const k0 = (BREITE - 2 * RAND) / (x1 - x0);
  const hoehe = Math.min(HOEHE[1], Math.max(HOEHE[0], (y1 - y0) * k0 + 2 * RAND));
  const k = Math.min(k0, (hoehe - 2 * RAND) / (y1 - y0));
  const links = (BREITE - (x1 - x0) * k) / 2;
  const oben = (hoehe - (y1 - y0) * k) / 2;
  const bild = ([x, y]) => [links + (x - x0) * k, oben + (y1 - y) * k];
  const welt = ([u, v]) => [x0 + (u - links) / k, y1 - (v - oben) / k];
  const svg = svgEl('svg', { viewBox: `0 0 ${BREITE} ${hoehe.toFixed(0)}`, class: 'gb-bild' });
  // Jenseits des Rands grau bis an den Bildrand, nicht nur bis an den Umfang.
  svg.append(...grundrissTeile(s, bild, [welt([0, hoehe]), welt([BREITE, 0])]));
  // Die Achsen unten links: x nach rechts, y nach oben.
  const [ax, ay] = [RAND + 4, hoehe - RAND];
  svg.append(
    linie([[ax, ay], [ax + 34, ay]], 'ds-achse'), linie([[ax, ay], [ax, ay - 34]], 'ds-achse'),
    text(ax + 38, ay + 4, ['x'], { klasse: 'gb-zart' }), text(ax - 3, ay - 38, ['y'], { klasse: 'gb-zart' }),
  );
  return svg;
}

/**
 * Die Karten einer Durchstanzstelle im Reiter «Diagramme»: der Grundriss und,
 * wo es sie braucht, die Durchstanzbewehrung in der Ansicht (ds_ansicht.js).
 * Das Panel darum baut bericht.js.
 */
export function durchstanzKarten(kennung) {
  const s = zustand.loesung?.zeichendaten?.[kennung];
  if (!s) return [karte('Grundriss', [el('p.karte-hinweis', { text: 'Noch nicht gerechnet.' })])];
  const bild = grundrissBild(s);
  return [karte('Grundriss', [el('div.gb-bildhuelle', {}, [bild]), legende(s.legende)],
    { bild, klasse: 'ist-breit' }), ansichtKarte(s.ansicht)].filter(Boolean);
}
