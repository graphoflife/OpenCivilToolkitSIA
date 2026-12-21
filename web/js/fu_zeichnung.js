/**
 * fu_zeichnung.js -- Schnitt und Grundriss eines Einzel- oder Streifenfundaments.
 *
 * Der Schnitt durch die Achse in x: das Terrain, die Schichten mit ihren
 * Namen, das Grundwasser, das Fundament -- in der Vertiefung mit der
 * Bodenplatte daneben, und über ihr im Gebäude kein Boden --, die
 * Bewehrung mit ihren Stabenden, die Stütze oder Wand, die Auflast, wo sie
 * liegt, und darunter die Pressung der gezeigten Kombination, mit dem
 * Gewicht von Fundament und Auflast. Gestrichelt die Schnitte der Biegung,
 * strichpunktiert die der Querkraft. Der Grundriss: die Sohle, oben der Umriss, die Stütze, die
 * Nachweisschnitte des Durchstanzens, getönt, wo die Sohle gedrückt ist,
 * und an den Ecken die Pressung -- am Streifen ein Stück mit der Wand.
 *
 * Alle Zahlen kommen aus dem Kern (opencivil/web/fundamentdaten.py): die
 * Schnitte legen dieselben Funktionen wie die Nachweise, die Pressung ist
 * die des Befunds. Gezeichnet wird in m, Längen und Höhen im selben
 * Massstab; die Pressung in px, die grösste aller Kombinationen immer
 * gleich hoch -- so lassen sich die Kombinationen vergleichen. `zahl`
 * setzt nur Text; die Lage im Bild ist `toFixed(1)`.
 */

import { karte } from './bausteine.js';
import { auswahl, el, svgEl } from './dom.js';
import {
  BREITE, bildflaeche, kasten, legende, linie, mass, schraffur, text, textzeile, vieleck, wasserzeichen, zahl,
} from './gb_skizze.js';
import { t } from './sprache.js';
import { aendern, ansichtVon, eintragVon, zustand } from './zustand.js';

const RAND = 30;
/** So hoch steht die grösste Pressung unter der Sohle, in px. */
const DRUCK = 64;
/** So hoch wird der Schnitt höchstens, in px, ohne Pressung und Masse. */
const HOEHE = 420;

// ===========================================================================
// Der Schnitt
// ===========================================================================

/**
 * Die Mitte des längsten Stücks von [von, bis], das keines der Intervalle
 * `belegt` ([unten, oben]) deckt -- dort steht eine Beschriftung frei, etwa
 * neben der Bodenplatte statt auf ihr. Deckt es alles, die Mitte.
 */
function freieMitte(von, bis, belegt) {
  let stuecke = [[von, bis]];
  for (const [u, o] of belegt) {
    stuecke = stuecke.flatMap(([a, e]) => [[a, Math.min(e, u)], [Math.max(a, o), e]])
      .filter(([a, e]) => e - a > 1e-9);
  }
  if (!stuecke.length) return (von + bis) / 2;
  const [a, e] = stuecke.reduce((x, y) => (y[1] - y[0] > x[1] - x[0] ? y : x));
  return (a + e) / 2;
}

/**
 * Die Oberkante des Betons über x, aus dem Umriss: die höchste Kante
 * darüber -- beim Anzug auf der Schräge tiefer als in der Mitte.
 */
function oberkante(umriss, x, h) {
  let z = 0;
  for (let i = 0; i < umriss.length; i += 1) {
    const [a, e] = [umriss[i], umriss[(i + 1) % umriss.length]];
    if ((a[0] - x) * (e[0] - x) <= 0 && a[0] !== e[0]) {
      z = Math.max(z, a[1] + ((x - a[0]) / (e[0] - a[0])) * (e[1] - a[1]));
    }
  }
  return z || h;
}

/** Links Platz für die Tiefe der Sohle, in px. */
const LINKS = 84;

/**
 * Der Schnitt durch die Achse in x. `s` sind die Zahlen des Kerns, `fall`
 * die gezeigte Kombination -- ohne sie ohne Pressung --, `groesste` die
 * grösste Pressung aller, in kN/m².
 */
