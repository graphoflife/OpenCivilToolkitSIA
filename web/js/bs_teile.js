/**
 * bs_teile.js -- was Zeichnung, Seitenleiste und Panels eines
 * Balkensystems gemeinsam brauchen.
 *
 * Ein Balkensystem ist eben (2D) oder räumlich (3D), oder eben und
 * analytisch -- ohne Zahlen, in Vielfachen von L, EI, EA, q, F und M; alle
 * nutzen dieselben Module. Was eine Art anders hat, sagt ihr Katalog
 * (`systemkatalog`): die Achsen, die Felder eines Lagers, die Linienlager,
 * die Richtungen der Lasten, die Grössen der Ergebnisse, und ob ihre Zahlen
 * genau sind (bs_zahlen.js). Welche Art ein System ist, sagt die Liste des
 * Projekts, in der es steht (`systemart`).
 *
 * Dazu die Teile mit Kennung aus der Tafel des Kerns (`teilart`,
 * `elemente`), die Art einer Last nach seinem Katalog, die Last zu einer
 * Kennung und der Name eines Materials. Die Antwort des Kerns zum Fenster
 * führt cad_app.js, den Lastfall, den es zeigt, lastfaelle.js. Nichts davon
 * rechnet: es liest die Beschreibung, den Katalog und die Materialien des
 * Projekts.
 */

import { ARTEN } from './arten.js';
import { teilarten } from './cad_modell.js';
import {
  anzeigename, eintragVon, katalog, neueKennung, stellung, stellungWort, zustand,
} from './zustand.js';

/**
 * Die Art eines Systems -- 'balkensystem', 'balkensystem3d' oder
 * 'balkensystem_analytisch': die der Liste, in der es steht.
 */
export function systemart(kennung) {
  return ARTEN.find((x) => (zustand.projekt?.[x.liste] || []).some((e) => e.kennung === kennung))?.art;
}

/**
 * Was der Kern im Katalog einer Art von Balkensystem sagt -- eben und im
 * Raum dieselben Schlüssel, analytisch die, die es braucht, und `genau`
 * (opencivil/web/systemkatalog.py).
 */
export function systemkatalog(art, ...pfad) {
  return katalog(art, ...pfad);
}

/** Die Liste des Projekts, in der die Systeme einer Art stehen. */
export function systemliste(art) {
  return ARTEN.find((x) => x.art === art).liste;
}

/** Die Art einer Last auf einem Stab nach dem Katalog: wie sie heisst, ob verteilt, ob eine Kraft, ihre Einheit. */
export function lastart(art, wert) {
  return stellung(systemkatalog(art, 'lastarten'), wert);
}

/**
 * Die Art einer Last an einem Knoten -- Kraft oder Moment, oder ein Lager,
 * das sich verschiebt oder dreht (`zwang`) -- mit denselben Angaben.
 */
export function knotenlastart(art, wert) {
  return stellung(systemkatalog(art, 'knotenlastarten'), wert);
}

/**
 * Was das Werkzeug «Last» anlegen kann: jede Last auf einem Stab -- an
 * einem Knoten wird sie zu Kraft oder Moment -- und, was es nur an einem
 * Knoten gibt, ein Lager, das sich verschiebt oder dreht.
 */
export function werkzeuglastarten(art) {
  return [...systemkatalog(art, 'lastarten'),
    ...systemkatalog(art, 'knotenlastarten').filter((x) => x.zwang)];
}

/** Eine Art des Werkzeugs «Last» (`werkzeuglastarten`). */
export function werkzeuglastart(art, wert) {
  return stellung(werkzeuglastarten(art), wert);
}

/** Eine Richtung einer Last nach dem Katalog -- mit Vektor im System oder der Achse des Stabs. */
export function lastrichtung(art, wert) {
  return stellung(systemkatalog(art, 'richtungen'), wert);
}

/** Wie ein Lager hält, je Richtung: «x fest · z fest · φ frei». */
export function lagertext(art, lager) {
  const halt = systemkatalog(art, 'halt');
  return systemkatalog(art, 'lagerfelder').map((x) => `${x.zeichen} ${stellungWort(halt, lager[x.feld])}`).join(' · ');
}

