/**
 * vb_fuge.js -- die Kacheln einer Fuge zwischen zwei Betonen: die beiden
 * Betone mit der Fläche dazwischen, und die Stäbe quer durch sie. Eine
 * Betonierfuge geht auch ohne Stäbe; bei einem Bewehrungsanschluss
 * übergreifen sie oben mit der Bewehrung.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/betonierfuge.py und bewehrungsanschluss.py).
 */

import { materialwahl, wahlBlock, zweiSchalter } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { hilfeVon, schalter } from './vb_maske.js';

/** Dicke und Stäbe in der Liste links: «d = 250, ⌀12/150». */
const kurztext = (s, bewehrt) => (bewehrt ? `d = ${s.d}, ⌀${s.D}/${s.s}` : `d = ${s.d}`);

const betonierfugeKurztext = ({ betonierfuge: s }) => kurztext(s, s.bewehrt);
const bewehrungsanschlussKurztext = ({ bewehrungsanschluss: s }) => kurztext(s, true);

/** Beide Kacheln: `bewehrt`, ob Stäbe durch die Fuge gehen, `davor` und `danach` die Schalter nur einer Art. */
function kacheln(art, e, aendern, { bewehrt, davor = () => null, danach = () => null }) {
  const s = e[art];
  const amTeil = (veraenderer) => aendern((x) => veraenderer(x[art]));
  const setzen = (schluessel) => (w) => amTeil((x) => { x[schluessel] = w; });
  const gruppen = eingabegruppen(art, s, amTeil);
  const material = (schluessel, text, titel) => materialwahl('verbindung', e, schluessel, {
    text, titel, setzen: (w) => aendern((x) => { x[schluessel] = w; }),
  });
  const unten = material('beton', t('Beton unten'), t('Der ältere Beton, unter der Fuge'));
  const oben = material('beton_2', t('Beton oben'), t('Der neuere Beton, über der Fuge'));
  const stab = bewehrt ? material('betonstahl', t('Betonstahl'), t('Der Betonstahl der Stäbe durch die Fuge')) : null;
  const alle = [
    gruppenkapitel(gruppen, 'Fuge', {
      zeichen: 'vb-fuge', hilfe: hilfeVon(art, 'fuge'), werte: ['b', 'd'], fehlt: unten.fehlt || oben.fehlt,
      vor: [
        unten.zeile, oben.zeile,
        wahlBlock(t('Oberfläche'), schalter('fugenflaechen', s.flaeche, setzen('flaeche'),
          t('Wie rau der ältere Beton ist, wenn der neuere dazukommt'))),
      ],
    }),
    gruppenkapitel(gruppen, 'Stäbe durch die Fuge', {
      zeichen: 'vb-fugenstaebe', hilfe: hilfeVon(art, 'staebe'), werte: ['D', 's'], fehlt: stab?.fehlt,
      wort: bewehrt ? '' : t('keine', {}, 'fugenstaebe'),
      vor: [
        davor(s, setzen),
        ...(bewehrt ? [
          stab.zeile,
          wahlBlock(t('Wo in der Dicke'), schalter('stablagen', s.lage, setzen('lage'),
            t('Wo die Stäbe in der Dicke stehen'))),
          wahlBlock(t('Ende unten'), schalter('stabenden', s.ende, setzen('ende'),
            t('Wie die Stäbe unter der Fuge enden'))),
        ] : []),
        danach(s, setzen),
      ],
    }),
  ];
  gruppen.vollstaendig();
  return alle;
}

const betonierfugeKacheln = (e, aendern) => kacheln('betonierfuge', e, aendern, {
  bewehrt: e.betonierfuge.bewehrt,
  davor: (s, setzen) => wahlBlock(t('Stäbe'), zweiSchalter({
    stellungen: [[false, t('ohne')], [true, t('mit')]], gewaehlt: s.bewehrt, setzen: setzen('bewehrt'),
    titel: t('Ob Stäbe quer durch die Fuge gehen'),
  })),
});

const bewehrungsanschlussKacheln = (e, aendern) => kacheln('bewehrungsanschluss', e, aendern, {
  bewehrt: true,
  danach: (s, setzen) => wahlBlock(t('Stahl könnte fliessen'), zweiSchalter({
    stellungen: [[false, t('nein')], [true, t('ja')]], gewaehlt: s.plastisch, setzen: setzen('plastisch'),
    titel: t('Ob sich an der Fuge ein Fliessgelenk bilden kann: dann muss der Stoss mehr halten'),
  })),
});

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  betonierfuge: { kurztext: betonierfugeKurztext, kacheln: betonierfugeKacheln },
  bewehrungsanschluss: { kurztext: bewehrungsanschlussKurztext, kacheln: bewehrungsanschlussKacheln },
};
