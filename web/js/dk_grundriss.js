/**
 * dk_grundriss.js -- der Grundriss einer Decke, gezeichnet.
 *
 * Was eine Decke im Bild zeigt, im Zeichenfenster wie auf ihrer Karte im
 * Reiter «Diagramme»: die Platten, die Zonen, die Träger, die
 * Linienlager mit ihrem Zeichen, die Stützen und die Schnitte -- wie im
 * Plan strichpunktiert, an den Enden ein Strich quer und ihr Name -- und
 * darunter, was der
 * Kern dazu sagt (`daten`, seine Antwort auf die Anfrage `zeichnung`): in der
 * Streifenmethode, wie die Last auf die zwei Richtungen geht oder wo die
 * Streifen verlaufen, in der FEM das Netz. Beide Bilder rufen dieselbe
 * Funktion, jedes mit seiner Ansicht `v` (cad_ansicht.js).
 * Das Zeichenfenster zeigt darüber die Lasten eines Lastfalls.
 *
 * ZEICHEN DER LASTEN, in der Farbe der Lasten:
 *   Flächenlast                  getönt, gestrichelt umrandet
 *   auf der ganzen Platte        die Platte getönt, ihr Wert über ihrem Namen
 *   Linienlast                   eine breite Linie
 *   Punktlast                    ein Kreis mit Kreuz -- ein Pfeil, von oben
 *                                gesehen --, gestrichelt die Fläche, über die
 *                                sie sich verteilt
 *
 * ZEICHEN DER LINIENLAGER:
 *   vertikal gehalten            eine kräftige Linie
 *   dazu eingespannt             zu beiden Seiten schraffiert
 *   eingespannt, nicht vertikal  strichpunktiert, wie eine Symmetrieachse
 *   weder noch                   fein gepunktet -- es hält nichts
 *
 * FARBEN DER AUFTEILUNG:
 * Richtung 1 orange, Richtung 2 gelb -- die Farben von x und y, denn so
 * liegen die Richtungen, solange niemand sie dreht. Dazwischen gemischt
 * nach dem Anteil; eine Zone in ihrem eigenen.
 *
 * Gerechnet wird hier nichts, was in die Rechnung geht: die Flächen der
 * Aufteilung, die Grenzen der Streifen, die Bänder der Träger, die
 * Stützenbereiche und das Netz kommen vom Kern. Hier stehen nur Lagen fürs Auge -- wo
 * eine Beschriftung steht, wie gross eine Stütze im Bild ist.
 */

import {
  ansichtNeu, einpassen, nachBild, pfad, umrissVon, zahlText,
} from './cad_ansicht.js';
import { mitTitel } from './cad_app.js';
import { abstand, einheit, flaecheVon, innen, minus } from './cad_modell.js';
import { el, svgEl, wegDurch } from './dom.js';
import { t } from './sprache.js';

/** So klein wird eine Stütze im Bild höchstens, in px -- sonst verschwände sie beim Herauszoomen. */
const STUETZE_MINDESTENS = 7;
/** Der Abstand der Schraffur an einem eingespannten Rand, in px. */
const SCHRAFFUR = 7;

/**
 * Die Farbe eines Anteils in Richtung 1, in %: orange bei 100, gelb bei 0,
 * dazwischen gemischt -- grau ohne Anteil, wo keine Richtung trägt.
 */
function mischung(anteil) {
  if (anteil == null) return 'var(--schrift-zart)';
  const s = Math.max(0, Math.min(100, anteil));
  return `color-mix(in srgb, var(--richtung-x) ${s.toFixed(1)}%, var(--richtung-y))`;
}

const anteilFarbe = (anteil) => `fill: ${mischung(anteil)}`;

/**
 * Was die Farben der Aufteilung heissen -- unter der Zeichnung und unter
 * ihrem Bild. «trägt nicht» nur, wo die Antwort `daten` eine solche Stelle hat.
 */
