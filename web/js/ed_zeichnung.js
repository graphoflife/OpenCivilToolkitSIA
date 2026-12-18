/**
 * ed_zeichnung.js -- der Erddruck auf eine Wand als Bild, und die Bilder der Neigungen.
 *
 * Ein Schnitt quer zur Wand, je Meter: die Wand, rechts von ihr der Boden bis
 * zum Gelände, das an ihrem Kopf beginnt und unter β ansteigt. Die Schichten
 * liegen waagrecht untereinander, je in der Farbe ihres Bodens -- zwei
 * Schichten aus demselben Boden in derselben, wie in der Böschung --, die
 * oberste reicht bis zum Gelände. Darauf die Auflast, gestrichelt der
 * Grundwasserspiegel. Links von der Wand die Druckfigur über die Tiefe, je
 * Strecke des Kerns: der Erddruck waagrecht, heller, was die veränderliche
 * Auflast dazugibt, aussen daran der Wasserdruck. Im Boden die
 * Resultierenden, charakteristisch, je ein Pfeil unter ihrer Neigung bis zu
 * ihrem Angriffspunkt an der Wand, und der Gleitkeil aus seinen Ecken --
 * ein- und ausblendbar, beim erhöhten aktiven Erddruck gestrichelt. Wo es
 * keinen gibt, beim Ruhedruck, sagt es das Bild an seiner Stelle.
 *
 * Wand, Gelände, Schichten, Wasserspiegel und Auflast kommen aus dem Eintrag,
 * wie sie eingegeben sind -- so steht die Wand auch da, bevor sie gerechnet
 * ist --, Druckfigur, Kräfte, Keil, Hinweise und Legende aus der Lösung
 * (opencivil/web/erddruckdaten.py). Gerechnet wird hier nichts. Die Längen
 * sind massstäblich, die Dicke der Wand nicht: sie steht als Band da.
 */

import {
  hakenSchalter, karte, materialname, meldungshinweise,
} from './bausteine.js';
import { el, leerzustand, svgEl, wegDurch } from './dom.js';
import {
  BREITE, bogen, lagen, legende, linie, pfeil, text, textzeile, wasserzeichen, zahl, zeichenteile,
} from './gb_skizze.js';
import { t } from './sprache.js';
import {
  aendern, ansichtVon, eintragVon, feldangabe, katalog, materialien, stellungWort, zustand,
} from './zustand.js';

const RAND = 16;
/** Von links: das Mass H, die Zahlen der Druckfigur, sie selbst, der Abstand zur Wand, die Wand -- in px. */
const MASS = 26;
const ZAHLEN = 40;
const FIGUR = 150;
const ABSTAND = 16;
const WAND = 12;
/** Oben Platz für die Auflast und ihre Zahl, unten unter dem Fuss, in px. */
const OBEN = 52;
const UNTEN = 20;
/** So hoch wird die Wand gezeichnet, wo die Breite reicht, in px. */
const HOEHE = 380;
/** So lang wird der Pfeil einer Resultierenden, in px. */
const PFEIL = 74;
/** So viele Farben haben die Böden (`bo-schicht ist-farbe-…`). */
const FARBEN = 6;
/** So viele Zeichen hat eine Zeile, wo ein Satz im Bild steht. */
const ZEILE = 34;
/**
 * So breit steht ein Zeichen im Bild, in px: die Schrift ist JetBrains Mono,
 * mit der Seite geliefert, jedes Zeichen gleich breit -- bei 13 px im Browser
 * gemessen 7.09, im Index (10 px) 5.45.
 */
const ZEICHEN = 7.1;
const ZEICHEN_INDEX = 5.5;
const GRAD = Math.PI / 180;

// ===========================================================================
// Der Massstab
// ===========================================================================

/**
 * Wie das Bild die Wand legt: x waagrecht ab dem Kopf in den Boden, z ab
 * dem Kopf lotrecht nach unten, beides in m, wie im Kern. Breit genug für
 * den Keil und mindestens 1.2 H, hoch bis zum Gelände am rechten Rand.
 */
