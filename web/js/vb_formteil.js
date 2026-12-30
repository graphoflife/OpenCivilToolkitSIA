/**
 * vb_formteil.js -- die Kacheln zweier Hölzer, die ein Blechformteil verbindet:
 * ein Balkenschuh oder Winkel. Je die beiden Hölzer und das Teil mit seinen
 * Widerständen aus dem Datenblatt.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/balkenschuh.py und winkelverbinder.py).
 */

import { wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { t } from './sprache.js';
import { druck } from './vb_druck.js';
import { datenblatt, schalter } from './vb_maske.js';

const kurztext = (art) => ({ [art]: s }) => `${s.b} × ${s.h}, ${s.b_2} × ${s.h_2}`;

/**
 * Drei Kacheln: das erste Holz, das zweite, das Teil. Je seine Gruppe, der
 * Schlüssel seiner Hilfe und sein Zeichen; `wahlen` gibt, was über den
 * Widerständen noch zu wählen ist.
 */
function kacheln(art, e, aendern, { erstes, zweites, teil, wahlen = () => [] }) {
  const { s, setzen, gruppen, hilfe, holz, feuchte } = druck(art, e, aendern);
  const oben = holz('holz', erstes.titel);
  const unten = holz('holz_2', zweites.titel);
  const liste = [
    gruppenkapitel(gruppen, erstes.gruppe, {
      zeichen: 'vb-holz', hilfe: hilfe(erstes.hilfe), werte: ['b', 'h'], fehlt: oben.fehlt,
      vor: [
        oben.zeile, feuchte(),
        wahlBlock(t('Gegen Querzug'), schalter('verstaerkungen', s.verstaerkung, setzen('verstaerkung'),
          t('Was das Holz gegen Aufreissen quer zur Faser hält'))),
      ],
    }),
    gruppenkapitel(gruppen, zweites.gruppe, {
      zeichen: zweites.zeichen, hilfe: hilfe(zweites.hilfe), werte: ['b_2', 'h_2'], fehlt: unten.fehlt,
      vor: [unten.zeile],
    }),
    gruppenkapitel(gruppen, teil.gruppe, {
      zeichen: teil.zeichen, name: teil.name, hilfe: hilfe(teil.hilfe), werte: teil.werte,
      vor: [...wahlen(s, setzen), wahlBlock(t('Widerstände'), schalter('datenblattwerte', s.wert, setzen('wert'),
        t('Was für ein Wert im Datenblatt steht')))],
      nach: [datenblatt(s, setzen('datenblatt'))],
    }),
  ];
  gruppen.vollstaendig();
  return liste;
}

const balkenschuhKurztext = kurztext('balkenschuh');

const balkenschuhKacheln = (e, aendern) => kacheln('balkenschuh', e, aendern, {
  erstes: { gruppe: 'Nebenträger', hilfe: 'nebentraeger', titel: t('Das Holz des Nebenträgers') },
  zweites: {
    gruppe: 'Hauptträger', hilfe: 'haupttraeger', titel: t('Das Holz des Hauptträgers'), zeichen: 'vb-haupttraeger',
  },
  teil: { gruppe: 'Balkenschuh', hilfe: 'schuh', zeichen: 'vb-balkenschuh', werte: ['h_S', 'R_ab'] },
});

const winkelverbinderKurztext = kurztext('winkelverbinder');

const winkelverbinderKacheln = (e, aendern) => kacheln('winkelverbinder', e, aendern, {
  erstes: { gruppe: 'Oberes Holz', hilfe: 'oben', titel: t('Das Holz, das oben liegt') },
  zweites: { gruppe: 'Unteres Holz', hilfe: 'unten', titel: t('Das Holz darunter'), zeichen: 'vb-schwelle' },
  teil: {
    gruppe: 'Winkelverbinder', name: t('Winkel­verbinder'), hilfe: 'winkel', zeichen: 'vb-winkelverbinder',
    werte: ['R_auf', 'R_H'],
  },
  wahlen: (s, setzen) => [wahlBlock(t('Anzahl'), schalter('verbinderzahlen', s.anzahl, setzen('anzahl'),
    t('Wie viele Winkel das obere Holz halten')))],
});

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  balkenschuh: { kurztext: balkenschuhKurztext, kacheln: balkenschuhKacheln },
  winkelverbinder: { kurztext: winkelverbinderKurztext, kacheln: winkelverbinderKacheln },
};
