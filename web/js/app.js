/**
 * app.js -- Verdrahtung der Oberfläche.
 *
 * Hält die drei Tafeln, die Kopfleiste und den Zustand zusammen. Sonst nichts:
 * gerechnet wird im Kern, dargestellt wird in den Tafeln.
 *
 * Nach jeder Eingabeänderung wird von selbst neu gerechnet -- allerdings erst,
 * wenn ein Moment lang nichts mehr getippt wurde. Sonst liefe für jede
 * gedrückte Taste ein vollständiger Nachweis samt Interaktionslinie.
 */

import { api, kernBereitstellen, KernFehler } from './api.js';
import {
  ablageEinrichten, aendern, horchen, inSandbox, istSandbox, projektSetzen, zustand,
} from './zustand.js';
import {
  alsDateiSichern, ausDateiLaden, gerettete, geretteteHerunterladen, geretteteVerwerfen,
  ablegen, aufDiePlatte, mappeHolen,
} from './ablage.js';
import { geprueftTun } from './maske.js';
import {
  bruecheLesen, eingabenPruefen, el, inhaltMarkieren, melden,
} from './dom.js';
import { baumZeichnen } from './baum.js';
import { dateiAufnehmen, namensfeldEinrichten, projekteZeichnen } from './projekte.js';
import { berichtZeichnen } from './bericht.js';
import { konsoleVerbinden } from './konsole.js';
import { APPS, appVon } from './apps.js';
import { ARTEN } from './arten.js';
import { editorZeichnen } from './editor.js';
import { einstellungenEinrichten } from './einstellungen.js';
import { fensterEinrichten } from './fenster.js';
import { haftungEinrichten } from './haftung.js';
import { neuNachFreigabe } from './fassung.js';
import { notizbuchEinrichten } from './notizbuch.js';
import { offlineEinrichten } from './offline.js';
import { programmEinrichten } from './programm.js';
import { einrichtungAnbieten } from './einrichtung.js';
import { sinnbild } from './sinnbilder.js';
import { SPRACHE, t } from './sprache.js';

const knoten = {};
let rechenUhr = null;
/** Womit zuletzt gerechnet wurde -- siehe `rechenstand`. */
let gerechnet = null;
/**
 * Zu welcher Eingabe die gezeigte Antwort gehört. Weicht die Eingabe davon
 * ab -- es wird gerade gerechnet, oder es scheiterte --, ist die rechte Tafel
 * rötlich hinterlegt (`ist-ueberholt`, Benutzer, 2026-11-20). `gerechnet`
 * taugt dafür nicht: es gilt schon, wenn die Anfrage abgeht.
 */
let geliefert = null;

/**
 * Ob noch einmal gerechnet werden soll, sobald der laufende Durchgang fertig
 * ist. Ein Merker genügt: gerechnet wird stets mit der Beschreibung, wie sie
 * in dem Augenblick aussieht -- ältere Wünsche sind ohnehin überholt.
 */
let nachgereicht = false;

// ===========================================================================
// Rechnen
// ===========================================================================

function zustandsanzeige(text, art = '') {
  knoten.zustandsanzeige.textContent = text;
  knoten.zustandsanzeige.title = text;
  knoten.zustandsanzeige.className = `zustandsanzeige ${art}`;
}

/**
 * Was links neben «Rechnen» steht, und in welcher Farbe: ob eine Eingabe
 * fehlt, wie viele Nachweise nicht erfüllt sind -- und wie viele Bauteile und
 * Materialien falsch sind oder wie vielen noch etwas fehlt. Was fehlt, ist
 * kein Fehler (Benutzer, 2026-11-19), aber auch nicht grün: «alle Nachweise
 * erfüllt» hiesse sonst auch, die Platte ohne Bewehrung sei nachgewiesen.
 * Was falsch ist, steht rot wie ein Nachweis, der nicht aufgeht (Benutzer,
 * 2026-12-03); bis dahin hiess es auch dort «fehlt noch etwas».
 *
 * Die Sandboxen zählen nicht mit, wie im Bericht und unter «Gesamt»: was
 * dort ausprobiert wird, ist nicht das Projekt.
 */
