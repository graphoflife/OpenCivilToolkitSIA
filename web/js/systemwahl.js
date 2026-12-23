/**
 * systemwahl.js -- ein Balkensystem des Projekts wählen, aus dem ein anderes
 * Bauteil seine Schnittgrössen nimmt: eine Querschnittsanalyse
 * (qa_aus_system.js), eine Verbindung (vb_aus_system.js). Dazu das kleine
 * Bild eines Systems, in dem sich die Enden der Stäbe wählen lassen.
 */

import { istStab } from './bs_teile.js';
import { svgEl, mitTitel } from './dom.js';
import { t } from './sprache.js';
import { zustand } from './zustand.js';

/** Die Systeme des Projekts zur Wahl, erst die ebenen, dann die räumlichen. */
export function systeme() {
  const art = (liste, benennen) => (zustand.projekt[liste] || [])
    .map((s) => ({ kennung: s.kennung, name: benennen(s.name) }));
  return [...art('balkensysteme', (name) => t('{name} – eben', { name })),
    ...art('balkensysteme3d', (name) => t('{name} – räumlich', { name }))];
}

/** Der Eintrag des Systems, eben oder im Raum -- keiner, wenn es ihn nicht mehr gibt. */
export function systemVon(kennung) {
  return [...(zustand.projekt.balkensysteme || []), ...(zustand.projekt.balkensysteme3d || [])]
    .find((s) => s.kennung === kennung);
}

/** Die Stäbe eines Systems: ihre Kennung und der Name ihres Querschnitts. */
export function staebeVon(system) {
  const namen = new Map(system.querschnitte.map((q) => [q.kennung, q.name]));
  return system.linien.filter(istStab)
    .map((l) => ({ kennung: l.kennung, querschnitt: namen.get(l.querschnitt) || '' }));
}

const BREITE = 420;
const HOEHE = 220;
const RAND = 26;

/** Wohin ein Knoten im Bild kommt, noch ohne Massstab: im Raum schräg von vorn, y nach hinten rechts. */
const flach = (k) => ('y' in k ? [k.x + 0.45 * k.y, k.z + 0.3 * k.y] : [k.x, k.z]);

/**
 * Das Bild des Systems `system`: seine Stäbe mit ihrem Namen und an jedem
 * Ende ein Kreis, voll, wenn es gewählt ist. `gewaehlt(stab, amEnde)` sagt
 * es, ein Klick ruft `umschalten(stab, amEnde)`.
 */
export function endenbild(system, { gewaehlt, umschalten }) {
  const orte = new Map(system.knoten.map((k) => [k.kennung, flach(k)]));
  const staebe = system.linien.filter((l) => istStab(l) && orte.has(l.von) && orte.has(l.bis));
  const punkte = staebe.flatMap((l) => [orte.get(l.von), orte.get(l.bis)]);
  if (!punkte.length) return null;
  const [xs, zs] = [0, 1].map((i) => punkte.map((p) => p[i]));
  const [links, rechts, unten, oben] = [Math.min(...xs), Math.max(...xs), Math.min(...zs), Math.max(...zs)];
  const m = Math.min((BREITE - 2 * RAND) / (rechts - links || 1e-9), (HOEHE - 2 * RAND) / (oben - unten || 1e-9));
  const hoehe = Math.max(70, (oben - unten) * m + 2 * RAND);
  const bx = (BREITE - (rechts - links) * m) / 2;
  const imBild = ([x, z]) => [bx + (x - links) * m, hoehe - (hoehe - (oben - unten) * m) / 2 - (z - unten) * m];
  const bild = svgEl('svg', { viewBox: `0 0 ${BREITE} ${hoehe}`, class: 'endenbild' });
  const kreise = [];
  for (const l of staebe) {
    const [a, b] = [imBild(orte.get(l.von)), imBild(orte.get(l.bis))];
    const laenge = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1;
    const r = [(b[0] - a[0]) / laenge, (b[1] - a[1]) / laenge];
    bild.append(svgEl('line', { class: 'eb-stab', x1: a[0], y1: a[1], x2: b[0], y2: b[1] }));
    bild.append(svgEl('text', {
      class: 'eb-name', x: (a[0] + b[0]) / 2 - r[1] * 11, y: (a[1] + b[1]) / 2 - Math.abs(r[0]) * 7 + 3,
      'text-anchor': 'middle', text: l.kennung,
    }));
    // Neben dem Knoten, auf dem Stab: an einem Knoten treffen sich mehrere Enden.
    const weg = Math.min(15, laenge * 0.3);
    for (const [ende, p, s] of [[false, a, 1], [true, b, -1]]) {
      const kreis = mitTitel(svgEl('circle', {
        class: gewaehlt(l.kennung, ende) ? 'eb-ende ist-gewaehlt' : 'eb-ende',
        cx: p[0] + s * r[0] * weg, cy: p[1] + s * r[1] * weg, r: 6,
      }), ende ? t('{stab} am Ende', { stab: l.kennung }) : t('{stab} am Anfang', { stab: l.kennung }));
      kreis.addEventListener('click', () => umschalten(l.kennung, ende));
      kreise.push(kreis);
    }
  }
  for (const k of orte.values()) {
    const [cx, cy] = imBild(k);
    bild.append(svgEl('circle', { class: 'eb-knoten', cx, cy, r: 2.2 }));
  }
  bild.append(...kreise);
  return bild;
}
