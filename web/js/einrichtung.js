/**
 * einrichtung.js -- das Programm im Menü und in Claude Desktop.
 *
 * Nur im Programm (programm.js): ein Abschnitt der Einstellungen, und beim
 * ersten Start aus dem Paket einmal von selbst ein Fenster «Willkommen» mit
 * demselben Abschnitt, dazu der Schalter für neue Fassungen
 * (aktualisierung.js). Was eingerichtet ist und was ein Klick bewirkt hat,
 * sagt das Programm in Sätzen (opencivil/programm/einrichtung.py), ebenso
 * welche Einträge es gibt, in welcher Folge, wie ihr Schalter heisst und
 * welche Tat ihn umschaltet -- das Menü heisst auf jedem System anders.
 * Hier steht nur, wie es aussieht. Ein Klick wirkt sofort -- auch im
 * Fenster «Willkommen» gibt es nichts, was erst «Fertig» täte.
 */

import { el, melden } from './dom.js';
import { dialogFenster } from './fenster.js';
import { zweiSchalter } from './bausteine.js';
import { kopiereText } from './mathe.js';
import { programmLesen, programmTun } from './programm.js';
import { t } from './sprache.js';
import { aktualisierungAnbieten, aktualisierungWahl } from './aktualisierung.js';

/**
 * Der Abschnitt der Einstellungen. Was darin steht, kommt vom Programm: bis
 * es geantwortet hat, steht dort, dass es fragt.
 */
export function einrichtungAbschnitt() {
  const platz = el('div.einrichtung', {}, [el('p', { text: t('Frage das Programm …') })]);
  programmLesen('einrichtung').then((stand) => zeigen(platz, stand)).catch((fehler) => {
    platz.replaceChildren(el('p.einrichtung-falsch', {
      text: t('Das Programm antwortet nicht: {fehler}', { fehler: fehler.message }),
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
  programmTun('einrichtung', 'gezeigt', { gezeigt: true });
  if (!stand.gefragt) {
    dialogFenster({
      titel: t('Willkommen'),
      zeichen: 'einstellungen',
      klasse: '.einstellungen',
      inhalt: (schliessen) => {
        const platz = el('div.einrichtung');
        zeigen(platz, stand);
        return [
          el('p', {
            text: t('Soll sich das Programm auf diesem Rechner einrichten? Jeder Schalter wirkt '
              + 'sofort; ändern lässt es sich jederzeit unter Einstellungen, beim Zahnrad oben rechts.'),
          }),
          platz,
          aktualisierungWahl(),
          el('div.einstellungen-knoepfe', {}, [el('button.knopf.knopf-haupt', {
            type: 'button', text: t('Fertig'), on: { click: schliessen },
          })]),
        ];
      },
    });
    return;
  }
  dialogFenster({
    titel: t('Das Programm ist umgezogen'),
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
    platz.replaceChildren(el('p', { text: stand.satz }));
    return;
  }
  platz.replaceChildren(
    el('p', { text: t('Das Programm liegt in {paket}.', { paket: stand.paket }) }),
    ...stand.eintraege.map((eintrag) => el('div.einrichtung-eintrag', {}, [
      el('span', { text: eintrag.titel }),
      zweiSchalter({
        stellungen: [['nein', t('nein')], ['ja', t('ja')]],
        gewaehlt: eintrag.an ? 'ja' : 'nein',
        aus: !eintrag.geht,
        titel: t('{wahl} – Klicken schaltet um', { wahl: eintrag.wahl }),
        setzen: (wert) => umschalten(platz, eintrag.tat, wert === 'ja'),
      }),
      el(`p${eintrag.falsch ? '.einrichtung-falsch' : ''}`, { text: eintrag.satz }),
      meldung?.tat === eintrag.tat
        ? el(`p.einrichtung-meldung${meldung.falsch ? '.einrichtung-falsch' : ''}`, { text: meldung.text })
        : null,
    ])),
    el('p', { text: t('Für Claude Code, in einem Terminal:') }),
    el('div.einrichtung-zeile', {}, [
      el('code', { text: stand.claude_code }),
      el('button.knopf', {
        type: 'button',
        text: t('Kopieren'),
        on: {
          click: async () => melden(await kopiereText(stand.claude_code)
            ? t('Kopiert – im Terminal einfügen.')
            : t('Kopieren ging nicht – die Zeile von Hand markieren.')),
        },
      }),
    ]),
  );
}

/**
 * Schaltet einen Eintrag mit seiner Tat um und zeigt, was es bewirkt hat --
 * auch, wenn es nicht ging.
 */
async function umschalten(platz, tat, an) {
  let stand;
  try {
    stand = await programmTun('einrichtung', tat, { an });
  } catch (fehler) {
    stand = { fehler: t('Das Programm antwortet nicht: {fehler}', { fehler: fehler.message }) };
  }
  if (stand.fehler) {
    const { fehler } = stand;
    try {
      stand = await programmLesen('einrichtung');
    } catch {
      platz.replaceChildren(el('p.einrichtung-falsch', { text: fehler }));
      return;
    }
    zeigen(platz, stand, { tat, text: fehler, falsch: true });
  } else {
    zeigen(platz, stand, { tat, text: stand.meldung });
  }
  // Der Schalter ist neu: der Fokus bleibt, wo geklickt wurde.
  const welcher = stand.eintraege.findIndex((eintrag) => eintrag.tat === tat);
  platz.querySelectorAll('.einrichtung-eintrag .schalter')[welcher]?.focus();
}
