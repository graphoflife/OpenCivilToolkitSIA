/**
 * bo_bild.js -- eine Böschung im Schnitt, gezeichnet.
 *
 * Was eine Böschung im Bild zeigt, im Zeichenfenster wie auf ihrer Karte im
 * Reiter «Diagramme»: je Schicht ihre Fläche, getönt in einer eigenen Farbe,
 * darüber die Linie ihrer Oberkante mit ihrem Namen, der
 * Grundwasserspiegel blau gestrichelt mit seinem Zeichen, die Absenkung
 * blau gepunktet, ebenso mit Zeichen, je Gleitkreis
 * sein Mittelpunkt, je Gleitpolygon sein Zug und je Suchraster sein
 * Viereck. Beide Bilder rufen dieselbe Funktion, jedes mit seiner Ansicht
 * `v` (cad_ansicht.js).
 *
 * DIE GLEITKREISE: schneidet einer einen Gleitkörper, zeigt der Kern
 * (`koerper`, boeschungsdaten.py) seine Gleitfläche als Bogen, die Grenzen
 * der Lamellen und F -- grün, wo der Nachweis erfüllt ist, rot, wo nicht.
 * Ohne Gleitkörper und solange er gewählt ist, steht der ganze Kreis
 * gestrichelt da: so sieht man, wo er liegt. Ein Kreis, der ausschliesst,
 * zeigt seinen Gleitkörper grau getönt (`ausgeschlossen`).
 *
 * DIE GLEITPOLYGONE: ihr Zug steht gestrichelt da, Punkt um Punkt, und
 * darüber wie beim Kreis die Gleitfläche mit Lamellen und F, wo er einen
 * Gleitkörper schneidet -- ohne Radien.
 *
 * DIE SUCHRASTER: je Zelle zwischen vier Mittelpunkten die Farbe ihres
 * mittleren F, je Mittelpunkt ein Punkt in der Farbe seines F -- des
 * kleinsten seiner Radien --, darüber die Linien gleichen F mit ihrer Zahl;
 * kräftig, wo F am kleinsten ist, weiss ab dem oberen Ende der Skala, die
 * für alle Raster gilt (`skala`). Der Kreis, den eines fand, steht wie ein
 * Gleitkreis da, mit dem Namen des Rasters; das Gleitpolygon seiner
 * Polygonsuche wie eines von Hand.
 *
 * DIE LASTEN liegen auf dem Gelände: ihre Pfeile stehen auf dem Gelände
 * zwischen den x ihrer Enden, wie der Kern es fand (`lasten`,
 * boeschungsdaten.py) -- bis zu seiner Antwort auf der Strecke zwischen
 * ihnen. DIE WÄNDE stehen kräftig da, vom Kopf zum Fuss; DIE ANKER mit
 * ihrem Kopf quer, dünn ihre freie Länge, kräftig ihr Verankerungskörper.
 * Wo eine Gleitfläche eine Wand oder einen Anker kreuzt, der den Körper
 * hält, steht ein Punkt mit ΔR_d (`halt`, vom Kern).
 *
 * DIE FLÄCHEN kommen vom Kern (`flaechen`, boeschungsdaten.py): wie weit
 * eine Schicht hinunter reicht -- bis zur nächsten Linie, die unterste bis
 * unter den tiefsten Punkt --, weiss nur er. Solange sie zu einer früheren
 * Zeichnung gehören, stehen sie blass; lassen sich die Linien nicht lesen,
 * fehlen sie, und die Linien stehen allein.
 *
 * Gerechnet wird hier nichts: nur Lagen fürs Auge -- wo ein Name steht, wo
 * das Zeichen des Wassers, wo im Bild der Verankerungskörper beginnt.
 */

import {
  ansichtNeu, einpassen, nachBild, pfad, text, zahlText,
} from './cad_ansicht.js';
import { streckenlast } from './bs_symbole.js';
import { mitTitel, umrissVon } from './cad_app.js';
import { el, svgEl } from './dom.js';
import { wasserzeichen } from './gb_skizze.js';

/** Wie viele Farben die Schichten haben -- die siebte nimmt wieder die erste. */
const FARBEN = 6;

/** Wie lang die Pfeile einer Last sind und wie breit der Kopf eines Ankers, zu jeder Seite -- px. */
const LASTPFEIL = 22;
const ANKERKOPF = 6;

/** Die Wörter, wo die Aufrufer keine geben: ein Wert steht, wie er ist. */
const ROHE_WORTE = { boden: () => '', lastart: (w) => w, widerstand: (w) => w };

