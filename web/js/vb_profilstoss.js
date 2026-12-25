/**
 * vb_profilstoss.js -- die Kacheln eines Stosses mit Laschen: das Profil, die
 * Schrauben und ihre Abstände, die Laschen am Flansch und am Steg.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/profilstoss.py).
 */

import { materialwahl, wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { hilfeVon, profilkachel, schalter, schraubenwahl } from './vb_maske.js';

export const traegerstossKurztext = (e) => e.traeger;

/** Die Kacheln, in der Folge, in der man einen Stoss entwirft. */
export function traegerstossKacheln(e, aendern) {
  const s = e.traegerstoss;
  const amStoss = (veraenderer) => aendern((x) => veraenderer(x.traegerstoss));
  const setzen = (schluessel) => (w) => amStoss((x) => { x[schluessel] = w; });
  const gruppen = eingabegruppen('traegerstoss', s, amStoss);
  const stahl = materialwahl('verbindung', e, 'stahl_blech', {
    text: t('Baustahl'), titel: t('Der Stahl der Laschen'), setzen: (w) => aendern((x) => { x.stahl_blech = w; }),
  });
  const hilfe = (kapitel) => hilfeVon('traegerstoss', kapitel);
  const kacheln = [
    profilkachel('traegerstoss', e, aendern),
    gruppenkapitel(gruppen, 'Schrauben im Stoss', {
      zeichen: 'vb-schrauben', name: t('Schrauben'), fenster: t('Schrauben'), hilfe: hilfe('schrauben'),
      wort: `${s.groesse} ${s.klasse}`, werte: [], vor: schraubenwahl(s, amStoss),
    }),
    gruppenkapitel(gruppen, 'Abstände der Schrauben', {
      zeichen: 'vb-abstaende', name: t('Abstände'), hilfe: hilfe('abstaende'), werte: ['w', 'p_1'],
      vor: [wahlBlock(t('Abstände'), schalter('abstaende', s.abstaende, setzen('abstaende'),
        t('Übliche oder eigene Abstände')))],
    }),
    gruppenkapitel(gruppen, 'Laschen am Flansch', {
      zeichen: 'vb-laschenflansch', name: t('Laschen am Flansch'), hilfe: hilfe('am_flansch'), werte: ['b_L', 't_L'],
      vor: [stahl.zeile, wahlBlock(t('Wo'), schalter('flanschlaschen', s.laschen, setzen('laschen'),
        t('Ob auch innen am Flansch Laschen liegen')))],
      fehlt: stahl.fehlt,
    }),
    gruppenkapitel(gruppen, 'Laschen am Steg', {
      zeichen: 'vb-laschensteg', hilfe: hilfe('am_steg'), werte: ['t_S'],
      nach: [wahlBlock(t('Moment'), schalter('momentwege', s.momentweg, setzen('momentweg'),
        t('Was das Moment über den Stoss trägt')))],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}
