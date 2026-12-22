/**
 * verbindung.js -- Mittlere Tafel: Eingaben einer Verbindung.
 *
 * Von oben nach unten:
 *
 *     Verbindung Bezeichnung und Beschreibung
 *     Eingaben   je eine Kachel: die Bauteile mit ihrem Stahl und woran
 *                angeschlossen wird, die Schrauben, ihre Abstände, Blech und
 *                Naht mit dem Gelenk, die Kombinationen
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/fahnenblech.py), die Stellungen der Schalter
 * und die Hilfe ebenso (`katalog.verbindung`). Die Masse einer Art stehen im
 * Eintrag unter ihrem Namen, die Schrauben darin für sich. Gerechnet wird
 * nichts; das Bild steht unter «Diagramme» (vb_zeichnung.js).
 */

import { api } from './api.js';
import { feld, karte, materialwahl, wahlBlock, wahlSchalter } from './bausteine.js';
import { el, melden, zahlfeld } from './dom.js';
import { anfuegenKnopf, fallkopf, fallzeile } from './faelle.js';
import { gruppenkapitel, kachelApp, standOhne, zeilenstand } from './kapitel.js';
import { eingabegruppen, kopfPanel } from './maske.js';
import { groessenZeilen, reihenSchalter } from './profilwahl.js';
import { t } from './sprache.js';
import { eintragAendern, feldangabe, katalog, kernTat } from './zustand.js';

/** Was hinter dem Fragezeichen eines Kapitels steht (opencivil/verbindungen/hilfe.py). */
const hilfeVon = (kapitel) => katalog('verbindung', 'hilfe', kapitel);

/** Ein Schalter aus den Stellungen des Katalogs. */
const schalter = (liste, gewaehlt, setzen, titel) => wahlSchalter({
  werte: katalog('verbindung', liste), gewaehlt, setzen, titel,
});

/** Die beiden Profile in der Liste links: «IPE 300 – HEA 200». */
export const verbindungKurztext = (e) => `${e.traeger} – ${e.tragend}`;

/** Ein Profil: seine Reihe als Schalter, seine Grösse als Liste -- nur I-Profile. */
const profilZeilen = (profil, setzen) => [
  wahlBlock(t('Reihe'), reihenSchalter(profil, setzen, '', katalog('verbindung', 'reihen'))),
  ...groessenZeilen(profil, setzen, feld),
];

/** Woran der Träger angeschlossen wird, und beide Profile mit ihrem Stahl. */
function bauteile(e, aendern) {
  const setzen = (schluessel) => (w) => aendern((x) => { x[schluessel] = w; });
  const stahl = (schluessel, titel) => materialwahl('verbindung', e, schluessel, {
    text: t('Baustahl'), titel, setzen: setzen(schluessel),
  });
  const traeger = stahl('stahl_traeger', t('Der Stahl des Trägers'));
  const tragend = stahl('stahl_tragend', t('Der Stahl der Stütze oder des Hauptträgers'));
  return {
    schluessel: 'vb-bauteile', name: t('Bauteile'), titel: t('Bauteile'), hilfe: hilfeVon('bauteile'),
    inhalt: () => [
      karte(t('Träger'), [...profilZeilen(e.traeger, setzen('traeger')), traeger.zeile]),
      karte(t('Tragendes Bauteil'), [
        wahlBlock(t('Angeschlossen an'), schalter('anschluesse', e.fahnenblech.anschluss,
          (w) => aendern((x) => { x.fahnenblech.anschluss = w; }), t('Woran das Blech geschweisst ist'))),
        ...profilZeilen(e.tragend, setzen('tragend')), tragend.zeile,
      ]),
    ],
    stand: () => standOhne({
      an: true,
      text: t('{traeger} an {tragend}', { traeger: e.traeger, tragend: e.tragend }),
    }, traeger.fehlt || tragend.fehlt),
  };
}

