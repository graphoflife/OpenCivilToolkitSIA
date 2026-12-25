/**
 * vb_raum.js -- eine Verbindung im Raum: ein Bild, das sich drehen lässt.
 *
 * Der Kern beschreibt die Körper -- Prismen und Stifte, je mit ihrer Rolle,
 * in mm (opencivil/verbindungen/raumbild.py). Hier werden sie zu Flächen und
 * Kanten, parallel projiziert wie das 3D-Balkensystem (cad_raum.js): ziehen
 * dreht, ein Schalter stellt auf eine der festen Ansichten. Eine neue Art
 * einer Verbindung braucht darum hier nichts.
 *
 * Was vorn liegt, entscheidet WebGL je Bildpunkt: Schrauben gehen durch
 * Bleche, nach der Tiefe geordnete Flächen gäben ein falsches Bild. Ein
 * Browser hält nur wenige WebGL-Bilder zugleich, und die Seite baut ihre
 * Karten bei jeder Änderung neu; darum gibt es genau eines, und es zieht in
 * die Karte um, die zu sehen ist. Für die kleine Vorschau, und wo WebGL
 * fehlt, steht dasselbe Bild als SVG, von einer Seite.
 */

import { wahlSchalter, zweiSchalter } from './bausteine.js';
import { ANSICHTEN, ansichtVon, basisAus, gedreht } from './cad_raum.js';
import { el, svgEl } from './dom.js';
import { t } from './sprache.js';

const NAMEN = { '3d': t('Schräg'), oben: t('Von oben'), vorne: t('Von vorn'), seite: t('Von der Seite') };

/** Was verbunden wird, und worauf es steht: das lässt sich durchsichtig zeigen, damit man sieht, was es hält. */
const VERBUNDEN = new Set(['tragend', 'traeger', 'holz', 'lasche', 'beton', 'moertel']);

/** Wie viele Seiten ein runder Stab hat, und wie viele ein dünner wie ein Nagel (Radius in mm). */
const RUND = 24;
const DUENN = { bis: 4, seiten: 8 };
/** Ab diesem Knick zwischen zwei Seiten eines Prismas steht eine Kante; die Ausrundung eines Profils hat keine. */
const KNICK = Math.cos((25 * Math.PI) / 180);
/** Wie weit eine Pfeiltaste dreht, in Bildpunkten Ziehen. */
const TASTE = 30;
/** Die Vorschau, in px. */
const VORSCHAU = { breite: 640, hoehe: 400 };

/** Aus welcher Richtung man blickt und ob durch die Teile hindurch: es bleibt beim Rechnen und beim Wechsel der Verbindung. */
let blick = { azimut: ANSICHTEN[0].azimut, hoehe: ANSICHTEN[0].hoehe };
let durchsichtig = false;

const plus = (a, b) => a.map((x, i) => x + b[i]);
const minus = (a, b) => a.map((x, i) => x - b[i]);
const mal = (a, f) => a.map((x) => x * f);
const punkt = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const kreuz = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const eins = (a) => mal(a, 1 / (Math.hypot(...a) || 1));

/* -- Körper → Flächen und Kanten ------------------------------------------- */

/** Ein Prisma: Grund, Deckel und je Seite ein Viereck. */
function prisma({ rolle, grund, weg }) {
  const deckel = grund.map((p) => plus(p, weg));
  const n = grund.length;
  const seiten = grund.map((p, i) => ({ ecken: [p, grund[(i + 1) % n], deckel[(i + 1) % n], deckel[i]] }));
  const quer = grund.map((p, i) => eins(kreuz(minus(grund[(i + 1) % n], p), weg)));
  const kanten = [];
  grund.forEach((p, i) => {
    kanten.push([p, grund[(i + 1) % n]], [deckel[i], deckel[(i + 1) % n]]);
    if (punkt(quer[i], quer[(i + n - 1) % n]) < KNICK) kanten.push([p, deckel[i]]);
  });
  return { rolle, flaechen: [{ ecken: grund }, { ecken: deckel }, ...seiten], kanten };
}

