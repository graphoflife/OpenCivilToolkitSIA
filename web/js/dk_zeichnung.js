/**
 * dk_zeichnung.js -- das Zeichenfenster einer Decke: der Adapter.
 *
 * Gezeichnet wird ein Grundriss in Metern, x nach rechts und y nach oben
 * (Benutzer, 2026-10-23): Platten und Zonen als Umrisse, Linienlager und
 * Träger als Linien, Stützen an einem Knoten -- dazu Schnitte,
 * Linien, längs denen ein Ergebnisbild die Schnittkraft wie an einem Balken
 * zeigt (Benutzer, 2026-11-16); sie rechnen nicht mit. Alles hängt an
 * Knoten (`verbunden`): wo zwei Platten sich eine Ecke teilen oder eine Wand
 * an einer Platte entlangläuft, verschiebt man sie zusammen. Eine Stütze ist
 * ein eigener Eintrag an ihrem Knoten, gewählt wird aber der Knoten -- wie
 * ein Lager im Balkensystem; sein Fenster zeigt die Stütze.
 *
 * LASTEN:
 * Flächen-, Linien- und Punktlasten zeichnen die Werkzeuge in den Lastfall,
 * der in der Leiste gewählt ist (lastfaelle.js), wie im Balkensystem. Das
 * Fenster zeigt nur dessen Lasten, und nur sie lassen sich wählen. Eine
 * Punktlast steht wie eine Stütze an ihrem Knoten, die Last auf einer ganzen
 * Platte im Fenster der Platte.
 *
 * WAS DARUNTER LIEGT:
 * Was der Kern zur Zeichnung sagt (Anfrage `zeichnung`): wie die Last
 * auf die zwei Richtungen geht, oder wo die Streifen laufen -- umzuschalten
 * in der Leiste. Bis die Antwort auf die letzte Änderung da ist, bleibt die
 * vorige blass stehen, statt bei jedem Strich zu flackern. Die Meldungen
 * gelten nur, solange die Zeichnung dieselbe ist, nach der gefragt wurde.
 *
 * Die Seitenleiste steht in `dk_eigenschaften.js`, das Bild in
 * `dk_grundriss.js`. Gerechnet wird hier nichts.
 */

import { wahlSchalter } from './bausteine.js';
import { umrissVon } from './cad_ansicht.js';
import {
  amKnoten, cadApp, cadBereichMitListe, frischeAntwort, listeDes, listeZeichnen, meldungenJe, teilAnlegen,
  teilname, vorgabenVon,
} from './cad_app.js';
import { teilarten } from './cad_modell.js';
import {
  LASTLISTEN, deckenmeldungen, eigenschaften, neuEigenschaften, vorgabeBeton,
} from './dk_eigenschaften.js';
import { anteilText, grundriss } from './dk_grundriss.js';
import { el } from './dom.js';
import {
  aktiverLastfall, lastAnlegen, lastfallFuerNeue, lastfallLeiste,
} from './lastfaelle.js';
import { t } from './sprache.js';
import { eintragVon } from './zustand.js';

/** Eine Last braucht einen Lastfall -- ohne einen startet ihr Werkzeug nicht und sagt, wo er zu wählen ist. */
function lastBereit(a) {
  return Boolean(lastfallFuerNeue(a.dk));
}

/**
 * Meter, ein Raster bis 2 m und die Werkzeuge der Decke -- sie hängt an
 * ihren Knoten. Jedes Werkzeug ausser dem Knoten füllt eine Liste
 * (`liste`): seine Teile nach der Tafel des Kerns (`TEILE` in
 * opencivil/projekt/decke.py).
 */
