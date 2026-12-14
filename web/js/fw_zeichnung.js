/**
 * fw_zeichnung.js -- das Zeichenfenster eines Fachwerkmodells: Adapter und Seitenleiste.
 *
 * Gezeichnet wird eine Scheibe in Metern, x nach rechts und y nach oben, wie
 * die Decke: Scheiben und Löcher als Umrisse, Lager und Lasten an Knoten.
 * Alles hängt an Knoten (`verbunden`): ein Lager an einer Ecke verschiebt
 * sich mit ihr. Lager und Last wählt man nicht für sich, sondern ihren
 * Knoten, wie eine Stütze der Decke: sein Fenster zeigt sie, je mit einem
 * Schalter, der sie an- und abstellt.
 *
 * WAS DER KERN SAGT:
 * Anfrage `zeichnung`: die Meldungen -- ein Lager neben der
 * Scheibe, eine Scheibe, die sich noch bewegen kann. Sie gelten nur,
 * solange die Zeichnung dieselbe ist, nach der gefragt wurde.
 *
 * Das Bild steht in `fw_bild.js`. Gerechnet wird hier nichts; Einheiten und
 * Grenzen der Felder sagt der Kern (`katalog.felder`).
 */

import {
  gemeinsam, mitVar, wahlBlock, wahlSchalter,
} from './bausteine.js';
import { umrissVon } from './cad_ansicht.js';
import {
  amKnoten, auswahlEigenschaften, auswahltitel, cadApp, cadBereichMitListe, jaNein, lagefelder, listeDes,
  meldungenJe, meldungszeilen, teilname, vorgabe, vorgabenVon, zahlfeldMitVar, zugleich,
} from './cad_app.js';
import { teilarten } from './cad_modell.js';
import { cadZeile, schalterzeile } from './cad_palette.js';
import { el } from './dom.js';
import { scheibe } from './fw_bild.js';
import { t } from './sprache.js';
import { eintragVon, feldangabe, katalog } from './zustand.js';

/**
 * Meter und ein Raster bis 2 m, wie die Decke -- das Modell hängt an seinen
 * Knoten. Jedes Werkzeug ausser dem Knoten füllt eine Liste (`liste`): seine
 * Teile nach der Tafel des Kerns (`TEILE` in opencivil/projekt/fachwerkmodell.py).
 */
const EINSTELLUNG = {
  werkzeuge: [
    { name: 'scheibe', liste: 'scheiben', text: t('Scheibe'), zeichen: 'cad-scheibe', taste: 's', form: 'polygon',
      titel: t('Scheibe – ein Umriss aus Ecken; liegen mehrere da, ist Material, wo eine von ihnen ist') },
    { name: 'loch', liste: 'loecher', text: t('Loch'), zeichen: 'cad-loch', taste: 'o', form: 'polygon',
      titel: t('Loch – in seinem Innern ist kein Material, auf seinem Rand schon') },
    { name: 'lager', liste: 'lager', text: t('Lager'), zeichen: 'halt-xy', taste: 'a', form: 'knoten',
      titel: t('Lager – an einen Knoten oder eine freie Stelle klicken, am Rand oder innen') },
    { name: 'last', liste: 'lasten', text: t('Last'), zeichen: 'cad-punktlast', taste: 'q', form: 'knoten',
      titel: t('Last – eine Punktlast an einen Knoten oder eine freie Stelle, in jeder Richtung') },
    { name: 'knoten', text: t('Knoten'), zeichen: 'cad-knoten', taste: 'k', form: 'knoten' },
  ],
  einheit: 'm',
  raster: { stufen: [0.05, 0.1, 0.25, 0.5, 1, 2], vorgabe: 0.5 },
  stellen: 3,
  massstab: [0.2, 20000],
  verbunden: true,
};

// ===========================================================================
// Das Fenster eines Fachwerkmodells
// ===========================================================================

/** Die Zeichenfenster der Fachwerkmodelle, je Kennung eines (cad_app.js); ihr Zustand hängt als `a.fw` daran. */
const fensterVon = cadApp('fw', adapter, (a) => { a.fw = a.adapter.fw; });

/** Das Zeichenfenster eines Fachwerkmodells, samt der Liste darunter. Die Tafel ruft das bei jedem Neubau. */
export function zeichenbereich(modell, listeBauen) {
  return cadBereichMitListe(fensterVon(modell.kennung), listeBauen);
}

/**
 * Was der Adapter eines Fachwerkmodells über die gemeinsame Grundlage
 * hinaus weiss (cad_app.js). Lager und Last wählt man an ihrem Knoten
 * (`waehlbar`), wie eine Stütze der Decke.
 */
function adapter(kennung) {
  const arten = teilarten('fachwerkmodell');
  return {
    fw: { kennung },
    einstellung: EINSTELLUNG,
    achsen: ['x', 'y'],
    arten,
    vorgaben: vorgabenVon(arten),
    name: teilname,
    punktAnlegen,
    zeichnen,
    waehlbar: (art) => art.form !== 'punkt',
    umriss: () => umrissVon((eintragVon(kennung)?.knoten || []).map((k) => [k.x, k.y]), [[0, 0], [6, 3]]),
    // Unter der Zeichnung auch, was zum Fachwerk zu sagen ist: wo noch keines gesucht ist, welche Last offen bleibt.
    meldungen: (_, antwort) => [...antwort.meldungen, ...antwort.zum_fachwerk],
    eigenschaften,
    neuEigenschaften,
  };
}

