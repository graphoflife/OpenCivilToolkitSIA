/**
 * schnee_wind.js -- Mittlere Tafel: Eingaben eines Gebäudes für Schnee und Wind.
 *
 * Von oben nach unten:
 *
 *     Schnee und Wind   Bezeichnung und Beschreibung
 *     Eingaben          je eine Kachel mit Sinnbild und dem Wichtigsten, ein
 *                       Klick öffnet ihr Fenster: der Ort -- Meereshöhe,
 *                       Zuschlag aus der Karte der Norm, Lage zum Wind --,
 *                       das Gebäude im Grundriss, das Dach -- Form mit Bild,
 *                       Neigungen, Schneefang --, der Höhensprung zu einem
 *                       höheren Bau und der Wind: Staudruck aus der Karte,
 *                       Gelände, Beiwerte, wo das Gebäude undicht ist
 *
 * Kacheln, Felder, Zeichen und Hinweise kommen aus dem Kern, wie beim
 * Erddruck (`katalog.vorgaben`, opencivil/einwirkungen/werk.py), die
 * Stellungen der Schalter und die Hilfe ebenso (`katalog.schnee_wind`).
 * Gerechnet wird nichts: die Lasten stehen rechts in der Zusammenfassung,
 * das Bild unter «Diagramme» (sw_zeichnung.js).
 */

import { wahlBlock, wahlSchalter } from './bausteine.js';
import { el } from './dom.js';
import { gruppenkapitel, kachelApp } from './kapitel.js';
import { eingabegruppen, kopfPanel } from './maske.js';
import { t } from './sprache.js';
import { eintragAendern, katalog, stellung, stellungWort } from './zustand.js';

/** Das Wort einer Stellung, wie der Katalog es nennt: «Satteldach». */
const wortVon = (liste, wert) => stellungWort(katalog('schnee_wind', liste), wert);

/** Was hinter dem Fragezeichen eines Kapitels steht (opencivil/einwirkungen/hilfe.py). */
const hilfeVon = (kapitel) => katalog('schnee_wind', 'hilfe', kapitel);

/** Die Kacheln: je Gruppe der Vorgaben eine, mit den Schaltern, nach denen sie fragt. */
function kapitel(e) {
  const aendern = (veraenderer) => eintragAendern(e.kennung, veraenderer);
  const vorgaben = eingabegruppen('schneewind', e, aendern);
  const schalter = (name, liste, feld, titel) => wahlBlock(name, wahlSchalter({
    werte: katalog('schnee_wind', liste), gewaehlt: e[feld], titel,
    setzen: (w) => aendern((x) => { x[feld] = w; }),
  }));
  // Was die gewählte Stellung bewirkt, wie der Katalog es sagt -- grau unter ihrem Schalter.
  const erklaerung = (liste, wert) => el('p.hinweis', { text: stellung(katalog('schnee_wind', liste), wert).titel });
  const flach = e.dachform === 'flach';
  const gruppen = {
    Ort: {
      zeichen: 'sw-ort', werte: ['H_M'], hilfe: hilfeVon('ort'),
      wort: e.zuschlag === '0' ? '' : wortVon('zuschlaege', e.zuschlag),
      nach: [
        schalter(t('Zuschlag aus der Karte'), 'zuschlaege', 'zuschlag',
          t('In der Karte der Norm, Anhang D, am Standort ablesen')),
        schalter(t('Lage zum Wind'), 'windlagen', 'windlage', t('Wie der Wind das Dach trifft')),
        erklaerung('windlagen', e.windlage),
      ],
    },
    Gebäude: { zeichen: 'sw-gebaeude', werte: ['b', 'd', 'h'], hilfe: hilfeVon('gebaeude') },
    Dach: {
      zeichen: `dachform-${e.dachform}`, wort: wortVon('dachformen', e.dachform),
      werte: ['alpha', 'alpha_1', 'alpha_2'], hilfe: hilfeVon('dach'),
      vor: [schalter(t('Form'), 'dachformen', 'dachform', t('Die Form des Dachs im Schnitt'))],
      nach: flach ? [] : [
        schalter(t('Der Schnee auf dem Dach'), 'schneefaenge', 'schneefang',
          t('Ob etwas den Schnee auf dem geneigten Dach hält')),
        erklaerung('schneefaenge', e.schneefang),
      ],
    },
    Höhensprung: {
      zeichen: 'sw-sprung', wort: wortVon('hoehenspruenge', e.hoehensprung), werte: ['delta_h'],
      hilfe: hilfeVon('hoehensprung'),
      vor: [
        schalter(t('Höherer Bau daneben'), 'hoehenspruenge', 'hoehensprung',
          t('Ob das Dach an einen höheren Bau stösst')),
        erklaerung('hoehenspruenge', e.hoehensprung),
      ],
    },
    Wind: {
      zeichen: 'sw-wind', hilfe: hilfeVon('wind'), werte: ['q_p0', 'c_d'],
      wort: e.wind === 'mit' ? t('Gelände {gelaende}', { gelaende: wortVon('gelaende', e.gelaende) }) : wortVon('winde', e.wind),
      vor: [
        schalter(t('Windlast'), 'winde', 'wind', t('Ob zum Gebäude auch die Windlast gerechnet wird')),
        ...(e.wind === 'mit' ? [
          schalter(t('Staudruck aus der Karte, kN/m²'), 'staudruecke', 'staudruck',
            t('In der Karte der Norm, Anhang E, am Standort ablesen')),
        ] : []),
      ],
      nach: e.wind !== 'mit' ? [] : [
        schalter(t('Geländekategorie'), 'gelaende', 'gelaende', t('Wie rauh der Boden rundherum ist')),
        erklaerung('gelaende', e.gelaende),
        schalter(t('Undicht'), 'undichtheiten', 'undichtheit', t('Wo Luft in das Gebäude dringt – danach richtet sich der Innendruck')),
        erklaerung('undichtheiten', e.undichtheit),
        schalter(t('Beiwerte aus Tabelle'), 'beiwerte', 'beiwerte', t('Welche Tabelle des Anhangs C gilt')),
        erklaerung('beiwerte', e.beiwerte),
      ],
    },
  };
  const kacheln = Object.entries(gruppen).map(([gruppe, kachel]) => gruppenkapitel(vorgaben, gruppe, kachel));
  vorgaben.vollstaendig();
  return [{ titel: '', kapitel: kacheln.filter(Boolean) }];
}

/** Editor und Fenster eines Gebäudes für Schnee und Wind. */
export const schneeWindApp = kachelApp(kapitel, 'schnee_wind/Kapitel',
  (e) => [kopfPanel(e, { schluessel: 'schnee_wind/Situation', titel: t('Schnee und Wind') })]);

/** Was die Liste links unter dem Namen zeigt: «Satteldach, 600 m». */
export function schneeWindKurztext(e) {
  return `${wortVon('dachformen', e.dachform)}, ${e.H_M} m`;
}
