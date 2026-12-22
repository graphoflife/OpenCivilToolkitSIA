/**
 * sm_zeichnung.js -- der Schnitt durch eine Stützmauer.
 *
 * Links das Gelände vorn, rechts der Boden hinter der Mauer, der mit β
 * steigt; die Schichten liegen waagrecht, je in der Farbe ihres Bodens wie
 * beim Erddruck. Darin die Mauer, das Grundwasser, die Auflast und was am
 * Kopf wirkt, und die Bewehrung. Die Gewichte als Pfeile, wo sie angreifen;
 * am Ende der Fussplatte gestrichelt die gedachte Ebene mit der Druckfigur
 * des Erddrucks, bei der Schwergewichtsmauer steht sie an ihrer Rückseite; unter der Sohle die Pressung des gewählten Falls mit ihrer
 * Resultierenden.
 *
 * Mauer, Gelände, Schichten, Wasserspiegel und Lasten kommen aus dem
 * Eintrag, wie sie eingegeben sind -- so steht die Mauer auch da, bevor sie
 * gerechnet ist --, Bewehrung, Gewichte, Druckfigur, Pressung und Legende aus der
 * Lösung (opencivil/web/stuetzmauerdaten.py). Gerechnet wird hier nichts.
 * Gezeichnet wird in m, Längen und Höhen im selben Massstab: x ab der
 * Vorderkante der Sohle nach hinten, z ab der Oberkante der Mauer nach
 * unten. Pressung und Druckfigur sind in px, die grösste aller Fälle immer
 * gleich gross -- so lassen sich die Fälle vergleichen.
 */

import { karte, meldungshinweise, wahlSchalter } from './bausteine.js';
import { el } from './dom.js';
import { abschneiden, bodenfarbe } from './ed_zeichnung.js';
import {
  BREITE, bildflaeche, lagen, legende, linie, mass, pfeil, staebe, text, textzeile, vieleck, wasserzeichen,
  zahl, zeichenteile,
} from './gb_skizze.js';
import { t } from './sprache.js';
import {
  aendern, ansichtVon, eintragVon, feldangabe, materialien, zustand,
} from './zustand.js';

const RAND = 16;
/** Links die Masse H und t, rechts neben der Ebene Platz für Druckfigur, Zahlen und Namen der Schichten, in px. */
const LINKS = 100;
const RECHTS = 250;
/** So breit wird die Druckfigur, so hoch die Pressung, in px. */
const FIGUR = 84;
const DRUCK = 60;
/** So hoch wird die Mauer höchstens, in px. */
const HOEHE = 380;
/** Über der Mauer Platz für die Auflast und die Last am Kopf, in px. */
const OBEN = 52;
/** So lang ist der Pfeil eines Gewichts, in px. */
const PFEIL = 30;

/**
 * Die Mauer in m, je Bauart: `xV` und `xR`, wo die Masszahlen unten teilen --
 * `xR` ist auch die Rückseite an der Oberkante --, die Breite `B`, wo ihre
 * Vorderseite im Boden steht (`vorn`) und wo der Erddruck wirkt (`flaeche`), je in der Tiefe z,
 * der `umriss`, wie hoch je Gewicht sein Pfeil steht -- im Körper, damit man
 * sieht, welcher es ist -- und die `masse` unten.
 */
const BAUARTEN = {
  winkel(e, H) {
    const [xV, xR, zF] = [e.l_V, e.l_V + e.d_u, H - e.h_F];
    const B = xR + e.l_H;
    return {
      B, xV, xR,
      vorn: () => xV,
      flaeche: () => B,
      umriss: [[xR - e.d_o, 0], [xR, 0], [xR, zF], [B, zF], [B, H], [0, H], [0, zF], [xV, zF]],
      hoehen: { G_W: 0.35 * zF, G_F: (zF + H) / 2, G_B: 0.6 * zF, G_V: (H - e.t + zF) / 2 },
      masse: [[0, xV, 'l_V'], [xR, B, 'l_H']],
    };
  },
  gewicht(e, H) {
    const [xV, xR] = [e.a_V, e.a_V + e.d_o];
    const B = xR + e.a_H;
    return {
      B, xV, xR,
      vorn: (z) => e.a_V * (1 - z / H),
      flaeche: (z) => xR + (e.a_H * z) / H,
      umriss: [[xV, 0], [xR, 0], [B, H], [0, H]],
      hoehen: { G_M: 0.6 * H, G_V: H - e.t / 2 },
      masse: [[0, xV, 'a_V'], [Math.min(xR, B), Math.max(xR, B), 'a_H']],
    };
  },
};

