/**
 * setzung.js -- Mittlere Tafel: Eingaben einer Setzungsberechnung.
 *
 * Von oben nach unten:
 *
 *     Setzung    Bezeichnung und Beschreibung
 *     Eingaben   je eine Kachel mit Sinnbild und dem Wichtigsten
 *                (Benutzer, 2026-11-25), ein Klick öffnet ihr Fenster:
 *                Fundament -- Rechteck oder, seit 2026-12-18, Streifen --,
 *                Pressung in der Sohle, die Schichten von der
 *                Sohle an nach unten -- Dicke und Boden, ein Material
 *                mit seinen M_E-Werten (seit 2026-12-18) --, Nachweis
 *
 * Gerechnet wird nichts: die Setzung steht rechts in der Zusammenfassung und
 * im Bild der Situation unter «Diagramme». Einheiten und Grenzen kommen aus
 * dem Katalog (`katalog.felder`), wie beim Grundbruch -- und ebenso die
 * Kacheln und die Spalten der Schichten mit Feldern, Zeichen und Hinweisen:
 * die Gruppen der Herleitung (`katalog.vorgaben`,
 * opencivil/geotechnik/setzung.py). Bis 2026-11-20 standen sie hier ein
 * zweites Mal.
 */

import {
  beschreibung, feld, materialFehlt, materialliste, panel, wahlSchalter,
} from './bausteine.js';
import { bezeichnung, eingabegruppen, vorgabefelder, vorgabetitel } from './maske.js';
import { el, zahlfeld } from './dom.js';
import { fallkopf, fallzeile, schichtKnopf } from './faelle.js';
import {
  gruppenkapitel, kapitelFenster, kapitelPanel, standOhne, zeilenstand,
} from './kapitel.js';
import { t } from './sprache.js';
import { eintragAendern, feldangabe, katalog, stellungWort } from './zustand.js';

const HILFE = {
  fundament: {
    zeilen: [
      ['B, L', t('die Seiten der Lastfläche')],
      [t('Streifen', {}, 'fundament'), t('so lang, dass die Enden nicht zählen: ohne L, der Einflussfaktor der Eckformel mit a → ∞ (Kap. 3.5)')],
      [t('starr'), t('gerechnet im Punkt K, 0.13 L und 0.13 B von einer Ecke (Bild 8.15): die '
        + 'mittlere Setzung')],
      [t('schlaff'), t('gerechnet unter der Mitte: die grösste Setzung (Kap. 8.10)')],
    ],
  },
  pressung: {
    zeilen: [
      ['q_W', t('Pressung aus Wiederbelastung: bis zu der Spannung, die der Boden schon '
        + 'getragen hat – etwa bis zum Gewicht des Aushubs')],
      ['q_E', t('Pressung aus Erstbelastung: was darüber hinausgeht')],
    ],
  },
  nachweis: {
    zeilen: [
      ['s_zul', t('je Bauwerk festzulegen, eine allgemeine Zahl gibt es nicht (SIA 267:2013, 8.5.4.1; Kap. 8.12)')],
      ['Δz_max', t('jede Schicht wird in gleich dicke Teilschichten geteilt, höchstens so dick')],
    ],
    formel: 's ≤ s_zul',
  },
  schichten: {
    zeilen: [
      [t('Folge'), t('von der Sohle an nach unten; unter der letzten gilt der Baugrund als '
        + 'unzusammendrückbar')],
      [t('Boden'), t('je Schicht ein Boden aus den Materialien: seine M_E-Werte gelten für die '
        + 'Schicht')],
      ['M_E', t('Modul der Erstbelastung – rechnet mit q_E')],
      ["M'_E", t('Modul der Wiederbelastung – rechnet mit q_W; grob das 8- bis 10-Fache von M_E (Kap. 5.3)')],
    ],
    formel: "Δs = J·q_W·Δz / M'_E + J·q_E·Δz / M_E",
  },
};

function kopfPanel(s) {
  const aendern = (veraenderer) => eintragAendern(s.kennung, veraenderer);
  return panel({ schluessel: 'setzung/Situation', titel: t('Setzung') }, [
    el('div.unterkapitel', {}, [bezeichnung(s, aendern), beschreibung(s, aendern)]),
  ]);
}