function stand(antwort) {
  const zahl = (listen, falsch) => listen.reduce((n, liste) => n
    + Object.entries(antwort.unfertige?.[liste] || {})
      .filter(([k, u]) => !istSandbox(k) && Boolean(u.falsch) === falsch).length, 0);
  const bauteile = ARTEN.map((a) => a.liste);
  const [teileFalsch, stoffeFalsch] = [zahl(bauteile, true), zahl(['materialien'], true)];
  const [teileOffen, stoffeOffen] = [zahl(bauteile, false), zahl(['materialien'], false)];
  // Je Fall ein ganzer Satz; nur wo beides zutrifft, kommen zwei Teile in einen.
  const falsch = Boolean(teileFalsch || stoffeFalsch);
  const wem = Boolean(teileOffen || stoffeOffen);
  const falschSatz = teileFalsch && stoffeFalsch
    ? t('{teile} und {stoffe} sind falsch', {
      teile: teileFalsch === 1 ? t('ein Bauteil') : t('{n} Bauteile', { n: teileFalsch }),
      stoffe: stoffeFalsch === 1 ? t('ein Material') : t('{n} Materialien', { n: stoffeFalsch }),
    })
    : teileFalsch ? (teileFalsch === 1 ? t('ein Bauteil ist falsch')
      : t('{n} Bauteile sind falsch', { n: teileFalsch }))
      : stoffeFalsch === 1 ? t('ein Material ist falsch')
        : t('{n} Materialien sind falsch', { n: stoffeFalsch });
  const wemSatz = teileOffen && stoffeOffen
    ? t('{teile} und {stoffe} fehlt noch etwas', {
      teile: teileOffen === 1 ? t('einem Bauteil') : t('{n} Bauteilen', { n: teileOffen }),
      stoffe: stoffeOffen === 1 ? t('einem Material') : t('{n} Materialien', { n: stoffeOffen }),
    })
    : teileOffen ? (teileOffen === 1 ? t('einem Bauteil fehlt noch etwas')
      : t('{n} Bauteilen fehlt noch etwas', { n: teileOffen }))
      : stoffeOffen === 1 ? t('einem Material fehlt noch etwas')
        : t('{n} Materialien fehlt noch etwas', { n: stoffeOffen });
  const dazu = [falsch && falschSatz, wem && wemSatz]
    .filter(Boolean).map((satz) => ` · ${satz}`).join('');
  // Rot, was falsch ist oder nicht aufgeht; ohne Farbe, wo nur etwas fehlt.
  const farbe = (rot, offen) => (rot ? 'ist-fehler' : offen ? '' : 'ist-gut');
  const fehlt = antwort.fehlende.filter((f) => !inSandbox(f.id)).length;
  if (fehlt || antwort.nicht_berechenbar.some((s) => !inSandbox(s.ziel))) {
    const satz = fehlt === 1 ? t('Eine Eingabe fehlt') : t('{n} Eingaben fehlen', { n: fehlt });
    return [`${satz}${dazu}`, 'ist-fehler'];
  }
  const urteile = antwort.urteile.filter((u) => !inSandbox(u.raum));
  if (urteile.length) {
    // Was sich nicht führen liess, zählt für sich und ohne Rot: es fehlt
    // etwas, falsch ist nichts (Stand.OFFEN im Kern).
    const [offen, durchgefallen] = ['offen', 'verfehlt']
      .map((stand) => urteile.filter((u) => u.stand === stand).length);
    const text = [
      durchgefallen && (durchgefallen === 1 ? t('ein Nachweis nicht erfüllt')
        : t('{n} Nachweise nicht erfüllt', { n: durchgefallen })),
      offen && (offen === 1 ? t('ein Nachweis nicht geführt')
        : t('{n} Nachweise nicht geführt', { n: offen })),
    ].filter(Boolean).join(', ') || t('alle Nachweise erfüllt');
    return [`${text}${dazu}`, farbe(durchgefallen || falsch, offen || wem)];
  }
  const werte = Object.keys(antwort.werte).filter((w) => !inSandbox(w)).length;
  return [`${t('{n} Werte bestimmt', { n: werte })}${dazu}`, farbe(falsch, wem)];
}

/**
 * Nach der ersten Rechnung: wann jeder Schritt des Starts fertig war, ab dem
 * Aufruf der Seite -- einmal, in die Konsole. Die Marken setzt jeder Schritt
 * selbst (`performance.mark`), der Faden des Kerns die seinen über `api.js`.
 */
function startzeitenMelden() {
  if (performance.getEntriesByName('erste Rechnung').length) return;
  performance.mark('erste Rechnung');
  const marken = performance.getEntriesByType('mark').sort((a, b) => a.startTime - b.startTime);
  console.info(`Start: ${marken.map((m) => `${m.name} ${(m.startTime / 1000).toFixed(2)} s`)
    .join(' · ')}`);
}

