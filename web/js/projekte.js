/**
 * projekte.js -- die Projekte oben links: ein Reiter je Projekt, «+» für ein
 * neues.
 *
 * Ein Klick wählt ein Projekt, und darunter stehen nur dessen Einträge
 * (Benutzer, 2026-11-20). Das gezeigte trägt ×: es entfernt das Projekt nach
 * einer Rückfrage, und nie das letzte -- ohne Projekt gäbe es nichts zu
 * zeigen. Den Namen des gezeigten ändert das Feld darüber (index.html); einen
 * Namen, den schon ein anderes trägt, weist es ab, wie der Kern
 * (opencivil/projekt/mappe.py).
 *
 * Gespeichert, geöffnet und im Browser abgelegt werden alle Projekte
 * zusammen (ablage.js); gerechnet wird je Projekt.
 */

import { el, ersetzen, melden } from './dom.js';
import { nameUebernehmen } from './maske.js';
import { rueckfrage } from './fenster.js';
import { aufzaehlen, t } from './sprache.js';
import {
  anzeigename, katalog, mappeAendern, naechsterName, projektAendern, projektSetzen, zustand,
} from './zustand.js';

/** Zeichnet die Reiter in `behaelter` und schreibt den Namen des gezeigten ins `namensfeld`. */
export function projekteZeichnen(behaelter, namensfeld) {
  const { mappe, projekt: gezeigt } = zustand;
  if (!mappe) return ersetzen(behaelter);
  // Wer gerade tippt, behält, was er getippt hat.
  if (document.activeElement !== namensfeld) namensfeld.value = gezeigt.name;
  const mehrere = mappe.projekte.length > 1;
  // Wie bisher «A und B und C»: auf Deutsch bleibt der Titel Zeichen für Zeichen.
  const stoffe = katalog('neues_projekt', 'vorlage').materialien.map(anzeigename).join(` ${t('und')} `);
  return ersetzen(behaelter, el('div.projektreihe', { role: 'tablist', 'aria-label': t('Projekte') }, [
    ...mappe.projekte.map((p) => reiter(p, p === gezeigt, mehrere)),
    el('button.knopf.knopf-zart.projekt-neu', {
      type: 'button',
      text: '+',
      title: t('Neues Projekt – mit {stoffe} und je App einer Sandbox', { stoffe }),
      on: { click: () => projektNeu(namensfeld) },
    }),
  ]));
}

function reiter(p, gezeigt, mehrere) {
  return el('div.projekt-reiter', { class: gezeigt ? 'ist-aktiv' : '' }, [
    el('button.projekt-knopf', {
      type: 'button', role: 'tab', 'aria-selected': String(gezeigt), text: p.name, title: p.name,
      on: { click: () => { if (!gezeigt) projektSetzen(p); } },
    }),
    gezeigt && mehrere ? el('button.projekt-weg', {
      type: 'button',
      text: '×',
      title: t('«{name}» entfernen', { name: p.name }),
      on: { click: () => entfernen(p) },
    }) : null,
  ]);
}

/**
 * Das Namensfeld über den Reitern: es nimmt keinen leeren Namen und keinen,
 * den ein anderes Projekt schon trägt. Einmal beim Start -- das Feld bleibt
 * stehen, `projekteZeichnen` schreibt nur den Namen hinein.
 */
export function namensfeldEinrichten(feld) {
  feld.addEventListener('change', () => nameUebernehmen(feld, zustand.projekt.name, {
    pruefen: (name) => (zustand.mappe.projekte.some((p) => p !== zustand.projekt && p.name === name)
      ? t('«{name}» heisst schon ein anderes Projekt', { name }) : ''),
    setzen: (name) => projektAendern((p) => { p.name = name; }),
  }));
}

/**
 * Ein neues Projekt nach der Vorlage des Kerns (`katalog.neues_projekt`),
 * hinter den anderen und gleich gezeigt. Sein Name steht markiert im Feld:
 * wer tippt, benennt es.
 */
