/**
 * projektstand.js -- wie es um jeden Eintrag steht: der Punkt an ihm in der
 * Liste links und die Übersicht des Projekts rechts.
 *
 * Gezählt und beurteilt wird im Kern (opencivil/bericht/projektstand.py);
 * hier steht nur, wie es aussieht. Farbe und Form sagen dasselbe, damit der
 * Punkt auch ohne Farbe lesbar ist: grün und rund, was aufgeht, rot und auf
 * der Spitze, was nicht aufgeht oder falsch ist, grau und hohl, wo etwas
 * fehlt. Wo es nichts nachzuweisen gibt, steht keiner.
 */

import { karte, panel } from './bausteine.js';
import { el } from './dom.js';
import { span } from './mathe.js';
import { t } from './sprache.js';
import { zeigen, zustand } from './zustand.js';

/** Der Stand eines Eintrags aus der letzten Lösung -- `{stand, satz, grund, …}` oder null. */
const standVon = (kennung) => zustand.loesung?.stand?.eintraege[kennung] ?? null;

/** Ob ein Eintrag rot steht: ein Nachweis geht nicht auf, oder etwas ist falsch. */
export const istVerfehlt = (kennung) => standVon(kennung)?.stand === 'verfehlt';

/** Der Punkt eines Eintrags -- ohne Nachweis unsichtbar, damit die Namen bündig bleiben. */
export function standpunkt(kennung) {
  const s = standVon(kennung);
  if (!s) return null;
  if (s.stand === 'ohne') return el('span.standpunkt.ist-ohne');
  const titel = s.grund ? t('{stand}: {grund}', { stand: s.satz, grund: s.grund }) : s.satz;
  return el('span.standpunkt', {
    class: `ist-${s.stand}`, title: titel, role: 'img', 'aria-label': titel,
  });
}

/**
 * Die Übersicht: je Eintrag eine Zeile mit seinem Stand, dem massgebenden
 * Nachweis und dessen Grad -- oder was ihm fehlt. Ein Klick wählt ihn.
 * Ohne die Sandboxen; was ein Fundament bindet, zählt bei ihm (`zaehlt`).
 */
export function projektuebersicht(stand) {
  const eintraege = Object.entries(stand.eintraege).filter(([, e]) => e.zaehlt);
  if (!eintraege.length) return null;
  return panel({
    schluessel: 'bericht/uebersicht',
    titel: t('Übersicht'),
  }, [karte(null, [el('div.tabelle-huelle', {}, [el('table.projektuebersicht', {}, [
    el('thead', {}, [el('tr', {}, [
      el('th'), el('th', { text: t('Eintrag') }), el('th', { text: t('Massgebend') }),
      el('th.grad', {}, [span(String.raw`\alpha_{eff}`)]),
    ])]),
    el('tbody', {}, eintraege.map(([kennung, e]) => el('tr', {
      class: `ist-${e.stand}`, title: e.satz, on: { click: () => zeigen(kennung) },
    }, [
      el('td', {}, [standpunkt(kennung)]),
      el('td', {}, [
        el('button.eintrag-knopf', { type: 'button', text: e.name }), el('span.app', { text: e.app }),
      ]),
      el('td', { class: e.nachweis ? '' : 'ist-zart', text: e.nachweis || e.grund || e.satz }),
      el('td.grad', { text: e.grad }),
    ]))),
  ])])])]);
}