/** Eine Zahl mit dem Minus der Schrift: «−12.5». */
const mitMinus = (wert, stellen) => zahlText(wert, stellen).replace('-', '−');

/** Eine Strecke von `p` nach `q`, im Bild. */
const strecke = (p, q) => `M${p[0].toFixed(1)} ${p[1].toFixed(1)}L${q[0].toFixed(1)} ${q[1].toFixed(1)}`;

/** Die Orte einer Linie, in m -- null, wenn einer ihrer Knoten fehlt. */
function ortVon(lagen, knoten) {
  const punkte = knoten.map((k) => lagen.get(k));
  return punkte.some((p) => !p) || punkte.length < 2 ? null : punkte;
}

/**
 * Wo auf einer Linie ihr Name stehen kann, im Bild, die liebste Stelle
 * zuerst: die Mitte ihrer längsten Strecke, dann weiter aussen auf dieser,
 * dann die Mitten der übrigen Strecken, die längeren zuerst.
 */
function stellenImBild(v, punkte) {
  const bild = punkte.map((p) => nachBild(v, p));
  const laenge = ([a, b]) => Math.hypot(b[0] - a[0], b[1] - a[1]);
  const strecken = bild.slice(1).map((b, i) => [bild[i], b]).sort((s, t) => laenge(t) - laenge(s));
  const auf = ([a, b], t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
  return [...[0.5, 0.3, 0.7, 0.15, 0.85].map((t) => auf(strecken[0], t)),
    ...strecken.slice(1).map((s) => auf(s, 0.5))];
}

/** So weit unter seiner Linie steht der Name einer Schicht und eines Gleitpolygons -- px. */
const UNTER_DER_LINIE = 14;

/**
 * Wie viel Platz ein Name an der Stelle `[x, y]` seiner Linie braucht, in
 * px, links, oben, rechts, unten -- geschätzt aus der Zahl seiner Zeichen:
 * der einer Schicht steht unter ihrer Linie, das Zeichen des Wassers auf
 * seiner, rechts davon sein Name (wasserzeichen, gb_skizze.js).
 */
const schichtkasten = (name) => ([x, y]) => [x - 2, y + UNTER_DER_LINIE - 8,
  x + 6 * name.length + 2, y + UNTER_DER_LINIE + 8];
const wasserkasten = (name) => ([x, y]) => [x - 9, y - 15, x + 14 + 7.5 * name.length, y + 10];

/**
 * Die erste der `stellen`, an der ein Name mit dem Kasten `kasten(stelle)`
 * keinen schon gesetzten berührt -- sonst die erste. Sein Kasten kommt zu
 * den gesetzten (`belegt`): so steht der Name einer Schicht nicht auf dem
 * Zeichen einer Absenkung, die unter der Mitte der Böschung durchgeht.
 */
function freieStelle(stellen, kasten, belegt) {
  const frei = (k) => belegt.every((b) => k[2] < b[0] || k[0] > b[2] || k[3] < b[1] || k[1] > b[3]);
  const stelle = stellen.find((s) => frei(kasten(s))) ?? stellen[0];
  belegt.push(kasten(stelle));
  return stelle;
}

/**
 * Wie es um einen Gleitkörper des Kerns steht: erfüllt -- auch, wo Wände
 * und Anker ihn allein halten --, nicht erfüllt, oder ohne Einwirkung.
 */
const urteilVon = (k) => {
  if (k.F === null) return k.gehalten ? 'erfuellt' : 'ohne';
  return k.erfuellt ? 'erfuellt' : 'verfehlt';
};

/** Wer einen Gleitkörper hält, als Satz -- leer ohne Wand und Anker, die es tun. */
const haltSatz = (k) => (k.halt?.length
  ? ` Es halten ${k.halt.map((h) => `${h.name} mit ΔR_d = ${mitMinus(h.delta_R, 1)} kN/m`).join(', ')}.` : '');

/**
 * Was der Kern zu einem Gleitkreis oder Gleitpolygon mit Gleitkörper sagt,
 * in einem Satz -- im Fenster wie im Titel seiner Gleitfläche: dazu, welcher
 * Lastfall zählt, wo es nicht der erste ist, und wer ihn hält.
 */
export function kreisText(k) {
  if (k.F === null && k.gehalten) {
    return `Wände und Anker halten allein, was den Gleitkörper treibt – erfüllt.${haltSatz(k)}`;
  }
  if (k.F === null) return 'Nichts treibt den Gleitkörper: Keine Einwirkung → kein Nachweis.';
  const ohne = k.massgebend ? ` Es zählt der Lastfall ${k.massgebend}.` : '';
  return `F = ${zahlText(k.F, 2)} mit den Bemessungswerten der Festigkeit, Erfüllungsgrad `
    + `F / γ_R = ${zahlText(k.grad, 2)} – ${k.erfuellt ? 'erfüllt' : 'nicht erfüllt'}.${ohne}${haltSatz(k)}`;
}

/** F als Wort neben dem Namen eines Kreises: «F = 1.16» -- «gehalten» oder «keine Einwirkung». */
const fWort = (k) => {
  if (k.F !== null) return `F = ${zahlText(k.F, 2)}`;
  return k.gehalten ? 'gehalten' : 'keine Einwirkung';
};

/**
 * Ein Gleitkörper des Kerns `k`: die Grenzen seiner Lamellen, beim Kreis
 * die Radien zu seinen Enden, die Gleitfläche, darauf ein Punkt, wo sie
 * eine Wand oder einen Anker kreuzt, der hält, mit ΔR_d.
 */
function gleitkoerper(v, k, titel) {
  const g = svgEl('g');
  for (const [xs, unten, oben] of k.lamellen) {
    g.append(svgEl('path', { d: pfad(v, [[xs, unten], [xs, oben]], false), class: 'bo-lamelle' }));
  }
  if (k.mitte) {
    const radien = [k.linie[0], k.mitte, k.linie[k.linie.length - 1]];
    g.append(svgEl('path', { d: pfad(v, radien, false), class: 'bo-radius' }));
  }
  g.append(mitTitel(svgEl('path', { d: pfad(v, k.linie, false), class: 'bo-gleitflaeche' }), titel));
  for (const h of k.halt || []) {
    const [x, y] = nachBild(v, h.ort);
    const wort = `${h.name}: ΔR_d = ${mitMinus(h.delta_R, 1)} kN/m`;
    g.append(mitTitel(svgEl('circle', { cx: x.toFixed(1), cy: y.toFixed(1), r: 3.5, class: 'bo-halt' }),
      [`${wort} – so viel hält ${h.name} dem Gleitkörper ${k.name} entgegen`]),
    text(x + 6, y + 13, wort, 'bo-halttext', 'start'));
  }
  return g;
}

/**
 * Die Lasten: je eine ihre Pfeile auf das Gelände unter ihr (`lasten`, vom
 * Kern), am breitesten Stück q und ihre Art -- bis zu seiner Antwort, und
 * wo er sie nicht rechnet, auf die Strecke zwischen ihren Enden; rot, was
 * er an ihr beanstandet. Über einem senkrechten Sprung steht kein Pfeil;
 * ohne ein Stück mit Breite steht nur ihre Strecke da.
 */
function lastbild(v, modell, lagen, {
  lasten, fehler, texte, worte,
}) {
  const g = svgEl('g', { class: 'bo-lasten' });
  for (const e of modell.lasten || []) {
    const kern = lasten.find((x) => x.name === e.kennung);
    const punkte = kern?.linie.length ? kern.linie : ortVon(lagen, [e.von, e.bis]);
    if (!punkte) continue;
    const rot = fehler(e.kennung) ? ' ist-fehler' : '';
    const wort = `q = ${zahlText(e.q, 1)} kPa, ${worte.lastart(e.art)}`;
    const teil = mitTitel(svgEl('g'), [`Last ${e.kennung}: ${wort}`, ...texte(e.kennung)]);
    const bild = punkte.map((p) => nachBild(v, p));
    const stuecke = bild.slice(1).map((q, i) => [bild[i], q]).filter(([p, q]) => Math.abs(q[0] - p[0]) > 0.5);
    const breite = ([p, q]) => Math.abs(q[0] - p[0]);
    const breitestes = stuecke.reduce((a, b) => (breite(b) > breite(a) ? b : a), stuecke[0]);
    for (const s of stuecke) {
      teil.append(streckenlast(s[0], s[1], [0, 1], LASTPFEIL, LASTPFEIL, s === breitestes ? wort : '',
        `bs-last${rot}`));
    }
    if (!stuecke.length) teil.append(svgEl('path', { d: pfad(v, punkte, false), class: `bo-laststrecke${rot}` }));
    g.append(teil);
  }
  return g;
}

/** Die Wände: je eine kräftig vom Kopf zum Fuss, ihr Name am Kopf -- rot, was der Kern an ihr beanstandet. */
function wandbild(v, modell, lagen, { fehler, texte, worte }) {
  const g = svgEl('g', { class: 'bo-waende' });
  for (const w of modell.waende || []) {
    const punkte = ortVon(lagen, [w.von, w.bis]);
    if (!punkte) continue;
    const rot = fehler(w.kennung) ? ' ist-fehler' : '';
    const werte = w.widerstand === 'von_hand' ? `R_d = ${zahlText(w.R_d, 1)} kN/m`
      : `M_Rd = ${zahlText(w.M_Rd, 1)} kNm/m, V_Rd = ${zahlText(w.V_Rd, 1)} kN/m`;
    g.append(mitTitel(svgEl('path', { d: pfad(v, punkte, false), class: `bo-wand${rot}` }),
      [`Wand ${w.kennung}, Widerstand ${worte.widerstand(w.widerstand)}: ${werte}`, ...texte(w.kennung)]));
    const [x, y] = nachBild(v, punkte[0][1] >= punkte[1][1] ? punkte[0] : punkte[1]);
    g.append(text(x + 7, y - 5, w.kennung, `bo-teilname${rot}`, 'start'));
  }
  return g;
}

/**
 * Die Anker: je einer sein Kopf quer zu ihm, dünn seine freie Länge,
 * kräftig sein Verankerungskörper, die letzten l_v -- ganz kräftig, wo l_v
 * länger ist als er --, sein Name über der freien Länge; rot, was der Kern
 * an ihm beanstandet.
 */
function ankerbild(v, modell, lagen, { fehler, texte }) {
  const g = svgEl('g', { class: 'bo-anker' });
  for (const z of modell.anker || []) {
    const punkte = ortVon(lagen, [z.von, z.bis]);
    if (!punkte) continue;
    const rot = fehler(z.kennung) ? ' ist-fehler' : '';
    const teil = mitTitel(svgEl('g', { class: `bo-ankerteil${rot}` }), [
      `Anker ${z.kennung}: P_0 = ${zahlText(z.P_0, 1)} kN, γ_A = ${zahlText(z.gamma_A, 2)}, `
        + `R_k = ${zahlText(z.R_k, 1)} kN, γ_M = ${zahlText(z.gamma_M, 2)}, s = ${zahlText(z.abstand, 2)} m, `
        + `l_v = ${zahlText(z.l_v, 2)} m`, ...texte(z.kennung)]);
    const [p, q] = punkte.map((x) => nachBild(v, x));
    const l = Math.hypot(q[0] - p[0], q[1] - p[1]);
    if (l > 1) {
      const t = Math.max(0, 1 - z.l_v / Math.hypot(punkte[1][0] - punkte[0][0], punkte[1][1] - punkte[0][1]));
      const s = [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t];
      const n = [(-(q[1] - p[1]) / l) * ANKERKOPF, ((q[0] - p[0]) / l) * ANKERKOPF];
      const oben = n[1] > 0 ? [-n[0], -n[1]] : n;
      teil.append(svgEl('path', { d: strecke(p, s), class: 'bo-ankerfrei' }),
        svgEl('path', { d: strecke(s, q), class: 'bo-verankerung' }),
        svgEl('path', { d: strecke([p[0] - n[0], p[1] - n[1]], [p[0] + n[0], p[1] + n[1]]), class: 'bo-ankerkopf' }),
        text((p[0] + s[0]) / 2 + 2.2 * oben[0], (p[1] + s[1]) / 2 + 2.2 * oben[1] + 3.5, z.kennung,
          `bo-teilname${rot}`));
    }
    g.append(teil);
  }
  return g;
}

/** Der Name eines Gleitpolygons, unter der Mitte der längsten Strecke seines Zugs `punkte`. */
function polygonname(v, punkte, name) {
  const [[x, y]] = stellenImBild(v, punkte);
  return text(x, y + UNTER_DER_LINIE, name, 'bo-kreisname');
}

/** Der Mittelpunkt `m` eines Kreises als Kreuz, daneben sein Name. */
function mittelpunkt(v, m, name) {
  const [x, y] = nachBild(v, m);
  return [svgEl('path', { d: `M${x - 5} ${y}h10M${x} ${y - 5}v10`, class: 'bo-mitte' }),
    text(x + 7, y - 7, name, 'bo-kreisname', 'start')];
}

/**
 * Die Gleitkreise: je einer sein Mittelpunkt mit Namen, mit Gleitkörper die
 * Gleitfläche, die Grenzen der Lamellen und die Radien zu ihren Enden, und
 * F neben dem Namen; einer, der ausschliesst, seinen Gleitkörper grau
 * getönt; ohne ihn, oder gewählt, der ganze Kreis gestrichelt.
 */
function kreisbild(v, modell, lagen, {
  koerper: alle, ausgeschlossen, fehler, texte, alt, gewaehlt,
}) {
  const g = svgEl('g', { class: 'bo-kreise' });
  for (const kreis of modell.gleitkreise || []) {
    const m = lagen.get(kreis.knoten);
    if (!m) continue;
    const aus = Boolean(kreis.ausschliessen);
    const k = aus ? null : alle.find((x) => x.name === kreis.kennung);
    const koerper = aus ? ausgeschlossen.find((x) => x.name === kreis.kennung) : null;
    const urteil = fehler(kreis.kennung) ? 'fehler' : (aus && 'aus') || (k && urteilVon(k)) || 'offen';
    const teil = svgEl('g', { class: `bo-kreis ist-${urteil}${(k || koerper) && alt ? ' ist-alt' : ''}` });
    const titel = [`Gleitkreis ${kreis.kennung}, r = ${zahlText(kreis.r, 2)} m`,
      ...(aus ? ['Schliesst aus: nicht nachgewiesen, begrenzt die Suche'] : []), ...(k ? [kreisText(k)] : []),
      ...texte(kreis.kennung)];
    if (koerper) {
      teil.append(mitTitel(svgEl('path', { d: pfad(v, koerper.umriss), class: 'bo-ausgeschlossen' }), titel));
    }
    if (!(k || koerper) || gewaehlt(kreis.kennung)) {
      const [x, y] = nachBild(v, m);
      teil.append(mitTitel(svgEl('circle', {
        cx: x.toFixed(1), cy: y.toFixed(1), r: (kreis.r * v.massstab).toFixed(1), class: 'bo-kreisumriss',
      }), titel));
    }
    if (k) teil.append(gleitkoerper(v, k, titel));
    const name = (aus && `${kreis.kennung} · ausgeschlossen`) || (k && `${kreis.kennung} · ${fWort(k)}`)
      || kreis.kennung;
    teil.append(...mittelpunkt(v, m, name));
    g.append(teil);
  }
  return g;
}

/**
 * Die Gleitpolygone: je eines sein Zug gestrichelt -- rot, was der Kern an
 * ihm beanstandet --, mit Gleitkörper darüber die Gleitfläche, die Grenzen
 * der Lamellen und F neben dem Namen.
 */
function polygonbild(v, modell, lagen, {
  koerper, fehler, texte, alt,
}) {
  const g = svgEl('g', { class: 'bo-kreise' });
  for (const zug of modell.polygone || []) {
    const punkte = ortVon(lagen, zug.knoten);
    if (!punkte) continue;
    const k = koerper.find((x) => x.name === zug.kennung);
    const urteil = fehler(zug.kennung) ? 'fehler' : (k && urteilVon(k)) || 'offen';
    const teil = svgEl('g', { class: `bo-kreis ist-${urteil}${k && alt ? ' ist-alt' : ''}` });
    const titel = [`Gleitpolygon ${zug.kennung}, nach Janbu`, ...(k ? [kreisText(k)] : []), ...texte(zug.kennung)];
    teil.append(mitTitel(svgEl('path', { d: pfad(v, punkte, false), class: 'bo-kreisumriss' }), titel));
    if (k) teil.append(gleitkoerper(v, k, titel));
    teil.append(polygonname(v, punkte, k ? `${zug.kennung} · ${fWort(k)}` : zug.kennung));
    g.append(teil);
  }
  return g;
}

// ===========================================================================
// Die Suchraster
// ===========================================================================

/** Die Farbe eines F im Farbfeld: kräftig am unteren Ende der Skala, weiss ab ihrem oberen. */
function feldfarbe(F, skala) {
  if (!skala) return 'var(--suchfeld)';
  const [von, bis] = skala;
  const t = Math.max(0, Math.min(1, (bis - F) / (bis - von)));
  return `color-mix(in srgb, var(--suchfeld) ${(100 * t).toFixed(1)}%, var(--feld-null))`;
}

/** Welche Ecke eines Vierecks im Bild oben links liegt -- dort steht sein Name. */
function obenLinks(v, ecken) {
  return ecken.map((p) => nachBild(v, p))
    .reduce((a, b) => (b[1] < a[1] - 0.5 || (Math.abs(b[1] - a[1]) <= 0.5 && b[0] < a[0]) ? b : a));
}

/**
 * Das Farbfeld eines Rasters, wie der Kern es gerechnet hat (`kern`):
 * Zellen, Linien gleichen F und Punkte -- siehe Dateikopf. Eine Zelle mit
 * einem Mittelpunkt ohne F bleibt leer, sein Punkt grau.
 */
function farbfeld(v, kern, skala) {
  const g = mitTitel(svgEl('g', { class: 'bo-feld' }),
    [`Suchraster ${kern.name}: je Mittelpunkt das kleinste F seiner Radien`]);
  const { punkte, werte } = kern;
  for (let j = 0; j + 1 < punkte.length; j += 1) {
    for (let i = 0; i + 1 < punkte[j].length; i += 1) {
      const ecken = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]];
      const w = ecken.map(([a, b]) => werte[b][a]);
      if (w.some((x) => x === null)) continue;
      const f = feldfarbe(w.reduce((s, x) => s + x, 0) / 4, skala);
      g.append(svgEl('path', {
        d: pfad(v, ecken.map(([a, b]) => punkte[b][a])), class: 'bo-zelle', style: `fill: ${f}; stroke: ${f}`,
      }));
    }
  }
  for (const { F, linien } of kern.isolinien) {
    for (const zug of linien) g.append(svgEl('path', { d: pfad(v, zug, false), class: 'bo-isolinie' }));
    const laengste = linien.reduce((a, b) => (b.length > a.length ? b : a), []);
    if (!laengste.length) continue;
    const [x, y] = nachBild(v, laengste[Math.floor(laengste.length / 2)]);
    g.append(text(x, y + 3.5, zahlText(F, 2), 'bo-isotext'));
  }
  punkte.forEach((reihe, j) => reihe.forEach((p, i) => {
    const [x, y] = nachBild(v, p);
    const w = werte[j][i];
    g.append(svgEl('circle', {
      cx: x.toFixed(1), cy: y.toFixed(1), r: 2.2, class: w === null ? 'bo-rasterpunkt ist-leer' : 'bo-rasterpunkt',
      style: w === null ? null : `fill: ${feldfarbe(w, skala)}`,
    }));
  }));
  return g;
}

