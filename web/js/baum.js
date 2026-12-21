/**
 * baum.js -- Linke Tafel: die Apps und die Bestandteile des Projekts.
 *
 * Oben je App ein Knopf mit Zeichen, wie die Kapitel einer Platte in der
 * Mitte (Benutzer, 2026-10-15), nach Bereichen (`BEREICHE`, apps.js). Darunter steht
 * die Liste der gewählten App, mit «+» zum Anlegen -- bei den Materialien je
 * eine für Beton und Betonstahl. Darüber, zuoberst in der Tafel, der Name des
 * gezeigten Projekts (index.html) und die Reiter aller Projekte (projekte.js).
 *
 * Zuoberst in jeder Liste ausser den Materialien steht die Sandbox, golden
 * (Benutzer, 2026-11-20): zum Ausprobieren, mit ↺ statt ×. Zuunterst, was
 * ein Fundament an Grundbruch und Setzung bindet (seit 2026-12-18): woher
 * es kommt statt seines Kurztexts, mit ↗ zum Fundament statt ×.
 *
 * Beim Löschen eines Materials wird geprüft, ob eine Platte,
 * eine Querschnittsanalyse oder ein Balkensystem es noch braucht -- und beim
 * Löschen einer Platte oder Analyse, ob ein Balkensystem ihren Querschnitt
 * nimmt. Sonst wäre die Beschreibung anschliessend widersprüchlich, und der
 * Rechenkern müsste einen Fehler melden, den die Oberfläche hätte verhindern
 * können.
 *
 * Was eine App zeigt und wie ihre Einträge entstehen und weggehen, steht in
 * ihrer Zeile (apps.js); hier wird nur gezeichnet.
 */

import { appVon, BEREICHE } from './apps.js';
import { el, ersetzen } from './dom.js';
import { istVerfehlt, standpunkt } from './projektstand.js';
import { sinnbild } from './sinnbilder.js';
import { t } from './sprache.js';
import {
  appWaehlen, gebundenVon, gewaehlteApp, istSandbox, panelUmschalten, waehlen, zeigen, zustand,
} from './zustand.js';

// ===========================================================================
// Bausteine
// ===========================================================================

/** Ein Bereich: sein Name, der ihn auf- und zuklappt, darunter seine Apps. */
function bereichZeichnen({ bereich, titel, apps }, p, gewaehlt) {
  const schluessel = `apps/${bereich}`;
  const zu = zustand.zugeklappt.has(schluessel);
  const kopf = el('button', {
    type: 'button',
    'aria-expanded': String(!zu),
    on: {
      click: () => {
        const jetztZu = panelUmschalten(schluessel);
        teil.classList.toggle('ist-zu', jetztZu);
        kopf.setAttribute('aria-expanded', String(!jetztZu));
      },
    },
  }, [el('span.pfeil', { text: '▼' }), titel]);
  const teil = el('section', { class: zu ? 'ist-zu' : '' }, [
    el('h3', {}, [kopf]),
    el('div.kacheln', {}, apps.map((a) => appKnopf(a, p, a === gewaehlt))),
  ]);
  return teil;
}

/**
 * Ein Knopf je App. Das Zeichen ist blau, sobald es darin etwas gibt -- wie
 * bei den Kapiteln einer Platte, die etwas rechnen; die gewählte App trägt
 * dazu Grund und Rand der Auswahl. Auf dem Knopf steht nur die Zahl ihrer
 * Einträge, «1 Querschnittsanalyse» passte nicht hinein. Die Sandbox zählt
 * nicht: sie steht in jeder App, und jedes Zeichen sagte sonst «hier gibt es
 * etwas». Neben der Zahl steht ein roter Punkt, wo ein Eintrag nicht aufgeht;
 * die Zahl selbst rot läse sich wie «7 Fehler».
 */
function appKnopf(a, p, gewaehlt) {
  const eintraege = a.gruppen(p).flatMap((g) => g.eintraege);
  const zahl = eigene(eintraege);
  const verfehlt = eintraege.some((e) => !istSandbox(e.kennung) && istVerfehlt(e.kennung));
  return el('button.kachel.app-kachel', {
    type: 'button', 'aria-pressed': String(gewaehlt),
    class: `${gewaehlt ? 'ist-gewaehlt' : ''} ${zahl ? 'ist-an' : ''}`,
    title: a.knopf.replace(/\u00AD/g, ''),
    on: { click: () => appWaehlen(a.app, eintraege) },
  }, [
    sinnbild(a.zeichen),
    el('span.kachel-name', { text: a.knopf }),
    el('span.kachel-stand', {}, [
      verfehlt ? el('span.standpunkt.ist-verfehlt', { title: t('Etwas darin ist nicht erfüllt oder falsch') }) : null,
      String(zahl),
    ]),
  ]);
}

