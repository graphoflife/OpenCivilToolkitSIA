/**
 * vb_stuetzenfuss.js -- die Kacheln eines Stützenfusses: die Stütze, die
 * Fussplatte mit ihrer Naht, Mörtel und Beton, und was die Querkraft hält --
 * die Reibung oder eine Knagge mit ihrem Profil.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/stuetzenfuss.py).
 */

import { karte, materialwahl, wahlBlock } from './bausteine.js';
import { gruppenkapitel, standOhne } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { hilfeVon, profilZeilen, schalter } from './vb_maske.js';

/** Die Stütze und ihre Platte in der Liste links: «HEB 200, 300 × 300 × 25». */
export function stuetzenfussKurztext(e) {
  const s = e.stuetzenfuss;
  return `${s.stuetze}, ${s.h_p} × ${s.b_p} × ${s.t}`;
}

/** Die Kacheln, in der Folge, in der man einen Stützenfuss entwirft. */
export function stuetzenfussKacheln(e, aendern) {
  const amFuss = (veraenderer) => aendern((x) => veraenderer(x.stuetzenfuss));
  const s = e.stuetzenfuss;
  const setzen = (schluessel) => (w) => amFuss((x) => { x[schluessel] = w; });
  const fuss = eingabegruppen('stuetzenfuss', s, amFuss);
  const material = (schluessel, text, titel) => materialwahl('verbindung', e, schluessel, {
    text, titel, setzen: (w) => aendern((x) => { x[schluessel] = w; }),
  });
  const stuetze = material('stahl_stuetze', t('Baustahl'), t('Der Stahl der Stütze'));
  const platte = material('stahl_blech', t('Baustahl'), t('Der Stahl der Fussplatte und der Knagge'));
  const beton = material('beton', t('Beton'), t('Der Beton unter der Stütze'));
  const hilfe = (kapitel) => hilfeVon('stuetzenfuss', kapitel);
  const kacheln = [
    {
      schluessel: 'vb-stuetze', name: t('Stütze'), titel: t('Stütze'), hilfe: null,
      inhalt: () => [karte('', [...profilZeilen(s.stuetze, setzen('stuetze')), stuetze.zeile])],
      stand: () => standOhne({ an: true, text: s.stuetze }, stuetze.fehlt),
    },
    gruppenkapitel(fuss, 'Fussplatte', {
      zeichen: 'vb-fussplatte', hilfe: hilfe('platte'), werte: ['h_p', 'b_p', 't'], fehlt: platte.fehlt,
      vor: [
        platte.zeile,
        wahlBlock(t('Druck in die Platte'), schalter('druckwege', s.druckweg, setzen('druckweg'),
          t('Wie der Druck der Stütze in die Fussplatte geht'))),
      ],
    }),
    gruppenkapitel(fuss, 'Mörtel und Beton', {
      zeichen: 'vb-beton', hilfe: hilfe('beton'), werte: ['t_m', 'H'], fehlt: beton.fehlt, vor: [beton.zeile],
    }),
    gruppenkapitel(fuss, 'Querkraft am Fuss', {
      zeichen: 'vb-schub', hilfe: hilfe('schub'), wort: s.schub === 'knagge' ? s.knagge : t('Reibung'), werte: ['mu', 'l_K'],
      vor: [
        wahlBlock(t('Richtung von V'), schalter('querrichtungen', s.richtung, setzen('richtung'),
          t('In welcher Richtung die Querkraft wirkt'))),
        wahlBlock(t('Was V hält'), schalter('schubwege', s.schub, setzen('schub'),
          t('Wie die Querkraft in den Beton kommt'))),
        ...(s.schub === 'knagge' ? profilZeilen(s.knagge, setzen('knagge')) : []),
      ],
    }),
  ];
  fuss.vollstaendig();
  return kacheln;
}
