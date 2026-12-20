/**
 * cad_ansicht.js -- Massstab, Ausschnitt und Raster eines Zeichenfensters.
 *
 * Allgemein: kennt weder Beton noch Querschnitt, nur eine Ebene mit zwei
 * Achsen, die erste nach rechts, die zweite nach oben. Welche Namen sie
 * tragen und in welcher Einheit gezeichnet wird, sagt die App (der
 * Querschnitt «y» und «z» in mm, das Balkensystem «x» und «z» in m).
 *
 * Gerechnet wird im Bild in Pixeln: die viewBox des SVG ist so gross wie das
 * Bild selbst, und alles Umrechnen geschieht hier. So bleiben Striche und
 * Schrift beim Zoomen gleich dick.
 *
 * IM RAUM:
 * Eine Zeichnung mit drei Achsen sieht man parallel projiziert, von einer
 * Richtung, die sich drehen lässt (cad_raum.js). Die Ansicht trägt dann ihre
 * `basis`: die Richtungen in der Zeichnung, die im Bild nach rechts und
 * nach oben zeigen. In der Ebene fehlt sie -- es gilt die erste Achse nach
 * rechts, die zweite nach oben. Ein Punkt im Bild ist im Raum eine Gerade;
 * wo der Zeiger hinzeigt, sagt erst die Arbeitsebene (`ebene`): die Achse,
 * die auf ihr senkrecht steht, und ihre Lage auf dieser Achse. Weil die
 * Projektion parallel ist, bleibt eine Gerade im Bild eine Gerade, und eine
 * Stelle auf einer Strecke liegt im Bild beim selben Anteil wie in der
 * Zeichnung -- darum trifft und fängt das Fenster im Bild.
 */

import { skalar } from './cad_modell.js';
import { el, svgEl, wegDurch } from './dom.js';

/**
 * Eine leere Ansicht: noch nie gemessen, noch nie eingepasst. `grenzen`:
 * kleinster und grösster Massstab, in Bildpunkten je Einheit der Zeichnung.
 */
export function ansichtNeu(grenzen = [1e-3, 80]) {
  return { massstab: null, ursprung: [0, 0], breite: 0, hoehe: 0, grenzen, basis: null, ebene: null };
}

/** Die Richtungen nach rechts und nach oben, wo die Ansicht keine eigenen hat: die Ebene. */
const EBEN = [[1, 0], [0, 1]];

/**
 * Ein Punkt oder eine Richtung der Zeichnung in der Ebene des Bilds: wie
 * weit nach rechts und nach oben, in Einheiten der Zeichnung.
 */
export function inBildebene(v, p) {
  const [rechts, oben] = v.basis || EBEN;
  return [skalar(p, rechts), skalar(p, oben)];
}

/** Welt -> Bild (px). */
export function nachBild(v, p) {
  const [a, b] = inBildebene(v, p);
  return [v.ursprung[0] + v.massstab * a, v.ursprung[1] - v.massstab * b];
}

/**
 * Bild (px) -> Welt: in der Ebene der Punkt selbst, im Raum der Punkt auf
 * der Arbeitsebene, den man dort sieht. Sieht man sie genau von der Seite,
 * trifft die Gerade sie nicht -- dann der Punkt senkrecht auf sie.
 */
export function nachWelt(v, [x, h]) {
  const a = (x - v.ursprung[0]) / v.massstab;
  const b = (v.ursprung[1] - h) / v.massstab;
  if (!v.basis) return [a, b];
  const [rechts, oben] = v.basis;
  const p = rechts.map((r, i) => a * r + b * oben[i]);
  if (!v.ebene) return p;
  const { achse, lage } = v.ebene;
  const blick = blickrichtung(v);
  if (Math.abs(blick[achse]) < 1e-9) {
    p[achse] = lage;
    return p;
  }
  const t = (lage - p[achse]) / blick[achse];
  return p.map((w, i) => w + t * blick[i]);
}

/** Die Richtung, aus der man in den Raum blickt -- senkrecht auf das Bild, zum Betrachter. */
export function blickrichtung(v) {
  const [[a1, a2, a3], [b1, b2, b3]] = v.basis;
  return [a2 * b3 - a3 * b2, a3 * b1 - a1 * b3, a1 * b2 - a2 * b1];
}

/** Eine Richtung der Zeichnung im Bild, in px je Einheit -- y nach unten. */
export function richtungImBild(v, r) {
  const [a, b] = inBildebene(v, r);
  return [v.massstab * a, -v.massstab * b];
}

