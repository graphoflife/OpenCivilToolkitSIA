/**
 * fachwerkmodell.js -- Mittlere Tafel: Eingaben eines Fachwerkmodells, und was rechts von ihm steht.
 *
 * Oben die Scheibe: Bezeichnung, Zeichnung samt Liste, Beschreibung.
 * Darunter die Kachel «Verfahren»: der Schalter [Ground Structure | SIMP]
 * (`katalog.fachwerkmodell.verfahren`), die Felder des gewählten aus dem
 * Kern (`katalog.vorgaben`, opencivil/fachwerkmodell/verfahren.py), bei der
 * Ground Structure der Schalter «Zug nur waagrecht und senkrecht»
 * (`katalog.fachwerkmodell.zug`), dazu der Knopf, der ein Fachwerk sucht,
 * und wie weit die Suche ist (fw_suche.js).
 *
 * Rechts im Reiter «Diagramme» das Modell als Bild, darin das Fachwerk --
 * während der Suche das der letzten Runde, beim Verfahren SIMP die Form --,
 * in der Zusammenfassung seine Stäbe, die Lager mit ihren Kräften und die
 * Lasten. Gerechnet wird im Kern (opencivil/fachwerkmodell); hier stehen nur
 * seine Zahlen.
 */

import {
  beschreibung, erklaerung, karte, meldungshinweise, panel, tabelle, wahlBlock, wahlSchalter,
} from './bausteine.js';
import { bezeichnung, eingabegruppen } from './maske.js';
import { zahlText } from './cad_ansicht.js';
import {
  jaNein, listengruppen, listenzeilen, meldungsliste,
} from './cad_app.js';
import { el, leerzustand } from './dom.js';
import { fachwerkLegende, scheibeBild } from './fw_bild.js';
import {
  anhalten, gezeigtesFachwerk, sucheLaeuft, sucheVon, suchen,
} from './fw_suche.js';
import { zeichenbereich } from './fw_zeichnung.js';
import { gruppenkapitel, kapitelFenster, kapitelPanel } from './kapitel.js';
import { t } from './sprache.js';
import {
  eintragAendern, eintragVon, katalog, stellungWort, zustand,
} from './zustand.js';

const HILFE = {
  zeilen: [
    [t('Achsen'), t('x nach rechts, y nach oben, in m; Lasten in kN')],
    [t('Scheibe'), t('ein Umriss aus Ecken – liegen mehrere da, ist Material, wo eine von ihnen ist')],
    [t('Loch'), t('in seinem Innern ist kein Material, auf seinem Rand schon')],
    [t('Lager'), t('an einem Knoten, am Rand oder innen: fest in x und y, nur in x oder nur in y – zusammen halten sie die Scheibe, so dass sie sich weder verschieben noch drehen kann')],
    [t('Last'), t('eine Punktlast an einem Knoten, in jeder Richtung: F_h nach rechts, F_v nach unten positiv')],
    [t('Material'), t('keines und keine Dicke: ohne Bemessung hängen Fachwerk und Kräfte nur von Form, Lagern und Lasten ab')],
  ],
  ground_structure: {
    zeilen: [
      [t('Ground Structure'), t('Knoten in einem Raster über der Scheibe, dazu die Punkte der Lager und Lasten und die Ecken – je zwei Knoten ein möglicher Stab, wenn er ganz im Material liegt')],
      [t('Optimierung'), t('wählt unter den Fachwerken im Gleichgewicht das mit dem kleinsten V; Runde um Runde kommen die Stäbe dazu, die V noch senken')],
      [t('Zug nur waagrecht und senkrecht'), t('ja: geneigte Stäbe tragen nur Druck, den Zug nehmen waagrechte und senkrechte auf – wie eine Bewehrung in x und y; geht so kein Fachwerk auf, sagt es die Meldung an der Last')],
      [t('Live'), t('nach jeder Runde zeigt das Bild rechts das Fachwerk dieser Runde – «Anhalten» übernimmt es, so wie es ist')],
      [t('Ergebnis'), t('Zug rot, Druck blau und gestrichelt; zwei Stäbe in einer Flucht durch einen Knoten ohne Last und Lager werden einer')],
    ],
    formel: 'V = Σ l · (w_Z · N⁺ + w_D · N⁻) → min,  w_D = 1',
  },
  simp: {
    zeilen: [
      ['SIMP', t('die Scheibe in Quadrate der Netzweite geteilt, jedes mit einer Dichte zwischen 0 und 1 – Schritt um Schritt verteilt sich der Anteil Material zur steifsten Form')],
      [t('Fachwerk'), t('aus den Mittellinien der Form gelesen: Knoten, wo eine Linie endet, sich verzweigt oder knickt, an Lagern und Lasten und an den Ecken – die Kräfte wählt dieselbe Optimierung wie bei der Ground Structure')],
      [t('Zug nur waagrecht und senkrecht'), t('gibt es nur bei der Ground Structure: die Form kennt keine Richtung des Zugs')],
      [t('Live'), t('nach jedem Schritt zeigt das Bild rechts die Form – «Anhalten» liest das Fachwerk aus ihr, so wie sie ist')],
      [t('Ergebnis'), t('Zug rot, Druck blau und gestrichelt, die Form grau darunter')],
    ],
    formel: 'c = Fᵀ · U → min,  Σ ρ̃ · A_e = ρ̄ · A',
  },
};

