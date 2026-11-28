/**
 * bo_bild.js -- eine Böschung im Schnitt, gezeichnet.
 *
 * Was eine Böschung im Bild zeigt, im Zeichenfenster wie auf ihrer Karte im
 * Reiter «Diagramme»: je Schicht ihre Fläche, getönt in einer eigenen Farbe,
 * darüber die Linie ihrer Oberkante mit ihrem Namen, und der
 * Grundwasserspiegel blau gestrichelt mit seinem Zeichen. Beide Bilder rufen
 * dieselbe Funktion, jedes mit seiner Ansicht `v` (cad_ansicht.js).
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
  ansichtNeu, einpassen, nachBild, pfad, text,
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

/**
 * Die Böschung `modell` (der Eintrag) in der Ansicht `v`: die Flächen des
 * Kerns, die Linien der Schichten, der Grundwasserspiegel und die Namen.
 * `fehler(kennung)` und `texte(kennung)` sind die Meldungen des Kerns
 * (meldungenJe, cad_app.js) -- rot, was er beanstandet; `boden(schicht)`
 * sagt in Worten, was ihr Boden ist; `alt`, ob die Flächen zu einer früheren
 * Zeichnung gehören.
 */
export function boeschung(v, modell, {
  fehler = () => false, texte = () => [], flaechen = [], alt = false, boden = () => '',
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
  g.append(flaechenGruppe, linien, wasser, namen);
  return g;
}

/** So breit ist ein Bild auf seiner Karte, und so hoch höchstens und mindestens -- px. */
const BILD = { breite: 720, hoehe: [240, 520], rand: 40 };

/**
 * Die Böschung als Bild, fest im Massstab -- über die Flächen des Kerns
 * (`daten`, boeschungsdaten.py), so weit sie hinunter reichen.
 */
export function boeschungBild(modell, daten, boden) {
  const punkte = (modell.knoten || []).map((k) => [k.x, k.y]);
  for (const f of daten?.flaechen || []) punkte.push(...f.ecken);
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
  svg.append(boeschung(v, modell, { flaechen: daten?.flaechen || [], boden }));
  return svg;
}

/** Was die Farben im Bild heissen -- je Schicht ihr Boden -- und der Grundwasserspiegel, unter ihm. */
export function boeschungLegende(modell, boden) {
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
  ].filter(Boolean));
}
