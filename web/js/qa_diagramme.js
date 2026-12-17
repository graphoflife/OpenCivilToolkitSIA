/**
 * qa_diagramme.js -- die Diagramme einer Querschnittsanalyse.
 *
 * Zuerst der Querschnitt, wie gezeichnet, auch ohne Lastfall: Flächen in
 * der Farbe ihres Baustoffs, Stäbe, Aussenmasse und der Schwerpunkt mit
 * den Achsen y und z -- in den Stilen des Zeichenfensters.
 *
 * Dann das Interaktionsdiagramm -- das einzige: die Fläche aller
 * Bruchzustände im Raum (N, M_y, M_z), geschnitten bei einem festen Wert
 * einer Grösse. Welche zwei auf den Achsen stehen, wird gewählt; die dritte
 * bekommt ihren Wert im Zahlenfeld. Lastfälle in dieser Ebene stehen
 * kräftig, die übrigen blass; liegt auch der Widerstand des Nachweises in
 * ihr, führt ein gestrichelter Weg dorthin. Ein Klick auf einen Lastfall
 * legt den Schnitt durch ihn.
 *
 * Darunter je Lastfall, umschaltbar:
 *
 *   Bruchzustand    der Schnitt mit Nulllinie, Druckzone und der Dehnung
 *                   jedes Stabs -- gezogen kupfer, gedrückt blau;
 *   Schubfluss      je Schubwand ein Pfeil, so lang wie ihr Fluss.
 *
 * Ein Querschnitt ohne Nachweise -- aus Holz etwa -- zeigt nur sich und
 * den Satz des Kerns, warum es nicht mehr gibt.
 *
 * Die Daten kommen aus einer eigenen Anfrage (`analysediagramme`): die
 * Fläche braucht Bruchzustände, die kein Nachweis braucht, und soll nicht
 * jede Rechnung verlangsamen. Gefragt wird erst, wenn die Rechnung zur
 * aktuellen Eingabe durch ist -- dann liegen die Nachweise im Speicher des
 * Kerns, und es kommt nur die Fläche dazu. Bis dahin bleiben die alten
 * Bilder stehen, blass.
 *
 * Gerechnet wird hier nichts: Nulllinie, Druckzone, Dehnungen, Flüsse, die
 * Fläche und die Widerstände kommen fertig aus dem Kern.
 */

import {
  achsenkreuz, achsentitel, bemessungspunkt, flaeche, legende, masszahl, NR, punkt, standwort, strich,
  urteilsfarbe, urteilslegende,
} from './achsen.js';
import { api } from './api.js';
import { karte, wahlSchalter } from './bausteine.js';
import { einpassung, nachBild, umrissVon, zahlText } from './cad_ansicht.js';
import { mitTitel } from './cad_app.js';
import {
  el, leerzustand, stilfarbe, svgEl, wegDurch, zahlfeld,
} from './dom.js';
import { band } from './qa_elemente.js';
import { t } from './sprache.js';
import {
  aendern, ansichtVon, katalog, zustand,
} from './zustand.js';

const BREITE = 640;
const HOEHE = 470;
const RAND = { oben: 22, rechts: 22, unten: 46, links: 74 };


/**
 * Die Grössen des Interaktionsdiagramms, je wie der Kern sie zeigt: Zeichen,
 * Einheit, Vorzeichen und den Schritt des festen Werts. Die Einwirkung eines
 * Falls und sein Widerstand tragen dieselben Schlüssel. Bis 2026-12-11
 * standen sie hier von Hand.
 */
const groessen = () => katalog('querschnittsanalyse', 'interaktion');

/**
 * «N = 0.0 kN · M_y = 150.0 kNm» -- die Einwirkung eines Falls, ohne die
 * Grösse `ohne`.
 */
function einwirkungText(f, trenner, ohne = null) {
  return Object.entries(groessen()).filter(([g]) => g !== ohne)
    .map(([g, angabe]) => `${angabe.zeichen} = ${masszahl(f.einwirkung[g], angabe)}`).join(trenner);
}

/**
 * Wie nah ein Wert dem festen kommen muss, damit sein Punkt in der Ebene
 * liegt -- ein Tausendstel kN bzw. kNm, weit unter dem, was man sieht. Der
 * Widerstand des Nachweises ist gesucht, nicht eingetippt: er trifft den
 * Wert nur bis auf die Schranke der Suche.
 */
const IN_DER_EBENE = 1e-3;

/*
 * Was sich die Ansicht je Analyse merkt (`ansichtVon`): `diagramme`, die
 * letzte Antwort {frage, fassung, schnitt, daten, alt, fehler, uhr};
 * `gezeigt`, der Name des gezeigten Lastfalls; `schnitt`, was das
 * Interaktionsdiagramm zeigt.
 */

/**
 * Was das Interaktionsdiagramm zeigt: die Achsen und je Grösse ihr Wert,
 * wenn sie die feste ist. Ein Wert bleibt stehen, wenn die Achsen wechseln
 * -- wer zurückschaltet, findet ihn wieder.
 */
