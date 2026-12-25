/**
 * vb_konsole.js -- die Kacheln einer Konsole aus Beton: ihre Masse, die Last
 * auf ihrer Lagerplatte und das Zugband oben.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/konsole.py).
 */

import { materialwahl, wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { hilfeVon, schalter } from './vb_maske.js';

/** Höhe, Breite und Zugband in der Liste links: «400 × 300, 4 ⌀14». */
export const konsoleKurztext = ({ konsole: s }) => `${s.h} × ${s.b}, ${s.n} ⌀${s.D}`;

export function konsoleKacheln(e, aendern) {
  const art = 'konsole';
  const s = e[art];
  const amTeil = (veraenderer) => aendern((x) => veraenderer(x[art]));
  const gruppen = eingabegruppen(art, s, amTeil);
  const material = (schluessel, text, titel) => materialwahl('verbindung', e, schluessel, {
    text, titel, setzen: (w) => aendern((x) => { x[schluessel] = w; }),
  });
  const beton = material('beton', t('Beton'), t('Der Beton der Konsole und der Stütze'));
  const stab = material('betonstahl', t('Betonstahl'), t('Der Betonstahl des Zugbands'));
  const kacheln = [
    gruppenkapitel(gruppen, 'Konsole', {
      zeichen: 'vb-konsole', hilfe: hilfeVon(art, 'konsole'), werte: ['h', 'b', 'l_K'], fehlt: beton.fehlt, vor: [beton.zeile],
    }),
    gruppenkapitel(gruppen, 'Last und Lagerplatte', {
      zeichen: 'vb-last', hilfe: hilfeVon(art, 'last'), werte: ['a_c', 'l_P', 'b_P'],
    }),
    gruppenkapitel(gruppen, 'Zugband', {
      zeichen: 'vb-zugband', hilfe: hilfeVon(art, 'zugband'), werte: ['n', 'D'], fehlt: stab.fehlt,
      vor: [
        stab.zeile,
        wahlBlock(t('Ende der Stäbe'), schalter('stabenden', s.ende, (w) => amTeil((x) => { x.ende = w; }),
          t('Wie die Stäbe auf beiden Seiten enden'))),
      ],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}
