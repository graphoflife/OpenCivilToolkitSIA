/**
 * maske.js -- die Felder einer Maske, die der Kern vorgibt und prüft.
 *
 * Die Zeilen einer Maske aus den Vorgaben des Kerns (`katalog.vorgaben`,
 * opencivil/core/vorgaben.py): je Feld die Beschriftung mit dem Zeichen,
 * Einheit und Grenzen, und welche Felder gelten, nach den Wahlen des
 * Eintrags. Dazu das Namensfeld eines Eintrags und die Änderung, die erst
 * gilt, wenn der Kern sie nimmt (`geprueftTun`) -- jedes Zahlen- und
 * Namensfeld fragt so. Bis 2026-12-11 stand das in bausteine.js, bei den
 * Bedienteilen, die vom Kern nichts wissen müssen.
 */

import { api } from './api.js';
import { beschreibung, erklaerung, feld, panel } from './bausteine.js';
import { el, melden, zahlfeld } from './dom.js';
import { span } from './mathe.js';
import { t } from './sprache.js';
import {
  eintragAendern, feldangabe, istSandbox, katalog, vormerken, zustand,
} from './zustand.js';

/**
 * Die Zeilen einer Maske aus den Vorgaben des Kerns (`katalog.vorgaben`,
 * opencivil/core/vorgaben.py), eine nach der anderen -- für einen Eintrag,
 * der schon seine Karte hat, etwa eine Schicht des Pfahls: je Feld eine
 * Zeile, die kurze Beschriftung mit dem Zeichen, darüber im Titel die
 * Beschreibung, der Hinweis und die Normstelle. Welche Felder eine Gruppe
 * hat, richtet sich nach den Wahlen des Eintrags, die sie nennt. `klasse`
 * ist der Name der Klasse im Katalog, `aendern(veraenderer)` schreibt.
 *
 * Die Gruppen sagen hier nur, wohin `dazu` Teile der Maske setzt, vor oder
 * hinter ihre Felder: `{ Festigkeit: { vor: [...], nach: [...] } }`, nach
 * dem Schlüssel der Gruppe -- ihrem Titel auf Deutsch, in jeder Sprache
 * derselbe. Einen Schlüssel, den es nicht gibt, meldet es, statt die Teile
 * still zu verlieren.
 */
export function eingabezeilen(klasse, eintrag, aendern, { dazu = {} } = {}) {
  const gruppen = katalog('vorgaben', klasse);
  for (const schluessel of Object.keys(dazu)) {
    if (!gruppen.some((g) => g.schluessel === schluessel)) throw keineGruppe(klasse, schluessel);
  }
  return gruppen.flatMap((g) => {
    const { vor = [], nach = [] } = dazu[g.schluessel] || {};
    return [...vor, ...gruppenzeilen(klasse, eintrag, g, aendern, null), ...nach];
  }).filter(Boolean);
}

/**
 * Die Gruppen der Vorgaben einzeln, für eine Maske, die sie auf ihre
 * Kacheln verteilt (`gruppenkapitel` in kapitel.js), je nach ihrem
 * Schlüssel: `titel(schluessel)` gibt den Titel einer Gruppe in der Sprache
 * der Seite, `zeilen(schluessel)` ihre Zeilen, `werte(schluessel, felder)`
 * die Werte der Felder `felder` daraus für ihre Kachel, `vollstaendig()`
 * meldet jede Gruppe, nach der die Maske nicht fragte -- eine neue Gruppe
 * des Kerns fehlte sonst still. `gelesen`, wo es eine solche Menge gibt,
 * lässt nur die Felder stehen, die der Nachweis liest.
 */
export function eingabegruppen(klasse, eintrag, aendern, { gelesen = null } = {}) {
  const gruppen = new Map(katalog('vorgaben', klasse).map((g) => [g.schluessel, g]));
  const gefragt = new Set();
  const gruppe = (schluessel) => {
    if (!gruppen.has(schluessel)) throw keineGruppe(klasse, schluessel);
    gefragt.add(schluessel);
    return gruppen.get(schluessel);
  };
  return {
    titel: (schluessel) => gruppe(schluessel).titel,
    zeilen: (schluessel) => gruppenzeilen(klasse, eintrag, gruppe(schluessel), aendern, gelesen),
    /**
     * Je Feld aus `felder`, das gilt und gelesen wird, sein Zeichen, der
     * Wert, der gilt (`vorgabewert`), und die Einheit des Kerns -- in der
     * Folge der Gruppe.
     */
    werte: (schluessel, felder) => felderDer(gruppe(schluessel), eintrag)
      .filter((f) => felder.includes(f.feld) && (!gelesen || gelesen.has(f.feld)))
      .map((f) => ({
        zeichen: f.zeichen, wert: vorgabewert(f, eintrag), einheit: feldangabe(klasse, f.feld).einheit || '',
      })),
    vollstaendig() {
      const fehlt = [...gruppen.keys()].filter((schluessel) => !gefragt.has(schluessel));
      if (fehlt.length) {
        throw new Error(`Die Maske von «${klasse}» zeigt die Vorgaben «${fehlt.join('», «')}» nirgends.`);
      }
    },
  };
}

