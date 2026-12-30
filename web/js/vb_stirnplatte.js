/**
 * vb_stirnplatte.js -- die Kacheln einer kurzen Stirnplatte: die Bauteile mit
 * ihrem Stahl und woran geschraubt wird, die Schrauben, ihre Abstände, Platte
 * und Naht.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/stirnplatte.py).
 */

import { materialwahl, wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import {
  ausklinkungkachel, bauteilkachel, hilfeVon, schalter, schraubenwahl, traegerKurztext,
} from './vb_maske.js';

const stirnplatteKurztext = traegerKurztext;

/** Die Kacheln, in der Folge, in der man eine Stirnplatte entwirft. */
function stirnplatteKacheln(e, aendern) {
  const p = e.stirnplatte;
  const s = p.schrauben;
  const anPlatte = (veraenderer) => aendern((x) => veraenderer(x.stirnplatte));
  const anSchrauben = (veraenderer) => anPlatte((b) => veraenderer(b.schrauben));
  const platte = eingabegruppen('stirnplatte', p, anPlatte);
  const schrauben = eingabegruppen('schraubenpaare', s, anSchrauben);
  const stahl = materialwahl('verbindung', e, 'stahl_blech', {
    text: t('Baustahl'), titel: t('Der Stahl des Blechs'), setzen: (w) => aendern((x) => { x.stahl_blech = w; }),
  });
  const kacheln = [
    bauteilkachel('stirnplatte', 'auflagen', t('Woran die Platte geschraubt ist'), e, aendern),
    gruppenkapitel(schrauben, 'Schraubenbild', {
      zeichen: 'vb-schrauben', name: t('Schrauben'), fenster: t('Schrauben'), hilfe: hilfeVon('stirnplatte', 'schrauben'),
      wort: `${2 * s.reihen} × ${s.groesse} ${s.klasse}`, vor: schraubenwahl(s, anSchrauben),
    }),
    gruppenkapitel(schrauben, 'Abstände der Schrauben', {
      zeichen: 'vb-abstaende', name: t('Abstände'), hilfe: hilfeVon('stirnplatte', 'abstaende'),
      werte: ['w', 'p_1'],
      vor: [wahlBlock(t('Abstände'), schalter('abstaende', s.abstaende,
        (w) => anSchrauben((x) => { x.abstaende = w; }), t('Übliche oder eigene Abstände')))],
    }),
    gruppenkapitel(platte, 'Platte und Naht', {
      zeichen: 'vb-stirnplatte', hilfe: hilfeVon('stirnplatte', 'blech'), werte: ['t', 'a'],
      vor: [
        stahl.zeile,
        wahlBlock(t('Lage am Träger'), schalter('lagen', p.lage, (w) => anPlatte((x) => { x.lage = w; }),
          t('Wie hoch das Blech am Träger sitzt'))),
      ],
      fehlt: stahl.fehlt,
    }),
    ausklinkungkachel('stirnplatte', e, aendern),
  ];
  platte.vollstaendig();
  schrauben.vollstaendig();
  return kacheln;
}

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  stirnplatte: { kurztext: stirnplatteKurztext, kacheln: stirnplatteKacheln },
};