export function legende(daten) {
  const eintrag = (anteil, text) => el('span.dk-legende-eintrag', {}, [
    el('span.dk-legende-farbe', { style: { background: mischung(anteil) } }), text,
  ]);
  const traegtNicht = daten?.gerechnet && (daten.anteile || []).some((f) => f.anteil == null);
  return el('div.dk-legende', {}, [
    eintrag(100, t('ganz in Richtung 1')), eintrag(50, t('je zur Hälfte')), eintrag(0, t('ganz in Richtung 2')),
    traegtNicht ? eintrag(null, t('trägt nicht – es fehlt ein Lager')) : null,
  ].filter(Boolean));
}

/** «70 / 30 %»: der Anteil in Richtung 1 und der Rest in Richtung 2. */
export function anteilText(anteil) {
  return `${zahlText(anteil, 0)} / ${zahlText(100 - anteil, 0)} %`;
}

function text(p, inhalt, klasse) {
  const marke = svgEl('text', { x: p[0].toFixed(1), y: p[1].toFixed(1), class: klasse });
  marke.textContent = inhalt;
  return marke;
}

/** Der Schwerpunkt eines Vielecks -- ohne Fläche der Mittelwert seiner Ecken. */
function schwerpunkt(punkte) {
  let a = 0;
  let sx = 0;
  let sy = 0;
  punkte.forEach((p, i) => {
    const q = punkte[(i + 1) % punkte.length];
    const k = p[0] * q[1] - q[0] * p[1];
    a += k;
    sx += (p[0] + q[0]) * k;
    sy += (p[1] + q[1]) * k;
  });
  if (Math.abs(a) < 1e-12) {
    return [0, 1].map((i) => punkte.reduce((s, p) => s + p[i], 0) / punkte.length);
  }
  return [sx / (3 * a), sy / (3 * a)];
}

/**
 * Wo der Name eines Trägers oder Bands steht, im Bild: bei einem Viertel
 * seiner Achse ``[a, b]`` -- in der Mitte stünde er oft auf dem der Platte
 * oder dem eines kreuzenden Bands, am Ende auf dem einer Stütze.
 */
function viertel(v, [a, b]) {
  const [p, q] = [a, b].map((x) => nachBild(v, x));
  return [p[0] + (q[0] - p[0]) / 4 + 6, p[1] + (q[1] - p[1]) / 4 - 6];
}

/**
 * Wo die Beschriftung eines Umrisses steht: in seinem Schwerpunkt -- liegt
 * der draussen, wie in manchem L, im grössten Eckdreieck, dessen
 * Schwerpunkt drin liegt.
 */
function beschriftungsort(punkte) {
  const s = schwerpunkt(punkte);
  if (innen(s, punkte)) return s;
  let beste = null;
  punkte.forEach((p, i) => {
    const dreieck = [punkte.at(i - 1), p, punkte[(i + 1) % punkte.length]];
    const m = schwerpunkt(dreieck);
    const flaeche = Math.abs(flaecheVon(dreieck));
    if (innen(m, punkte) && (!beste || flaeche > beste.flaeche)) beste = { m, flaeche };
  });
  return beste?.m || s;
}

/**
 * Die Schraffur eines eingespannten Randes: kurze schräge Striche zu beiden
 * Seiten der Linie `p`–`q` (Bildpunkte).
 */
function schraffur(p, q) {
  const lang = abstand(p, q);
  if (lang < 1) return '';
  const richtung = einheit(minus(q, p));
  const n = [-richtung[1], richtung[0]];
  const teile = [];
  for (let s = SCHRAFFUR / 2; s < lang; s += SCHRAFFUR) {
    const m = [p[0] + richtung[0] * s, p[1] + richtung[1] * s];
    for (const seite of [1, -1]) {
      const a = [m[0] + n[0] * 2.5 * seite, m[1] + n[1] * 2.5 * seite];
      const b = [a[0] + (n[0] * 5 - richtung[0] * 4) * seite, a[1] + (n[1] * 5 - richtung[1] * 4) * seite];
      teile.push(wegDurch([a, b]));
    }
  }
  return teile.join(' ');
}

/** Wie ein Linienlager im Bild heisst -- seine Klasse nach dem, was es hält. */
function lagerKlasse(l) {
  if (l.vertikal) return 'dk-lager';
  return l.eingespannt ? 'dk-lager ist-symmetrie' : 'dk-lager ist-frei';
}

