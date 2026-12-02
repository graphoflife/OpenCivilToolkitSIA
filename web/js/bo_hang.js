/**
 * bo_hang.js -- die unendlich lange Böschung: ihre Skizze und ihre Felder.
 *
 * Statt der Zeichnung steht der Hang einer Böschung mit der Art «unendlich»
 * (`hang`, opencivil/projekt/boeschung.py): oben die Skizze -- das Gelände
 * um α geneigt, nach beiden Seiten ohne Ende, darunter die Gleitfläche, t
 * lotrecht tiefer, dazwischen eine Lamelle, und mit hangparallelem Wasser
 * sein Spiegel, t_w unter dem Gelände, am unteren Ende ein Pfeil hangabwärts;
 * die Masse sind längs des Hangs beschriftet, damit keine Linie ihre Schrift
 * kreuzt --,
 * darunter, was der Kern meldet, und die Felder: ob Wasser strömt, α, t,
 * t_w, dann der Boden wie bei einer Schicht (`bodenFelder`, bo_zeichnung.js).
 * Rechnet der Kern, zeigt die Gleitfläche sein Urteil, grün oder rot, und
 * ein Satz darunter sagt F (`hang`, boeschungsdaten.py). Dieselbe Skizze
 * steht auf der Karte im Reiter «Diagramme» (`hangKarte`).
 *
 * Die Skizze ist nicht massstäblich: ein Hang ohne Ende hat keine Länge, und
 * α steht zwischen 5° und 60° gezeichnet; nur t_w steht im Verhältnis zu t.
 * Gerechnet wird hier nichts: nur Lagen fürs Auge.
 */

import {
  karte, meldungshinweise, mitBild, wahlBlock, wahlSchalter,
} from './bausteine.js';
import { kreisText } from './bo_bild.js';
import { bodenFelder, bodenText, zahlzeile } from './bo_zeichnung.js';
import { zahlText } from './cad_ansicht.js';
import { el, svgEl } from './dom.js';
import {
  BREITE, bogen, gruppe, legende, linie, mass, text, textzeile, wasserzeichen,
} from './gb_skizze.js';
import { katalog } from './zustand.js';

/** Was das Fenster des Hangs erklärt. */
export const HILFE_HANG = {
  zeilen: [
    ['unendlich lang', 'ein Hang, der sich nach beiden Seiten ohne Ende gleich fortsetzt, mit einer Gleitfläche parallel zum Gelände – etwa eine lange, flache Rutschung; Lasten, Wände und Anker hat er keine'],
    ['α', 'wie steil Gelände und Gleitfläche sind'],
    ['t', 'wie tief die Gleitfläche liegt, lotrecht unter dem Gelände'],
    ['Wasser', 'ohne, oder parallel zum Hang strömend, sein Spiegel t_w lotrecht unter dem Gelände; liegt er nicht über der Gleitfläche, zählt er nicht'],
    ['Boden', 'drainiert mit φ\'_k und c\'_k oder undrainiert mit s_u,k, dazu γ über und γ_g unter dem Grundwasser – wie bei einer Schicht'],
    ['Rechnung', 'die Kräfte zwischen den Lamellen heben sich auf: eine Lamelle genügt, und ein Verfahren braucht es nicht – F ist ihr Scherwiderstand R durch das, was sie treibt, T'],
    ['Gezeichnetes', 'was im Schnitt gezeichnet ist, bleibt und rechnet wieder, sobald die Böschung «beliebig» ist'],
  ],
};

/**
 * Die Skizze in px: Rand oben und unten, wie tief die Gleitfläche unter dem
 * Gelände steht, wie weit das Gelände höchstens fällt, wie lang es
 * höchstens ist, wie breit die Lamelle -- fürs Auge.
 */
const SKIZZE = {
  rand: 46, tiefe: 80, fall: 190, laenge: 540, lamelle: 46,
};

/** Wie steil die Skizze den Hang zeichnet, in Grad -- fürs Auge. */
const STEIL = [5, 60];

/** Wie weit der Spiegel in der Skizze höchstens unter der Gleitfläche steht, als Teil von t. */
const SPIEGEL_UNTEN = 1.35;

/** Wie viel Platz quer zum Hang eine Beschriftung zwischen zwei Linien braucht, in px. */
const SCHRIFT = 16;

