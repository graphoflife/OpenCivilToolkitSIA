/**
 * dk_eigenschaften.js -- die Seitenleiste im Zeichenfenster einer Decke.
 *
 * Was ein Werkzeug als Nächstes anlegt (`neuEigenschaften`) und was gewählt
 * ist (`eigenschaften`): je Knoten -- mit seiner Stütze und Punktlast --,
 * Platte -- mit der Last auf ihr --, Linienlager, Träger, Zone oder Last
 * seine Felder; ein Schnitt hat keine, nur wo sein Bild zu holen ist. Sind
 * mehrere derselben Art gewählt, ändert das Fenster alle zugleich; was sie
 * gemeinsam haben, steht da, sonst «Var» -- wie im
 * Balkensystem. Eine Stütze und eine Punktlast wählt man nicht für sich:
 * sie stehen im Fenster ihres Knotens, wie ein Lager im Balkensystem -- die
 * Punktlast wie in der Wand (`punktlastFelder` in lastfaelle.js). Die
 * Lasten gelten dem Lastfall, den das Fenster zeigt (lastfaelle.js). Was
 * nur die Streifenmethode liest -- die Richtungen einer Platte, die Stufe
 * eines Trägers, der Stützenbereich --, steht nur, wenn die Decke nach ihr
 * rechnet.
 *
 * Vom Zeichenfenster kennt es nur `a`: was die Werkzeuge vorgeben
 * (`a.adapter.vorgaben`) und das Modell. Was jedes Fenster mit Zeichnung gleich
 * hat -- die Antwort des Kerns, die Auswahl nach Listen, Felder für mehrere,
 * die Lage der Knoten, die Meldungen --, steht in cad_app.js. Einheiten und
 * Grenzen der Felder sagt der Kern (`katalog.felder`). Gerechnet wird hier
 * nichts.
 */

import {
  VAR, gemeinsam, materialliste, mitVar, wahlBlock, wahlSchalter,
} from './bausteine.js';
import { zahlText } from './cad_ansicht.js';
import {
  amKnoten, auswahlEigenschaften, auswahltitel, feldSetzen, feldwert, frischeAntwort, jaNein, laengenzeile, lagefelder, listeDes,
  meldungszeilen, vorgabe, zahlfeldMitVar, zugleich,
} from './cad_app.js';
import { cadZeile, schalterzeile } from './cad_palette.js';
import { el } from './dom.js';
import {
  aktiverLastfall, gezeigterLastfall, lastfallText, lastfallWaehlen, lastfallZeile, punktlastFelder,
} from './lastfaelle.js';
import { t } from './sprache.js';
import { herkunftFelder, genommen, quellenschalter } from './sw_last.js';
import {
  ausVorlage, eintragVon, feldangabe, gueltigesMaterial,
} from './zustand.js';

/**
 * Was der Kern in seiner Antwort meldet (cad_app.js): zur Decke, und zum
 * Lastfall, den das Fenster zeigt -- mit dessen Namen davor.
 */
export function deckenmeldungen(a, antwort) {
  const lf = gezeigterLastfall(a.dk);
  const fall = lf && (antwort.faelle || []).find((f) => f.name === lf.name);
  return [...antwort.meldungen, ...(fall?.meldungen || []).map((m) => ({
    ...m, text: t('«{name}»: {text}', { name: lf.name, text: m.text }),
  }))];
}

/**
 * Der Beton, den eine neue Platte bekommt: der gewählte, sonst der erste des
 * Projekts. Bis 2026-11-19 blieb ein gelöschter Beton gewählt, und jede neue
 * Platte verwies ins Leere.
 */
export function vorgabeBeton(a) {
  return gueltigesMaterial(feldangabe('deckenplatte', 'beton').stoffe, a.adapter.vorgaben.platten.beton);
}

/**
 * Ein Zahlenfeld mit Beschriftung und der Einheit des Kerns. `klasse` ist
 * der Name der Einträge im Katalog (`deckenplatte`), `wert(feld)` das
 * Gemeinsame der gewählten, `setzen(feld)` schreibt.
 */
