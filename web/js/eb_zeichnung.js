/**
 * eb_zeichnung.js -- ein Gebäude im Erdbeben als Bild.
 *
 * Je Hauptrichtung eine Ansicht: die Geschosse als Decken über der
 * Einspannung, der Kern als Kragarm, links an jeder Decke ihre Kraft F_d,i
 * als Pfeil, rechts in jedem Geschoss die Querkraft darunter, am Fuss die
 * Ersatzkraft und das Kippmoment. Beide Richtungen im selben Massstab der
 * Kräfte -- man sieht, wo das Beben stärker angreift. Auf jeder Decke sitzt
 * ihre Masse als Kreis, seine Fläche so gross wie sie, daneben der Name des
 * Geschosses und die Masse: «EG 274 t» (Benutzer, 2026-11-27) -- so sieht
 * man, wo die Massen sind, die man in den Geschossen eingibt. Darunter, was
 * jeder getrennte Teil des Kerns am Fuss trägt, die Meldungen des Kerns --
 * rot, was falsch ist, grau, was fehlt oder nicht gerechnet wird -- und die
 * Legende.
 *
 * Namen und Höhen der Geschosse kommen aus dem Eintrag, wie eingegeben; was
 * der Kern daraus macht -- Massen, Kräfte, Querkräfte, die Anteile der
 * Teile --, aus der Lösung (opencivil/web/erdbebendaten.py), die Massen
 * auch, solange das Gebäude noch nicht rechnet. Gerechnet wird hier nur, wo
 * etwas im Bild steht.
 *
 * Dazu in derselben Höhe der Kern je Geschoss mit Querkraft und Moment
 * (eb_verlauf.js).
 */

import { karte } from './bausteine.js';
import { mitTitel } from './cad_app.js';
import { el, svgEl } from './dom.js';
import { verlaufKarte } from './eb_verlauf.js';
import {
  BREITE, legende, linie, pfeil, schraffur, text, textzeile, zahl,
} from './gb_skizze.js';
import { t } from './sprache.js';
import { eintragVon, zustand } from './zustand.js';

const RAND = 16;
/** Oben Platz für den Titel, unten für die Schraffur und die Werte am Fuss, in px. */
const OBEN = 34;
const UNTEN = 54;
/** So hoch steht das Gebäude höchstens da, in px -- und so lang ist der längste Pfeil. */
const HOEHE = 300;
const PFEIL = 130;
/** Höchstens so viele px je m: ein Haus von einem Geschoss steht nicht als Turm da. */
const JE_METER = 25;
/** Mindestens so viel Platz über dem Fuss, in px -- auch ohne Geschoss. */
const NIEDRIG = 60;
/** Wie breit das Gebäude gezeichnet wird, in px -- seine Breite ist keine Eingabe. */
const GEBAEUDE = 46;
/** Rechts davon Platz für Name und Masse jedes Geschosses, «2. OG 274 t», in px. */
const NAMENSRAUM = 100;
/**
 * So gross ist der Kreis der schwersten Masse höchstens, Halbmesser in px --
 * und höchstens so viel des niedrigsten Geschosses: zwei Kreise berühren
 * sich nie.
 */
const KUGEL = 15;
const KUGEL_ANTEIL = 0.45;

/**
 * Wie das Gebäude dasteht: `z` die Höhe jeder Decke über der Einspannung,
 * wie eingegeben, in m; `m` der Massstab, px je m; `hoch` der Platz über dem
 * Fuss, den das Bild braucht, in px -- ein niedriges Haus braucht wenig.
 */
function aufriss(geschosse) {
  let H = 0;
  const z = geschosse.map((g) => { H += Math.max(g.h, 0); return H; });
  const m = H > 0 ? Math.min(HOEHE / H, JE_METER) : 0;
  return { z, m, hoch: Math.max(H * m, NIEDRIG) };
}

/**
 * Die Masse jeder Decke als Kreis auf ihr, mitten im Gebäude: seine Fläche
 * wie die Masse, der schwerste so gross, wie das niedrigste Geschoss es
 * zulässt. `massen` sind je Geschoss `{ W, m }` aus dem Kern, in kN und t.
 */