/**
 * Die Suchraster: je eines sein Viereck gestrichelt mit Namen -- rot, was
 * der Kern an ihm beanstandet --, darin sein Farbfeld (`raster`, vom Kern),
 * der Kreis, den es fand, und das Gleitpolygon seiner Polygonsuche. `unten`
 * liegt unter den Linien der Schichten, `oben` bei den Gleitkreisen.
 */
function rasterbild(v, modell, lagen, {
  raster, skala, fehler, texte, alt,
}) {
  const unten = svgEl('g', { class: alt ? 'bo-raster ist-alt' : 'bo-raster' });
  const oben = svgEl('g', { class: 'bo-kreise' });
  for (const r of modell.raster || []) {
    const kern = raster.find((x) => x.name === r.kennung);
    if (kern?.punkte.length) unten.append(farbfeld(v, kern, skala));
    const ecken = ortVon(lagen, r.knoten);
    if (ecken) {
      const rot = fehler(r.kennung) ? ' ist-fehler' : '';
      unten.append(mitTitel(svgEl('path', { d: pfad(v, ecken), class: `bo-rasterumriss${rot}` }),
        [`Suchraster ${r.kennung}`, ...(kern?.text ? [kern.text] : []), ...texte(r.kennung)]));
      const [x, y] = obenLinks(v, ecken);
      unten.append(text(x, y - 6, r.kennung, `bo-rastername${rot}`, 'start'));
    }
    const k = kern?.kreis;
    if (k) {
      const teil = svgEl('g', { class: `bo-kreis ist-${urteilVon(k)}${alt ? ' ist-alt' : ''}` });
      teil.append(gleitkoerper(v, k, [`Der ungünstigste Kreis des Suchrasters ${r.kennung}, `
        + `r = ${zahlText(k.r, 2)} m`, kreisText(k)]), ...mittelpunkt(v, k.mitte, `${r.kennung} · ${fWort(k)}`));
      oben.append(teil);
    }
    const z = kern?.polygon;
    if (z) {
      const teil = svgEl('g', { class: `bo-kreis ist-${urteilVon(z)}${alt ? ' ist-alt' : ''}` });
      teil.append(gleitkoerper(v, z, [`Das ungünstigste Gleitpolygon vom Kreis des Suchrasters ${r.kennung} aus, `
        + 'nach Janbu', kreisText(z)]), polygonname(v, z.linie, `${z.name} · ${fWort(z)}`));
      oben.append(teil);
    }
  }
  return { unten, oben };
}