function feldzeile(klasse, feld, beschriftung, wert, setzen, { schritt = 1, titel } = {}) {
  const angabe = feldangabe(klasse, feld);
  return cadZeile(beschriftung, zahlfeldMitVar({
    wert: wert(feld), schritt, angabe, titel, beiAenderung: setzen(feld),
  }), angabe.einheit || '');
}

/**
 * Die Richtungen der Rechnung, je gewählte Platte (`von_selbst` ihrer
 * Antwort, in Grad) -- null, solange sie nicht da sind. Ohne Platte,
 * für die nächste, die das Werkzeug zeichnet: gar keine.
 */
function richtungenVonSelbst(a, platten) {
  const von = frischeAntwort(a)?.von_selbst || {};
  return platten.map((p) => von[p.kennung] || null);
}

/** Was die Rechnung als Richtungen wählt, unter dem Schalter «automatisch». */
function gewaehlteRichtungen(richtungen) {
  const hinweis = (text) => el('p.cad-hinweis-klein', { text });
  if (!richtungen) return hinweis(t('Die Rechnung legt sie entlang der Ränder der Platte.'));
  if (richtungen.includes(null)) {
    return hinweis(t('Entlang der Ränder – die Richtungen stehen da, sobald die Decke rechnet.'));
  }
  const gemeinsame = gemeinsam(richtungen.map((r) => JSON.stringify(r)));
  if (gemeinsame === VAR) return hinweis(t('Je Platte entlang ihrer Ränder – sie unterscheiden sich.'));
  const [r1, r2] = JSON.parse(gemeinsame);
  return hinweis(t('Entlang der Ränder: Richtung 1 {r1}°, Richtung 2 {r2}°.', {
    r1: zahlText(r1, 1), r2: zahlText(r2, 1),
  }));
}

/**
 * Die Felder je Art -- für die Vorgabe eines Werkzeugs wie für gewählte
 * Teile; `wert` und `setzen` wie bei `feldzeile`, `streifen`, ob die Decke
 * nach der Streifenmethode rechnet.
 */