function kugeln(h, z, y, mitte, massen, m) {
  const unten = [0, ...z.slice(0, -1)];
  const niedrig = Math.min(...z.map((zi, i) => (zi - unten[i]) * m));
  const R = Math.min(KUGEL, KUGEL_ANTEIL * niedrig);
  const schwerste = Math.max(1e-9, ...massen.map((g) => g.m));
  return massen.map((g, i) => (g.m > 0 && R > 0 ? mitTitel(svgEl('circle', {
    cx: mitte.toFixed(1), cy: y(z[i]).toFixed(1),
    r: (R * Math.sqrt(g.m / schwerste)).toFixed(1), class: 'eb-masse',
  }), [t('{wort}: {wert}', {
    wort: h.geschosse[i].name, wert: `W = ${zahl(g.W, 0)} kN, m = ${zahl(g.m, 0)} t`,
  })]) : null));
}

/**
 * Eine Ansicht: links ab `x0`, `breite` breit. `r` ist die Richtung aus dem
 * Kern oder nichts; `k` der Massstab der Kräfte, px je kN; `massen` je
 * Geschoss W und m aus dem Kern -- oder nichts, solange seine Antwort zu
 * anderen Geschossen gehört.
 */
function ansicht(h, { z, m, hoch }, r, x0, breite, k, titel, massen) {
  const H = z.length ? z[z.length - 1] : 0;
  const fuss = RAND + OBEN + hoch;
  const links = x0 + breite - GEBAEUDE - NAMENSRAUM;
  const rechts = links + GEBAEUDE;
  const y = (hoehe) => fuss - hoehe * m;
  const teile = [
    text(x0, RAND + 12, [titel], { klasse: 'eb-titel' }),
    svgEl('rect', {
      x: links.toFixed(1), y: y(H).toFixed(1), width: GEBAEUDE, height: (H * m).toFixed(1),
      class: 'eb-gebaeude',
    }),
  ];
  h.geschosse.forEach((_, i) => teile.push(linie([[links, y(z[i])], [rechts, y(z[i])]], 'eb-decke')));
  if (massen) teile.push(...kugeln(h, z, y, (links + rechts) / 2, massen, m));
  h.geschosse.forEach((g, i) => {
    const name = massen ? `${g.name} ${zahl(massen[i].m, 0)} t` : g.name;
    teile.push(text(rechts + 6, y(z[i]) + 4, [name], { klasse: 'eb-name' }));
    if (!r) return;
    const F = r.kraefte[i];
    teile.push(
      pfeil([links - 4 - Math.max(F * k, 6), y(z[i])], [links - 2, y(z[i])], 'gb-kraft'),
      text(links - 8 - Math.max(F * k, 6), y(z[i]) + 4, [`${zahl(F, 0)} kN`],
        { anker: 'end', klasse: 'gb-krafttext' }),
    );
    // Die Querkraft unter der Decke, mitten im Geschoss -- wo Platz ist:
    // so weit von beiden Decken wie möglich, auch von deren Namen.
    const unten = i ? z[i - 1] : 0;
    if ((z[i] - unten) * m >= 30) {
      teile.push(text(rechts + 6, y((z[i] + unten) / 2) + 4, ['V = ', `${zahl(r.querkraefte[i], 0)} kN`],
        { klasse: 'gb-zart' }));
    }
  });
  teile.push(
    schraffur([[[x0, fuss + 1], [x0 + breite, fuss + 1]]]),
    linie([[x0, fuss], [x0 + breite, fuss]], 'gb-gelaende'),
  );
  if (r) {
    teile.push(text(x0, fuss + 30, ['F', { unten: 'd' }, ` = ${zahl(r.F_d, 0)} kN · M`, { unten: '0' },
      ` = ${zahl(r.M_0, 0)} kNm`], { klasse: 'eb-fuss' }));
  }
  return teile;
}

/**
 * Die Ansichten nebeneinander -- je Richtung, die der Kern gerechnet hat,
 * sonst das Gebäude allein. `a` ist der Aufriss.
 */