/** Ein einzelner Durchgang: hinschicken, Antwort übernehmen, Stand melden. */
async function einDurchgang() {
  zustandsanzeige(t('rechnet …'));
  try {
    const eingabe = rechenstand();
    gerechnet = eingabe;
    const antwort = await api.rechnen(zustand.projekt);
    // Der gezeigte Einzelnachweis rechnet mit: sonst stünde in der Herleitung
    // eine Zahl von vor der letzten Eingabe. Aber nur, wenn die Herleitung zu
    // sehen ist -- sonst beim nächsten Blick darauf. Beides kommt in einem
    // Zug an, statt die Tafeln zweimal zu zeichnen.
    const v = zustand.verfolgung;
    const verfolgung = !v ? null
      : zustand.reiter === 'herleitung' ? await teillauf(v) : { ziel: v.ziel, name: v.name, loesung: null };
    // Inzwischen aufgehoben oder ein anderes Auge gewählt: das gilt.
    geliefert = eingabe;
    aendern({
      loesung: antwort,
      verfolgung: zustand.verfolgung === v ? verfolgung : zustand.verfolgung,
      rechenfehler: null,
    });

    zustandsanzeige(...stand(antwort));
    startzeitenMelden();
  } catch (fehler) {
    zustandsanzeige(t('Fehler'), 'ist-fehler');
    melden(fehler.message, true);
    aendern({ rechenfehler: fehler.message });
    if (fehler instanceof KernFehler && fehler.spur) console.error(fehler.spur);
  }
}

/**
 * Rechnet -- und rechnet gleich noch einmal, wenn währenddessen etwas geändert wurde.
 *
 * Ein Durchgang ist nicht sofort zu Ende: beim lokalen Server liegt eine
 * Anfrage dazwischen, und in dieser Zeit läuft die Oberfläche weiter. Wer
 * genau dann eine Zahl ändert, löste bisher einen Aufruf aus, der
 * stillschweigend verworfen wurde -- angezeigt wurde danach das Urteil zur
 * *vorherigen* Zahl, und oben stand «geändert …». Der Wunsch wird deshalb
 * aufbewahrt statt weggeworfen.
 *
 * Auch der Riegel selbst gehört in den Schutz von `finally`: bliebe er nach
 * einem Fehler beim Neuzeichnen stehen, wäre jede weitere Rechnung für immer
 * gesperrt -- auch die von Hand angestossene.
 */
async function rechnen() {
  if (zustand.rechnetGerade) {
    nachgereicht = true;
    return;
  }

  try {
    aendern({ rechnetGerade: true });
    knoten.btnRechnen.disabled = true;

    do {
      nachgereicht = false;
      await einDurchgang();
    } while (nachgereicht);
  } finally {
    nachgereicht = false;
    aendern({ rechnetGerade: false });
    knoten.btnRechnen.disabled = false;
  }
}

/**
 * Das Auge in der Zusammenfassung: genau diesen Nachweis mit allem, was er
 * braucht -- als Teillauf *neben* der Gesamtlösung. Zusammenfassung,
 * Diagramme und Bericht bleiben vollständig; nur die Herleitung zeigt ihn.
 * Kennt der Kern das Ziel nicht mehr (`unbekannt`), ist sein Fall gelöscht:
 * die Verfolgung endet still, null. Scheitert der Teillauf sonst, bleibt
 * sie, mit dem Grund (`fehler`), und die Herleitung sagt ihn. Bis
 * 2026-12-10 endete sie auch dann still, und ohne ein Wort stand wieder die
 * ganze Herleitung da.
 */
async function teillauf({ ziel, name }) {
  try {
    return { ziel, name, loesung: await api.rechnen(zustand.projekt, [ziel]) };
  } catch (fehler) {
    if (fehler.daten?.unbekannt?.includes(ziel)) return null;
    return { ziel, name, loesung: null, fehler: fehler.message };
  }
}

async function verfolgen(ziel, name) {
  const neu = await teillauf({ ziel, name });
  // Inzwischen aufgehoben oder ein anderes Auge gewählt: dann nicht.
  if (zustand.verfolgung?.ziel === ziel) aendern({ verfolgung: neu });
}

/**
 * Was in die Rechnung eingeht, als Text: das Projekt ohne das, was den Apps
 * gehört, deren Zeile `rechnet: false` sagt -- den Skripten: ihre Liste und
 * ihre vergebenen Kennungen (`neueKennung`, zustand.js). Ist er nach einer
 * Änderung, wie er beim letzten Rechnen war (`gerechnet`), wird nicht neu
 * gerechnet. Bis 2026-11-20 sagte das jeder Aufruf selbst, mit einem
 * «Anlass»: Kopieren und Löschen eines Skripts rechneten neu, Anlegen,
 * Umbenennen und der Code nicht.
 */
function rechenstand() {
  const ohne = APPS.filter((a) => a.rechnet === false);
  const { vergeben = {}, ...projekt } = zustand.projekt;
  return JSON.stringify([
    Object.entries(projekt).filter(([liste]) => !ohne.some((a) => a.liste === liste)),
    Object.entries(vergeben).filter(([vorsilbe]) => !ohne.some((a) => a.vorsilbe === vorsilbe)),
  ]);
}

/** Rechnet verzögert -- damit Tippen nicht jede Taste zu einem Nachweis macht. */
function spaeterRechnen() {
  clearTimeout(rechenUhr);
  zustandsanzeige(t('geändert …'));
  rechenUhr = setTimeout(() => rechnen(), 450);
}