function keineGruppe(klasse, schluessel) {
  return new Error(`Unter den Vorgaben von «${klasse}» gibt es keine Gruppe «${schluessel}».`);
}

/** Die Zeilen einer Gruppe für einen Eintrag -- mit `gelesen` nur, was der Nachweis liest. */
function gruppenzeilen(klasse, eintrag, g, aendern, gelesen) {
  return felderDer(g, eintrag).filter((f) => !gelesen || gelesen.has(f.feld))
    .map((f) => vorgabezeile(klasse, eintrag, f, aendern));
}

/**
 * Die Felder einer Gruppe der Vorgaben für einen Eintrag -- nach den Wahlen,
 * die sie nennt. Eine Stellung, die die Wahl nicht kennt, kann nur aus einer
 * Datei kommen; die Prüfung des Kerns meldet sie am Ort, und die Gruppe
 * bleibt leer, bis der Schalter eine Stellung hat.
 */
function felderDer(g, eintrag) {
  return g.felder[g.nach.map((n) => eintrag[n]).join('|')] || [];
}

/**
 * Alle Felder der Vorgaben eines Eintrags, über die Gruppen hinweg -- für
 * eine Maske ohne Karten, etwa eine Zeile je Schicht. Mit `gruppe`, dem
 * Schlüssel einer Gruppe, nur ihre Felder: ein Geschoss hat seine Lasten
 * unter «Geschosse» und sein η_EI unter «Kern».
 */
export function vorgabefelder(klasse, eintrag, gruppe = null) {
  return katalog('vorgaben', klasse).filter((g) => gruppe === null || g.schluessel === gruppe)
    .flatMap((g) => felderDer(g, eintrag));
}

/** Der Titel über einem Feld der Vorgaben: Beschreibung und Hinweis, dahinter die Normstelle. */
export function vorgabetitel(f) {
  return [f.beschreibung, f.hinweis].filter(Boolean).join(' – ') + (f.referenz ? ` (${f.referenz})` : '');
}

/**
 * Der Titel einer Spalte von Fällen der Klasse `klasse`: was sie ist, in der
 * Einheit ihres Feldes, und wie sie gemeint ist -- «Druckkraft in kN –
 * negativ».
 */
export function spaltentitel(klasse, s) {
  return vorgabetitel({ ...s, beschreibung: `${s.beschreibung} in ${feldangabe(klasse, s.feld).einheit}` });
}

/**
 * Die Zahl eines Feldes der Vorgaben, die gilt: die des Eintrags -- oder,
 * legen die Wahlen sie fest (`fest`, opencivil/core/vorgaben.py), ihre
 * Grenze, etwa η_a aus der Grundlage eines Pfahls.
 */
function vorgabewert(f, eintrag) {
  return f.fest ? f.bis : eintrag[f.feld];
}

/**
 * Ein Feld der Vorgaben als Zeile: die Beschriftung mit dem Zeichen, Einheit
 * und Grenzen aus dem Katalog (`katalog.felder[klasse]`) -- in welcher
 * Einheit der Kern eine Zahl meint, steht an ihrem Feld im Kern und nur dort.
 * Begrenzen die Wahlen die Zahl enger (`bis`), gehen die Pfeile nur bis
 * dahin, und eine grössere weist der Kern mit seiner Regel ab; legen sie sie
 * fest, steht sie grau da.
 */
function vorgabezeile(klasse, eintrag, f, aendern) {
  const angabe = feldangabe(klasse, f.feld);
  const titel = vorgabetitel(f);
  const einheit = angabe.einheit || '';
  return feld([`${f.beschriftung} `, span(f.zeichen)], zahlfeld({
    wert: vorgabewert(f, eintrag), schritt: f.schritt, titel, readonly: f.fest, angabe, max: f.bis,
    beiAenderung: (v) => aendern((x) => { x[f.feld] = v; }),
  }), f.hilfe ? el('span', {}, [einheit, ' ', erklaerung(f.hilfe)]) : einheit, titel);
}

/**
 * Tut `tat`, wenn der Kern nimmt, was sie an den Einträgen ändert -- sonst
 * der Satz, warum nicht, und sie unterbleibt. Gefragt wird je Eintrag, den
 * sie ändert (`vormerken` in zustand.js; `eintrag_pruefen` im Dienst), mit
 * denselben Regeln wie vor dem Rechnen: eine Zahl ausserhalb ihres
 * Bereichs, α_min über α_max, eine Platte, die Überdeckung und Stäbe nicht
 * fasst, ein Fall, dessen Name in seiner Liste schon steht. Jedes Zahlen-
 * und Namensfeld fragt so (`eingabenPruefen` in dom.js).
 *
 * Antwortet der Kern nicht, gilt die Änderung: vor dem Rechnen prüft er
 * ohnehin. Ist inzwischen ein anderes Projekt da, unterbleibt sie still --
 * das Feld, das sie wollte, gibt es nicht mehr.
 */