function wahlVon(kennung) {
  const ansicht = ansichtVon(kennung);
  ansicht.schnitt ??= { x: 'M_y', y: 'N', werte: Object.fromEntries(Object.keys(groessen()).map((g) => [g, 0])) };
  return ansicht.schnitt;
}

/** Die Grösse, die auf keiner Achse steht. */
function festVon(wahl) {
  return Object.keys(groessen()).find((g) => g !== wahl.x && g !== wahl.y);
}

/**
 * Fragt nach den Diagrammen -- aber erst, wenn gerade nicht gerechnet wird.
 * Läuft die Rechnung noch, wartet die Anfrage; danach liegen die Nachweise
 * im Speicher des Kerns, und es kommt nur die Fläche dazu.
 */
function anfordern(kennung, eintrag, verzug = 600) {
  clearTimeout(eintrag.uhr);
  eintrag.uhr = setTimeout(() => {
    if (ansichtVon(kennung).diagramme !== eintrag) return;
    if (zustand.rechnetGerade) {
      anfordern(kennung, eintrag);
      return;
    }
    api.analysediagramme(zustand.projekt, kennung, eintrag.schnitt).then((antwort) => {
      if (ansichtVon(kennung).diagramme !== eintrag) return;
      eintrag.daten = antwort.diagramme;
      aendern();
    }).catch((fehler) => {
      if (ansichtVon(kennung).diagramme !== eintrag) return;
      eintrag.fehler = fehler.message;
      aendern();
    });
  }, verzug);
}

// ===========================================================================
// Querschnitt
// ===========================================================================

/** Die Ecken der Flächen eines Schnitts -- ohne Fläche ein Punkt im Ursprung: das Bild bleibt leer. */
const umrissDes = (zeichnung) => umrissVon(zeichnung.polygone.flatMap((p) => p.punkte), [[0, 0], [0, 0]]);

/** Massstab und Lage des Schnitts im Bild: y nach rechts, z nach oben. */
function bildrahmen(zeichnung, breite, hoehe, rand = 34) {
  const v = einpassung(umrissDes(zeichnung), breite, hoehe, { rand });
  return { m: v.massstab, bild: (p) => nachBild(v, p) };
}

function pfad(bild, punkte, zu = true) {
  return wegDurch(punkte.map((p) => bild(p))) + (zu ? ' Z' : '');
}

function text(x, y, inhalt, attribute = {}) {
  const knoten = svgEl('text', {
    x: x.toFixed(1), y: y.toFixed(1), 'font-size': 11, fill: stilfarbe('schrift-matt'), ...attribute,
  });
  knoten.textContent = inhalt;
  return knoten;
}

/** Die Polygone, Eltern zuerst: Beton grau, Aussparungen weiss. */
function polygoneZeichnen(gruppe, zeichnung, bild) {
  for (const p of [...zeichnung.polygone].sort((a, b) => a.tiefe - b.tiefe)) {
    gruppe.append(svgEl('path', {
      d: pfad(bild, p.punkte),
      fill: p.material ? stilfarbe('mat-beton') : stilfarbe('flaeche'),
      stroke: stilfarbe('beton'), 'stroke-width': 1.2,
      'stroke-dasharray': p.material ? null : '5 3',
    }));
  }
}

/** Der Schwerpunkt S -- wie im Zeichenfenster (qa_zeichnung.js), in allen Bildern gleich. */
function schwerpunktZeichnen(gruppe, zeichnung, bild) {
  const [x, y] = bild(zeichnung.schwerpunkt);
  const s = svgEl('g', { class: 'cad-schwerpunkt' });
  s.append(
    svgEl('circle', { cx: x.toFixed(1), cy: y.toFixed(1), r: 6 }),
    svgEl('path', { d: `M${(x - 9).toFixed(1)} ${y.toFixed(1)} H${(x + 9).toFixed(1)} `
      + `M${x.toFixed(1)} ${(y - 9).toFixed(1)} V${(y + 9).toFixed(1)}` }),
    text(x + 9, y - 7, 'S', { class: 'cad-schwerpunkttext', fill: null, 'font-size': null }),
  );
  gruppe.append(s);
}

/** So hoch steht ein Querschnitt höchstens im Bild, in px -- ein flacher bekommt weniger. */
const QS_HOEHE = 420;
/** Platz um den Schnitt, in px: links und unten für die Masse, oben und rechts für z und y. */
const QS_RAND = { oben: 28, rechts: 34, unten: 48, links: 52 };