/** Wie ein Lager hält, in Worten des Kerns: «x und y», «nur x». */
const haltText = (halt) => stellungWort(katalog('fachwerkmodell', 'halt'), halt);

/** Wo ein Knoten liegt, «(2.00, 3.00)» in m -- leer, wenn es ihn nicht gibt. */
function ortText(modell, knoten) {
  const k = modell.knoten.find((x) => x.kennung === knoten);
  return k ? `(${zahlText(k.x, 2)}, ${zahlText(k.y, 2)})` : '';
}

/** «F_h = 50.0 kN · F_v = 200.0 kN»: eine Last, wie sie eingegeben ist. */
const lastText = (f) => `F_h = ${zahlText(f.F_h, 1)} kN · F_v = ${zahlText(f.F_v, 1)} kN`;

/** «(2.00, 3.00)»: ein Knoten des Fachwerks, in m. */
const punktText = (p) => `(${zahlText(p.x, 2)}, ${zahlText(p.y, 2)})`;

/** «1 Stab», «36 Stäbe». */
const staebeText = (n) => t('{n} {n:Stab|Stäbe}', { n });

/** Das Fachwerk, das gilt (fw_suche.js), wenn ein Stab trägt -- sonst null: was offen bleibt, sagen die Meldungen. */
const mitStaeben = (g) => (g?.fachwerk?.staebe.length ? g.fachwerk : null);

/** Ob ein Modell oder eine Suche nach dem Verfahren SIMP geht. */
const nachSimp = (x) => x?.verfahren === 'simp';

/** Wie das Verfahren heisst, in Worten des Kerns: «Ground Structure». */
const verfahrenText = (wert) => stellungWort(katalog('fachwerkmodell', 'verfahren'), wert);

/** Was die letzte Rechnung zu einem Fachwerkmodell zeichnet -- oder null. */
const zeichendaten = (kennung) => zustand.loesung?.zeichendaten?.[kennung] || null;

// ===========================================================================
// Unter der Zeichnung
// ===========================================================================

/**
 * Meldungen des Kerns und je Teil eine Zeile (cad_app.js): ein Klick wählt im
 * Fenster, Lager und Last über ihren Knoten.
 */
function liste(a) {
  const z = eintragVon(a.fw.kennung);
  if (!z) return [];
  const zeile = (kennung, was, wert = '') => listenzeilen(a)({ kennung, was, wert });
  const ecken = (u) => t('{n} Ecken', { n: u.knoten.length });
  return [
    meldungsliste(a),
    ...listengruppen(a, [
      [t('Scheiben'), z.scheiben.map((s) => zeile(s.kennung, ecken(s)))],
      [t('Löcher'), z.loecher.map((l) => zeile(l.kennung, ecken(l)))],
      [t('Lager'), z.lager.map((l) => zeile(l.kennung, t('an {knoten}', { knoten: l.knoten }),
        t('hält {wie}', { wie: haltText(l.halt) })))],
      [t('Lasten'), z.lasten.map((f) => zeile(f.kennung, t('an {knoten}', { knoten: f.knoten }), lastText(f)))],
    ]),
  ];
}

// ===========================================================================
// Die Scheibe
// ===========================================================================

function scheibeGruppe(modell) {
  const aendern = (veraenderer) => eintragAendern(modell.kennung, veraenderer);
  return panel({
    schluessel: 'fachwerkmodell/Scheibe', titel: t('Scheibe'), zusatz: t('x nach rechts, y nach oben, m'), breit: true,
  }, [
    bezeichnung(modell, aendern, erklaerung(HILFE.zeilen)),
    zeichenbereich(modell, liste),
    el('div.unterkapitel', {}, [beschreibung(modell, aendern)]),
  ]);
}

