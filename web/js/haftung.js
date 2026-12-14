/**
 * haftung.js -- der Haftungsausschluss: beim ersten Öffnen und unter «Über».
 *
 * Der Text steht im Kern (opencivil/haftung.py); die Brücke schreibt ihn als
 * Vorlage in die Seite (`<template id="haftung">`, index.html), mit seiner
 * Fassung. So ist er da, bevor der Rechenkern geladen ist: wer die Seite zum
 * ersten Mal öffnet, liest ihn, während Python lädt.
 *
 * Beim ersten Öffnen steht er in einem Fenster über der ganzen Seite, das
 * nur «Verstanden» schliesst; vorher lässt sich die Seite nicht bedienen.
 * Welche Fassung bestätigt ist, merkt sich der Browser; eine neue fragt
 * wieder, ebenso nach «Alles zurücksetzen» (ablage.js). Wo der Browser
 * nichts ablegen lässt, etwa in manchem privaten Fenster, fragt die Seite
 * bei jedem Öffnen.
 *
 * «Über» in der Fussleiste zeigt dasselbe jederzeit, zum Schliessen wie
 * jedes Fenster, dazu die Fassung und was sie neu bringt (fassung.js).
 */

import { el } from './dom.js';
import { dialogFenster } from './fenster.js';
import { fassungszeile, wasNeuIst } from './fassung.js';
import { SPRACHE, t } from './sprache.js';

/** Welche Fassung bestätigt ist. */
const BESTAETIGT = 'opencivil.haftung';

/**
 * Was in der Vorlage steht, frisch kopiert -- jedes Fenster bekommt sein
 * eigenes: der Abschnitt in der Sprache der Seite, sonst der deutsche. Eine
 * Übersetzung schliesst mit dem Satz, dass der deutsche Text massgebend ist.
 */
function text(vorlage) {
  const inhalt = vorlage.content;
  const teil = inhalt.querySelector(`[data-sprache="${SPRACHE}"]`)
    || inhalt.querySelector('[data-sprache="de"]') || inhalt;
  return [...teil.cloneNode(true).children];
}

function bestaetigt(fassung) {
  try {
    return localStorage.getItem(BESTAETIGT) === fassung;
  } catch {
    return false;
  }
}

function merken(fassung) {
  try {
    localStorage.setItem(BESTAETIGT, fassung);
  } catch {
    // Ohne Ablage fragt die Seite beim nächsten Öffnen wieder -- mehr geht nicht.
  }
}

/**
 * Das Fenster, das nur «Verstanden» schliesst -- solange die Fassung der
 * Seite nicht bestätigt ist. Erfüllt, sobald sie es ist.
 */
function fragen(vorlage) {
  const fassung = vorlage.dataset.fassung;
  if (bestaetigt(fassung)) return Promise.resolve();
  return new Promise((erfuellen) => {
    const zeigen = () => {
      let verstanden = false;
      const dialog = dialogFenster({
        titel: 'OpenCivilToolkitSIA',
        zusatz: t('vor dem ersten Gebrauch'),
        zeichen: 'haftung',
        klasse: '.haftung',
        zwingend: true,
        inhalt: (schliessen) => [
          ...text(vorlage),
          el('div.haftung-knoepfe', {}, [el('button.knopf.knopf-haupt', {
            type: 'button',
            text: t('Verstanden'),
            on: {
              click: () => {
                verstanden = true;
                merken(fassung);
                schliessen();
              },
            },
          })]),
        ],
      });
      // Zweimal Esc schliesst ein Fenster im Browser auch gegen seinen Willen: dann kommt es wieder.
      dialog.addEventListener('close', () => (verstanden ? erfuellen() : zeigen()));
    };
    zeigen();
  });
}

/**
 * Einmal beim Start, vor dem Kern: fragt, wenn nötig, und legt «Über» auf
 * `knopf`. Gibt ein Versprechen zurück, erfüllt, sobald der
 * Haftungsausschluss bestätigt ist -- gleich, wenn er es schon war. Ohne
 * Vorlage -- eine Seite ohne Brücke -- geschieht nichts, und es ist
 * gleich erfüllt.
 */
export function haftungEinrichten(knopf) {
  const vorlage = document.getElementById('haftung');
  if (!vorlage) return Promise.resolve();
  knopf.addEventListener('click', () => dialogFenster({
    titel: t('Über OpenCivilToolkitSIA'),
    zeichen: 'haftung',
    klasse: '.haftung',
    inhalt: () => [fassungszeile(), ...text(vorlage), wasNeuIst()].filter(Boolean),
  }));
  return fragen(vorlage);
}
