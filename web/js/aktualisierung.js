/**
 * aktualisierung.js -- neue Fassungen des Programms, von GitHub.
 *
 * Nur im Programm aus seinem Paket (programm.js): ein Abschnitt der
 * Einstellungen, der Schalter «Neue Fassungen» im Fenster «Willkommen», und
 * beim Start einmal je Fassung ein Fenster, wenn eine neue da ist. Welche
 * Fassung läuft, was GitHub gesagt hat und was ein Klick bewirkt hat, sagt
 * das Programm in Sätzen (opencivil/programm/aktualisieren.py); hier steht
 * nur, wie es aussieht. Ein Klick wirkt sofort.
 */

import { el } from './dom.js';
import { dialogFenster } from './fenster.js';
import { wahlSchalter } from './bausteine.js';
import { programmAendern, programmLesen } from './programm.js';

/**
 * Die Stellungen des Schalters, mit dem, was jede bewirkt. «Jetzt prüfen»
 * und «holen» gehen in jeder.
 */
const MODI = [
  {
    wert: 'automatisch',
    beschriftung: 'automatisch',
    erklaerung: 'Fragt GitHub beim Start, höchstens einmal am Tag, und holt eine neue Fassung '
      + 'von selbst; sie läuft ab dem nächsten Start.',
  },
  {
    wert: 'melden',
    beschriftung: 'nur melden',
    erklaerung: 'Fragt GitHub beim Start, höchstens einmal am Tag, und sagt eine neue Fassung '
      + 'einmal an; geholt wird sie erst auf Klick.',
  },
  {
    wert: 'aus',
    beschriftung: 'aus',
    erklaerung: 'Fragt GitHub nie von selbst, nur mit «Jetzt prüfen».',
  },
];

/** Was an GitHub geht -- in jeder Stellung. */
const DATENSCHUTZ = 'An GitHub geht nur die Frage nach den Fassungen, keine Projektdaten; GitHub '
  + 'sieht dabei die IP-Adresse dieses Rechners.';

/**
 * Der Abschnitt der Einstellungen. Was darin steht, kommt vom Programm: bis
 * es geantwortet hat, steht dort, dass es fragt.
 */
export function aktualisierungAbschnitt() {
  const platz = el('div.einrichtung.aktualisierung', {}, [el('p', { text: 'Frage das Programm …' })]);
  programmLesen('aktualisierung').then((stand) => zeigen(platz, stand)).catch((fehler) => {
    platz.replaceChildren(el('p.einrichtung-falsch', {
      text: `Das Programm antwortet nicht: ${fehler.message}`,
    }));
  });
  return platz;
}

/**
 * Für das Fenster «Willkommen»: nur der Schalter, mit dem, was er bewirkt,
 * und was an GitHub geht. Leer, bis das Programm geantwortet hat.
 */
export function aktualisierungWahl() {
  const platz = el('div.einrichtung');
  const zeigenMit = (modus) => {
    platz.replaceChildren(modusEintrag(modus, async (neu) => {
      const antwort = await programmAendern('aktualisierung', { modus: neu }).catch(() => ({}));
      zeigenMit(antwort.modus ?? modus);
      platz.querySelector('.aktualisierung-modus .ist-an')?.focus();
    }), el('p', { text: DATENSCHUTZ }));
  };
  programmLesen('aktualisierung').then((stand) => {
    if (stand.paket) zeigenMit(stand.modus);
  }).catch(() => {});
  return platz;
}

/**
 * Wenn die Seite startet: das Programm fragt GitHub, wenn es dran ist, und
 * holt bei «automatisch» im Hintergrund. Ist eine neue Fassung anzusagen,
 * zeigt ein Fenster den Abschnitt der Einstellungen -- einmal je Fassung, und
 * erst, wenn `bestaetigt` erfüllt ist, der Haftungsausschluss also bestätigt.
 * Nicht beim ersten Start: dann fragt die Seite erst, wie es sein soll
 * (einrichtung.js).
 */
export async function aktualisierungAnbieten(bestaetigt) {
  let stand;
  try {
    stand = await programmAendern('aktualisierung', { beim_start: true });
  } catch {
    return;
  }
  if (!stand.paket || !stand.ansagen) return;
  await bestaetigt;
  programmAendern('aktualisierung', { angesagt: stand.ansagen }).catch(() => {});
  dialogFenster({
    titel: `Fassung ${stand.ansagen} ist da`,
    zeichen: 'einstellungen',
    klasse: '.einstellungen',
    inhalt: (schliessen) => {
      const platz = el('div.einrichtung.aktualisierung');
      zeigen(platz, stand);
      return [
        platz,
        el('p', { text: 'Dasselbe steht in den Einstellungen, beim Zahnrad oben rechts.' }),
        el('div.einstellungen-knoepfe', {}, [el('button.knopf', {
          type: 'button', text: 'Schliessen', on: { click: schliessen },
        })]),
      ];
    },
  });
}