// ===========================================================================
// Kopfleiste
// ===========================================================================

/**
 * Legt alle Projekte als .json auf die Platte.
 *
 * Im Browser liegen sie ohnehin schon -- nach jeder Änderung. Dieser Knopf
 * ist für das, was der Browser nicht kann: eine Datei, die man weitergeben,
 * ablegen und in ein Jahr wieder öffnen kann.
 */
function speichern() {
  try {
    const name = alsDateiSichern(zustand.mappe, zustand.mappe.projekte.indexOf(zustand.projekt));
    aendern({ ungespeichert: false, gerettet: gerettete() });
    melden(t('{name} gespeichert.', { name }));
  } catch (fehler) {
    melden(fehler.message, true);
  }
}

/** Öffnet eine Datei -- ob sie ersetzt oder dazukommt, fragt `dateiAufnehmen`. */
async function oeffnen() {
  try {
    const geladen = await ausDateiLaden();
    if (geladen) await dateiAufnehmen(geladen);
  } catch (fehler) {
    melden(fehler.message, true);
  }
}

// ===========================================================================
// Tafelbreiten
// ===========================================================================

/** Mindestbreite der Tafeln links und rechts in Pixeln. Darunter wird nichts mehr lesbar. */
const MINDESTBREITE = { links: 200, rechts: 280 };

/**
 * Wie breit die mittlere Tafel mindestens sein muss, damit ein Panel ganz
 * hineinpasst: ihre Breite ohne den Platz für Inhalt, plus ein Panel.
 */
function mindestensMitte(mitte) {
  const stapel = document.getElementById('editor');
  const stil = getComputedStyle(stapel);
  const innen = stapel.clientWidth - parseFloat(stil.paddingLeft) - parseFloat(stil.paddingRight);
  const panel = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--panelbreite')) || 420;
  return mitte - innen + panel;
}

/**
 * Die zwei Griffe zwischen den Tafeln.
 *
 * Der linke verstellt den Baum, der rechte die Eingaben. Was eine der beiden
 * gewinnt, gibt die Berechnung rechts her: sie bekommt als `1fr` den Rest.
 *
 * Die Panels der Eingaben behalten ihre Breite. Zieht man die mittlere
 * Tafel breiter, stehen sie in ihrer Mitte; nur die Zeichnung der
 * Querschnittsanalyse füllt sie dann aus (`data-mitte` am Raster).
 * Schmaler als ein Panel lässt sie sich nicht ziehen -- es würde
 * abgeschnitten. Solange niemand an diesem Griff war, ist sie so breit wie
 * ihre Panels.
 *
 * Bis 2026-10-08 gab es den rechten Griff schon einmal. Er fiel weg, als die
 * Panels nicht mehr mit der Tafel wuchsen: breiter gab nur leeren Platz am
 * rechten Rand. Seit die Panels in der Mitte stehen, ist er wieder da.
 */
function griffeEinrichten() {
  const wurzel = document.documentElement;
  const raster = document.getElementById('raster');

  for (const griff of document.querySelectorAll('.griff')) {
    griff.addEventListener('mousedown', (start) => {
      start.preventDefault();
      griff.classList.add('ist-aktiv');

      // Gemessen statt gerechnet: die rechte Tafel hat keine eigene Variable.
      // Was tatsächlich auf dem Schirm steht, weiss nur das Layout selbst.
      const [links, mitte, rechts] = [...document.querySelectorAll('.tafel')]
        .map((fach) => fach.getBoundingClientRect().width);

      // Wie weit der Griff nach links und rechts darf, bevor eine Tafel ihre
      // Mindestbreite unterschreitet. Nie negativ: ist ohnehin kein Platz
      // mehr, bewegt sich eben nichts.
      const waechst = Math.max(0, rechts - MINDESTBREITE.rechts);
      const mittig = griff.dataset.griff === 'mitte';
      const breite = mittig ? mitte : links;
      const schrumpft = Math.max(0, breite - (mittig ? mindestensMitte(mitte) : MINDESTBREITE.links));

      const bewegen = (e) => {
        const weg = Math.min(Math.max(e.clientX - start.clientX, -schrumpft), waechst);
        if (mittig) raster.dataset.mitte = 'gezogen';
        wurzel.style.setProperty(mittig ? '--breite-mitte' : '--breite-links', `${breite + weg}px`);
      };
      const loslassen = () => {
        griff.classList.remove('ist-aktiv');
        document.removeEventListener('mousemove', bewegen);
        document.removeEventListener('mouseup', loslassen);
      };
      document.addEventListener('mousemove', bewegen);
      document.addEventListener('mouseup', loslassen);
    });
  }
}

