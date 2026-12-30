/**
 * verbindung.js -- Mittlere Tafel: Eingaben einer Verbindung.
 *
 * Von oben nach unten:
 *
 *     Verbindung Bezeichnung und Beschreibung
 *     Eingaben   je eine Kachel: was verbunden wird und wie, die Kacheln der
 *                gewählten Art aus ihrem Modul (vb_*.js, je mit `ARTEN`), die
 *                Kombinationen von Hand und die aus einem Balkensystem
 *                (vb_aus_system.js) und, am Fuss, aus dem Stahlknoten
 *                (vb_vom_knoten.js)
 *
 * Die Stellungen der Schalter und die Hilfe kommen aus dem Kern
 * (`katalog.verbindung`). Die Masse einer Art stehen im Eintrag unter ihrem
 * Namen, ihre Schrauben oder Stabdübel darin für sich: ein Wechsel der Art
 * ändert keine Zahl. Gerechnet wird nichts; das Bild steht unter «Diagramme»
 * (vb_zeichnung.js).
 */

import { api } from './api.js';
import { karte, wahlBlock, wahlSchalter } from './bausteine.js';
import { el, melden, zahlfeld } from './dom.js';
import { anfuegenKnopf, fallkopf, fallzeile } from './faelle.js';
import { kachelApp, zeilenstand } from './kapitel.js';
import { kopfPanel } from './maske.js';
import { dauerSchalter } from './qa_fallteile.js';
import { t } from './sprache.js';
import { ausSystem } from './vb_aus_system.js';
import { ARTEN as druck } from './vb_druck.js';
import { ARTEN as fahnenblech } from './vb_fahnenblech.js';
import { ARTEN as formteil } from './vb_formteil.js';
import { ARTEN as freierknoten } from './vb_freierknoten.js';
import { ARTEN as fuge } from './vb_fuge.js';
import { ARTEN as holzBeton } from './vb_holz_beton.js';
import { ARTEN as holzbleche } from './vb_holzbleche.js';
import { ARTEN as knotenblech } from './vb_knotenblech.js';
import { ARTEN as konsole } from './vb_konsole.js';
import { hilfeVon } from './vb_maske.js';
import { ARTEN as profilstoss } from './vb_profilstoss.js';
import { ARTEN as rahmenknoten } from './vb_rahmenknoten.js';
import { ARTEN as rohr } from './vb_rohr.js';
import { ARTEN as stahlknoten } from './vb_stahlknoten.js';
import { ARTEN as stirnplatte } from './vb_stirnplatte.js';
import { ARTEN as stuetzenfuss } from './vb_stuetzenfuss.js';
import { ARTEN as vollgewinde } from './vb_vollgewinde.js';
import { vomKnoten } from './vb_vom_knoten.js';
import { ARTEN as winkelanschluss } from './vb_winkelanschluss.js';
import { eintragAendern, feldangabe, katalog, kernTat } from './zustand.js';

/** Je Art, was in der Liste links steht, und ihre Kacheln: ihr Modul sagt es. */
const ARTEN = {
  ...druck, ...fahnenblech, ...formteil, ...freierknoten, ...fuge, ...holzBeton, ...holzbleche,
  ...knotenblech, ...konsole, ...profilstoss, ...rahmenknoten, ...rohr, ...stahlknoten,
  ...stirnplatte, ...stuetzenfuss, ...vollgewinde, ...winkelanschluss,
};

export const verbindungKurztext = (e) => ARTEN[e.art].kurztext(e);

