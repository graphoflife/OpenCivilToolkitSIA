/**
 * fassung.js -- welche Fassung die Seite ist, und was sie neu bringt.
 *
 * Die Nummer steht im Kern (opencivil/fassung.py), was jede Fassung neu
 * bringt, unter fassungen/; die Brücke schreibt beides als Vorlage in die
 * Seite (`<template id="fassung">`, index.html). So steht es da, auch wenn
 * der Kern nicht startet. «Über» (haftung.js) und die Einstellungen zeigen
 * die Zeile mit Fassung und Datenfassung, «Über» dazu, was neu ist.
 *
 * Nach einer Freigabe zeigt die Seite einmal, was neu ist -- wer sie schon
 * benutzt hat; wer zum ersten Mal kommt, hat kein Vorher, mit dem er
 * vergleichen könnte. Welche Fassung gesehen ist, merkt sich der Browser.
 * Das Fenster kommt erst, wenn der Haftungsausschluss bestätigt ist: zwei
 * Fenster übereinander wären eines zu viel. Als gesehen gilt die Fassung
 * erst, wenn ihr Fenster aufgeht: wer vor «Verstanden» neu lädt, sieht es
 * danach noch.
 */

import { dialogFenster } from './fenster.js';
import { schonBenutzt } from './ablage.js';

/** Welche Fassung zuletzt gesehen ist. */
const GESEHEN = 'opencivil.fassung';

/** Ein Teil der Vorlage, frisch kopiert -- null ohne Vorlage oder ohne diesen Teil. */
function teil(auswahl) {
  const vorlage = document.getElementById('fassung');
  return vorlage?.content.querySelector(auswahl)?.cloneNode(true) ?? null;
}

/** «Fassung 1.1 · Datenfassung 1 · alle Fassungen» -- vor der ersten Freigabe ohne Nummer. */
export function fassungszeile() {
  return teil('.fassung-zeile');
}

/** «Neu in Fassung 1.1» mit seinen Sätzen -- null vor der ersten Freigabe. */
export function wasNeuIst() {
  return teil('.fassung-neu');
}

/**
 * Einmal beim Start, vor dem Kern: ist die Fassung der Seite eine andere
 * als die zuletzt gesehene, zeigt ein Fenster, was neu ist -- sobald
 * `bestaetigt` erfüllt ist, der Haftungsausschluss also bestätigt.
 */
export function neuNachFreigabe(bestaetigt) {
  const fassung = document.getElementById('fassung')?.dataset.fassung;
  const saetze = wasNeuIst()?.querySelector('ul');
  if (!fassung || !saetze) return;
  let gesehen;
  try {
    gesehen = localStorage.getItem(GESEHEN);
  } catch {
    return;
  }
  if (gesehen === fassung) return;
  // Wer zum ersten Mal kommt, kennt die Fassung damit. Vor dem Ablegen
  // fragen: was abgelegt ist, zählte sonst schon als Besuch.
  if (gesehen === null && !schonBenutzt()) {
    ablegen(fassung);
    return;
  }
  bestaetigt.then(() => {
    if (!ablegen(fassung)) return;
    dialogFenster({
      titel: `Neu in Fassung ${fassung}`,
      zeichen: 'haftung',
      klasse: '.haftung',
      inhalt: () => [saetze],
    });
  });
}

/** Merkt sich die Fassung als gesehen; false ohne Ablage -- dann lieber nie als jedes Mal. */
function ablegen(fassung) {
  try {
    localStorage.setItem(GESEHEN, fassung);
    return true;
  } catch {
    return false;
  }
}