/** Ein Stift: rund, mit weichem Licht auf dem Mantel, oder mit Ecken. */
function stift({ rolle, von, bis, r, ecken }) {
  const achse = eins(minus(bis, von));
  const u = eins(kreuz(achse, Math.abs(achse[2]) < 0.9 ? [0, 0, 1] : [1, 0, 0]));
  const v = kreuz(achse, u);
  const n = ecken || (r < DUENN.bis ? DUENN.seiten : RUND);
  const strahl = Array.from({ length: n }, (_, i) => {
    const w = (2 * Math.PI * i) / n;
    return plus(mal(u, Math.cos(w)), mal(v, Math.sin(w)));
  });
  const [unten, oben] = [von, bis].map((mitte) => strahl.map((s) => plus(mitte, mal(s, r))));
  const kanten = [];
  const seiten = strahl.map((s, i) => {
    const j = (i + 1) % n;
    kanten.push([unten[i], unten[j]], [oben[i], oben[j]]);
    if (ecken) kanten.push([unten[i], oben[i]]);
    return {
      ecken: [unten[i], unten[j], oben[j], oben[i]],
      normalen: ecken ? null : [s, strahl[j], strahl[j], s],
    };
  });
  return {
    rolle, flaechen: [{ ecken: unten }, { ecken: oben }, ...seiten], kanten,
    // Als SVG nur das vordere Ende: der Schaft steckt fast ganz im Holz oder Blech.
    klein: ecken ? null : (zu) => [{ ecken: punkt(achse, zu) > 0 ? oben : unten }],
  };
}

const zerlegt = (koerper) => koerper.map((k) => (k.grund ? prisma(k) : stift(k)));

/** Die Normale eines ebenen Vielecks, auch eines mit einspringenden Ecken. */
function normale(ecken) {
  let n = [0, 0, 0];
  ecken.forEach((p, i) => { n = plus(n, kreuz(minus(p, ecken[0]), minus(ecken[(i + 1) % ecken.length], ecken[0]))); });
  return eins(n);
}

/** Ein ebenes Vieleck in Dreiecke, je drei Nummern: immer die nächste Ecke weg, über der keine andere liegt. */
function dreiecke(ecken, n) {
  if (ecken.length === 4) return konvex(ecken, n) ? [[0, 1, 2], [0, 2, 3]] : ohren(ecken, n);
  return ecken.length === 3 ? [[0, 1, 2]] : ohren(ecken, n);
}

const drehsinn = (a, b, c, n) => punkt(kreuz(minus(b, a), minus(c, b)), n);
const konvex = (ecken, n) => ecken.every((p, i) => drehsinn(p, ecken[(i + 1) % 4], ecken[(i + 2) % 4], n) >= 0);

function ohren(ecken, n) {
  const rest = ecken.map((_, i) => i);
  const heraus = [];
  const drin = (p, a, b, c) => drehsinn(a, b, p, n) >= 0 && drehsinn(b, c, p, n) >= 0 && drehsinn(c, a, p, n) >= 0;
  while (rest.length > 3) {
    const m = rest.length;
    const ohr = rest.findIndex((_, i) => {
      const [a, b, c] = [rest[(i + m - 1) % m], rest[i], rest[(i + 1) % m]];
      return drehsinn(ecken[a], ecken[b], ecken[c], n) > 0
        && !rest.some((k) => k !== a && k !== b && k !== c && drin(ecken[k], ecken[a], ecken[b], ecken[c]));
    });
    // Ohne Ohr liegen die übrigen Ecken auf einer Geraden: eine davon trägt nichts bei.
    const i = Math.max(ohr, 0);
    heraus.push([rest[(i + m - 1) % m], rest[i], rest[(i + 1) % m]]);
    rest.splice(i, 1);
  }
  return [...heraus, rest];
}

/** Die Kugel um alle Körper: in ihr dreht sich das Bild, ohne den Rand zu berühren. */
function kugel(teile) {
  const alle = teile.flatMap((teil) => teil.flaechen.flatMap((f) => f.ecken));
  const [klein, gross] = [Math.min, Math.max].map((w) => [0, 1, 2].map(
    (i) => alle.reduce((bisher, p) => w(bisher, p[i]), alle[0][i])));
  const mitte = mal(plus(klein, gross), 0.5);
  return { mitte, radius: Math.sqrt(alle.reduce((r, p) => Math.max(r, punkt(minus(p, mitte), minus(p, mitte))), 0)) };
}

