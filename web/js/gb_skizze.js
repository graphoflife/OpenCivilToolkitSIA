/**
 * gb_skizze.js -- die Bausteine der Bilder im Grundbau: Grundbruch, Setzung, Pfahl.
 *
 * Linien, Pfeile, Masse, Winkelbögen, Text mit tiefgestellten Teilen, das
 * Zeichen des Grundwassers und die Schraffur unter dem Gelände -- in px, im
 * Stil der Klassen `gb-…` im Stilblatt («gb» für Grundbau). Bis 2026-10-23
 * standen sie in gb_zeichnung.js; Setzung (sz_zeichnung.js) und Pfahl
 * (pf_zeichnung.js) zeichnen mit denselben.
 */

import { el, svgEl, wegDurch } from './dom.js';
import { span } from './mathe.js';

/** Wie breit die Bilder gezeichnet werden, in px -- die Hülle skaliert sie. */
export const BREITE = 720;

/**
 * Ein Bild über die ganze Breite, `hoehe` px hoch, mit seiner Beschreibung
 * für Vorleser -- dazu `zeichne`, das hineinlegt, was nicht null ist: ein zu
 * kurzer Pfeil ist null, und `append(null)` schriebe «null» ins Bild.
 */
export function bildflaeche(hoehe, beschreibung) {
  const svg = svgEl('svg', {
    viewBox: `0 0 ${BREITE} ${hoehe}`, class: 'gb-bild', role: 'img', 'aria-label': beschreibung,
  });
  return [svg, (...teile) => svg.append(...teile.filter(Boolean))];
}

/**
 * Eine Zahl mit fester Stellenzahl, für die Beschriftung: mit dem
 * Minuszeichen «−» wie die übrigen Bilder, nicht dem Bindestrich (bis
 * 2026-12-18), und ohne Vorzeichen, wo sie auf null rundet.
 */
export const zahl = (x, n) => Number(x).toFixed(n).replace(/^-(?=[0.]*$)/, '').replace('-', '−');

/**
 * Die Legende unter einem Bild: Zeilen aus Zellen, wie der Kern sie schreibt
 * (opencivil/web/anzeige.py) -- Text als Text, Formeln mit KaTeX. Zahlen,
 * Vergleich und Urteil kommen aus dem Kern; hier wird nur gesetzt. Bis
 * 2026-11-10 baute jedes Bild seine Legende selbst, samt Urteil.
 */
export function legende(zeilen) {
  return el('div.gb-legende', {}, zeilen.map((zellen) => el('p', {}, zellen.map(
    (z) => (z.mathe !== undefined ? span(z.mathe) : z.text)))));
}

/** Eine Zeile der Legende, die nur die Oberfläche kennt -- etwa, dass noch nichts gerechnet ist. */
export const textzeile = (text) => [{ text }];

/** Eine Gruppe -- `svgEl` nimmt keine Kinder. Fehlende (null) bleiben weg. */
export function gruppe(klasse, kinder) {
  const g = svgEl('g', { class: klasse });
  g.append(...kinder.filter(Boolean));
  return g;
}

export function linie(punkte, klasse) {
  return svgEl('path', { d: wegDurch(punkte), class: klasse });
}

/** Eine geschlossene Fläche durch `punkte` in px. */
/**
 * Die Bewehrung im Schnitt: je Lage eine Linie, so dick wie ihr Durchmesser
 * und doch sichtbar, oder Punkte für die Stäbe quer zum Bild. `punkt` legt
 * einen Ort ins Bild, `k` ist der Massstab in px je m.
 */
export function staebe(lagen, punkt, k) {
  return lagen.flatMap((lage) => {
    const dicke = Math.max(1.6, lage.phi * k);
    const stab = lage.linie ? linie(lage.linie.map(punkt), 'fu-stab') : null;
    stab?.setAttribute('stroke-width', dicke.toFixed(1));
    return [stab, ...(lage.punkte || []).map(punkt).map(([cx, cy]) => svgEl('circle', {
      cx: cx.toFixed(1), cy: cy.toFixed(1), r: (dicke / 2 + 0.4).toFixed(1), class: 'fu-stabpunkt',
    }))].filter(Boolean);
  });
}

export const vieleck = (punkte, klasse) => svgEl('path', { d: `${wegDurch(punkte)} Z`, class: klasse });

/** Ein Rechteck in px: die Ecke links oben, Breite und Höhe. */
export function rechteck(x, y, breite, hoehe, klasse) {
  return svgEl('rect', {
    x: x.toFixed(1), y: y.toFixed(1), width: breite.toFixed(1), height: hoehe.toFixed(1), class: klasse,
  });
}

/** Ein Rechteck zwischen zwei Ecken in px, in beliebiger Folge. */
export const kasten = ([xa, ya], [xe, ye], klasse) => rechteck(
  Math.min(xa, xe), Math.min(ya, ye), Math.abs(xe - xa), Math.abs(ye - ya), klasse);

/** Ein Pfeil von `von` nach `bis`, die Spitze bei `bis`. */
export function pfeil(von, bis, klasse) {
  const [x1, y1] = von;
  const [x2, y2] = bis;
  const l = Math.hypot(x2 - x1, y2 - y1);
  if (l < 1) return null;
  const ux = (x2 - x1) / l;
  const uy = (y2 - y1) / l;
  const s = Math.min(9, l / 2);
  const spitze = [
    [x2, y2],
    [x2 - ux * s - uy * s * 0.45, y2 - uy * s + ux * s * 0.45],
    [x2 - ux * s + uy * s * 0.45, y2 - uy * s - ux * s * 0.45],
  ];
  return gruppe(klasse, [
    linie([von, [x2 - ux * s * 0.8, y2 - uy * s * 0.8]], 'gb-pfeil-schaft'),
    vieleck(spitze, 'gb-pfeil-spitze'),
  ]);
}