function schnittbild(name, s, fall, groesste) {
  const { schnitt, grundriss, baugrund, stuetze } = s;
  const B = grundriss.sohle[0];
  const aussen = Math.max(B / 2, -grundriss.oben[0], grundriss.oben[1]);
  const kopf = Math.max(baugrund.t, schnitt.h + (s.auflast?.h ?? 0)) + Math.max(0.3, 0.15 * B);
  const spanne = BREITE - LINKS - RAND;
  const k = Math.min(spanne / (2 * (aussen + Math.max(0.35 * B, 0.5))), HOEHE / (kopf + 0.4));
  // Der Boden reicht über die ganze Breite, auch wo die Höhe den Massstab setzt.
  const xRand = spanne / (2 * k);
  const x0 = LINKS + spanne / 2;
  const y0 = RAND + kopf * k;
  const px = ([x, z]) => [x0 + x * k, y0 - z * k];
  const zVon = (y) => (y0 - y) / k;
  // Unter der Sohle die Pressung, darunter das Mass B -- nicht auf der Linie des Grundwassers.
  const gwY = y0 - baugrund.wasser * k;
  let massY = y0 + DRUCK + 26;
  if (baugrund.wasser < 0 && Math.abs(gwY - massY) < 14) massY = gwY + 20;
  const hoehe = massY + 22;
  const tief = zVon(hoehe);
  const [svg, zeichne] = bildflaeche(Math.round(hoehe), t('Schnitt durch das Fundament {name}', { name }));
  const platten = (seite) => schnitt.platte.filter((p) => p.seite === seite).map((p) => [p.unten, p.oben]);

  // -- Wo Boden liegt: aussen bis zum Terrain, im Gebäude -- in einer
  //    Bodenplatte -- nur bis zu ihrer Oberkante. Je Stück von, bis, bis wohin.
  const [iv, ib] = (baugrund.innen || []).map((x, i) => x ?? (i ? xRand : -xRand));
  const stuecke = (baugrund.innen
    ? [[-xRand, iv, baugrund.t], [iv, ib, Math.min(baugrund.t, schnitt.h)], [ib, xRand, baugrund.t]]
    : [[-xRand, xRand, baugrund.t]]).filter(([a, e]) => e - a > 1e-9);

  // -- Die Schichten als Bänder, mit Namen und Boden rechts im äussersten
  //    Stück, wo es sie gibt -- neben der Platte. ----------------------------
  baugrund.schichten.forEach((lage, i) => {
    const da = stuecke.map(([a, e, deckel]) => [a, e, Math.min(lage.oben, deckel), Math.max(lage.unten, tief)])
      .filter(([, , oben, unten]) => oben > unten);
    for (const [a, e, oben, unten] of da) {
      zeichne(kasten(px([a, oben]), px([e, unten]), `sz-schicht sz-schicht-${i % 2}`));
      if (lage.unten > tief) zeichne(linie([px([a, lage.unten]), px([e, lage.unten])], 'sz-strich'));
    }
    if (!da.length) return;
    const [, e, oben, unten] = da.at(-1);
    const [xr, ym] = [px([e, 0])[0] - 4, px([0, freieMitte(unten, oben, e >= xRand ? platten(1) : [])])[1]];
    zeichne(
      text(xr, ym - 2, [lage.name], { anker: 'end', klasse: 'sz-name' }),
      text(xr, ym + 12, [lage.boden], { anker: 'end', klasse: 'gb-zart' }),
    );
  });

  // -- Terrain, wo Boden bis zu ihm reicht, und Grundwasser -----------------
  const terrain = stuecke.filter(([, , deckel]) => deckel === baugrund.t)
    .map(([a, e]) => [px([a, baugrund.t]), px([e, baugrund.t])]);
  zeichne(schraffur(terrain), ...terrain.map((strecke) => linie(strecke, 'gb-gelaende')));
  if (baugrund.wasser < baugrund.t && baugrund.wasser > tief) {
    zeichne(
      linie([px([-xRand, baugrund.wasser]), px([xRand, baugrund.wasser])], 'gb-wasser'),
      wasserzeichen([LINKS + 16, gwY], t('GW')),
    );
  }

  // -- Fundament, Bodenplatte, Stütze oder Wand ---------------------------
  for (const p of schnitt.platte) {
    const ende = p.seite * xRand;
    zeichne(
      kasten(px([p.von, p.oben]), px([ende, p.unten]), 'fu-platte'),
      linie([px([p.von, p.oben]), px([ende, p.oben])], 'fu-kante'),
      linie([px([p.von, p.unten]), px([ende, p.unten])], 'fu-kante'),
    );
  }
  zeichne(vieleck(schnitt.umriss.map(px), 'gb-fundament'));
  // Die Bewehrung, so dick wie ihr Durchmesser, doch sichtbar.
  for (const lage of s.bewehrung || []) {
    const dicke = Math.max(1.6, lage.phi * k);
    if (lage.linie) {
      const stab = linie(lage.linie.map(px), 'fu-stab');
      stab.setAttribute('stroke-width', dicke.toFixed(1));
      zeichne(stab);
    }
    for (const [cx, cy] of (lage.punkte || []).map(px)) {
      zeichne(svgEl('circle', { cx: cx.toFixed(1), cy: cy.toFixed(1), r: (dicke / 2 + 0.4).toFixed(1), class: 'fu-stabpunkt' }));
    }
  }
  const c = stuetze.c_x;
  zeichne(vieleck([[-c / 2, schnitt.h], [c / 2, schnitt.h], [c / 2, kopf], [-c / 2, kopf]].map(px),
    'fu-stuetze'));

  // -- Auflast: bis wohin sie reicht, über dem Fundament, wo sie liegt; das
  //    Mass im letzten Stück, nahe an seinem äusseren Ende --------------------
  if (s.auflast) {
    const z = schnitt.h + s.auflast.h;
    const [a, e] = s.auflast.bereiche.at(-1);
    const [rand, wand] = Math.abs(e) >= Math.abs(a) ? [e, a] : [a, e];
    const xa = rand - Math.sign(rand) * Math.min(0.75 * Math.abs(rand - wand), 0.1 * B);
    zeichne(
      ...s.auflast.bereiche.map(([von, bis]) => linie([px([von, z]), px([bis, z])], 'gb-hilfslinie')),
      mass(px([xa, oberkante(schnitt.umriss, xa, schnitt.h)]), px([xa, z]),
        ['h', { unten: 'A' }, ' = ', zahl(s.auflast.h, 2), ' m']),
    );
  }

  // -- Die Schnitte: Biegung gestrichelt, Querkraft strichpunktiert. Weitere
  //    auf der Schräge des Anzugs als kurze Striche an ihr. --------------------
  const schnittlinien = (abstaende, klasse) => (abstaende || []).flatMap((a, i) => [-a, a].map((x) => {
    const z = oberkante(schnitt.umriss, x, schnitt.h);
    return i && s.form === 'anzug'
      ? linie([px([x, z - 0.04 - 6 / k]), px([x, z + 6 / k])], klasse)
      : linie([px([x, -0.04]), px([x, z + 0.04])], klasse);
  }));
  zeichne(
    ...schnittlinien(s.schnitte.biegung.x, 'fu-schnitt-biegung'),
    ...schnittlinien(s.schnitte.querkraft.x, 'fu-schnitt-querkraft'),
    ...s.schnitte.platte_x.map((x) => {
      const p = schnitt.platte.find((q) => Math.sign(q.seite) === Math.sign(x));
      return p ? linie([px([x, p.unten - 0.04]), px([x, p.oben + 0.04])], 'fu-schnitt-querkraft') : null;
    }),
  );

  // -- Die Pressung der gezeigten Kombination unter der Sohle ---------------
  if (fall?.verlauf?.length && groesste > 0) {
    const kDruck = DRUCK / groesste;
    const punkte = fall.verlauf.map(([x, sigma]) => [x0 + x * k, y0 + sigma * kDruck]);
    zeichne(vieleck([[punkte[0][0], y0], ...punkte, [punkte.at(-1)[0], y0]], 'fu-pressung'));
    for (const [[x, sigma], anker] of [[fall.verlauf[0], 'end'], [fall.verlauf.at(-1), 'start']]) {
      if (sigma > 0) {
        zeichne(text(x0 + x * k + (anker === 'end' ? -5 : 5), y0 + sigma * kDruck - 2,
          [zahl(sigma, 0), ' kN/m²'], { anker, klasse: 'fu-pressungstext' }));
      }
    }
  }

  // -- Masse: B unter der Pressung, h links am Fundament, t links am Rand ----
  const [xl, xr] = [x0 - (B / 2) * k, x0 + (B / 2) * k];
  zeichne(
    linie([[xl, y0], [xl, massY + 5]], 'gb-masshilfe'),
    linie([[xr, y0], [xr, massY + 5]], 'gb-masshilfe'),
    mass([xl, massY], [xr, massY], s.streifen
      ? ['B = ', zahl(B, 2), ' m'] : ['B', { unten: 'x' }, ' = ', zahl(B, 2), ' m']),
  );
  // h steht links vom Fundament, die Zahl, wo keine Platte ist.
  const links = Math.min(...schnitt.umriss.map(([x]) => x));
  const xh = px([links, 0])[0] - 12;
  const zh = freieMitte(0, schnitt.h, platten(-1));
  zeichne(mass([xh, y0], [xh, y0 - schnitt.h * k], ['h = ', zahl(schnitt.h, 2), ' m'],
    { seite: 'links', bei: zh / schnitt.h }));
  // Beim Anzug ist das Fundament am Rand niedriger: eine Hilfslinie von der Oberkante.
  const xo = Math.min(...schnitt.umriss.filter(([, z]) => Math.abs(z - schnitt.h) < 1e-9).map(([x]) => x));
  if (px([xo, 0])[0] - xh > 16) zeichne(linie([[xh - 4, y0 - schnitt.h * k], px([xo, schnitt.h])], 'gb-masshilfe'));
  // t steht am Rand, vor dem Boden: Hilfslinien von der Sohle und vom Terrain.
  const xt = LINKS - 10;
  const yt = px([0, baugrund.t])[1];
  zeichne(
    linie([[xt - 4, y0], [xl, y0]], 'gb-masshilfe'),
    linie([[xt - 4, yt], [LINKS, yt]], 'gb-masshilfe'),
    mass([xt, y0], [xt, y0 - baugrund.t * k], ['t = ', zahl(baugrund.t, 2), ' m'], { seite: 'links' }),
  );
  return svg;
}