/**
 * Auf schmalen Geräten steht immer eine Tafel allein -- hier wird gewechselt.
 *
 * Drei Tafeln nebeneinander sind am Schreibtisch richtig und auf dem Telefon
 * unbrauchbar: bei 375 px blieb für die rechte nichts übrig, und Herleitung,
 * Zusammenfassung und Diagramme waren schlicht nicht erreichbar.
 *
 * Welche Tafel gilt, steht als `data-tafel` am Raster. Das Umschalten ist
 * darum eine reine Anzeigefrage und geht nicht durch den Zustand: es ändert
 * nichts am Projekt, und eine Rechnung soll es auch nicht auslösen.
 */
function tafelwahlEinrichten() {
  const wahl = document.getElementById('tafelwahl');
  const raster = document.getElementById('raster');
  if (!wahl || !raster) return;

  raster.dataset.tafel = 'mitte';
  wahl.addEventListener('click', (e) => {
    const knopf = e.target.closest('[data-tafel]');
    if (!knopf) return;
    raster.dataset.tafel = knopf.dataset.tafel;
    for (const k of wahl.querySelectorAll('[data-tafel]')) {
      k.classList.toggle('ist-aktiv', k === knopf);
    }
    // Jede Tafel scrollt für sich. Ohne das stünde man nach dem Wechsel
    // mitten im Text, den man beim letzten Mal verlassen hat.
    raster.querySelector(`.tafel-${knopf.dataset.tafel} .tafel-inhalt`)
      ?.scrollTo({ top: 0 });
  });
}

// ===========================================================================
// Zeichnen
// ===========================================================================

/** Was beim Neuzeichnen rollt: die drei Tafeln und das Fenster über den Eingaben. */
function tafeln() {
  return [knoten.baum, knoten.editor, knoten.fenster, knoten.bericht];
}

/**
 * Merkt sich, welches Bedienelement den Fokus hat -- und woran man es wiedererkennt.
 *
 * Beim Neuzeichnen wird der Knoten weggeworfen und ein gleich aussehender
 * gebaut. Eine Kennung tragen die Felder nicht, also wird über die Stelle in
 * der Reihenfolge gesucht und anschliessend geprüft, ob dort wirklich dasselbe
 * Feld steht. Stimmt eines der Merkmale nicht -- etwa weil eine Zeile
 * dazugekommen ist --, bleibt der Fokus lieber weg, als im falschen Zahlenfeld
 * zu landen.
 */
const BEDIENBAR = 'input, select, textarea';

function fokusMerken() {
  const aktiv = document.activeElement;
  if (!aktiv || !aktiv.matches?.(BEDIENBAR)) return null;
  const tafel = tafeln().find((fach) => fach?.contains(aktiv));
  if (!tafel) return null;

  // selectionStart wirft bei manchen Eingabearten (Zahlenfeldern etwa) statt
  // null zu liefern -- deshalb abgesichert.
  let von = null;
  let bis = null;
  try {
    von = aktiv.selectionStart;
    bis = aktiv.selectionEnd;
  } catch {
    /* diese Feldart kennt keine Schreibmarke */
  }

  return {
    tafel,
    stelle: [...tafel.querySelectorAll(BEDIENBAR)].indexOf(aktiv),
    art: aktiv.type,
    titel: aktiv.title,
    wert: aktiv.value,
    von,
    bis,
  };
}

function fokusZurueck(merkmal) {
  if (!merkmal || merkmal.stelle < 0) return;
  const feld = [...merkmal.tafel.querySelectorAll(BEDIENBAR)][merkmal.stelle];
  if (!feld || feld.type !== merkmal.art || feld.title !== merkmal.titel
      || feld.value !== merkmal.wert) return;

  feld.focus({ preventScroll: true });
  // Zahlenfelder erlauben selectionStart nur bei manchen Eingabearten.
  try {
    if (merkmal.von !== null) feld.setSelectionRange(merkmal.von, merkmal.bis);
  } catch {
    /* nicht alle Feldarten können das -- dann eben ohne Schreibmarke */
  }
}

/**
 * Elemente, an denen sich die Ansicht festhalten kann.
 *
 * Überschriften, Absätze, Formeln, Tabellentitel -- alles, was eine Stelle im
 * Bericht benennt und sich beim Neuzeichnen wiedererkennen lässt.
 */
const ANKER = '.feldgruppe > h3, .unterkapitel-kopf, .b-untertitel, .b-text, .gleichung,'
            + ' .angabengruppe, .tabelle-titel, .hinweis, .kennwert, .feld';

/**
 * Merkt sich, welcher Inhalt gerade oben in der Tafel steht.
 *
 * Die blosse Scrollposition genügt nicht: die Herleitung wird beim Ändern
 * einer Zahl länger oder kürzer -- eine Eingabe liess sie um über 600 Bildpunkte
 * schrumpfen. Bei gleicher Scrollposition steht dann anderer Inhalt da, und
 * genau das sieht aus wie ein Sprung. Festgehalten wird deshalb nicht die
 * Position, sondern der Inhalt.
 */
