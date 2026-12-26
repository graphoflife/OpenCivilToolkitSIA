/**
 * verbindung.js -- Mittlere Tafel: Eingaben einer Verbindung.
 *
 * Von oben nach unten:
 *
 *     Verbindung Bezeichnung und Beschreibung
 *     Eingaben   je eine Kachel: was verbunden wird und wie, die Kacheln der
 *                gewählten Art (vb_fahnenblech.js, vb_stirnplatte.js,
 *                vb_knotenblech.js, vb_rohr.js, vb_rahmenknoten.js, vb_profilstoss.js, vb_stahlknoten.js,
 *                vb_freierknoten.js,
 *                vb_holzbleche.js, vb_druck.js,
 *                vb_stuetzenfuss.js, vb_holz_beton.js, vb_fuge.js), die Kombinationen von Hand und
 *                die aus einem Balkensystem (vb_aus_system.js) und, am Fuss, aus dem Stahlknoten (vb_vom_knoten.js)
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
import { vomKnoten } from './vb_vom_knoten.js';
import {
  holzauflagerKacheln, holzauflagerKurztext, schwelleKacheln, schwelleKurztext,
  versatzKacheln, versatzKurztext,
} from './vb_druck.js';
import { fahnenblechKacheln, fahnenblechKurztext } from './vb_fahnenblech.js';
import {
  betonierfugeKacheln, betonierfugeKurztext, bewehrungsanschlussKacheln, bewehrungsanschlussKurztext,
} from './vb_fuge.js';
import {
  aussenblecheKacheln, aussenblecheKurztext, gekreuztKacheln, gekreuztKurztext, laschenstossKacheln, laschenstossKurztext,
  lochblechKacheln, lochblechKurztext, nagelstossKacheln, nagelstossKurztext,
  schlitzblechKacheln, schlitzblechKurztext,
} from './vb_holzbleche.js';
import {
  holzstuetzeKacheln, holzstuetzeKurztext, schwelleBetonKacheln, schwelleBetonKurztext,
} from './vb_holz_beton.js';
import {
  betonauflagerKacheln, betonauflagerKurztext, koecherKacheln, koecherKurztext, konsoleKacheln, konsoleKurztext,
} from './vb_konsole.js';
import { freierknotenKacheln, freierknotenKurztext } from './vb_freierknoten.js';
import { knotenblechKacheln, knotenblechKurztext } from './vb_knotenblech.js';
import { hilfeVon } from './vb_maske.js';
import {
  stuetzenstossKacheln, stuetzenstossKurztext, traegerstossKacheln, traegerstossKurztext,
} from './vb_profilstoss.js';
import { rahmenknotenKacheln, rahmenknotenKurztext } from './vb_rahmenknoten.js';
import { rohranschlussKacheln, rohranschlussKurztext } from './vb_rohr.js';
import { stahlknotenKacheln, stahlknotenKurztext } from './vb_stahlknoten.js';
import { stirnplatteKacheln, stirnplatteKurztext } from './vb_stirnplatte.js';
import {
  ankerplatteKacheln, ankerplatteKurztext, einspannungKacheln, einspannungKurztext, stahlauflagerKacheln,
  stahlauflagerKurztext, stuetzenfussKacheln, stuetzenfussKurztext,
} from './vb_stuetzenfuss.js';
import {
  balkenschuhKacheln, balkenschuhKurztext, winkelverbinderKacheln, winkelverbinderKurztext,
} from './vb_formteil.js';
import { vollgewindeKacheln, vollgewindeKurztext } from './vb_vollgewinde.js';
import { winkelanschlussKacheln, winkelanschlussKurztext } from './vb_winkelanschluss.js';
import { eintragAendern, feldangabe, katalog, kernTat } from './zustand.js';

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
const ARTEN = {
  fahnenblech: { kurztext: fahnenblechKurztext, kacheln: fahnenblechKacheln },
  stirnplatte: { kurztext: stirnplatteKurztext, kacheln: stirnplatteKacheln },
  winkelanschluss: { kurztext: winkelanschlussKurztext, kacheln: winkelanschlussKacheln },
  knotenblech: { kurztext: knotenblechKurztext, kacheln: knotenblechKacheln },
  rohranschluss: { kurztext: rohranschlussKurztext, kacheln: rohranschlussKacheln },
  rahmenknoten: { kurztext: rahmenknotenKurztext, kacheln: rahmenknotenKacheln },
  traegerstoss: { kurztext: traegerstossKurztext, kacheln: traegerstossKacheln },
  stuetzenstoss: { kurztext: stuetzenstossKurztext, kacheln: stuetzenstossKacheln },
  stahlknoten: { kurztext: stahlknotenKurztext, kacheln: stahlknotenKacheln },
  freierknoten: { kurztext: freierknotenKurztext, kacheln: freierknotenKacheln },
  schlitzblech: { kurztext: schlitzblechKurztext, kacheln: schlitzblechKacheln },
  aussenbleche: { kurztext: aussenblecheKurztext, kacheln: aussenblecheKacheln },
  lochblech: { kurztext: lochblechKurztext, kacheln: lochblechKacheln },
  laschenstoss: { kurztext: laschenstossKurztext, kacheln: laschenstossKacheln },
  nagelstoss: { kurztext: nagelstossKurztext, kacheln: nagelstossKacheln },
  gekreuzt: { kurztext: gekreuztKurztext, kacheln: gekreuztKacheln },
  schwelle: { kurztext: schwelleKurztext, kacheln: schwelleKacheln },
  holzauflager: { kurztext: holzauflagerKurztext, kacheln: holzauflagerKacheln },
  versatz: { kurztext: versatzKurztext, kacheln: versatzKacheln },
  vollgewinde: { kurztext: vollgewindeKurztext, kacheln: vollgewindeKacheln },
  balkenschuh: { kurztext: balkenschuhKurztext, kacheln: balkenschuhKacheln },
  winkelverbinder: { kurztext: winkelverbinderKurztext, kacheln: winkelverbinderKacheln },
  stuetzenfuss: { kurztext: stuetzenfussKurztext, kacheln: stuetzenfussKacheln },
  einspannung: { kurztext: einspannungKurztext, kacheln: einspannungKacheln },
  ankerplatte: { kurztext: ankerplatteKurztext, kacheln: ankerplatteKacheln },
  stahlauflager: { kurztext: stahlauflagerKurztext, kacheln: stahlauflagerKacheln },
  holzstuetze: { kurztext: holzstuetzeKurztext, kacheln: holzstuetzeKacheln },
  schwellebeton: { kurztext: schwelleBetonKurztext, kacheln: schwelleBetonKacheln },
  betonierfuge: { kurztext: betonierfugeKurztext, kacheln: betonierfugeKacheln },
  bewehrungsanschluss: { kurztext: bewehrungsanschlussKurztext, kacheln: bewehrungsanschlussKacheln },
  konsole: { kurztext: konsoleKurztext, kacheln: konsoleKacheln },
  koecher: { kurztext: koecherKurztext, kacheln: koecherKacheln },
  betonauflager: { kurztext: betonauflagerKurztext, kacheln: betonauflagerKacheln },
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
