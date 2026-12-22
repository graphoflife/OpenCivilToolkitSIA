/**
 * stuetzmauer.js -- Mittlere Tafel: Eingaben einer Winkelstützmauer.
 *
 * Von oben nach unten:
 *
 *     Stützmauer Bezeichnung und Beschreibung
 *     Eingaben   je eine Kachel mit Sinnbild und dem Wichtigsten, ein Klick
 *                öffnet ihr Fenster: die Form mit dem Beton, Gelände und
 *                Auflast, die Schichten von der Oberkante der Mauer an, das
 *                Grundwasser, die Last am Kopf, der Erddruck -- für
 *                Standsicherheit und für Beton und Gebrauch je eine Art,
 *                dazu der Erdwiderstand vor dem Fuss --, die Bewehrung mit
 *                dem Betonstahl, die Beiwerte und Grundbruch und Setzung
 *
 * Kombinationen gibt es keine: der Kern bildet sie. Kacheln, Felder, Zeichen
 * und Hinweise kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/stuetzmauer/bauteil.py), die Stellungen der Schalter und die
 * Hilfe je Kapitel ebenso (`katalog.stuetzmauer`). Gerechnet wird nichts:
 * die Nachweise stehen rechts in der Zusammenfassung, der Schnitt mit
 * Gewichten, Erddruck und Pressung unter «Diagramme» (sm_zeichnung.js). Den
 * Grundbruch und die Setzung zeigen deren Apps, gebunden an die Mauer
 * (apps.js); die Kachel «Grundbruch und Setzung» führt zu ihnen.
 */

import {
  abscherenWahl, feld, materialwahl, verhaltenSchalter, wahlBlock, wahlSchalter, zweiSchalter,
} from './bausteine.js';
import { el } from './dom.js';
import { schichtkarten } from './faelle.js';
import { gebundeneKnoepfe, gruppenkapitel, kachelApp } from './kapitel.js';
import { eingabegruppen, kopfPanel } from './maske.js';
import { t } from './sprache.js';
import { eintragAendern, katalog, stellungWort } from './zustand.js';

/** Was hinter dem Fragezeichen eines Kapitels steht, wie der Kern es sagt (opencivil/stuetzmauer/hilfe.py). */
const hilfeVon = (kapitel) => katalog('stuetzmauer', 'hilfe', kapitel);

/** Ein Schalter aus den Stellungen des Katalogs. */
function schalter(liste, gewaehlt, setzen, titel) {
  return wahlSchalter({ werte: katalog('stuetzmauer', liste), gewaehlt, setzen, titel });
}

/** Die Schichten: je eine Karte wie beim Erddruck, von der Oberkante der Mauer an nach unten. */
const SCHICHTEN = schichtkarten({
  klasse: 'erddruckschicht', hilfe: () => hilfeVon('schichten'),
  boden: t('Der Boden der Schicht – seine Raumlasten, seine Festigkeit und seine M_E-Werte gelten für sie'),
  oben: (e) => [e.schichten.length ? null : el('div.leer', {
    text: t('Noch keine Schicht – die Schichten von der Oberkante der Mauer nach unten eingeben, bis unter die Sohle.'),
  })],
});

/**
 * Die Kacheln: je Gruppe der Vorgaben eine, unter ihrem Schlüssel im Kern und
 * in der Folge der Kacheln, mit den Schaltern und Materialien, nach denen sie
 * fragt; nach dem Gelände die Schichten.
 */