/** Eine Probe für die Legende im Stil des Zeichenfensters: Fläche, Stab oder Linie. */
function probe(klasse, form = 'flaeche') {
  const svg = svgEl('svg', {
    width: 18, height: 12, viewBox: '0 0 18 12', 'aria-hidden': 'true', class: 'qs-probe',
  });
  svg.append({
    flaeche: () => svgEl('rect', { x: 1, y: 1, width: 16, height: 10, class: klasse }),
    stab: () => svgEl('circle', { cx: 9, cy: 6, r: 4, class: klasse }),
    linie: () => svgEl('path', { d: 'M2 6 H16', class: klasse }),
  }[form]());
  return svg;
}

/** Namen ohne Doppel, in der Folge ihres ersten Auftretens. */
const einmal = (namen) => [...new Set(namen)];

/** Die Aussenmasse dessen, was Material hat: unten die Breite, links die Höhe -- wie im Zeichenfenster. */
function aussenmasse(gruppe, zeichnung, bild) {
  const ecken = zeichnung.polygone.filter((p) => p.material).flatMap((p) => p.punkte);
  if (!ecken.length) return;
  const [[y0, z0], [y1, z1]] = umrissVon(ecken);
  const [xl, hu] = bild([y0, z0]);
  const [xr, ho] = bild([y1, z1]);
  const unten = hu + 24;
  const links = xl - 24;
  const breite = text((xl + xr) / 2, unten - 5, zahlText(y1 - y0),
    { class: 'cad-masstext', 'text-anchor': 'middle', fill: null, 'font-size': null });
  const hoehe = text(links - 5, (hu + ho) / 2, zahlText(z1 - z0), {
    class: 'cad-masstext', 'text-anchor': 'middle', fill: null, 'font-size': null,
    transform: `rotate(-90 ${(links - 5).toFixed(1)} ${((hu + ho) / 2).toFixed(1)})`,
  });
  gruppe.append(
    svgEl('path', {
      d: `M${xl.toFixed(1)} ${unten.toFixed(1)} H${xr.toFixed(1)} `
        + `M${xl.toFixed(1)} ${(unten - 5).toFixed(1)} v10 M${xr.toFixed(1)} ${(unten - 5).toFixed(1)} v10 `
        + `M${links.toFixed(1)} ${ho.toFixed(1)} V${hu.toFixed(1)} `
        + `M${(links - 5).toFixed(1)} ${ho.toFixed(1)} h10 M${(links - 5).toFixed(1)} ${hu.toFixed(1)} h10`,
      class: 'cad-mass',
    }),
    breite, hoehe,
  );
}

/**
 * Der Querschnitt, wie gezeichnet -- auch ohne Lastfall: die Flächen in der
 * Farbe ihres Baustoffs, Aussparungen gestrichelt, Stäbe, verschmierte
 * Linien und Spannglieder -- diese so gross wie ihre Fläche --, unten und
 * links die Aussenmasse dessen, was Material hat, und der
 * Schwerpunkt S mit den Achsen y und z, um die die Momente drehen. Die
 * Masse in mm.
 */
function querschnittbild(z) {
  const umriss = umrissDes(z);
  const v = einpassung(umriss, BREITE, QS_HOEHE, { rand: QS_RAND, nachInhalt: true });
  const { massstab: m, hoehe } = v;
  const bild = (p) => nachBild(v, p);
  const svg = svgEl('svg', {
    viewBox: `0 0 ${BREITE} ${hoehe}`, class: 'qs', xmlns: NR, role: 'img', 'aria-label': t('Querschnitt'),
  });
  const g = svgEl('g');
  for (const p of [...z.polygone].sort((a, b) => a.tiefe - b.tiefe)) {
    g.append(mitTitel(svgEl('path', {
      d: pfad(bild, p.punkte), class: p.material ? `cad-${p.material}` : 'cad-loch',
    }), [t('{wo}: {grund}', { wo: p.name, grund: p.stoff || t('Aussparung') })]));
  }
  // Die Achsen durch den Schwerpunkt, etwas über den Schnitt hinaus.
  const [sx, sy] = bild(z.schwerpunkt);
  const [xl, hu] = bild(umriss[0]);
  const [xr, ho] = bild(umriss[1]);
  g.append(
    svgEl('path', {
      d: `M${(xl - 12).toFixed(1)} ${sy.toFixed(1)} H${(xr + 14).toFixed(1)} `
        + `M${sx.toFixed(1)} ${(hu + 12).toFixed(1)} V${(ho - 14).toFixed(1)}`,
      class: 'cad-achse',
    }),
    text(xr + 18, sy + 4, 'y', { class: 'cad-achstext', fill: null, 'font-size': null }),
    text(sx + 5, ho - 16, 'z', { class: 'cad-achstext', fill: null, 'font-size': null }),
  );
  for (const l of z.flaechenlinien) {
    g.append(mitTitel(svgEl('path', { d: pfad(bild, [l.von, l.bis], false), class: 'cad-linie-flaeche' }),
      [t('{name}: {stahl}, verschmiert', { name: l.name, stahl: l.stahl })]));
  }
  for (const s of z.staebe) {
    const [x, y] = bild([s.y, s.z]);
    g.append(mitTitel(svgEl('circle', {
      cx: x.toFixed(1), cy: y.toFixed(1), r: Math.max(2.4, (m * s.d) / 2).toFixed(1), class: 'cad-stab',
    }), [t('{name}: ⌀{d} {stahl}', { name: s.name, d: s.d, stahl: s.stahl })]));
  }
  for (const s of z.spannglieder) {
    const [x, y] = bild([s.y, s.z]);
    g.append(mitTitel(svgEl('circle', {
      cx: x.toFixed(1), cy: y.toFixed(1), r: Math.max(2.4, (m * s.d) / 2).toFixed(1), class: 'cad-spannglied',
    }), [t('{wo}: {grund}', { wo: s.name, grund: s.stahl })]));
  }
  aussenmasse(g, z, bild);
  schwerpunktZeichnen(g, z, bild);
  svg.append(g);
  const [yS, zS] = z.schwerpunkt;
  const flaechen = z.polygone.filter((p) => p.material);
  return el('div.diagramm-huelle', {}, [
    svg,
    legende([
      ...einmal(flaechen.map((p) => `${p.material}|${p.stoff}`)).map((schluessel) => {
        const [art, stoff] = schluessel.split('|');
        return [probe(`cad-${art}`), stoff];
      }),
      z.polygone.some((p) => !p.material) ? [probe('cad-loch'), t('Aussparung')] : null,
      ...einmal(z.staebe.map((s) => s.stahl)).map((stahl) => [probe('cad-stab', 'stab'), t('Stäbe {stahl}', { stahl })]),
      ...einmal(z.flaechenlinien.map((l) => l.stahl))
        .map((stahl) => [probe('cad-linie-flaeche', 'linie'), t('verschmiert {stahl}', { stahl })]),
      ...einmal(z.spannglieder.map((s) => s.stahl))
        .map((stahl) => [probe('cad-spannglied', 'stab'), t('Spannglieder {stahl}', { stahl })]),
      t('S: y = {y} mm, z = {z} mm · Masse in mm', { y: zahlText(yS), z: zahlText(zS) }),
    ]),
  ]);
}