/** Was ein Linienlager hält, als Titel beim Darüberfahren. */
function lagerTitel(l) {
  const name = { name: l.kennung };
  if (l.vertikal) {
    return l.eingespannt ? t('Linienlager {name}: vertikal gehalten, eingespannt', name)
      : t('Linienlager {name}: vertikal gehalten, frei drehbar', name);
  }
  return l.eingespannt ? t('Linienlager {name}: vertikal frei, eingespannt', name)
    : t('Linienlager {name}: vertikal frei, frei drehbar', name);
}

/**
 * Was der Kern unter die Teile legt. `was`: 'aufteilung' -- die Flächen
 * mit ihrem Anteil in Richtung 1 --, 'streifen' -- die Grenzen der
 * Streifen, die Stützenbereiche --, in der FEM 'netz' -- seine Dreiecke --
 * oder 'nichts'. Was die Antwort nicht hat, etwa das Netz einer, die noch
 * nach der Streifenmethode rechnete, bleibt leer.
 */
function unterlage(v, daten, was) {
  const g = svgEl('g', { class: daten?.veraltet ? 'dk-unterlage ist-veraltet' : 'dk-unterlage' });
  if (!daten?.gerechnet) return g;
  if (was === 'netz' && daten.netz) {
    const { knoten, dreiecke } = daten.netz;
    g.append(svgEl('path', { d: dreiecke.map((d) => pfad(v, d.map((k) => knoten[k]))).join(' '), class: 'dk-netz' }));
  } else if (was === 'aufteilung') {
    for (const f of daten.anteile || []) {
      g.append(mitTitel(svgEl('path', { d: pfad(v, f.ecken), class: 'dk-anteil', style: anteilFarbe(f.anteil) }),
        [f.anteil == null ? t('Hier trägt keine Richtung – es fehlt ein Lager oder ein Träger.')
          : t('Richtung 1 / 2: {anteil}', { anteil: anteilText(f.anteil) })]));
    }
  } else if (was === 'streifen') {
    for (const s of daten.grenzen || []) {
      g.append(svgEl('path', { d: pfad(v, s.punkte, false), class: `dk-grenze ist-richtung-${s.richtung}` }));
    }
    for (const b of daten.stuetzenbereiche || []) {
      g.append(mitTitel(svgEl('path', { d: pfad(v, b.ecken), class: 'dk-stuetzenbereich' }),
        [t('Stützenbereich {name}', { name: b.name })]));
    }
  }
  return g;
}

/** Ein Kreis mit Kreuz um `[x, y]` (Bildpunkte): ein Pfeil in die Platte, von oben gesehen. */
function kreuzkreis(x, y, r) {
  const d = r * Math.SQRT1_2;
  return `M${(x - r).toFixed(1)} ${y.toFixed(1)} a${r} ${r} 0 1 0 ${2 * r} 0 a${r} ${r} 0 1 0 ${-2 * r} 0 `
    + `M${(x - d).toFixed(1)} ${(y - d).toFixed(1)} l${(2 * d).toFixed(1)} ${(2 * d).toFixed(1)} `
    + `M${(x + d).toFixed(1)} ${(y - d).toFixed(1)} l${(-2 * d).toFixed(1)} ${(2 * d).toFixed(1)}`;
}

/**
 * Die Lasten des Lastfalls `lastfall` (Kennung): ihre Zeichen und, in
 * `namen`, ihre Werte. `orte` und `klasse` wie im Grundriss.
 */
