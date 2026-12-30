/**
 * vb_vollgewinde.js -- die Kacheln eines Nebenträgers, der mit schrägen
 * Vollgewindeschrauben am Hauptträger hängt: die beiden Hölzer, die Schrauben
 * und wie sie stehen.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/vollgewinde.py).
 */

import { wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { t } from './sprache.js';
import { druck } from './vb_druck.js';
import { datenblatt, schalter } from './vb_maske.js';

const vollgewindeKurztext = ({ vollgewinde: s }) => {
  const n = s.spalten * s.reihen * (s.stellung === 'gekreuzt' ? 2 : 1);
  return `${n} ⌀${s.groesse}, ${s.b} × ${s.h}, ${s.b_2} × ${s.h_2}`;
};

function vollgewindeKacheln(e, aendern) {
  const { s, setzen, gruppen, hilfe, holz, feuchte } = druck('vollgewinde', e, aendern);
  const neben = holz('holz', t('Das Holz des Nebenträgers'));
  const haupt = holz('holz_2', t('Das Holz des Hauptträgers'));
  const eigene = s.verstaerkung === 'eigene';
  const produkt = s.produkt === 'datenblatt';
  const kacheln = [
    gruppenkapitel(gruppen, 'Nebenträger', {
      zeichen: 'vb-holz', hilfe: hilfe('nebentraeger'), werte: ['b', 'h'], fehlt: neben.fehlt,
      vor: [
        neben.zeile, feuchte(),
        wahlBlock(t('Gegen Querzug'), schalter('verstaerkungen', s.verstaerkung, setzen('verstaerkung'),
          t('Was das Holz gegen Aufreissen quer zur Faser hält'))),
      ],
      nach: [eigene && !produkt ? datenblatt(s, setzen('datenblatt')) : null],
    }),
    gruppenkapitel(gruppen, 'Hauptträger', {
      zeichen: 'vb-haupttraeger', hilfe: hilfe('haupttraeger'), werte: ['b_2', 'h_2'], fehlt: haupt.fehlt,
      vor: [haupt.zeile],
    }),
    gruppenkapitel(gruppen, 'Schräge Schrauben', {
      zeichen: 'vb-vollgewinde', hilfe: hilfe('schrauben'), werte: ['alpha', 'l_1', 'l_2'],
      vor: [
        wahlBlock(t('Durchmesser'), schalter('gewindegroessen', s.groesse, setzen('groesse'),
          t('Der Nenndurchmesser der Schrauben'))),
        wahlBlock(t('Widerstände'), schalter('schraubenprodukte', s.produkt, setzen('produkt'),
          t('Woher kommt, was die Norm nicht sagt'))),
      ],
      nach: [produkt ? datenblatt(s, setzen('datenblatt')) : null],
    }),
    gruppenkapitel(gruppen, 'Anordnung', {
      zeichen: 'vb-abstaende', hilfe: hilfe('anordnung'), werte: ['spalten', 'reihen'],
      vor: [wahlBlock(t('Stellung'), schalter('schraubenstellungen', s.stellung, setzen('stellung'),
        t('Wie die Schrauben zueinander stehen')))],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  vollgewinde: { kurztext: vollgewindeKurztext, kacheln: vollgewindeKacheln },
};
