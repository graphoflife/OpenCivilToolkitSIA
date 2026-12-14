/**
 * eb_verlauf.js -- der Kern je Geschoss, Querkraft und Moment über die Höhe.
 *
 * Ein Bild in der Höhe der Ansicht (eb_zeichnung.js): links in jedem
 * Geschoss sein Kern im Grundriss, x nach rechts und y nach oben, alle im
 * selben Massstab -- man sieht, wo er dünner wird oder ein Geschoss einen
 * anderen hat (Benutzer, 2026-11-27; bis dahin standen die Wände
 * nebeneinander, über die ganze Höhe dieselben). Im untersten stehen die
 * Nummern seiner getrennten Teile, wo er aus mehreren besteht: so heissen
 * sie in der Tabelle am Fuss und in der Herleitung. Daneben je Richtung,
 * die der Kern gerechnet hat, seine Verläufe über die Höhe -- die
 * Querkraft V und das Moment M des Kragarms, unten eingespannt --, wie
 * alle Verläufe gezeichnet (achsen.js): beide Richtungen im selben
 * Massstab je Grösse. Angeschrieben ist je Geschoss der Wert unter ihm, wo
 * Platz ist, sonst nur der am Fuss.
 *
 * Umrisse, Teile und die Verläufe als Linienzüge kommen fertig aus dem Kern
 * (opencivil/web/erdbebendaten.py), die Umrisse um den Schwerpunkt ihrer
 * Analyse, wie gezeichnet. Hier wird nur gezeichnet; bis 2026-12-11 setzte
 * die Seite die Linienzüge selbst zusammen, die Querkraft als Treppe, das
 * Moment gerade bis null am Dach.
 */

import {
  extrempunkt, groessterBetrag, verlaufsfarbe, verlaufskurve,
} from './achsen.js';
import { karte } from './bausteine.js';
import { mitTitel } from './cad_app.js';
import { el, svgEl, wegDurch } from './dom.js';
import {
  BREITE, legende, linie, schraffur, text, zahl,
} from './gb_skizze.js';
import { t } from './sprache.js';

const RAND = 16;
/** Oben Platz für die Titel der Spalten, unten für die Schraffur, in px. */
const OBEN = 40;
const UNTEN = 22;
/** Die Spalten in px: die Namen der Geschosse, der Kern, die Lücke zwischen zwei Streifen. */
const NAMEN = 84;
const KERN = 170;
const LUECKE = 14;
/** So breit steht ein Streifen höchstens da, in px -- und so weit reicht sein grösster Wert. */
const STREIFEN = 140;
const REICHWEITE = 0.8;
/** So viel Platz bleibt in einem Geschoss über und unter dem Kern, in px. */
const LUFT = 6;
/** Ab dieser Höhe eines Geschosses steht sein Wert im Streifen, in px. */
const MIT_WERT = 24;

/** Eine geschlossene Fläche durch `punkte` in px. */
function flaeche(punkte, klasse) {
  return svgEl('path', { d: `${wegDurch(punkte)} Z`, class: klasse });
}

