/**
 * faelle.js -- die Zeile eines Falls, für alle Listen dieselbe.
 *
 * Einwirkungen und Gebrauchsfälle, Verformungsfälle, Knicknachweise,
 * Analysen, die Kombinationen des Grundbruchs, die Lastfälle des
 * gezeichneten Querschnitts und die Schichten unter einer Setzung: jede
 * Liste hat dieselbe Zeile -- oben Schalter,
 * Name und Entfernen, darunter die Zahlen, je unter ihrem Kopf (`fallkopf`).
 * Was eine Liste mehr hat, steht an fester Stelle: neben dem Namen (`oben`,
 * die Zugseite beim Knicken) oder in einer Zeile darunter (`unten`, Werte und
 * Rechenart einer Analyse). Stehen mehr Zahlen da als Spalten (`spalten`),
 * brechen sie um; `schmal` sind die Spalten in einem schmalen Fenster.
 * Unter der Liste steht der Knopf, der sie verlängert
 * (`anfuegenKnopf`), und was er anlegt, heisst wie er.
 *
 * Jede Zelle trägt ihre Klasse, und danach setzt das Stilblatt sie. Bis
 * 2026-10-18 stand die Zeile siebenmal da, und das Stilblatt setzte ihre
 * Zellen nach ihrer Nummer (`:nth-child`, sechzehn Regeln): eine Zelle mehr
 * verschob alle danach.
 */

import { api } from './api.js';
import {
  feld, hakenSchalter, karte, materialFehlt, materialliste, materialwahl, verhaltenSchalter,
} from './bausteine.js';
import { standOhne, zeilenstand } from './kapitel.js';
import {
  eingabezeilen, namensfeld, vorgabefelder, vorgabetitel,
} from './maske.js';
import { el, melden, zahlfeld } from './dom.js';
import { span } from './mathe.js';
import { t } from './sprache.js';
import { eintragAendern, feldangabe, kernTat, naechsterName } from './zustand.js';

/**
 * Eine Zeile. `fall` ist der Eintrag, `aendern(veraenderer)` ändert ihn im
 * Projekt; Schalter und Name gehen darüber -- fehlt `aktiv`, ist der Fall an.
 * `was` heisst der Fall am Schalter («Lastfall wird geführt»), `nameTitel`
 * und `entfernenTitel` sagen, was Name und Kreuz tun. `vorn` steht statt des
 * Schalters da, wo es keinen gibt: die Nummer einer Schicht -- eine Schicht
 * lässt sich nicht ausschalten, ohne dass die darunter nach oben rückten.
 *
 * Mit `nameFest` steht der Name nur da, ohne Feld, und ohne `entfernen`
 * fehlt das Kreuz: die Geschosse eines Gebäudes in der Kachel «Kern» --
 * Name und Folge gehören dort den Geschossen, der Kern wählt nur je eines.
 *
 * Einen Namen, der in seiner Liste schon steht, weist das Namensfeld ab, mit
 * dem Satz des Kerns, wo der andere steht (`eintrag_pruefen` im Dienst) --
 * wo die Namen verschieden sein müssen; die Schichten einer Setzung dürfen
 * gleich heissen. Bis 2026-12-11 sagte das jede Zeile mit `liste`.
 *
 * `spalten` Zahlen stehen nebeneinander, die übrigen darunter. Mit `schmal`
 * sind es in einem Fenster unter 600 px nur so viele (`.bricht-um` im
 * Stilblatt): die sechs Lasten des gezeichneten Querschnitts stehen dann zu
 * dritt, ein Fall von Knicken und Kippen bricht vor den Momenten um.
 */
export function fallzeile({
  fall, aendern, was, nameTitel, zahlen, entfernen = null, entfernenTitel = '',
  oben = null, unten = null, spalten = zahlen.length, schmal = null, klasse = '', vorn = null,
  nameFest = false,
}) {
  const an = vorn !== null || fall.aktiv !== false;
  const schalter = vorn
    || hakenSchalter(an, (wert) => aendern((x) => { x.aktiv = wert; }), was);
  schalter.classList.add('fall-schalter');
  return el(`div.fallzeile${klasse}`, {
    class: `${an ? '' : 'ist-aus'} ${oben ? 'mit-oben' : ''} ${schmal ? 'bricht-um' : ''}`,
    style: spaltenstil(spalten, schmal),
  }, [
    schalter,
    nameFest ? el('span.fall-name', { text: fall.name, title: nameTitel }) : namensfeld({
      wert: fall.name, titel: nameTitel, klasse: '.fall-name',
      setzen: (name) => aendern((x) => { x.name = name; }),
    }),
    oben ? el('div.fall-oben', {}, [oben]) : null,
    el('div.fall-zahlen', {}, zahlen),
    unten ? el('div.fall-unten', {}, unten) : null,
    entfernen ? el('button.weg.fall-weg', { text: '×', title: entfernenTitel, on: { click: entfernen } })
      : null,
  ]);
}

