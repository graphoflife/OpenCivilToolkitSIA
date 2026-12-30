/**
 * vb_fahnenblech.js -- die Kacheln eines Fahnenblechs: die Bauteile mit ihrem
 * Stahl und woran angeschlossen wird, die Schrauben, ihre Abstände, Blech
 * und Naht mit dem Gelenk.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/fahnenblech.py).
 */

import { materialwahl, wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import {
  ausklinkungkachel, bauteilkachel, hilfeVon, schalter, schraubenwahl, traegerKurztext,
} from './vb_maske.js';

const fahnenblechKurztext = traegerKurztext;

/** Die Kacheln, in der Folge, in der man ein Fahnenblech entwirft. */
function fahnenblechKacheln(e, aendern) {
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
    bauteilkachel('fahnenblech', 'anschluesse', t('Woran das Blech geschweisst ist'), e, aendern),
    gruppenkapitel(schrauben, 'Schraubenbild', {
      zeichen: 'vb-schrauben', name: t('Schrauben'), fenster: t('Schrauben'), hilfe: hilfeVon('fahnenblech', 'schrauben'),
      wort: `${s.reihen * (s.spalten === 'zwei' ? 2 : 1)} × ${s.groesse} ${s.klasse}`,
      vor: schraubenwahl(s, anSchrauben),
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
    ausklinkungkachel('fahnenblech', e, aendern),
  ];
  blech.vollstaendig();
  schrauben.vollstaendig();
  return kacheln;
}

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  fahnenblech: { kurztext: fahnenblechKurztext, kacheln: fahnenblechKacheln },
};