/**
 * Der Bruchzustand im Schnitt: Druckzone getönt, Nulllinie gestrichelt, die
 * Stäbe nach dem Vorzeichen ihrer Dehnung gefärbt. Ein Spannglied steht in
 * seiner eigenen Farbe: gezogen ist es fast immer, auch wo der Beton an
 * seiner Stelle gestaucht ist -- sein Titel nennt die Dehnung des Betons.
 */
function bruchbild(daten, fall) {
  const [zug, druck] = [stilfarbe('stahl'), stilfarbe('druck')];
  const z = daten.zeichnung;
  const b = fall.bruch;
  const { m, bild } = bildrahmen(z, BREITE, HOEHE);
  const svg = svgEl('svg', {
    viewBox: `0 0 ${BREITE} ${HOEHE}`, class: 'qs', xmlns: NR, role: 'img',
    'aria-label': t('Bruchzustand {name}', { name: fall.name }),
  });
  const g = svgEl('g');
  polygoneZeichnen(g, z, bild);
  // Die gedrückte Fläche je Polygon, wieder Eltern zuerst: eine Aussparung
  // nimmt auch der Druckzone ihre Fläche.
  for (const zone of [...b.druckzone].sort((a, c) => a.tiefe - c.tiefe)) {
    g.append(svgEl('path', {
      d: pfad(bild, zone.punkte),
      fill: zone.material ? druck : stilfarbe('flaeche'), 'fill-opacity': zone.material ? 0.22 : 1,
      stroke: 'none',
    }));
  }
  for (const l of z.flaechenlinien) {
    g.append(svgEl('path', {
      d: pfad(bild, [l.von, l.bis], false), stroke: zug, 'stroke-width': 4, 'stroke-linecap': 'round',
    }));
  }
  if (b.nulllinie) {
    const [[x0, y0], [x1, y1]] = b.nulllinie.map(bild);
    g.append(svgEl('line', {
      x1: x0, y1: y0, x2: x1, y2: y1, stroke: stilfarbe('schrift'), 'stroke-width': 1.6,
      'stroke-dasharray': '8 4',
    }));
    g.append(text(x1 + 4, y1 - 5, t('Nulllinie'), { 'font-weight': 600, fill: stilfarbe('schrift') }));
  }
  for (const s of b.staebe) {
    const [x, y] = bild([s.y, s.z]);
    const gezogen = s.eps > 0;
    const kreis = svgEl('circle', {
      cx: x, cy: y, r: Math.max(2.6, (m * s.d) / 2),
      fill: gezogen ? zug : stilfarbe('flaeche'), stroke: gezogen ? stilfarbe('stahl-tief') : druck,
      'stroke-width': 1.4,
    });
    const titel = svgEl('title');
    titel.textContent = gezogen ? t('ε = {eps} ‰ (Zug)', { eps: s.eps.toFixed(2) })
      : t('ε = {eps} ‰ (Druck)', { eps: s.eps.toFixed(2) });
    kreis.append(titel);
    g.append(kreis);
  }
  for (const s of b.spannglieder) {
    const [x, y] = bild([s.y, s.z]);
    g.append(mitTitel(svgEl('circle', { cx: x, cy: y, r: Math.max(2.6, (m * s.d) / 2), class: 'cad-spannglied' }),
      [t('ε = {eps} ‰ – die Dehnung des Betons an seiner Stelle', { eps: s.eps.toFixed(2) })]));
  }
  schwerpunktZeichnen(g, z, bild);
  svg.append(g);
  return el('div.diagramm-huelle', {}, [
    svg,
    legende([
      [flaeche(druck), t('Druckzone, x = {x} mm', { x: b.x.toFixed(1) })],
      [punkt(zug), t('Stab gezogen')],
      [punkt(druck, { hohl: true }), t('Stab gedrückt')],
      b.spannglieder.length ? [probe('cad-spannglied', 'stab'), t('Spannglied')] : null,
      b.d > 0 ? `d = ${b.d.toFixed(1)} mm` : null,
    ]),
  ]);
}

