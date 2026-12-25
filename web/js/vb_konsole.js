/**
 * vb_konsole.js -- die Kacheln einer Konsole aus Beton und eines ausgeklinkten
 * Trägerendes: ihre Masse, das Lager und die Stäbe des Stabwerks.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/konsole.py und betonauflager.py).
 */

import { materialwahl, wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { hilfeVon, schalter } from './vb_maske.js';

/** Höhe, Breite und Zugband in der Liste links: «400 × 300, 4 ⌀14». */
export const konsoleKurztext = ({ konsole: s }) => `${s.h} × ${s.b}, ${s.n} ⌀${s.D}`;

/** Der Träger und die Höhe seiner Nase: «650 × 300, 350». */
export const betonauflagerKurztext = ({ betonauflager: s }) => `${s.h_T} × ${s.b}, ${s.h}`;

/** Was beide brauchen: die Gruppen, die zwei Materialien und die Schalter ihrer Stabenden. */
function werkzeug(e, aendern, art, betonTitel) {
  const s = e[art];
  const amTeil = (veraenderer) => aendern((x) => veraenderer(x[art]));
  const gruppen = eingabegruppen(art, s, amTeil);
  const material = (schluessel, text, titel) => materialwahl('verbindung', e, schluessel, {
    text, titel, setzen: (w) => aendern((x) => { x[schluessel] = w; }),
  });
  return {
    gruppen,
    beton: material('beton', t('Beton'), betonTitel),
    stab: material('betonstahl', t('Betonstahl'), t('Der Betonstahl der Stäbe und Bügel')),
    kapitel: (name, zeichen, hilfe, werte, rest = {}) => gruppenkapitel(gruppen, name, {
      zeichen, hilfe: hilfeVon(art, hilfe), werte, ...rest,
    }),
    ende: (feld, titel) => wahlBlock(t('Ende der Stäbe'),
      schalter('stabenden', s[feld], (w) => amTeil((x) => { x[feld] = w; }), titel)),
  };
}

export function konsoleKacheln(e, aendern) {
  const { gruppen, beton, stab, kapitel, ende } = werkzeug(e, aendern, 'konsole',
    t('Der Beton der Konsole und der Stütze'));
  const kacheln = [
    kapitel('Konsole', 'vb-konsole', 'konsole', ['h', 'b', 'l_K'], { fehlt: beton.fehlt, vor: [beton.zeile] }),
    kapitel('Last und Lagerplatte', 'vb-last', 'last', ['a_c', 'l_P', 'b_P']),
    kapitel('Zugband', 'vb-zugband', 'zugband', ['n', 'D'], {
      fehlt: stab.fehlt, vor: [stab.zeile, ende('ende', t('Wie die Stäbe auf beiden Seiten enden'))],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}

export function betonauflagerKacheln(e, aendern) {
  const { gruppen, beton, stab, kapitel, ende } = werkzeug(e, aendern, 'betonauflager', t('Der Beton des Trägers'));
  const kacheln = [
    kapitel('Träger und Nase', 'vb-art-betonauflager', 'traeger', ['h_T', 'b', 'h'],
      { fehlt: beton.fehlt, vor: [beton.zeile] }),
    kapitel('Lager und Lagerplatte', 'vb-last', 'lager', ['a_c', 'l_P', 'b_P']),
    kapitel('Zugband der Nase', 'vb-nase', 'nase', ['n', 'D'], {
      fehlt: stab.fehlt, vor: [stab.zeile, ende('ende', t('Wie die Stäbe vorn in der Nase enden'))],
    }),
    kapitel('Aufhängung', 'vb-aufhaengung', 'aufhaengung', ['n_h', 'D_h']),
    kapitel('Stäbe unten', 'vb-staebe-unten', 'unten', ['n_u', 'D_u'], {
      vor: [ende('ende_unten', t('Wie die Stäbe an der Stirne des Trägers enden'))],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}
