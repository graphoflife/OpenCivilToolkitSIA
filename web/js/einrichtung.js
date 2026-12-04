/**
 * einrichtung.js -- das Programm im Menü und in Claude Desktop.
 *
 * Nur im Programm (programm.js): ein Abschnitt der Einstellungen, und beim
 * ersten Start aus dem Paket einmal von selbst ein Fenster «Willkommen» mit
 * demselben Abschnitt, dazu der Schalter für neue Fassungen
 * (aktualisierung.js). Was eingerichtet ist und was ein Klick bewirkt hat,
 * sagt das Programm in Sätzen (opencivil/programm/einrichtung.py); hier
 * steht nur, wie es aussieht. Ein Klick wirkt sofort -- auch im Fenster
 * «Willkommen» gibt es nichts, was erst «Fertig» täte.
 */

import { el, melden } from './dom.js';
import { dialogFenster } from './fenster.js';
import { zweiSchalter } from './bausteine.js';
import { kopiereText } from './mathe.js';
import { programmAendern, programmLesen } from './programm.js';
import { aktualisierungAnbieten, aktualisierungWahl } from './aktualisierung.js';

/** Die Einträge, in dieser Reihenfolge, mit dem, was ihr Schalter wählt. */
const EINTRAEGE = [
  ['menue', 'Im Menü der Programme', 'Das Programm im Menü der Programme eintragen'],
  ['claude', 'Mit Claude Desktop', 'Claude Desktop mit dem Programm rechnen lassen, über MCP'],
];

/**
 * Der Abschnitt der Einstellungen. Was darin steht, kommt vom Programm: bis
 * es geantwortet hat, steht dort, dass es fragt.
 */
export function einrichtungAbschnitt() {
  const platz = el('div.einrichtung', {}, [el('p', { text: 'Frage das Programm …' })]);
  programmLesen('einrichtung').then((stand) => zeigen(platz, stand)).catch((fehler) => {
    platz.replaceChildren(el('p.einrichtung-falsch', {
      text: `Das Programm antwortet nicht: ${fehler.message}`,
    }));
  });
  return platz;
}

/**
 * Beim Start im Programm aus seinem Paket: hat es noch nie gefragt, das
 * Fenster «Willkommen», mit dem Menü, Claude und den neuen Fassungen; hat
 * es seine Einträge nachgezogen, weil das Paket umgezogen ist, sagt es das.
 * Beides einmal -- das Programm merkt sich, dass es gezeigt ist -- und erst,
 * wenn `bestaetigt` erfüllt ist, der Haftungsausschluss also bestätigt.
 * Erst wer gefragt ist, wie neue Fassungen kommen sollen, bekommt sie
 * angesagt (aktualisierung.js).
 */
export async function einrichtungAnbieten(bestaetigt) {
  let stand;
  try {
    stand = await programmLesen('einrichtung');
  } catch {
    return;
  }
  if (!stand.paket) return;
  if (stand.gefragt) aktualisierungAnbieten(bestaetigt);
  if (stand.gefragt && !stand.nachgezogen.length) return;
  await bestaetigt;
  programmAendern('einrichtung', { gezeigt: true });
  if (!stand.gefragt) {
    dialogFenster({
      titel: 'Willkommen',
      zeichen: 'einstellungen',
      klasse: '.einstellungen',
      inhalt: (schliessen) => {
        const platz = el('div.einrichtung');
        zeigen(platz, stand);
        return [
          el('p', {
            text: 'Soll sich das Programm auf diesem Rechner einrichten? Jeder Schalter wirkt '
              + 'sofort; ändern lässt es sich jederzeit unter Einstellungen, beim Zahnrad oben rechts.',
          }),
          platz,
          aktualisierungWahl(),
          el('div.einstellungen-knoepfe', {}, [el('button.knopf.knopf-haupt', {
            type: 'button', text: 'Fertig', on: { click: schliessen },
          })]),
        ];
      },
    });
    return;
  }
  dialogFenster({
    titel: 'Das Programm ist umgezogen',
    zeichen: 'einstellungen',
    klasse: '.einstellungen',
    inhalt: () => stand.nachgezogen.map((satz) => el('p', { text: satz })),
  });
}

/**
 * Zeigt den Stand in `platz`: wo das Paket liegt, je Eintrag sein Schalter
 * mit dem Satz, wie er steht, und die Zeile für Claude Code. `meldung` ist,
 * was der letzte Klick bewirkt hat, unter seinem Eintrag.
 */
function zeigen(platz, stand, meldung = null) {
  if (!stand.paket) {
    platz.replaceChildren(el('p', {
      text: 'Das Programm läuft aus dem Quellcode. Ins Menü und in Claude Desktop trägt sich '
        + 'das Paket für Linux ein; Claude Code findet das Programm im Repo über .mcp.json.',
    }));
    return;
  }
  platz.replaceChildren(
    el('p', { text: `Das Programm liegt in ${stand.paket}.` }),
    ...EINTRAEGE.map(([name, titel, wahl]) => el('div.einrichtung-eintrag', {}, [
      el('span', { text: titel }),
      zweiSchalter({
        stellungen: [['nein', 'nein'], ['ja', 'ja']],
        gewaehlt: stand[name].an ? 'ja' : 'nein',
        aus: !stand[name].geht,
        titel: `${wahl} – Klicken schaltet um`,
        setzen: (wert) => umschalten(platz, name, wert === 'ja'),
      }),
      el(`p${stand[name].falsch ? '.einrichtung-falsch' : ''}`, { text: stand[name].satz }),
      meldung?.name === name
        ? el(`p.einrichtung-meldung${meldung.falsch ? '.einrichtung-falsch' : ''}`, { text: meldung.text })
        : null,
    ])),
    el('p', { text: 'Für Claude Code, in einem Terminal:' }),
    el('div.einrichtung-zeile', {}, [
      el('code', { text: stand.claude_code }),
      el('button.knopf', {
        type: 'button',
        text: 'Kopieren',
        on: {
          click: async () => melden(await kopiereText(stand.claude_code)
            ? 'Kopiert – im Terminal einfügen.'
            : 'Kopieren ging nicht – die Zeile von Hand markieren.'),
        },
      }),
    ]),
  );
}

/** Schaltet einen Eintrag um und zeigt, was es bewirkt hat -- auch, wenn es nicht ging. */
async function umschalten(platz, name, an) {
  let antwort;
  try {
    antwort = await programmAendern('einrichtung', { [name]: an });
  } catch (fehler) {
    antwort = { fehler: `Das Programm antwortet nicht: ${fehler.message}` };
  }
  if (antwort.fehler) {
    let stand;
    try {
      stand = await programmLesen('einrichtung');
    } catch {
      platz.replaceChildren(el('p.einrichtung-falsch', { text: antwort.fehler }));
      return;
    }
    zeigen(platz, stand, { name, text: antwort.fehler, falsch: true });
  } else {
    zeigen(platz, antwort, { name, text: antwort.meldung });
  }
  // Der Schalter ist neu: der Fokus bleibt, wo geklickt wurde.
  platz.querySelectorAll('.einrichtung-eintrag .schalter')[EINTRAEGE.findIndex(([n]) => n === name)]
    ?.focus();
}
