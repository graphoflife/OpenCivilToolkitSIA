/**
 * vb_rohr.js -- die Kacheln eines geschlitzten Rohrs an einem Knotenblech: das
 * Rohr aus der Tabelle, Schlitz und Nähte, Blech und Naht am Gurt.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/rohr.py); die Reihen der Rohre ebenso.
 */

import { materialwahl, wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { hilfeVon, profilkachel, schalter } from './vb_maske.js';

const rohranschlussKurztext = (e) => e.rohranschluss.rohr;

/** Die Kacheln, in der Folge, in der man den Anschluss entwirft. */
function rohranschlussKacheln(e, aendern) {
  const r = e.rohranschluss;
  const amTeil = (veraenderer) => aendern((x) => veraenderer(x.rohranschluss));
  const setzen = (schluessel) => (w) => amTeil((x) => { x[schluessel] = w; });
  const felder = eingabegruppen('rohranschluss', r, amTeil);
  const stahl = (schluessel, text, titel) => materialwahl('verbindung', e, schluessel, {
    text, titel, setzen: (w) => aendern((x) => { x[schluessel] = w; }),
  });
  const imBlech = stahl('stahl_blech', t('Baustahl'), t('Der Stahl des Blechs'));
  const amGurt = stahl('stahl_tragend', t('Stahl an der Naht'),
    t('Der Stahl des Gurts oder der Stütze, an die das Blech geschweisst ist'));
  // «RRW 120 x 80 x 5»: nur dann ist nicht gleich, welche Seite in der Ebene des Blechs liegt.
  const [h, b, ...rest] = r.rohr.match(/[\d.]+/g);
  const kacheln = [
    profilkachel({ schluessel: 'vb-rohr', name: t('Rohr'), titel: t('Rohr'), hilfe: hilfeVon('rohranschluss', 'rohr') },
      r.rohr, setzen('rohr'), { stahl: 'stahl_stab', titel: t('Der Stahl des Rohrs') }, e, aendern, 'rohrreihen',
      rest.length && h !== b ? [wahlBlock(t('Seite am Blech'), schalter('rohrseiten', r.seite, setzen('seite'),
        t('Welche Seite des Rohrs in der Ebene des Blechs liegt')))] : []),
    gruppenkapitel(felder, 'Schlitz und Nähte', {
      zeichen: 'vb-rohrschlitz', hilfe: hilfeVon('rohranschluss', 'schlitz'), werte: ['l_S', 'a_R'],
    }),
    gruppenkapitel(felder, 'Knotenblech und Naht', {
      zeichen: 'vb-knotenblech', name: t('Blech und Naht'), hilfe: hilfeVon('rohranschluss', 'blech'),
      werte: ['t', 'a'], vor: [imBlech.zeile, amGurt.zeile], fehlt: imBlech.fehlt || amGurt.fehlt,
    }),
  ];
  felder.vollstaendig();
  return kacheln;
}

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  rohranschluss: { kurztext: rohranschlussKurztext, kacheln: rohranschlussKacheln },
};