/**
 * Ob eine Linie ein Stab ist: im Balkensystem mit Zahlen, sobald sie einen
 * Querschnitt hat -- ohne ist sie nur eine Linie, etwa für eine Bettung --;
 * im System analytisch hat eine Linie keinen Querschnitt und ist immer ein
 * Stab, mit einem Vielfachen von EI und EA.
 */
export function istStab(l) {
  return !('querschnitt' in l) || Boolean(l.querschnitt);
}

/**
 * Ob die Linien einer Art einen Querschnitt und ein Material haben -- im
 * System analytisch nicht: dort ist jede ein Stab (`istStab`). Das sagt die
 * Vorlage des Kerns für eine Linie.
 */
export function mitQuerschnitt(art) {
  return 'querschnitt' in katalog('vorlagen', systemkatalog(art, 'klassen', 'linie'));
}

/** Jede Last des Systems -- auf den Linien und an den Knoten. */
export function alleLasten(z) {
  return [...z.linien.flatMap((l) => l.lasten), ...z.knotenlasten];
}

/**
 * Die Art der Teile einer Liste aus der Tafel des Kerns (`TEILE`,
 * opencivil/projekt/staebe.py): Vorsilbe, Name einzeln und mehrere, Form.
 * Bis 2026-12-11 schrieb die Seite die Vorsilben selbst, an neun Stellen.
 */
export function teilart(art, liste) {
  return systemkatalog(art, 'teile').find((t) => t.liste === liste);
}

/**
 * Die Kennung einer neuen Last: über jeder, die das System je vergeben hat
 * -- eine Kennung kommt nie wieder, wie bei Knoten und Linien und wie im
 * Kern (`neue_kennung`). Stab- und Knotenlasten zählen zusammen, mit der
 * Vorsilbe der Lasten an Knoten. Bis 2026-11-21 nahm sie die grösste
 * vorhandene plus eins: nach dem Löschen von P5 hiess die nächste wieder P5.
 */
export function naechsteLast(art, z) {
  return neueKennung(z, teilart(art, 'knotenlasten').vorsilbe, alleLasten(z));
}

/**
 * Die Elemente eines Systems im Zeichenfenster (cad_modell.js): was die
 * Tafel des Kerns zeichnet (`teilarten`) -- Linien, Lager und Lasten an
 * Knoten. Gewählt werden Linien und Knoten: ein Lager gehört seinem Knoten
 * (`waehlbar` in bs_zeichnung.js). Eine Knotenlast wählt man an ihrem
 * Pfeil, wie jede Last (`anhaenge`). Eine kopierte Linie nimmt ihre Lasten
 * mit, jede mit einer neuen Kennung (`kopiert`); bis 2026-12-10 behielten
 * sie die alte, und zwei Lasten hiessen gleich.
 */
export function elemente(art) {
  const kopiert = (z, linie) => { for (const last of linie.lasten) last.kennung = naechsteLast(art, z); };
  return teilarten(art).map((t) => (t.liste === 'linien' ? { ...t, kopiert } : t));
}

/** Die Last zu einer Kennung -- `{last, linie}` oder `{last, knoten}` -- oder null. */
export function lastVon(z, kennung) {
  for (const l of z.linien) {
    const last = l.lasten.find((x) => x.kennung === kennung);
    if (last) return { last, linie: l };
  }
  const p = z.knotenlasten.find((x) => x.kennung === kennung);
  return p ? { last: p, knoten: p.knoten } : null;
}

/**
 * Wie ein Material des Systems heisst: ein Beton, Baustahl oder Holz wie im
 * Projekt, ein eigenes mit seinem Namen.
 */
export function materialname(m) {
  if (m.art === 'eigen') return m.name || m.kennung;
  const stoff = eintragVon(m.stoff);
  return stoff ? anzeigename(stoff) : `– ${katalog('materialarten', m.art, 'kein')} –`;
}