/** In zwei Schritten: was verbunden wird, dann wie. Eine andere Paarung nimmt ihre erste Art. */
function artwahl(e, aendern) {
  const paarungen = katalog('verbindung', 'paarungen');
  const paarung = paarungen.find((p) => p.arten.some((a) => a.wert === e.art));
  const art = paarung.arten.find((a) => a.wert === e.art);
  const setzen = (wert) => aendern((x) => { x.art = wert; });
  return {
    schluessel: 'vb-art', name: t('Art'), titel: t('Art der Verbindung'), hilfe: null,
    inhalt: () => [karte('', [
      wahlBlock(t('Was wird verbunden?'), wahlSchalter({
        werte: paarungen, gewaehlt: paarung.wert, titel: t('Was verbunden wird'),
        setzen: (wert) => setzen(paarungen.find((p) => p.wert === wert).arten[0].wert),
      })),
      wahlBlock(t('Wie?'), wahlSchalter({
        werte: paarung.arten, gewaehlt: e.art, titel: t('Womit verbunden wird'), setzen,
      })),
      el('p.qa-erlaeuterung', { text: art.titel }),
    ])],
    stand: () => ({ an: true, text: `${paarung.beschriftung}, ${art.beschriftung}` }),
  };
}

/**
 * Die Kombinationen: je eine Zeile mit dem, was die Art von V, N und M trägt --
 * und mit dem, was eine Kombination sonst hat: es muss sich löschen lassen.
 * Am Holz dazu, ob sie stossartig ist. «+ Kombination» legt der Kern an.
 */
function kombinationen(e) {
  const klasse = 'verbindungskombination';
  const zahlen = [
    ['V', t('Querkraft am Gelenk')],
    ['N', t('Normalkraft, Zug positiv')],
    ['M', t('Moment am Gelenk, mit Zug unten positiv')],
  ].filter(([z]) => katalog('verbindung', 'nimmt', e.art).includes(z) || e.kombinationen.some((k) => k[z]));
  const zeile = (k, i) => {
    const aendern = (veraenderer) => eintragAendern(e.kennung, (x) => veraenderer(x.kombinationen[i]));
    return fallzeile({
      fall: k, aendern, was: t('Kombination'), nameTitel: t('Bezeichnung der Kombination'),
      zahlen: zahlen.map(([schluessel, titel]) => zahlfeld({
        wert: k[schluessel], schritt: 10, angabe: feldangabe(klasse, schluessel), titel,
        leer: 0, beiAenderung: (v) => aendern((x) => { x[schluessel] = v; }),
      })),
      unten: katalog('verbindung', 'stossartig').includes(e.art) ? [dauerSchalter(k, aendern)] : null,
      entfernenTitel: t('Kombination entfernen'),
      entfernen: () => eintragAendern(e.kennung, (x) => { x.kombinationen.splice(i, 1); }),
    });
  };
  return {
    schluessel: 'kombinationen', name: t('Kombinationen'), titel: t('Kombinationen'),
    hilfe: hilfeVon(e.art, 'kombinationen'),
    inhalt: () => [el('div.unterkapitel', {}, [
      e.kombinationen.length
        ? fallkopf(zahlen.map(([s]) => [`${s}_{Ed}`, feldangabe(klasse, s).einheit]))
        : el('div.leer', {
          text: e.von_stabenden.system || e[e.art].vom_knoten?.knoten ? t('Keine von Hand.')
            : t('Ohne Kombination kein Nachweis.'),
        }),
      ...e.kombinationen.map(zeile),
      anfuegenKnopf(t('Kombination'), () => kernTat((p) => api.kombinationAnlegen(p, e.kennung))
        .catch((fehler) => melden(t('Nicht angelegt: {meldung}', { meldung: fehler.message }), true))),
    ])],
    stand: () => zeilenstand(e.kombinationen,
      (n) => t('{n} {n:Kombination|Kombinationen}', { n }), t('keine Kombination')),
  };
}

/** Die Kacheln, in der Folge, in der man eine Verbindung entwirft. */
function kapitel(e) {
  const aendern = (veraenderer) => eintragAendern(e.kennung, veraenderer);
  return [{
    titel: '', kapitel: [artwahl(e, aendern), ...ARTEN[e.art].kacheln(e, aendern), kombinationen(e),
      ausSystem(e), ...vomKnoten(e)],
  }];
}

/** Editor und Fenster einer Verbindung. */
export const verbindungApp = kachelApp(kapitel, 'verbindung/Kapitel',
  (e) => [kopfPanel(e, { schluessel: 'verbindung/Situation', titel: t('Verbindung', {}, 'stahlbau') })]);