function schichtZeile(s, i) {
  const schicht = s.schichten[i];
  const aendern = (veraenderer) => eintragAendern(s.kennung, (x) => veraenderer(x.schichten[i]));
  return fallzeile({
    fall: schicht, aendern, nameTitel: t('Bezeichnung der Schicht'),
    vorn: el('span.schicht-nummer', {
      text: String(i + 1), title: t('{nummer}. Schicht unter der Sohle', { nummer: i + 1 }),
    }),
    zahlen: [...vorgabefelder('schicht', schicht).map((f) => zahlfeld({
      wert: schicht[f.feld], schritt: f.schritt, angabe: feldangabe('schicht', f.feld),
      titel: vorgabetitel(f), beiAenderung: (v) => aendern((x) => { x[f.feld] = v; }),
    })), materialliste({
      angabe: feldangabe('schicht', 'boden'), gewaehlt: schicht.boden,
      titel: t('Der Boden der Schicht – seine M_E-Werte gelten für sie'),
      setzen: (w) => aendern((x) => { x.boden = w; }),
    })],
    entfernenTitel: t('Schicht entfernen'),
    entfernen: () => eintragAendern(s.kennung, (x) => { x.schichten.splice(i, 1); }),
  });
}

/** Die Schichten: je eine Zeile, von der Sohle an nach unten. */
const SCHICHTEN = {
  schluessel: 'schichten',
  name: t('Schichten'), titel: t('Schichten'),
  hilfe: HILFE.schichten,
  inhalt: (s) => [el('div.unterkapitel', {}, [
    // Je Spalte ein Feld der Vorgaben: sein Zeichen und die Einheit des Kerns, «d [m]»;
    // zuletzt der Boden.
    s.schichten.length
      ? fallkopf([...vorgabefelder('schicht', s.schichten[0])
        .map((f) => [f.zeichen, feldangabe('schicht', f.feld).einheit]), t('Boden')])
      : el('div.leer', { text: t('Ohne Schicht keine Setzung.') }),
    ...s.schichten.map((_, i) => schichtZeile(s, i)),
    schichtKnopf(s),
  ])],
  // Grau «kein Boden», solange einer Schicht ihr Boden fehlt.
  stand: (s) => standOhne(
    zeilenstand(s.schichten, (n) => t('{n} {n:Schicht|Schichten}', { n }), t('keine Schicht')),
    s.schichten.map((x) => materialFehlt('schicht', x, 'boden')).find(Boolean) || '',
  ),
};

/** Wie die Stellungen der Steifigkeit am Schalter heissen: kurz, der Satz des Kerns steht als Titel daneben. */
const STEIFIGKEIT = { starr: t('starr'), schlaff: t('schlaff') };

/** Die Kacheln: je Gruppe der Vorgaben eine, die Schichten vor dem Nachweis. */
function kapitel(s) {
  const aendern = (veraenderer) => eintragAendern(s.kennung, veraenderer);
  const vorgaben = eingabegruppen('setzung', s, aendern);
  const steifigkeit = katalog('setzung', 'steifigkeiten');
  const formen = katalog('setzung', 'formen');
  const kacheln = [
    gruppenkapitel(vorgaben, 'Fundament', {
      zeichen: 'fundament', werte: ['B', 'L'], hilfe: HILFE.fundament,
      wort: s.form === 'streifen' ? stellungWort(formen, s.form) : '',
      vor: [feld(t('Form'), wahlSchalter({
        werte: formen, gewaehlt: s.form,
        setzen: (w) => aendern((x) => { x.form = w; }),
        titel: t('Rechteck L × B, oder ein Streifen ohne Länge'),
      }), '')],
      nach: [feld(t('Steifigkeit'), wahlSchalter({
        werte: steifigkeit.map((x) => ({
          wert: x.wert, beschriftung: STEIFIGKEIT[x.wert] ?? x.wert, titel: x.beschriftung, zeichen: x.zeichen,
        })),
        gewaehlt: s.steifigkeit,
        setzen: (w) => aendern((x) => { x.steifigkeit = w; }),
        titel: t('Starr: im Punkt K, die mittlere Setzung – schlaff: unter der Mitte, die grösste'),
      }), '')],
    }),
    gruppenkapitel(vorgaben, 'Pressung in der Sohle', {
      zeichen: 'pressung', werte: ['q_W', 'q_E'], hilfe: HILFE.pressung,
    }),
    SCHICHTEN,
    gruppenkapitel(vorgaben, 'Nachweis', {
      zeichen: 'setzung', werte: ['s_zul'], hilfe: HILFE.nachweis,
    }),
  ];
  vorgaben.vollstaendig();
  return [{ titel: '', kapitel: kacheln.filter(Boolean) }];
}

export function setzungEditor(s) {
  return [kopfPanel(s),
    kapitelPanel(s, kapitel(s), { schluessel: 'setzung/Kapitel', titel: t('Eingaben') })];
}

/** Das offene Fenster einer Setzung -- oder null. */
export function setzungFenster(s, schluessel) {
  return kapitelFenster(s, kapitel(s), schluessel);
}
