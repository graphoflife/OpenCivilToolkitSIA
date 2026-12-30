/**
 * vb_druck.js -- die Kacheln, wo Holz auf Holz drückt: eine Stütze auf ihrer
 * Schwelle, ein Träger auf seinem Auflager, eine Strebe in ihrem Versatz. Je
 * das Holz, das drückt, und das darunter; dazu, wie der Querdruck gerechnet
 * wird, am Träger die Ausklinkung und am Gurt der Einschnitt.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/druck.py).
 */

import { materialwahl, wahlBlock, wahlSchalter } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { datenblatt, hilfeVon, schalter } from './vb_maske.js';
import { katalog } from './zustand.js';

/** Was alle teilen, auch schräge Schrauben zwischen zwei Hölzern: ihre Gruppen, das Setzen eines Felds, die Hölzer und die Wahlen des Querdrucks. */
export function druck(art, e, aendern) {
  const s = e[art];
  const amTeil = (veraenderer) => aendern((x) => veraenderer(x[art]));
  const setzen = (schluessel) => (w) => amTeil((x) => { x[schluessel] = w; });
  const holz = (schluessel, titel) => materialwahl('verbindung', e, schluessel, {
    text: t('Holz'), titel, setzen: (w) => aendern((x) => { x[schluessel] = w; }),
  });
  return {
    s, setzen, holz, gruppen: eingabegruppen(art, s, amTeil), hilfe: (kapitel) => hilfeVon(art, kapitel),
    feuchte: () => wahlBlock(t('Feuchteklasse'), wahlSchalter({
      werte: katalog('querschnittsanalyse', 'feuchteklassen'), gewaehlt: s.feuchteklasse,
      setzen: setzen('feuchteklasse'), titel: t('Wie feucht das Holz im Bauwerk im Mittel ist'),
    })),
    querdruck: () => [
      wahlBlock(t('Querdruck'), schalter('querdruckverfahren', s.verfahren, setzen('verfahren'),
        t('Womit der Druck quer zur Faser gerechnet wird'))),
      wahlBlock(t('Eindrückung'), schalter('eindrueckungen', s.eindrueckung, setzen('eindrueckung'),
        t('Ob sich das Holz stärker eindrücken darf'))),
    ],
  };
}

const schwelleKurztext = ({ schwelle: s }) => `${s.b} × ${s.h}, ${s.b_2} × ${s.h_2}`;

/** Die Kacheln einer Stütze auf ihrer Schwelle. */
function schwelleKacheln(e, aendern) {
  const { gruppen, hilfe, holz, feuchte, querdruck } = druck('schwelle', e, aendern);
  const stuetze = holz('holz', t('Das Holz der Stütze'));
  const schwelle = holz('holz_2', t('Das Holz der Schwelle'));
  const kacheln = [
    gruppenkapitel(gruppen, 'Stütze', {
      zeichen: 'vb-holzstuetze', hilfe: hilfe('stuetze'), werte: ['b', 'h'], fehlt: stuetze.fehlt,
      vor: [stuetze.zeile, feuchte()],
    }),
    gruppenkapitel(gruppen, 'Schwelle', {
      zeichen: 'vb-schwelle', hilfe: hilfe('schwelle'), werte: ['b_2', 'h_2'], fehlt: schwelle.fehlt,
      vor: [schwelle.zeile, ...querdruck()],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}

const holzauflagerKurztext = ({ holzauflager: s }) => `${s.b} × ${s.h}, l = ${s.l}`;

/** Die Kacheln eines Trägers auf seinem Auflager. */
function holzauflagerKacheln(e, aendern) {
  const { s, setzen, gruppen, hilfe, holz, feuchte, querdruck } = druck('holzauflager', e, aendern);
  const traeger = holz('holz', t('Das Holz des Trägers'));
  const unterlage = holz('holz_2', t('Das Holz unter dem Träger'));
  const kacheln = [
    gruppenkapitel(gruppen, 'Träger', {
      zeichen: 'vb-holz', hilfe: hilfe('traeger'), werte: ['b', 'h'], fehlt: traeger.fehlt,
      vor: [traeger.zeile, feuchte()],
    }),
    gruppenkapitel(gruppen, 'Auflager', {
      zeichen: 'vb-auflager', hilfe: hilfe('auflager'), werte: ['l', 'ue'], fehlt: unterlage.fehlt,
      vor: [
        wahlBlock(t('Unterlage'), schalter('unterlagen', s.unterlage, setzen('unterlage'),
          t('Worauf der Träger liegt'))),
        unterlage.zeile,
        ...querdruck(),
      ],
    }),
    gruppenkapitel(gruppen, 'Ausklinkung', {
      zeichen: 'vb-ausklinkung', hilfe: hilfe('ausklinkung'), werte: ['dh'],
      wort: s.ausklinkung === 'keine' ? t('keine', {}, 'ausklinkung') : '',
      vor: [
        wahlBlock(t('Ausklinkung'), schalter('kerblagen', s.ausklinkung, setzen('ausklinkung'),
          t('Ob und wo der Träger am Auflager ausgeklinkt ist'))),
        s.ausklinkung === 'unten' ? wahlBlock(t('Gegen Querzug'), schalter('verstaerkungen', s.verstaerkung,
          setzen('verstaerkung'), t('Was das Holz gegen Aufreissen quer zur Faser hält'))) : null,
      ],
      nach: [s.ausklinkung === 'unten' && s.verstaerkung === 'eigene' ? datenblatt(s, setzen('datenblatt')) : null],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}

const versatzKurztext = ({ versatz: s }) => `${s.b} × ${s.d}, ${s.b_2} × ${s.h}, ${s.beta}°`;

/** Die Kacheln einer Strebe in ihrem Versatz. */
function versatzKacheln(e, aendern) {
  const { s, setzen, gruppen, hilfe, holz, feuchte } = druck('versatz', e, aendern);
  const strebe = holz('holz', t('Das Holz der Strebe'));
  const gurt = holz('holz_2', t('Das Holz des Gurts'));
  const kacheln = [
    gruppenkapitel(gruppen, 'Strebe', {
      zeichen: 'vb-strebe', hilfe: hilfe('strebe'), werte: ['b', 'd', 'beta'], fehlt: strebe.fehlt,
      vor: [strebe.zeile, feuchte()],
    }),
    gruppenkapitel(gruppen, 'Gurt', {
      zeichen: 'vb-gurt', hilfe: hilfe('gurt'), werte: ['b_2', 'h', 'a_v'], fehlt: gurt.fehlt,
      vor: [gurt.zeile],
    }),
    gruppenkapitel(gruppen, 'Einschnitt', {
      zeichen: 'vb-einschnitt', hilfe: hilfe('einschnitt'), werte: ['t_v', 't_1', 't_2'],
      vor: [wahlBlock(t('Einschnitt'), schalter('versatzformen', s.versatz, setzen('versatz'),
        t('Wie oft der Gurt eingeschnitten ist')))],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  schwelle: { kurztext: schwelleKurztext, kacheln: schwelleKacheln },
  holzauflager: { kurztext: holzauflagerKurztext, kacheln: holzauflagerKacheln },
  versatz: { kurztext: versatzKurztext, kacheln: versatzKacheln },
};