/**
 * Der Kopf über den Zeilen: je Zahlenspalte ihre Beschriftung -- als Text,
 * als Formelzeichen (ein Knoten) oder als Formelzeichen mit Einheit
 * (`['M_{Ed}', 'kNm']`). Ein Formelzeichen bleibt, wie es ist: gross
 * geschrieben würde aus M_y ein M_Y, aus ε ein E und aus l ein L. Dieselben
 * Spalten wie die Zeilen darunter, auch im schmalen Fenster (`schmal`).
 */
export function fallkopf(koepfe, { spalten = koepfe.length, schmal = null } = {}) {
  return el('div.fallzeile.fallkopf', {
    class: schmal ? 'bricht-um' : '', style: spaltenstil(spalten, schmal),
  }, [
    el('div.fall-zahlen', {}, koepfe.map((kopf) => (typeof kopf === 'string'
      ? el('span', { text: kopf })
      : el('span.ist-formel', {}, [Array.isArray(kopf) ? formelkopf(...kopf) : kopf])))),
  ]);
}

/** Wie viele Zahlen nebeneinander stehen -- und im schmalen Fenster, wo es eines gibt. */
function spaltenstil(spalten, schmal) {
  return schmal ? { '--felder': spalten, '--felder-schmal': schmal } : { '--felder': spalten };
}

/**
 * Ein Formelzeichen mit seiner Einheit: «M_Ed [kNm]», das Zeichen gesetzt.
 * Bis 2026-11-19 standen die Köpfe der Platte als Text da und wurden gross
 * geschrieben: «M_ED [KNM]», «L_CR [M]».
 */
export function formelkopf(zeichen, einheit = '') {
  return el('span', {}, [span(zeichen), einheit ? ` [${einheit}]` : '']);
}

/**
 * Der Knopf, der eine Liste verlängert: «+ Schicht».
 *
 * Steht unter der Liste und nicht in der Überschrift: dort ist die Stelle,
 * an der die nächste Zeile erscheint, und ein Knopf gehört dorthin, wo seine
 * Wirkung sichtbar wird. Wächst eine Liste nach oben -- die Geschosse eines
 * Gebäudes, von oben nach unten wie das Gebäude --, steht er darum über ihr.
 * Über die ganze Breite und mit gestricheltem Rand -- man sieht, dass dort
 * noch etwas hinkommt; `titel` sagt, was er mitbringt.
 *
 * Was er anlegt, heisst wie er, mit der kleinsten freien Nummer: «+ Schicht»
 * gibt «Schicht 1», dann «Schicht 2» (Benutzer, 2026-11-20 -- bis dahin gab
 * «+ Einwirkung» eine «Tragsicherheit 1»). `tun` bekommt dafür
 * `name(liste)`. Nur ein Gebrauchsfall heisst nach seiner Art, «Häufig 1»:
 * so will es der Benutzer.
 */
export function anfuegenKnopf(text, tun, { titel = null } = {}) {
  const name = (liste) => naechsterName(text, liste.map((f) => f.name));
  return el('button.knopf-anfuegen', {
    type: 'button', text: `+ ${text}`, title: titel, on: { click: () => tun(name) },
  });
}

/**
 * «+ Schicht» der Setzung und des Pfahls: der Kern legt sie an, unten, mit
 * dem ersten Boden des Projekts (`schicht_anlegen` im Dienst) -- so wählt
 * eine neue Schicht schon einen Boden. Bis 2026-12-18 legte die Seite sie
 * selbst an, aus der Vorlage des Katalogs.
 */
export function schichtKnopf(eintrag) {
  return anfuegenKnopf(t('Schicht'), () => kernTat((p) => api.schichtAnlegen(p, eintrag.kennung))
    .catch((fehler) => melden(t('Nicht angelegt: {meldung}', { meldung: fehler.message }), true)));
}

/** Wie `aendern` eines Eintrags, aber für seine Schicht `i`. */
const schichtAenderer = (eintrag, i) => (veraenderer) => eintragAendern(eintrag.kennung,
  (x) => veraenderer(x.schichten[i]));

/** Die Schicht `i` löschen. */
const schichtWeg = (eintrag, i) => () => eintragAendern(eintrag.kennung, (x) => { x.schichten.splice(i, 1); });

