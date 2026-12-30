/**
 * vb_winkelanschluss.js – die Kacheln eines Winkelanschlusses.
 *
 * VERANTWORTUNG:
 *   Woran angeschlossen wird, die Schrauben und ihre Abstände, die Winkel und
 *   die Ausklinkung des Trägers. Felder, Gruppen und Zeichen kommen aus dem
 *   Kern (maske.js).
 */

import { materialwahl, wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import {
  ausklinkungkachel, bauteilkachel, hilfeVon, schalter, schraubenwahl, traegerKurztext, winkelwahl,
} from './vb_maske.js';

const winkelanschlussKurztext = traegerKurztext;

/** Die Kacheln, in der Folge, in der man den Anschluss entwirft. */
function winkelanschlussKacheln(e, aendern) {
  const w = e.winkelanschluss;
  const s = w.schrauben;
  const amWinkel = (veraenderer) => aendern((x) => veraenderer(x.winkelanschluss));
  const anSchrauben = (veraenderer) => amWinkel((b) => veraenderer(b.schrauben));
  const setzen = (schluessel) => (wert) => amWinkel((x) => { x[schluessel] = wert; });
  const masse = eingabegruppen('winkelanschluss', w, amWinkel);
  const schrauben = eingabegruppen('schraubenspalte', s, anSchrauben);
  const stahl = materialwahl('verbindung', e, 'stahl_blech', {
    text: t('Baustahl'), titel: t('Der Stahl der Winkel'), setzen: (wert) => aendern((x) => { x.stahl_blech = wert; }),
  });
  const kacheln = [
    bauteilkachel('winkelanschluss', 'auflagen', t('Woran die Winkel geschraubt sind'), e, aendern),
    gruppenkapitel(masse, 'Winkel', {
      zeichen: 'vb-stab', hilfe: hilfeVon('winkelanschluss', 'winkel'), werte: ['w_1', 'w_2'],
      wort: w.winkelzahl === 'zwei' ? `2 ${w.winkel}` : w.winkel,
      vor: [
        ...winkelwahl(w.winkel, setzen('winkel'), [wahlBlock(t('Schenkel am Träger'), schalter('stegschenkel',
          w.schenkel, setzen('schenkel'), t('Welcher Schenkel am Trägersteg liegt')))]),
        wahlBlock(t('Anzahl'), schalter('winkelzahlen', w.winkelzahl, setzen('winkelzahl'),
          t('Auf einer oder auf beiden Seiten des Trägerstegs'))),
        stahl.zeile,
        wahlBlock(t('Lage am Träger'), schalter('lagen', w.lage, setzen('lage'), t('Wie hoch das Blech am Träger sitzt'))),
      ],
      fehlt: stahl.fehlt,
    }),
    gruppenkapitel(schrauben, 'Schraubenreihe', {
      zeichen: 'vb-schrauben', name: t('Schrauben'), fenster: t('Schrauben'), hilfe: hilfeVon('winkelanschluss', 'schrauben'),
      wort: `${s.reihen} × ${s.groesse} ${s.klasse}`, vor: schraubenwahl(s, anSchrauben),
    }),
    gruppenkapitel(schrauben, 'Abstände der Schrauben', {
      zeichen: 'vb-abstaende', name: t('Abstände'), hilfe: hilfeVon('winkelanschluss', 'abstaende'),
      werte: ['p_1', 'e_1'],
      vor: [wahlBlock(t('Abstände'), schalter('abstaende', s.abstaende,
        (wert) => anSchrauben((x) => { x.abstaende = wert; }), t('Übliche oder eigene Abstände')))],
    }),
    ausklinkungkachel('winkelanschluss', e, aendern),
  ];
  masse.vollstaendig();
  schrauben.vollstaendig();
  return kacheln;
}

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  winkelanschluss: { kurztext: winkelanschlussKurztext, kacheln: winkelanschlussKacheln },
};
