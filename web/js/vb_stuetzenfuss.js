/**
 * vb_stuetzenfuss.js -- die Kacheln von Stahl auf Beton: ein Träger auf seiner
 * Lagerplatte, eine Ankerplatte mit Kopfbolzen und ein Stützenfuss, gelenkig oder
 * eingespannt: die Stütze, die Fussplatte mit ihrer Naht, am eingespannten die Anker,
 * Mörtel und Beton, und was die Querkraft hält -- die Reibung oder eine Knagge mit
 * ihrem Profil.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/stuetzenfuss.py, einspannung.py, stahlauflager.py und ankerplatte.py).
 */

import { materialwahl, wahlBlock } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { datenblatt, hilfeVon, profilZeilen, schalter, stuetzenkachel, traegerkachel } from './vb_maske.js';

const kurztext = (s) => `${s.stuetze}, ${s.h_p} × ${s.b_p} × ${s.t}`;

/** Die Stütze und ihre Platte in der Liste links: «HEB 200, 300 × 300 × 25». */
const stuetzenfussKurztext = (e) => kurztext(e.stuetzenfuss);
const einspannungKurztext = (e) => kurztext(e.einspannung);

/** Was beide teilen: ihre Gruppen, das Setzen eines Felds, die Materialien und die gleichen Kacheln. */
function amFuss(art, e, aendern) {
  const s = e[art];
  const amTeil = (veraenderer) => aendern((x) => veraenderer(x[art]));
  const setzen = (schluessel) => (w) => amTeil((x) => { x[schluessel] = w; });
  const gruppen = eingabegruppen(art, s, amTeil);
  const hilfe = (kapitel) => hilfeVon(art, kapitel);
  const material = (schluessel, text, titel) => materialwahl('verbindung', e, schluessel, {
    text, titel, setzen: (w) => aendern((x) => { x[schluessel] = w; }),
  });
  const platte = material('stahl_blech', t('Baustahl'), t('Der Stahl der Fussplatte und der Knagge'));
  const beton = material('beton', t('Beton'), t('Der Beton unter der Stütze'));
  return {
    s, setzen, gruppen, hilfe, material,
    stuetze: () => stuetzenkachel(art, e, aendern),
    platte: (...wahlen) => gruppenkapitel(gruppen, 'Fussplatte', {
      zeichen: 'vb-fussplatte', hilfe: hilfe('platte'), werte: ['h_p', 'b_p', 't'], fehlt: platte.fehlt,
      vor: [platte.zeile, ...wahlen],
    }),
    beton: () => gruppenkapitel(gruppen, 'Mörtel und Beton', {
      zeichen: 'vb-beton', hilfe: hilfe('beton'), werte: ['t_m', 'H'], fehlt: beton.fehlt, vor: [beton.zeile],
    }),
    schub: (...wahlen) => gruppenkapitel(gruppen, 'Querkraft am Fuss', {
      zeichen: 'vb-schub', hilfe: hilfe('schub'), wort: s.schub === 'knagge' ? s.knagge : t('Reibung'), werte: ['mu', 'l_K'],
      vor: [
        ...wahlen,
        wahlBlock(t('Was V hält'), schalter('schubwege', s.schub, setzen('schub'),
          t('Wie die Querkraft in den Beton kommt'))),
        ...(s.schub === 'knagge' ? profilZeilen(s.knagge, setzen('knagge')) : []),
      ],
    }),
  };
}

/** Die Kacheln, in der Folge, in der man einen Stützenfuss entwirft. */
function stuetzenfussKacheln(e, aendern) {
  const { s, setzen, gruppen, stuetze, platte, beton, schub } = amFuss('stuetzenfuss', e, aendern);
  const kacheln = [
    stuetze(),
    platte(wahlBlock(t('Druck in die Platte'), schalter('druckwege', s.druckweg, setzen('druckweg'),
      t('Wie der Druck der Stütze in die Fussplatte geht')))),
    beton(),
    schub(wahlBlock(t('Richtung von V'), schalter('querrichtungen', s.richtung, setzen('richtung'),
      t('In welcher Richtung die Querkraft wirkt')))),
  ];
  gruppen.vollstaendig();
  return kacheln;
}

/** Dieselben am eingespannten Fuss, dazu die Anker. */
function einspannungKacheln(e, aendern) {
  const { s, setzen, gruppen, hilfe, material, stuetze, platte, beton, schub } = amFuss('einspannung', e, aendern);
  const stab = s.verankerung === 'stoss'
    ? material('betonstahl', t('Betonstahl'), t('Der Betonstahl der Anker')) : null;
  const kacheln = [
    stuetze(),
    platte(),
    gruppenkapitel(gruppen, 'Anker', {
      zeichen: 'vb-anker', hilfe: hilfe('anker'), wort: s.groesse, werte: ['n_A', 'l_v', 'N_A'], fehlt: stab?.fehlt,
      vor: [
        wahlBlock(t('Im Beton'), schalter('verankerungen', s.verankerung, setzen('verankerung'),
          t('Wie die Anker ihren Zug an den Beton abgeben'))),
        stab?.zeile,
        wahlBlock(t('Gewinde'), schalter('groessen', s.groesse, setzen('groesse'), t('Das Gewinde der Anker'))),
        s.verankerung === 'kopf' ? wahlBlock(t('Festigkeitsklasse'), schalter('klassen', s.klasse, setzen('klasse'),
          t('Die Festigkeitsklasse der Anker'))) : null,
      ],
      nach: [s.verankerung === 'produkt' ? datenblatt(s, setzen('datenblatt')) : null],
    }),
    beton(),
    schub(),
  ];
  gruppen.vollstaendig();
  return kacheln;
}