/** Die Kombinationen: je eine Zeile mit V und N; «+ Kombination» legt der Kern an. */
function kombinationen(e) {
  const klasse = 'verbindungskombination';
  const zahlen = [
    ['V', t('Querkraft am Ende des Trägers')],
    ['N', t('Normalkraft im Träger, Zug positiv')],
  ];
  const zeile = (k, i) => {
    const aendern = (veraenderer) => eintragAendern(e.kennung, (x) => veraenderer(x.kombinationen[i]));
    return fallzeile({
      fall: k, aendern, was: t('Kombination'), nameTitel: t('Bezeichnung der Kombination'),
      zahlen: zahlen.map(([schluessel, titel]) => zahlfeld({
        wert: k[schluessel], schritt: 10, angabe: feldangabe(klasse, schluessel), titel,
        leer: 0, beiAenderung: (v) => aendern((x) => { x[schluessel] = v; }),
      })),
      entfernenTitel: t('Kombination entfernen'),
      entfernen: () => eintragAendern(e.kennung, (x) => { x.kombinationen.splice(i, 1); }),
    });
  };
  return {
    schluessel: 'kombinationen', name: t('Kombinationen'), titel: t('Kombinationen'),
    hilfe: hilfeVon('kombinationen'),
    inhalt: () => [el('div.unterkapitel', {}, [
      e.kombinationen.length
        ? fallkopf(zahlen.map(([s]) => [`${s}_{Ed}`, feldangabe(klasse, s).einheit]))
        : el('div.leer', { text: t('Ohne Kombination kein Nachweis.') }),
      ...e.kombinationen.map(zeile),
      anfuegenKnopf(t('Kombination'), () => kernTat((p) => api.kombinationAnlegen(p, e.kennung))
        .catch((fehler) => melden(t('Nicht angelegt: {meldung}', { meldung: fehler.message }), true))),
    ])],
    stand: () => zeilenstand(e.kombinationen,
      (n) => t('{n} {n:Kombination|Kombinationen}', { n }), t('keine Kombination')),
  };
}

/** Die Kacheln, in der Folge, in der man eine Verbindung entwirft. */
function kapitel(e) {
  const aendern = (veraenderer) => eintragAendern(e.kennung, veraenderer);
  const amBlech = (veraenderer) => aendern((x) => veraenderer(x.fahnenblech));
  const anSchrauben = (veraenderer) => amBlech((b) => veraenderer(b.schrauben));
  const b = e.fahnenblech;
  const s = b.schrauben;
  const blech = eingabegruppen('fahnenblech', b, amBlech);
  const schrauben = eingabegruppen('schraubenbild', s, anSchrauben);
  const schraube = (schluessel) => (w) => anSchrauben((x) => { x[schluessel] = w; });
  const stahl = materialwahl('verbindung', e, 'stahl_blech', {
    text: t('Baustahl'), titel: t('Der Stahl des Blechs'), setzen: (w) => aendern((x) => { x.stahl_blech = w; }),
  });
  const kacheln = [
    bauteile(e, aendern),
    gruppenkapitel(schrauben, 'Schraubenbild', {
      zeichen: 'vb-schrauben', name: t('Schrauben'), fenster: t('Schrauben'), hilfe: hilfeVon('schrauben'),
      wort: `${s.reihen * (s.spalten === 'zwei' ? 2 : 1)} × ${s.groesse} ${s.klasse}`,
      vor: [
        wahlBlock(t('Grösse'), schalter('groessen', s.groesse, schraube('groesse'), t('Der Durchmesser der Schrauben'))),
        wahlBlock(t('Festigkeitsklasse'), schalter('klassen', s.klasse, schraube('klasse'), t('Die Festigkeitsklasse der Schrauben'))),
        wahlBlock(t('In der Scherfuge'), schalter('fugen', s.fuge, schraube('fuge'), t('Welcher Teil der Schraube abschert'))),
      ],
      nach: [wahlBlock(t('Lochreihen nebeneinander'), schalter('spalten', s.spalten, schraube('spalten'),
        t('Wie viele Schrauben nebeneinander stehen')))],
    }),
    gruppenkapitel(schrauben, 'Abstände der Schrauben', {
      zeichen: 'vb-abstaende', name: t('Abstände'), hilfe: hilfeVon('abstaende'),
      werte: ['p_1', 'e_1'],
      vor: [wahlBlock(t('Abstände'), schalter('abstaende', s.abstaende, schraube('abstaende'),
        t('Übliche oder eigene Abstände')))],
    }),
    gruppenkapitel(blech, 'Blech und Naht', {
      zeichen: 'vb-blech', hilfe: hilfeVon('blech'), werte: ['t', 'a'],
      vor: [
        stahl.zeile,
        wahlBlock(t('Gelenk', {}, 'fahnenblech'), schalter('gelenke', b.gelenk, (w) => amBlech((x) => { x.gelenk = w; }),
          t('Wo sich der Träger verdreht: danach tragen Schrauben, Naht oder beide das Moment V · z'))),
        wahlBlock(t('Lage am Träger'), schalter('lagen', b.lage, (w) => amBlech((x) => { x.lage = w; }),
          t('Wie hoch das Blech am Träger sitzt'))),
      ],
      fehlt: stahl.fehlt,
    }),
    kombinationen(e),
  ];
  blech.vollstaendig();
  schrauben.vollstaendig();
  return [{ titel: '', kapitel: kacheln }];
}

/** Editor und Fenster einer Verbindung. */
export const verbindungApp = kachelApp(kapitel, 'verbindung/Kapitel',
  (e) => [kopfPanel(e, { schluessel: 'verbindung/Situation', titel: t('Verbindung', {}, 'stahlbau') })]);