/** Die Grenzen eines Umrisses, in mm: [x links, x rechts, y unten, y oben]. */
function grenzen(kern) {
  const punkte = kern.polygone.flatMap((p) => p.punkte);
  const xs = punkte.map((p) => p[0]);
  const ys = punkte.map((p) => p[1]);
  return [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
}

/**
 * Der Kern jedes Geschosses in seinem Band, in der Spalte ab `x0` und alle
 * im selben Massstab -- so gross, wie der grösste Kern, das niedrigste
 * Geschoss mit Kern und die Spalte es zulassen. `kerne` sind je Geschoss
 * sein Grundriss aus dem Kern der Software oder nichts, `baender` je
 * Geschoss [oben, unten] in px. Im untersten stehen die Nummern der Teile.
 */
function kernbilder(kerne, baender, x0) {
  const mit = kerne.map((k, i) => [k, i]).filter(([k]) => k);
  const rahmen = new Map(mit.map(([k]) => [k, grenzen(k)]));
  const breit = Math.max(...[...rahmen.values()].map(([a, b]) => b - a));
  const hoch = Math.max(...[...rahmen.values()].map(([, , c, d]) => d - c));
  const niedrig = Math.min(...mit.map(([, i]) => baender[i][1] - baender[i][0]));
  const s = Math.min((niedrig - 2 * LUFT) / (hoch || 1), KERN / (breit || 1));
  if (!(s > 0)) return [];
  return mit.flatMap(([kern, i]) => {
    const [a, b, c, d] = rahmen.get(kern);
    const [oben, unten] = baender[i];
    const [mx, my] = [x0 + KERN / 2, (oben + unten) / 2];
    const punkt = ([X, Y]) => [mx + (X - (a + b) / 2) * s, my - (Y - (c + d) / 2) * s];
    const flaechen = [...kern.polygone].sort((p, q) => p.tiefe - q.tiefe).map((p) => mitTitel(
      flaeche(p.punkte.map(punkt), p.material ? `cad-${p.material}` : 'cad-loch'),
      [t('{wort}: {wert}', { wort: kern.name, wert: p.stoff || t('Aussparung') })],
    ));
    const nummern = i === 0 ? kern.teile.map((teil) => {
      const [x, y] = punkt(teil.mitte);
      return text(x, y + 4, [String(teil.nummer)], { anker: 'middle', klasse: 'eb-teilnummer' });
    }) : [];
    return [...flaechen, ...nummern];
  });
}

/**
 * Ein Streifen ab `x0`: der Verlauf `g` über die Höhe, wie der Kern ihn
 * schickt, mit der Nulllinie und einem Punkt beim grössten Betrag.
 * Angeschrieben ist je Geschoss der Wert unter ihm -- am Fuss immer,
 * darüber, wo das Geschoss hoch genug ist. `z` sind die Höhen der Decken,
 * `y` bildet eine Höhe auf px ab, `k` ist der Massstab, px je Einheit.
 */
function streifen(x0, breite, g, z, y, k) {
  const klasse = verlaufsfarbe(g.feld);
  const punkte = g.z.map((h, i) => [h, g.werte[i]]);
  const bild = (h, w) => [x0 + w * k, y(h)];
  const [fuellung, kurve] = verlaufskurve(punkte, bild, klasse);
  const teile = [
    fuellung,
    linie([bild(g.z[0], 0), bild(g.z[g.z.length - 1], 0)], 'gb-masshilfe'),
    kurve,
    extrempunkt(bild(...punkte[groessterBetrag(g.werte)]), klasse),
  ];
  const unten = [0, ...z.slice(0, -1)];
  g.je_geschoss.forEach((w, i) => {
    if (i > 0 && y(unten[i]) - y(z[i]) < MIT_WERT) return;
    const [x] = bild(unten[i], w);
    const rechts = x < x0 + breite / 2;
    teile.push(text(x + (rechts ? 4 : -4), y(unten[i]) - 4, [zahl(w, g.stellen)],
      { anker: rechts ? 'start' : 'end', klasse: 'bs-d-text gb-index' }));
  });
  return teile;
}

/**
 * Die Karte «Kern, Querkraft und Moment» eines Gebäudes -- oder nichts,
 * solange es nichts zu zeigen gibt. `d` ist, was der Kern zeichnet, `a`
 * der Aufriss der Ansicht: dieselben Höhen im selben Massstab. Den Kern
 * eines Geschosses nennt der Eintrag, seinen Grundriss der Kern der
 * Software -- nur, wo er rechnet.
 */
export function verlaufKarte(h, d, a) {
  const kerne = h.geschosse.map((g) => d?.grundrisse?.[g.kern] || null);
  const mitKern = kerne.some(Boolean);
  const richtungen = d?.richtungen || [];
  if (!h.geschosse.length || (!mitKern && !richtungen.length)) return null;
  const { z, m, hoch } = a;
  const fuss = RAND + OBEN + hoch;
  const y = (hoehe) => fuss - hoehe * m;
  const baender = z.map((zi, i) => [y(zi), y(i ? z[i - 1] : 0)]);
  const xKern = RAND + NAMEN;
  const xStreifen = xKern + (mitKern ? KERN + 2 * LUECKE : 0);
  // Je Richtung ihre Verläufe nebeneinander: V_x, M_x, V_y, M_y.
  const spalten = richtungen.flatMap((r) => r.verlaeufe.map((g) => [r.richtung, g]));
  const anzahl = spalten.length;
  const breite = Math.min(STREIFEN, (BREITE - RAND - xStreifen - LUECKE * (anzahl - 1)) / (anzahl || 1));
  const svg = svgEl('svg', {
    viewBox: `0 0 ${BREITE} ${fuss + UNTEN + RAND}`, class: 'gb-bild', role: 'img',
    'aria-label': t('Kern, Querkraft und Moment des Gebäudes {name}', { name: h.name }),
  });
  const rechtsAussen = xStreifen + anzahl * (breite + LUECKE);
  // Die Decken als zarte Linien über alles: ein Geschoss liest sich quer.
  svg.append(...z.map((zi) => linie([[xKern, y(zi)], [rechtsAussen, y(zi)]], 'gb-hilfslinie')));
  h.geschosse.forEach((g, i) => {
    const [oben, unten] = baender[i];
    svg.append(text(RAND, (oben + unten) / 2 + 4, [g.name], { klasse: 'eb-name' }));
  });
  if (mitKern) {
    svg.append(text(xKern, RAND + 12, [t('Kern')], { klasse: 'eb-titel' }),
      ...kernbilder(kerne, baender, xKern));
  }
  // Je Grösse ein Massstab für beide Richtungen: man sieht, wo das Beben stärker angreift.
  const groesste = new Map();
  for (const [, g] of spalten) {
    groesste.set(g.feld, Math.max(groesste.get(g.feld) ?? 1e-9, ...g.werte.map(Math.abs)));
  }
  spalten.forEach(([richtung, g], j) => {
    const x = xStreifen + j * (breite + LUECKE);
    svg.append(
      text(x, RAND + 12, [g.zeichen, { unten: richtung }, ` [${g.einheit}]`], { klasse: 'eb-titel' }),
      ...streifen(x, breite, g, z, y, (REICHWEITE * breite) / groesste.get(g.feld)),
    );
  });
  svg.append(
    schraffur([[[xKern, fuss + 1], [rechtsAussen, fuss + 1]]]),
    linie([[xKern, fuss], [rechtsAussen, fuss]], 'gb-gelaende'),
  );
  return karte(t('Kern, Querkraft und Moment'), [
    el('div.gb-bildhuelle', {}, [svg]),
    legende(d.verlaufslegende || []),
  ], { bild: svg, klasse: 'ist-breit' });
}