/**
 * Der Schubfluss: je Schubwand, wie der Nachweis sie sieht -- an ihren
 * Knoten geteilt --, ein Band und ein Pfeil in Richtung ihres Flusses, so
 * lang wie er stark ist. Eine Wand, die nicht hält, ist rot.
 */
function schubbild(daten, fall) {
  const z = daten.zeichnung;
  const s = fall.schub;
  const { m, bild } = bildrahmen(z, BREITE, HOEHE, 46);
  const svg = svgEl('svg', {
    viewBox: `0 0 ${BREITE} ${HOEHE}`, class: 'qs', xmlns: NR, role: 'img',
    'aria-label': t('Schubfluss {name}', { name: fall.name }),
  });
  const g = svgEl('g');
  polygoneZeichnen(g, z, bild);
  // Eine Wand, die nicht hält, in der Farbe ihres Stands; die übrigen in der
  // der Schubwände.
  const verfehlt = (w) => w.stand === 'verfehlt';
  for (const w of s.waende) {
    const ecken = band(w.von, w.bis, w.dicke);
    if (!ecken) continue;
    const farbe = verfehlt(w) ? urteilsfarbe(w.stand) : stilfarbe('beide');
    g.append(svgEl('path', {
      d: pfad(bild, ecken), fill: farbe, 'fill-opacity': 0.14, stroke: farbe, 'stroke-opacity': 0.6,
    }));
  }
  // Pfeillänge: der stärkste Fluss bekommt 70 px, alle anderen im Verhältnis.
  const groesster = Math.max(...s.waende.map((w) => Math.abs(w.q)), 1e-9);
  for (const w of s.waende) {
    if (Math.abs(w.q) < 1e-6 * groesster) continue;
    const [ax, ay] = bild(w.von);
    const [bx, by] = bild(w.bis);
    const lang = Math.hypot(bx - ax, by - ay) || 1;
    const richtung = [((bx - ax) / lang) * Math.sign(w.q), ((by - ay) / lang) * Math.sign(w.q)];
    const laenge = Math.min(70 * Math.abs(w.q) / groesster, lang * 0.8);
    const [mx, my] = [(ax + bx) / 2, (ay + by) / 2];
    const [x0, y0] = [mx - (richtung[0] * laenge) / 2, my - (richtung[1] * laenge) / 2];
    const [x1, y1] = [mx + (richtung[0] * laenge) / 2, my + (richtung[1] * laenge) / 2];
    const winkel = Math.atan2(richtung[1], richtung[0]);
    const spitze = (w) =>
      `${(x1 - 9 * Math.cos(winkel + w)).toFixed(1)},${(y1 - 9 * Math.sin(winkel + w)).toFixed(1)}`;
    const farbe = verfehlt(w) ? urteilsfarbe(w.stand) : stilfarbe('beide-tief');
    g.append(
      svgEl('line', { x1: x0, y1: y0, x2: x1, y2: y1, stroke: farbe, 'stroke-width': 2.2 }),
      svgEl('polygon', { points: `${x1.toFixed(1)},${y1.toFixed(1)} ${spitze(0.4)} ${spitze(-0.4)}`, fill: farbe }),
    );
    // Die Zahl quer neben dem Pfeil, auf der Seite zur Mitte des Bildes hin.
    const quer = [-richtung[1], richtung[0]];
    const zahl = text(mx + quer[0] * 14, my + quer[1] * 14 + 4, `${Math.abs(w.q).toFixed(1)}`, {
      'text-anchor': 'middle', 'font-weight': 600, fill: farbe,
      'paint-order': 'stroke', stroke: stilfarbe('flaeche'), 'stroke-width': 3,
    });
    g.append(zahl);
  }
  schwerpunktZeichnen(g, z, bild);
  svg.append(g);
  return el('div.diagramm-huelle', {}, [
    svg,
    legende([
      t('Pfeile: Schubfluss q in kN/m, in seiner Richtung'),
      // Was geneigte Spannglieder selbst tragen -- die Wände tragen den Rest.
      s.V_p == null ? null
        : t('Geneigte Spannglieder: V_p = {v} kN – die Wände tragen V_z − V_p', { v: s.V_p.toFixed(1) }),
      // Je Wand ihre ganze Kraft gegen ihren Widerstand, nicht je Meter.
      ...s.waende.map((w) => el('span', {
        style: { color: verfehlt(w) ? `var(--stand-${w.stand})` : 'inherit' },
        text: t('{name}: V_Ed = {V_Ed} kN, V_Rd = {V_Rd} kN, α_eff = {grad} (α = {alpha}°)', {
          name: w.name, V_Ed: w.V_Ed.toFixed(1), V_Rd: w.V_Rd.toFixed(1), grad: w.grad_text,
          alpha: w.alpha,
        }),
      })),
    ]),
  ]);
}