/**
 * Zeigt den Stand in `platz`: den Schalter, wie es steht, was neu ist, die
 * Knöpfe, und welche Fassung beim nächsten Start läuft, wo mehrere im Paket
 * liegen. `meldung` ist, was der letzte Klick bewirkt hat.
 */
function zeigen(platz, stand, meldung = null) {
  if (!stand.paket) {
    platz.replaceChildren(el('p', {
      text: 'Das Programm läuft aus dem Quellcode und holt keine Fassungen: im Ordner des '
        + 'Codes mit «git pull» aktualisieren.',
    }));
    return;
  }
  const tun = (was, wartend) => handeln(platz, was, wartend);
  // replaceChildren schriebe ein null als Text hin: was fehlt, fällt weg.
  platz.replaceChildren(...[
    modusEintrag(stand.modus, (modus) => tun({ modus })),
    el('p', { text: DATENSCHUTZ }),
    ...stand.saetze.map((satz) => el('p', { text: satz })),
    stand.paket_neu ? el('p', {}, [el('a', {
      href: stand.freigaben, target: '_blank', rel: 'noopener noreferrer',
      text: 'Zur Seite der Freigaben',
    })]) : null,
    ...stand.neu.map(neuIn),
    el('div.einstellungen-knoepfe', {}, [
      el('button.knopf', {
        type: 'button', text: 'Jetzt prüfen',
        on: { click: () => tun({ pruefen: true }, 'Frage GitHub …') },
      }),
      stand.holen ? el('button.knopf.knopf-haupt', {
        type: 'button', text: `Fassung ${stand.holen} holen`,
        on: { click: () => tun({ holen: stand.holen }, `Hole Fassung ${stand.holen} …`) },
      }) : null,
    ]),
    stand.fassungen.length > 1 ? el('div.einrichtung-eintrag', {}, [
      el('span', { text: 'Beim nächsten Start' }),
      wahlSchalter({
        werte: stand.fassungen.map(({ fassung, name }) => ({ wert: fassung, beschriftung: name })),
        gewaehlt: stand.startet,
        setzen: (fassung) => tun({ waehlen: fassung }),
        titel: 'Welche Fassung im Paket beim nächsten Start läuft',
        klasse: '.aktualisierung-start',
      }),
    ]) : null,
    meldung ? el(`p.einrichtung-meldung${meldung.falsch ? '.einrichtung-falsch' : ''}`, {
      text: meldung.text,
    }) : null,
  ].filter(Boolean));
}

/** Der Schalter in einer Zeile, darunter, was die gewählte Stellung bewirkt. */
function modusEintrag(modus, setzen) {
  return el('div.einrichtung-eintrag', {}, [
    el('span', { text: 'Neue Fassungen' }),
    wahlSchalter({
      werte: MODI,
      gewaehlt: modus,
      setzen,
      titel: 'Ob das Programm neue Fassungen von selbst holt, nur ansagt oder nie nach ihnen fragt',
      klasse: '.aktualisierung-modus',
    }),
    el('p', { text: MODI.find((m) => m.wert === modus)?.erklaerung ?? '' }),
  ]);
}

/** «Neu in Fassung 1.3:» mit ihren Sätzen. */
function neuIn({ fassung, saetze }) {
  return el('div.aktualisierung-neu', {}, [
    el('p', { text: `Neu in Fassung ${fassung}:` }),
    saetze.length
      ? el('ul', {}, saetze.map((satz) => el('li', { text: satz })))
      : el('p', { text: 'Was sie neu bringt, steht auf der Seite der Freigaben.' }),
  ]);
}

/**
 * Sagt es dem Programm und zeigt, was es bewirkt hat -- auch, wenn es nicht
 * ging. Dauert es, steht `wartend` da, und die Knöpfe ruhen.
 */
async function handeln(platz, was, wartend = null) {
  if (wartend) {
    platz.querySelectorAll('button').forEach((knopf) => { knopf.disabled = true; });
    platz.append(el('p.einrichtung-meldung', { text: wartend }));
  }
  let antwort;
  try {
    antwort = await programmAendern('aktualisierung', was);
  } catch (fehler) {
    antwort = { fehler: `Das Programm antwortet nicht: ${fehler.message}` };
  }
  if (antwort.fehler) {
    let stand;
    try {
      stand = await programmLesen('aktualisierung');
    } catch {
      platz.replaceChildren(el('p.einrichtung-falsch', { text: antwort.fehler }));
      return;
    }
    zeigen(platz, stand, { text: antwort.fehler, falsch: true });
  } else {
    zeigen(platz, antwort, antwort.meldung ? { text: antwort.meldung } : null);
  }
  // Alles ist neu: der Fokus bleibt, wo geklickt wurde -- nach «Holen»,
  // dessen Knopf weg ist, bei «Jetzt prüfen».
  let wo = '.einstellungen-knoepfe button';
  if ('modus' in was) wo = '.aktualisierung-modus .ist-an';
  if ('waehlen' in was) wo = '.aktualisierung-start .ist-an';
  platz.querySelector(wo)?.focus();
}