// ===========================================================================
// Das Verfahren und die Suche
// ===========================================================================

/** Was der Kachel noch fehlt, je Stand des Fachwerks (fachwerkdaten.py, `uebersicht`). */
const FEHLT = {
  '': t('Modell unfertig'), keines: t('noch nicht gesucht'), veraltet: t('neu zu suchen'), unlesbar: t('neu zu suchen'),
};

/**
 * Wie weit die Suche ist oder was sie fand, in einer Zeile: «Runde 7: 320
 * von 1528 möglichen Stäben im Modell, 4 kommen dazu – 36 Stäbe, V = 3662.5
 * kNm.», danach «Gefunden nach 20 Runden: …» oder «Angehalten nach Runde 7: …».
 * Beim Verfahren SIMP während der Schritte «Schritt 37: 1580 Elemente, die
 * Dichten ändern sich noch um bis zu 0.08 – fertig unter 0.01.», danach
 * ebenso mit Schritten. Trägt kein Stab, sagt sie es; warum, sagen die
 * Meldungen darunter.
 */
function standText(g) {
  const simp = nachSimp(g);
  const nr = g.runden;
  if (simp && g.liest) return t('Schritt {nr}: angehalten – das Fachwerk wird aus der Form gelesen …', { nr });
  if (simp && !g.fachwerk) {
    return t('Schritt {nr}: {elemente} Elemente, die Dichten ändern sich noch um bis zu '
      + '{aenderung} – fertig unter {genug}.', {
      nr, elemente: g.elemente, aenderung: zahlText(g.aenderung, 2), genug: zahlText(g.genug, 2),
    });
  }
  const n = g.fachwerk.staebe.length;
  const was = n ? t('{n} {n:Stab|Stäbe}, V = {v} kNm', { n, v: zahlText(g.fachwerk.V, 1) })
    : t('kein Stab trägt');
  if (g.laeuft && !simp) {
    const werte = { nr, im_modell: g.im_modell, moeglich: g.moeglich, dazu: g.dazu, was };
    return g.dazu
      ? t('Runde {nr}: {im_modell} von {moeglich} möglichen Stäben im Modell, {dazu} kommen dazu – {was}.', werte)
      : t('Runde {nr}: {im_modell} von {moeglich} möglichen Stäben im Modell – {was}.', werte);
  }
  if (!g.fertig) {
    return simp ? t('Angehalten nach Schritt {nr}: {was}.', { nr, was })
      : t('Angehalten nach Runde {nr}: {was}.', { nr, was });
  }
  if (n) {
    return simp ? t('Gefunden nach {n} {n:Schritt|Schritten}: {was}.', { n: nr, was })
      : t('Gefunden nach {n} {n:Runde|Runden}: {was}.', { n: nr, was });
  }
  return simp ? t('Fertig nach {n} {n:Schritt|Schritten}: kein Fachwerk trägt die Lasten.', { n: nr })
    : t('Fertig nach {n} {n:Runde|Runden}: kein Fachwerk trägt die Lasten.', { n: nr });
}

/**
 * Was zur Suche zu sagen ist, im Fenster und auf den Karten rechts: wie weit
 * sie ist oder was sie fand und was der Kern dazu meldet -- warum sie nicht
 * beginnen konnte, solange das Modell dasselbe ist, oder dass noch keines
 * gesucht ist.
 */
function suchzeilen(kennung, daten) {
  const s = sucheVon(kennung);
  if (s?.fehler) return [el('p.hinweis.hinweis-warnung', { text: t('Die Suche brach ab: {fehler}', { fehler: s.fehler }) })];
  const a = s?.antwort;
  if (s && !s.laeuft && a && !a.fachwerk && a.abdruck && a.abdruck === daten?.abdruck) {
    return meldungshinweise(a.meldungen);
  }
  const g = gezeigtesFachwerk(kennung, daten);
  if (g) return [el('p.fw-suchstand', { text: standText(g) }), ...meldungshinweise(g.meldungen)];
  if (s?.laeuft) {
    return [el('p.fw-suchstand', {
      text: nachSimp(eintragVon(kennung)) ? t('Schritt 1: das Netz wird gelegt …')
        : t('Runde 1: Raster und mögliche Stäbe werden gelegt …'),
    })];
  }
  return meldungshinweise(daten?.zum_fachwerk);
}