/** Die Mauer mit ihrem Gelände -- und der Massstab, der sie ins Bild legt. */
function massstab(e) {
  const H = Math.max(e.H, 0.1);
  const mauer = BAUARTEN[e.bauart](e, H);
  const { B, xR } = mauer;
  const hinten = Math.max(xR, B);
  const tanB = Math.tan((e.beta * Math.PI) / 180);
  const vorn = Math.max(0.3 * B, 0.5);
  const k = Math.min((BREITE - LINKS - RECHTS - RAND) / (vorn + hinten), HOEHE / (H + (hinten - xR) * tanB));
  const x0 = LINKS + vorn * k;
  const xEnde = (BREITE - RAND - x0) / k;
  const gelaende = (x) => -(x - xR) * tanB;
  // Steigt das Gelände steil, wird das Bild nicht beliebig hoch.
  const zOben = Math.max(gelaende(xEnde), gelaende(B) - 0.35 * H);
  const y0 = RAND + OBEN - zOben * k;
  return {
    ...mauer, H, k, x0, xEnde, xLinks: (LINKS - x0) / k, zOben, gelaende, tanB,
    // Bis hierher reicht der Boden vor und unter der Mauer; lehnt sie sich an
    // den Boden, beginnt der hinter ihr schon unter ihrer Rückseite.
    xS: Math.min(xR, B),
    zVorn: H - e.t,
    px: (x) => x0 + x * k,
    py: (z) => y0 + z * k,
  };
}

/** Wo in der Höhe der Pfeil eines Gewichts steht; der Keil über der Oberkante hängt am Gelände. */
const hoeheVon = (zeichen, m) => m.hoehen[zeichen] ?? 0.5 * (zeichen === 'G_K' ? m.gelaende(m.B) : m.H);

/**
 * Der Schnitt. `d` ist, was der Kern dazu sagt, oder nichts, solange nicht
 * gerechnet ist; `fall` der gewählte Sohlfall.
 */