function projektNeu(namensfeld) {
  const { vorlage, stamm } = katalog('neues_projekt');
  const neu = { ...structuredClone(vorlage), name: naechsterName(stamm, zustand.mappe.projekte.map((p) => p.name)) };
  mappeAendern((m) => m.projekte.push(neu), neu);
  namensfeld.focus();
  namensfeld.select();
  melden(t('«{name}» angelegt – den Namen ändert das Feld oben.', { name: neu.name }));
}

async function entfernen(p) {
  const wahl = await rueckfrage({
    titel: t('Projekt entfernen'),
    zeichen: 'projekte',
    zusatz: p.name,
    text: t('«{name}» geht weg, mit allem, was darin steht. Die anderen Projekte bleiben.',
      { name: p.name }),
    wahlen: [{
      wert: 'entfernen',
      knopf: t('Entfernen'),
      gefahr: true,
      erklaerung: t('Zurück kommt es nur aus einer gespeicherten Datei.'),
    }],
  });
  if (wahl !== 'entfernen') return;
  const { projekte } = zustand.mappe;
  const i = projekte.indexOf(p);
  mappeAendern((m) => m.projekte.splice(i, 1), projekte[i + 1] ?? projekte[i - 1]);
  melden(t('«{name}» entfernt.', { name: p.name }));
}

/**
 * Öffnet eine Datei mit Projekten (ablage.js, `ausDateiLaden`): fragt, ob
 * sie die bisherigen ersetzen oder hinter ihnen dazukommen. Ein Name, den es
 * schon gibt, bekommt dann eine Nummer: «Halle» wird «Halle 2». Gezeigt wird
 * das erste aus der Datei. Stammt sie aus einer älteren Fassung, steht in
 * der Frage, was der Kern beim Öffnen angepasst hat; die Datei selbst bleibt,
 * wie sie ist.
 */
export async function dateiAufnehmen({ mappe, datei, angepasst = [] }) {
  const namen = (projekte) => aufzaehlen(projekte.map((p) => t('«{name}»', { name: p.name })));
  const zahl = mappe.projekte.length;
  const wie = await rueckfrage({
    titel: t('Datei öffnen'),
    zeichen: 'projekte',
    zusatz: datei,
    text: (zahl === 1 ? t('Darin steht ein Projekt: {namen}.', { namen: namen(mappe.projekte) })
      : t('Darin stehen {n} Projekte: {namen}.', { n: zahl, namen: namen(mappe.projekte) }))
      + (angepasst.length
        ? ` ${t('Die Datei stammt aus einer älteren Fassung; beim Öffnen angepasst – die Datei '
          + 'selbst bleibt, wie sie ist:')}`
        : ''),
    liste: angepasst,
    wahlen: [{
      wert: 'ersetzen',
      knopf: t('Alles ersetzen'),
      gefahr: true,
      erklaerung: t('Statt {namen}.', { namen: namen(zustand.mappe.projekte) })
        + (zustand.ungespeichert
          ? ` ${t('Was seit dem letzten Speichern geändert ist, geht verloren.')}` : ''),
    }, {
      wert: 'hinzufuegen',
      knopf: t('Hinzufügen'),
      erklaerung: t('Hinter den Projekten hier. Ein Name, den es schon gibt, bekommt eine Nummer.'),
    }],
  });
  if (wie === 'ersetzen') {
    // Angepasst steht nicht mehr da, was in der Datei steht: der Punkt am
    // Speichern-Knopf sagt es.
    projektSetzen(mappe.projekte[0], { mappe, ungespeichert: angepasst.length > 0 });
    melden(t('«{datei}» geöffnet: {namen}.', { datei, namen: namen(mappe.projekte) }));
  } else if (wie === 'hinzufuegen') {
    const vergeben = new Set(zustand.mappe.projekte.map((p) => p.name));
    const dazu = mappe.projekte.map((p) => {
      let name = p.name;
      for (let n = 2; vergeben.has(name); n += 1) name = `${p.name} ${n}`;
      vergeben.add(name);
      return { ...p, name };
    });
    mappeAendern((m) => m.projekte.push(...dazu), dazu[0]);
    melden(t('Aus «{datei}» dazugekommen: {namen}.', { datei, namen: namen(dazu) }));
  }
}
