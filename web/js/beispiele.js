/**
 * beispiele.js -- die Beispiele der Sandbox, in einem Fenster je App.
 *
 * Oben in jeder Sandbox steht «Beispiel laden …» (Benutzer, 2026-12-03).
 * Das Fenster sagt je Beispiel, was es zeigt und welche Sandboxen anderer
 * Apps es mit füllt -- den Querschnitt eines Riegels etwa. Welche Beispiele
 * es gibt und wie eines in die Sandbox kommt, weiss der Kern
 * (opencivil/projekt/beispielsammlung.py); hier steht nur, wie man wählt
 * und wie das Geladene ins Projekt kommt.
 */

import { ARTEN } from './arten.js';
import { api } from './api.js';
import { el, melden, undListe } from './dom.js';
import { dialogFenster } from './fenster.js';
import { ansichtVergessen, projektAendern, zustand } from './zustand.js';

/** Die Apps, wie ihr Knopf links sie nennt -- in Guillemets: «Querschnittsanalyse». */
function appNamen(listen) {
  return undListe(listen.map((l) => `«${ARTEN.find((a) => a.liste === l)?.titel ?? l}»`));
}

/**
 * Öffnet das Fenster mit den Beispielen einer App -- `liste` ihre Liste im
 * Projekt, `titel` und `zeichen` wie oben in ihrem Editor.
 */
export async function beispieleZeigen({ liste, titel, zeichen }) {
  let beispiele;
  try {
    ({ beispiele } = await api.sandboxbeispiele(liste));
  } catch (fehler) {
    melden(`Keine Beispiele: ${fehler.message}`, true);
    return;
  }
  dialogFenster({
    titel: `Beispiele – ${titel}`,
    zeichen,
    zusatz: 'Laden ersetzt, was jetzt in der Sandbox steht',
    klasse: '.beispielwahl',
    inhalt: (schliessen) => beispiele.map((b) => el('div.beispiel', {}, [
      el('div.beispiel-kopf', {}, [
        el('b.beispiel-titel', { text: b.titel }),
        el('button.knopf.knopf-haupt', {
          type: 'button',
          text: 'Laden',
          title: `«${b.titel}» in die Sandbox laden`,
          on: {
            click: () => {
              schliessen();
              laden(liste, b.titel);
            },
          },
        }),
      ]),
      el('p.beispiel-text', { text: b.beschreibung }),
      b.dazu.length ? el('p.beispiel-dazu', {
        text: `Lädt auch in die Sandbox${b.dazu.length > 1 ? 'en' : ''} von ${appNamen(b.dazu)}.`,
      }) : null,
    ])),
  });
}

/**
 * Lädt das Beispiel `titel`: der Kern baut die Sandboxen, hier kommen sie an
 * ihren Platz und neue Materialien ans Ende ihrer Liste. Die vergebenen
 * Nummern nehmen je Vorsilbe die höhere -- eine Kennung kommt nie wieder.
 * Was sich die Ansichten zu einer ersetzten Sandbox merkten, geht mit ihr.
 */
async function laden(liste, titel) {
  const { projekt } = zustand;
  let antwort;
  try {
    antwort = await api.sandboxbeispielLaden(projekt, liste, titel);
  } catch (fehler) {
    melden(`Nicht geladen: ${fehler.message}`, true);
    return;
  }
  const { sandboxen, materialien, vergeben } = antwort;
  // Inzwischen ein anderes Projekt gezeigt oder ein Material angelegt: nichts überschreiben.
  if (zustand.projekt !== projekt
      || materialien.some((m) => projekt.materialien.some((x) => x.kennung === m.kennung))) {
    melden(`«${titel}» nicht geladen: das Projekt hat sich inzwischen geändert. Bitte noch einmal.`,
      true);
    return;
  }
  for (const e of Object.values(sandboxen)) ansichtVergessen(e.kennung);
  projektAendern((p) => {
    for (const [app, e] of Object.entries(sandboxen)) {
      const i = p[app].findIndex((x) => x.kennung === e.kennung);
      if (i >= 0) {
        p[app][i] = e;
      } else {
        p[app].unshift(e);
        p.sandboxen[app] = e.kennung;
      }
    }
    p.materialien.push(...materialien);
    for (const [vorsilbe, n] of Object.entries(vergeben)) {
      p.vergeben[vorsilbe] = Math.max(p.vergeben[vorsilbe] ?? 0, n);
    }
  });
  const andere = Object.keys(sandboxen).filter((l) => l !== liste);
  melden([
    `Beispiel «${titel}» in der Sandbox.`,
    andere.length ? `Auch neu: die Sandbox${andere.length > 1 ? 'en' : ''} von ${appNamen(andere)}.` : '',
    materialien.length ? `Neu im Projekt: ${undListe(materialien.map((m) => m.name || m.sorte))}.` : '',
  ].filter(Boolean).join(' '));
}