// ===========================================================================
// Interaktionsdiagramm
// ===========================================================================

function achsenwahl(kennung, achse) {
  const wahl = wahlVon(kennung);
  return wahlSchalter({
    werte: Object.entries(groessen()).map(([g, angabe]) => ({
      wert: g, beschriftung: angabe.zeichen, titel: achsentitel(angabe),
    })),
    gewaehlt: wahl[achse],
    titel: achse === 'x' ? t('Grösse auf der waagrechten Achse') : t('Grösse auf der senkrechten Achse'),
    setzen: (neu) => {
      // Steht die Grösse schon auf der anderen Achse, tauschen die beiden.
      const andere = achse === 'x' ? 'y' : 'x';
      if (wahl[andere] === neu) wahl[andere] = wahl[achse];
      wahl[achse] = neu;
      aendern();
    },
  });
}

/** Wo das Diagramm schneidet: die Achsen und der Wert der dritten Grösse. */
function schnittsteuerung(kennung, einachsig) {
  if (einachsig) {
    return el('p.qa-schnitthinweis', {
      text: t('Einachsig: M_y über N, die Nulllinie bleibt waagrecht; M_z zählt nicht.'),
    });
  }
  const wahl = wahlVon(kennung);
  const fest = festVon(wahl);
  const { einheit, schritt, zeichen } = groessen()[fest];
  return el('div.qa-schnittwahl', {}, [
    // Kein «label» um die Schalter: ein Klick auf den Text löste sonst ihre
    // erste Stellung aus.
    el('span.qa-achsenwahl', {}, [`${t('x-Achse')} `, achsenwahl(kennung, 'x')]),
    el('span.qa-achsenwahl', {}, [`${t('y-Achse')} `, achsenwahl(kennung, 'y')]),
    el('label', {}, [
      `${t('bei {zeichen} =', { zeichen })} `,
      zahlfeld({
        wert: wahl.werte[fest], schritt, leer: 0,
        titel: t('Fester Wert von {zeichen} in {einheit}; die Fläche wird dort geschnitten', { zeichen, einheit }),
        beiAenderung: (v) => { wahl.werte[fest] = v; aendern(); },
      }),
      ` ${einheit}`,
    ]),
  ]);
}

function bereich(werte, spiel = 0.08) {
  const min = Math.min(...werte);
  const max = Math.max(...werte);
  const spanne = (max - min) || 1;
  return [min - spanne * spiel, max + spanne * spiel];
}

/**
 * Das Bild: der Schnitt durch die Fläche, dazu jeder Lastfall. In dieser
 * Ebene liegt einer, wenn seine feste Grösse den Wert hat -- dann kräftig,
 * grün oder rot wie sein Nachweis. Sonst blass: er gehört zu einem anderen
 * Schnitt. Liegt auch sein Widerstand in der Ebene, zeigt ein gestrichelter
 * Weg, wie der Nachweis gemessen hat: bei N_Ed, in Richtung des Moments.
 * Zwei Momente auf den Achsen bekommen denselben Massstab.
 */