/* -- Als SVG, von einer Seite ---------------------------------------------- */

function vorschau(name, teile, { mitte }) {
  const [rechts, oben] = basisAus(ANSICHTEN[0]);
  const zu = kreuz(rechts, oben);
  const flaechen = teile.flatMap(({ rolle, flaechen: alle, klein }) => (klein?.(zu) || alle).map(({ ecken }) => ({
    rolle,
    tiefe: ecken.reduce((s, p) => s + punkt(p, zu), 0) / ecken.length,
    ort: ecken.map((p) => [punkt(minus(p, mitte), rechts), -punkt(minus(p, mitte), oben)]),
  }))).sort((a, b) => a.tiefe - b.tiefe);
  const { breite, hoehe } = VORSCHAU;
  const weit = (i) => Math.max(...flaechen.map((f) => Math.max(...f.ort.map((p) => Math.abs(p[i])))));
  const k = 0.94 * Math.min(breite / 2 / weit(0), hoehe / 2 / weit(1));
  const svg = svgEl('svg', {
    viewBox: `${-breite / 2} ${-hoehe / 2} ${breite} ${hoehe}`, role: 'img',
    'aria-label': t('3D-Ansicht der Verbindung {name}', { name }),
  });
  svg.append(...flaechen.map(({ rolle, ort }) => svgEl('polygon', {
    points: ort.map((p) => p.map((x) => (x * k).toFixed(1)).join()).join(' '), class: `vb-${rolle}`,
  })));
  return svg;
}

/* -- WebGL ----------------------------------------------------------------- */

const ECKE = `
attribute vec3 ort, normale, farbe;
uniform vec3 mitte, rechts, oben, zu;
uniform vec3 mass;
varying vec3 f, n;
void main() {
  vec3 p = ort - mitte;
  gl_Position = vec4(dot(p, rechts) * mass.x, dot(p, oben) * mass.y, -dot(p, zu) * mass.z, 1.0);
  n = vec3(dot(normale, rechts), dot(normale, oben), dot(normale, zu));
  f = farbe;
}`;

/** Das Licht kommt von links oben hinter dem Betrachter; eine Kante (ohne Normale) hat ihre Farbe. */
const PUNKT = `
precision mediump float;
varying vec3 f, n;
uniform float deckung;
void main() {
  float hell = 1.0;
  if (dot(n, n) > 0.01) {
    vec3 m = normalize(n);
    if (m.z < 0.0) m = -m;
    hell = 0.58 + 0.46 * max(dot(m, vec3(-0.38, 0.58, 0.72)), 0.0);
  }
  gl_FragColor = vec4(min(f * hell, 1.0), deckung);
}`;

/** Das eine WebGL-Bild der Seite, mit den Körpern, die es gerade zeigt. */
let geraet = null;

function geraetHolen() {
  if (geraet) return geraet;
  const canvas = el('canvas', { tabindex: 0 });
  const gl = canvas.getContext('webgl', { alpha: false, antialias: true });
  if (!gl) return null;
  geraet = { canvas, gl, inhalt: null };
  programmBauen(geraet);
  canvas.addEventListener('webglcontextlost', (ev) => ev.preventDefault());
  canvas.addEventListener('webglcontextrestored', () => { programmBauen(geraet); laden(); zeichnen(); });
  bedienen(canvas);
  new ResizeObserver(zeichnen).observe(canvas);
  // Hell oder dunkel: die Farben stehen im Stil.
  new MutationObserver(() => { laden(); zeichnen(); })
    .observe(document.documentElement, { attributes: true, attributeFilter: ['data-darstellung'] });
  return geraet;
}