function bild(h, d, a) {
  const massen = d?.geschosse?.length === h.geschosse.length ? d.geschosse : null;
  const richtungen = d?.richtungen?.length ? d.richtungen : [null];
  const groesste = Math.max(1e-9, ...richtungen.flatMap((r) => r?.kraefte || []));
  const k = PFEIL / groesste;
  const breite = (BREITE - RAND * (richtungen.length + 1)) / richtungen.length;
  const hoehe = RAND + OBEN + a.hoch + UNTEN + RAND;
  const svg = svgEl('svg', {
    viewBox: `0 0 ${BREITE} ${hoehe}`, class: 'gb-bild', role: 'img',
    'aria-label': t('Ersatzkräfte des Gebäudes {name}', { name: h.name }),
  });
  richtungen.forEach((r, i) => {
    const titel = r ? t('Richtung {richtung}', { richtung: r.richtung }) : t('Ansicht');
    svg.append(...ansicht(h, a, r, RAND + i * (breite + RAND), breite, k, titel, massen)
      .filter(Boolean));
  });
  return svg;
}

/**
 * Was jeder getrennte Teil des Kerns am Fuss trägt, je Richtung: sein
 * Anteil an I, Querkraft und Moment, wie in der Herleitung (`Kernanteil`)
 * -- nur, wo der Kern am Fuss aus mehr als einem Teil besteht. Die Nummern
 * stehen im Bild des Kerns daneben.
 */
function teiltabelle(d) {
  const richtungen = (d?.richtungen || []).filter((r) => r.teile.length);
  if (!richtungen.length) return null;
  const kopf = [t('Teil'), ...richtungen.flatMap((r) => [t('Anteil {richtung}', { richtung: r.richtung }),
    `V_${r.richtung} [kN]`, `M_${r.richtung} [kNm]`])];
  return el('table.eb-teile', {}, [
    el('caption', { text: t('Am Fuss, je Teil des Kerns: sein Anteil an I, Querkraft und Moment') }),
    el('thead', {}, [el('tr', {}, kopf.map((spalte) => el('th', { text: spalte })))]),
    el('tbody', {}, richtungen[0].teile.map((teil, i) => el('tr', {}, [
      el('td', { text: String(teil.nummer) }),
      ...richtungen.flatMap((r) => [
        el('td', { text: `${zahl(100 * r.teile[i].anteil, 1)} %` }),
        el('td', { text: zahl(r.teile[i].V, 0) }),
        el('td', { text: zahl(r.teile[i].M, 0) }),
      ]),
    ]))),
  ]);
}

/** Die Meldungen des Kerns: rot, was falsch ist, grau, was fehlt oder nicht gerechnet wird. */
function meldungen(d) {
  const liste = d?.meldungen || [];
  return liste.length ? el('div.qa-meldungen', {}, liste.map((m) => el('div.qa-meldung', {
    text: m.text, class: m.fehler ? '' : 'ist-hinweis',
  }))) : null;
}

/**
 * Die Karten eines Gebäudes im Reiter «Diagramme»: die Ersatzkräfte, dann
 * Kern, Querkraft und Moment. Das Panel darum baut bericht.js.
 */
export function erdbebenKarten(kennung) {
  const h = eintragVon(kennung);
  if (!h) return [];
  const roh = zustand.loesung?.zeichendaten?.[kennung];
  // Eine Antwort zu anderen Geschossen gilt nicht mehr -- bis die neue da ist.
  const d = roh && (roh.richtungen.every((r) => r.kraefte.length === h.geschosse.length)) ? roh : null;
  const a = aufriss(h.geschosse);
  const abbild = bild(h, d, a);
  return [karte(t('Ersatzkräfte'), [
    el('div.gb-bildhuelle', {}, [abbild]),
    teiltabelle(d),
    meldungen(d),
    legende(d ? d.legende : [textzeile(t('Noch nicht gerechnet.'))]),
  ].filter(Boolean), { bild: abbild, klasse: 'ist-breit' }), verlaufKarte(h, d, a)].filter(Boolean);
}