/** Ein Pfeil des Wassers hangabwärts, von `von` in Richtung `[cx, cy]`, `l` lang -- offen, im Blau des Spiegels. */
function stroemung(von, [cx, cy], l) {
  const bis = [von[0] + cx * l, von[1] + cy * l];
  const spitze = (w) => [bis[0] - 8 * (cx * Math.cos(w) - cy * Math.sin(w)),
    bis[1] - 8 * (cx * Math.sin(w) + cy * Math.cos(w))];
  return gruppe('', [linie([von, bis], 'gb-wasser-kurz'),
    linie([spitze(0.45), bis, spitze(-0.45)], 'gb-wasserzeichen')]);
}

/** Wie es um den Hang steht, für die Farbe der Gleitfläche: erfüllt, nicht erfüllt -- oder noch nicht gerechnet. */
const urteil = (kern) => {
  if (!kern) return 'ist-ohne';
  return kern.erfuellt ? 'ist-erfuellt' : 'ist-verfehlt';
};

/**
 * Der Hang als Skizze -- `hang` wie im Projekt, `kern` sein Ergebnis vom
 * Kern oder null: dann steht die Gleitfläche grau.
 */
export function hangBild(hang, kern) {
  const grad = Math.min(STEIL[1], Math.max(STEIL[0], hang.alpha));
  const a = (grad * Math.PI) / 180;
  const [cx, cy] = [Math.cos(a), Math.sin(a)];
  const dx = Math.min(SKIZZE.laenge, SKIZZE.fall / Math.tan(a));
  const x0 = (BREITE - dx) / 2;
  const y0 = SKIZZE.rand;
  const x1 = x0 + dx;
  const t = SKIZZE.tiefe;
  const oben = (x) => y0 + (x - x0) * Math.tan(a);
  const hoehe = Math.round(oben(x1) + t * 1.6 + SKIZZE.rand / 2);
  const svg = svgEl('svg', { viewBox: `0 0 ${BREITE} ${hoehe}`, class: 'gb-bild bo-bild' });
  const zug = (tief) => [[x0, oben(x0) + tief], [x1, oben(x1) + tief]];
  // Nach beiden Seiten setzt sich der Hang fort: kurz und zart über die Enden hinaus.
  const fort = (tief) => [linie([[x0 - 34 * cx, oben(x0) + tief - 34 * cy], [x0, oben(x0) + tief]], 'gb-masshilfe'),
    linie([[x1, oben(x1) + tief], [x1 + 34 * cx, oben(x1) + tief + 34 * cy]], 'gb-masshilfe')];
  const boden = svgEl('path', {
    d: `M${x0.toFixed(1)} ${oben(x0).toFixed(1)}L${x1.toFixed(1)} ${oben(x1).toFixed(1)}`
      + `L${x1.toFixed(1)} ${(oben(x1) + t * 1.5).toFixed(1)}L${x0.toFixed(1)} ${(oben(x0) + t * 1.5).toFixed(1)}Z`,
    class: 'bo-schicht ist-farbe-0',
  });
  const xm = x0 + dx / 2;
  const [xl, xr] = [xm - SKIZZE.lamelle / 2, xm + SKIZZE.lamelle / 2];
  const lamelle = gruppe('', [linie([[xl, oben(xl)], [xl, oben(xl) + t]], 'bo-lamelle'),
    linie([[xr, oben(xr)], [xr, oben(xr) + t]], 'bo-lamelle')]);
  const xt = xr + 26;
  const wasser = hang.grundwasser === 'hangparallel';
  const tw = wasser ? Math.min(hang.t_w / hang.t, SPIEGEL_UNTEN) * t : null;
  // Die Schrift von t steht mitten in der grösseren Lücke, die der Spiegel zwischen Gelände und Gleitfläche lässt.
  const tiefe = wasser && tw > 0 && tw < t ? (tw > t / 2 ? tw / 2 : (tw + t) / 2) : t / 2;
  const teile = [boden, ...fort(0), ...fort(t),
    linie(zug(0), 'gb-gelaende'),
    gruppe(`bo-kreis ${urteil(kern)}`, [linie(zug(t), 'bo-gleitflaeche')]),
    lamelle,
    mass([xt, oben(xt)], [xt, oben(xt) + t], [`t = ${zahlText(hang.t, 2)} m`], { drehung: -grad, bei: tiefe / t }),
    linie([[x0, y0], [x0 + 96, y0]], 'gb-masshilfe'),
    bogen([x0, y0], 64, 0, a),
    text(x0 + 70, y0 - 8, [`α = ${zahlText(hang.alpha, 1)}°`], { klasse: 'gb-masstext' }),
  ];
  if (wasser) {
    // Links der Lamelle das Mass t_w, an seinem Fuss das Zeichen des Spiegels; ist es zu kurz für seine
    // Schrift, steht sie unter dem Spiegel. Der Pfeil setzt den Spiegel am unteren Ende hangabwärts fort.
    const xw = xl - 26;
    const schrift = ['t', { unten: 'w' }, ` = ${zahlText(hang.t_w, 2)} m`];
    teile.push(linie(zug(tw), 'gb-wasser bo-wasser'), wasserzeichen([xw + 10, oben(xw + 10) + tw], ''),
      stroemung([x1 + 8 * cx, oben(x1) + tw + 8 * cy], [cx, cy], 36),
      tw * cx >= SCHRIFT
        ? mass([xw, oben(xw)], [xw, oben(xw) + tw], schrift, { seite: 'links', drehung: -grad })
        : text(xw - 6, oben(xw) + tw + 14 / cx, schrift, { klasse: 'gb-masstext', anker: 'end', drehung: -grad }));
  }
  svg.append(...teile);
  return svg;
}

