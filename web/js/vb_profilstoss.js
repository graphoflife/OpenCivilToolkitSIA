/**
 * vb_profilstoss.js -- die Kacheln eines Stosses mit Laschen, an einem Träger
 * oder einer Stütze: das Profil, der Weg des Drucks, die Schrauben und ihre Abstände, die Laschen am Flansch und am Steg.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/profilstoss.py und stuetzenstoss.py).
 */

import { karte, materialwahl, wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { hilfeVon, schalter, schraubenwahl, stuetzenkachel, traegerkachel } from './vb_maske.js';

const traegerstossKurztext = (e) => e.traeger;

/** Die Kacheln, in der Folge, in der man einen Stoss entwirft; `vorne` ist, was nur diese Art hat. */
function stosskacheln(art, e, aendern, vorne) {
  const s = e[art];
  const amStoss = (veraenderer) => aendern((x) => veraenderer(x[art]));
  const setzen = (schluessel) => (w) => amStoss((x) => { x[schluessel] = w; });
  const gruppen = eingabegruppen(art, s, amStoss);
  const stahl = materialwahl('verbindung', e, 'stahl_blech', {
    text: t('Baustahl'), titel: t('Der Stahl der Laschen'), setzen: (w) => aendern((x) => { x.stahl_blech = w; }),
  });
  const hilfe = (kapitel) => hilfeVon(art, kapitel);
  const kacheln = [
    ...vorne,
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

const traegerstossKacheln = (e, aendern) => stosskacheln('traegerstoss', e, aendern,
  [traegerkachel('traegerstoss', e, aendern)]);

const stuetzenstossKurztext = (e) => e.stuetzenstoss.stuetze;

function stuetzenstossKacheln(e, aendern) {
  const s = e.stuetzenstoss;
  const setzen = (w) => aendern((x) => { x.stuetzenstoss.druckweg = w; });
  return stosskacheln('stuetzenstoss', e, aendern, [
    stuetzenkachel('stuetzenstoss', e, aendern, hilfeVon('stuetzenstoss', 'stuetze')),
    {
      schluessel: 'vb-stossdruck', name: t('Druck'), titel: t('Druck in der Fuge'), hilfe: hilfeVon('stuetzenstoss', 'druck'),
      inhalt: () => [karte('', [wahlBlock(t('Druck'), schalter('stossdruckwege', s.druckweg, setzen,
        t('Wie der Druck von einem Stück ins andere geht')))])],
      stand: () => ({ an: true, text: s.druckweg === 'kontakt' ? t('Kontakt') : t('Laschen') }),
    },
  ]);
}

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  traegerstoss: { kurztext: traegerstossKurztext, kacheln: traegerstossKacheln },
  stuetzenstoss: { kurztext: stuetzenstossKurztext, kacheln: stuetzenstossKacheln },
};
