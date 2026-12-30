/**
 * vb_rahmenknoten.js -- die Kacheln eines geschweissten Rahmenknotens: Träger
 * und Stütze mit ihrem Stahl, die Nähte, wie die Stütze am Knoten weitergeht,
 * die Rippen und die Bleche am Schubfeld.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/rahmenknoten.py).
 */

import { materialwahl, wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { bauteilkachel, hilfeVon, schalter, traegerKurztext } from './vb_maske.js';

const rahmenknotenKurztext = traegerKurztext;

/** Die Kacheln, in der Folge, in der man einen Rahmenknoten entwirft. */
function rahmenknotenKacheln(e, aendern) {
  const k = e.rahmenknoten;
  const amKnoten = (veraenderer) => aendern((x) => veraenderer(x.rahmenknoten));
  const setzen = (schluessel) => (w) => amKnoten((x) => { x[schluessel] = w; });
  const gruppen = eingabegruppen('rahmenknoten', k, amKnoten);
  // Rippen und Stegbleche sind aus demselben Stahl; ohne sie braucht es keinen.
  const stahl = () => materialwahl('verbindung', e, 'stahl_blech', {
    text: t('Baustahl'), titel: t('Der Stahl der Rippen und Stegbleche'),
    setzen: (w) => aendern((x) => { x.stahl_blech = w; }),
  });
  const rippen = k.rippen === 'beide' ? stahl() : null;
  const bleche = k.verstaerkung === 'keine' ? null : stahl();
  const kacheln = [
    bauteilkachel('rahmenknoten', null, '', e, aendern),
    gruppenkapitel(gruppen, 'Nähte am Träger', {
      zeichen: 'vb-rahmennaht', name: t('Nähte'), hilfe: hilfeVon('rahmenknoten', 'naehte'), werte: ['a_f', 'a'],
      vor: [wahlBlock(t('An den Flanschen'), schalter('nahtarten', k.flanschnaht, setzen('flanschnaht'),
        t('Wie die Flansche des Trägers angeschweisst sind')))],
    }),
    gruppenkapitel(gruppen, 'Stütze am Knoten', {
      zeichen: 'vb-stuetzenende', hilfe: hilfeVon('rahmenknoten', 'stuetze'), werte: ['c_o', 'eta_S'],
      vor: [wahlBlock(t('Über dem Träger'), schalter('stuetzenenden', k.stuetzenende, setzen('stuetzenende'),
        t('Ob die Stütze über dem Träger weitergeht')))],
    }),
    gruppenkapitel(gruppen, 'Rippen', {
      zeichen: 'vb-rippen', hilfe: hilfeVon('rahmenknoten', 'rippen'), werte: ['b_R', 't_R'],
      wort: rippen ? '' : t('keine', {}, 'rippen'), fehlt: rippen?.fehlt,
      vor: [
        wahlBlock(t('In der Stütze'), schalter('rippen', k.rippen, setzen('rippen'),
          t('Ob die Stütze auf der Höhe der Flansche Rippen hat'))),
        rippen?.zeile,
      ],
    }),
    gruppenkapitel(gruppen, 'Stegbleche', {
      zeichen: 'vb-schubfeld', hilfe: hilfeVon('rahmenknoten', 'schubfeld'), werte: ['b_S', 't_S'],
      wort: bleche ? '' : t('keine', {}, 'stegbleche'), fehlt: bleche?.fehlt,
      vor: [
        wahlBlock(t('Am Schubfeld'), schalter('schubfelder', k.verstaerkung, setzen('verstaerkung'),
          t('Womit das Schubfeld verstärkt ist'))),
        bleche?.zeile,
      ],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  rahmenknoten: { kurztext: rahmenknotenKurztext, kacheln: rahmenknotenKacheln },
};