function massstab(e, d) {
  const H = Math.max(e.H, 0.1);
  const tanA = Math.tan(e.alpha * GRAD);
  const tanB = Math.tan(e.beta * GRAD);
  const xMin = Math.min(0, -H * tanA);
  const keil = Math.max(0, ...(d?.keil?.ecken || []).map(([x]) => x));
  const xMax = Math.max(1.2 * H, 1.08 * keil, 1);
  const x0 = RAND + MASS + ZAHLEN + FIGUR + ABSTAND + WAND;
  const rechts = BREITE - RAND;
  const gelaende = (x) => -x * tanB;
  const k = Math.min((rechts - x0) / (xMax - xMin), HOEHE / (H - Math.min(0, gelaende(xMax))));
  const xEnde = xMin + (rechts - x0) / k;
  // Steigt das Gelände steil, wird das Bild nicht beliebig hoch.
  const zOben = Math.max(Math.min(0, gelaende(xEnde)), H - (1.5 * HOEHE) / k);
  const px = (x) => x0 + (x - xMin) * k;
  const py = (z) => RAND + OBEN + (z - zOben) * k;
  return {
    H, tanA, tanB, xMin, xEnde, zOben, k, x0, rechts, px, py, gelaende,
    /** Wo die Wand den Boden berührt, in der Tiefe z: x in m. */
    wand: (z) => -z * tanA,
    hoehe: Math.round(py(H) + UNTEN + RAND),
  };
}

/** Was von einem Vieleck dort liegt, wo `f` nicht negativ ist -- `f` linear in [x, z]. */
function abschneiden(punkte, f) {
  const heraus = [];
  punkte.forEach((p, i) => {
    const q = punkte[(i + 1) % punkte.length];
    const [fp, fq] = [f(p), f(q)];
    if (fp >= 0) heraus.push(p);
    if ((fp >= 0) !== (fq >= 0)) {
      const s = fp / (fp - fq);
      heraus.push([p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])]);
    }
  });
  return heraus;
}

/** Der Boden zwischen den Tiefen `zo` und `zu`: unter dem Gelände, hinter der Wand, im Bild. */
function imBoden(m, zo, zu) {
  const streifen = [[m.xMin - 1, zo], [m.xEnde, zo], [m.xEnde, zu], [m.xMin - 1, zu]];
  return [
    ([x, z]) => z - m.gelaende(x),
    ([x, z]) => x - m.wand(z),
    ([, z]) => z - m.zOben,
    ([, z]) => m.H - z,
  ].reduce((punkte, f) => abschneiden(punkte, f), streifen);
}

/** Wie weit eine waagrechte Linie in der Tiefe z von der Wand an im Boden liegt: x in m. */
function bisGelaende(m, z) {
  return m.tanB < 0 ? Math.min(m.xEnde, z / -m.tanB) : m.xEnde;
}

/** Ein Satz im Bild, in Zeilen zu höchstens `zeichen` Zeichen -- umbrochen nur an Leerzeichen. */
function umbrochen(satz, zeichen) {
  const zeilen = [];
  for (const wort of satz.split(' ')) {
    const letzte = zeilen[zeilen.length - 1];
    if (letzte !== undefined && `${letzte} ${wort}`.length <= zeichen) zeilen[zeilen.length - 1] = `${letzte} ${wort}`;
    else zeilen.push(wort);
  }
  return zeilen;
}

// ===========================================================================
// Die Situation
// ===========================================================================

/** Die Farbe einer Schicht: die ihres Bodens, nach seiner Stelle unter den Böden -- ohne Boden grau. */
function farbe(schicht) {
  const i = materialien('boden').findIndex((b) => b.kennung === schicht.boden);
  return i < 0 ? 'ed-schicht-ohne' : `bo-schicht ist-farbe-${i % FARBEN}`;
}

/** Der Boden einer Schicht und wie er trägt: «Kies, sandig, drainiert» -- ohne Boden das Wort des Felds. */
function bodenzeile(s) {
  const boden = materialname('boden', s.boden) || feldangabe('erddruckschicht', 'boden').keines;
  return [`${boden}, ${stellungWort(katalog('verhalten'), s.verhalten)}`];
}

/**
 * Der Schnitt: Schichten, Gelände, Wand, Auflast, Grundwasser, Keil,
 * Druckfigur und Resultierende. `d` ist, was der Kern dazu sagt, oder
 * nichts, solange nicht gerechnet ist; `mitKeil`, ob der Keil zu sehen ist.
 */
