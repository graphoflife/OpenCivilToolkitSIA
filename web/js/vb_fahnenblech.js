/**
 * vb_fahnenblech.js -- die Kacheln eines Fahnenblechs: die Bauteile mit ihrem
 * Stahl und woran angeschlossen wird, die Schrauben, ihre Abstände, Blech
 * und Naht mit dem Gelenk.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/fahnenblech.py).
 */

import { feld, karte, materialwahl, wahlBlock } from './bausteine.js';
import { gruppenkapitel, standOhne } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { groessenZeilen, reihenSchalter } from './profilwahl.js';
import { t } from './sprache.js';
import { hilfeVon, schalter } from './vb_maske.js';
import { katalog } from './zustand.js';

/** Die beiden Profile in der Liste links: «IPE 300 – HEA 200». */
export const fahnenblechKurztext = (e) => `${e.traeger} – ${e.tragend}`;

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
    schluessel: 'vb-bauteile', name: t('Bauteile'), titel: t('Bauteile'), hilfe: hilfeVon('fahnenblech', 'bauteile'),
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

/** Die Kacheln, in der Folge, in der man ein Fahnenblech entwirft. */
export function fahnenblechKacheln(e, aendern) {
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
      zeichen: 'vb-schrauben', name: t('Schrauben'), fenster: t('Schrauben'), hilfe: hilfeVon('fahnenblech', 'schrauben'),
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
      zeichen: 'vb-abstaende', name: t('Abstände'), hilfe: hilfeVon('fahnenblech', 'abstaende'),
      werte: ['p_1', 'e_1'],
      vor: [wahlBlock(t('Abstände'), schalter('abstaende', s.abstaende, schraube('abstaende'),
        t('Übliche oder eigene Abstände')))],
    }),
    gruppenkapitel(blech, 'Blech und Naht', {
      zeichen: 'vb-blech', hilfe: hilfeVon('fahnenblech', 'blech'), werte: ['t', 'a'],
      vor: [
        stahl.zeile,
        wahlBlock(t('Gelenk', {}, 'fahnenblech'), schalter('gelenke', b.gelenk, (w) => amBlech((x) => { x.gelenk = w; }),
          t('Wo sich der Träger verdreht: danach tragen Schrauben, Naht oder beide das Moment V · z'))),
        wahlBlock(t('Lage am Träger'), schalter('lagen', b.lage, (w) => amBlech((x) => { x.lage = w; }),
          t('Wie hoch das Blech am Träger sitzt'))),
      ],
      fehlt: stahl.fehlt,
    }),
  ];
  blech.vollstaendig();
  schrauben.vollstaendig();
  return kacheln;
}
