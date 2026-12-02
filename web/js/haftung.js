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
 * jedes Fenster.
 */

import { el } from './dom.js';
import { dialogFenster } from './fenster.js';

/** Welche Fassung bestätigt ist. */
const BESTAETIGT = 'opencivil.haftung';

/** Was in der Vorlage steht, frisch kopiert -- jedes Fenster bekommt sein eigenes. */
function text(vorlage) {
  return [...vorlage.content.cloneNode(true).children];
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

/** Das Fenster, das nur «Verstanden» schliesst -- solange die Fassung der Seite nicht bestätigt ist. */
function fragen(vorlage) {
  const fassung = vorlage.dataset.fassung;
  if (bestaetigt(fassung)) return;
  let verstanden = false;
  const dialog = dialogFenster({
    titel: 'OpenCivilToolkitSIA',
    zusatz: 'vor dem ersten Gebrauch',
    zeichen: 'haftung',
    klasse: '.haftung',
    zwingend: true,
    inhalt: (schliessen) => [
      ...text(vorlage),
      el('div.haftung-knoepfe', {}, [el('button.knopf.knopf-haupt', {
        type: 'button',
        text: 'Verstanden',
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
  dialog.addEventListener('close', () => {
    if (!verstanden) fragen(vorlage);
  });
}

/**
 * Einmal beim Start, vor dem Kern: fragt, wenn nötig, und legt «Über» auf
 * `knopf`. Ohne Vorlage -- eine Seite ohne Brücke -- geschieht nichts.
 */
export function haftungEinrichten(knopf) {
  const vorlage = document.getElementById('haftung');
  if (!vorlage) return;
  knopf.addEventListener('click', () => dialogFenster({
    titel: 'Über OpenCivilToolkitSIA',
    zeichen: 'haftung',
    klasse: '.haftung',
    inhalt: () => text(vorlage),
  }));
  fragen(vorlage);
}
