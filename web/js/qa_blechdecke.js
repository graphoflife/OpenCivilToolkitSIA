/**
 * qa_blechdecke.js -- die Blechverbunddecke im Zeichenfenster der Querschnittsanalyse.
 *
 * Eine Decke ist ein Element mit ihrem Beton (2026-11-27): n Rippen an einem
 * Knoten -- ihrer Ecke links unten, der Unterkante der Rippen --, ihr Beton
 * und ihr Profilblech aus Materialien des Projekts, die Masse des Blechs aus
 * seinem Datenblatt. Eingesetzt wird sie mit der Vorlage
 * «Blechverbunddecke» (qa_vorlagen.js), verschoben wie ein Profil, geändert
 * in der Seitenleiste. Bewehrung zeichnet man in ihren Beton wie in jedes
 * Polygon. Eine Analyse rechnet höchstens eine Decke; eine zweite meldet
 * der Kern rot.
 *
 * In der Seitenleiste stehen die Masse unter ihrem Zeichen, «h_p»; ihr
 * Name ist der Titel des Feldes, und darüber zeigt eine Rippe, was jedes
 * Zeichen meint -- beides vom Kern.
 *
 * WAS HIER GERECHNET WIRD -- UND WAS NICHT:
 * Nichts. Den Umriss ihres Betons, die Linie ihres Blechs, wie dick es ist,
 * d_p und b_0 schickt der Kern mit der Antwort zur Zeichnung
 * (`blechdecken`); mitgeschoben wird es wie jedes Element mit einem Umriss
 * vom Kern (qa_umriss.js). Name, Zeichen, Grenze und Einheit jedes Masses
 * kommen aus dem Kern; ob eines ein anderes verletzt -- die Rippe höher als
 * die Decke, unten breiter als ihr Abstand --, sagt er, wenn das Feld fragt.
 */

import { pfad, zahlText } from './cad_ansicht.js';
import { zahlfeldMitVar } from './cad_app.js';
import { cadZeile } from './cad_palette.js';
import { el, svgEl } from './dom.js';
import { stoffzeile } from './qa_elemente.js';
import { skizze } from './qa_skizze.js';
import { gesehen, ohneUmriss } from './qa_umriss.js';
import { t } from './sprache.js';
import { feldangabe } from './zustand.js';

/** Die Masse einer Decke, in der Folge ihrer Felder, je mit dem Schritt der Pfeile. */
export const MASSE = [['h', 10], ['rippen', 1], ['h_p', 5], ['b_s', 10], ['b_o', 5], ['b_u', 5], ['A_p', 50]];

/** Die zwei Materialien einer Decke und wie ihre Zeile heisst. */
export const STOFFE = [['beton', t('Beton')], ['blech', t('Blech')]];

/**
 * Die Art der Elemente (qa_elemente.js): ein Punkt mit einem Umriss vom Kern
 * (qa_umriss.js) -- ihrem Beton --, darüber die Linie ihres Blechs. Gefangen
 * wird an jeder Ecke des Betons.
 */
export const BLECHDECKE = {
  liste: 'blechdecken', klasse: 'blechdecke', form: 'punkt', rang: 5,
  flaeche: { klasse: 'cad-beton' },
  darueber: blechlinie,
  felder: deckenFelder,
  info: deckenInfo,
  titel: () => t('Blechverbunddecke'),
  bild: (a, e, k) => ohneUmriss(a, BLECHDECKE, e, k),
  lage: `${t('Ecke')} `,
};

/** Die Linie des Blechs einer Decke im Bild -- oder null, solange der Kern sie nicht kennt. */
function blechlinie(a, e, k) {
  const g = gesehen(a, BLECHDECKE, e);
  return g && svgEl('path', {
    d: pfad(a.v, g.info.blech.map(g.schieben), false), class: k.klassen(e.kennung, 'cad-profilblech'),
  });
}

/**
 * Das Feld eines Masses unter seinem Zeichen, in der Seitenleiste. Ein
 * Mass, das ein anderes begrenzt, weist schon das Feld ab: es fragt den
 * Kern, bei mehreren gewählten für jede.
 */
function massfeld(feld, schritt, wert, setzen) {
  const angabe = feldangabe('blechdecke', feld);
  return cadZeile(angabe.zeichen, zahlfeldMitVar({
    wert, titel: angabe.heisst, schritt, angabe, beiAenderung: setzen,
  }), angabe.einheit || '');
}

/**
 * Die Felder einer Decke -- für eine gewählte wie für mehrere
 * (qa_elemente.js). `info` ist, was der Kern zu einer einzelnen weiss: mit
 * ihm steht ihre Rippe mit den Massen darüber.
 */
function deckenFelder(wert, setzen, info = null) {
  return [
    info?.rippe ? el('div.cad-rippenbild', {}, [skizze(info.rippe, 200, 120)]) : null,
    ...STOFFE.map(([feld, beschriftung]) => stoffzeile('blechdecke', feld, wert, setzen, { beschriftung })),
    ...MASSE.map(([feld, schritt]) => massfeld(feld, schritt, wert(feld), setzen(feld))),
  ];
}

/** Was der Kern zu einer gezeichneten Decke weiss: ihre Breite, d_p, b_0 und das Blech. */
function deckenInfo(info) {
  if (!info) return [];
  const w = info.werte;
  const blechwerte = { dicke: zahlText(w.t, 2), e: zahlText(w.e), a: zahlText(w.A, 0) };
  return [
    el('p.cad-info', {
      text: `b = ${zahlText(w.b)} mm · d_p = ${zahlText(w.d_p)} mm · b_0 = ${zahlText(w.b_0)} mm`,
    }),
    el('p.cad-info', {
      text: (info.hinterschnitten
        ? t('Hinterschnittenes Blech: t = {dicke} mm, e = {e} mm, A = {a} mm² über die Breite b', blechwerte)
        : t('Offenes Blech: t = {dicke} mm, e = {e} mm, A = {a} mm² über die Breite b', blechwerte)),
    }),
  ];
}
