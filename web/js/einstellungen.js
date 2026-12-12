/**
 * einstellungen.js -- das Zahnrad oben rechts.
 *
 * Was selten gebraucht wird und nicht aus Versehen geschehen soll, steht
 * hinter dem Zahnrad, in einem Fenster über der ganzen Seite -- nicht offen
 * in der Kopfleiste (Benutzer, 2026-11-22). Heute sind es sechs Dinge:
 *
 *   1. Welche Fassung die Seite ist, mit dem Weg zu allen Freigaben
 *      (fassung.js; Plan vom 2026-12-04, Schritt 2).
 *   2. Die Sprache (sprache.js; Schritt 6) -- nur, wenn es mehr als eine
 *      gibt. Ein Wechsel legt den Stand ab und lädt die Seite neu; im
 *      Programm antwortet ab dann auch Claude in ihr.
 *   3. Die Darstellung, hell oder dunkel (darstellung.js; Benutzer,
 *      2026-12-03).
 *   4. Nur im Programm: ob es im Menü steht und Claude Desktop mit ihm
 *      rechnet (einrichtung.js; Plan vom 2026-12-04, Schritt 3).
 *   5. Nur im Programm: wie neue Fassungen von GitHub kommen, und welche
 *      beim nächsten Start läuft (aktualisierung.js; Schritt 4).
 *   6. Alles zurücksetzen, was die Seite im Browser abgelegt hat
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
import { wahlSchalter, zweiSchalter } from './bausteine.js';
import { darstellung, darstellungWaehlen } from './darstellung.js';
import { einrichtungAbschnitt } from './einrichtung.js';
import { aktualisierungAbschnitt } from './aktualisierung.js';
import { fassungszeile } from './fassung.js';
import { imProgramm, spracheSagen } from './programm.js';
import {
  angeboten, SPRACHE, SPRACHEN, spracheMerken, t,
} from './sprache.js';
import { ablegenJetzt, aendern, zustand } from './zustand.js';

/**
 * @param knopf      das Zahnrad in der Kopfleiste
 * @param speichern  was «Speichern» daneben tut -- dieselbe Funktion, keine zweite
 */
export function einstellungenEinrichten(knopf, { speichern }) {
  knopf.addEventListener('click', () => einstellungenZeigen(speichern));
}

