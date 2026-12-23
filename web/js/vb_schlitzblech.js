/**
 * vb_schlitzblech.js -- die Kacheln eines Holzes an Schlitzblechen: das Holz
 * mit Feuchteklasse, Lage und Verstärkung, die Stabdübel, ihre Abstände, die
 * Bleche mit ihrer Teilung.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/schlitzblech.py).
 */

import { feld, materialwahl, wahlBlock, wahlSchalter } from './bausteine.js';
import { el } from './dom.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { hilfeVon, schalter } from './vb_maske.js';
import { katalog } from './zustand.js';

/** Das Holz und seine Stabdübel in der Liste links: «160 × 240, 12 × ⌀12». */
export function schlitzblechKurztext(e) {
  const s = e.schlitzblech;
  return `${s.b} × ${s.h}, ${s.stabduebel.reihen * s.stabduebel.spalten} × ⌀${s.stabduebel.groesse}`;
}

/** Woher der Widerstand der Verstärkung kommt: freier Text, er steht in der Herleitung. */
const datenblatt = (s, setzen) => feld(t('Quelle'), el('input', {
  type: 'text', value: s.datenblatt, title: t('Produkt und Datenblatt, aus denen der Widerstand kommt'),
  on: { change: (ereignis) => setzen(ereignis.target.value) },
}), '');

/** Die Kacheln, in der Folge, in der man ein Schlitzblech entwirft. */
export function schlitzblechKacheln(e, aendern) {
  const amAnschluss = (veraenderer) => aendern((x) => veraenderer(x.schlitzblech));
  const anDuebeln = (veraenderer) => amAnschluss((x) => veraenderer(x.stabduebel));
  const s = e.schlitzblech;
  const d = s.stabduebel;
  const anschluss = eingabegruppen('schlitzblech', s, amAnschluss);
  const duebel = eingabegruppen('stabduebelbild', d, anDuebeln);
  const setzen = (schluessel) => (w) => amAnschluss((x) => { x[schluessel] = w; });
  const amDuebel = (schluessel) => (w) => anDuebeln((x) => { x[schluessel] = w; });
  const holz = materialwahl('verbindung', e, 'holz', {
    text: t('Holz'), titel: t('Das Holz, das angeschlossen wird'), setzen: (w) => aendern((x) => { x.holz = w; }),
  });
  const stahl = materialwahl('verbindung', e, 'stahl_blech', {
    text: t('Baustahl'), titel: t('Der Stahl der Bleche'), setzen: (w) => aendern((x) => { x.stahl_blech = w; }),
  });
  const hilfe = (kapitel) => hilfeVon('schlitzblech', kapitel);
  const kacheln = [
    gruppenkapitel(anschluss, 'Holz', {
      zeichen: 'vb-holz', hilfe: hilfe('holz'), werte: ['b', 'h'], fehlt: holz.fehlt,
      vor: [
        holz.zeile,
        wahlBlock(t('Feuchteklasse'), wahlSchalter({
          werte: katalog('querschnittsanalyse', 'feuchteklassen'), gewaehlt: s.feuchteklasse,
          setzen: setzen('feuchteklasse'), titel: t('Wie feucht das Holz im Bauwerk im Mittel ist'),
        })),
        wahlBlock(t('Lage der Stabdübel'), schalter('duebellagen', s.lage, setzen('lage'),
          t('Wie hoch die Stabdübel im Holz sitzen'))),
        wahlBlock(t('Gegen Querzug'), schalter('verstaerkungen', s.verstaerkung, setzen('verstaerkung'),
          t('Was das Holz gegen Aufreissen quer zur Faser hält'))),
      ],
      nach: [s.verstaerkung === 'eigene' ? datenblatt(s, setzen('datenblatt')) : null],
    }),
    gruppenkapitel(duebel, 'Stabdübel', {
      zeichen: 'vb-stabduebel', hilfe: hilfe('stabduebel'), wort: `${d.reihen} × ${d.spalten} ⌀${d.groesse}`,
      vor: [wahlBlock(t('Durchmesser'), schalter('stabduebel', d.groesse, amDuebel('groesse'),
        t('Der Durchmesser der Stabdübel')))],
    }),
    gruppenkapitel(duebel, 'Abstände der Stabdübel', {
      zeichen: 'vb-abstaende', name: t('Abstände'), hilfe: hilfe('abstaende'), werte: ['a_1', 'a_2'],
      vor: [wahlBlock(t('Abstände'), schalter('holzabstaende', d.abstaende, amDuebel('abstaende'),
        t('Übliche oder eigene Abstände')))],
    }),
    gruppenkapitel(anschluss, 'Schlitzbleche', {
      zeichen: 'vb-schlitzbleche', hilfe: hilfe('bleche'), wort: `${s.bleche} ×`, werte: ['t'], fehlt: stahl.fehlt,
      vor: [
        stahl.zeile,
        wahlBlock(t('Anzahl Bleche'), schalter('blechzahlen', s.bleche, setzen('bleche'),
          t('Wie viele Bleche im Holz stecken'))),
        s.bleche === '1' ? null : wahlBlock(t('Teilung'), schalter('teilungen', s.teilung, setzen('teilung'),
          t('Wo die Schlitze in der Breite liegen'))),
      ],
    }),
  ];
  anschluss.vollstaendig();
  duebel.vollstaendig();
  return kacheln;
}
