/**
 * kern.js -- Der Rechenkern im Browser, in Python.
 *
 * Startet Pyodide (Python als WebAssembly) mit den Quelldateien aus
 * `opencivil/` und ruft darin `opencivil.web.dienst.bearbeite_json` auf.
 * Das ist derselbe Code, den `python3 start_ui.py` auf dem Rechner ausführt --
 * Zeile für Zeile dieselben Dateien, nicht eine Nachbildung in JavaScript.
 *
 * WARUM DAS SO SEIN MUSS:
 * Ein Werkzeug für Tragwerksnachweise darf nicht zwei Rechenwege haben, die
 * auseinanderdriften können. Gäbe es hier eine JavaScript-Fassung der Formeln,
 * wäre die Frage "welche stimmt?" nie zu beantworten. Also gibt es sie nicht.
 *
 * WAS HIER NICHT PASSIERT:
 * Gerechnet wird nichts, geprüft wird nichts, und keine Formel steht in dieser
 * Datei. Sie schaufelt Zeichenketten hin und her, mehr nicht.
 *
 * EIN EIGENER FADEN:
 * Python läuft in einem Web Worker (`kern_arbeiter.js`). Im selben Faden wie
 * die Oberfläche hielt jeder Aufruf die Seite an -- beim Beispiel für
 * Zehntelsekunden, bei der Dickensuche einer Platte mit allen Nachweisen für
 * bis zu eine halbe Minute. Hier bleibt die Vermittlung: jede Anfrage bekommt
 * eine Nummer, und die Antwort mit derselben Nummer löst ihr Versprechen ein.
 */

import { t } from './sprache.js';

/**
 * Ein Fehler des Kerns: seine Meldung, die Stapelspur und `daten`, die ganze
 * Antwort -- dort steht, was die Seite mehr wissen muss als den Satz, etwa
 * welche Ziele ein Teillauf nicht kennt (`unbekannt`; `DienstFehler` im Kern).
 */
export class KernFehler extends Error {
  constructor(meldung, spur = '', daten = {}) {
    super(meldung);
    this.name = 'KernFehler';
    this.spur = spur;
    this.daten = daten;
  }
}

/**
 * Was der Ladeschirm je Schritt des Starts im Faden sagt -- der Faden nennt
 * nur den Schritt, denn er kennt die Sprache der Seite nicht
 * (kern_arbeiter.js).
 */
const SCHRITTE = {
  python: t('Python wird geladen …'),
  kern: t('Rechenkern wird eingelesen …'),
};

/**
 * Startet Python in einem eigenen Faden und liefert eine Schnittstelle zum
 * Rechendienst, sobald er bereit ist. `modul` ist der Dienst darin: der
 * Rechenkern -- oder die Konsole der App «Python» (`konsole.js`), in einem
 * Faden für sich. Jede Anfrage nennt ihre Sprache, ohne Angabe `sprache`;
 * der Dienst übersetzt am Ausgang, wie über HTTP mit `?sprache=`.
 *
 * @param {(text: string) => void} [fortschritt]  bekommt kurze Standmeldungen
 * @param {{modul?: string, sprache?: string}} [optionen]
 * @returns {Promise<{ruf: Function, beenden: Function, art: string, fassung: string,
 *   zeiten: Object<string, number>}>}  `zeiten`: wann im Faden jeder Schritt des
 *   Starts fertig war, in Millisekunden seit 1970
 */
export function kernStarten(
  fortschritt = () => {}, { modul = 'opencivil.web.dienst', sprache = 'de' } = {},
) {
  // Beide Adressen kommen über die Importtafel in index.html, also mit
  // Versionsmarke. Im Faden gilt die Tafel nicht; die Adresse der
  // Kernquellen bekommt er darum mit der ersten Nachricht.
  const arbeiter = new Worker(import.meta.resolve('./kern_arbeiter.js'), { type: 'module' });
  arbeiter.postMessage({
    art: 'start', quellen: import.meta.resolve('../kern/quellen.json'), modul,
  });
  /** Nummer der Anfrage -> ihr Versprechen, bis die Antwort da ist. */
  const offen = new Map();
  let nummer = 0;

  /**
   * Führt eine Anfrage im Kern aus, mit der Antwort in `sprache`. Hinein und
   * heraus geht JSON -- genau wie über HTTP, damit die Oberfläche auf beiden
   * Wegen dieselben Daten bekommt.
   */
  function ruf(name, rumpf = {}, mit = sprache) {
    return new Promise((aufloesen, ablehnen) => {
      nummer += 1;
      offen.set(nummer, { aufloesen, ablehnen });
      arbeiter.postMessage({ nr: nummer, name, rumpf: JSON.stringify(rumpf), sprache: mit });
    });
  }

  /** Beendet den Faden. Wer noch auf eine Antwort wartet, hört: abgebrochen. */
  function beenden() {
    arbeiter.terminate();
    const fehler = Object.assign(new KernFehler(t('Abgebrochen.')), { abgebrochen: true });
    for (const { ablehnen } of offen.values()) ablehnen(fehler);
    offen.clear();
  }

  function beantworten({ nr, roh, absturz }) {
    const anfrage = offen.get(nr);
    offen.delete(nr);
    if (!anfrage) return;
    if (absturz !== undefined) {
      anfrage.ablehnen(new KernFehler(t('Rechenkern abgebrochen: {grund}', { grund: absturz }), absturz));
      return;
    }
    let umschlag;
    try {
      umschlag = JSON.parse(roh);
    } catch (fehler) {
      // Wer wartet, hört den Grund -- die Anfrage ist schon aus `offen`
      // genommen, und ohne Antwort hinge sie für immer (bis 2026-10-17 die
      // Konsole, bei einer NaN in einem Bild).
      anfrage.ablehnen(new KernFehler(
        t('Antwort des Rechenkerns unlesbar: {meldung}', { meldung: fehler.message })));
      return;
    }
    if (umschlag.status >= 400) {
      anfrage.ablehnen(new KernFehler(
        umschlag.daten.fehler || t('Fehler {status}', { status: umschlag.status }),
        umschlag.daten.spur, umschlag.daten));
    } else {
      anfrage.aufloesen(umschlag.daten);
    }
  }

  return new Promise((bereit, gescheitert) => {
    arbeiter.onmessage = ({ data }) => {
      if (data.art === 'antwort') beantworten(data);
      else if (data.art === 'fortschritt') fortschritt(SCHRITTE[data.schritt] ?? '');
      else if (data.art === 'bereit') {
        fortschritt('');
        bereit({
          ruf, beenden, art: 'pyodide', fassung: data.fassung, zeiten: data.zeiten,
        });
      } else if (data.art === 'gescheitert') {
        gescheitert(new KernFehler(data.meldung, data.spur));
      }
    };
    // Stirbt der Faden selbst -- etwa weil die Datei fehlt --, dann für alle,
    // die noch warten: niemand soll auf eine Antwort warten, die nicht kommt.
    arbeiter.onerror = (ereignis) => {
      const fehler = new KernFehler(t('Rechenkern abgestürzt: {grund}', {
        grund: ereignis.message || t('Faden nicht startbar'),
      }));
      gescheitert(fehler);
      for (const { ablehnen } of offen.values()) ablehnen(fehler);
      offen.clear();
    };
  });
}