/** Zoomt um `faktor` und hält dabei den Weltpunkt unter `bild` fest. */
export function zoomen(v, faktor, bild) {
  const neu = Math.min(v.grenzen[1], Math.max(v.grenzen[0], v.massstab * faktor));
  const f = neu / v.massstab;
  v.ursprung = [bild[0] - (bild[0] - v.ursprung[0]) * f, bild[1] - (bild[1] - v.ursprung[1]) * f];
  v.massstab = neu;
}

/**
 * Die kleinsten und grössten Koordinaten der Punkte, `[[kleinste...],
 * [grösste...]]` -- ohne Punkte `vorgabe`. Bis 2026-12-11 in cad_app.js.
 */
export function umrissVon(punkte, vorgabe) {
  if (!punkte.length) return vorgabe;
  const spalten = punkte[0].map((_, i) => punkte.map((p) => p[i]));
  return [spalten.map((s) => Math.min(...s)), spalten.map((s) => Math.max(...s))];
}

/**
 * Der Umriss `[[kleinste...], [grösste...]]` der Zeichnung, wie er im Bild
 * liegt: das Rechteck um die Bilder seiner Ecken, in Einheiten der
 * Zeichnung -- nach rechts und nach oben.
 */
function imBildUmriss(v, [klein, gross]) {
  const ecken = klein.reduce((liste, _, i) => liste.flatMap((e) => [[...e, klein[i]], [...e, gross[i]]]), [[]]);
  return umrissVon(ecken.map((p) => inBildebene(v, p)));
}

/**
 * Massstab und Ursprung, die den Umriss `[[x0, y0], [x1, y1]]` -- x nach
 * rechts, y nach oben -- mittig ins Bild `breite` × `hoehe` legen, ringsum
 * `rand` Bildpunkte frei: eine Zahl oder `{oben, rechts, unten, links}`.
 * Eine Richtung ohne Ausdehnung begrenzt den Massstab nicht; ein einzelner
 * Punkt zeigt eine Einheit ringsum. `grenzen`: kleinster und grösster
 * Massstab. Mit `nachInhalt` ist `hoehe` das Höchste, und das Bild wird so
 * hoch, wie der Umriss es braucht: `hoehe` in der Antwort. Die Antwort ist
 * eine Ansicht in der Ebene, für `nachBild` und `pfad`.
 *
 * Bis 2026-12-11 rechnete jedes Bild das selbst, sechsmal, jedes mit
 * eigenem Kleinstmass.
 */
export function einpassung(umriss, breite, hoehe, { rand = 0, grenzen = [0, Infinity], nachInhalt = false } = {}) {
  const r = typeof rand === 'number' ? { oben: rand, rechts: rand, unten: rand, links: rand } : rand;
  const punkt = umriss[0].every((w, i) => w === umriss[1][i]);
  const [[x0, y0], [x1, y1]] = punkt ? [umriss[0].map((w) => w - 0.5), umriss[1].map((w) => w + 0.5)] : umriss;
  const platz = [breite - r.links - r.rechts, hoehe - r.oben - r.unten];
  const passend = [x1 - x0, y1 - y0].flatMap((weit, i) => (weit > 0 ? [platz[i] / weit] : []));
  const massstab = Math.min(grenzen[1], Math.max(grenzen[0], Math.min(...passend)));
  const innen = nachInhalt ? massstab * (y1 - y0) : platz[1];
  return {
    massstab,
    ursprung: [r.links + platz[0] / 2 - massstab * (x0 + x1) / 2, r.oben + innen / 2 + massstab * (y0 + y1) / 2],
    hoehe: nachInhalt ? Math.round(r.oben + r.unten + innen) : hoehe,
  };
}

/**
 * Passt den Umriss `[[kleinste...], [grösste...]]` ins Bild der Ansicht --
 * mit Rand für Masslinien, in den Grenzen ihres Massstabs. Jede Richtung
 * zählt mindestens eine Einheit, ein einzelner Knoten etwa, und auch im
 * kleinsten Fenster bleiben 40 Bildpunkte Platz. Bis 2026-11-27 hielt es
 * dazu einen Streifen frei, wo das schwebende Fenster stand; die
 * Seitenleiste steht neben dem Bild.
 */
export function einpassen(v, umriss, { rand = 46 } = {}) {
  if (!v.breite || !v.hoehe) return;
  const [klein, gross] = imBildUmriss(v, umriss);
  const zu = klein.map((k, i) => Math.max(0, 1 - (gross[i] - k)) / 2);
  const platz = (laenge) => Math.max(laenge, 2 * rand + 40);
  const { massstab, ursprung } = einpassung([klein.map((k, i) => k - zu[i]), gross.map((g, i) => g + zu[i])],
    platz(v.breite), platz(v.hoehe), { rand, grenzen: v.grenzen });
  Object.assign(v, { massstab, ursprung });
}