// ===========================================================================
// Der Grundriss
// ===========================================================================

/**
 * Der Grundriss, x nach rechts, y nach oben: die Sohle, oben der Umriss,
 * der Absatz des Anzugs, die Stütze, die Schnitte -- und getönt die
 * gedrückte Fläche der gezeigten Kombination, an den Ecken ihre Pressung.
 * Der Streifen hat keine Länge: gezeichnet ist ein Stück, seine Enden
 * gestrichelt.
 */
function grundrissbild(name, s, fall) {
  const { grundriss, stuetze, schnitte } = s;
  const [Bx, BySohle] = grundriss.sohle;
  const streifen = s.streifen;
  const Ly = streifen ? Math.max(1.5 * Bx, 2) : BySohle;
  const X = Math.max(Bx / 2, -grundriss.oben[0], grundriss.oben[1]);
  const Y = streifen ? Ly / 2 : Math.max(BySohle / 2, grundriss.oben[3]);
  const rand = Math.max(0.15 * Math.max(X, Y), 0.25);
  const k = Math.min((BREITE - 2 * RAND - 80) / (2 * (X + rand)), 300 / (2 * (Y + rand)));
  const x0 = BREITE / 2;
  const y0 = RAND + 8 + (Y + rand) * k;
  const px = ([x, y]) => [x0 + x * k, y0 - y * k];
  const [svg, zeichne] = bildflaeche(Math.round(y0 + (Y + rand) * k + RAND),
    t('Grundriss des Fundaments {name}', { name }));
  const rechteck = (xa, xe, ya, ye, klasse) => vieleck([[xa, ya], [xe, ya], [xe, ye], [xa, ye]].map(px), klasse);

  // -- Gedrückt: getönt, der Streifen über das ganze Stück -------------------
  if (fall?.gedrueckt?.length) {
    if (streifen) {
      const xs = fall.gedrueckt.map(([x]) => x);
      zeichne(rechteck(Math.min(...xs), Math.max(...xs), -Ly / 2, Ly / 2, 'fu-gedrueckt'));
    } else {
      zeichne(vieleck(fall.gedrueckt.map(px), 'fu-gedrueckt'));
    }
  }

  // -- Sohle und, wo er breiter ist, der Umriss oben -------------------------
  if (streifen) {
    zeichne(
      linie([px([-Bx / 2, -Ly / 2]), px([-Bx / 2, Ly / 2])], 'fu-sohle'),
      linie([px([Bx / 2, -Ly / 2]), px([Bx / 2, Ly / 2])], 'fu-sohle'),
      linie([px([-Bx / 2, Ly / 2]), px([Bx / 2, Ly / 2])], 'gb-hilfslinie'),
      linie([px([-Bx / 2, -Ly / 2]), px([Bx / 2, -Ly / 2])], 'gb-hilfslinie'),
    );
  } else {
    zeichne(rechteck(-Bx / 2, Bx / 2, -BySohle / 2, BySohle / 2, 'fu-sohle'));
  }
  const [ol, or, ou, oo] = grundriss.oben;
  if (ol < -Bx / 2 - 1e-6 || or > Bx / 2 + 1e-6) {
    zeichne(rechteck(ol, or, streifen ? -Ly / 2 : ou, streifen ? Ly / 2 : oo, 'fu-oben'));
  }
  if (grundriss.absatz && !streifen) {
    const [ax, ay] = grundriss.absatz;
    zeichne(rechteck(-ax / 2, ax / 2, -ay / 2, ay / 2, 'fu-oben'));
  }

  // -- Die Schnitte: Biegung und Querkraft je Richtung -- beim Anzug nur die
  //    ersten, die auf der Schräge zeigt der Schnitt --, das Durchstanzen:
  //    der erste kräftig, die weiteren des Anzugs zart. ----------------------
  const laenge = streifen ? Ly / 2 : BySohle / 2;
  const quer = (abstaende, klasse, richtung) => (abstaende || []).slice(0, s.form === 'anzug' ? 1 : undefined)
    .flatMap((a) => [-a, a])
    .map((a) => (richtung === 'x'
      ? linie([px([a, -laenge]), px([a, laenge])], klasse)
      : linie([px([-Bx / 2, a]), px([Bx / 2, a])], klasse)));
  for (const r of streifen ? ['x'] : ['x', 'y']) {
    zeichne(...quer(schnitte.biegung[r], 'fu-schnitt-biegung', r),
      ...quer(schnitte.querkraft[r], 'fu-schnitt-querkraft', r));
  }
  zeichne(...schnitte.platte_x.map((x) => linie([px([x, -laenge]), px([x, laenge])], 'fu-schnitt-querkraft')));
  zeichne(...schnitte.durchstanzen.map((p, i) => vieleck(p.map(px), i ? 'fu-rundschnitt ist-weiter'
    : 'fu-rundschnitt')));
  if (schnitte.platte) zeichne(vieleck(schnitte.platte.map(px), 'fu-plattenschnitt'));

  // -- Stütze oder Wand ----------------------------------------------------
  if (streifen) {
    zeichne(rechteck(-stuetze.c_x / 2, stuetze.c_x / 2, -Ly / 2, Ly / 2, 'fu-stuetze'));
  } else if (stuetze.rund) {
    const [cx, cy] = px([0, 0]);
    zeichne(svgEl('circle', {
      cx: cx.toFixed(1), cy: cy.toFixed(1), r: ((stuetze.c_x / 2) * k).toFixed(1), class: 'fu-stuetze',
    }));
  } else {
    zeichne(rechteck(-stuetze.c_x / 2, stuetze.c_x / 2, -stuetze.c_y / 2, stuetze.c_y / 2, 'fu-stuetze'));
  }

  // -- Die Pressung an den Ecken, aussen daneben ---------------------------
  if (fall && !streifen) {
    for (const [x, y, sigma] of fall.ecken) {
      const [ex, ey] = px([x, y]);
      zeichne(text(ex + Math.sign(x) * 6, ey - Math.sign(y) * 8 + 4, [zahl(sigma, 0)],
        { anker: x > 0 ? 'start' : 'end', klasse: 'fu-pressungstext' }));
    }
  }

  // -- Die Achsen unten links -------------------------------------------------
  const [ax, ay] = [RAND, y0 + (Y + rand) * k];
  zeichne(
    linie([[ax, ay], [ax + 26, ay]], 'gb-masshilfe'), text(ax + 29, ay + 4, ['x'], { klasse: 'gb-zart' }),
    linie([[ax, ay], [ax, ay - 26]], 'gb-masshilfe'),
    streifen ? null : text(ax - 3, ay - 30, ['y'], { klasse: 'gb-zart' }),
  );
  return svg;
}