function ankerMerken(tafel) {
  if (!tafel || tafel.scrollTop <= 0) return null;
  const oben = tafel.getBoundingClientRect().top;
  const gezaehlt = new Map();

  for (const k of tafel.querySelectorAll(ANKER)) {
    const schluessel = (k.textContent || '').trim().slice(0, 80);
    const nummer = gezaehlt.get(schluessel) || 0;
    gezaehlt.set(schluessel, nummer + 1);
    if (!schluessel) continue;
    const versatz = k.getBoundingClientRect().top - oben;
    // Der erste, der nicht schon oben hinausgeschoben ist.
    if (versatz >= 0) return { schluessel, nummer, versatz };
  }
  return null;
}

function ankerZurueck(tafel, anker) {
  if (!anker) return false;
  const oben = tafel.getBoundingClientRect().top;
  let nummer = 0;

  for (const k of tafel.querySelectorAll(ANKER)) {
    if ((k.textContent || '').trim().slice(0, 80) !== anker.schluessel) continue;
    if (nummer++ !== anker.nummer) continue;
    tafel.scrollTop += (k.getBoundingClientRect().top - oben) - anker.versatz;
    return true;
  }
  return false;
}

/**
 * Zeichnet neu, ohne die Ansicht zu verwerfen.
 *
 * Jede Eingabe baut die Tafeln komplett neu auf. Dabei fallen Scrollposition
 * und Fokus weg, und die Länge des Inhalts ändert sich obendrein. Hier wird
 * beides um das Neuzeichnen herumgerettet: zuerst über den Anker, und wo
 * keiner wiederzufinden ist, wenigstens über die alte Scrollposition.
 */
function ohneSprung(zeichnen) {
  const vorher = tafeln().map((fach) => ({
    tafel: fach, stand: fach?.scrollTop ?? 0, anker: ankerMerken(fach),
  }));
  const merkmal = fokusMerken();

  zeichnen();

  for (const { tafel, stand, anker } of vorher) {
    if (!tafel) continue;
    if (!ankerZurueck(tafel, anker) && tafel.scrollTop !== stand) {
      tafel.scrollTop = stand;
    }
  }
  fokusZurueck(merkmal);
}

/**
 * Die rechte Tafel: die Berechnung -- oder was die App des Gewählten selbst
 * rechts zeigt (apps.js, `rechts`): bei Python die Variablen der Sitzung,
 * wie in Spyder (Benutzer, 2026-10-15). Dann gelten Umfang und Reiter nicht.
 */
function rechtsZeichnen() {
  const eigen = appVon(zustand.auswahl?.art)?.rechts;
  knoten.berichtTitel.textContent = eigen ? eigen.titel : t('Berechnung');
  knoten.tafelRechts.textContent = eigen ? eigen.titel : t('Berechnung');
  knoten.umfang.hidden = Boolean(eigen);
  knoten.reiter.hidden = Boolean(eigen);
  if (eigen) {
    eigen.zeichnen(knoten.bericht);
  } else {
    berichtZeichnen(knoten.bericht, {
      verfolgen: (ziel, name) => {
        // Reiter und Platzhalter in einem Zug: sonst zeichnete der Wechsel
        // erst die ganze Herleitung, die der Teillauf gleich ersetzt.
        aendern({ reiter: 'herleitung', verfolgung: { ziel, name, loesung: null } });
        verfolgen(ziel, name);
      },
    });
  }
  // Über allem, in beiden Sichten: ein Stand, der sich nicht öffnen liess
  // oder den der Kern angepasst hat.
  knoten.bericht.prepend(...zustand.gerettet.map(geretteterStand));
}

/**
 * Ein Stand, der sich beim Start nicht öffnen liess -- warum, und was damit
 * geschehen soll; er bleibt aufbewahrt, bis er verworfen ist. Oder einer aus
 * einer älteren Datenfassung, den der Kern angepasst hat: was, und dass der
 * Stand davor aufbewahrt ist, bis gespeichert oder verworfen.
 */