function lasten(v, decke, lastfall, { orte, klasse, texte, namen }) {
  const g = svgEl('g', { class: 'dk-lasten' });
  const im = (liste) => (decke[liste] || []).filter((x) => x.lastfall === lastfall);
  for (const p of decke.platten || []) {
    const q = (p.lasten || []).find((x) => x.lastfall === lastfall);
    const punkte = q && orte(p.knoten);
    if (!punkte || punkte.length < 3) continue;
    const wert = `q = ${zahlText(q.wert, 2)} kN/m²`;
    g.append(mitTitel(svgEl('path', { d: pfad(v, punkte), class: 'dk-flaechenlast ist-platte' }),
      [t('Auf der ganzen Platte {name}: {wert}', { name: p.kennung, wert })]));
    // Eine Zeile über dem Namen der Platte -- darunter steht der einer Zone.
    const [x, y] = nachBild(v, beschriftungsort(punkte));
    namen.append(text([x, y - 14], wert, 'dk-name ist-last'));
  }
  for (const f of im('flaechenlasten')) {
    const punkte = orte(f.knoten);
    if (!punkte || punkte.length < 3) continue;
    g.append(mitTitel(svgEl('path', { d: pfad(v, punkte), class: klasse('dk-flaechenlast', f.kennung) }),
      [t('Flächenlast {name}: q = {q} kN/m²', { name: f.kennung, q: zahlText(f.wert, 2) }), ...texte(f.kennung)]));
    // Innen an ihrem oberen Rand: in ihrer Mitte stünde der Wert oft auf dem Namen der Platte.
    const oben = Math.min(...punkte.map((x) => nachBild(v, x)[1]));
    namen.append(text([nachBild(v, beschriftungsort(punkte))[0], oben + 11],
      `${f.kennung} · ${zahlText(f.wert, 2)} kN/m²`, 'dk-name ist-last'));
  }
  for (const l of im('linienlasten')) {
    const punkte = orte([l.von, l.bis]);
    if (!punkte) continue;
    g.append(mitTitel(svgEl('path', { d: pfad(v, punkte, false), class: klasse('dk-linienlast', l.kennung) }),
      [t('Linienlast {name}: q = {q} kN/m', { name: l.kennung, q: zahlText(l.wert, 2) }), ...texte(l.kennung)]));
    const [p, q] = punkte.map((x) => nachBild(v, x));
    namen.append(text([(p[0] + q[0]) / 2 + 6, (p[1] + q[1]) / 2 - 8], `${l.kennung} · ${zahlText(l.wert, 2)} kN/m`,
      'dk-name ist-klein ist-last'));
  }
  for (const e of im('punktlasten')) {
    const [ort] = orte([e.knoten]) || [];
    if (!ort) continue;
    const [lx, ly] = [e.l_x / 2, e.l_y / 2];
    g.append(svgEl('path', {
      d: pfad(v, [[ort[0] - lx, ort[1] - ly], [ort[0] + lx, ort[1] - ly], [ort[0] + lx, ort[1] + ly],
        [ort[0] - lx, ort[1] + ly]]),
      class: 'dk-verteilflaeche',
    }));
    const [x, y] = nachBild(v, ort);
    g.append(mitTitel(svgEl('path', { d: kreuzkreis(x, y, 6), class: klasse('dk-punktlast', e.kennung) }),
      [t('Punktlast {name}: Q = {q} kN, verteilt über {lx} × {ly} m', {
        name: e.kennung, q: zahlText(e.wert, 1), lx: zahlText(e.l_x, 2), ly: zahlText(e.l_y, 2),
      }), ...texte(e.kennung)]));
    namen.append(text([x + 9, y + 12], `${e.kennung} · ${zahlText(e.wert, 1)} kN`, 'dk-name ist-klein ist-last'));
  }
  return g;
}

/**
 * Der ganze Grundriss: die Flächen der Platten, darüber die Unterlage des
 * Kerns, die Zonen, die Umrisse, die Träger, die Linienlager, die
 * Stützen, die Lasten des Lastfalls `lastfall` (Kennung -- ohne ihn keine)
 * und die Namen. `fehler(kennung)` und `texte(kennung)` sagen, was der Kern
 * an einem Teil meldet -- rot, und als Titel beim Darüberfahren.
 */