/** Der Knopf, der sucht -- während der Suche mit laufendem Balken --, daneben «Anhalten». */
function suchleiste(modell, daten) {
  const s = sucheVon(modell.kennung);
  const laeuft = Boolean(s?.laeuft);
  const anderes = sucheLaeuft() && !laeuft;
  const bereit = Boolean(daten?.bereit);
  const simp = nachSimp(modell);
  const wie = simp ? t('Verteilt das Material Schritt um Schritt zur steifsten Form und liest aus ihr das Fachwerk')
    : t('Sucht Runde um Runde, bis keine Stäbe mehr dazukommen');
  const titel = laeuft || bereit ? wie
    : anderes ? t('Es sucht schon ein anderes Fachwerkmodell')
      : t('Erst, wenn das Modell vollständig ist – was fehlt, steht unter der Zeichnung');
  return el('div.fw-suchleiste', {}, [
    el('button.knopf.knopf-haupt', {
      type: 'button', class: laeuft ? 'ist-am-suchen' : '', title: titel,
      disabled: laeuft || anderes || !bereit,
      on: { click: () => suchen(modell.kennung) },
    }, laeuft ? [el('span.laufbalken'), el('span', { text: t('sucht …') })]
      : [el('span', { text: t('Fachwerk suchen') })]),
    laeuft ? el('button.knopf', {
      type: 'button', text: s.anhalten ? t('hält an …') : t('Anhalten'), disabled: s.anhalten,
      title: simp ? t('Nach diesem Schritt anhalten – das Fachwerk wird aus der Form gelesen, wie sie ist')
        : t('Nach dieser Runde anhalten – ihr Fachwerk wird übernommen'),
      on: { click: anhalten },
    }) : null,
  ]);
}

/**
 * Die Kachel «Verfahren»: der Schalter der Verfahren, die Felder des
 * gewählten aus dem Kern, bei der Ground Structure ihr Schalter --
 * darunter Knopf und Stand der Suche.
 */
function kapitel(modell) {
  const aendern = (veraenderer) => eintragAendern(modell.kennung, veraenderer);
  const vorgaben = eingabegruppen('fachwerkmodell', modell, aendern);
  const daten = zeichendaten(modell.kennung);
  const s = sucheVon(modell.kennung);
  const simp = nachSimp(modell);
  const stand = s?.antwort?.stand;
  const laeuft = !s?.laeuft ? ''
    : simp ? t('sucht, Schritt {nr}', { nr: stand?.schritt ?? 1 }) : t('sucht, Runde {nr}', { nr: stand?.runde ?? 1 });
  const zug = katalog('fachwerkmodell', 'zug');
  const kacheln = [gruppenkapitel(vorgaben, 'Verfahren', {
    zeichen: 'fw-verfahren', hilfe: HILFE[modell.verfahren] ?? HILFE.ground_structure,
    werte: ['rasterweite', 'netzweite', 'volumen'],
    wort: laeuft || verfahrenText(modell.verfahren), fehlt: laeuft || !daten ? '' : FEHLT[daten.stand] ?? '',
    vor: [wahlBlock(t('Verfahren'), wahlSchalter({
      werte: katalog('fachwerkmodell', 'verfahren'), gewaehlt: modell.verfahren,
      titel: t('Wie das Fachwerk gesucht wird'), setzen: (w) => aendern((m) => { m.verfahren = w; }),
    }))],
    nach: [
      simp ? null : wahlBlock(zug.beschriftung, jaNein(Boolean(modell.zug_achsparallel),
        (wert) => aendern((m) => { m.zug_achsparallel = wert; }), zug.titel)),
      simp && modell.zug_achsparallel ? el('p.karte-hinweis', {
        text: t('«{name}» gibt es nur bei der Ground Structure – die Form kennt keine Richtung des Zugs.',
          { name: zug.beschriftung }),
      }) : null,
      el('div.fw-suche', {}, [suchleiste(modell, daten), ...suchzeilen(modell.kennung, daten)]),
    ],
  })];
  vorgaben.vollstaendig();
  return [{ titel: '', kapitel: kacheln.filter(Boolean) }];
}

export function fachwerkEditor(modell) {
  return [scheibeGruppe(modell),
    kapitelPanel(modell, kapitel(modell), { schluessel: 'fachwerkmodell/Eingaben', titel: t('Eingaben') })];
}

/** Das offene Fenster eines Fachwerkmodells -- oder null. */
export function fachwerkFenster(modell, schluessel) {
  return kapitelFenster(modell, kapitel(modell), schluessel);
}

