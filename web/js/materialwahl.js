/**
 * materialwahl.js -- das Fenster «Neues Material».
 *
 * Ein neues Material ist eines von zwei (Benutzer, 2026-10-16):
 *
 *     Normsorte nach SIA   heisst wie die Sorte, C30/37, und bleibt, wie sie
 *                          ist -- nichts daran lässt sich ändern, auch die
 *                          Sorte nicht
 *     eigenes Material     nimmt eine Sorte als Vorlage, heisst BE1, BE2 ...
 *                          (Betonstahl S1 ..., Baustahl ST1 ..., Spannstahl
 *                          SP1 ...) und seine
 *                          Kennwerte sind änderbar; eine Sorte trägt es nicht
 *
 * Wie eine Art heisst, womit Kennungen und Namen eigener Materialien
 * beginnen und in welcher Folge die Sorten stehen, sagt der Katalog des
 * Kerns (`materialarten`). Das Wasser steht in keiner Norm: dort heisst die
 * Sorte, die bleibt, wie sie ist, eine feste Sorte (`festeSorte`).
 */

import { api } from './api.js';
import { karte } from './bausteine.js';
import { auswahl, el, melden } from './dom.js';
import { dialogFenster } from './fenster.js';
import { festeSorte } from './material.js';
import {
  eintragVon, katalog, kernTat, waehlen, zustand,
} from './zustand.js';

/** Was der Katalog über eine Materialart sagt. */
const artVon = (art) => katalog('materialarten', art);

/**
 * Der erste freie Name eines eigenen Materials -- BE1, BE2 ... --, nur für
 * das Fenster: angelegt und benannt wird es im Kern (`eigener_name`), und
 * die Meldung danach nennt den Namen, den es dort bekam.
 */
function eigenerName(art) {
  const vorsilbe = artVon(art).eigene;
  const vergeben = new Set(zustand.projekt.materialien.map((m) => m.name || m.sorte));
  let i = 1;
  while (vergeben.has(`${vorsilbe}${i}`)) i += 1;
  return `${vorsilbe}${i}`;
}

/** Legt das Material im Kern an (`material_anlegen`), schliesst das Fenster und wählt es. */
async function anlegen(schliessen, art, sorte, eigen) {
  const antwort = await kernTat((p) => api.materialAnlegen(p, art, sorte, eigen))
    .catch((fehler) => melden(`Nicht angelegt: ${fehler.message}`, true));
  if (!antwort) return;
  const { kennung } = antwort;
  schliessen();
  waehlen({ art: 'material', kennung });
  melden(eigen ? `«${eintragVon(kennung).name}» angelegt, nach ${sorte}.`
    : `${festeSorte(art).gross} ${sorte} angelegt.`);
}

/** Öffnet das Fenster für ein neues Material dieser Art: 'beton', 'betonstahl', 'baustahl' … */
export function materialAnlegen(art) {
  const { neu, eigen, grundlagen, anlegen: sorten } = artVon(art);
  const fest = festeSorte(art);
  const vergeben = new Set(zustand.projekt.materialien.map((m) => m.name || m.sorte));
  const frei = sorten.filter((s) => !vergeben.has(s));
  let norm = frei[0];
  let vorlage = sorten[0];
  const grundlageSatz = (sorte) => `${grundlagen[sorte]}. Das Material heisst wie die Sorte `
    + 'und lässt sich danach nicht mehr ändern – auch die Sorte nicht.';
  const grundlageText = el('p.materialwahl-text', { text: frei.length ? grundlageSatz(norm) : '' });

  dialogFenster({
    titel: neu,
    zeichen: 'material',
    zusatz: `${fest.lang} oder eigenes Material`,
    klasse: '.materialwahl',
    inhalt: (schliessen) => [
      karte(fest.lang, frei.length ? [
        // Worauf die Kennwerte stehen, gilt für die gewählte Sorte: beim
        // Stahl II ist es eine andere Norm als bei B500B.
        grundlageText,
        el('div.materialwahl-zeile', {}, [
          auswahl({
            werte: frei.map((s) => ({ wert: s, beschriftung: s })),
            gewaehlt: norm, titel: 'Sorte',
            beiAenderung: (s) => { norm = s; grundlageText.textContent = grundlageSatz(s); },
          }),
          el('button.knopf.knopf-haupt', {
            type: 'button', text: `${fest.gross} anlegen`,
            on: { click: () => anlegen(schliessen, art, norm, false) },
          }),
        ]),
      ] : [el('p.materialwahl-text', {
        text: `Jede ${fest.klein} steht schon im Projekt – es braucht sie nur einmal.`,
      })]),
      karte(eigen, [
        el('p.materialwahl-text', {
          text: `Die Kennwerte einer Sorte als Vorlage, danach frei änderbar. Das Material `
            + `heisst ${eigenerName(art)} und trägt keine Sorte.`,
        }),
        el('div.materialwahl-zeile', {}, [
          el('span.materialwahl-marke', { text: 'Vorlage' }),
          auswahl({
            werte: sorten.map((s) => ({ wert: s, beschriftung: s })),
            gewaehlt: vorlage, titel: 'Vorlage der Kennwerte',
            beiAenderung: (s) => { vorlage = s; },
          }),
          el('button.knopf', {
            type: 'button', text: `${eigenerName(art)} anlegen`,
            on: { click: () => anlegen(schliessen, art, vorlage, true) },
          }),
        ]),
      ]),
    ],
  });
}