export function grundriss(v, decke, daten, {
  was = 'aufteilung', unter = null, fehler = () => false, texte = () => [], lastfall = null,
} = {}) {
  const g = svgEl('g', { class: 'dk-grundriss' });
  const lagen = new Map((decke.knoten || []).map((k) => [k.kennung, [k.x, k.y]]));
  const orte = (knoten) => {
    const punkte = knoten.map((k) => lagen.get(k));
    return punkte.some((p) => !p) ? null : punkte;
  };
  const klasse = (grund, kennung) => (fehler(kennung) ? `${grund} ist-fehler` : grund);

  const flaechen = svgEl('g');
  const umrisse = svgEl('g');
  const zonen = svgEl('g');
  const namen = svgEl('g', { class: 'dk-namen' });
  for (const p of decke.platten || []) {
    const punkte = orte(p.knoten);
    if (!punkte || punkte.length < 3) continue;
    flaechen.append(svgEl('path', { d: pfad(v, punkte), class: 'dk-platte-flaeche' }));
    umrisse.append(mitTitel(svgEl('path', { d: pfad(v, punkte), class: klasse('dk-platte', p.kennung) }),
      texte(p.kennung)));
    namen.append(text(nachBild(v, beschriftungsort(punkte)), `${p.kennung} · ${zahlText(p.h, 0)} mm`, 'dk-name'));
  }
  for (const z of decke.zonen || []) {
    const punkte = orte(z.knoten);
    if (!punkte || punkte.length < 3) continue;
    if (was === 'aufteilung') {
      // Weiss darunter: die Zone zeigt ihren Anteil, nicht den, den sie ersetzt.
      zonen.append(svgEl('path', { d: pfad(v, punkte), class: 'dk-zone-grund' }),
        svgEl('path', { d: pfad(v, punkte), class: 'dk-anteil', style: anteilFarbe(z.anteil) }));
    }
    zonen.append(mitTitel(svgEl('path', { d: pfad(v, punkte), class: klasse('dk-zone', z.kennung) }),
      [t('Zone {name}: Richtung 1 / 2 {anteil}', { name: z.kennung, anteil: anteilText(z.anteil) }), ...texte(z.kennung)]));
    // Eine Zeile tiefer als ihr Ort: liegt sie mitten in einer Platte, stünde sie sonst auf deren Namen.
    const [x, y] = nachBild(v, beschriftungsort(punkte));
    namen.append(text([x, y + 14], `${z.kennung} · ${anteilText(z.anteil)}`, 'dk-name ist-zone'));
  }

  const traeger = svgEl('g');
  const baender = new Map((daten?.gerechnet ? daten.traeger : []).map((u) => [u.name, u.ecken]));
  for (const u of decke.traeger || []) {
    const punkte = orte([u.von, u.bis]);
    if (!punkte) continue;
    const band = baender.get(u.kennung);
    if (band) traeger.append(svgEl('path', { d: pfad(v, band), class: 'dk-traeger-band' }));
    const masse = [`b = ${zahlText(u.breite, 2)} m`, u.h_T > 0 ? `h_T = ${zahlText(u.h_T, 0)} mm` : '',
      decke.verfahren === 'fem' ? '' : t('Stufe {stufe}', { stufe: u.stufe })].filter(Boolean).join(', ');
    traeger.append(mitTitel(svgEl('path', { d: pfad(v, punkte, false), class: klasse('dk-traeger', u.kennung) }),
      [t('Träger {name}: {masse}', { name: u.kennung, masse }), ...texte(u.kennung)]));
    namen.append(text(viertel(v, punkte), u.kennung, 'dk-name ist-klein'));
  }
  // Die Bänder, die die Rechnung selbst legte: fein gestrichelt, ohne Eintrag im Projekt.
  for (const b of daten?.gerechnet ? daten.baender || [] : []) {
    traeger.append(mitTitel(svgEl('path', { d: pfad(v, b.ecken), class: 'dk-band' }),
      [t('Band {name} {art}: b = {b} m – von der Rechnung gelegt', { name: b.name, art: b.art, b: zahlText(b.breite, 2) })]));
    namen.append(text(viertel(v, b.achse), b.name, 'dk-name ist-klein ist-band'));
  }

  const lager = svgEl('g');
  for (const l of decke.linienlager || []) {
    const punkte = orte([l.von, l.bis]);
    if (!punkte) continue;
    const [p, q] = punkte.map((x) => nachBild(v, x));
    if (l.eingespannt && l.vertikal) lager.append(svgEl('path', { d: schraffur(p, q), class: 'dk-schraffur' }));
    lager.append(mitTitel(svgEl('path', { d: pfad(v, punkte, false), class: klasse(lagerKlasse(l), l.kennung) }),
      [lagerTitel(l), ...texte(l.kennung)]));
  }

  const stuetzen = svgEl('g');
  for (const s of decke.stuetzen || []) {
    const ort = lagen.get(s.knoten);
    if (!ort) continue;
    const [x, y] = nachBild(v, ort);
    const b = Math.max(STUETZE_MINDESTENS, (s.b_x / 1000) * v.massstab);
    const h = Math.max(STUETZE_MINDESTENS, (s.b_y / 1000) * v.massstab);
    stuetzen.append(mitTitel(svgEl('rect', {
      x: (x - b / 2).toFixed(1), y: (y - h / 2).toFixed(1), width: b.toFixed(1), height: h.toFixed(1),
      class: klasse('dk-stuetze', s.kennung),
    }), [t('Stütze {name}: {bx} × {by} mm', { name: s.kennung, bx: zahlText(s.b_x, 0), by: zahlText(s.b_y, 0) }),
      ...texte(s.kennung)]));
    namen.append(text([x + b / 2 + 3, y - h / 2 - 3], s.kennung, 'dk-name ist-klein'));
  }

  const schnitte = svgEl('g');
  for (const s of decke.schnitte || []) {
    const punkte = orte([s.von, s.bis]);
    if (!punkte) continue;
    const [p, q] = punkte.map((x) => nachBild(v, x));
    const lang = abstand(p, q);
    schnitte.append(mitTitel(svgEl('path', { d: pfad(v, punkte, false), class: klasse('dk-schnitt', s.kennung) }),
      [t('Schnitt {name}: {von} → {bis}', { name: s.kennung, von: s.von, bis: s.bis }), ...texte(s.kennung)]));
    if (lang < 1) continue;
    const richtung = einheit(minus(q, p));
    for (const [ende, weg] of [[p, -1], [q, 1]]) {
      schnitte.append(svgEl('path', {
        d: `M${(ende[0] - richtung[1] * 7).toFixed(1)} ${(ende[1] + richtung[0] * 7).toFixed(1)} `
          + `L${(ende[0] + richtung[1] * 7).toFixed(1)} ${(ende[1] - richtung[0] * 7).toFixed(1)}`,
        class: 'dk-schnitt-ende',
      }));
      namen.append(text([ende[0] + weg * richtung[0] * 16, ende[1] + weg * richtung[1] * 16], s.kennung, 'dk-name ist-schnitt'));
    }
  }

  g.append(flaechen, unter || unterlage(v, daten, was), zonen, umrisse, traeger, lager, stuetzen,
    ...(lastfall ? [lasten(v, decke, lastfall, { orte, klasse, texte, namen })] : []), schnitte, namen);
  return g;
}

