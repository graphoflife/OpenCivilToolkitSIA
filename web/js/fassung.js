/**
 * fassung.js -- welche Fassung die Seite ist, und was sie neu bringt.
 *
 * Die Nummer steht im Kern (opencivil/fassung.py), was jede Fassung neu
 * bringt, unter fassungen/, je Sprache; die Brücke schreibt beides als
 * Vorlage in die Seite (`<template id="fassung">`, index.html): die Zahlen
 * als Attribute, je Sprache eine Liste der Sätze. So steht es da, auch wenn
 * der Kern nicht startet. «Über» (haftung.js) und die Einstellungen zeigen
 * die Zeile mit Fassung und Datenfassung, «Über» dazu, was neu ist -- in
 * der Sprache der Seite, ohne ihre Sätze auf Deutsch.
 *
 * Nach einer Freigabe zeigt die Seite einmal, was neu ist -- wer sie schon
 * benutzt hat; wer zum ersten Mal kommt, hat kein Vorher, mit dem er
 * vergleichen könnte. Welche Fassung gesehen ist, merkt sich der Browser.
 * Das Fenster kommt erst, wenn der Haftungsausschluss bestätigt ist: zwei
 * Fenster übereinander wären eines zu viel. Als gesehen gilt die Fassung
 * erst, wenn ihr Fenster aufgeht: wer vor «Verstanden» neu lädt, sieht es
 * danach noch.
 */

import { el } from './dom.js';
import { dialogFenster } from './fenster.js';
import { schonBenutzt } from './ablage.js';
import { SPRACHE, t } from './sprache.js';

/** Welche Fassung zuletzt gesehen ist. */
const GESEHEN = 'opencivil.fassung';

/** Die Vorlage -- null in einer Seite ohne Brücke. */
function vorlage() {
  return document.getElementById('fassung');
}

/** «Fassung 1.1 · Datenfassung 1 · alle Fassungen» -- null ohne Vorlage. */
export function fassungszeile() {
  const angaben = vorlage()?.dataset;
  if (!angaben) return null;
  // Der Link kommt aus der Vorlage, wie die Brücke ihn schreibt: er schickt
  // nichts (tests/test_haftung.py).
  const freigaben = vorlage().content.querySelector('a').cloneNode(true);
  freigaben.textContent = t('alle Fassungen');
  return el('p.fassung-zeile', {}, [
    t('Fassung {nummer}', { nummer: angaben.fassung }), ' · ',
    el('span', {
      title: t('Die Form, in der Projekte gespeichert werden. Eine Datei aus einer älteren '
        + 'Datenfassung geht auf; eine aus einer neueren braucht eine neuere Fassung des '
        + 'Werkzeugs.'),
      text: t('Datenfassung {nummer}', { nummer: angaben.datenfassung }),
    }), ' · ', freigaben,
  ]);
}

/** Was die Fassung neu bringt, in der Sprache der Seite, sonst deutsch -- null ohne. */
function saetze() {
  const inhalt = vorlage()?.content;
  const liste = inhalt?.querySelector(`ul[lang="${SPRACHE}"]`)
    ?? inhalt?.querySelector('ul[lang="de"]');
  return liste?.cloneNode(true) ?? null;
}

/** «Neu in Fassung 1.1» mit seinen Sätzen -- null ohne. */
export function wasNeuIst() {
  const liste = saetze();
  return liste && el('div.fassung-neu', {}, [
    el('h3', { text: t('Neu in Fassung {nummer}', { nummer: vorlage().dataset.fassung }) }),
    liste,
  ]);
}

/**
 * Einmal beim Start, vor dem Kern: ist die Fassung der Seite eine andere
 * als die zuletzt gesehene, zeigt ein Fenster, was neu ist -- sobald
 * `bestaetigt` erfüllt ist, der Haftungsausschluss also bestätigt.
 */
export function neuNachFreigabe(bestaetigt) {
  const fassung = vorlage()?.dataset.fassung;
  const liste = saetze();
  if (!fassung || !liste) return;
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
      titel: t('Neu in Fassung {nummer}', { nummer: fassung }),
      zeichen: 'haftung',
      klasse: '.haftung',
      inhalt: () => [liste],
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