/**
 * Ein Lager oder eine Last an den Knoten, je Knoten eines und eine --
 * gewählt bleibt der Knoten, sein Fenster zeigt sie.
 */
function punktAnlegen(a, z, knoten, werkzeug) {
  const liste = listeDes(a, werkzeug);
  if (liste) amKnoten(a, z, liste, knoten, true);
  return null;
}

/** Das Modell, darüber rot, was der Kern an einem Teil beanstandet. */
function zeichnen(a, g) {
  const z = eintragVon(a.fw.kennung);
  if (!z) return;
  g.append(scheibe(a.v, z, meldungenJe(a)));
}

// ===========================================================================
// Die Seitenleiste
// ===========================================================================

/**
 * Ein Zahlenfeld mit Beschriftung und der Einheit des Kerns -- `klasse` ist
 * der Name der Einträge im Katalog, `wert(feld)` das Gemeinsame der
 * gewählten, `setzen(feld)` schreibt.
 */
function feldzeile(klasse, feld, beschriftung, wert, setzen, { schritt = 1, titel } = {}) {
  const angabe = feldangabe(klasse, feld);
  return cadZeile(beschriftung, zahlfeldMitVar({
    wert: wert(feld), schritt, angabe, titel, beiAenderung: setzen(feld),
  }), angabe.einheit || '');
}

/** Die Felder je Art, für die Vorgabe eines Werkzeugs wie für gewählte Teile. */
const FELDER = {
  lager: (wert, setzen) => [wahlBlock(t('Hält'), wahlSchalter({
    werte: mitVar(katalog('fachwerkmodell', 'halt'), wert('halt')),
    gewaehlt: wert('halt'), setzen: setzen('halt'), titel: t('In welchen Richtungen das Lager die Scheibe hält'),
  }))],
  lasten: (wert, setzen) => [
    feldzeile('scheibenlast', 'F_h', 'F_h', wert, setzen, { schritt: 10, titel: t('Waagrecht, nach rechts positiv') }),
    feldzeile('scheibenlast', 'F_v', 'F_v', wert, setzen, { schritt: 10, titel: t('Senkrecht, nach unten positiv') }),
  ],
};

/** Die Felder für das, was ein Werkzeug als Nächstes anlegt -- eine Scheibe und ein Loch haben keine. */
function neuEigenschaften(a, werkzeug) {
  const liste = listeDes(a, werkzeug);
  if (!FELDER[liste]) return { inhalt: [], schluessel: werkzeug };
  const v = a.adapter.vorgaben[liste];
  const { wert, setzen } = vorgabe(a, v);
  return { inhalt: FELDER[liste](wert, setzen), schluessel: JSON.stringify([werkzeug, v]) };
}

/** Was gewählt ist (cad_app.js): Knoten -- mit Lager und Last -- oder Scheiben und Löcher. */
function eigenschaften(a) {
  return auswahlEigenschaften(a, { knoten: knotenEigenschaften, sonst: teilEigenschaften });
}

/**
 * Lager oder Last der gewählten Knoten: ein Schalter, dann ihre Felder --
 * nur, wenn jeder gewählte Knoten eines hat, sonst stünde da, was nur für
 * einige gilt.
 */
function anhangFelder(a, z, knoten, liste, titel) {
  const teile = knoten.map((k) => z[liste].find((e) => e.knoten === k) || null);
  const zeilen = [schalterzeile(a.modell.artVon.get(liste).heisst, jaNein(gemeinsam(teile.map(Boolean)),
    (w) => a.aendern((zz) => {
      for (const k of knoten) amKnoten(a, zz, liste, k, w);
    }), titel))];
  if (teile.some((e) => !e)) return zeilen;
  const kennungen = teile.map((e) => e.kennung);
  const { wert, setzen } = zugleich(a, z, liste, kennungen);
  return [...zeilen, ...FELDER[liste](wert, setzen), ...meldungszeilen(a, kennungen)];
}

/** Gewählte Knoten: ihre Lage (cad_app.js), ihr Lager und ihre Last. */
function knotenEigenschaften(a, z, knoten) {
  return {
    titel: auswahltitel(a, knoten, 'knoten'),
    inhalt: [
      ...lagefelder(a, z, knoten),
      ...anhangFelder(a, z, knoten, 'lager', t('Ein Lager an diesem Knoten')),
      ...anhangFelder(a, z, knoten, 'lasten', t('Eine Punktlast an diesem Knoten')),
      ...meldungszeilen(a, knoten),
    ],
  };
}

/** Gewählte Scheiben oder Löcher: ohne Felder, nur was der Kern zu ihnen sagt. */
function teilEigenschaften(a, z, kennungen, liste) {
  const meldungen = meldungszeilen(a, kennungen);
  return {
    titel: auswahltitel(a, kennungen, liste),
    inhalt: meldungen.length ? meldungen : [el('p.cad-hinweis-klein', {
      text: liste === 'loecher' ? t('Ein Loch nimmt das Material in seinem Innern weg.')
        : t('Ihre Ecken verschiebt man mit V; ein Loch zeichnet man darüber.'),
    })],
  };
}
