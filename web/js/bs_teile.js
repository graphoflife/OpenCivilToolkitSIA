/**
 * bs_teile.js -- was Zeichnung, Seitenleiste und Panels eines
 * Balkensystems gemeinsam brauchen.
 *
 * Ein Balkensystem ist eben (2D) oder räumlich (3D); beide nutzen dieselben
 * Module. Was eine Art anders hat, sagt ihr Katalog (`systemkatalog`): die
 * Achsen, die Felder eines Lagers, die Linienlager, die Richtungen der
 * Lasten, die Grössen der Ergebnisse. Welche Art ein System ist, sagt die
 * Liste des Projekts, in der es steht (`systemart`).
 *
 * Dazu die Art einer Last nach dem Katalog des Kerns, die Last zu einer
 * Kennung und der Name eines Materials. Die Antwort des Kerns zum Fenster
 * führt cad_app.js, den Lastfall, den es zeigt, lastfaelle.js. Nichts davon
 * rechnet: es liest die Beschreibung, den Katalog und die Materialien des
 * Projekts.
 */

import { ARTEN } from './arten.js';
import { eintragVon, katalog, neueKennung, zustand } from './zustand.js';

/** Die Art eines Systems -- 'balkensystem' oder 'balkensystem3d': die der Liste, in der es steht. */
export function systemart(kennung) {
  return ARTEN.find((x) => (zustand.projekt?.[x.liste] || []).some((e) => e.kennung === kennung))?.art;
}

/**
 * Was der Kern im Katalog einer Art von Balkensystem sagt -- beide haben
 * dieselben Schlüssel (opencivil/web/systemkatalog.py).
 */
export function systemkatalog(art, ...pfad) {
  return katalog(art, ...pfad);
}

/** Ob eine Art von Balkensystem im Raum liegt: drei Achsen statt zwei. */
export function raeumlich(art) {
  return systemkatalog(art, 'achsen').length === 3;
}

/** Die Liste des Projekts, in der die Systeme einer Art stehen. */
export function systemliste(art) {
  return ARTEN.find((x) => x.art === art).liste;
}

/** Die Art einer Last auf einem Stab nach dem Katalog: wie sie heisst, ob verteilt, ob eine Kraft, ihre Einheit. */
export function lastart(art, wert) {
  return systemkatalog(art, 'lastarten').find((x) => x.wert === wert) || { beschriftung: wert, einheit: '' };
}

/** Die Art einer Last an einem Knoten -- Kraft oder Moment -- mit denselben Angaben. */
export function knotenlastart(art, wert) {
  return systemkatalog(art, 'knotenlastarten').find((x) => x.wert === wert) || { beschriftung: wert, einheit: '' };
}

/** Eine Richtung einer Last nach dem Katalog -- mit Vektor im System oder der Achse des Stabs. */
export function lastrichtung(art, wert) {
  return systemkatalog(art, 'richtungen').find((x) => x.wert === wert) || null;
}

/** Wie ein Lager hält, je Richtung: «x fest · z fest · φ frei». */
export function lagertext(art, lager) {
  return systemkatalog(art, 'lagerfelder').map((x) => `${x.zeichen} ${lager[x.feld]}`).join(' · ');
}

/** Jede Last des Systems -- auf den Linien und an den Knoten. */
export function alleLasten(z) {
  return [...z.linien.flatMap((l) => l.lasten), ...z.knotenlasten];
}

/**
 * Die Kennung einer neuen Last: über jeder, die das System je vergeben hat
 * -- eine Kennung kommt nie wieder, wie bei Knoten und Linien und wie im
 * Kern (`neue_kennung`). Stab- und Knotenlasten zählen zusammen. Bis
 * 2026-11-21 nahm sie die grösste vorhandene plus eins: nach dem Löschen
 * von P5 hiess die nächste wieder P5.
 */
export function naechsteLast(z) {
  return neueKennung(z, 'P', alleLasten(z));
}

/**
 * Die Elemente eines Systems im Zeichenfenster (cad_modell.js). Gewählt
 * werden Linien und Knoten: ein Lager gehört seinem Knoten (`waehlbar` in
 * bs_zeichnung.js). Eine Knotenlast wählt man an ihrem Pfeil, wie jede
 * Last (`anhaenge`). Eine kopierte Linie nimmt ihre Lasten mit, jede mit
 * einer neuen Kennung (`kopiert`); bis 2026-12-10 behielten sie die alte,
 * und zwei Lasten hiessen gleich.
 */
export const ELEMENTE = [
  {
    liste: 'linien', form: 'linie', vorsilbe: 'L', rang: 0,
    kopiert: (z, linie) => { for (const last of linie.lasten) last.kennung = naechsteLast(z); },
  },
  { liste: 'lager', form: 'punkt', vorsilbe: 'A', rang: 1 },
  { liste: 'knotenlasten', form: 'punkt', vorsilbe: 'P', rang: 2 },
];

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
  return stoff ? stoff.name || stoff.sorte : `– ${katalog('materialarten', m.art, 'kein')} –`;
}