function interaktionsbild(kennung, i, faelle, x, y, einachsig) {
  const [bruchfarbe, blass] = [stilfarbe('widerstand'), stilfarbe('schrift-zart')];
  const wert = (f, g) => f.einwirkung[g];
  const punkte = i.punkte.map((p) => [p[x], p[y]]);
  // Wo geschnitten ist -- einachsig gibt es nur die eine Ebene.
  const fest = einachsig ? null : groessen()[i.fest];
  const schnitt = fest && `${fest.zeichen} = ${i.wert} ${fest.einheit}`;
  if (!punkte.length) {
    return leerzustand(fest ? t('Bei {schnitt} gibt es keinen Bruchzustand', { schnitt }) : t('Kein Bruchzustand'),
      t('Die Ebene trifft die Fläche der Widerstände nicht.'));
  }
  const passt = (f) => einachsig || Math.abs(wert(f, i.fest) - i.wert) <= IN_DER_EBENE;
  const mitWeg = (f) => passt(f) && f.widerstand
    && (einachsig || Math.abs(f.widerstand[i.fest] - i.wert) <= IN_DER_EBENE);
  // Ein Klick legt den Schnitt durch den Lastfall. Einachsig gibt es nur
  // eine Ebene, und in ihr liegen alle.
  const durchLegen = (f) => {
    if (einachsig) return;
    wahlVon(kennung).werte[i.fest] = wert(f, i.fest);
    aendern();
  };
  const alleX = [...punkte.map((q) => q[0]), ...faelle.map((f) => wert(f, x))];
  const alleY = [...punkte.map((q) => q[1]), ...faelle.map((f) => wert(f, y))];
  let rx = bereich(alleX);
  let ry = bereich(alleY);
  let breite = BREITE;
  if (x !== 'N' && y !== 'N') {
    const r = Math.max(...alleX.map(Math.abs), ...alleY.map(Math.abs)) * 1.12 || 1;
    rx = [-r, r];
    ry = [-r, r];
    breite = HOEHE + 52;
  }
  const { svg, daten: g, x: sx, y: sy } = achsenkreuz({
    breite, hoehe: HOEHE, rand: RAND,
    attribute: { class: 'mn', xmlns: NR, role: 'img', 'aria-label': t('Interaktionsdiagramm {y} über {x}', { y, x }) },
    x: { bereich: rx, teilung: {}, null: true, titel: achsentitel(groessen()[x]) },
    y: { bereich: ry, teilung: {}, null: true, titel: achsentitel(groessen()[y]) },
  });
  g.append(svgEl('polygon', {
    points: punkte.map(([a, b]) => `${sx(a).toFixed(2)},${sy(b).toFixed(2)}`).join(' '),
    fill: bruchfarbe, 'fill-opacity': 0.07, stroke: bruchfarbe, 'stroke-width': 2, 'stroke-linejoin': 'round',
  }));
  // Die blassen zuerst, damit die kräftigen obenauf liegen.
  for (const f of [...faelle].sort((a, b) => passt(a) - passt(b))) {
    const drin = passt(f);
    const kreis = bemessungspunkt(g, {
      ein: [sx(wert(f, x)), sy(wert(f, y))],
      widerstand: mitWeg(f) ? [sx(f.widerstand[x]), sy(f.widerstand[y])] : null,
      // Ein Fall ohne Einwirkung hat nichts nachzuweisen: grau, mit seinem Satz.
      farbe: drin ? urteilsfarbe(f.stand) : blass,
      name: f.name,
      titel: `${f.name}\n${einwirkungText(f, ', ')}\n`
        + (drin ? f.hinweis || `α_eff = ${f.grad_text} – ${standwort(f.stand)}`
          : t('liegt nicht in dieser Ebene ({groesse} = {wert})', { groesse: i.fest, wert: wert(f, i.fest).toFixed(1) }))
        + (einachsig ? '' : `\n${t('Klick: Schnitt durch diesen Lastfall ({groesse} = {wert})',
          { groesse: i.fest, wert: wert(f, i.fest).toFixed(1) })}`),
      deckung: drin ? 1 : 0.45,
    });
    if (!einachsig) kreis.style.cursor = 'pointer';
    kreis.addEventListener('click', () => durchLegen(f));
  }
  return el('div.diagramm-huelle', {}, [
    svg,
    legende([
      [strich(bruchfarbe, { breite: 2 }), einachsig ? t('Bruchzustände, Nulllinie waagrecht')
        : t('Bruchzustände bei {schnitt}', { schnitt })],
      ...urteilslegende(faelle.filter(passt)),
      einachsig ? null : [punkt(blass, { deckung: 0.45 }),
        t('blass: anderes {groesse} – Klick legt den Schnitt durch ihn', { groesse: i.fest })],
      faelle.some(mitWeg) ? t('– – –  Weg zum Widerstand des Nachweises') : null,
    ]),
  ]);
}

function interaktionskarte(kennung, daten, veraltet) {
  const wahl = wahlVon(kennung);
  const x = daten.einachsig ? 'M_y' : wahl.x;
  const y = daten.einachsig ? 'N' : wahl.y;
  // Die alte Fläche nur bis zur Antwort, und nur bei derselben festen
  // Grösse: nach einem Wechsel der Achsen läge sonst der Schnitt bei
  // M_z = 0 in den Achsen M_y und N (bis 2026-11-19).
  const anderer = veraltet && !daten.einachsig && daten.interaktion?.fest !== festVon(wahl);
  let bild = leerzustand(t('Kein Interaktionsdiagramm.'));
  if (anderer) bild = leerzustand(t('Der Schnitt für die neuen Achsen wird gerechnet …'));
  else if (daten.interaktion) {
    bild = interaktionsbild(kennung, daten.interaktion, daten.faelle, x, y, daten.einachsig);
  }
  return karte(t('Interaktionsdiagramm'), [
    schnittsteuerung(kennung, daten.einachsig),
    el('div', { class: veraltet ? 'ist-veraltet' : '' }, [bild]),
  ], { bild });
}