/** Der Stand einer Kachel der Schichten -- grau «kein Boden», solange einer Schicht ihr Boden fehlt. */
const schichtenstand = (klasse) => (e) => standOhne(
  zeilenstand(e.schichten, (n) => t('{n} {n:Schicht|Schichten}', { n }), t('keine Schicht')),
  e.schichten.map((x) => materialFehlt(klasse, x, 'boden')).find(Boolean) || '',
);

/**
 * Die Kachel der Schichten in Zeilen -- Setzung, Fundament: je Schicht ihre
 * Nummer, die Felder der Vorgaben, im Kopf je Spalte sein Zeichen und die
 * Einheit des Kerns («d [m]»), zuletzt der Boden. Was je App anders heisst:
 * `titel`, `leer` ohne Schicht, `nummer(n)` als Titel der Nummer und
 * `boden` als Titel der Wahl des Bodens.
 */
export function schichtzeilen({ titel, hilfe, leer, nummer, boden }) {
  const zeile = (e, i) => {
    const schicht = e.schichten[i];
    const aendern = schichtAenderer(e, i);
    return fallzeile({
      fall: schicht, aendern, nameTitel: t('Bezeichnung der Schicht'),
      vorn: el('span.schicht-nummer', { text: String(i + 1), title: nummer(i + 1) }),
      zahlen: [...vorgabefelder('schicht', schicht).map((f) => zahlfeld({
        wert: schicht[f.feld], schritt: f.schritt, angabe: feldangabe('schicht', f.feld),
        titel: vorgabetitel(f), beiAenderung: (v) => aendern((x) => { x[f.feld] = v; }),
      })), materialliste({
        angabe: feldangabe('schicht', 'boden'), gewaehlt: schicht.boden, titel: boden,
        setzen: (w) => aendern((x) => { x.boden = w; }),
      })],
      entfernenTitel: t('Schicht entfernen'),
      entfernen: schichtWeg(e, i),
    });
  };
  return {
    schluessel: 'schichten',
    name: t('Schichten'), titel,
    hilfe,
    inhalt: (e) => [el('div.unterkapitel', {}, [
      e.schichten.length
        ? fallkopf([...vorgabefelder('schicht', e.schichten[0])
          .map((f) => [f.zeichen, feldangabe('schicht', f.feld).einheit]), t('Boden')])
        : el('div.leer', { text: leer }),
      ...e.schichten.map((_, i) => zeile(e, i)),
      schichtKnopf(e),
    ])],
    stand: schichtenstand('schicht'),
  };
}

/**
 * Die Kachel der Schichten als Karten -- Pfahl, Erddruck: je Schicht ihre
 * Bezeichnung und die Zahlen der Klasse `klasse`, die ihre Stellungen lesen
 * (`eingabezeilen`), nach der Gruppe «Schicht» ihr Boden (Titel `boden`)
 * und wie er trägt; `dazu(schicht, aendern)` gibt, was in weitere Gruppen
 * kommt. Über den Karten, was `oben(eintrag)` gibt.
 */
export function schichtkarten({ klasse, hilfe, boden, oben, dazu = () => ({}) }) {
  const schichtkarte = (e, i) => {
    const s = e.schichten[i];
    const aendern = schichtAenderer(e, i);
    const weg = el('button.weg', { text: '×', title: t('Schicht entfernen'), on: { click: schichtWeg(e, i) } });
    const wahl = materialwahl(klasse, s, 'boden', {
      text: t('Boden'), titel: boden, setzen: (w) => aendern((x) => { x.boden = w; }),
    });
    return karte(t('Schicht {nr}', { nr: i + 1 }), [
      feld(t('Bezeichnung'), namensfeld({
        wert: s.name, setzen: (name) => aendern((x) => { x.name = name; }),
      })),
      ...eingabezeilen(klasse, s, aendern, {
        dazu: {
          Schicht: {
            nach: [wahl.zeile, feld(t('Verhalten'), verhaltenSchalter(s.verhalten,
              (w) => aendern((x) => { x.verhalten = w; })), '')],
          },
          ...dazu(s, aendern),
        },
      }),
    ], { zusatz: weg });
  };
  return {
    schluessel: 'schichten',
    name: t('Schichten'), titel: t('Schichten'),
    hilfe,
    inhalt: (e) => [
      ...oben(e),
      ...e.schichten.map((_, i) => schichtkarte(e, i)),
      el('div.unterkapitel', {}, [schichtKnopf(e)]),
    ].filter(Boolean),
    stand: schichtenstand(klasse),
  };
}
