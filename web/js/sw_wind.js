/**
 * sw_wind.js -- ein Gebäude mit seinen Winddrücken als Bild.
 *
 * Links der Schnitt quer zum First, durch die hintere Hälfte des Gebäudes,
 * rechts der Grundriss, je für eine Windrichtung: auf jeder Fläche ihr
 * Druck, so hoch wie gross, mit einem Pfeil gegen die Fläche, wo der Wind
 * drückt, und von ihr weg, wo er zieht. In der Mitte des Schnitts, was
 * innen gegen die Wände drückt. Welche Richtung gezeigt ist, wählt der
 * Schalter über dem Bild.
 *
 * Drücke, Richtungen, Legende und Hinweise kommen aus der Lösung
 * (opencivil/web/schneewinddaten.py), Masse und Form aus dem Eintrag. Hier
 * ist alles massstäblich, auch die Höhe.
 */

import { karte, meldungshinweise, wahlSchalter } from './bausteine.js';
import { el } from './dom.js';
import {
  bildflaeche, legende, linie, mass, pfeil, schraffur, text, vieleck, zahl,
} from './gb_skizze.js';
import { t } from './sprache.js';
import { aendern, ansichtVon, feldangabe } from './zustand.js';

/** Wo Schnitt und Grundriss liegen: ihre Mitte, und wie gross sie höchstens werden, in px. */
const SCHNITT = { mitte: 190, breit: 190, hoch: 170 };
const GRUNDRISS = { mitte: 530, breit: 170, hoch: 190 };
/** Platz über den Bildern für Drücke und Windpfeil, und der grösste Druck, in px. */
const OBEN = 88;
const DRUCK = 34;
/** So weit neben der Mitte steht der Windpfeil, in px. */
const NEBEN = 34;
const HOEHE = 400;
/** So viel Platz braucht eine Ziffer im Grundriss des Dachs, in px. */
const ZIFFER = 7;
/** Schmaler als so viele px hat eine Dachhälfte im Schnitt keinen Platz für ihre Zahl. */
const ENG = 50;

/** «0.54», wo es zwei gibt «0.09 / −0.09». */
const drucktext = ([gross, klein]) => (gross === klein ? zahl(gross, 2) : `${zahl(gross, 2)} / ${zahl(klein, 2)}`);

/** Der Wert, nach dem gezeichnet wird: der mit dem grösseren Betrag. */
const massgebend = ([gross, klein]) => (Math.abs(gross) >= Math.abs(klein) ? gross : klein);

/**
 * Der Druck auf eine Fläche von `a` nach `b` in px. `n` zeigt von ihr weg,
 * `f` sind px je kN/m². Die Zahl steht aussen davor; `seite` rückt sie nach
 * links («end») oder rechts («start»), wo zwei nebeneinander keinen Platz haben.
 */
function druck(a, b, n, paar, f, seite = null) {
  const q = massgebend(paar);
  const h = Math.abs(q) * f;
  const weg = ([x, y], l) => [x + n[0] * l, y + n[1] * l];
  const mitte = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
  const [fuss, kopf] = [weg(mitte, 1), weg(mitte, h)];
  const [x, y] = weg(mitte, h + 7);
  const oben = Math.abs(n[0]) < 0.6;
  const anker = oben ? (seite || 'middle') : (n[0] < 0 ? 'end' : 'start');
  return [
    vieleck([a, weg(a, h), weg(b, h), b], q < 0 ? 'sw-last sw-sog' : 'sw-last'),
    q < 0 ? pfeil(fuss, kopf, 'gb-auflast') : pfeil(kopf, fuss, 'gb-auflast'),
    text(x, y + (n[1] > 0.6 ? 9 : (oben ? 0 : 4)), [drucktext(paar)], { anker, klasse: 'gb-lasttext' }),
  ];
}

/** Die Senkrechte auf die Strecke von `a` nach `b`, nach links davon gesehen: aussen, wer im Uhrzeigersinn geht. */
function aussen(a, b) {
  const l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1;
  return [(b[1] - a[1]) / l, -(b[0] - a[0]) / l];
}

/** Der Schnitt mit den Drücken der hinteren Hälfte. `dach` ist die Dachlinie in m, `h` ihr höchster Punkt. */
function schnitt(zeichne, e, dach, w, f) {
  const { mitte, breit, hoch } = SCHNITT;
  const oben = Math.max(...dach.map(([, y]) => y));
  const k = Math.min(breit / e.d, hoch / e.h);
  const boden = OBEN + hoch;
  const p = ([x, y]) => [mitte + (x - e.d / 2) * k, boden - (e.h - oben + y) * k];
  const punkte = dach.map(p);
  const [links, rechts] = [punkte[0], punkte[punkte.length - 1]];
  const [fussLinks, fussRechts] = [[links[0], boden], [rechts[0], boden]];
  // Ohne First teilt die Mitte das Dach: dort wechseln die Beiwerte.
  const first = punkte.length === 3 ? punkte[1] : [(links[0] + rechts[0]) / 2, (links[1] + rechts[1]) / 2];
  const einheit = (feld) => feldangabe('schneewind', feld).einheit;
  zeichne(vieleck([fussLinks, links, first, rechts, fussRechts], 'sw-gebaeude'));
  const eng = rechts[0] - links[0] < 2 * ENG;
  for (const [flaeche, a, b, seite] of [['A', fussLinks, links], ['E', links, first, eng && 'end'],
    ['G', first, rechts, eng && 'start'], ['B', rechts, fussRechts]]) {
    if (Math.hypot(b[0] - a[0], b[1] - a[1]) > 2) zeichne(...druck(a, b, aussen(a, b), w.aussen[flaeche], f, seite));
  }
  zeichne(
    linie([[24, boden], [2 * mitte - 24, boden]], 'gb-gelaende'),
    schraffur([[[24, boden], [2 * mitte - 24, boden]]]),
    text(mitte, boden - 22, [t('innen')], { anker: 'middle', klasse: 'gb-masstext' }),
    text(mitte, boden - 8, [drucktext(w.innen)], { anker: 'middle', klasse: 'gb-lasttext' }),
    mass(fussLinks.map((v, i) => v + (i ? 30 : 0)), fussRechts.map((v, i) => v + (i ? 30 : 0)),
      [`d = ${zahl(e.d, 2)} ${einheit('d')}`]),
    text(mitte, HOEHE - 14, [t('Schnitt, hintere Hälfte · h = {h} {einheit}', { h: zahl(e.h, 2), einheit: einheit('h') })],
      { anker: 'middle', klasse: 'sz-name' }),
  );
}