/**
 * Eine Liste unter den Knöpfen: Titel, Zahl und «+», darunter die Einträge.
 * Die Zahl ohne die Sandbox, wie auf dem Knopf der App.
 */
function liste(a, { titel, eintraege, plus, leer }) {
  return el('div.baum-gruppe', {}, [
    el('div.baum-kopf', {}, [
      el('span.titel', { text: titel }),
      el('span.zaehler', { text: String(eigene(eintraege)) }),
      el('span.werkzeuge', {}, [el('button.knopf.knopf-zart', {
        text: '+', title: plus.titel, on: { click: plus.tun },
      })]),
    ]),
    el('div.baum-koerper', {},
      eintraege.length ? eintraege.map((e) => eintrag(a, e)) : [el('div.leer-zeile', { text: leer })]),
  ]);
}

/**
 * Ein Eintrag: wie es um ihn steht (`standpunkt`), sein Name, beim Material ob es eine Normsorte ist, rechts sein
 * Kurztext. Die Sandbox trägt ↺ statt × -- sie lässt sich zurücksetzen, nicht
 * löschen. Ein gebundener Eintrag sagt statt des Kurztexts, woher er kommt,
 * und trägt ↗ zu dem, der ihn bindet: löschen lässt er sich nicht.
 */
function eintrag(a, e) {
  const aktiv = zustand.auswahl?.art === a.app && zustand.auswahl.kennung === e.kennung;
  const sandbox = istSandbox(e.kennung);
  const von = gebundenVon(e.kennung);
  let rechts = knopf('×', t('Entfernen'), () => a.loeschen(e), '.knopf-gefahr');
  if (von) rechts = knopf('↗', t('Zum Fundament «{name}»', { name: von.name }), () => zeigen(von.kennung));
  else if (sandbox) rechts = knopf('↺', t('Zurücksetzen – die Sandbox beginnt neu'), () => a.zuruecksetzen(e));
  let titel = a.name(e);
  if (von) titel = von.herkunft;
  else if (sandbox) titel = t('Zum Ausprobieren – nicht im Bericht, nach jedem Laden der Seite neu');
  const kurz = von ? von.marke : a.kurztext(e);
  return el('div.baum-eintrag', {
    class: `${aktiv ? 'ist-aktiv' : ''} ${sandbox ? 'ist-sandbox' : ''} ${von ? 'ist-gebunden' : ''}`,
    on: { click: () => waehlen({ art: a.app, kennung: e.kennung }) },
  }, [
    standpunkt(e.kennung),
    el('div.beschrieb', {}, [
      el('div.name', { text: a.name(e), title: titel }),
      el('div.art', { text: kurz, title: kurz }),
    ]),
    a.marke?.(e) ?? null,
    knopf('⧉', sandbox || von ? t('Kopieren – die Kopie ist ein gewöhnlicher Eintrag') : t('Kopieren'),
      () => a.kopieren(e)),
    rechts,
  ]);
}

/** Wie viele Einträge einer Liste zum Projekt gehören -- alle ausser der Sandbox. */
const eigene = (eintraege) => eintraege.filter((e) => !istSandbox(e.kennung)).length;

/** Ein kleiner Knopf am Eintrag -- sein Klick wählt den Eintrag nicht. */
function knopf(text, title, tun, klasse = '') {
  return el(`button.knopf.knopf-zart${klasse}`, {
    text, title,
    on: {
      click: (ereignis) => {
        ereignis.stopPropagation();
        tun();
      },
    },
  });
}

// ===========================================================================

/**
 * Zeichnet die linke Tafel: die Knöpfe der Apps in `knoepfe`, die Listen der
 * gewählten darunter in `behaelter` -- beim Material eine je Art.
 */
export function baumZeichnen(knoepfe, behaelter) {
  const p = zustand.projekt;
  if (!p) {
    ersetzen(knoepfe);
    return ersetzen(behaelter, el('div.leer', { text: t('Projekt wird geladen …') }));
  }
  const gewaehlt = appVon(gewaehlteApp());
  ersetzen(knoepfe, ...BEREICHE.map((b) => bereichZeichnen(b, p, gewaehlt)));
  return ersetzen(behaelter, ...gewaehlt.gruppen(p).map((g) => liste(gewaehlt, g)));
}