/**
 * Die Böschung `modell` (der Eintrag) in der Ansicht `v`: die Flächen des
 * Kerns, die Suchraster, die Linien der Schichten, der Grundwasserspiegel,
 * die Wände, die Anker, die Lasten, die Gleitpolygone, die Gleitkreise und
 * die Namen. `fehler(kennung)` und `texte(kennung)` sind die Meldungen des
 * Kerns (meldungenJe, cad_app.js) -- rot, was er beanstandet; `worte` sagt
 * in Worten, was der Boden einer Schicht ist (`boden`), die Art einer Last
 * (`lastart`) und der Widerstand einer Wand (`widerstand`); `koerper`,
 * `raster`, `skala`, `ausgeschlossen` und `lasten` sind die Gleitkörper der
 * Kreise und Polygone, die Farbfelder, die ausgeschlossenen Körper und das
 * Gelände unter den Lasten, vom Kern; `alt`, ob sie zu einer früheren
 * Zeichnung gehören; `gewaehlt(kennung)`, ob ein Kreis gewählt ist.
 */
export function boeschung(v, modell, {
  fehler = () => false, texte = () => [], flaechen = [], koerper = [], raster = [], skala = null,
  ausgeschlossen = [], lasten = [], alt = false, worte = ROHE_WORTE, gewaehlt = () => false,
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
  const belegt = [];
  for (const s of modell.schichten || []) {
    const punkte = ortVon(lagen, s.knoten);
    if (!punkte) continue;
    linien.append(mitTitel(svgEl('path', { d: pfad(v, punkte, false), class: klasse('bo-linie', s.kennung) }),
      [`Schicht ${s.kennung}: ${worte.boden(s)}`, ...texte(s.kennung)]));
    const [x, y] = freieStelle(stellenImBild(v, punkte), schichtkasten(s.kennung), belegt);
    namen.append(text(x, y + UNTER_DER_LINIE, s.kennung, 'dk-name ist-klein'));
  }
  const wasser = svgEl('g');
  for (const [liste, grund, wort] of [['grundwasser', 'gb-wasser bo-wasser', 'Grundwasserspiegel'],
    ['absenkung', 'gb-wasser bo-wasser bo-absenkung', 'Absenkung']]) {
    for (const w of modell[liste] || []) {
      const punkte = ortVon(lagen, w.knoten);
      if (!punkte) continue;
      wasser.append(mitTitel(svgEl('path', { d: pfad(v, punkte, false), class: klasse(grund, w.kennung) }),
        [`${wort} ${w.kennung}`, ...texte(w.kennung)]));
      wasser.append(wasserzeichen(freieStelle(stellenImBild(v, punkte), wasserkasten(w.kennung), belegt),
        w.kennung));
    }
  }
  const suche = rasterbild(v, modell, lagen, {
    raster, skala, fehler, texte, alt,
  });
  const teile = { fehler, texte, worte };
  g.append(flaechenGruppe, suche.unten, linien, wasser, wandbild(v, modell, lagen, teile),
    ankerbild(v, modell, lagen, teile), lastbild(v, modell, lagen, { ...teile, lasten }),
    polygonbild(v, modell, lagen, {
      koerper, fehler, texte, alt,
    }), kreisbild(v, modell, lagen, {
      koerper, ausgeschlossen, fehler, texte, alt, gewaehlt,
    }), suche.oben, namen);
  return g;
}

/** So breit ist ein Bild auf seiner Karte, und so hoch höchstens und mindestens -- px. */
const BILD = { breite: 720, hoehe: [240, 520], rand: 40 };

/**
 * Die Gleitkörper des Kerns, die nachgewiesen werden: die der Kreise und
 * Polygone von Hand und die der Suchraster mit ihrer Polygonsuche.
 */
const alleKoerper = (daten) => [...(daten?.koerper || []),
  ...(daten?.raster || []).flatMap((r) => [r.kreis, r.polygon]).filter(Boolean)];

/**
 * Die Böschung als Bild, fest im Massstab -- über die Flächen, Farbfelder
 * und Gleitflächen des Kerns (`daten`, boeschungsdaten.py), so weit sie
 * reichen; `worte` wie bei `boeschung`.
 */
export function boeschungBild(modell, daten, worte) {
  const punkte = (modell.knoten || []).map((k) => [k.x, k.y]);
  for (const f of daten?.flaechen || []) punkte.push(...f.ecken);
  for (const k of alleKoerper(daten)) punkte.push(...k.linie, ...(k.mitte ? [k.mitte] : []));
  for (const r of daten?.raster || []) punkte.push(...r.punkte.flat());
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
  svg.append(boeschung(v, modell, {
    flaechen: daten?.flaechen || [], koerper: daten?.koerper || [], raster: daten?.raster || [],
    skala: daten?.skala || null, ausgeschlossen: daten?.ausgeschlossen || [], lasten: daten?.lasten || [],
    worte,
  }));
  return svg;
}

/** Ein Anker im Kleinen, für die Legende: sein Kopf, die freie Länge, der Verankerungskörper. */
function ankerprobe() {
  const g = svgEl('g');
  g.append(svgEl('path', { d: 'M2 3v8', class: 'bo-ankerkopf' }),
    svgEl('path', { d: 'M2 7h11', class: 'bo-ankerfrei' }), svgEl('path', { d: 'M13 7h11', class: 'bo-verankerung' }));
  return g;
}

/**
 * Was die Farben im Bild heissen -- je Schicht ihr Boden --, darunter der
 * Grundwasserspiegel, die Lasten, Wände und Anker, die Gleitflächen, die es
 * im Bild gibt, je nach ihrem Urteil, ausgeschlossene Gleitkörper, die
 * Punkte, an denen Wände und Anker halten, und die Skala der Suchraster
 * (alles vom Kern, `daten`).
 */
export function boeschungLegende(modell, worte, daten) {
  const koerper = alleKoerper(daten);
  const probe = (inhalt, wort) => {
    const svg = svgEl('svg', { viewBox: '0 0 26 14', width: 26, height: 14, 'aria-hidden': 'true' });
    svg.append(inhalt);
    return el('span.dk-legende-eintrag', {}, [svg, wort]);
  };
  return el('div.dk-legende', {}, [
    ...(modell.schichten || []).map((s, i) => probe(svgEl('rect', {
      x: 1, y: 2, width: 24, height: 10, class: `bo-schicht ist-farbe-${i % FARBEN}`,
    }), `${s.kennung}: ${worte.boden(s)}`)),
    (modell.grundwasser || []).length
      ? probe(svgEl('path', { d: 'M1 7h24', class: 'gb-wasser' }), 'Grundwasserspiegel') : null,
    (modell.absenkung || []).length ? probe(svgEl('path', { d: 'M1 7h24', class: 'gb-wasser bo-absenkung' }),
      'Grundwasser nach der raschen Absenkung') : null,
    (modell.lasten || []).length ? probe(svgEl('path', {
      d: 'M2 2h22 M5 2v10 M13 2v10 M21 2v10 M1 12.5h24', class: 'bs-last',
    }), 'Last auf dem Gelände') : null,
    (modell.waende || []).length ? probe(svgEl('path', { d: 'M13 1v12', class: 'bo-wand' }), 'Wand') : null,
    (modell.anker || []).length ? probe(ankerprobe(), 'Anker, kräftig sein Verankerungskörper') : null,
    ...[['erfuellt', 'Gleitfläche, erfüllt'], ['verfehlt', 'Gleitfläche, nicht erfüllt'],
      ['ohne', 'Gleitfläche ohne Einwirkung']]
      .filter(([urteil]) => koerper.some((k) => urteilVon(k) === urteil))
      .map(([urteil, wort]) => {
        const g = svgEl('g', { class: `bo-kreis ist-${urteil}` });
        g.append(svgEl('path', { d: 'M1 3Q13 17 25 5', class: 'bo-gleitflaeche' }));
        return probe(g, wort);
      }),
    daten?.ausgeschlossen?.length ? probe(svgEl('path', { d: 'M1 3Q13 17 25 3z', class: 'bo-ausgeschlossen' }),
      'Gleitkörper ausgeschlossen') : null,
    koerper.some((k) => k.halt?.length) ? probe(svgEl('circle', { cx: 13, cy: 7, r: 3.5, class: 'bo-halt' }),
      'Hier kreuzt die Gleitfläche eine Wand oder einen Anker, der hält, mit ΔR_d') : null,
    daten?.skala ? el('span.dk-legende-eintrag', {}, [
      `F je Mittelpunkt eines Suchrasters: ${zahlText(daten.skala[0], 2)}`,
      el('span.dk-farbbalken.bo-farbbalken', {
        style: { background: 'linear-gradient(to right, var(--suchfeld), var(--feld-null))' },
      }),
      `${zahlText(daten.skala[1], 2)} und mehr`,
    ]) : null,
  ].filter(Boolean));
}