function situationsbild(e, d, mitKeil) {
  const m = massstab(e, d);
  const { px, py } = m;
  const svg = svgEl('svg', {
    viewBox: `0 0 ${BREITE} ${m.hoehe}`, class: 'gb-bild', role: 'img',
    'aria-label': t('Erddruck auf die Wand {name}', { name: e.name }),
  });
  const zeichne = (...teile) => svg.append(...teile.filter(Boolean));
  const punkt = ([x, z]) => [px(x), py(z)];
  const vieleck = (punkte, klasse) => (punkte.length >= 3
    ? svgEl('path', { d: `${wegDurch(punkte.map(punkt))} Z`, class: klasse }) : null);
  const gerechnet = Boolean(d?.gerechnet);

  // -- Die Schichten, in der Farbe ihres Bodens, und ihre Grenzen -----------
  const schichten = lagen(e.schichten).filter(({ z_o: zo }) => zo < m.H);
  schichten.forEach(({ schicht, z_o: zo, z_u: zu }, i) => {
    zeichne(vieleck(imBoden(m, i ? zo : m.zOben, Math.min(zu, m.H)), farbe(schicht)));
  });
  schichten.slice(0, -1).forEach(({ z_u: zu }) => {
    if (zu > 0 && zu < m.H) zeichne(linie([punkt([m.wand(zu), zu]), punkt([bisGelaende(m, zu), zu])], 'ed-grenze'));
  });

  // -- Der Gleitkeil, hinter allem anderen ----------------------------------
  const keil = gerechnet && mitKeil ? d.keil : null;
  if (keil) {
    zeichne(vieleck(keil.ecken, 'ed-keil'),
      linie(keil.ecken.slice(1).map(punkt), keil.gestrichelt ? 'ed-gleitflaeche ist-gestrichelt' : 'ed-gleitflaeche'));
  }

  // -- Das Gelände, die Wand als Band ---------------------------------------
  let ende = [m.xEnde, m.gelaende(m.xEnde)];
  if (ende[1] < m.zOben) ende = [-m.zOben / m.tanB, m.zOben];
  if (ende[1] > m.H) ende = [m.H / -m.tanB, m.H];
  const [kopf, fuss] = [punkt([0, 0]), punkt([m.wand(m.H), m.H])];
  zeichne(
    linie([kopf, punkt(ende)], 'gb-gelaende'),
    svgEl('path', {
      d: `${wegDurch([[kopf[0] - WAND, kopf[1]], kopf, fuss, [fuss[0] - WAND, fuss[1]]])} Z`,
      class: 'gb-fundament',
    }),
  );

  // -- Die Auflast: Pfeile auf das Gelände, darüber ihre Zahl ---------------
  const einheit = (feld) => feldangabe('erddruck', feld).einheit;
  const lasten = [['G', e.q_G], ['Q', e.q_Q]].filter(([, q]) => q > 0);
  if (lasten.length) {
    const n = Math.max(3, Math.min(12, Math.round((punkt(ende)[0] - kopf[0]) / 40)));
    for (let i = 0; i < n; i += 1) {
      const x = ende[0] * (i + 0.5) / n;
      const [xp, yp] = punkt([x, m.gelaende(x)]);
      zeichne(pfeil([xp, yp - 22], [xp, yp - 1], 'gb-auflast'));
    }
    const teile = lasten.flatMap(([index], i) => [i ? ' + q' : 'q', { unten: index }]);
    const [xp, yp] = punkt(ende);
    zeichne(text(xp - 4, yp - 28,
      [...teile, ` = ${lasten.map(([, q]) => zahl(q, 1)).join(' + ')} ${einheit('q_G')}`],
      { anker: 'end', klasse: 'gb-lasttext' }));
  }

  // -- Das Grundwasser, gestrichelt, wo es hinter der Wand steht ------------
  if (e.grundwasser === 'mit' && e.t_w >= 0 && e.t_w <= m.H) {
    const [von, bis] = [punkt([m.wand(e.t_w), e.t_w]), punkt([bisGelaende(m, e.t_w), e.t_w])];
    if (bis[0] - von[0] > 20) {
      zeichne(linie([von, bis], 'gb-wasser'), wasserzeichen([von[0] + 0.55 * (bis[0] - von[0]), von[1]], t('GW')));
    }
  }

  // -- Die Höhe H links, über die ganze Wand --------------------------------
  const basis = m.x0 - WAND - ABSTAND;
  const xMass = RAND + MASS - 12;
  const mitte = (py(0) + py(m.H)) / 2;
  zeichne(
    linie([[xMass - 5, py(0)], [basis, py(0)]], 'gb-masshilfe'),
    linie([[xMass - 5, py(m.H)], [basis, py(m.H)]], 'gb-masshilfe'),
    pfeil([xMass, mitte], [xMass, py(0)], 'gb-masspfeil'),
    pfeil([xMass, mitte], [xMass, py(m.H)], 'gb-masspfeil'),
    text(xMass - 5, mitte, [`H = ${zahl(e.H, 2)} ${einheit('H')}`], { anker: 'middle', klasse: 'gb-masstext', drehung: 90 }),
  );

  // -- Die Druckfigur links, je Strecke -------------------------------------
  const strecken = gerechnet ? d.strecken : [];
  const aussen = (s, i) => s.e[i] + s.e_q[i] + s.w[i];
  const groesste = Math.max(1e-9, ...strecken.flatMap((s) => [0, 1].map((i) => Math.abs(aussen(s, i)))));
  const fx = (wert) => basis - (wert * FIGUR) / groesste;
  for (const s of strecken) {
    const [y1, y2] = [py(s.oben), py(s.unten)];
    const schicht = (innen, ausser, klasse) => (Math.max(...[0, 1].map((i) => Math.abs(ausser[i] - innen[i]))) > 1e-9
      ? svgEl('path', {
        d: `${wegDurch([[fx(innen[0]), y1], [fx(ausser[0]), y1], [fx(ausser[1]), y2], [fx(innen[1]), y2]])} Z`,
        class: `ed-figur ${klasse}`,
      }) : null);
    const mitAuflast = [0, 1].map((i) => s.e[i] + s.e_q[i]);
    zeichne(
      schicht([0, 0], s.e, 'ed-figur-erddruck'),
      schicht(s.e, mitAuflast, 'ed-figur-auflast'),
      schicht(mitAuflast, [0, 1].map((i) => aussen(s, i)), 'ed-figur-wasser'),
    );
  }
  if (strecken.length) {
    zeichne(
      linie([[basis, py(0)], [basis, py(m.H)]], 'ed-umriss'),
      linie([[basis, py(strecken[0].oben)],
        ...strecken.flatMap((s) => [[fx(aussen(s, 0)), py(s.oben)], [fx(aussen(s, 1)), py(s.unten)]]),
        [basis, py(strecken[strecken.length - 1].unten)]], 'ed-umriss'),
    );
  }
  // Die Zahlen an den Enden der Strecken, je Tiefe einmal -- wo die Figur
  // springt, beide: die obere über der Linie, die untere darunter.
  let zuletzt = { y: -Infinity, wert: NaN };
  let belegt = -Infinity;
  for (const s of strecken) {
    for (const i of [0, 1]) {
      const [y, wert] = [py(i ? s.unten : s.oben), aussen(s, i)];
      const gleich = Math.abs(y - zuletzt.y) < 0.5 && Math.abs(wert - zuletzt.wert) < 0.05;
      zuletzt = { y, wert };
      const yText = i ? y - 3 : y + 11;
      if (gleich || Math.abs(wert) < 0.05 || yText - belegt < 11) continue;
      zeichne(text(fx(wert) - 4, yText, [zahl(wert, 1)], { anker: 'end', klasse: 'gb-masstext' }));
      belegt = yText;
    }
  }

  // -- Die Resultierenden, je ein Pfeil bis zu ihrem Angriffspunkt ----------
  for (const f of gerechnet ? d.kraefte : []) {
    const l = Math.hypot(f.h, f.v);
    if (l < 1e-9) continue;
    const ziel = punkt([m.wand(f.z), f.z]);
    const von = [ziel[0] + (f.h / l) * PFEIL, ziel[1] - (f.v / l) * PFEIL];
    const wasser = f.art === 'wasser';
    const zeilen = [[...zeichenteile(f.zeichen_h), ` = ${zahl(f.h, 1)} kN/m`],
      f.zeichen_v && Math.abs(f.v) >= 0.05 ? [...zeichenteile(f.zeichen_v), ` = ${zahl(f.v, 1)} kN/m`] : null]
      .filter(Boolean);
    const unten = wasser ? 16 : -8 - 15 * (zeilen.length - 1);
    zeichne(
      pfeil(von, ziel, wasser ? 'gb-kraft ed-wasserkraft' : 'gb-kraft gb-resultierende'),
      svgEl('circle', { cx: ziel[0].toFixed(1), cy: ziel[1].toFixed(1), r: 3, class: 'ed-angriff' }),
      ...zeilen.map((teile, j) => text(von[0] + 4, von[1] + unten + 15 * j, teile,
        { klasse: wasser ? 'ed-wassertext' : 'gb-krafttext' })),
    );
  }

  // -- Die Schichten beschriftet, am rechten Rand ---------------------------
  // Jede Zeile steht ganz unter dem Gelände: steigt es an, liegt es am linken
  // Ende einer Zeile tiefer als am Rand -- dort misst sie ihren Platz. Bis
  // 2026-12-18 galt der Rand allein, und der Anfang der Zeilen stand in der Luft.
  const xBei = (p) => m.xMin + (p - m.x0) / m.k;
  const breite = (teile) => [].concat(teile).reduce((summe, teil) => summe
    + (typeof teil === 'object' ? teil.unten.length * ZEICHEN_INDEX : teil.length * ZEICHEN), 0);
  schichten.forEach(({ schicht, z_o: zo, z_u: zu }, i) => {
    const lage = (zeilen) => Math.max(py(Math.max(i ? zo : m.zOben, m.gelaende(m.xEnde), m.zOben)),
      ...zeilen.map((teile, j) => py(m.gelaende(xBei(m.rechts - 6 - breite(teile)))) - 14 * j));
    const alle = [[schicht.name], [`d = ${zahl(schicht.d, 2)} ${einheit('H')}`], bodenzeile(schicht)];
    const dicke = py(Math.min(zu, m.H)) - lage(alle);
    const zeilen = dicke >= 50 ? alle : dicke >= 36 ? [alle[0], alle[2]] : dicke >= 18 ? [alle[0]] : [];
    const oben = lage(zeilen);
    zeilen.forEach((teile, j) => zeichne(text(m.rechts - 6, oben + 16 + 14 * j, teile,
      { anker: 'end', klasse: j ? 'gb-zart' : 'sz-name' })));
  });

  // -- Ohne Keil sagt es das Bild, wo er stünde -----------------------------
  if (gerechnet && !d.keil && d.ohne_keil) {
    const z = 0.15 * m.H;
    umbrochen(d.ohne_keil, ZEILE).forEach((zeile, j) => zeichne(
      text(px(m.wand(z)) + 14, py(z) + 15 * j, [zeile], { klasse: 'ed-ohne-keil' }),
    ));
  }
  return svg;
}

