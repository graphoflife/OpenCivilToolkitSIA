/**
 * sw_last.js -- eine Last, die aus der App «Schnee und Wind» oder aus der Nutzung kommt.
 *
 * Eine Linienlast eines Balkensystems und eine Flächenlast einer Decke
 * haben ihren Wert von Hand oder aus einem Gebäude: dem Schnee einer
 * Dachseite oder dem Winddruck auf eine Fläche, oder aus der Nutzung der
 * Fläche, am Stab mal seine Einflussbreite. Hier stehen die Felder dafür, für beide Zeichenfenster
 * dieselben. Was sich wählen lässt, sagt der Katalog (`schnee_wind.last`),
 * den Wert und wohin er zeigt der Kern mit seiner Antwort zur Zeichnung
 * (`aus_schnee_wind`, opencivil/web/schneewinddaten.py): bis sie da ist,
 * steht keine Zahl da.
 */

import {
  VAR, bauteilliste, mitVar, wahlBlock, wahlSchalter,
} from './bausteine.js';
import { zahlText } from './cad_ansicht.js';
import { jaNein, zahlfeldMitVar } from './cad_app.js';
import { cadZeile, schalterzeile } from './cad_palette.js';
import { el } from './dom.js';
import { t } from './sprache.js';
import {
  feldangabe, istSandbox, katalog, zustand,
} from './zustand.js';

const wahl = (liste) => katalog('schnee_wind', 'last', liste);

/** Ob der Wert der Last vom Kern kommt, von einem Gebäude oder aus der Nutzung -- eine ohne das Feld `aus` hat ihn immer selbst. */
export const vomKern = (last) => Boolean(last.aus) && last.aus.quelle !== 'hand';

/** Was der Kern zur Last `kennung` im Lastfall `lastfall` fand -- null, wo nichts da ist oder die Antwort fehlt. */
export function genommen(antwort, kennung, lastfall) {
  return antwort?.aus_schnee_wind?.find((x) => x.kennung === kennung && x.lastfall === lastfall) ?? null;
}

/**
 * Die Flächenlast `last` als Text: von Hand ihre Zahl, sonst die des Kerns
 * -- und wo es keine gibt, dass sie fehlt.
 */
export function flaechenlastText(antwort, last, kennung) {
  if (!vomKern(last)) return `${zahlText(last.wert, 2)} kN/m²`;
  const g = genommen(antwort, kennung, last.lastfall);
  return g ? `${zahlText(g.last, 2)} kN/m²` : t('noch ohne Wert');
}

/** Welche Seiten und Windrichtungen das Gebäude hat -- nach seiner letzten Rechnung, ohne sie alle. */
function moeglich(gebaeude, gewaehlt) {
  const daten = zustand.loesung?.zeichendaten?.[gebaeude];
  const einseitig = daten?.schnee?.[0]?.seiten.length === 1;
  const phi = daten?.wind?.richtungen.map((r) => `${r.phi}`);
  return {
    einseitig,
    // Die gewählte bleibt stehen, auch wenn es sie nicht mehr gibt: was zu tun ist, sagt der Kern.
    richtungen: wahl('richtungen').filter((r) => !phi || phi.includes(r.wert) || r.wert === gewaehlt),
  };
}

/** Ein Schalter für das Feld `feld` der Wahl -- lange umbrechen. */
function schalter(beschriftung, werte, feld, wert, setzen, titel) {
  const gewaehlt = wert(`aus.${feld}`);
  return wahlBlock(beschriftung, wahlSchalter({
    werte: mitVar(werte, gewaehlt), gewaehlt, setzen: setzen(`aus.${feld}`), titel, klasse: '.ist-umbruch',
  }));
}

/** Woher der Wert kommt: von Hand, Schnee, Wind oder Nutzlast. */
export function quellenschalter(wert, setzen) {
  return schalter(t('Woher'), wahl('quellen'), 'quelle', wert, setzen,
    t('Den Wert selbst eingeben, aus der App «Schnee und Wind» oder aus der Nutzung nehmen'));
}

/** Wie breit der Streifen ist, dessen Last der Stab trägt -- `angabe` die des Kerns zum Feld. */
function breitenzeile(wert, setzen, angabe) {
  const zeile = cadZeile(t('Einflussbreite'), zahlfeldMitVar({
    wert: wert('aus.breite'), schritt: 0.5, angabe, beiAenderung: setzen('aus.breite'),
    titel: t('Wie breit der Streifen ist, der seine Last auf den Stab abgibt – bei Bindern ihr Abstand'),
  }), angabe.einheit);
  zeile.classList.add('ist-lang');
  return zeile;
}

/** Was der Kern zur gewählten Last fand, als Zeilen: ihr Wert, am Stab mal die Breite, und woher er ist. */
function ergebniszeilen(ergebnis, stab, wert) {
  if (!ergebnis) return [];
  return [
    el('p.cad-info', {
      text: stab ? t('{q} kN/m² · {breite} m = {wert} kN/m', {
        q: zahlText(ergebnis.q, 2), breite: zahlText(wert('aus.breite'), 2), wert: zahlText(ergebnis.last, 2),
      }) : `${zahlText(ergebnis.last, 2)} kN/m²`,
    }),
    el('p.cad-hinweis-klein', { text: ergebnis.name }),
  ];
}

