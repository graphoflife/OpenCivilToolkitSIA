/**
 * vb_holz_beton.js -- die Kacheln eines Holzes auf Beton: eine Stütze auf ihrer
 * Fussplatte oder eine Schwelle, der Mörtel und der Beton darunter, und was V
 * und Zug hält -- die Reibung oder ein Produkt nach seinem Datenblatt.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/holzstuetze.py und schwellebeton.py).
 */

import { materialwahl, wahlBlock, wahlSchalter } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { datenblatt, hilfeVon, schalter } from './vb_maske.js';
import { katalog } from './zustand.js';

const holzstuetzeKurztext = ({ holzstuetze: s }) => `${s.b} × ${s.h}, ${s.b_p} × ${s.h_p} × ${s.t}`;
const schwelleBetonKurztext = ({ schwellebeton: s }) => `${s.b} × ${s.h}`;

/** Beide Arten: `kapitel`, `zeichen` und `titel` des Holzes, `platte`, ob eine aus Stahl dazwischen liegt. */
function kacheln(art, e, aendern, { kapitel, schluessel, zeichen, titel, platte }) {
  const s = e[art];
  const amTeil = (veraenderer) => aendern((x) => veraenderer(x[art]));
  const setzen = (feld) => (w) => amTeil((x) => { x[feld] = w; });
  const gruppen = eingabegruppen(art, s, amTeil);
  const material = (feld, text, worin) => materialwahl('verbindung', e, feld, {
    text, titel: worin, setzen: (w) => aendern((x) => { x[feld] = w; }),
  });
  const holz = material('holz', t('Holz'), titel);
  const stahl = platte ? material('stahl_blech', t('Baustahl'), t('Der Stahl der Fussplatte')) : null;
  const beton = material('beton', t('Beton'), t('Der Beton unter dem Holz'));
  const alle = [
    gruppenkapitel(gruppen, kapitel, {
      zeichen, hilfe: hilfeVon(art, schluessel), werte: ['b', 'h'], fehlt: holz.fehlt,
      vor: [holz.zeile, wahlBlock(t('Feuchteklasse'), wahlSchalter({
        werte: katalog('querschnittsanalyse', 'feuchteklassen'), gewaehlt: s.feuchteklasse,
        setzen: setzen('feuchteklasse'), titel: t('Wie feucht das Holz im Bauwerk im Mittel ist'),
      }))],
    }),
    platte ? gruppenkapitel(gruppen, 'Fussplatte', {
      zeichen: 'vb-fussplatte', hilfe: hilfeVon(art, 'platte'), werte: ['b_p', 'h_p', 't'], fehlt: stahl.fehlt,
      vor: [stahl.zeile],
    }) : null,
    gruppenkapitel(gruppen, 'Mörtel und Beton', {
      zeichen: 'vb-beton', hilfe: hilfeVon(art, 'beton'), werte: ['t_m', 'H'], fehlt: beton.fehlt, vor: [beton.zeile],
    }),
    gruppenkapitel(gruppen, 'Querkraft und Abheben', {
      zeichen: 'vb-schub', hilfe: hilfeVon(art, 'halt'), wort: s.halt === 'reibung' ? t('Reibung') : '',
      werte: ['mu', 'V_R', 'Z_R'],
      vor: [wahlBlock(t('Was das Holz hält'), schalter('halte', s.halt, setzen('halt'),
        t('Was das Holz gegen Schieben und Abheben hält')))],
      nach: [s.halt === 'produkt' ? datenblatt(s, setzen('datenblatt')) : null],
    }),
  ].filter(Boolean);
  gruppen.vollstaendig();
  return alle;
}

const holzstuetzeKacheln = (e, aendern) => kacheln('holzstuetze', e, aendern, {
  kapitel: 'Stütze', schluessel: 'stuetze', zeichen: 'vb-holzstuetze', titel: t('Das Holz der Stütze'), platte: true,
});

const schwelleBetonKacheln = (e, aendern) => kacheln('schwellebeton', e, aendern, {
  kapitel: 'Schwelle', schluessel: 'schwelle', zeichen: 'vb-schwelle', titel: t('Das Holz der Schwelle'), platte: false,
});

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  holzstuetze: { kurztext: holzstuetzeKurztext, kacheln: holzstuetzeKacheln },
  schwellebeton: { kurztext: schwelleBetonKurztext, kacheln: schwelleBetonKacheln },
};