const EINSTELLUNG = {
  werkzeuge: [
    { name: 'platte', liste: 'platten', text: t('Platte'), zeichen: 'cad-polygon', taste: 'p', form: 'polygon',
      neu: (v) => t('Platte {h} mm', { h: v.h }), titel: t('Platte – ein Umriss aus Ecken, mit Dicke und Beton') },
    { name: 'lager', liste: 'linienlager', text: t('Linienlager'), zeichen: 'cad-wand', taste: 'w', form: 'linie',
      titel: t('Linienlager – eine Wand oder ein Rand: vertikal gehalten, eingespannt oder beides') },
    { name: 'stuetze', liste: 'stuetzen', text: t('Stütze'), zeichen: 'cad-stuetze', taste: 's', form: 'knoten',
      titel: t('Stütze – an einen Knoten oder eine freie Stelle klicken') },
    { name: 'traeger', liste: 'traeger', text: t('Träger'), zeichen: 'cad-traeger', taste: 't', form: 'linie',
      titel: t('Träger – ein Unterzug oder ein Überzug, in der Streifenmethode ein starker Streifen in der Platte') },
    { name: 'zone', liste: 'zonen', text: t('Zone'), zeichen: 'cad-zone', taste: 'z', form: 'polygon',
      neu: (v) => t('Zone {anteil}', { anteil: anteilText(v.anteil) }),
      titel: t('Zone – dort geht ein eigener Anteil der Last in Richtung 1') },
    { name: 'flaechenlast', liste: 'flaechenlasten', text: t('Flächenlast'), zeichen: 'cad-flaechenlast', taste: 'q',
      form: 'polygon', bereit: lastBereit,
      titel: t('Flächenlast – ein Umriss im gewählten Lastfall; auf einer ganzen Platte im Fenster der Platte') },
    { name: 'linienlast', liste: 'linienlasten', text: t('Linienlast'), zeichen: 'cad-linienlast', taste: 'l',
      form: 'linie',
      bereit: lastBereit, titel: t('Linienlast – von Punkt zu Punkt, im gewählten Lastfall') },
    { name: 'punktlast', liste: 'punktlasten', text: t('Punktlast'), zeichen: 'cad-punktlast', taste: 'e', form: 'knoten',
      bereit: lastBereit, titel: t('Punktlast – an einen Knoten oder eine freie Stelle, im gewählten Lastfall') },
    { name: 'schnitt', liste: 'schnitte', text: t('Schnitt'), zeichen: 'cad-schnitt', taste: 'n', form: 'linie',
      titel: t('Schnitt – längs dieser Linie zeigt ein Ergebnisbild die Schnittkraft wie an einem Balken') },
    { name: 'knoten', text: t('Knoten'), zeichen: 'cad-knoten', taste: 'k', form: 'knoten' },
  ],
  einheit: 'm',
  raster: { stufen: [0.05, 0.1, 0.25, 0.5, 1, 2], vorgabe: 0.5 },
  stellen: 3,
  massstab: [0.2, 20000],
  verbunden: true,
};

/** Nur die gezeichneten Teile -- in jedem Verfahren. */
const NICHTS = { wert: 'nichts', beschriftung: t('nichts'), titel: t('Nur die gezeichneten Teile') };

/** Was unter den Teilen liegen kann, je Verfahren der Decke -- die Wahl in der Leiste. */
const UNTERLAGEN = {
  streifen: [
    { wert: 'aufteilung', beschriftung: t('Aufteilung'),
      titel: t('Wie die Last auf die zwei Richtungen geht: orange Richtung 1, gelb Richtung 2') },
    { wert: 'streifen', beschriftung: t('Streifen'),
      titel: t('Die Grenzen der Streifen beider Richtungen und die Stützenbereiche') },
    NICHTS,
  ],
  fem: [{ wert: 'netz', beschriftung: t('Netz'), titel: t('Die Dreiecke, mit denen die FEM rechnet') }, NICHTS],
};

/** Die Wahlen der Leiste im Verfahren der Decke des Fensters. */
const unterlagen = (a) => UNTERLAGEN[eintragVon(a.dk.kennung)?.verfahren] || UNTERLAGEN.streifen;

/**
 * Was unter den Teilen liegt: die Wahl -- gibt es sie im Verfahren der
 * Decke nicht, dessen erste. Die Wahl bleibt: zurück im Verfahren, gilt sie
 * wieder.
 */
export function unterlageVon(a) {
  const werte = unterlagen(a);
  return werte.some((w) => w.wert === a.dk.unterlage) ? a.dk.unterlage : werte[0].wert;
}

// ===========================================================================
// Das Fenster einer Decke
// ===========================================================================

/** Die Zeichenfenster der Decken, je Kennung eines (cad_app.js); ihr Zustand hängt als `a.dk` daran. */
const fensterVon = cadApp('dk', adapter, (a) => { a.dk = a.adapter.dk; });

/** Das Zeichenfenster einer Decke, samt der Liste darunter. Die Tafel ruft das bei jedem Neubau. */
export function zeichenbereich(decke, listeBauen) {
  const a = fensterVon(decke.kennung);
  const bereich = cadBereichMitListe(a, listeBauen);
  unterlageLeiste(a);
  lastfallLeiste(a, a.dk, a.dk.lastfallHuelle);
  return bereich;
}