export async function geprueftTun(tat) {
  const aenderungen = vormerken(tat);
  if (!aenderungen) return '';
  const projekt = zustand.projekt;
  const gruende = await Promise.all(aenderungen
    .filter(({ alt, neu }) => JSON.stringify(alt) !== JSON.stringify(neu))
    .map(({ liste, alt, neu }) => api.eintragPruefen(liste, alt, neu).then((a) => a.grund, () => '')));
  const grund = gruende.find(Boolean);
  if (grund) return grund;
  if (zustand.projekt === projekt) tat();
  return '';
}

/**
 * Das Feld für den Namen eines Eintrags -- eines Bauteils, eines Lastfalls,
 * einer Schicht, eines Materials. Leer nimmt es nicht an: es sagt es und
 * behält den bisherigen (Benutzer, 2026-11-19: die Bedienung erklärt sich
 * selbst). Bis dahin galt ein leerer Name: bei den meisten Bauteilen hielt
 * er das ganze Projekt an, ein Lastfall ohne Namen liess sein Diagramm
 * ewig «wird gerechnet» sagen.
 *
 * Was getippt ist, gilt, wie getippt. `pruefen` sagt, was ein Name sonst
 * nicht sein darf, und gibt den Grund zurück -- leer heisst: er darf; auch
 * als Versprechen, wenn erst der Kern es weiss (ein Fallname, `fallzeile`).
 * Gleiche Namen von Bauteilen meldet der Kern beim Eintrag, der sie hat.
 */
export function namensfeld({
  wert, setzen, titel, klasse = '', gesperrt = false, pruefen = () => '',
}) {
  return el(`input${klasse}`, {
    type: 'text', value: wert ?? '', title: titel, disabled: gesperrt,
    on: { change: (e) => nameUebernehmen(e.target, wert ?? '', { pruefen, setzen }) },
  });
}

/**
 * Was ein Namensfeld tut, wenn ein Name getippt ist: ihn mit `setzen`
 * übernehmen, wenn er darf -- sonst sagen, warum nicht, und `bisher` wieder
 * hinschreiben. Auch für ein Feld, das bleibt, statt neu gezeichnet zu
 * werden: den Namen des Projekts (index.html).
 */
export async function nameUebernehmen(feld, bisher, { pruefen = () => '', setzen }) {
  const name = feld.value;
  const grund = name.trim() ? (await pruefen(name)) || (await geprueftTun(() => setzen(name)))
    : t('Ein Name kann nicht leer sein');
  if (!grund) return;
  melden(t('{grund}: «{bisher}» bleibt.', { grund, bisher }), true);
  feld.value = bisher;
}

/**
 * Die Bezeichnung eines Eintrags einer App: `aendern` ändert ihn, `hilfe`
 * steht daneben. Bei der Sandbox gesperrt (`sandboxName`).
 */
export function bezeichnung(eintrag, aendern, hilfe) {
  return feld(t('Bezeichnung'), namensfeld({
    wert: eintrag.name, setzen: (name) => aendern((x) => { x.name = name; }), ...sandboxName(eintrag),
  }), hilfe);
}

/**
 * Das Panel oben im Editor eines Bauteils (`kopf`: Schlüssel, Titel …):
 * die Bezeichnung mit `hilfe`, darunter `mitte`, zuletzt die Beschreibung,
 * in einem Unterkapitel. Über einer Zeichnung (`zeichnung`) stehen
 * Bezeichnung und `mitte` frei, im Unterkapitel nur `unten` und die
 * Beschreibung mit ihrem `stil`. `aendern` ändert den Eintrag.
 */
export function kopfPanel(eintrag, kopf, {
  aendern = (veraenderer) => eintragAendern(eintrag.kennung, veraenderer),
  hilfe, mitte = [], zeichnung = false, unten = [], stil,
} = {}) {
  const name = bezeichnung(eintrag, aendern, hilfe);
  const text = beschreibung(eintrag, aendern, { stil });
  return panel(kopf, zeichnung ? [name, ...mitte, el('div.unterkapitel', {}, [...unten, text])]
    : [el('div.unterkapitel', {}, [name, ...mitte, text])]);
}

/**
 * Was das Namensfeld der Sandbox anders macht: es ist gesperrt, und sein
 * Titel sagt warum -- sie heisst immer so (Benutzer, 2026-11-20), und eine
 * Kopie bekommt einen eigenen Namen.
 */
export function sandboxName(eintrag) {
  return istSandbox(eintrag.kennung)
    ? { gesperrt: true, titel: t('Die Sandbox heisst immer so – eine Kopie (⧉) bekommt einen eigenen Namen') }
    : {};
}