// ===========================================================================
// Die Karten
// ===========================================================================

/**
 * Die Zeilen unter einem Bild: die der gezeigten Kombination, dann was für
 * alle gilt -- beides aus dem Kern. Ohne Kombination sagt die Oberfläche,
 * warum.
 */
function legendeVon(s, fall) {
  const kopf = fall ? fall.legende : textzeile(zustand.loesung
    ? t('Keine Kombination eingeschaltet – ohne Pressung.') : t('Noch nicht gerechnet.'));
  return legende([kopf, ...(s?.legende || [])]);
}

/**
 * Die Karten eines Fundaments im Reiter «Diagramme»: Schnitt und Grundriss,
 * über dem Schnitt die Wahl der Kombination -- ohne Wahl die mit der
 * grössten Pressung. Das Panel darum baut bericht.js.
 */
export function fundamentKarten(kennung) {
  const s = zustand.loesung?.zeichendaten?.[kennung];
  if (!s?.schnitt) return [karte(t('Schnitt'), [legendeVon(s, null)])];
  const name = eintragVon(kennung)?.name ?? '';
  const faelle = s.faelle || [];
  const groesste = Math.max(0, ...faelle.map((f) => f.groesste ?? 0));
  const meiste = faelle.reduce((a, f) => ((f.groesste ?? -1) > (a?.groesste ?? -1) ? f : a), null);
  const ansicht = ansichtVon(kennung);
  const fall = faelle.find((f) => f.name === ansicht.gezeigt) || meiste;
  const wahl = faelle.length > 1 ? auswahl({
    werte: faelle.map((f) => ({
      wert: f.name,
      beschriftung: f === meiste ? t('{name} (grösste Pressung)', { name: f.name }) : f.name,
    })),
    gewaehlt: fall?.name,
    titel: t('Deren Pressung zeigen die Bilder'),
    beiAenderung: (w) => {
      ansicht.gezeigt = w;
      aendern();
    },
  }) : null;
  const schnitt = schnittbild(name, s, fall, groesste);
  const plan = grundrissbild(name, s, fall);
  return [
    karte(t('Schnitt'), [el('div.gb-bildhuelle', {}, [schnitt]), legendeVon(s, fall)],
      { bild: schnitt, zusatz: wahl, klasse: 'ist-breit' }),
    karte(t('Grundriss'), [el('div.gb-bildhuelle', {}, [plan])], { bild: plan, klasse: 'ist-breit' }),
  ];
}
