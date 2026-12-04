/**
 * einstellungen.js -- das Zahnrad oben rechts.
 *
 * Was selten gebraucht wird und nicht aus Versehen geschehen soll, steht
 * hinter dem Zahnrad, in einem Fenster über der ganzen Seite -- nicht offen
 * in der Kopfleiste (Benutzer, 2026-11-22). Heute sind es fünf Dinge:
 *
 *   1. Welche Fassung die Seite ist, mit dem Weg zu allen Freigaben
 *      (fassung.js; Plan vom 2026-12-04, Schritt 2).
 *   2. Die Darstellung, hell oder dunkel (darstellung.js; Benutzer,
 *      2026-12-03).
 *   3. Nur im Programm: ob es im Menü steht und Claude Desktop mit ihm
 *      rechnet (einrichtung.js; Plan vom 2026-12-04, Schritt 3).
 *   4. Nur im Programm: wie neue Fassungen von GitHub kommen, und welche
 *      beim nächsten Start läuft (aktualisierung.js; Schritt 4).
 *   5. Alles zurücksetzen, was die Seite im Browser abgelegt hat
 *      (`allesZuruecksetzen`, ablage.js). Das Fenster sagt, was dabei
 *      weggeht, mit den Namen der Projekte; wer etwas behalten will,
 *      speichert es im selben Fenster als Datei. Zurückgesetzt wird erst
 *      nach einer Rückfrage.
 *
 * Das Fenster braucht den Kern nicht: es geht auch auf, wenn er nicht
 * startet -- gerade dann kann ein Neubeginn helfen.
 */

import { el, undListe } from './dom.js';
import { dialogFenster, rueckfrage } from './fenster.js';
import { allesZuruecksetzen, arbeitsstandAufDerPlatte, gerettete } from './ablage.js';
import { zweiSchalter } from './bausteine.js';
import { darstellung, darstellungWaehlen } from './darstellung.js';
import { einrichtungAbschnitt } from './einrichtung.js';
import { aktualisierungAbschnitt } from './aktualisierung.js';
import { fassungszeile } from './fassung.js';
import { imProgramm } from './programm.js';
import { aendern, zustand } from './zustand.js';

/**
 * @param knopf      das Zahnrad in der Kopfleiste
 * @param speichern  was «Speichern» daneben tut -- dieselbe Funktion, keine zweite
 */
export function einstellungenEinrichten(knopf, { speichern }) {
  knopf.addEventListener('click', () => einstellungenZeigen(speichern));
}

function einstellungenZeigen(speichern) {
  dialogFenster({
    titel: 'Einstellungen',
    zeichen: 'einstellungen',
    klasse: '.einstellungen',
    inhalt: (schliessen) => [
      el('h3', { text: 'Fassung' }),
      fassungszeile(),
      el('h3', { text: 'Darstellung' }),
      el('p', { text: 'Die Seite hell oder dunkel. Die Wahl bleibt in diesem Browser, '
        + 'bis du sie änderst.' }),
      darstellungWahl(),
      ...(imProgramm() ? [
        el('h3', { text: 'Programm' }), einrichtungAbschnitt(),
        el('h3', { text: 'Updates' }), aktualisierungAbschnitt(),
      ] : []),
      el('h3', { text: 'Alles zurücksetzen' }),
      el('p', { text: wasWeggeht() }),
      el('p', {
        text: 'Was die Seite für den Betrieb ohne Netz geladen hat, bleibt. Wer etwas '
          + 'behalten will, speichert es vorher als Datei; «Öffnen» holt es zurück.',
      }),
      el('div.einstellungen-knoepfe', {}, [
        // Ohne Kern gibt es noch keine Projekte, die sich speichern liessen.
        zustand.mappe ? el('button.knopf', {
          type: 'button', text: 'Alle Projekte speichern', on: { click: speichern },
        }) : null,
        el('button.knopf.knopf-gefahr', {
          type: 'button',
          text: 'Alles zurücksetzen …',
          on: {
            click: () => {
              schliessen();
              zuruecksetzenFragen();
            },
          },
        }),
      ]),
    ],
  });
}