function programmBauen(g) {
  const { gl } = g;
  const programm = gl.createProgram();
  for (const [art, quelle] of [[gl.VERTEX_SHADER, ECKE], [gl.FRAGMENT_SHADER, PUNKT]]) {
    const s = gl.createShader(art);
    gl.shaderSource(s, quelle);
    gl.compileShader(s);
    gl.attachShader(programm, s);
  }
  gl.linkProgram(programm);
  gl.useProgram(programm);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  ['ort', 'normale', 'farbe'].forEach((name, i) => {
    const wo = gl.getAttribLocation(programm, name);
    gl.enableVertexAttribArray(wo);
    gl.vertexAttribPointer(wo, 3, gl.FLOAT, false, 36, 12 * i);
  });
  gl.enable(gl.DEPTH_TEST);
  gl.depthFunc(gl.LEQUAL);
  gl.enable(gl.POLYGON_OFFSET_FILL);
  gl.polygonOffset(1, 1);
  gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
  g.setzen = (name, ...werte) => gl[`uniform${werte.length}f`](gl.getUniformLocation(programm, name), ...werte);
}

/** Eine Farbe des Stils als drei Zahlen, gleich wie der Browser sie schreibt. */
function farbwert(farbe) {
  const c = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  c.fillStyle = farbe;
  c.fillRect(0, 0, 1, 1);
  return [...c.getImageData(0, 0, 1, 1).data.slice(0, 3)].map((x) => x / 255);
}

/** Fläche und Kante jeder Rolle, wie sie im ebenen Bild stehen. */
function farbenLesen(huelle, rollen) {
  const probe = svgEl('svg', { width: 0, height: 0 });
  huelle.append(probe);
  const farben = Object.fromEntries([...rollen].map((rolle) => {
    const teil = svgEl('path', { class: `vb-${rolle}` });
    probe.append(teil);
    const { fill, stroke } = getComputedStyle(teil);
    return [rolle, { flaeche: farbwert(fill), kante: farbwert(stroke === 'none' ? fill : stroke) }];
  }));
  probe.remove();
  return farben;
}

/** Legt die Körper in den Speicher der Grafik: erst was deckt, dann was durchsichtig ist. */
function laden() {
  const { gl, canvas, inhalt } = geraet;
  if (!inhalt || !canvas.isConnected) return;
  const farben = farbenLesen(canvas.parentElement, new Set(inhalt.teile.map((x) => x.rolle)));
  const zahlen = [];
  const lagen = [];
  const klar = (teil) => durchsichtig && VERBUNDEN.has(teil.rolle);
  for (const gruppe of [inhalt.teile.filter((x) => !klar(x)), inhalt.teile.filter(klar)]) {
    const anfang = zahlen.length / 9;
    for (const { rolle, flaechen } of gruppe) {
      const { flaeche: farbe } = farben[rolle];
      for (const { ecken, normalen } of flaechen) {
        const n = normale(ecken);
        for (const i of dreiecke(ecken, n).flat()) zahlen.push(...ecken[i], ...(normalen?.[i] || n), ...farbe);
      }
    }
    const mitte = zahlen.length / 9;
    for (const { rolle, kanten } of gruppe) {
      for (const p of kanten.flat()) zahlen.push(...p, 0, 0, 0, ...farben[rolle].kante);
    }
    lagen.push({ flaechen: [anfang, mitte - anfang], kanten: [mitte, zahlen.length / 9 - mitte] });
  }
  inhalt.lagen = lagen;
  inhalt.grund = farbwert(getComputedStyle(canvas).backgroundColor);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(zahlen), gl.STATIC_DRAW);
}

function zeichnen() {
  const { gl, canvas, inhalt, setzen } = geraet;
  if (!inhalt?.lagen || !canvas.clientWidth) return;
  const [breite, hoehe] = [canvas.clientWidth, canvas.clientHeight];
  const fein = window.devicePixelRatio || 1;
  const [w, h] = [Math.round(breite * fein), Math.round(hoehe * fein)];
  if (canvas.width !== w || canvas.height !== h) Object.assign(canvas, { width: w, height: h });
  gl.viewport(0, 0, w, h);
  gl.clearColor(...inhalt.grund, 1);
  gl.depthMask(true);
  gl.disable(gl.BLEND);
  gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  const { mitte, radius } = inhalt.kugel;
  const [rechts, oben] = basisAus(blick);
  const k = Math.min(breite, hoehe) / radius;
  setzen('mitte', ...mitte);
  setzen('rechts', ...rechts);
  setzen('oben', ...oben);
  setzen('zu', ...kreuz(rechts, oben));
  setzen('mass', k / breite, k / hoehe, 0.99 / radius);
  const [deckend, klar] = inhalt.lagen;
  setzen('deckung', 1);
  gl.drawArrays(gl.TRIANGLES, ...deckend.flaechen);
  gl.drawArrays(gl.LINES, ...deckend.kanten);
  gl.enable(gl.BLEND);
  gl.depthMask(false);
  setzen('deckung', 0.16);
  gl.drawArrays(gl.TRIANGLES, ...klar.flaechen);
  setzen('deckung', 0.7);
  gl.drawArrays(gl.LINES, ...klar.kanten);
}