/** Die Felder einer Nutzlast: wofür die Fläche genutzt wird, und was neben der Flächenlast zu prüfen bleibt. */
function nutzungsfelder(wert, setzen, stab, ergebnis) {
  const nutzung = wahl('nutzungen').find((n) => n.wert === wert('aus.nutzung'));
  return [
    schalter(t('Nutzung'), wahl('nutzungen'), 'nutzung', wert, setzen, t('Wofür die Fläche genutzt wird')),
    stab ? breitenzeile(wert, setzen, feldangabe(stab, 'breite')) : null,
    ...ergebniszeilen(ergebnis, stab, wert),
    nutzung ? el('p.cad-hinweis-klein', { text: nutzung.einzellast }) : null,
    el('p.cad-hinweis-klein', { text: t('Lager und Fabriken: den Wert von Hand eingeben, die Norm gibt keinen vor.') }),
  ];
}

/**
 * Die Felder der Wahl, wenn der Wert nicht von Hand ist: aus der Nutzung
 * oder von einem Gebäude. `wert(feld)`
 * und `setzen(feld)` wie überall im Fenster, die Felder unter `aus.`;
 * `kennung` das Bauteil, zu dem die Last gehört; `stab` seine Klasse der Wahl
 * am Stab, ohne sie liegt die Last auf einer Decke; `imRaum`, ob der Stab
 * es tut; `ergebnis`, was der Kern zur einen gewählten Last fand.
 */
export function herkunftFelder(wert, setzen, {
  kennung, stab = null, imRaum = false, ergebnis = null,
}) {
  const quelle = wert('aus.quelle');
  if (quelle === VAR) {
    return [el('p.cad-hinweis-klein', { text: t('Verschiedene Quellen – ihre Werte einzeln bearbeiten.') })];
  }
  if (quelle === 'nutzlast') return nutzungsfelder(wert, setzen, stab, ergebnis);
  const gebaeude = wert('aus.gebaeude');
  const alle = zustand.projekt.schnee_wind.map((v) => ({ kennung: v.kennung, name: v.name }));
  const liste = wahlBlock(t('Gebäude'), bauteilliste({
    alle: gebaeude === VAR ? [{ kennung: VAR, name: 'Var' }, ...alle] : alle,
    gewaehlt: gebaeude, inSandbox: istSandbox(kennung),
    titel: t('Das Gebäude aus der App «Schnee und Wind», von dem die Last kommt'),
    setzen: setzen('aus.gebaeude'),
  }));
  if (!gebaeude) {
    return [liste, alle.length ? null : el('p.cad-hinweis-klein', {
      text: t('Ein Gebäude legt man in der App «Schnee und Wind» an.'),
    })];
  }
  const { einseitig, richtungen } = moeglich(gebaeude, wert('aus.phi'));
  const schnee = quelle === 'schnee';
  return [
    liste,
    // Ein Flachdach hat ein Lastbild; steht noch ein anderes da, muss man es ändern können.
    schnee && !(einseitig && wert('aus.lastbild') === 'gleich')
      ? schalter(t('Lastbild'), wahl('lastbilder'), 'lastbild', wert, setzen, t('Wie der Schnee auf dem Dach liegt')) : null,
    schnee && !einseitig
      ? schalter(t('Dachseite'), wahl('seiten'), 'seite', wert, setzen, t('Links und rechts wie im Bild der App')) : null,
    ...(schnee ? [] : [
      schalter(t('Windrichtung'), richtungen, 'phi', wert, setzen, t('Woher der Wind kommt, wie im Bild der App')),
      schalter(t('Fläche'), stab ? wahl('flaechen')
        : wahl('flaechen').filter((f) => wahl('dachflaechen').includes(f.wert)), 'flaeche', wert, setzen,
      t('Auf welche Fläche des Gebäudes der Wind drückt')),
      schalter(t('Druck'), wahl('druecke'), 'druck', wert, setzen,
        t('Innen kann der Wind drücken oder ziehen; darum gibt es je Fläche zwei Werte')),
    ]),
    stab ? breitenzeile(wert, setzen, feldangabe(stab, 'breite')) : null,
    stab && !schnee && imRaum
      ? schalter(t('Achse'), wahl('querachsen'), 'quer', wert, setzen, t('In welcher Achse des Stabs der Wind wirkt')) : null,
    stab && !schnee ? schalterzeile(t('umgekehrt'), jaNein(wert('aus.umgekehrt'), setzen('aus.umgekehrt'),
      t('Ein Druck zeigt ins Gebäude, wenn das System steht wie das Bild der App: links Wand links – '
        + 'steht es andersherum, hier umkehren'))) : null,
    ...ergebniszeilen(ergebnis, stab, wert),
  ];
}
