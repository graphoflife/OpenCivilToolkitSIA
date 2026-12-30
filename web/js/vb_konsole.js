/**
 * vb_konsole.js -- die Kacheln einer Konsole aus Beton, eines ausgeklinkten
 * Trägerendes und eines Köchers: ihre Masse, das Lager und die Stäbe.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/konsole.py, betonauflager.py und koecher.py).
 */

import { materialwahl, wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { hilfeVon, schalter } from './vb_maske.js';

/** Höhe, Breite und Zugband in der Liste links: «400 × 300, 4 ⌀14». */
const konsoleKurztext = ({ konsole: s }) => `${s.h} × ${s.b}, ${s.n} ⌀${s.D}`;

/** Der Träger und die Höhe seiner Nase: «650 × 300, 350». */
const betonauflagerKurztext = ({ betonauflager: s }) => `${s.h_T} × ${s.b}, ${s.h}`;

/** Die Stütze und wie tief sie steckt: «400 × 400, 950 tief». */
const koecherKurztext = ({ koecher: s }) => t('{h} × {b}, {t} tief', { h: s.h, b: s.b, t: s.t });

/** Was alle brauchen: die Gruppen, die zwei Materialien und die Schalter ihrer Stabenden. */
function werkzeug(e, aendern, art, betonTitel) {
  const s = e[art];
  const amTeil = (veraenderer) => aendern((x) => veraenderer(x[art]));
  const gruppen = eingabegruppen(art, s, amTeil);
  const material = (schluessel, text, titel) => materialwahl('verbindung', e, schluessel, {
    text, titel, setzen: (w) => aendern((x) => { x[schluessel] = w; }),
  });
  return {
    gruppen,
    s,
    amTeil,
    beton: material('beton', t('Beton'), betonTitel),
    stab: material('betonstahl', t('Betonstahl'), t('Der Betonstahl der Stäbe und Bügel')),
    kapitel: (name, zeichen, hilfe, werte, rest = {}) => gruppenkapitel(gruppen, name, {
      zeichen, hilfe: hilfeVon(art, hilfe), werte, ...rest,
    }),
    ende: (feld, titel) => wahlBlock(t('Ende der Stäbe'),
      schalter('stabenden', s[feld], (w) => amTeil((x) => { x[feld] = w; }), titel)),
  };
}

function konsoleKacheln(e, aendern) {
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

function betonauflagerKacheln(e, aendern) {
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

function koecherKacheln(e, aendern) {
  const { gruppen, s, amTeil, beton, stab, kapitel } = werkzeug(e, aendern, 'koecher', t('Der Beton des Köchers'));
  const kacheln = [
    kapitel('Stütze im Köcher', 'vb-art-koecher', 'stuetze', ['h', 'b'], { fehlt: beton.fehlt, vor: [beton.zeile] }),
    kapitel('Köcher und Verguss', 'vb-koecher', 'koecher', ['t', 'd_w', 't_m'], {
      vor: [wahlBlock(t('Schalung'), schalter('schalungen', s.schalung,
        (w) => amTeil((x) => { x.schalung = w; }), t('Wie die Flächen der Stütze und des Köchers sind')))],
    }),
    kapitel('Liegende Ringe', 'vb-ringe', 'ringe', ['n_o', 'D_r'], { fehlt: stab.fehlt, vor: [stab.zeile] }),
    kapitel('Senkrechte Stäbe', 'vb-senkrecht', 'senkrecht', ['n_v', 'D_v']),
  ];
  gruppen.vollstaendig();
  return kacheln;
}

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  konsole: { kurztext: konsoleKurztext, kacheln: konsoleKacheln },
  koecher: { kurztext: koecherKurztext, kacheln: koecherKacheln },
  betonauflager: { kurztext: betonauflagerKurztext, kacheln: betonauflagerKacheln },
};
