/**
 * bo_bild.js -- eine Böschung im Schnitt, gezeichnet.
 *
 * Was eine Böschung im Bild zeigt, im Zeichenfenster wie auf ihrer Karte im
 * Reiter «Diagramme»: je Schicht ihre Fläche, getönt in einer eigenen Farbe,
 * darüber die Linie ihrer Oberkante mit ihrem Namen, der
 * Grundwasserspiegel blau gestrichelt mit seinem Zeichen und je Gleitkreis
 * sein Mittelpunkt. Beide Bilder rufen dieselbe Funktion, jedes mit seiner
 * Ansicht `v` (cad_ansicht.js).
 *
 * DIE GLEITKREISE: schneidet einer einen Gleitkörper, zeigt der Kern
 * (`kreise`, boeschungsdaten.py) seine Gleitfläche als Bogen, die Grenzen
 * der Lamellen und F -- grün, wo der Nachweis erfüllt ist, rot, wo nicht.
 * Ohne Gleitkörper und solange er gewählt ist, steht der ganze Kreis
 * gestrichelt da: so sieht man, wo er liegt.
 *
 * DIE FLÄCHEN kommen vom Kern (`flaechen`, boeschungsdaten.py): wie weit
 * eine Schicht hinunter reicht -- bis zur nächsten Linie, die unterste bis
 * unter den tiefsten Punkt --, weiss nur er. Solange sie zu einer früheren
 * Zeichnung gehören, stehen sie blass; lassen sich die Linien nicht lesen,
 * fehlen sie, und die Linien stehen allein.
 *
 * Gerechnet wird hier nichts: nur Lagen fürs Auge -- wo ein Name steht, wo
 * das Zeichen des Wassers.
 */

import {
  ansichtNeu, einpassen, nachBild, pfad, text, zahlText,
} from './cad_ansicht.js';
import { mitTitel, umrissVon } from './cad_app.js';
import { el, svgEl } from './dom.js';
import { wasserzeichen } from './gb_skizze.js';

/** Wie viele Farben die Schichten haben -- die siebte nimmt wieder die erste. */
const FARBEN = 6;

/** Die Orte einer Linie, in m -- null, wenn einer ihrer Knoten fehlt. */
function ortVon(lagen, knoten) {
  const punkte = knoten.map((k) => lagen.get(k));
  return punkte.some((p) => !p) || punkte.length < 2 ? null : punkte;
}

/** Die Mitte der längsten Strecke einer Linie, im Bild -- dort steht ihr Name. */
function mitteImBild(v, punkte) {
  const bild = punkte.map((p) => nachBild(v, p));
  let best = [bild[0], bild[0]];
  for (let i = 1; i < bild.length; i += 1) {
    const [a, b] = [bild[i - 1], bild[i]];
    if (Math.hypot(b[0] - a[0], b[1] - a[1]) > Math.hypot(best[1][0] - best[0][0], best[1][1] - best[0][1])) {
      best = [a, b];
    }
  }
  return [(best[0][0] + best[1][0]) / 2, (best[0][1] + best[1][1]) / 2];
}

/** Wie es um einen Gleitkreis des Kerns steht: erfüllt, nicht erfüllt -- oder ohne Einwirkung. */
const urteilVon = (k) => {
  if (k.F === null) return 'ohne';
  return k.erfuellt ? 'erfuellt' : 'verfehlt';
};

/**
 * Was der Kern zu einem Gleitkreis mit Gleitkörper sagt, in einem Satz --
 * im Fenster wie im Titel seines Bogens.
 */
export function kreisText(k) {
  if (k.F === null) return 'Nichts treibt den Gleitkörper: Keine Einwirkung → kein Nachweis.';
  return `F = ${zahlText(k.F, 2)} mit den Bemessungswerten der Festigkeit, Erfüllungsgrad `
    + `F / γ_R = ${zahlText(k.grad, 2)} – ${k.erfuellt ? 'erfüllt' : 'nicht erfüllt'}.`;
}

/**
 * Die Gleitkreise: je einer sein Mittelpunkt mit Namen, mit Gleitkörper die
 * Gleitfläche, die Grenzen der Lamellen und die Radien zu ihren Enden, und
 * F neben dem Namen; ohne ihn, oder gewählt, der ganze Kreis gestrichelt.
 */
