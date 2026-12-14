/**
 * pf_verlauf.js -- die Verläufe eines Pfahls über die Tiefe.
 *
 * Je Kombination eine Karte: nebeneinander die Normalkraft N und die
 * Setzung w, und wo eine Last quer wirkt, die Verschiebung y, die
 * Verdrehung θ, das Moment M, die Querkraft V und der Bettungsdruck p --
 * je über der Tiefe ab Terrain, die Tiefe nach unten wie im Bild der
 * Situation. Angeschrieben ist der Wert mit dem grössten Betrag, mit
 * Punkt; was überall null ist, fehlt. Gestrichelt die Grenzen, die sie
 * nicht übersteigen dürfen -- neben Moment und Querkraft der Widerstand des
 * Pfahls, neben dem Bettungsdruck der Erdwiderstand --, so weit sie ins Bild
 * fallen: bis zum Doppelten des grössten Werts.
 *
 * Gerechnet wird nichts: die Werte kommen fertig aus dem Kern
 * (opencivil/web/pfahldaten.py), mit dem Bemessungswert des
 * Verformungsmoduls, wie die Legende sagt -- je Grösse mit Zeichen,
 * Einheit, Stellen und Grenze. Kurve und Farbe zeichnen alle Verläufe
 * gleich (achsen.js).
 */

import {
  achsenkreuz, achsentitel, extrempunkt, groessterBetrag, verlaufsfarbe, verlaufskurve,
} from './achsen.js';
import { karte } from './bausteine.js';
import { el, svgEl, wegDurch } from './dom.js';
import { legende, zahl } from './gb_skizze.js';
import { t } from './sprache.js';

/** So weit, gemessen am grössten Wert, reicht das Bild für die Grenze. */
const GRENZE_IM_BILD = 2;

const BREITE = 168;
const HOEHE = 380;
const RAND = { oben: 12, rechts: 14, unten: 34, links: 40 };

/**
 * Die Stücke der Linie (w über z), die nicht über `oben` hinausgehen -- an
 * dieser Grenze geschnitten, damit nichts über das Bild hinaus zeichnet.
 */
function bisZu(z, w, oben) {
  const stuecke = [];
  let stueck = [];
  for (let k = 0; k < z.length; k += 1) {
    if (k > 0 && (w[k - 1] - oben) * (w[k] - oben) < 0) {
      const anteil = (oben - w[k - 1]) / (w[k] - w[k - 1]);
      stueck.push([oben, z[k - 1] + anteil * (z[k] - z[k - 1])]);
      if (w[k] > oben) {
        stuecke.push(stueck);
        stueck = [];
      }
    }
    if (w[k] <= oben) stueck.push([w[k], z[k]]);
  }
  stuecke.push(stueck);
  return stuecke.filter((s) => s.length > 1);
}

/**
 * Ein Verlauf über die Tiefe: die Fläche zwischen null und der Kurve, der
 * grösste Wert -- und, wo es eine gibt, die Grenze beidseits gestrichelt.
 */
function verlaufsbild(z, g) {
  const { werte, grenze, stellen } = g;
  const titel = achsentitel(g);
  const klasse = verlaufsfarbe(g.feld);
  const i = groessterBetrag(werte);
  const spitze = Math.abs(werte[i]);
  let [von, bis] = [Math.min(0, ...werte), Math.max(0, ...werte)];
  const weit = grenze ? Math.min(Math.max(...grenze), GRENZE_IM_BILD * spitze) : 0;
  [von, bis] = [Math.min(von, -weit), Math.max(bis, weit)];
  const luft = 0.08 * (bis - von || 1);
  const bild = achsenkreuz({
    breite: BREITE, hoehe: HOEHE, rand: RAND,
    attribute: { class: 'pf-verlauf', role: 'img', 'aria-label': titel },
    x: { bereich: [von - (von < 0 ? luft : 0), bis + (bis > 0 ? luft : 0)],
      teilung: { ziel: 3 }, null: true, titel },
    y: { bereich: [z[z.length - 1], z[0]], teilung: { ziel: 8 } },
  });
  const imBild = (zi, w) => [bild.x(w), bild.y(zi)];
  bild.daten.append(...verlaufskurve(z.map((zi, k) => [zi, werte[k]]), imBild, klasse));
  if (grenze) {
    for (const seite of [1, -1]) {
      for (const stueck of bisZu(z, grenze, seite > 0 ? bis : -von)) {
        bild.daten.append(svgEl('path', {
          d: wegDurch(stueck.map(([w, zi]) => imBild(zi, seite * w))),
          class: `pf-d-grenze ${klasse}`,
        }));
      }
    }
  }
  if (spitze > 0) {
    const [x, y] = imBild(z[i], werte[i]);
    const rechts = x < (bild.feld.links + bild.feld.rechts) / 2;
    const schrift = svgEl('text', {
      x: (x + (rechts ? 6 : -6)).toFixed(1), y: Math.max(y - 6, bild.feld.oben + 10).toFixed(1),
      'text-anchor': rechts ? 'start' : 'end', class: 'bs-d-text',
    });
    schrift.textContent = zahl(werte[i], stellen);
    bild.daten.append(extrempunkt([x, y], klasse), schrift);
  }
  return bild.svg;
}

/**
 * Die Karten der Verläufe, je Kombination eine -- `d` ist, was der Kern
 * zum Pfahl zeichnet. Ohne Steifigkeit keine.
 */
export function verlaufKarten(d) {
  return (d?.verlaeufe || []).map((v) => {
    // Die Verläufe nebeneinander sind ein Bild; die Vorschau zeigt den ersten.
    const bild = el('div.pf-verlaeufe', {}, v.groessen
      .filter((g) => g.werte.some((x) => Math.abs(x) > 1e-9))
      .map((g) => verlaufsbild(v.z, g)));
    return karte(t('Verläufe – {name}', { name: v.name }), [bild, legende(d.verlaufslegende || [])],
      { bild, klasse: 'ist-breit' });
  });
}
