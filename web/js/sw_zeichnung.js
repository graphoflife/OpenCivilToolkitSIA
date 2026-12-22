/**
 * sw_zeichnung.js -- ein Gebäude mit seinen Schneelasten als Bild.
 *
 * Der Schnitt quer zum First: das Gebäude mit seinem Dach unter seinen
 * Neigungen, links, wo es einen gibt, der höhere Bau. Darüber je Lastbild
 * des Kerns eine Zeile: die Schneelast über jeder Dachseite, je m²
 * Grundriss, so hoch wie gross; im gleichmässigen Bild auch das Dreieck am
 * Höhensprung.
 *
 * Masse und Form kommen aus dem Eintrag -- so steht das Gebäude auch da,
 * bevor es gerechnet ist --, die Lasten, wo sie anfangen und enden, die
 * Hinweise und die Legende aus der Lösung (opencivil/web/schneewinddaten.py).
 * Dach, Tiefe und Höhensprung sind massstäblich, die Höhe der Wände nicht.
 * Die Karte des Winds steht in sw_wind.js.
 */

import { karte, meldungshinweise } from './bausteine.js';
import { el, leerzustand } from './dom.js';
import {
  BREITE, bildflaeche, legende, linie, mass, schraffur, text, textzeile, vieleck, zahl,
} from './gb_skizze.js';
import { t } from './sprache.js';
import { windkarte } from './sw_wind.js';
import { eintragVon, feldangabe, zustand } from './zustand.js';

const RAND = 16;
/** So breit steht der höhere Bau links, so hoch sind die Wände, in px. */
const NACHBAR = 110;
const WAND = 90;
/** Eine Zeile der Lastbilder: der Name und Platz für die grösste Last, in px. */
const NAME = 18;
const LAST = 46;
const LUECKE = 20;
/** So hoch werden Dach und Höhensprung höchstens, und das Dach höchstens so breit, in px. */
const HOEHE = 170;
const BREIT = 480;
const GRAD = Math.PI / 180;

/** Die Linie des Dachs in m, von links: x ab dem linken Rand, y über der Traufe. */
function dachlinie(e) {
  const { d } = e;
  if (e.dachform === 'pult') return [[0, d * Math.tan(e.alpha * GRAD)], [d, 0]];
  if (e.dachform !== 'sattel') return [[0, 0], [d, 0]];
  const [links, rechts] = [e.alpha_1, e.alpha_2].map((a) => Math.tan(a * GRAD));
  if (links + rechts <= 0) return [[0, 0], [d, 0]];
  const first = (d * rechts) / (links + rechts);
  return [[0, 0], [first, first * links], [d, 0]];
}