/** Die Wahl, was unter den Teilen liegt -- neben den Werkzeugen. */
function unterlageLeiste(a) {
  a.dk.leiste?.replaceChildren(wahlSchalter({
    werte: unterlagen(a), gewaehlt: unterlageVon(a), titel: t('Was unter den Teilen liegt'),
    setzen: (w) => {
      a.dk.unterlage = w;
      unterlageLeiste(a);
      a.neuZeichnen();
      // Die Legende unter der Zeichnung gilt nur für die Aufteilung.
      listeZeichnen(a);
    },
  }));
}

// ===========================================================================
// Der Adapter
// ===========================================================================

/**
 * Was der Adapter einer Decke über die gemeinsame Grundlage hinaus weiss
 * (cad_app.js). Zu den Meldungen der Zeichnung nimmt er die des
 * Lastfalls, den das Fenster zeigt.
 */
function adapter(kennung) {
  const dk = {
    kennung, unterlage: 'aufteilung', leiste: null, lastfall: null, lastfallHuelle: null,
  };
  // Der Beton der nächsten Platte leer heisst der erste des Projekts (`vorgabeBeton`).
  const arten = teilarten('decke');
  return {
    dk,
    einstellung: EINSTELLUNG,
    achsen: ['x', 'y'],
    arten,
    vorgaben: vorgabenVon(arten),
    // Der Lastfall gleich neben den Werkzeugen, wie im Balkensystem -- dann die Unterlage.
    leisteZusatz: () => {
      dk.lastfallHuelle = el('span.bs-lastfallwahl');
      dk.leiste = el('span.dk-unterlagewahl');
      return el('span.dk-leistenzusatz', {}, [dk.lastfallHuelle, dk.leiste]);
    },
    name: teilname,
    punktAnlegen,
    linieAnlegen: (a, z, von, bis, werkzeug) => anlegen(a, z, werkzeug, { von, bis }),
    flaecheAnlegen: (a, z, knoten, werkzeug) => anlegen(a, z, werkzeug, {
      knoten, ...(werkzeug === 'platte' ? { beton: vorgabeBeton(a) } : {}),
    }),
    zeichnen,
    // Eine Last nur in dem Lastfall, den das Fenster zeigt -- die anderen sind nicht zu sehen.
    waehlbar: (art, e) => !['stuetzen', 'punktlasten'].includes(art.liste)
      && (!LASTLISTEN.includes(art.liste) || e.lastfall === aktiverLastfall(dk)),
    umriss: () => umrissVon((eintragVon(kennung)?.knoten || []).map((k) => [k.x, k.y]), [[0, 0], [10, 8]]),
    meldungen: deckenmeldungen,
    eigenschaften,
    neuEigenschaften,
  };
}

/**
 * Eine Stütze oder Punktlast an den Knoten -- gewählt bleibt der Knoten,
 * sein Fenster zeigt sie. Eine Last geht in den gezeigten Lastfall; ist
 * keiner mehr gewählt, seit das Werkzeug lief, bleibt es beim Knoten.
 */
function punktAnlegen(a, z, knoten, werkzeug) {
  if (werkzeug === 'stuetze') amKnoten(a, z, 'stuetzen', knoten, true);
  const lastfall = werkzeug === 'punktlast' && lastfallFuerNeue(a.dk);
  if (lastfall) amKnoten(a, z, 'punktlasten', knoten, true, { lastfall });
  return null;
}

/** Ein Teil der Liste des Werkzeugs -- eine Last im gezeigten Lastfall, ohne einen keine. */
function anlegen(a, z, werkzeug, felder) {
  const liste = listeDes(a, werkzeug);
  return LASTLISTEN.includes(liste) ? lastAnlegen(a, a.dk, z, liste, felder) : teilAnlegen(a, z, liste, felder);
}

// ===========================================================================
// Zeichnen
// ===========================================================================

/**
 * Die Teile auf dem, was der Kern zuletzt sagte -- blass, bis die Antwort
 * auf die letzte Änderung da ist, statt bei jedem Strich zu flackern.
 */
function zeichnen(a, g) {
  const z = eintragVon(a.dk.kennung);
  if (!z) return;
  const { fehler, texte } = meldungenJe(a);
  const letzte = a.adapter.kern.antwort;
  const daten = letzte && { ...letzte, veraltet: !frischeAntwort(a) };
  g.append(grundriss(a.v, z, daten, {
    was: unterlageVon(a), fehler, texte, lastfall: aktiverLastfall(a.dk),
  }));
}