/**
 * Was der Kern zum Hang sagt, in Sätzen: F und der Erfüllungsgrad wie bei
 * einem Gleitkörper (`kreisText`), dazu F mit charakteristischen Werten --
 * oder dass er noch nicht rechnet.
 */
export function hangText(kern) {
  if (!kern) return 'Noch kein Ergebnis: der Hang rechnet, sobald nichts mehr fehlt.';
  return `${kreisText(kern)} Mit charakteristischen Werten der Festigkeit F = ${zahlText(kern.F_k, 2)}.`;
}

/** Was die Linien der Skizze heissen und der Boden des Hangs, dazu der Satz des Kerns. */
function hangLegende(hang, kern) {
  const probe = (inhalt, wort) => {
    const svg = svgEl('svg', { viewBox: '0 0 26 14', width: 26, height: 14, 'aria-hidden': 'true' });
    svg.append(inhalt);
    return el('span.dk-legende-eintrag', {}, [svg, wort]);
  };
  const gleit = svgEl('g', { class: `bo-kreis ${urteil(kern)}` });
  gleit.append(svgEl('path', { d: 'M1 4L25 11', class: 'bo-gleitflaeche' }));
  return el('div', {}, [
    el('div.dk-legende', {}, [
      probe(svgEl('rect', { x: 1, y: 2, width: 24, height: 10, class: 'bo-schicht ist-farbe-0' }),
        `Boden: ${bodenText(hang, 'hang')}`),
      probe(gleit, 'Gleitfläche, parallel zum Gelände'),
      hang.grundwasser === 'hangparallel'
        ? probe(svgEl('path', { d: 'M1 7h24', class: 'gb-wasser' }), 'Grundwasserspiegel, hangparallel strömend')
        : null,
    ].filter(Boolean)),
    legende([textzeile(hangText(kern))]),
  ]);
}

/**
 * Was statt der Zeichnung im Fenster steht: die Skizze, ihr Satz, was der
 * Kern meldet, dann die Felder -- `kern` die Zeichendaten der Böschung vom
 * Kern oder null, `aendern(veraenderer)` schreibt die Böschung.
 */
export function hangBereich(b, kern, aendern) {
  const h = b.hang;
  const wert = (feld) => h[feld];
  const setzen = (feld) => (v) => aendern((x) => { x.hang[feld] = v; });
  return [
    el('div.gb-bildhuelle', {}, [hangBild(h, kern?.hang)]),
    legende([textzeile(hangText(kern?.hang))]),
    ...meldungshinweise(kern?.meldungen),
    el('div.bo-hangfelder', {}, [
      wahlBlock('Wasser', wahlSchalter({
        werte: mitBild(katalog('boeschung', 'hangwasser'), 'bo-hangwasser'), gewaehlt: h.grundwasser,
        titel: 'Ob Wasser im Hang strömt – und wenn, parallel zu ihm', setzen: setzen('grundwasser'),
      })),
      zahlzeile('hang', 'alpha', 1, wert, setzen),
      zahlzeile('hang', 't', 0.5, wert, setzen),
      ...(h.grundwasser === 'hangparallel' ? [zahlzeile('hang', 't_w', 0.5, wert, setzen)] : []),
      ...bodenFelder([h], wert, setzen, 'hang'),
    ]),
  ];
}

/** Die Karte des Hangs im Reiter «Diagramme»: was der Kern meldet, die Skizze, darunter ihre Legende. */
export function hangKarte(b, kern) {
  const bild = hangBild(b.hang, kern?.hang);
  return karte('Hang', [
    ...meldungshinweise(kern?.meldungen), el('div.gb-bildhuelle', {}, [bild]), hangLegende(b.hang, kern?.hang),
  ], { bild, klasse: 'ist-breit' });
}