const FELDER = {
  // `richtungen`: was die Rechnung je gewählte Platte als Richtungen wählt (`richtungenVonSelbst`).
  platten: (wert, setzen, { streifen, richtungen = null }) => {
    const vonHand = wert('richtungen_von_hand');
    const stoff = feldzeile('deckenplatte', 'h', t('Dicke h'), wert, setzen, { schritt: 10 });
    const beton = cadZeile(t('Beton'), materialliste({
      angabe: feldangabe('deckenplatte', 'beton'), gewaehlt: wert('beton'), setzen: setzen('beton'),
      titel: streifen ? t('E_cm und das Gewicht der Platte kommen von ihm')
        : t('E_cm, ν_c und das Gewicht der Platte kommen von ihm'),
    }));
    if (!streifen) return [stoff, beton];
    return [
      stoff,
      beton,
      wahlBlock(t('Richtungen'), wahlSchalter({
        werte: mitVar([
          {
            wert: false, beschriftung: t('automatisch'),
            titel: t('Entlang der Ränder – Platten, die aneinanderstossen, gleich, '
              + 'damit die Streifen über die Fuge laufen'),
          },
          { wert: true, beschriftung: t('von Hand'), titel: t('Richtung 1 und 2 in Grad gegen x') },
        ], vonHand),
        gewaehlt: vonHand, setzen: setzen('richtungen_von_hand'),
        titel: t('In diesen zwei Richtungen tragen die Streifen der Platte'),
      })),
      ...(vonHand === true ? [
        feldzeile('deckenplatte', 'richtung_1', t('Richtung 1'), wert, setzen, {
          schritt: 15, titel: t('In diese Richtung tragen die Streifen der Richtung 1 – in Grad gegen x'),
        }),
        feldzeile('deckenplatte', 'richtung_2', t('Richtung 2'), wert, setzen, {
          schritt: 15,
          titel: t('Die zweite Richtung der Streifen – in Grad gegen x, mindestens 5° neben der ersten'),
        }),
      ] : []),
      ...(vonHand === false ? [gewaehlteRichtungen(richtungen)] : []),
    ];
  },
  linienlager: (wert, setzen) => [
    schalterzeile(t('vertikal'), jaNein(wert('vertikal'), setzen('vertikal'),
      t('Hält die Platte in der Höhe – eine Wand, ein Träger'))),
    schalterzeile(t('eingespannt'), jaNein(wert('eingespannt'), setzen('eingespannt'),
      t('Hält die Drehung – ohne vertikalen Halt wie an einer Symmetrieachse'))),
  ],
  traeger: (wert, setzen, { streifen }) => [
    feldzeile('traeger', 'breite', t('Breite b'), wert, setzen, {
      schritt: 0.1, titel: streifen ? t('So breit trägt der Träger als Streifen in der Platte')
        : t('So breit ist der Träger: so breit zählen Balken und Platte zu seinem M und V'),
    }),
    feldzeile('traeger', 'h_T', t('Höhe h_T'), wert, setzen, {
      schritt: 50, titel: t('So weit reicht der Träger über oder unter die Platte – 0: er steckt in ihr. '
        + 'Sein Steg wiegt mit; in der FEM ist er ein Balken in der Platte'),
    }),
    streifen ? feldzeile('traeger', 'stufe', t('Stufe'), wert, setzen, {
      titel: t('Ein Träger liegt auf denen höherer Stufe, die ihn kreuzen'),
    }) : null,
    el('p.cad-hinweis-klein', {
      text: t('Sein M und V: unter «Ergebnisse» mit «+ Diagramm», dann statt «ganze Platte» den Träger wählen.'),
    }),
  ].filter(Boolean),
  zonen: (wert, setzen) => [
    feldzeile('zone', 'anteil', t('Richtung 1'), wert, setzen, {
      schritt: 10, titel: t('Dieser Anteil der Last geht in Richtung 1 der Platte, der Rest in Richtung 2'),
    }),
  ],
  flaechenlasten: (wert, setzen, { kennung, ergebnis }) => [
    quellenschalter(wert, setzen),
    ...(wert('aus.quelle') === 'hand'
      ? [feldzeile('flaechenlast', 'wert', 'q', wert, setzen, { schritt: 0.5, titel: t('Nach unten positiv') })]
      : herkunftFelder(wert, setzen, { kennung, ergebnis })),
  ],
  linienlasten: (wert, setzen) => [
    feldzeile('linienlast', 'wert', 'q', wert, setzen, { schritt: 1, titel: t('Je Meter Linie, nach unten positiv') }),
  ],
  punktlasten: (wert, setzen) => [
    feldzeile('punktlast', 'wert', 'Q', wert, setzen, { schritt: 5, titel: t('Nach unten positiv') }),
    feldzeile('punktlast', 'l_x', 'l_x', wert, setzen, {
      schritt: 0.1, titel: t('Über l_x × l_y verteilt trägt die Platte die Last'),
    }),
    feldzeile('punktlast', 'l_y', 'l_y', wert, setzen, { schritt: 0.1 }),
  ],
  schnitte: () => [el('p.cad-hinweis-klein', {
    text: t('Sein Bild: unter «Ergebnisse» mit «+ Diagramm», dann statt «ganze Platte» den Schnitt wählen.'),
  })],
  stuetzen: (wert, setzen, { streifen }) => {
    const vonHand = wert('bereich_von_hand');
    const masse = [feldzeile('stuetze', 'b_x', 'b_x', wert, setzen, { schritt: 50 }),
      feldzeile('stuetze', 'b_y', 'b_y', wert, setzen, { schritt: 50 })];
    if (!streifen) {
      return [...masse, el('p.cad-hinweis-klein', {
        text: t('In der FEM hält die Stütze die Platte als Punkt – b_x und b_y rechnen nicht mit.'),
      })];
    }
    return [
      ...masse,
      wahlBlock(t('Stützenbereich'), wahlSchalter({
        werte: mitVar([
          {
            wert: false, beschriftung: t('von selbst'),
            titel: t('So gross wie die Stütze oder der breiteste Träger über ihr'),
          },
          { wert: true, beschriftung: t('von Hand'), titel: t('l_x × l_y von Hand') },
        ], vonHand),
        gewaehlt: vonHand, setzen: setzen('bereich_von_hand'),
        titel: t('Über diesen Bereich geben die Streifen ihre Last an die Stütze ab (Folie 39)'),
      })),
      ...(vonHand === true ? [
        feldzeile('stuetze', 'l_x', 'l_x', wert, setzen, { schritt: 0.1 }),
        feldzeile('stuetze', 'l_y', 'l_y', wert, setzen, { schritt: 0.1 }),
      ] : []),
    ];
  },
};

