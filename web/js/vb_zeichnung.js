/**
 * vb_zeichnung.js -- die Bilder einer Verbindung: Ansicht und Schnitt, und räumlich (vb_raum.js).
 *
 * Der Kern beschreibt jede Sicht mit Flächen, Kreisen und Linien, je mit
 * ihrer Rolle, und mit Massen, alles in mm
 * (opencivil/verbindungen/zeichnung.py). Hier kommen die Sichten
 * untereinander ins Bild, im selben Massstab und mit derselben x-Achse. Eine
 * neue Art einer Verbindung braucht darum hier nichts.
 *
 * Ein Mass unter seinem Mindestwert steht rot, mit dem Wert, der nötig ist.
 */

import { karte, meldungshinweise } from './bausteine.js';
import { el, svgEl } from './dom.js';
import {
  BREITE, bildflaeche, legende, linie, mass, text, vieleck, zahl, zeichenteile,
} from './gb_skizze.js';
import { t } from './sprache.js';
import { raumansicht } from './vb_raum.js';
import { eintragVon, zustand } from './zustand.js';

const RAND = 16;
/** Rechts neben den Sichten Platz für die lotrechten Masse, je Stufe so viel, in px. */
const STUFE_X = 92;
/** Unter einer Sicht je Stufe der waagrechten Masse so viel, in px. */
const STUFE_Y = 24;
/** So hoch werden alle Sichten zusammen höchstens, in px, und so gross ein mm höchstens. */
const HOEHE = 760;
const HOECHSTENS = 1.6;
/** Über jeder Sicht ihr Titel, in px. */
const TITEL = 24;

const stufen = (masse, lotrecht) => Math.max(-1, ...masse.filter((m) => m.lotrecht === lotrecht)
  .map((m) => m.stufe)) + 1;

/** Ein Mass in mm: auf eine Stelle, wo es keines auf den ganzen mm ist. */
const mm = (x) => zahl(x, Math.abs(x - Math.round(x)) < 0.05 ? 0 : 1);

/** Ein Mass mit seinem Zeichen: «e_2 = 20 mm», unter dem Mindestwert rot mit «≥ 25». */
function masslinie(m, von, bis) {
  const klein = m.mindestens !== null;
  const wert = ` = ${mm(m.wert)}${klein ? ` < ${mm(m.mindestens)}` : ''}`;
  const g = mass(von, bis, [...zeichenteile(m.zeichen), wert]);
  if (klein) g.classList.add('ist-zu-klein');
  return g;
}

function sichtZeichnen(s, zeichne, { px, k, oben, rechts }) {
  const [, , , yMax] = s.rahmen;
  const yMin = s.rahmen[1];
  const py = (y) => oben + (yMax - y) * k;
  const punkt = ([x, y]) => [px(x), py(y)];
  zeichne(text(RAND, oben - 8, [s.titel], { klasse: 'gb-zart' }));
  for (const teil of s.teile) {
    const klasse = `vb-${teil.rolle}`;
    if (teil.flaeche) zeichne(vieleck(teil.flaeche.map(punkt), klasse));
    else if (teil.linie) zeichne(linie(teil.linie.map(punkt), klasse));
    else {
      const [cx, cy] = punkt(teil.kreis);
      zeichne(svgEl('circle', {
        cx: cx.toFixed(1), cy: cy.toFixed(1), r: (teil.r * k).toFixed(1), class: klasse,
      }));
    }
  }
  const unten = py(yMin);
  for (const m of s.masse) {
    if (m.lotrecht) {
      const x = rechts + 14 + m.stufe * STUFE_X;
      zeichne(...[m.von, m.bis].map((y) => linie([[rechts, py(y)], [x + 4, py(y)]], 'gb-masshilfe')),
        masslinie(m, [x, py(m.von)], [x, py(m.bis)]));
    } else {
      const y = unten + (m.stufe + 1) * STUFE_Y;
      zeichne(...[m.von, m.bis].map((x) => linie([[px(x), unten], [px(x), y + 4]], 'gb-masshilfe')),
        masslinie(m, [px(m.von), y], [px(m.bis), y]));
    }
  }
}

function bild(name, sichten) {
  const xMin = Math.min(...sichten.map((s) => s.rahmen[0]));
  const xMax = Math.max(...sichten.map((s) => s.rahmen[2]));
  const hoehen = sichten.map((s) => s.rahmen[3] - s.rahmen[1]);
  const neben = 14 + STUFE_X * Math.max(...sichten.map((s) => stufen(s.masse, true)));
  const k = Math.min((BREITE - 2 * RAND - neben) / (xMax - xMin),
    HOEHE / hoehen.reduce((a, h) => a + h, 0), HOECHSTENS);
  const x0 = RAND + (BREITE - 2 * RAND - neben - (xMax - xMin) * k) / 2;
  const px = (x) => x0 + (x - xMin) * k;
  let y = RAND;
  const lagen = sichten.map((s, i) => {
    const oben = y + TITEL;
    y = oben + hoehen[i] * k + stufen(s.masse, false) * STUFE_Y + RAND;
    return oben;
  });
  const [svg, zeichne] = bildflaeche(Math.round(y), t('Ansicht und Schnitt der Verbindung {name}', { name }));
  sichten.forEach((s, i) => sichtZeichnen(s, zeichne, { px, k, oben: lagen[i], rechts: px(xMax) }));
  return svg;
}

/** Die Karten einer Verbindung im Reiter «Diagramme»: das Bild mit Legende, darunter, was sie nicht prüft. */
export function verbindungKarten(kennung) {
  const e = eintragVon(kennung);
  const d = zustand.loesung?.zeichendaten?.[kennung];
  if (!e || !d) return [];
  if (!d.sichten.length) return [karte(t('Ansicht und Schnitt'), meldungshinweise(d.meldungen))];
  const svg = bild(e.name, d.sichten);
  const raum = raumansicht(e.name, d.koerper);
  return [
    karte(t('Ansicht und Schnitt'), [
      ...meldungshinweise(d.meldungen),
      el('div.gb-bildhuelle', {}, [svg]),
      legende([...d.legende, [{ text: t('Masse in mm.') }]]),
      el('div.vb-nicht', {}, [
        el('b', { text: t('Nicht geprüft') }),
        el('ul', {}, d.nicht_geprueft.map((satz) => el('li', { text: satz }))),
      ]),
    ], { bild: svg, klasse: 'ist-breit' }),
    karte(t('3D-Ansicht'), [...meldungshinweise(d.meldungen), raum, legende(d.legende)],
      { bild: raum, klasse: 'ist-breit' }),
  ];
}
