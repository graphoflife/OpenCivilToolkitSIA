/**
 * vb_knotenblech.js -- die Kacheln eines Stabs an einem Knotenblech: der Stab
 * als Winkel oder Flachstahl, die Schrauben, ihre Abstände, Blech und Naht.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/knotenblech.py); die Winkel ebenso.
 */

import { feld, materialwahl, wahlBlock } from './bausteine.js';
import { auswahl } from './dom.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { hilfeVon, schalter, schraubenwahl } from './vb_maske.js';
import { katalog } from './zustand.js';

/** Der Stab: «L 80 x 80 x 8», «2 FL 80 x 10». */
function stabname(k) {
  const name = k.stabform === 'winkel' ? k.winkel : `FL ${k.b_s} x ${k.t_s}`;
  return k.stabzahl === 'zwei' ? `2 ${name}` : name;
}

export const knotenblechKurztext = (e) => stabname(e.knotenblech);

/** Die Kacheln, in der Folge, in der man den Anschluss entwirft. */
export function knotenblechKacheln(e, aendern) {
  const k = e.knotenblech;
  const s = k.schrauben;
  const amBlech = (veraenderer) => aendern((x) => veraenderer(x.knotenblech));
  const anSchrauben = (veraenderer) => amBlech((b) => veraenderer(b.schrauben));
  const setzen = (schluessel) => (w) => amBlech((x) => { x[schluessel] = w; });
  const blech = eingabegruppen('knotenblech', k, amBlech);
  const schrauben = eingabegruppen('schraubenreihe', s, anSchrauben);
  const stahl = (schluessel, text, titel) => materialwahl('verbindung', e, schluessel, {
    text, titel, setzen: (w) => aendern((x) => { x[schluessel] = w; }),
  });
  const amStab = stahl('stahl_stab', t('Baustahl'), t('Der Stahl des Stabs'));
  const imBlech = stahl('stahl_blech', t('Baustahl'), t('Der Stahl des Blechs'));
  const amGurt = stahl('stahl_tragend', t('Stahl an der Naht'), t('Der Stahl des Gurts oder der Stütze, an die das Blech geschweisst ist'));
  const winkel = katalog('verbindung', 'winkel');
  const ungleich = winkel.find((w) => w.name === k.winkel)?.ungleich;
  const alsWinkel = k.stabform === 'winkel';
  const kacheln = [
    gruppenkapitel(blech, 'Stab', {
      zeichen: 'vb-stab', hilfe: hilfeVon('knotenblech', 'stab'), wort: stabname(k), werte: [],
      vor: [
        wahlBlock(t('Form'), schalter('stabformen', k.stabform, setzen('stabform'), t('Was angeschlossen wird'))),
        ...(alsWinkel ? [feld(t('Profil'), auswahl({
          werte: winkel.map((w) => ({ wert: w.name, beschriftung: w.name })), gewaehlt: k.winkel,
          titel: t('Der Winkel, seine Masse nach der Tabelle'), beiAenderung: setzen('winkel'),
        }))] : []),
        ...(alsWinkel && ungleich ? [wahlBlock(t('Schenkel am Blech'), schalter('schenkel', k.schenkel,
          setzen('schenkel'), t('Welcher Schenkel am Blech liegt')))] : []),
        wahlBlock(t('Anzahl'), schalter('stabzahlen', k.stabzahl, setzen('stabzahl'), t('Auf einer oder auf beiden Seiten des Blechs'))),
        amStab.zeile,
      ],
      nach: alsWinkel ? [wahlBlock(t('Systemlinie'), schalter('systemlinien', k.linie, setzen('linie'),
        t('Worauf die Kraft des Stabs liegt')))] : [],
      fehlt: amStab.fehlt,
    }),
    gruppenkapitel(schrauben, 'Schraubenreihe', {
      zeichen: 'vb-schrauben', name: t('Schrauben'), fenster: t('Schrauben'), hilfe: hilfeVon('knotenblech', 'schrauben'),
      wort: `${s.anzahl} × ${s.groesse} ${s.klasse}`, vor: schraubenwahl(s, anSchrauben),
    }),
    gruppenkapitel(schrauben, 'Abstände der Schrauben', {
      zeichen: 'vb-abstaende', name: t('Abstände'), hilfe: hilfeVon('knotenblech', 'abstaende'),
      werte: ['p_1', 'e_1'],
      vor: [wahlBlock(t('Abstände'), schalter('abstaende', s.abstaende,
        (w) => anSchrauben((x) => { x.abstaende = w; }), t('Übliche oder eigene Abstände')))],
    }),
    gruppenkapitel(blech, 'Knotenblech und Naht', {
      zeichen: 'vb-knotenblech', name: t('Blech und Naht'), hilfe: hilfeVon('knotenblech', 'blech'),
      werte: ['t', 'a'], vor: [imBlech.zeile, amGurt.zeile], fehlt: imBlech.fehlt || amGurt.fehlt,
    }),
  ];
  blech.vollstaendig();
  schrauben.vollstaendig();
  return kacheln;
}