function einstellungenZeigen(speichern) {
  dialogFenster({
    titel: t('Einstellungen'),
    zeichen: 'einstellungen',
    klasse: '.einstellungen',
    inhalt: (schliessen) => [
      el('h3', { text: t('Fassung') }),
      fassungszeile(),
      ...spracheAbschnitt(),
      el('h3', { text: t('Darstellung') }),
      el('p', { text: t('Die Seite hell oder dunkel. Die Wahl bleibt in diesem Browser, '
        + 'bis du sie änderst.') }),
      darstellungWahl(),
      ...(imProgramm() ? [
        el('h3', { text: t('Programm') }), einrichtungAbschnitt(),
        el('h3', { text: t('Updates') }), aktualisierungAbschnitt(),
      ] : []),
      el('h3', { text: t('Alles zurücksetzen') }),
      el('p', { text: wasWeggeht() }),
      el('p', {
        text: t('Was die Seite für den Betrieb ohne Netz geladen hat, bleibt. Wer etwas '
          + 'behalten will, speichert es vorher als Datei; «Öffnen» holt es zurück.'),
      }),
      el('div.einstellungen-knoepfe', {}, [
        // Ohne Kern gibt es noch keine Projekte, die sich speichern liessen.
        zustand.mappe ? el('button.knopf', {
          type: 'button', text: t('Alle Projekte speichern'), on: { click: speichern },
        }) : null,
        el('button.knopf.knopf-gefahr', {
          type: 'button',
          text: t('Alles zurücksetzen …'),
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
 * Die Sprache: je angebotene ein Knopf, mit ihrem Namen in ihr selbst --
 * wer die gewählte nicht liest, findet so die eigene. Gibt es nur eine,
 * fehlt der Abschnitt. Ausserhalb des Deutschen sagt ein Satz, dass die
 * deutsche Fassung massgebend ist (Plan vom 2026-12-04).
 */
function spracheAbschnitt() {
  const angebot = angeboten();
  if (angebot.length < 2) return [];
  const meldung = el('p');
  return [
    el('h3', { text: t('Sprache') }),
    el('p', {
      text: [
        t('In dieser Sprache spricht die Seite, und in ihr schreibt sie die Berichte.'),
        imProgramm() ? t('Auch Claude antwortet in ihr.') : '',
        t('Ein Wechsel lädt die Seite neu; dein Stand bleibt.'),
      ].filter(Boolean).join(' '),
    }),
    SPRACHE === 'de' ? null : el('p', {
      text: t('Massgebend ist die deutsche Fassung; die anderen Sprachen sind Übersetzungen.'),
    }),
    el('div.einstellungen-knoepfe', {}, [wahlSchalter({
      werte: angebot.map((sprache) => ({ wert: sprache, beschriftung: SPRACHEN[sprache] })),
      gewaehlt: SPRACHE,
      titel: t('Die Sprache der Seite – ein Wechsel lädt sie neu'),
      setzen: (sprache) => spracheWechseln(sprache, meldung),
    })]),
    meldung,
  ].filter(Boolean);
}

/**
 * Wechselt die Sprache: legt den Stand ab, merkt sich die Wahl, sagt sie
 * dem Programm und lädt neu. Lässt sich der Stand nicht ablegen, fragt es
 * vorher -- nach dem Neuladen wäre weg, was nicht als Datei gespeichert ist.
 */
async function spracheWechseln(sprache, meldung) {
  if (!ablegenJetzt()) {
    const wahl = await rueckfrage({
      titel: t('Sprache wechseln'),
      zeichen: 'einstellungen',
      text: t('Der jetzige Stand lässt sich in diesem Browser nicht ablegen. Was nicht als '
        + 'Datei gespeichert ist, wäre nach dem Wechsel weg.'),
      wahlen: [{
        wert: 'wechseln',
        knopf: t('Trotzdem wechseln'),
        erklaerung: t('Die Seite lädt neu, in der gewählten Sprache.'),
        gefahr: true,
      }],
    });
    if (wahl !== 'wechseln') return;
  }
  if (!spracheMerken(sprache)) {
    meldung.textContent = t('Dieser Browser kann sich keine Wahl merken – die Sprache bleibt.');
    return;
  }
  if (imProgramm()) await spracheSagen(sprache);
  location.reload();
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
      stellungen: [['hell', t('hell')], ['dunkel', t('dunkel')]],
      gewaehlt: darstellung(),
      titel: t('Die Seite hell oder dunkel – Klicken schaltet um'),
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
  const namen = (zustand.mappe?.projekte ?? []).map((p) => t('«{name}»', { name: p.name }));
  const und = (teile) => undListe(teile, t('und'));
  let projekte = t('alle Projekte mit ihren Sandboxen');
  if (namen.length === 1) {
    projekte = t('das Projekt {name} mit seinen Sandboxen', { name: namen[0] });
  } else if (namen.length) {
    projekte = t('die {n} Projekte {namen} mit ihren Sandboxen',
      { n: namen.length, namen: und(namen) });
  }
  const n = gerettete().length;
  const aufbewahrt = [];
  if (n === 1) aufbewahrt.push(t('einen aufbewahrten Stand'));
  else if (n) aufbewahrt.push(t('{n} aufbewahrte Stände', { n }));
  const einstellungen = t('die Einstellungen der Oberfläche, etwa die Darstellung, wo die '
    + 'Werkzeuge im Zeichenfenster stehen und welche Bereiche zugeklappt sind');
  const datei = arbeitsstandAufDerPlatte();
  const was = datei
    ? t('Löscht den Arbeitsstand in {datei}: {projekte}. Dazu alles, was diese Seite in '
      + 'deinem Browser abgelegt hat: {rest}.',
    { datei, projekte, rest: und([...aufbewahrt, einstellungen]) })
    : t('Löscht alles, was diese Seite in deinem Browser abgelegt hat: {alles}.',
      { alles: und([projekte, ...aufbewahrt, einstellungen]) });
  return `${was} ${t('Danach beginnt die Seite wie beim ersten Besuch, hell und mit dem Beispiel.')}`;
}

async function zuruecksetzenFragen() {
  const wahl = await rueckfrage({
    titel: t('Alles zurücksetzen'),
    zeichen: 'einstellungen',
    text: zustand.ungespeichert
      ? t('Der jetzige Stand ist noch nicht als Datei gespeichert. Zurücksetzen lässt sich '
        + 'nicht zurücknehmen.')
      : t('Zurücksetzen lässt sich nicht zurücknehmen.'),
    wahlen: [{
      wert: 'zuruecksetzen',
      knopf: t('Zurücksetzen'),
      erklaerung: arbeitsstandAufDerPlatte()
        ? t('Der Arbeitsstand und alles im Browser gehen weg; die Seite beginnt neu, mit dem '
          + 'Beispiel.')
        : t('Alles im Browser geht weg; die Seite beginnt neu, mit dem Beispiel.'),
      gefahr: true,
    }],
  });
  if (wahl === 'zuruecksetzen') allesZuruecksetzen();
}