/** So breit ist ein Grundriss auf seiner Karte, und so hoch höchstens und mindestens -- px. */
const BILD = { breite: 720, hoehe: [260, 560], rand: 24 };

/**
 * Ein Grundriss als Bild, fest im Massstab: die Decke, wie sie im Projekt
 * steht, und darunter, was die letzte Rechnung zu ihr sagt (`was`). Ein
 * Ergebnisbild gibt seine eigenen Ebenen, je eine Funktion der Ansicht:
 * `unter` statt dessen, was die Rechnung unter die Teile legt, `oben` über
 * allem. `rand` lässt Platz für das, was über den Umriss hinaus steht.
 */
export function grundrissBild(decke, daten, was, { unter = null, oben = null, rand = BILD.rand } = {}) {
  const umriss = umrissVon(decke.knoten.map((k) => [k.x, k.y]), [[0, 0], [10, 8]]);
  const [[x0, y0], [x1, y1]] = umriss;
  const breit = Math.max(x1 - x0, 1);
  const hoch = Math.max(y1 - y0, 1);
  const hoehe = Math.min(BILD.hoehe[1], Math.max(BILD.hoehe[0],
    (hoch / breit) * (BILD.breite - 2 * rand) + 2 * rand));
  const v = ansichtNeu([1e-3, 1e5]);
  Object.assign(v, { breite: BILD.breite, hoehe });
  einpassen(v, umriss, { rand });
  const svg = svgEl('svg', { viewBox: `0 0 ${BILD.breite} ${hoehe.toFixed(0)}`, class: 'gb-bild dk-bild' });
  svg.append(grundriss(v, decke, daten, { was, unter: unter ? unter(v) : null }), ...(oben ? oben(v) : []));
  return svg;
}