function kreisbild(v, modell, lagen, {
  kreise, fehler, texte, alt, gewaehlt,
}) {
  const g = svgEl('g', { class: 'bo-kreise' });
  for (const kreis of modell.gleitkreise || []) {
    const m = lagen.get(kreis.knoten);
    if (!m) continue;
    const k = kreise.find((x) => x.name === kreis.kennung);
    const [x, y] = nachBild(v, m);
    const urteil = fehler(kreis.kennung) ? 'fehler' : (k && urteilVon(k)) || 'offen';
    const teil = svgEl('g', { class: `bo-kreis ist-${urteil}${k && alt ? ' ist-alt' : ''}` });
    const titel = [`Gleitkreis ${kreis.kennung}, r = ${zahlText(kreis.r, 2)} m`, ...(k ? [kreisText(k)] : []),
      ...texte(kreis.kennung)];
    if (!k || gewaehlt(kreis.kennung)) {
      teil.append(mitTitel(svgEl('circle', {
        cx: x.toFixed(1), cy: y.toFixed(1), r: (kreis.r * v.massstab).toFixed(1), class: 'bo-kreisumriss',
      }), titel));
    }
    if (k) {
      for (const [xs, unten, oben] of k.lamellen) {
        teil.append(svgEl('path', { d: pfad(v, [[xs, unten], [xs, oben]], false), class: 'bo-lamelle' }));
      }
      const radien = [k.bogen[0], m, k.bogen[k.bogen.length - 1]];
      teil.append(svgEl('path', { d: pfad(v, radien, false), class: 'bo-radius' }));
      teil.append(mitTitel(svgEl('path', { d: pfad(v, k.bogen, false), class: 'bo-gleitflaeche' }), titel));
    }
    teil.append(svgEl('path', { d: `M${x - 5} ${y}h10M${x} ${y - 5}v10`, class: 'bo-mitte' }));
    const f = k && (k.F === null ? 'keine Einwirkung' : `F = ${zahlText(k.F, 2)}`);
    teil.append(text(x + 7, y - 7, f ? `${kreis.kennung} · ${f}` : kreis.kennung, 'bo-kreisname', 'start'));
    g.append(teil);
  }
  return g;
}

/**
 * Die Böschung `modell` (der Eintrag) in der Ansicht `v`: die Flächen des
 * Kerns, die Linien der Schichten, der Grundwasserspiegel, die Gleitkreise
 * und die Namen. `fehler(kennung)` und `texte(kennung)` sind die Meldungen
 * des Kerns (meldungenJe, cad_app.js) -- rot, was er beanstandet;
 * `boden(schicht)` sagt in Worten, was ihr Boden ist; `kreise` sind die
 * Gleitkörper des Kerns; `alt`, ob Flächen und Gleitkörper zu einer
 * früheren Zeichnung gehören; `gewaehlt(kennung)`, ob ein Kreis gewählt ist.
 */
export function boeschung(v, modell, {
  fehler = () => false, texte = () => [], flaechen = [], kreise = [], alt = false, boden = () => '',
  gewaehlt = () => false,
} = {}) {
  const g = svgEl('g', { class: 'bo-modell' });
  const lagen = new Map((modell.knoten || []).map((k) => [k.kennung, [k.x, k.y]]));
  const farbe = new Map((modell.schichten || []).map((s, i) => [s.kennung, i % FARBEN]));
  const klasse = (grund, kennung) => (fehler(kennung) ? `${grund} ist-fehler` : grund);
  const flaechenGruppe = svgEl('g', { class: alt ? 'bo-flaechen ist-alt' : 'bo-flaechen' });
  for (const f of flaechen) {
    flaechenGruppe.append(svgEl('path', {
      d: pfad(v, f.ecken), class: `bo-schicht ist-farbe-${farbe.get(f.schicht) ?? 0}`,
    }));
  }
  const linien = svgEl('g');
  const namen = svgEl('g', { class: 'dk-namen' });
  for (const s of modell.schichten || []) {
    const punkte = ortVon(lagen, s.knoten);
    if (!punkte) continue;
    linien.append(mitTitel(svgEl('path', { d: pfad(v, punkte, false), class: klasse('bo-linie', s.kennung) }),
      [`Schicht ${s.kennung}: ${boden(s)}`, ...texte(s.kennung)]));
    const [x, y] = mitteImBild(v, punkte);
    namen.append(text(x, y + 14, s.kennung, 'dk-name ist-klein'));
  }
  const wasser = svgEl('g');
  for (const w of modell.grundwasser || []) {
    const punkte = ortVon(lagen, w.knoten);
    if (!punkte) continue;
    wasser.append(mitTitel(svgEl('path', {
      d: pfad(v, punkte, false), class: klasse('gb-wasser bo-wasser', w.kennung),
    }), [`Grundwasserspiegel ${w.kennung}`, ...texte(w.kennung)]));
    wasser.append(wasserzeichen(mitteImBild(v, punkte), w.kennung));
  }
  g.append(flaechenGruppe, linien, wasser, kreisbild(v, modell, lagen, {
    kreise, fehler, texte, alt, gewaehlt,
  }), namen);
  return g;
}

