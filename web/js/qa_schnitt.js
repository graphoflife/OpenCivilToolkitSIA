/**
 * qa_schnitt.js -- der Schnitt im Zeichenfenster der Querschnittsanalyse.
 *
 * Ein Werkzeug «Schnitt» (Benutzer, 2026-11-27): eine Strecke quer durch
 * den Querschnitt, gezeichnet wie eine Linie. Ein Pfeil in ihrer Mitte zeigt
 * auf den Teil, den sie abtrennt -- was jenseits liegt und mit dem Rest nur
 * über die Strecke zusammenhängt. Der Teil ist getönt, an der Spitze des
 * Pfeils steht b_i, die Länge, auf der der Schnitt Material von Material
 * trennt. Gerechnet wird mit ihm nur der Schubfluss (Kachel «Schubfluss»,
 * qa_schubfluss.js).
 *
 * Der Pfeil zeigt zuerst nach links der Richtung, in der man zeichnet --
 * schon beim Zeichnen sieht man ihn. Gewählt dreht ihn der Schalter «Pfeil»
 * um; seine Stellungen nennen die Richtung im Bild, «nach oben» oder «nach
 * unten», vom Kern: links und rechts der Zeichenrichtung sieht man nicht
 * mehr. Trennt ein Schnitt nichts ab, steht er grau, und seine Meldung sagt
 * warum.
 *
 * WAS HIER GERECHNET WIRD -- UND WAS NICHT:
 * Nur das Bild des Pfeils. Was ein Schnitt abtrennt, b_i und A′ und wie die
 * Richtungen heissen, kommen mit der Antwort des Kerns zur Zeichnung
 * (`schnitte`).
 */

import { mitVar, wahlSchalter } from './bausteine.js';
import { nachBild, pfad, zahlText } from './cad_ansicht.js';
import { mitTitel } from './cad_app.js';
import { schalterzeile } from './cad_palette.js';
import { el, svgEl } from './dom.js';
import { t } from './sprache.js';

/** Die Art der Elemente, wie qa_elemente.js sie beschreibt -- eine Linie wie die Hilfslinie. */
export const SCHNITT = {
  liste: 'schnitte', klasse: 'schnitt', form: 'linie', rang: 3,
  felder: schnittFelder,
  titel: () => t('Schnitt'),
  info: schnittInfo,
  bild: schnittZeichnen,
  vorschau: (a, v, [p, q]) => schnittBild(a, p, q, v.seite, 'cad-geist'),
};

/** Das Werkzeug, in der Leiste vor dem Hilfspunkt -- beim Zeichnen steht über seinem Schalter, was er tut. */
export const SCHNITTWERKZEUG = {
  name: 'schnitt', text: t('Schnitt'), zeichen: 'cad-schubschnitt', taste: 'x', form: 'linie',
  titel: t('Schnitt: eine Strecke quer durch den Querschnitt – der Pfeil zeigt auf den Teil, '
    + 'durch dessen Rand der Schubfluss geht'),
  art: SCHNITT,
  kopf: schnittHinweis,
};

/** Wie lang der Pfeil ist und seine Spitze, in px. */
const PFEIL = 22;
const SPITZE = 7;

/**
 * Wohin der Pfeil im Bild zeigt, ein Einheitsvektor in px (nach unten
 * positiv): links der Strecke von `p` nach `q`, in ihrer Richtung gesehen,
 * oder rechts -- wie im Kern (`abtrennen.py`). Ohne Länge null.
 */
function richtungImBild(p, q, seite) {
  const l = Math.hypot(q[0] - p[0], q[1] - p[1]);
  if (!l) return null;
  const s = seite === 'rechts' ? -1 : 1;
  // Links von (t_y, t_z) liegt (−t_z, t_y); im Bild zeigt z nach oben.
  return [(-(q[1] - p[1]) / l) * s, (-(q[0] - p[0]) / l) * s];
}

/** Strecke und Pfeil eines Schnitts, in der Klasse `klasse` -- auch als Vorschau beim Zeichnen. */
function schnittBild(a, p, q, seite, klasse = '') {
  const g = svgEl('g', { class: `cad-schnittbild ${klasse}` });
  g.append(svgEl('path', { d: pfad(a.v, [p, q], false), class: 'cad-schnitt' }));
  const d = richtungImBild(p, q, seite);
  if (!d) return g;
  const [x, y] = nachBild(a.v, [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]);
  const [sx, sy] = [x + d[0] * PFEIL, y + d[1] * PFEIL];
  const [bx, by] = [sx - d[0] * SPITZE, sy - d[1] * SPITZE];
  const [qx, qy] = [-d[1] * (SPITZE / 2), d[0] * (SPITZE / 2)];
  g.append(
    svgEl('path', {
      d: `M${x.toFixed(1)} ${y.toFixed(1)}L${bx.toFixed(1)} ${by.toFixed(1)}`, class: 'cad-schnittpfeil',
    }),
    svgEl('path', {
      d: `M${sx.toFixed(1)} ${sy.toFixed(1)}L${(bx + qx).toFixed(1)} ${(by + qy).toFixed(1)}`
        + `L${(bx - qx).toFixed(1)} ${(by - qy).toFixed(1)}Z`,
      class: 'cad-schnittspitze',
    }),
  );
  return g;
}