function geretteterStand(eintrag) {
  const wann = new Date(eintrag.zeit).toLocaleString(`${SPRACHE}-CH`);
  const kopf = eintrag.angepasst
    ? [
      el('b', { text: t('Aus einer älteren Fassung, beim Öffnen angepasst:') }),
      el('ul', {}, eintrag.angepasst.map((satz) => el('li', { text: satz }))),
      `${t('Der Stand davor ist aufbewahrt ({wann}), bis du speicherst oder ihn verwirfst.', { wann })} `,
    ]
    : [
      el('b', { text: `${t('Abgelegter Stand nicht geöffnet:')} ` }),
      `${eintrag.grund} ${t('Er ist aufbewahrt ({wann}); gezeigt wird das Beispiel.', { wann })} `,
    ];
  return el(eintrag.angepasst ? 'div.hinweis' : 'div.hinweis.hinweis-warnung', {}, [
    ...kopf,
    eintrag.aufbewahrt
      ? ''
      : `${t('Der Browser hat keinen Platz, ihn abzulegen – bis er heruntergeladen '
        + 'oder verworfen ist, legt die Seite nichts im Browser ab.')} `,
    el('button.knopf.knopf-klein', {
      text: t('Als Datei herunterladen'), on: { click: () => geretteteHerunterladen(eintrag) },
    }),
    ' ',
    el('button.knopf.knopf-klein', {
      text: t('Verwerfen'),
      on: {
        click: () => {
          geretteteVerwerfen(eintrag);
          aendern({ gerettet: gerettete() });
        },
      },
    }),
  ]);
}

/**
 * Zeichnet neu, was `was` sagt (`aendern`, zustand.js) -- und rechnet, wo es
 * nötig ist: ein anderes Projekt sofort, eine Eingabe nach einer Pause.
 */
function allesZeichnen(was) {
  const nurMitte = was === 'mitte';
  ohneSprung(() => {
    if (!nurMitte) {
      projekteZeichnen(knoten.projekte, knoten.projektname);
      baumZeichnen(knoten.apps, knoten.baum);
    }
    editorZeichnen(knoten.editor, knoten.editorTitel, knoten.editorHinweis, knoten.fenster);
    if (!nurMitte) rechtsZeichnen();
  });
  const eingabe = nurMitte ? null : rechenstand();
  if (!nurMitte) {
    const eigen = appVon(zustand.auswahl?.art)?.rechts;
    knoten.tafelBericht.classList.toggle('ist-ueberholt',
      !eigen && Boolean(zustand.loesung) && eingabe !== geliefert);
  }

  // Ein Punkt am Zeichen, solange seit der letzten Datei etwas geändert ist.
  knoten.btnSpeichern.classList.toggle('ist-ungespeichert', zustand.ungespeichert);
  knoten.btnSpeichern.title = zustand.ungespeichert
    ? `${knoten.speichernTitel} · ${t('seit der letzten Datei geändert')}` : knoten.speichernTitel;
  for (const k of knoten.reiterKnoepfe) {
    k.classList.toggle('ist-aktiv', k.dataset.reiter === zustand.reiter);
  }
  for (const k of document.querySelectorAll('#umfang .schalter-halb')) {
    k.classList.toggle('ist-an', k.dataset.umfang === zustand.umfang);
  }

  // Geändert, was in die Rechnung eingeht -> neu rechnen. Nicht bei blossem
  // Blättern und nicht nach einer Änderung an einem Skript.
  if (was === 'projekt' && eingabe !== gerechnet) spaeterRechnen();
  if (was === 'neu') {
    clearTimeout(rechenUhr);
    rechnen();
  }
}

// ===========================================================================
// Start
// ===========================================================================

/** Die Startanzeige, solange Python noch lädt. */
function ladeanzeige(text) {
  const schirm = document.getElementById('ladeschirm');
  if (!schirm) return;
  if (text === '') {
    schirm.remove();
    return;
  }
  document.getElementById('ladetext').textContent = text;
}