/** So breit ist ein Bild auf seiner Karte, und so hoch höchstens und mindestens -- px. */
const BILD = { breite: 720, hoehe: [240, 520], rand: 40 };

/**
 * Die Böschung als Bild, fest im Massstab -- über die Flächen und
 * Gleitflächen des Kerns (`daten`, boeschungsdaten.py), so weit sie hinunter
 * reichen.
 */
export function boeschungBild(modell, daten, boden) {
  const punkte = (modell.knoten || []).map((k) => [k.x, k.y]);
  for (const f of daten?.flaechen || []) punkte.push(...f.ecken);
  for (const k of daten?.kreise || []) punkte.push(...k.bogen);
  const umriss = umrissVon(punkte, [[0, 0], [30, 15]]);
  const [[x0, y0], [x1, y1]] = umriss;
  const breit = Math.max(x1 - x0, 1);
  const hoch = Math.max(y1 - y0, 1);
  const hoehe = Math.min(BILD.hoehe[1], Math.max(BILD.hoehe[0],
    (hoch / breit) * (BILD.breite - 2 * BILD.rand) + 2 * BILD.rand));
  const v = ansichtNeu([1e-3, 1e5]);
  Object.assign(v, { breite: BILD.breite, hoehe });
  einpassen(v, umriss, { rand: BILD.rand });
  const svg = svgEl('svg', { viewBox: `0 0 ${BILD.breite} ${hoehe.toFixed(0)}`, class: 'gb-bild bo-bild' });
  svg.append(boeschung(v, modell, { flaechen: daten?.flaechen || [], kreise: daten?.kreise || [], boden }));
  return svg;
}

/**
 * Was die Farben im Bild heissen -- je Schicht ihr Boden --, darunter der
 * Grundwasserspiegel und die Gleitflächen, die es im Bild gibt, je nach
 * ihrem Urteil (`kreise`, vom Kern).
 */
export function boeschungLegende(modell, boden, kreise = []) {
  const probe = (inhalt, wort) => {
    const svg = svgEl('svg', { viewBox: '0 0 26 14', width: 26, height: 14, 'aria-hidden': 'true' });
    svg.append(inhalt);
    return el('span.dk-legende-eintrag', {}, [svg, wort]);
  };
  return el('div.dk-legende', {}, [
    ...(modell.schichten || []).map((s, i) => probe(svgEl('rect', {
      x: 1, y: 2, width: 24, height: 10, class: `bo-schicht ist-farbe-${i % FARBEN}`,
    }), `${s.kennung}: ${boden(s)}`)),
    (modell.grundwasser || []).length
      ? probe(svgEl('path', { d: 'M1 7h24', class: 'gb-wasser' }), 'Grundwasserspiegel') : null,
    ...[['erfuellt', 'Gleitfläche, erfüllt'], ['verfehlt', 'Gleitfläche, nicht erfüllt'],
      ['ohne', 'Gleitfläche ohne Einwirkung']]
      .filter(([urteil]) => kreise.some((k) => urteilVon(k) === urteil))
      .map(([urteil, wort]) => {
        const g = svgEl('g', { class: `bo-kreis ist-${urteil}` });
        g.append(svgEl('path', { d: 'M1 3Q13 17 25 5', class: 'bo-gleitflaeche' }));
        return probe(g, wort);
      }),
  ].filter(Boolean));
}