/**
 * Ein Bild fest im Massstab, für eine Karte: `bild.breite` px breit und so
 * hoch, wie `umriss` es verlangt, zwischen `bild.hoehe[0]` und
 * `bild.hoehe[1]`, mit `rand` px ringsum. Gibt die Ansicht und das leere SVG
 * mit der Klasse `gb-bild` und `klasse`.
 */
export function festesBild(umriss, bild, klasse, rand = bild.rand) {
  const [[x0, y0], [x1, y1]] = umriss;
  const breit = Math.max(x1 - x0, 1);
  const hoch = Math.max(y1 - y0, 1);
  const hoehe = Math.min(bild.hoehe[1], Math.max(bild.hoehe[0],
    (hoch / breit) * (bild.breite - 2 * rand) + 2 * rand));
  const v = ansichtNeu([1e-3, 1e5]);
  Object.assign(v, { breite: bild.breite, hoehe });
  einpassen(v, umriss, { rand });
  return { v, svg: svgEl('svg', { viewBox: `0 0 ${bild.breite} ${hoehe.toFixed(0)}`, class: `gb-bild ${klasse}` }) };
}

/** Ein Eintrag der Legende unter einem Bild: `inhalt` im Kleinen, `hoehe` px hoch, und sein Wort. */
export function legendeneintrag(inhalt, wort, hoehe = 14) {
  const svg = svgEl('svg', { viewBox: `0 0 26 ${hoehe}`, width: 26, height: hoehe, 'aria-hidden': 'true' });
  svg.append(inhalt);
  return el('span.dk-legende-eintrag', {}, [svg, wort]);
}

/** Ein Pfad durch Weltpunkte, als SVG-Anweisung. */
export function pfad(v, punkte, zu = true) {
  return wegDurch(punkte.map((p) => nachBild(v, p))) + (zu && punkte.length > 2 ? ' Z' : '');
}

export function text(x, y, inhalt, klasse, anker = 'middle') {
  return svgEl('text', { x: x.toFixed(1), y: y.toFixed(1), 'text-anchor': anker, class: klasse, text: inhalt });
}

/**
 * Wie weit zwei Rasterlinien auseinander stehen: das Raster mal 1, 2, 5,
 * 10, … -- so weit, dass sie im Bild nicht verschwimmen. `jeEinheit`: wie
 * viele Bildpunkte eine Einheit der Zeichnung dort lang ist.
 */
export function rasterschritt(raster, jeEinheit) {
  let schritt = raster;
  for (let i = 1; schritt * jeEinheit < 14 && i < 30; i += 1) {
    schritt = raster * [1, 2, 5][i % 3] * 10 ** Math.floor(i / 3);
  }
  return schritt;
}

/** Raster und Achsen, über das ganze Bild. */
export function rasterZeichnen(v, raster, [achse1, achse2]) {
  const g = svgEl('g', { class: 'cad-raster' });
  const schritt = rasterschritt(raster, v.massstab);
  const [a0, b1] = nachWelt(v, [0, 0]);
  const [a1, b0] = nachWelt(v, [v.breite, v.hoehe]);
  const fuenf = schritt * 5;
  const grobe = (w) => Math.abs(w / fuenf - Math.round(w / fuenf)) < 1e-6;
  let fein = '';
  let grob = '';
  for (let a = Math.ceil(a0 / schritt) * schritt; a <= a1; a += schritt) {
    const d = `M${nachBild(v, [a, 0])[0].toFixed(1)} 0 V${v.hoehe}`;
    if (grobe(a)) grob += d; else fein += d;
  }
  for (let b = Math.ceil(b0 / schritt) * schritt; b <= b1; b += schritt) {
    const d = `M0 ${nachBild(v, [0, b])[1].toFixed(1)} H${v.breite}`;
    if (grobe(b)) grob += d; else fein += d;
  }
  const [nx, nh] = nachBild(v, [0, 0]);
  g.append(
    svgEl('path', { d: fein, class: 'cad-raster-fein' }),
    svgEl('path', { d: grob, class: 'cad-raster-grob' }),
    svgEl('path', { d: `M0 ${nh} H${v.breite} M${nx} 0 V${v.hoehe}`, class: 'cad-achse' }),
    text(v.breite - 6, nh - 5, achse1, 'cad-achstext', 'end'),
    text(nx + 6, 12, achse2, 'cad-achstext', 'start'),
  );
  return g;
}

/** Eine Zahl, wie sie im Fenster steht: höchstens `stellen` Nachkommastellen. */
export function zahlText(wert, stellen = 1) {
  return String(Number(Number(wert).toFixed(stellen)));
}
