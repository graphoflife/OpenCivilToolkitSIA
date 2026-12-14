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
import { el, melden } from './dom.js';
import { dialogFenster } from './fenster.js';
import { aufzaehlen, t } from './sprache.js';
import {
  ansichtVergessen, istSandbox, kernAntwort, projektUebernehmen,
} from './zustand.js';

/** Die Apps, wie ihr Knopf links sie nennt -- in Guillemets: «Querschnittsanalyse». */
function appNamen(listen) {
  return aufzaehlen(listen.map((l) => t('«{name}»', {
    name: ARTEN.find((a) => a.liste === l)?.titel ?? l,
  })));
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
    melden(t('Keine Beispiele: {meldung}', { meldung: fehler.message }), true);
    return;
  }
  dialogFenster({
    titel: t('Beispiele – {titel}', { titel }),
    zeichen,
    zusatz: t('Laden ersetzt, was jetzt in der Sandbox steht'),
    klasse: '.beispielwahl',
    inhalt: (schliessen) => beispiele.map((b) => el('div.beispiel', {}, [
      el('div.beispiel-kopf', {}, [
        el('b.beispiel-titel', { text: b.titel }),
        el('button.knopf.knopf-haupt', {
          type: 'button',
          text: t('Laden'),
          title: t('«{titel}» in die Sandbox laden', { titel: b.titel }),
          on: {
            click: () => {
              schliessen();
              laden(liste, b);
            },
          },
        }),
      ]),
      el('p.beispiel-text', { text: b.beschreibung }),
      b.dazu.length ? el('p.beispiel-dazu', {
        text: t('Lädt auch in die {n:Sandbox|Sandboxen} von {apps}.', {
          n: b.dazu.length, apps: appNamen(b.dazu),
        }),
      }) : null,
    ])),
  });
}

/**
 * Lädt das Beispiel `{schluessel, titel}`: der Kern baut die Sandboxen und
 * gibt das Projekt danach zurück, mit neuen Materialien und den Zählern
 * seiner Kennungen. Was sich die Ansichten zu einer ersetzten Sandbox
 * merkten, geht mit ihr -- bevor das Projekt kommt, sonst zeichnete es sie
 * noch einmal mit dem Alten.
 */
async function laden(liste, { schluessel, titel }) {
  let antwort;
  try {
    antwort = await kernAntwort((p) => api.sandboxbeispielLaden(p, liste, schluessel));
  } catch (fehler) {
    melden(t('«{titel}» nicht geladen: {meldung}', { titel, meldung: fehler.message }), true);
    return;
  }
  const { projekt, sandboxen, materialien } = antwort;
  // Eine ersetzte Sandbox behält ihre Kennung; eine neue hat noch keine Ansicht.
  for (const app of sandboxen) ansichtVergessen(projekt.sandboxen[app]);
  projektUebernehmen(projekt);
  const andere = sandboxen.filter((l) => l !== liste);
  melden([
    t('Beispiel «{titel}» in der Sandbox.', { titel }),
    andere.length ? t('Auch neu: die {n:Sandbox|Sandboxen} von {apps}.', {
      n: andere.length, apps: appNamen(andere),
    }) : '',
    materialien.length ? t('Neu im Projekt: {namen}.', { namen: aufzaehlen(materialien) }) : '',
  ].filter(Boolean).join(' '));
}

/**
 * Über den Eingaben der Sandbox: wozu sie da ist, und rechts ein Knopf, der
 * ein Beispiel ihrer App in sie lädt (Benutzer, 2026-12-03) -- `app` sagt
 * welcher: ihre Liste im Projekt, ihr Titel und ihr Zeichen.
 */
export function sandboxHinweis(eintrag, app) {
  return istSandbox(eintrag.kennung)
    ? el('div.hinweis.hinweis-sandbox', {}, [
      el('span', {}, [
        el('b', { text: `${t('Sandbox:')} ` }),
        t('zum Ausprobieren. Sie steht nicht im Bericht und beginnt nach jedem Laden der Seite neu – '
          + 'was bleiben soll, kopieren (⧉).'),
      ]),
      el('button.knopf', {
        type: 'button',
        text: t('Beispiel laden …'),
        title: t('Ein Beispiel in die Sandbox laden – zu jedem steht, was es zeigt'),
        on: { click: () => beispieleZeigen(app) },
      }),
    ])
    : null;
}