/** Die Listen der gezeichneten Lasten -- jede in einem Lastfall. */
export const LASTLISTEN = ['flaechenlasten', 'linienlasten', 'punktlasten'];

/**
 * Was ausser der Auswahl die Felder ändert: am Lastfall, welcher gezeigt
 * ist, wie er heisst, ob es einen gibt -- und das Verfahren der Decke.
 */
function felderStand(a) {
  const z = eintragVon(a.dk.kennung);
  return [aktiverLastfall(a.dk), gezeigterLastfall(a.dk)?.name ?? null, Boolean(z?.lastfaelle.length),
    z?.verfahren ?? null];
}

/** Ob die Decke des Fensters nach der Streifenmethode rechnet -- dann zählen auch ihre eigenen Felder. */
const nachStreifen = (a) => eintragVon(a.dk.kennung)?.verfahren !== 'fem';

/** Die Felder für das, was ein Werkzeug als Nächstes anlegt. */
export function neuEigenschaften(a, werkzeug) {
  const liste = listeDes(a, werkzeug);
  if (!liste) return { inhalt: [], schluessel: werkzeug };
  const v = a.adapter.vorgaben[liste];
  const { setzen } = vorgabe(a, v);
  const wert = (feld) => (feld === 'beton' ? vorgabeBeton(a) : v[feld]);
  return {
    inhalt: [...(LASTLISTEN.includes(liste) ? [lastfallText(a.dk)] : []),
      ...FELDER[liste](wert, setzen, { streifen: nachStreifen(a), kennung: a.dk.kennung })].filter(Boolean),
    schluessel: JSON.stringify([werkzeug, v, vorgabeBeton(a), felderStand(a)]),
  };
}

/** Was gewählt ist (cad_app.js): Knoten oder Teile einer Liste -- neu auch, wenn der gezeigte Lastfall wechselt. */
export function eigenschaften(a) {
  return auswahlEigenschaften(a, { knoten: knotenEigenschaften, sonst: teilEigenschaften }, felderStand(a));
}

// -- Knoten und ihre Stützen -------------------------------------------------

function stuetzeFelder(a, z, knoten) {
  const stuetzen = knoten.map((k) => z.stuetzen.find((s) => s.knoten === k) || null);
  const zeilen = [schalterzeile(t('Stütze'), jaNein(gemeinsam(stuetzen.map(Boolean)), (w) => a.aendern((zz) => {
    for (const k of knoten) amKnoten(a, zz, 'stuetzen', k, w);
  }), t('Eine Stütze unter diesem Knoten')))];
  // Ihre Felder nur, wenn jeder gewählte Knoten eine hat -- sonst stünde
  // da, was nur für einige gilt.
  if (stuetzen.some((s) => !s)) return zeilen;
  const kennungen = stuetzen.map((s) => s.kennung);
  const { wert, setzen } = zugleich(a, z, 'stuetzen', kennungen);
  return [...zeilen, ...FELDER.stuetzen(wert, setzen, { streifen: nachStreifen(a) }), ...meldungszeilen(a, kennungen)];
}

/** Gewählte Knoten: ihre Lage (cad_app.js), ihre Stütze und ihre Punktlast im gezeigten Lastfall. */
function knotenEigenschaften(a, z, knoten) {
  return {
    titel: auswahltitel(a, knoten, 'knoten'),
    inhalt: [
      ...lagefelder(a, z, knoten),
      ...stuetzeFelder(a, z, knoten),
      ...punktlastFelder(a, a.dk, z, knoten, (wert, setzen) => FELDER.punktlasten(wert, setzen, {})),
      ...meldungszeilen(a, knoten),
    ],
  };
}

// -- Platten, Linienlager, Träger, Zonen, Lasten ---------------------------

/**
 * Die Last auf den ganzen gewählten Platten im gezeigten Lastfall -- leer
 * heisst keine. Je Platte und Lastfall eine, wie im Kern. Wer sie aus
 * einem Gebäude nimmt, legt sie auf jede gewählte Platte.
 */