/** «b_i = 200 mm» hinter der Spitze des Pfeils, das i tiefgestellt. */
function breitentext(a, p, q, seite, breite) {
  const d = richtungImBild(p, q, seite);
  const [x, y] = nachBild(a.v, [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]);
  const weit = PFEIL + 6;
  let anker = 'middle';
  if (d[0] > 0.35) anker = 'start';
  else if (d[0] < -0.35) anker = 'end';
  const beschriftung = svgEl('text', {
    x: (x + d[0] * weit).toFixed(1), y: (y + d[1] * weit + (d[1] > 0.35 ? 10 : 4)).toFixed(1),
    'text-anchor': anker, class: 'cad-beschriftung cad-schnitttext',
  });
  const index = svgEl('tspan', { 'baseline-shift': 'sub', 'font-size': '8px' });
  index.textContent = 'i';
  beschriftung.append('b', index, ` = ${zahlText(breite, 0)} mm`);
  return beschriftung;
}

/**
 * Ein Schnitt im Bild: was er abtrennt, getönt, darüber Strecke und Pfeil
 * und an dessen Spitze b_i -- ohne Antwort des Kerns (`k.info`) nur Strecke
 * und Pfeil. Einer, der nichts abtrennt, steht grau, mit seiner Meldung als
 * Titel.
 */
function schnittZeichnen(a, s, k) {
  const [p, q] = [k.ort(s.von), k.ort(s.bis)];
  if (!p || !q) return [];
  const i = k.info;
  const ohne = i && !i.stuecke.length ? 'ist-ohne' : '';
  return [
    i?.stuecke.length
      ? svgEl('path', { d: i.stuecke.map((stueck) => pfad(a.v, stueck)).join(' '), class: 'cad-abgetrennt' }) : null,
    mitTitel(schnittBild(a, p, q, s.seite, k.klassen(s.kennung, ohne)), k.texte(s.kennung)),
    i?.stuecke.length ? breitentext(a, p, q, s.seite, i.breite) : null,
  ];
}

/**
 * Der Schalter «Pfeil»: links oder rechts der Strecke, in ihrer Richtung
 * gesehen. Ein gewählter Schnitt nennt die Richtung im Bild, vom Kern
 * (`info.pfeile`); beim Zeichnen und bei mehreren gibt es sie nicht -- dann
 * heissen die Stellungen nach der Zeichenrichtung.
 */
function schnittFelder(wert, setzen, info = null) {
  const seite = wert('seite');
  const wort = { links: t('links'), rechts: t('rechts') };
  const zeichenrichtung = {
    links: t('Der Pfeil zeigt links der Zeichenrichtung'), rechts: t('Der Pfeil zeigt rechts der Zeichenrichtung'),
  };
  const werte = ['links', 'rechts'].map((w) => ({
    wert: w, beschriftung: info?.pfeile?.[w] || wort[w], titel: zeichenrichtung[w],
  }));
  return [schalterzeile(t('Pfeil'), wahlSchalter({
    werte: mitVar(werte, seite), gewaehlt: seite, setzen: setzen('seite'),
    titel: t('Wohin der Pfeil zeigt: auf den Teil, den der Schnitt abtrennt'), klasse: '.cad-wahl',
  }))];
}

/** Was der Kern zu einem gewählten Schnitt weiss: b_i und die Fläche des abgetrennten Teils. */
function schnittInfo(info) {
  if (!info?.stuecke?.length) return [];
  return [el('p.cad-info', {
    text: t('b_i = {breite} mm · A′ = {flaeche} mm² abgetrennt',
      { breite: zahlText(info.breite, 0), flaeche: zahlText(info.flaeche, 0) }),
  })];
}

/** Was in der Seitenleiste steht, während das Werkzeug zeichnet. */
function schnittHinweis() {
  return el('p.cad-hinweis-klein', {
    text: t('Eine Strecke quer durch den Querschnitt. Der Pfeil zeigt auf den Teil, den sie '
      + 'abtrennt – zuerst links der Zeichenrichtung; gewählt dreht ihn der Schalter um. '
      + 'Gerechnet wird mit ihm der Schubfluss, in der Kachel «Schubfluss».'),
  });
}