// ===========================================================================

function fallwahl(kennung, faelle, name) {
  if (faelle.length < 2) return null;
  return el('span.schalter.qa-fallwahl', { title: t('Lastfall wählen') }, faelle.map((f) => el('button.schalter-halb', {
    type: 'button', text: f.name, class: f.name === name ? 'ist-an' : '',
    on: { click: () => { ansichtVon(kennung).gezeigt = f.name; aendern(); } },
  })));
}

/**
 * Die Karten einer Analyse für den Reiter «Diagramme» -- das Panel darum
 * baut bericht.js. Fragt nach, wenn sich das Projekt oder der Schnitt seit
 * der letzten Frage geändert hat; ob sich für diese Analyse etwas geändert
 * hat, weiss der Kern.
 */
export function analyseKarten(kennung) {
  const ansicht = ansichtVon(kennung);
  const wahl = wahlVon(kennung);
  const schnitt = { fest: festVon(wahl), wert: wahl.werte[festVon(wahl)] };
  const frage = `${zustand.fassung}|${schnitt.fest}|${schnitt.wert}`;
  let eintrag = ansicht.diagramme;
  if (!eintrag || eintrag.frage !== frage) {
    // Nur der Schnitt geändert: gleich fragen -- gerechnet ist schon alles.
    const nurSchnitt = eintrag?.fassung === zustand.fassung;
    const alt = eintrag?.daten || eintrag?.alt || null;
    eintrag = {
      frage, fassung: zustand.fassung, schnitt, daten: null, alt, fehler: null, uhr: null,
    };
    ansicht.diagramme = eintrag;
    anfordern(kennung, eintrag, nurSchnitt ? 80 : 600);
  }
  const daten = eintrag.daten || eintrag.alt;
  if (eintrag.fehler) {
    return [karte(null, [el('p.hinweis.hinweis-warnung', { text: eintrag.fehler })])];
  }
  if (!daten) return [karte(null, [leerzustand(t('Diagramme werden gerechnet …'))])];
  const veraltet = !eintrag.daten;
  const umriss = querschnittbild(daten.zeichnung);
  const querschnitt = karte(t('Querschnitt'), [umriss],
    { bild: umriss.querySelector('svg'), klasse: veraltet ? 'ist-veraltet' : '' });
  if (daten.ohne_diagramm) return [querschnitt, karte(null, [leerzustand(daten.ohne_diagramm)])];
  const interaktion = interaktionskarte(kennung, daten, veraltet);
  if (!daten.faelle.length) {
    return [querschnitt, interaktion, karte(t('Lastfall'), [leerzustand(t('Kein Lastfall.'))])];
  }

  const gewaehlt = daten.faelle.find((f) => f.name === ansicht.gezeigt) || daten.faelle[0];
  const bildkarte = (titel, bild) => karte(`${titel} – ${gewaehlt.name}`, [bild],
    { bild, klasse: veraltet ? 'ist-veraltet' : '' });
  // Die Wahl des Falls gilt für die Bilder darunter -- über die ganze Breite.
  const kopf = karte(t('Lastfall'), [
    el('div.qa-fallkopf', {}, [
      fallwahl(kennung, daten.faelle, gewaehlt.name),
      el('span', {
        // Einachsig zählt M_z nicht (`schnittsteuerung`).
        text: einwirkungText(gewaehlt, ' · ', daten.einachsig ? 'M_z' : null)
          + (daten.laengszug ? ` ${t('(mit Längszugkraft)')}` : ''),
      }),
      veraltet ? el('span.qa-nachfuehren', { text: t('wird nachgeführt …') }) : null,
    ]),
  ], { klasse: 'ist-breit' });
  return [
    querschnitt,
    interaktion,
    kopf,
    // Ohne Bild sagt die Karte, warum -- bis 2026-11-19 fehlte sie still. Den
    // Schubfluss zeigt sie nur, wo der Kern etwas zu sagen hat: ohne
    // Schubwand und ohne Querkraft ist Schub kein Thema.
    gewaehlt.bruch ? bildkarte(t('Bruchzustand'), bruchbild(daten, gewaehlt))
      : bildkarte(t('Bruchzustand'), leerzustand(gewaehlt.ohne_bruch || t('Kein Bruchzustand.'))),
    gewaehlt.schub ? bildkarte(t('Schubfluss'), schubbild(daten, gewaehlt))
      : gewaehlt.ohne_schub ? bildkarte(t('Schubfluss'), leerzustand(gewaehlt.ohne_schub)) : null,
  ].filter(Boolean);
}