// ===========================================================================
// Rechts: Diagramme und Zusammenfassung
// ===========================================================================

/** Ein frisches Modell, in Diagrammen und Zusammenfassung gleich. */
function ohneScheibe() {
  return karte(null, [leerzustand(t('Noch keine Scheibe.'), t('Zeichnen im Fenster mit «Scheibe».'))]);
}

/**
 * Die Karte eines Fachwerkmodells im Reiter «Diagramme»: das Modell als
 * Bild, darin das Fachwerk, das gilt (fw_suche.js) -- darüber, was der Kern
 * meldet und wie weit die Suche ist. Das Panel darum baut bericht.js.
 */
export function fachwerkKarten(kennung) {
  const modell = eintragVon(kennung);
  if (!modell?.scheiben.length) return [ohneScheibe()];
  const daten = zeichendaten(kennung);
  const g = gezeigtesFachwerk(kennung, daten);
  const fw = mitStaeben(g);
  const form = g?.form ?? null;
  const bild = scheibeBild(modell, fw, form);
  const ohneKraft = Boolean(fw) && bild.querySelectorAll('.fw-zahl').length < fw.staebe.length;
  return [karte(fw ? t('Fachwerk') : form ? t('Form') : t('Scheibe'), [
    ...meldungshinweise(daten?.meldungen), ...suchzeilen(kennung, daten),
    el('div.gb-bildhuelle', {}, [bild]), fw || form ? fachwerkLegende(fw, form, ohneKraft) : null,
  ].filter(Boolean), { bild, klasse: 'ist-breit' })];
}

/** Die Stäbe des Fachwerks, nach der Grösse ihrer Kraft, wie der Kern sie ordnet. */
function staebeKarte(fachwerk) {
  const k = fachwerk.knoten;
  return karte(staebeText(fachwerk.staebe.length), [tabelle([t('Stab'), t('von [m]'), t('bis [m]'), 'l [m]', 'N [kN]', ''],
    fachwerk.staebe.map((s, i) => [String(i + 1), punktText(k[s.von]), punktText(k[s.bis]), zahlText(s.l, 2),
      zahlText(s.N, 1), s.N > 0 ? t('Zug') : t('Druck')]))]);
}

/** Die Lager, wie sie eingegeben sind -- mit Fachwerk auch, was sie aufnehmen. */
function lagerKarte(modell, fachwerk) {
  const kraft = new Map((fachwerk?.lagerkraefte || []).map((r) => [r.lager, r]));
  const kopf = [t('Lager'), t('Ort [m]'), t('hält'), ...(fachwerk ? ['R_x [kN] →', 'R_y [kN] ↑'] : [])];
  return karte(t('Lager'), [tabelle(kopf, modell.lager.map((l) => {
    const r = kraft.get(l.kennung);
    const zeile = [l.kennung, ortText(modell, l.knoten), haltText(l.halt)];
    return fachwerk ? [...zeile, r ? zahlText(r.R_x, 1) : '–', r ? zahlText(r.R_y, 1) : '–'] : zeile;
  }))]);
}

/**
 * Die Zusammenfassung eines Fachwerkmodells: was der Kern meldet, wie weit
 * die Suche ist, die Stäbe des Fachwerks, die Lager mit ihren Kräften und
 * die Lasten, wie sie eingegeben sind. Das Panel darum baut bericht.js.
 */
export function fachwerkZusammenfassung(kennung) {
  const modell = eintragVon(kennung);
  const daten = zeichendaten(kennung);
  if (!modell?.scheiben.length) return [ohneScheibe()];
  if (!daten) return [karte(null, [leerzustand(t('Noch nicht gerechnet.'))])];
  const fw = mitStaeben(gezeigtesFachwerk(kennung, daten));
  const zeilen = [...meldungshinweise(daten.meldungen), ...suchzeilen(kennung, daten)];
  return [
    zeilen.length ? karte(t('Fachwerk'), zeilen) : null,
    fw ? staebeKarte(fw) : null,
    modell.lager.length ? lagerKarte(modell, fw) : null,
    modell.lasten.length ? karte(t('Lasten'), [tabelle([t('Last'), t('Ort [m]'), 'F_h [kN] →', 'F_v [kN] ↓'],
      modell.lasten.map((f) => [f.kennung, ortText(modell, f.knoten), zahlText(f.F_h, 1), zahlText(f.F_v, 1)]))])
      : null,
  ].filter(Boolean);
}