async function starten() {
  performance.mark('Oberfläche geladen');
  Object.assign(knoten, {
    apps: document.getElementById('apps'),
    baum: document.getElementById('baum'),
    editor: document.getElementById('editor'),
    editorTitel: document.getElementById('editor-titel'),
    editorHinweis: document.getElementById('editor-hinweis'),
    fenster: document.getElementById('fenster'),
    bericht: document.getElementById('bericht'),
    berichtTitel: document.getElementById('bericht-titel'),
    tafelBericht: document.getElementById('tafel-bericht'),
    tafelRechts: document.querySelector('#tafelwahl [data-tafel="rechts"]'),
    umfang: document.getElementById('umfang'),
    reiter: document.getElementById('reiter'),
    projektname: document.getElementById('projektname'),
    projekte: document.getElementById('projekte'),
    zustandsanzeige: document.getElementById('zustandsanzeige'),
    kernanzeige: document.getElementById('kernanzeige'),
    btnRechnen: document.getElementById('btn-rechnen'),
    btnSpeichern: document.getElementById('btn-speichern'),
    btnOeffnen: document.getElementById('btn-oeffnen'),
    speichernTitel: document.getElementById('btn-speichern').title,
    // Nur die Reiter der Berechnung -- die Tafelwahl unten sieht gleich aus,
    // trägt aber kein `data-reiter` und setzte den Reiter sonst auf nichts.
    reiterKnoepfe: [...document.querySelectorAll('#reiter .reiter-knopf')],
  });

  // Die Knöpfe oben rechts: je ein Zeichen statt eines Worts (index.html).
  for (const k of document.querySelectorAll('.kopfleiste [data-zeichen]')) {
    k.append(sinnbild(k.dataset.zeichen));
  }
  knoten.btnRechnen.addEventListener('click', () => rechnen());
  knoten.btnSpeichern.addEventListener('click', speichern);
  knoten.btnOeffnen.addEventListener('click', oeffnen);

  namensfeldEinrichten(knoten.projektname);

  for (const k of knoten.reiterKnoepfe) {
    k.addEventListener('click', () => {
      aendern({ reiter: k.dataset.reiter });
      // Der Einzelnachweis rechnet erst nach, wenn die Herleitung zu sehen ist.
      const v = zustand.verfolgung;
      if (k.dataset.reiter === 'herleitung' && v && !v.loesung) verfolgen(v.ziel, v.name);
    });
  }
  // Ein Klick irgendwo auf den Schalter schaltet um, wie bei jedem mit zwei Stellungen.
  knoten.umfang.addEventListener('click', () => aendern(
    { umfang: zustand.umfang === 'seite' ? 'gesamt' : 'seite' }));

  griffeEinrichten();
  tafelwahlEinrichten();
  // Ein Klick in ein Feld markiert seinen Inhalt -- Tippen ersetzt ihn.
  inhaltMarkieren();
  // Jedes Feld fragt den Kern, bevor es etwas am Projekt ändert -- ein
  // Bruchfeld zuerst, wie er seinen Text liest.
  eingabenPruefen(geprueftTun);
  bruecheLesen((text, unendlich) => api.genaueZahl(text, unendlich));
  fensterEinrichten(knoten.fenster);
  ablageEinrichten(ablegen);
  horchen(allesZeichnen);
  // Die Konsole meldet, wenn ein Lauf etwas ergab -- gerechnet wird dabei nichts.
  konsoleVerbinden(() => aendern());
  // Vor dem Kern: das Notizbuch braucht ihn nicht, und eine Adresse
  // #notizbuch/… soll auch dann aufgehen, wenn Pyodide noch lädt.
  notizbuchEinrichten({
    knoepfe: [document.getElementById('btn-dokumentation'),
      document.getElementById('btn-ki'), document.getElementById('tafel-dokumentation')],
    ansicht: document.getElementById('notizbuch'),
  });
  // Ebenso vor dem Kern: startet er nicht, kann ein Neubeginn helfen.
  einstellungenEinrichten(document.getElementById('btn-einstellungen'), { speichern });
  // Und der Haftungsausschluss: er steht in der Seite, und wer sie zum ersten
  // Mal öffnet, liest ihn, während Python lädt. Ist er bestätigt, nach einer
  // Freigabe einmal, was neu ist.
  const bestaetigt = haftungEinrichten(document.getElementById('btn-ueber'));
  neuNachFreigabe(bestaetigt);

  try {
    // Erst den Kern -- ohne ihn lässt sich nicht einmal die Beschreibung prüfen.
    const kern = await kernBereitstellen(ladeanzeige);
    knoten.kernanzeige.textContent = kern.beschriftung;
    offlineEinrichten(kern.art === 'pyodide');
    // Im Programm auf dem eigenen Rechner: es bleibt, solange die Seite offen
    // ist, und der Arbeitsstand liegt auf der Platte. Beim ersten Start aus
    // seinem Paket fragt es, ob es sich ins Menü und in Claude einträgt.
    const programm = kern.art === 'server' ? await programmEinrichten() : null;
    if (programm) {
      aufDiePlatte(programm.arbeitsstand);
      // Die Knöpfe oben sagen, was im Programm gilt, nicht was im Browser.
      knoten.speichernTitel = t('Speichern – alle Projekte als .json-Datei herunterladen '
        + '(der Arbeitsstand liegt ohnehin in {ordner})', { ordner: programm.arbeitsstand });
      knoten.btnSpeichern.title = knoten.speichernTitel;
      document.getElementById('btn-einstellungen').title = t('Einstellungen – hell oder dunkel, '
        + 'im Menü und in Claude, neue Fassungen, alles zurücksetzen');
      einrichtungAnbieten(bestaetigt);
    }

    const [katalog, abgelegt] = await Promise.all([api.katalog(), mappeHolen()]);
    const { mappe, gewaehlt, gesichert } = abgelegt;
    projektSetzen(mappe.projekte[gewaehlt], {
      mappe, katalog, ungespeichert: !gesichert, gerettet: gerettete(),
    });
    performance.mark('Projekt gezeichnet');
  } catch (fehler) {
    ladeanzeige('');
    zustandsanzeige(t('Kern nicht bereit'), 'ist-fehler');
    melden(fehler.message, true);
    if (fehler instanceof KernFehler && fehler.spur) console.error(fehler.spur);
  }
}

document.addEventListener('DOMContentLoaded', starten);