/**
 * Hell oder dunkel: ein Schalter, der nach jedem Umschalten neu steht. Mit
 * ihm zeichnet die ganze Seite neu -- die Diagramme lesen ihre Farben beim
 * Zeichnen aus dem Stil (`stilfarbe`, dom.js) und behielten sonst die alten.
 */
function darstellungWahl() {
  const platz = el('div.einstellungen-knoepfe');
  const schalterZeigen = () => {
    const schalter = zweiSchalter({
      stellungen: [['hell', 'hell'], ['dunkel', 'dunkel']],
      gewaehlt: darstellung(),
      titel: 'Die Seite hell oder dunkel – Klicken schaltet um',
      setzen: (wert) => {
        darstellungWaehlen(wert);
        schalterZeigen().focus();
        // Ohne Kern ist noch nichts gezeichnet, was seine Farben festhält.
        if (zustand.mappe) aendern();
      },
    });
    platz.replaceChildren(schalter);
    return schalter;
  };
  schalterZeigen();
  return platz;
}

/**
 * Was weggeht, mit Namen: «die 2 Projekte «Wohnhaus» und «Halle» mit ihren
 * Sandboxen, einen aufbewahrten Stand und …». Im Programm liegen die Projekte
 * nicht im Browser, sondern in der Datei des Arbeitsstands: dann nennt es sie.
 */
function wasWeggeht() {
  const namen = (zustand.mappe?.projekte ?? []).map((p) => `«${p.name}»`);
  let projekte = 'alle Projekte mit ihren Sandboxen';
  if (namen.length === 1) projekte = `das Projekt ${namen[0]} mit seinen Sandboxen`;
  else if (namen.length) projekte = `die ${namen.length} Projekte ${undListe(namen)} mit ihren Sandboxen`;
  const n = gerettete().length;
  const aufbewahrt = [];
  if (n === 1) aufbewahrt.push('einen aufbewahrten Stand');
  else if (n) aufbewahrt.push(`${n} aufbewahrte Stände`);
  const einstellungen = 'die Einstellungen der Oberfläche, etwa die Darstellung, wo die '
    + 'Werkzeuge im Zeichenfenster stehen und welche Bereiche zugeklappt sind';
  const datei = arbeitsstandAufDerPlatte();
  const was = datei
    ? `Löscht den Arbeitsstand in ${datei}: ${projekte}. Dazu alles, was diese Seite in `
      + `deinem Browser abgelegt hat: ${undListe([...aufbewahrt, einstellungen])}.`
    : `Löscht alles, was diese Seite in deinem Browser abgelegt hat: `
      + `${undListe([projekte, ...aufbewahrt, einstellungen])}.`;
  return `${was} Danach beginnt die Seite wie beim ersten Besuch, hell und mit dem Beispiel.`;
}

async function zuruecksetzenFragen() {
  const wahl = await rueckfrage({
    titel: 'Alles zurücksetzen',
    zeichen: 'einstellungen',
    text: zustand.ungespeichert
      ? 'Der jetzige Stand ist noch nicht als Datei gespeichert. Zurücksetzen lässt sich '
        + 'nicht zurücknehmen.'
      : 'Zurücksetzen lässt sich nicht zurücknehmen.',
    wahlen: [{
      wert: 'zuruecksetzen',
      knopf: 'Zurücksetzen',
      erklaerung: arbeitsstandAufDerPlatte()
        ? 'Der Arbeitsstand und alles im Browser gehen weg; die Seite beginnt neu, mit dem Beispiel.'
        : 'Alles im Browser geht weg; die Seite beginnt neu, mit dem Beispiel.',
      gefahr: true,
    }],
  });
  if (wahl === 'zuruecksetzen') allesZuruecksetzen();
}