/**
 * Text mit tiefgestellten Teilen: `teile` sind Zeichenketten und `{ unten }`
 * -- «δ», { unten: 'R' }, « = 7.1°». `drehung` dreht ihn um seinen Punkt,
 * in Grad im Gegenuhrzeigersinn -- längs eines geneigten Geländes.
 */
export function text(x, y, teile, { klasse = '', anker = 'start', drehung = 0 } = {}) {
  const t = svgEl('text', {
    x: x.toFixed(1), y: y.toFixed(1), class: `gb-text ${klasse}`, 'text-anchor': anker,
    transform: drehung ? `rotate(${-drehung} ${x.toFixed(1)} ${y.toFixed(1)})` : null,
  });
  let tief = false;
  for (const teil of [].concat(teile)) {
    const unten = typeof teil === 'object';
    const span = svgEl('tspan', {
      dy: unten === tief ? 0 : (unten ? 4 : -4),
      class: unten ? 'gb-index' : '',
    });
    span.textContent = unten ? teil.unten : teil;
    t.append(span);
    tief = unten;
  }
  return t;
}

/**
 * Ein Zeichen des Kerns als Teile für `text`: «φ'_k» wird «φ'», { unten: 'k' }
 * -- was hinter dem ersten Unterstrich steht, ist der Index.
 */
export function zeichenteile(zeichen) {
  const [stamm, index] = zeichen.split(/_(.+)/);
  return index ? [stamm, { unten: index }] : [stamm];
}

/**
 * Wo die Schichten liegen, wie eingegeben: je Schicht Ober- und Unterkante,
 * in m ab ihrem Anfang -- dem Terrain beim Pfahl, der Sohle bei der Setzung.
 * Fürs Bild, auch bevor gerechnet ist. Bis 2026-12-11 stand es zeichengleich
 * in pf_zeichnung.js und sz_zeichnung.js.
 */
export function lagen(schichten) {
  let oben = 0;
  return schichten.map((schicht) => {
    const lage = { schicht, z_o: oben, z_u: oben + Math.max(schicht.d, 0) };
    oben = lage.z_u;
    return lage;
  });
}

/** Ein Winkelbogen um `mitte` von Richtung `a` nach `b` (Winkel in px-Lage, rad). */
export function bogen(mitte, r, a, b, klasse = 'gb-bogen') {
  let d = b - a;
  while (d <= -Math.PI) d += 2 * Math.PI;
  while (d > Math.PI) d -= 2 * Math.PI;
  const [cx, cy] = mitte;
  const p = (w) => [cx + r * Math.cos(w), cy + r * Math.sin(w)].map((v) => v.toFixed(1)).join(' ');
  return svgEl('path', { d: `M${p(a)} A${r} ${r} 0 0 ${d > 0 ? 1 : 0} ${p(a + d)}`, class: klasse });
}

/**
 * Ein Mass: Linie mit Pfeilen an beiden Enden, die Schrift daneben -- auf
 * halber Länge oder beim Teil `bei` von `von` aus, um `drehung` Grad gedreht
 * wie bei `text`, etwa längs eines Hangs.
 */
export function mass(von, bis, teile, { seite = 'rechts', drehung = 0, bei = 0.5 } = {}) {
  const [x1, y1] = von;
  const [x2, y2] = bis;
  const mitte = [(x1 + x2) / 2, (y1 + y2) / 2];
  const ort = [x1 + (x2 - x1) * bei, y1 + (y2 - y1) * bei];
  const senkrecht = Math.abs(x2 - x1) < Math.abs(y2 - y1);
  const lage = senkrecht
    ? { x: ort[0] + (seite === 'rechts' ? 6 : -6), y: ort[1] + 4, anker: seite === 'rechts' ? 'start' : 'end' }
    : { x: ort[0], y: ort[1] - 6, anker: 'middle' };
  return gruppe('gb-mass', [
    pfeil(mitte, von, 'gb-masspfeil'),
    pfeil(mitte, bis, 'gb-masspfeil'),
    text(lage.x, lage.y, teile, { anker: lage.anker, klasse: 'gb-masstext', drehung }),
  ]);
}

/**
 * Das Zeichen des Grundwasserspiegels bei `[x, y]` auf seiner Linie: das
 * Dreieck darüber, zwei Striche darunter, rechts die Beschriftung.
 */
export function wasserzeichen([x, y], beschriftung) {
  return gruppe('', [
    svgEl('path', { d: `M${x - 7} ${y - 9} h14 l-7 9 z`, class: 'gb-wasserzeichen' }),
    linie([[x - 6, y + 4], [x + 6, y + 4]], 'gb-wasser-kurz'),
    linie([[x - 3, y + 8], [x + 3, y + 8]], 'gb-wasser-kurz'),
    text(x + 12, y - 2, [beschriftung], { klasse: 'gb-wassertext' }),
  ]);
}

/**
 * Die Schraffur unter dem Gelände: kurze Striche nach links unten, alle 11 px
 * längs jeder Strecke `[von, bis]` -- Punkte in px.
 */
export function schraffur(strecken) {
  const striche = [];
  for (const [a, e] of strecken) {
    const n = Math.floor(Math.hypot(e[0] - a[0], e[1] - a[1]) / 11);
    for (let i = 1; i < n; i += 1) {
      const [x, y] = [a[0] + (e[0] - a[0]) * i / n, a[1] + (e[1] - a[1]) * i / n];
      striche.push(`M${x.toFixed(1)} ${y.toFixed(1)} l-6 7`);
    }
  }
  return svgEl('path', { d: striche.join(' '), class: 'gb-schraffur' });
}
