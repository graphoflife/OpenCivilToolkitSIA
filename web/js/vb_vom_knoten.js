/**
 * vb_vom_knoten.js -- die Kachel «Aus dem Stahlknoten» eines Stützenfusses.
 *
 * Sitzen gleich über der Fussplatte Streben oder Träger, fasst ein Stahlknoten
 * sie zusammen. Was unter ihm in der Stütze bleibt, nimmt der Fuss je Kombination
 * als eine der seinen (opencivil/projekt/aufbau/vom_knoten.py).
 */

import { bauteilliste, feld, karte, wahlBlock } from './bausteine.js';
import { el, zahlfeld } from './dom.js';
import { t } from './sprache.js';
import { befundVon, ergebnis, standVon } from './vb_aus_system.js';
import { hilfeVon } from './vb_maske.js';
import { eintragAendern, feldangabe, istSandbox, zustand } from './zustand.js';

/** Die Stahlknoten des Projekts. */
const zurWahl = () => (zustand.projekt.verbindungen || []).filter((v) => v.art === 'stahlknoten');

const befund = (e) => befundVon(e, 'vom_knoten', e[e.art].vom_knoten);

function inhalt(e) {
  const wahl = e[e.art].vom_knoten;
  const setzen = (schluessel) => (w) => eintragAendern(e.kennung, (x) => { x[x.art].vom_knoten[schluessel] = w; });
  const angabe = feldangabe('vomknoten', 'z');
  return [
    el('p.qa-erlaeuterung', {
      text: t('Sitzen gleich über der Fussplatte Streben oder Träger? Ein Stahlknoten fasst sie zusammen, und was unter ihm in der Stütze bleibt, geht in diesen Fuss: je Kombination des Knotens eine hier.'),
    }),
    karte('', [
      wahlBlock(t('Stahlknoten'), bauteilliste({
        alle: zurWahl(), gewaehlt: wahl.knoten, inSandbox: istSandbox(e.kennung), setzen: setzen('knoten'),
        titel: t('Der Stahlknoten, dessen Stütze in diesem Fuss steht – leer: keiner'),
      })),
      ...(wahl.knoten ? [feld(t('Höhe z'), zahlfeld({
        wert: wahl.z, schritt: 10, angabe, leer: 0, beiAenderung: setzen('z'),
        titel: t('Wo die Unterkante der Fussplatte liegt, im Mass der Höhen des Knotens'),
      }), angabe.einheit)] : []),
    ]),
    ...(wahl.knoten ? ergebnis(e, befund(e)) : [el('div.leer', {
      text: zurWahl().length ? t('Kein Stahlknoten gewählt – der Fuss rechnet nur seine eigenen Kombinationen.')
        : t('Noch kein Stahlknoten im Projekt.'),
    })]),
  ];
}

/** Die Kachel eines Fusses -- keine an einer anderen Art. */
export const vomKnoten = (e) => (e[e.art].vom_knoten ? [{
  schluessel: 'vb-vom-knoten',
  name: t('Aus dem Stahl­knoten'),
  titel: t('Kombinationen aus dem Stahlknoten'),
  hilfe: hilfeVon(e.art, 'vom_knoten'),
  inhalt: () => inhalt(e),
  stand: () => (e[e.art].vom_knoten.knoten ? standVon(e, befund(e)) : { an: false, text: t('kein Stahlknoten') }),
}] : []);