/** Der Schnitt mit den Lastbildern. `d` ist, was der Kern dazu sagt, oder nichts. */
function schnittbild(e, d) {
  const dach = dachlinie(e);
  const mitSprung = e.hoehensprung === 'mit';
  const oben = Math.max(...dach.map(([, y]) => y));
  const k = Math.min(BREIT / e.d, HOEHE / Math.max(oben, mitSprung ? dach[0][1] + e.delta_h : 0, 1e-6));
  const x0 = (BREITE - e.d * k + (mitSprung ? NACHBAR : 0)) / 2;
  const bilder = d?.gerechnet ? d.schnee : [];
  const yDach = RAND + bilder.length * (NAME + LAST + LUECKE);
  const hoch = Math.max(oben, mitSprung ? dach[0][1] + e.delta_h : 0) * k;
  const traufe = yDach + hoch;
  const boden = traufe + WAND;
  const einheit = (feld) => feldangabe('schneewind', feld).einheit;
  const px = (x) => x0 + x * k;
  const py = (y) => traufe - y * k;
  const [svg, zeichne] = bildflaeche(Math.round(boden + 40 + RAND), t('Schneelasten auf {name}', { name: e.name }));

  // -- Der höhere Bau, das Gebäude und das Gelände ---------------------------
  const kopf = py(dach[0][1]);
  if (mitSprung) {
    const nachbar = py(dach[0][1] + e.delta_h);
    zeichne(
      vieleck([[x0 - NACHBAR, boden], [x0 - NACHBAR, nachbar], [x0, nachbar], [x0, boden]], 'sw-nachbar'),
      mass([x0 - 14, kopf], [x0 - 14, nachbar], [`Δh = ${zahl(e.delta_h, 2)} ${einheit('delta_h')}`], { seite: 'links' }),
      linie([[x0 - 20, kopf], [x0, kopf]], 'gb-masshilfe'),
    );
  }
  zeichne(
    vieleck([[px(0), boden], ...dach.map(([x, y]) => [px(x), py(y)]), [px(e.d), boden]], 'sw-gebaeude'),
    linie([[RAND, boden], [BREITE - RAND, boden]], 'gb-gelaende'),
    schraffur([[[RAND, boden], [BREITE - RAND, boden]]]),
    mass([px(0), boden + 30], [px(e.d), boden + 30], [`d = ${zahl(e.d, 2)} ${einheit('d')}`]),
  );

  // -- Die Neigungen, unter dem Dach -----------------------------------------
  const neigungen = { sattel: [['1', e.alpha_1], ['2', e.alpha_2]], pult: [['', e.alpha]] }[e.dachform] || [];
  neigungen.forEach(([index, a], i) => {
    if (!dach[i + 1] || a <= 0) return;
    zeichne(text((px(dach[i][0]) + px(dach[i + 1][0])) / 2, traufe + 18,
      ['α', ...(index ? [{ unten: index }] : []), ` = ${zahl(a, 1)}°`], { anker: 'middle', klasse: 'gb-masstext' }));
  });

  // -- Je Lastbild eine Zeile, alle im selben Massstab -----------------------
  const { sprung } = d?.gerechnet ? d : {};
  const groesste = Math.max(1e-9, sprung?.q_max || 0, ...bilder.flatMap((b) => b.seiten.map((s) => s.q)));
  const f = LAST / groesste;
  bilder.forEach((bild, i) => {
    const fuss = RAND + i * (NAME + LAST + LUECKE) + NAME + LAST;
    zeichne(text(px(0), fuss - LAST - 6, [t('Lastmodell {name}', { name: bild.name })], { klasse: 'sz-name' }));
    for (const s of bild.seiten) {
      const [von, bis, hoehe] = [px(s.von), px(s.bis), s.q * f];
      if (hoehe > 0) zeichne(vieleck([[von, fuss], [von, fuss - hoehe], [bis, fuss - hoehe], [bis, fuss]], 'sw-last'));
      // Neben dem Dreieck steht die Zahl am rechten Ende ihrer Seite, über
      // einer dünnen Last darüber statt darin.
      const amEnde = !i && sprung && s.von === 0;
      zeichne(text(amEnde ? bis - 4 : (von + bis) / 2, fuss - (hoehe < 18 ? hoehe : 0) - 5, [zahl(s.q, 2)],
        { anker: amEnde ? 'end' : 'middle', klasse: 'gb-lasttext' }));
    }
    if (!i && sprung) {
      const ende = Math.min(sprung.l_s, e.d);
      const [grund, rand] = [fuss - sprung.q_1 * f, fuss - (sprung.q_1 + sprung.q_rand) * f];
      zeichne(
        vieleck([[px(0), grund], [px(0), fuss - sprung.q_max * f], [px(ende), rand], [px(ende), grund]],
          'sw-last sw-dreieck'),
        text(px(0) - 5, fuss - sprung.q_max * f + 10, [zahl(sprung.q_max, 2)], { anker: 'end', klasse: 'gb-lasttext' }),
      );
    }
    zeichne(linie([[px(0), fuss], [px(e.d), fuss]], 'sw-grund'));
  });
  return svg;
}

/** Die Karten im Reiter «Diagramme»: der Schnitt mit dem Schnee, darunter Legende und Hinweise des Kerns, und der Wind. */
export function schneeWindKarten(kennung) {
  const e = eintragVon(kennung);
  if (!e) return [];
  const d = zustand.loesung?.zeichendaten?.[kennung];
  const bild = schnittbild(e, d);
  return [karte(t('Schnee', {}, 'last'), [
    el('div.gb-bildhuelle', {}, [bild]),
    legende(d?.gerechnet ? d.legende : [textzeile(t('Noch nicht gerechnet.'))]),
    ...meldungshinweise(d?.meldungen),
  ], { bild, klasse: 'ist-breit' }), ...windkarte(e, d?.wind, dachlinie(e))];
}

/** Über den Kennzahlen des Kerns nur, dass noch nicht gerechnet ist. */
export function schneeWindUebersicht(kennung) {
  return zustand.loesung?.zeichendaten?.[kennung] ? [] : [karte(null, [leerzustand(t('Noch nicht gerechnet.'))])];
}