function schnittbild(e, d, fall) {
  const m = massstab(e);
  const { px, py } = m;
  const punkt = ([x, z]) => [px(x), py(z)];
  const [xl, xr] = [m.xLinks, m.xEnde];
  const tief = m.H + (DRUCK + 24) / m.k;
  const unten = py(m.H) + DRUCK + 78;
  const [svg, zeichne] = bildflaeche(Math.round(unten + RAND), t('Schnitt durch die Stützmauer {name}', { name: e.name }));
  const einheit = (feld) => feldangabe('stuetzmauer', feld).einheit;

  // -- Die Schichten: hinten bis zum Gelände, vorn bis zum Gelände vorn; die
  //    Mauer liegt darüber. ------------------------------------------------
  const schichten = lagen(e.schichten).filter(({ z_o: zo }) => zo < tief);
  schichten.forEach(({ schicht, z_o: zo, z_u: zu }, i) => {
    const [o, u] = [i ? zo : m.zOben, Math.min(zu, tief)];
    const hinten = [
      ([x, z]) => z - m.gelaende(x),
    ].reduce(abschneiden, [[m.xR, o], [xr, o], [xr, u], [m.xR, u]]);
    const ov = Math.max(zo, m.zVorn);
    const vorn = u > ov ? [[xl, ov], [m.xS, ov], [m.xS, u], [xl, u]] : [];
    const unter = m.xS < m.xR ? [[m.xS, zo], [m.xR, zo], [m.xR, u], [m.xS, u]] : [];
    for (const teil of [hinten, vorn, unter]) {
      if (teil.length >= 3) zeichne(vieleck(teil.map(punkt), bodenfarbe(schicht)));
    }
    if (zu < tief) {
      zeichne(linie([punkt([m.xS, zu]), punkt([xr, zu])], 'ed-grenze'),
        zu > m.zVorn ? linie([punkt([xl, zu]), punkt([m.xS, zu])], 'ed-grenze') : null);
    }
  });

  // -- Gelände, Grundwasser und Mauer --------------------------------------
  const ende = m.gelaende(xr) < m.zOben ? [m.xR - m.zOben / m.tanB, m.zOben] : [xr, m.gelaende(xr)];
  zeichne(
    linie([punkt([m.xR, 0]), punkt(ende)], 'gb-gelaende'),
    linie([punkt([xl, m.zVorn]), punkt([m.vorn(m.zVorn), m.zVorn])], 'gb-gelaende'),
  );
  if (e.grundwasser === 'mit') {
    const zv = m.zVorn + e.t1;
    if (e.t_w < tief) {
      zeichne(linie([punkt([m.xS, e.t_w]), punkt([xr, e.t_w])], 'gb-wasser'),
        wasserzeichen([px(m.xR) + 0.3 * Math.max(px(m.B) - px(m.xR), 0) + 12, py(e.t_w)], t('GW')));
    }
    if (zv < tief) {
      zeichne(linie([punkt([xl, zv]), punkt([zv < m.H ? m.vorn(zv) : m.xS, zv])], 'gb-wasser'),
        wasserzeichen([px(xl) + 14, py(zv)], t('GW')));
    }
  }
  zeichne(vieleck(m.umriss.map(punkt), 'gb-fundament'), ...staebe(d?.bewehrung || [], punkt, m.k));

  // -- Die Auflast auf dem Gelände, darüber ihre Zahl -----------------------
  const lasten = [['G', e.q_G], ['Q', e.q_Q]].filter(([, q]) => q > 0);
  if (lasten.length) {
    const n = Math.max(3, Math.round((px(ende[0]) - px(m.xR)) / 42));
    for (let i = 0; i < n; i += 1) {
      const x = m.xR + ((ende[0] - m.xR) * (i + 0.5)) / n;
      const [xp, yp] = punkt([x, m.gelaende(x)]);
      zeichne(pfeil([xp, yp - 20], [xp, yp - 1], 'gb-auflast'));
    }
    const [xp, yp] = punkt(ende);
    zeichne(text(xp - 4, yp - 26, [
      ...lasten.flatMap(([index], i) => [i ? ' + q' : 'q', { unten: index }]),
      ` = ${lasten.map(([, q]) => zahl(q, 1)).join(' + ')} ${einheit('q_Q')}`,
    ], { anker: 'end', klasse: 'gb-lasttext' }));
  }

  // -- Die Last am Kopf: die Pfeile, links daneben, was wirkt ---------------
  const kopf = [['N', e.N_G, e.N_Q, einheit('N_G')], ['H', e.H_G, e.H_Q, einheit('H_G')], ['M', e.M_G, e.M_Q, einheit('M_G')]]
    .filter(([, g, q]) => g > 0 || q > 0);
  if (kopf.length) {
    const [xk, yk] = punkt([m.xR - e.d_o / 2, 0]);
    const wirkt = (zeichen) => kopf.some(([z]) => z === zeichen);
    zeichne(
      wirkt('N') ? pfeil([xk, yk - PFEIL], [xk, yk - 1], 'gb-kraft') : null,
      wirkt('H') ? pfeil([xk - 6, yk + 5], [xk - 6 - PFEIL, yk + 5], 'gb-kraft') : null,
      ...kopf.map(([zeichen, g, q, wie], i) => text(xk - 44, yk - 10 - 15 * (kopf.length - 1 - i), [
        ...[['G', g], ['Q', q]].filter(([, w]) => w > 0)
          .flatMap(([index], j) => [j ? ` + ${zeichen}` : zeichen, { unten: index }]),
        ` = ${[g, q].filter((w) => w > 0).map((w) => zahl(w, 1)).join(' + ')} ${wie}`,
      ], { anker: 'end', klasse: 'gb-lasttext' })),
    );
  }

  // -- Die Gewichte, wo sie angreifen ---------------------------------------
  for (const koerper of d?.gerechnet ? d.koerper : []) {
    const [x, y] = punkt([koerper.x, hoeheVon(koerper.zeichen, m)]);
    zeichne(
      pfeil([x, y - PFEIL / 2], [x, y + PFEIL / 2], 'gb-kraft'),
      text(x + 7, y + 4, [...zeichenteile(koerper.zeichen), ` = ${zahl(koerper.G, 1)}`], { klasse: 'gb-krafttext' }),
    );
  }

  // -- Die gedachte Ebene oder die Rückseite, daran die Druckfigur des Falls --
  if (e.bauart === 'winkel') {
    zeichne(linie([punkt([m.B, m.gelaende(m.B)]), punkt([m.B, m.H])], 'gb-hilfslinie'));
  }
  const aussen = (s, i) => s.e[i] + s.e_q[i] + s.w[i];
  const groessterDruck = Math.max(1e-9, ...(d?.faelle || [])
    .flatMap((f) => f.strecken.flatMap((s) => [aussen(s, 0), aussen(s, 1)])));
  const fx = (wert, z) => px(m.flaeche(z)) + (wert * FIGUR) / groessterDruck;
  const strecken = fall?.strecken || [];
  for (const s of strecken) {
    const [y1, y2] = [py(s.oben), py(s.unten)];
    const mitAuflast = [0, 1].map((i) => s.e[i] + s.e_q[i]);
    const schicht = (innen, ausser, klasse) => (ausser.some((w, i) => Math.abs(w - innen[i]) > 1e-9)
      ? vieleck([[fx(innen[0], s.oben), y1], [fx(ausser[0], s.oben), y1],
        [fx(ausser[1], s.unten), y2], [fx(innen[1], s.unten), y2]],
        `ed-figur ${klasse}`) : null);
    zeichne(schicht([0, 0], s.e, 'ed-figur-erddruck'), schicht(s.e, mitAuflast, 'ed-figur-auflast'),
      schicht(mitAuflast, [aussen(s, 0), aussen(s, 1)], 'ed-figur-wasser'));
  }
  if (strecken.length) {
    const letzte = strecken.at(-1);
    zeichne(
      linie([[fx(0, strecken[0].oben), py(strecken[0].oben)],
        ...strecken.flatMap((s) => [[fx(aussen(s, 0), s.oben), py(s.oben)], [fx(aussen(s, 1), s.unten), py(s.unten)]]),
        [fx(0, letzte.unten), py(letzte.unten)]], 'ed-umriss'),
      text(fx(aussen(letzte, 1), letzte.unten) + 5, py(letzte.unten) - 3, [zahl(aussen(letzte, 1), 1), ' kN/m²'],
        { klasse: 'gb-masstext' }),
    );
  }

  // -- Die Schichten beschriftet, am rechten Rand ---------------------------
  schichten.forEach(({ schicht, z_o: zo, z_u: zu }, i) => {
    const oben = py(Math.max(i ? zo : m.zOben, m.gelaende(xr - 110 / m.k)));
    if (py(Math.min(zu, tief)) - oben < 34) return;
    const boden = materialien('boden').find((b) => b.kennung === schicht.boden)?.name;
    zeichne(
      text(BREITE - RAND - 6, oben + 16, [schicht.name], { anker: 'end', klasse: 'sz-name' }),
      boden && boden !== schicht.name
        ? text(BREITE - RAND - 6, oben + 30, [boden], { anker: 'end', klasse: 'gb-zart' }) : null,
    );
  });

  // -- Die Pressung unter der Sohle, mit ihrer Resultierenden ---------------
  const yS = py(m.H);
  const groesste = Math.max(1e-9, ...(d?.faelle || []).map((f) => f.groesste ?? 0));
  if (fall?.verlauf.length) {
    const punkte = fall.verlauf.map(([x, sigma]) => [px(x), yS + (sigma * DRUCK) / groesste]);
    zeichne(vieleck([[punkte[0][0], yS], ...punkte, [punkte.at(-1)[0], yS]], 'fu-pressung'));
    for (const [[, sigma], [x, y], anker] of [[fall.verlauf[0], punkte[0], 'end'], [fall.verlauf.at(-1), punkte.at(-1), 'start']]) {
      if (sigma > 0) {
        zeichne(text(x + (anker === 'end' ? -5 : 5), Math.max(y, yS + 12), [zahl(sigma, 0), ' kN/m²'],
          { anker, klasse: 'fu-pressungstext' }));
      }
    }
  }
  if (fall?.resultierende) {
    const x = px(fall.resultierende.x);
    zeichne(pfeil([x, yS + DRUCK + 6], [x, yS + 1], 'gb-kraft gb-resultierende'),
      text(x + 8, yS + DRUCK + 4, [`N = ${zahl(fall.resultierende.N, 0)} ${einheit('N_G')}`], { klasse: 'gb-krafttext' }));
  }

  // -- Die Masse: links H und t, unten die Platte und die Breite ------------
  const [y1, y2] = [yS + DRUCK + 42, yS + DRUCK + 68];
  const teil = (von, bis, zeichen, wert, y) => (px(bis) - px(von) < 1 ? null
    : mass([px(von), y], [px(bis), y], [...zeichenteile(zeichen), ` = ${zahl(wert, 2)} m`]));
  zeichne(
    ...[0, m.B].map((x) => linie([[px(x), yS], [px(x), y2 + 5]], 'gb-masshilfe')),
    ...[m.xV, m.xR].map((x) => linie([[px(x), yS], [px(x), y1 + 5]], 'gb-masshilfe')),
    ...m.masse.map(([von, bis, zeichen]) => teil(von, bis, zeichen, e[zeichen], y1)),
    teil(0, m.B, 'B', m.B, y2),
    linie([[RAND + 6, py(0)], punkt([m.xR - e.d_o, 0])], 'gb-masshilfe'),
    linie([[RAND + 6, yS], [px(0), yS]], 'gb-masshilfe'),
    mass([RAND + 10, yS], [RAND + 10, py(0)], [`H = ${zahl(e.H, 2)} m`]),
    linie([[LINKS - 8, py(m.zVorn)], [LINKS, py(m.zVorn)]], 'gb-masshilfe'),
    mass([LINKS - 4, yS], [LINKS - 4, py(m.zVorn)], [`t = ${zahl(e.t, 2)} m`], { seite: 'links' }),
  );
  return svg;
}