/** Der Grundriss: aussen die Wände, innen die vier Teile des Dachs, dazu woher der Wind kommt. */
function grundriss(zeichne, e, dach, w, f) {
  const { mitte, breit, hoch } = GRUNDRISS;
  const k = Math.min(breit / e.d, hoch / e.b);
  const [bx, by] = [e.d * k, e.b * k];
  const cy = OBEN + hoch / 2;
  const [x0, x1, y0, y1] = [mitte - bx / 2, mitte + bx / 2, cy - by / 2, cy + by / 2];
  const first = dach.length === 3 ? x0 + dach[1][0] * k : mitte;
  zeichne(
    vieleck([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], 'sw-gebaeude'),
    linie([[first, y0], [first, y1]], 'sw-first'),
    linie([[x0, cy], [x1, cy]], 'sw-first'),
    ...druck([x0, y1], [x0, y0], [-1, 0], w.aussen.A, f),
    ...druck([x0, y0], [x1, y0], [0, -1], w.aussen.C, f),
    ...druck([x1, y0], [x1, y1], [1, 0], w.aussen.B, f),
    ...druck([x1, y1], [x0, y1], [0, 1], w.aussen.D, f),
  );
  for (const [flaeche, xa, xb, ya, yb] of [
    ['E', x0, first, y0, cy], ['F', x0, first, cy, y1], ['G', first, x1, y0, cy], ['H', first, x1, cy, y1],
  ]) {
    // Ist die Zahl breiter als ihr Streifen, steht sie der Länge nach darin.
    const wert = drucktext(w.aussen[flaeche]);
    const hochkant = xb - xa < wert.length * ZIFFER;
    zeichne(text((xa + xb) / 2 + (hochkant ? 4 : 0), (ya + yb) / 2 + (hochkant ? 0 : 4), [wert],
      { anker: 'middle', klasse: 'gb-lasttext sw-eng', drehung: hochkant ? 90 : 0 }));
  }
  // Der Windpfeil steht vor dem Gebäude, neben der Mitte: dort steht die Zahl der Wand.
  const [ux, uy] = [Math.cos(w.phi * Math.PI / 180), Math.sin(w.phi * Math.PI / 180)];
  const weit = Math.abs(ux) * (bx / 2) + Math.abs(uy) * (by / 2) + DRUCK + 22;
  const spitze = [mitte - ux * weit + uy * NEBEN, cy - uy * weit - ux * NEBEN];
  zeichne(
    pfeil([spitze[0] - ux * 30, spitze[1] - uy * 30], spitze, 'sw-windpfeil'),
    text(mitte, HOEHE - 14, [t('Grundriss, Wind {richtung}', { richtung: w.name })], { anker: 'middle', klasse: 'sz-name' }),
  );
}

/** Die Karte «Wind» mit ihrem Schalter -- keine, wo er nicht gerechnet ist. `dach` in m. */
export function windkarte(e, wind, dach) {
  if (!wind) return [];
  const ansicht = ansichtVon(e.kennung);
  const w = wind.richtungen.find((r) => r.phi === ansicht.wind) || wind.richtungen[0];
  // Ein Massstab für alle Richtungen: so lassen sich die Bilder vergleichen.
  const groesster = Math.max(1e-9, ...wind.richtungen.flatMap((r) => Object.values(r.aussen).flat().map(Math.abs)));
  const [svg, zeichne] = bildflaeche(HOEHE, t('Winddrücke auf {name}', { name: e.name }));
  schnitt(zeichne, e, dach, w, DRUCK / groesster);
  grundriss(zeichne, e, dach, w, DRUCK / groesster);
  return [karte(t('Wind', {}, 'last'), [
    el('div.gb-bildhuelle', {}, [svg]),
    legende([...w.legende, ...wind.legende]),
    ...meldungshinweise(wind.meldungen),
  ], {
    bild: svg,
    klasse: 'ist-breit',
    zusatz: wahlSchalter({
      werte: wind.richtungen.map((r) => ({ wert: r.phi, beschriftung: `${r.phi}°`, titel: r.name })),
      gewaehlt: w.phi, titel: t('Woher der Wind kommt'),
      setzen: (phi) => { ansicht.wind = phi; aendern(); },
    }),
  })];
}