/* -- Bedienen -------------------------------------------------------------- */

function drehen(dx, dy) {
  blick = gedreht(blick, dx, dy);
  geraet.inhalt.leiste();
  zeichnen();
}

function bedienen(canvas) {
  let zuletzt = null;
  canvas.addEventListener('pointerdown', (ev) => {
    canvas.setPointerCapture(ev.pointerId);
    zuletzt = [ev.clientX, ev.clientY];
  });
  canvas.addEventListener('pointermove', (ev) => {
    if (!zuletzt) return;
    drehen(ev.clientX - zuletzt[0], ev.clientY - zuletzt[1]);
    zuletzt = [ev.clientX, ev.clientY];
  });
  for (const ende of ['pointerup', 'pointercancel']) canvas.addEventListener(ende, () => { zuletzt = null; });
  const tasten = { ArrowLeft: [-TASTE, 0], ArrowRight: [TASTE, 0], ArrowUp: [0, -TASTE], ArrowDown: [0, TASTE] };
  canvas.addEventListener('keydown', (ev) => {
    if (!tasten[ev.key]) return;
    ev.preventDefault();
    drehen(...tasten[ev.key]);
  });
}

/** Die zwei Schalter über dem Bild; neu gebaut, wenn sich ihre Stellung ändert. */
function leisteBauen() {
  const knoten = el('div.vb-raum-leiste');
  let gezeigt = null;
  const zeigen = () => {
    const jetzt = ansichtVon(blick);
    if (gezeigt === `${jetzt} ${durchsichtig}`) return;
    gezeigt = `${jetzt} ${durchsichtig}`;
    knoten.replaceChildren(wahlSchalter({
      werte: ANSICHTEN.map((a) => ({ wert: a.name, beschriftung: NAMEN[a.name] })), gewaehlt: jetzt,
      titel: t('Aus welcher Richtung man blickt'),
      setzen: (name) => {
        const { azimut, hoehe } = ANSICHTEN.find((a) => a.name === name);
        blick = { azimut, hoehe };
        zeigen();
        zeichnen();
      },
    }), zweiSchalter({
      stellungen: [[false, t('Deckend')], [true, t('Durchsichtig')]], gewaehlt: durchsichtig,
      titel: t('Durch die verbundenen Teile hindurch sehen'),
      setzen: (wert) => {
        durchsichtig = wert;
        zeigen();
        laden();
        zeichnen();
      },
    }), el('span.vb-raum-hinweis', { text: t('Im Bild ziehen dreht, auch mit den Pfeiltasten.') }));
  };
  zeigen();
  return [knoten, zeigen];
}

/** Das drehbare Bild einer Verbindung. Gezeichnet wird es erst, wenn seine Karte zu sehen ist. */
export function raumansicht(name, koerper) {
  const teile = zerlegt(koerper);
  const rund = kugel(teile);
  const svg = vorschau(name, teile, rund);
  const bild = el('div.vb-raum-bild', {}, [svg]);
  const huelle = el('div.vb-raum', {}, [bild]);
  requestAnimationFrame(() => {
    if (!bild.isConnected) return;
    const g = geraetHolen();
    if (!g) {
      huelle.append(el('p.karte-hinweis', { text: t('Dieser Browser kann das Bild nicht drehen: ihm fehlt WebGL.') }));
      return;
    }
    const [leiste, leisteZeigen] = leisteBauen();
    huelle.prepend(leiste);
    g.canvas.setAttribute('aria-label', svg.getAttribute('aria-label'));
    svg.replaceWith(g.canvas);
    g.inhalt = { teile, kugel: rund, leiste: leisteZeigen };
    laden();
    zeichnen();
  });
  return huelle;
}