/**
 * Die Karte einer Stützmauer im Reiter «Diagramme»: der Schnitt, darüber die
 * Wahl des Falls an der Sohle -- zu Beginn der mit der grössten Pressung --,
 * darunter die Legende und die Hinweise des Kerns. Das Panel darum baut
 * bericht.js.
 */
export function stuetzmauerKarten(kennung) {
  const e = eintragVon(kennung);
  if (!e) return [];
  const d = zustand.loesung?.zeichendaten?.[kennung];
  const faelle = d?.faelle || [];
  const ansicht = ansichtVon(kennung);
  const meiste = faelle.reduce((a, f) => ((f.groesste ?? -1) > (a?.groesste ?? -1) ? f : a), null);
  const fall = faelle.find((f) => f.fall === ansicht.gezeigt) || meiste || faelle[0] || null;
  const wahl = fall ? wahlSchalter({
    werte: faelle.map((f) => ({ wert: f.fall, beschriftung: f.knopf, titel: f.name })),
    gewaehlt: fall.fall,
    titel: t('Welche Beiwerte die Pressung unter der Sohle zeigt'),
    setzen: (w) => {
      ansicht.gezeigt = w;
      aendern();
    },
  }) : null;
  const bild = schnittbild(e, d, fall);
  return [karte(t('Schnitt'), [
    el('div.gb-bildhuelle', {}, [bild]),
    legende(fall ? [fall.legende, ...d.legende] : [textzeile(t('Noch nicht gerechnet.'))]),
    ...meldungshinweise(d?.meldungen),
  ], { bild, zusatz: wahl, klasse: 'ist-breit' })];
}
