/**
 * vb_formteil.js -- die Kacheln eines Nebenträgers in einem Balkenschuh: die
 * beiden Hölzer und der Schuh mit seinen Widerständen aus dem Datenblatt.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/balkenschuh.py).
 */

import { wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { t } from './sprache.js';
import { druck } from './vb_druck.js';
import { datenblatt, schalter } from './vb_maske.js';

export const balkenschuhKurztext = ({ balkenschuh: s }) => `${s.b} × ${s.h}, ${s.b_2} × ${s.h_2}`;

export function balkenschuhKacheln(e, aendern) {
  const { s, setzen, gruppen, hilfe, holz, feuchte } = druck('balkenschuh', e, aendern);
  const neben = holz('holz', t('Das Holz des Nebenträgers'));
  const haupt = holz('holz_2', t('Das Holz des Hauptträgers'));
  const kacheln = [
    gruppenkapitel(gruppen, 'Nebenträger', {
      zeichen: 'vb-holz', hilfe: hilfe('nebentraeger'), werte: ['b', 'h'], fehlt: neben.fehlt,
      vor: [
        neben.zeile, feuchte(),
        wahlBlock(t('Gegen Querzug'), schalter('verstaerkungen', s.verstaerkung, setzen('verstaerkung'),
          t('Was das Holz gegen Aufreissen quer zur Faser hält'))),
      ],
    }),
    gruppenkapitel(gruppen, 'Hauptträger', {
      zeichen: 'vb-haupttraeger', hilfe: hilfe('haupttraeger'), werte: ['b_2', 'h_2'], fehlt: haupt.fehlt,
      vor: [haupt.zeile],
    }),
    gruppenkapitel(gruppen, 'Balkenschuh', {
      zeichen: 'vb-balkenschuh', hilfe: hilfe('schuh'), werte: ['h_S', 'R_ab'],
      vor: [wahlBlock(t('Widerstände'), schalter('datenblattwerte', s.wert, setzen('wert'),
        t('Was für ein Wert im Datenblatt steht')))],
      nach: [datenblatt(s, setzen('datenblatt'))],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}