/** Die Zeilen unter dem Bild aus dem Kern -- oder, dass noch nicht gerechnet ist. */
function legendeVon(d) {
  return legende(d?.gerechnet ? d.legende : [textzeile(t('Noch nicht gerechnet.'))]);
}

/**
 * Die Karte eines Erddrucks im Reiter «Diagramme»: die Situation, im Kopf
 * der Schalter des Gleitkeils, wo es einen gibt, darunter die Legende und
 * die Hinweise des Kerns. Das Panel darum baut bericht.js.
 */
export function erddruckKarten(kennung) {
  const e = eintragVon(kennung);
  if (!e) return [];
  const d = zustand.loesung?.zeichendaten?.[kennung];
  // Ob der Keil zu sehen ist, ist Ansichtssache (`ansichtVon`) -- zu Beginn ja.
  const ansicht = ansichtVon(kennung);
  const mitKeil = ansicht.keil !== false;
  const schalter = d?.gerechnet && d.keil ? el('span.kurvenschalter', {}, [
    hakenSchalter(mitKeil, (an) => {
      ansicht.keil = an;
      aendern();
    }, t('Gleitkeil')),
    el('span', { text: t('Gleitkeil') }),
  ]) : null;
  const bild = situationsbild(e, d, mitKeil);
  return [karte(t('Situation'), [
    el('div.gb-bildhuelle', {}, [bild]),
    legendeVon(d),
    ...meldungshinweise(d?.meldungen),
  ], { bild, zusatz: schalter, klasse: 'ist-breit' })];
}