function kapitel(e) {
  const aendern = (veraenderer) => eintragAendern(e.kennung, veraenderer);
  const vorgaben = eingabegruppen('stuetzmauer', e, aendern);
  const setzen = (schluessel) => (w) => aendern((x) => { x[schluessel] = w; });
  const material = (schluessel, text, titel) => materialwahl('stuetzmauer', e, schluessel, {
    text, titel, setzen: setzen(schluessel),
  });
  const beton = material('beton', t('Beton'), t('Der Beton der Mauer'));
  const stahl = material('stahl', t('Betonstahl'), t('Der Stahl der Bewehrung'));
  const wasser = material('wasser', t('Wasser'), t('Das Grundwasser: seine Raumlast ist γ_w'));
  const gruppen = {
    Form: {
      zeichen: 'sm-form', werte: ['H', 'l_V', 'l_H'], hilfe: hilfeVon('form'),
      vor: [beton.zeile], fehlt: beton.fehlt,
    },
    'Gelände und Auflast': {
      zeichen: 'sm-gelaende', werte: ['beta', 'q_Q', 't'], hilfe: hilfeVon('gelaende'),
    },
    Grundwasser: {
      zeichen: 'grundwasser', wort: stellungWort(katalog('stuetzmauer', 'grundwasser'), e.grundwasser),
      werte: ['t_w', 't1'], hilfe: hilfeVon('grundwasser'),
      vor: [feld(t('Grundwasser'), schalter('grundwasser', e.grundwasser, setzen('grundwasser'),
        t('Ob hinter der Mauer Grundwasser steht')), '')],
      nach: [wasser.zeile], fehlt: wasser.fehlt,
    },
    'Last am Kopf': {
      zeichen: 'sm-kopf', hilfe: hilfeVon('kopf'),
      werte: ['N_G', 'H_G', 'M_G', 'N_Q', 'H_Q', 'M_Q'].filter((n) => e[n]),
      wort: ['N_G', 'H_G', 'M_G', 'N_Q', 'H_Q', 'M_Q'].some((n) => e[n]) ? '' : t('keine Last'),
    },
    Erddruck: {
      zeichen: 'ed-art', hilfe: hilfeVon('erddruck'), werte: ['mu'],
      wort: [stellungWort(katalog('stuetzmauer', 'druecke'), e.druck),
        e.erdwiderstand ? t('mit Erdwiderstand') : ''],
      vor: [
        wahlBlock(t('Für die Standsicherheit'), schalter('druecke', e.druck, setzen('druck'),
          t('Der Erddruck für Kippen, Gleiten und Grundbruch'))),
        wahlBlock(t('Für Beton und Gebrauch'), schalter('druecke', e.druck_gebrauch, setzen('druck_gebrauch'),
          t('Der Erddruck für Wand und Fussplatte, die Resultierende im Kern und die Setzung'))),
        feld(t('Erdwiderstand'), zweiSchalter({
          stellungen: [[false, t('ohne')], [true, t('mit')]], gewaehlt: Boolean(e.erdwiderstand),
          setzen: setzen('erdwiderstand'),
          titel: t('Ob der Boden vor dem Fuss gegen das Gleiten hilft'),
        }), ''),
      ],
    },
    Bewehrung: {
      zeichen: 'fu-bewehrung', hilfe: hilfeVon('bewehrung'),
      wort: [t('Wand {stab}', { stab: `⌀${e.phi_wh}@${e.s_wh}` }), t('Platte {stab}', { stab: `⌀${e.phi_po}@${e.s_po}` })],
      vor: [
        stahl.zeile,
        feld(t('Längseisen'), schalter('laengs', e.laengs, setzen('laengs'),
          t('Ob die Längseisen innerhalb oder ausserhalb der Eisen quer zur Mauer liegen')), ''),
        wahlBlock(t('Anforderung an die Rissbreite'), wahlSchalter({
          werte: katalog('rissanforderungen'), gewaehlt: e.rissanforderung,
          setzen: setzen('rissanforderung'), titel: t('Normal, erhöht oder hoch'),
        })),
      ],
      fehlt: stahl.fehlt,
    },
    Beiwerte: {
      zeichen: 'fu-beiwerte', werte: ['gamma_G_sup', 'gamma_G_inf', 'gamma_GQ'],
      hilfe: hilfeVon('beiwerte'),
    },
    'Grundbruch und Setzung': {
      zeichen: 'grundbruch', name: t('Grund­bruch und Setzung'), hilfe: hilfeVon('geotechnik'),
      wort: stellungWort(katalog('verhalten'), e.verhalten),
      vor: [
        feld(t('Verhalten'), verhaltenSchalter(e.verhalten, setzen('verhalten')), ''),
        ...abscherenWahl(e.verhalten, e.abscheren, setzen('abscheren')),
      ],
      nach: [gebundeneKnoepfe(e)],
    },
  };
  const [form, gelaende, ...rest] = Object.entries(gruppen)
    .map(([gruppe, kachel]) => gruppenkapitel(vorgaben, gruppe, kachel));
  vorgaben.vollstaendig();
  return [{ titel: '', kapitel: [form, gelaende, SCHICHTEN, ...rest].filter(Boolean) }];
}

/** Editor und Fenster einer Stützmauer. */
export const stuetzmauerApp = kachelApp(kapitel, 'stuetzmauer/Kapitel',
  (e) => [kopfPanel(e, { schluessel: 'stuetzmauer/Situation', titel: t('Stützmauer') })]);
