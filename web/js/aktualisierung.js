/**
 * aktualisierung.js -- neue Fassungen des Programms, von GitHub.
 *
 * Nur im Programm aus seinem Paket (programm.js): ein Abschnitt der
 * Einstellungen, der Schalter «Neue Fassungen» im Fenster «Willkommen», und
 * beim Start einmal je Fassung ein Fenster, wenn eine neue da ist. Welche
 * Fassung läuft, was GitHub gesagt hat und was ein Klick bewirkt hat, sagt
 * das Programm in Sätzen (opencivil/programm/aktualisieren.py), ebenso die
 * Stellungen des Schalters mit dem, was jede bewirkt, und was an GitHub
 * geht; hier steht nur, wie es aussieht. Ein Klick wirkt sofort. Bis
 * 2026-12-11 standen die Stellungen und ihre Erklärungen hier.
 */

import { el } from './dom.js';
import { dialogFenster } from './fenster.js';
import { wahlSchalter } from './bausteine.js';
import { stellung } from './zustand.js';
import { programmLesen, programmTun } from './programm.js';
import { SPRACHE, t } from './sprache.js';

/**
 * Der Abschnitt der Einstellungen. Was darin steht, kommt vom Programm: bis
 * es geantwortet hat, steht dort, dass es fragt.
 */
export function aktualisierungAbschnitt() {
  const platz = el('div.einrichtung.aktualisierung', {}, [el('p', { text: t('Frage das Programm …') })]);
  programmLesen('aktualisierung').then((stand) => zeigen(platz, stand)).catch((fehler) => {
    platz.replaceChildren(el('p.einrichtung-falsch', {
      text: t('Das Programm antwortet nicht: {fehler}', { fehler: fehler.message }),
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
  const zeigenMit = (stand) => {
    platz.replaceChildren(modusEintrag(stand, async (modus) => {
      const antwort = await programmTun('aktualisierung', 'modus', { modus }).catch(() => ({}));
      zeigenMit(antwort.modus ? antwort : stand);
      platz.querySelector('.aktualisierung-modus .ist-an')?.focus();
    }), el('p', { text: stand.datenschutz }));
  };
  programmLesen('aktualisierung').then((stand) => {
    if (stand.paket) zeigenMit(stand);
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
    stand = await programmTun('aktualisierung', 'beim_start');
  } catch {
    return;
  }
  if (!stand.paket || !stand.ansagen) return;
  await bestaetigt;
  programmTun('aktualisierung', 'angesagt', { nummer: stand.ansagen }).catch(() => {});
  dialogFenster({
    titel: t('Fassung {nummer} ist da', { nummer: stand.ansagen }),
    zeichen: 'einstellungen',
    klasse: '.einstellungen',
    inhalt: (schliessen) => {
      const platz = el('div.einrichtung.aktualisierung');
      zeigen(platz, stand);
      return [
        platz,
        el('p', { text: t('Dasselbe steht in den Einstellungen, beim Zahnrad oben rechts.') }),
        el('div.einstellungen-knoepfe', {}, [el('button.knopf', {
          type: 'button', text: t('Schliessen'), on: { click: schliessen },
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
    platz.replaceChildren(el('p', { text: stand.satz }));
    return;
  }
  const tun = (tat, rumpf, wartend) => handeln(platz, tat, rumpf, wartend);
  // replaceChildren schriebe ein null als Text hin: was fehlt, fällt weg.
  platz.replaceChildren(...[
    modusEintrag(stand, (modus) => tun('modus', { modus })),
    el('p', { text: stand.datenschutz }),
    ...stand.saetze.map((satz) => el('p', { text: satz })),
    stand.paket_neu ? el('p', {}, [el('a', {
      href: stand.freigaben, target: '_blank', rel: 'noopener noreferrer',
      text: t('Zur Seite der Freigaben'),
    })]) : null,
    ...stand.neu.map(neuIn),
    el('div.einstellungen-knoepfe', {}, [
      el('button.knopf', {
        type: 'button', text: t('Jetzt prüfen'),
        on: { click: () => tun('pruefen', {}, t('Frage GitHub …')) },
      }),
      stand.holen ? el('button.knopf.knopf-haupt', {
        type: 'button', text: t('Fassung {nummer} holen', { nummer: stand.holen }),
        on: {
          click: () => tun('holen', { nummer: stand.holen },
            t('Hole Fassung {nummer} …', { nummer: stand.holen })),
        },
      }) : null,
    ]),
    stand.fassungen.length > 1 ? el('div.einrichtung-eintrag', {}, [
      el('span', { text: t('Beim nächsten Start') }),
      wahlSchalter({
        werte: stand.fassungen.map(({ fassung, name }) => ({ wert: fassung, beschriftung: name })),
        gewaehlt: stand.startet,
        setzen: (nummer) => tun('waehlen', { nummer }),
        titel: t('Welche Fassung im Paket beim nächsten Start läuft'),
        klasse: '.aktualisierung-start',
      }),
    ]) : null,
    meldung ? el(`p.einrichtung-meldung${meldung.falsch ? '.einrichtung-falsch' : ''}`, {
      text: meldung.text,
    }) : null,
  ].filter(Boolean));
}

/**
 * Der Schalter in einer Zeile, darunter, was die gewählte Stellung bewirkt
 * -- beides, wie der Stand es sagt (`modi`).
 */
function modusEintrag(stand, setzen) {
  return el('div.einrichtung-eintrag', {}, [
    el('span', { text: t('Neue Fassungen') }),
    wahlSchalter({
      werte: stand.modi,
      gewaehlt: stand.modus,
      setzen,
      titel: t('Ob das Programm neue Fassungen von selbst holt, nur ansagt oder nie nach ihnen fragt'),
      klasse: '.aktualisierung-modus',
    }),
    el('p', { text: stellung(stand.modi, stand.modus).titel }),
  ]);
}

/**
 * «Neu in Fassung 1.3:» mit ihren Sätzen -- in der Sprache der Seite, sonst
 * deutsch; das Programm schickt alle, die die Freigabe hat.
 */
function neuIn({ fassung, saetze: jeSprache }) {
  const saetze = jeSprache[SPRACHE] ?? jeSprache.de ?? [];
  return el('div.aktualisierung-neu', {}, [
    el('p', { text: t('Neu in Fassung {fassung}:', { fassung }) }),
    saetze.length
      ? el('ul', {}, saetze.map((satz) => el('li', { text: satz })))
      : el('p', { text: t('Was sie neu bringt, steht auf der Seite der Freigaben.') }),
  ]);
}

/**
 * Tut `tat` mit `rumpf` und zeigt, was es bewirkt hat -- auch, wenn es nicht
 * ging. Dauert es, steht `wartend` da, und die Knöpfe ruhen.
 */
async function handeln(platz, tat, rumpf, wartend = null) {
  if (wartend) {
    platz.querySelectorAll('button').forEach((knopf) => { knopf.disabled = true; });
    platz.append(el('p.einrichtung-meldung', { text: wartend }));
  }
  let antwort;
  try {
    antwort = await programmTun('aktualisierung', tat, rumpf);
  } catch (fehler) {
    antwort = { fehler: t('Das Programm antwortet nicht: {fehler}', { fehler: fehler.message }) };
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
  if (tat === 'modus') wo = '.aktualisierung-modus .ist-an';
  if (tat === 'waehlen') wo = '.aktualisierung-start .ist-an';
  platz.querySelector(wo)?.focus();
}