function plattenlastFelder(a, platten) {
  const lf = gezeigterLastfall(a.dk);
  if (!lf) return [lastfallText(a.dk)];
  const kennungen = platten.map((p) => p.kennung);
  const angabe = feldangabe('plattenlast', 'wert');
  const ohne = ausVorlage('plattenlast', { lastfall: lf.kennung });
  const lastVon = (p) => p.lasten.find((x) => x.lastfall === lf.kennung);
  const wertAus = (feld) => gemeinsam(platten.map((p) => feldwert(lastVon(p) ?? ohne, feld)));
  const setzenAus = (feld) => (w) => a.aendern((zz) => {
    for (const p of zz.platten.filter((x) => kennungen.includes(x.kennung))) {
      if (!lastVon(p)) p.lasten.push(structuredClone(ohne));
      feldSetzen(lastVon(p), feld, w);
    }
  });
  const kopf = [lastfallText(a.dk), quellenschalter(wertAus, setzenAus)];
  if (wertAus('aus.quelle') !== 'hand') {
    return [...kopf, ...herkunftFelder(wertAus, setzenAus, {
      kennung: a.dk.kennung,
      ergebnis: kennungen.length === 1 ? genommen(frischeAntwort(a), kennungen[0], lf.kennung) : null,
    })];
  }
  const setzen = (w) => a.aendern((zz) => {
    for (const p of zz.platten) {
      if (!kennungen.includes(p.kennung)) continue;
      p.lasten = p.lasten.filter((x) => x.lastfall !== lf.kennung);
      if (w !== null) p.lasten.push({ ...structuredClone(ohne), wert: w });
    }
  });
  return [...kopf, cadZeile(t('q überall'), zahlfeldMitVar({
    wert: gemeinsam(platten.map((p) => lastVon(p)?.wert ?? null)),
    schritt: 0.5, angabe, leer: null, platzhalter: t('keine'), beiAenderung: setzen,
    titel: t('Flächenlast auf der ganzen Platte im Lastfall «{name}», nach unten positiv – leer: keine',
      { name: lf.name }),
  }), angabe.einheit)];
}

/**
 * Wer eine Platte auf «von Hand» stellt, beginnt mit den Richtungen, die
 * die Rechnung gewählt hatte -- so ändert der Schalter allein nichts.
 */
function vonHandAb(a) {
  const von = frischeAntwort(a)?.von_selbst || {};
  return (e, feld) => {
    if (feld === 'richtungen_von_hand' && e.richtungen_von_hand && von[e.kennung]) {
      [e.richtung_1, e.richtung_2] = von[e.kennung];
    }
  };
}

function teilEigenschaften(a, z, kennungen, liste) {
  const platten = liste === 'platten';
  const { gewaehlt, wert, setzen } = zugleich(a, z, liste, kennungen, platten ? vonHandAb(a) : undefined);
  // Ändert man den Lastfall einer Last, zeigt das Fenster danach dessen Lasten -- sonst verschwände sie.
  const inhalt = [
    ...(LASTLISTEN.includes(liste) ? [lastfallZeile(z, wert('lastfall'), (w) => {
      setzen('lastfall')(w);
      lastfallWaehlen(a, a.dk, w);
    }, t('Zu welchem Lastfall die Lasten gehören'))] : []),
    ...FELDER[liste](wert, setzen, {
      streifen: nachStreifen(a), richtungen: platten ? richtungenVonSelbst(a, gewaehlt) : null,
      kennung: a.dk.kennung,
      ergebnis: gewaehlt.length === 1
        ? genommen(frischeAntwort(a), gewaehlt[0].kennung, gewaehlt[0].lastfall) : null,
    }),
    ...(platten ? plattenlastFelder(a, gewaehlt) : []),
  ];
  if (gewaehlt.length === 1 && a.modell.artVon.get(liste).form === 'linie') {
    inhalt.push(laengenzeile(a, z, gewaehlt[0]));
  }
  inhalt.push(...meldungszeilen(a, kennungen));
  return { titel: auswahltitel(a, kennungen, liste), inhalt: inhalt.filter(Boolean) };
}