/**
 * Was die Zusammenfassung über den Kennzahlen des Kerns zeigt: die Hinweise
 * zur Wand, wo es welche gibt, sonst nichts -- die Bemessungswerte stehen in
 * den Kennzahlen. Solange nicht gerechnet ist, sagt sie es.
 */
export function erddruckUebersicht(kennung) {
  const d = zustand.loesung?.zeichendaten?.[kennung];
  if (!d) return [karte(null, [leerzustand(t('Noch nicht gerechnet.'))])];
  const hinweise = meldungshinweise(d.meldungen);
  return hinweise.length ? [karte(null, hinweise)] : [];
}

// ===========================================================================
// Die Bilder der Neigungen
// ===========================================================================

/**
 * Was eine positive Neigung heisst, als Bild im Fenster ihres Felds: `alpha`
 * die Wand, deren Kopf über den Boden hängt, gegen die Lotrechte; `beta` das
 * Gelände, das von der Wand weg ansteigt, gegen die Waagrechte. Immer
 * dasselbe Bild, nicht die Zahl des Eintrags: bei null sähe man nicht, in
 * welche Richtung sie zählt.
 */
export function neigungsbild(winkel) {
  const svg = svgEl('svg', {
    viewBox: '0 0 220 116', class: 'ed-neigung', role: 'img',
    'aria-label': winkel === 'alpha' ? 'α > 0' : 'β > 0',
  });
  const zeichne = (...teile) => svg.append(...teile.filter(Boolean));
  const flaeche = (punkte, klasse) => svgEl('path', { d: `${wegDurch(punkte)} Z`, class: klasse });
  if (winkel === 'alpha') {
    // Die Wand, deren Kopf um α über den Boden hängt: die Lotrechte am Fuss gestrichelt.
    const [fuss, kopf] = [[92, 106], [114, 22]];
    const richtung = Math.atan2(kopf[1] - fuss[1], kopf[0] - fuss[0]);
    const mitte = (-Math.PI / 2 + richtung) / 2;
    zeichne(
      flaeche([fuss, kopf, [212, 22], [212, 106]], 'bo-schicht ist-farbe-0'),
      flaeche([[fuss[0] - WAND, fuss[1]], fuss, kopf, [kopf[0] - WAND, kopf[1]]], 'gb-fundament'),
      linie([kopf, [212, 22]], 'gb-gelaende'),
      linie([fuss, [fuss[0], 30]], 'gb-hilfslinie'),
      bogen(fuss, 50, -Math.PI / 2, richtung),
      text(fuss[0] + 58 * Math.cos(mitte) + 4, fuss[1] + 58 * Math.sin(mitte) + 4, ['α > 0'], { klasse: 'ed-winkeltext' }),
    );
  } else {
    // Das Gelände, das um β von der Wand weg ansteigt: die Waagrechte am Kopf gestrichelt.
    const [kopf, ende] = [[58, 52], [212, 14]];
    const richtung = Math.atan2(ende[1] - kopf[1], ende[0] - kopf[0]);
    zeichne(
      flaeche([kopf, ende, [212, 106], [58, 106]], 'bo-schicht ist-farbe-0'),
      flaeche([[kopf[0] - WAND, 106], [kopf[0], 106], kopf, [kopf[0] - WAND, kopf[1]]], 'gb-fundament'),
      linie([kopf, ende], 'gb-gelaende'),
      linie([kopf, [176, kopf[1]]], 'gb-hilfslinie'),
      bogen(kopf, 92, 0, richtung),
      text(kopf[0] + 100, kopf[1] - 6, ['β > 0'], { klasse: 'ed-winkeltext' }),
    );
  }
  return svg;
}