/** Der Träger und seine Lagerplatte in der Liste links: «IPE 300, 150 × 200 × 20». */
const stahlauflagerKurztext = ({ traeger, stahlauflager: s }) => `${traeger}, ${s.l_p} × ${s.b_p} × ${s.t}`;

/** Ein Träger auf Beton: das Profil, seine Lagerplatte, Mörtel und Beton. */
function stahlauflagerKacheln(e, aendern) {
  const art = 'stahlauflager';
  const gruppen = eingabegruppen(art, e[art], (veraenderer) => aendern((x) => veraenderer(x[art])));
  const material = (schluessel, text, titel) => materialwahl('verbindung', e, schluessel, {
    text, titel, setzen: (w) => aendern((x) => { x[schluessel] = w; }),
  });
  const platte = material('stahl_blech', t('Baustahl'), t('Der Stahl der Lagerplatte'));
  const beton = material('beton', t('Beton'), t('Der Beton unter der Lagerplatte'));
  const kacheln = [
    traegerkachel(art, e, aendern),
    gruppenkapitel(gruppen, 'Lagerplatte', {
      zeichen: 'vb-lagerplatte', hilfe: hilfeVon(art, 'platte'), werte: ['l_p', 'b_p', 't'], fehlt: platte.fehlt,
      vor: [platte.zeile],
    }),
    gruppenkapitel(gruppen, 'Mörtel und Beton', {
      zeichen: 'vb-beton', hilfe: hilfeVon(art, 'beton'), werte: ['t_m', 'a_R', 'd'], fehlt: beton.fehlt, vor: [beton.zeile],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}

/** Die Platte und ihre Bolzen in der Liste links: «260 × 200 × 20, 4 ⌀22». */
const ankerplatteKurztext = ({ ankerplatte: s }) => `${s.h_P} × ${s.b_P} × ${s.t_P}, ${2 * s.n} ⌀${s.d_B}`;

/** Ein Blech an einer Ankerplatte: Blech und Naht, die Platte, ihre Bolzen, der Beton. */
function ankerplatteKacheln(e, aendern) {
  const art = 'ankerplatte';
  const s = e[art];
  const amTeil = (veraenderer) => aendern((x) => veraenderer(x[art]));
  const gruppen = eingabegruppen(art, s, amTeil);
  const material = (schluessel, text, titel) => materialwahl('verbindung', e, schluessel, {
    text, titel, setzen: (w) => aendern((x) => { x[schluessel] = w; }),
  });
  const blech = material('stahl_blech', t('Baustahl'), t('Der Stahl des Blechs und der Ankerplatte'));
  const beton = material('beton', t('Beton'), t('Der Beton um die Bolzen'));
  const kacheln = [
    gruppenkapitel(gruppen, 'Blech und Naht', {
      zeichen: 'vb-knotenblech', hilfe: hilfeVon(art, 'blech'), werte: ['h_B', 't_B', 'e'], fehlt: blech.fehlt,
      vor: [blech.zeile],
    }),
    gruppenkapitel(gruppen, 'Ankerplatte', {
      zeichen: 'vb-ankerplatte', hilfe: hilfeVon(art, 'platte'), werte: ['h_P', 'b_P', 't_P'],
    }),
    gruppenkapitel(gruppen, 'Kopfbolzen', {
      zeichen: 'vb-anker-kopf', hilfe: hilfeVon(art, 'bolzen'), werte: ['n', 'd_B', 'h_D'],
    }),
    gruppenkapitel(gruppen, 'Beton um die Platte', {
      zeichen: 'vb-beton', hilfe: hilfeVon(art, 'beton'), werte: ['c_u', 'c_s', 'd_W'], fehlt: beton.fehlt,
      vor: [beton.zeile, wahlBlock(t('Zustand des Betons'), schalter('betonzustaende', s.zustand,
        (w) => amTeil((x) => { x.zustand = w; }), t('Ob ein Riss durch die Bolzen gehen kann')))],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  stuetzenfuss: { kurztext: stuetzenfussKurztext, kacheln: stuetzenfussKacheln },
  einspannung: { kurztext: einspannungKurztext, kacheln: einspannungKacheln },
  ankerplatte: { kurztext: ankerplatteKurztext, kacheln: ankerplatteKacheln },
  stahlauflager: { kurztext: stahlauflagerKurztext, kacheln: stahlauflagerKacheln },
};
