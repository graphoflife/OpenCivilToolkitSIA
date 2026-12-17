/**
 * querschnittsanalyse.js -- Mittlere Tafel: Eingaben einer Querschnittsanalyse.
 *
 * Oben der Querschnitt: Bezeichnung, Zeichnung samt Liste, Beschreibung.
 * Darunter die Kapitel als Knöpfe, wie bei der Platte (`kapitel.js`); ein
 * Klick öffnet das Fenster mit den Eingaben. Ins Fenster der Tragsicherheit
 * gehört, womit sie rechnet: die Rechenwerte je Material, die Lastfälle und
 * die Angaben der Schubwände -- Duktilität und sprödes Versagen rechnen am
 * selben Querschnitt.
 *
 * Ein Querschnitt aus Stahl hat dazu Knicken und Kippen nach SIA 263, einer
 * aus Holz nach SIA 265, einer im Verbund die Verbundstütze nach SIA 264
 * (qa_stabilitaet.js). Einer aus Holz hat davor die Feuchteklasse, je Fall
 * dazu, ob die Einwirkung stossartig ist. Einer im Verbund hat davor die
 * Verdübelung, mit Kopfbolzendübeln je Lastfall dazu, wie viele bis zum
 * Momentennullpunkt sitzen. Eine Blechverbunddecke hat davor den
 * Längsschub (qa_laengsschub.js); ihre Lastfälle haben nur N, M_y und V_z,
 * denn sie trägt in einer Richtung.
 *
 * Wie bei der Platte steht oben, was der Querschnitt *ist*, und in den
 * Fenstern, was von ihm *verlangt* wird. Gerechnet wird nichts: jede Zeile
 * beschreibt eine Eingabe, die Zahlen dazu bildet der Kern.
 *
 * VORZEICHEN: N > 0 Zug. Ein positives Moment zieht auf der negativen Seite
 * seiner Achse -- M_y > 0 unten, M_z > 0 links. V_y und V_z wirken in
 * Achsrichtung, T im Gegenuhrzeigersinn. Das kleine Bild neben den
 * Lastfällen zeigt es.
 */

import {
  beschreibung, erklaerung, feld, hakenSchalter, panel, wahlBlock, wahlSchalter,
} from './bausteine.js';
import { bezeichnung, spaltentitel, vorgabefelder } from './maske.js';
import { el, svgEl, zahlfeld } from './dom.js';
import { anfuegenKnopf, fallkopf, fallzeile } from './faelle.js';
import {
  kapitelFenster, kapitelPanel, zeilenstand,
} from './kapitel.js';
import { span } from './mathe.js';
import {
  analysenKapitel, mitKopf, nachweisKapitel, werkstoffzeilen,
} from './nachweise.js';
import {
  HOLZ_RECHNET, biegungsWahl, dauerSchalter,
} from './qa_fallteile.js';
import { LAENGSSCHUB } from './qa_laengsschub.js';
import { AUS_SYSTEM, stellenVon } from './qa_aus_system.js';
import { SCHUBFLUSS } from './qa_schubfluss.js';
import { STABILITAET, STABILITAET_HOLZ, STABILITAET_VERBUND } from './qa_stabilitaet.js';
import { uebersicht } from './qa_uebersicht.js';
import {
  bauweiseVon, ohneAnalysenVon, ohneNachweiseVon, werkstoffeVon, zeichenbereich,
} from './qa_zeichnung.js';
import {
  ausVorlage, eintragAendern, feldangabe, katalog, stellung,
} from './zustand.js';
import { t } from './sprache.js';

/**
 * Was hinter den Fragezeichen steht -- Stichworte wie bei der Platte.
 * Knicken und die beiden Stahlspannungen rechnet die Platte gleich: dort
 * steht hier nur, was beim gezeichneten Querschnitt dazukommt, das Übrige
 * steht bei den Kapiteln (`nachweisKapitel` in nachweise.js).
 */
const HILFE = {
  tragsicherheit: {
    zeilen: [
      ['M-N', t('Dehnungsebene über Fasern; schief: die Nulllinie dreht, bis M_Rd in Richtung M_Ed zeigt')],
      ['V+T', t('elastisch auf die Schubwände verteilt (Federn b_w·l), Zellen nach Bredt; je Wand Fachwerk')],
      [t('Werte'), t('je Material nach Wahl, oben in diesem Fenster')],
    ],
    formel: t('α_eff = Widerstand / Einwirkung ≥ 1'),
  },
  tragsicherheitStahl: {
    zeilen: [
      [t('Klasse'), t('je Blech jedes Profils aus c/t, im Lastfall; frei gezeichnet und gedrückt höchstens 3')],
      ['M-N', t('Klasse 1 und 2 plastisch, die Nulllinie dreht, bis M_Rd in Richtung M_Ed zeigt; 3 elastisch (54); 4 am wirksamen Querschnitt (60)')],
      ['V', t('je Richtung gegen V_Rd der Profile; über der Hälfte von V_Rd tragen die Bleche, in denen sie steht, für M-N nur noch 1 − (V/V_Rd)²')],
      ['T', t('nicht nachgewiesen – SIA 263 nennt keinen Torsionswiderstand des Querschnitts')],
      [t('Werte'), t('je Baustahl nach Wahl, oben in diesem Fenster')],
    ],
    formel: t('α_eff = Widerstand / Einwirkung ≥ 1'),
  },
  tragsicherheitVerbund: {
    zeilen: [
      [t('Klasse'), t('je Blech jedes Profils aus c/t an der plastischen Nulllinie des Lastfalls; über Klasse 2 rechnet der Verbund noch nicht')],
      [t('Kammerbeton'), t('deckt Beton im I-Profil den Flansch innen oder den Steg beidseits, gelten die Grenzen der Tabelle 3 und von 5.2.1.3')],
      ['M-N', t('plastisch: der Beton mit 0.85 · f_cd und nur auf Druck; die Nulllinie dreht, bis M_Rd in Richtung M_Ed zeigt')],
      [t('Dübel'), t('mit Kopfbolzendübeln je Lastfall: η = N · P_Rd / |N_c,f| gegen η_min (29); reichen sie nicht für die volle Verdübelung, rechnet M-N mit Teilverdübelung (6.1.1.6)')],
      ['β', t('Baustahl S420 und S460: M_pl,Rd mal β, wenn x_p/h über 0.15 liegt (Figur 1)')],
      [t('Betonstahl'), t('zieht ihn ein Moment, rechnet es plastisch nur mit Klasse B oder C (5.1.2.3)')],
      ['V', t('der Stahl allein, je Richtung gegen V_Rd der Profile; über der Hälfte von V_Rd tragen die Bleche, in denen sie steht, für M-N nur noch 1 − (V/V_Rd)²')],
      ['T', t('nicht nachgewiesen')],
      [t('Werte'), t('je Material nach Wahl, oben in diesem Fenster')],
    ],
    formel: t('α_eff = Widerstand / Einwirkung ≥ 1'),
  },
  tragsicherheitBlech: {
    zeilen: [
      [t('Richtung'), t('die Decke trägt in Richtung ihrer Rippen: N, M_y und V_z über die ganze Breite b (5.4.1.1)')],
      ['M-N', t('plastisch wie der Verbundträger: der Beton mit 0.85 · f_cd nur gedrückt, Blech und Betonstahl gezogen; bei negativem Moment ohne das Blech (5.4.3.2)')],
      ['V', t('V_Rd = k_d · τ_cd · d_p · b_0 / b_s je Breite, mit k_d = 0.8 bis d_p = 150 mm (26) – darüber grau')],
      [t('Längsschub'), t('V_L,Rd nach der m-k-Methode (28) – was er braucht, steht in der Kachel «Längsschub»')],
      [t('Werte'), t('je Material nach Wahl, oben in diesem Fenster')],
    ],
    formel: t('α_eff = Widerstand / Einwirkung ≥ 1'),
  },
  tragsicherheitHolz: {
    zeilen: [
      ['σ', t('linear am Bruttoquerschnitt: N/A, je Achse M/W an der weitesten Faser')],
      ['M-N', t('Zug (6), Druck (10), Biegung (14), Biegung mit Zug (21) oder mit Druck (22)')],
      ['V+T', t('τ = V·S/(I·b) nach Jourawski; Torsion nur am Rechteck – (23), (24), (25)')],
      ['k_h', t('Brettschichtholz unter 600 mm Höhe: f_m,d um y mal k_h (5)')],
      ['η', t('η_w der Feuchteklasse, mal η_t = 1.4 in einem stossartigen Fall (2.2.6)')],
    ],
    formel: t('α_eff = Widerstand / Einwirkung ≥ 1'),
  },
  verduebelung: {
    zeilen: [
      [t('voll'), t('Stahl und Beton tragen zusammen, ohne Schlupf (5.1.2.1); ob Dübel dafür reichen, prüft das Werkzeug dann nicht')],
      ['P_Rd', t('je Kopfbolzendübel der kleinere aus Betonstauchung (30) und Versagen des Dübels (31), mit γ_v = 1.25')],
      ['N', t('je Lastfall: die Dübel zwischen seinem Schnitt und dem nächsten Momentennullpunkt')],
      ['η', t('N · P_Rd gegen die Kraft im Beton bei voller Verdübelung: η = N / N_f')],
      ['η_min', t('positives Moment und ein doppelsymmetrisches Profil: (29) mit L_e, dem Abstand der Momentennullpunkte; sonst 1 – negativ ist ein Moment, das die Seite des Betons zieht')],
      [t('teilweise'), t('unter der vollen Verdübelung trägt der Beton nur N · P_Rd: Beton und Stahl je mit ihrer Nulllinie (6.1.1.6)')],
    ],
    formel: 'P_Rd = min(0.29 · d² · √(f_ck · E_cm); 0.8 · f_u · π · d²/4) / γ_v',
  },
  feuchteklasse: {
    zeilen: [
      [t('Klasse'), t('wie feucht das Holz im Bauwerk im Mittel ist – SIA 265, Tabelle 3')],
      ['η_w', t('mindert jeden Bemessungswert des Holzes: 1.0, 0.8, 0.6 – Tabelle 4')],
      [t('Analysen'), t('die Spannung-Dehnung-Analysen rechnen ohne η_w')],
    ],
  },
  duktilitaet: {
    zeilen: [
      [t('Weg'), t('reine Biegung (N = 0) je Richtung: Zug unten, oben, links, rechts')],
      ['x, d', t('senkrecht zur Nulllinie, ab dem gedrücktesten Betonpunkt; d bis zum Schwerpunkt der gezogenen Stäbe')],
      [t('einachsig'), t('nur Zug unten und oben')],
    ],
    formel: 'x/d ≤ k·435/f_yd',
  },
  sproede: {
    zeilen: [
      [t('Biegung'), t('M_Rd bei N = 0 je Richtung gegen das Rissmoment des Bruttoquerschnitts')],
      [t('Werte'), t('M_Rd nach Werkstoffwahl, M_Riss mit f_ct,eff = k_t·f_ctm')],
      [t('Zug'), t('der ganze Querschnitt reisst: Σ A_c·k_t·f_ctm, t = kleinere Abmessung; '
        + 'gegen alle Stäbe mit f_yd, ohne Begrenzung auf 500 mm')],
    ],
    formel: 'M_Rd(N = 0) ≥ M_Riss = f_ct,eff · W    Σ A_s·f_yd ≥ N_Riss',
  },
  knicken: {
    zeilen: [
      [t('Richtung'), t('je Fall zur gewählten Zugseite')],
      ['d', t('vom gedrückten Rand bis zum entferntesten Stab in Zugrichtung')],
    ],
  },
  zwang: {
    zeilen: [
      [t('Normalkraft'), t('der ganze Querschnitt reisst: Σ A_c·k_t·f_ctm, t = kleinere Abmessung; gegen alle Stäbe')],
      ['500 mm', t('nur massige Bauteile: Beton bis 250 mm vom Rand, k_t für 500 mm (SIA 262:2025, 4.4.2.3.7)')],
      [t('Biegung'), t('je Richtung M_Riss wie beim spröden Versagen, gegen das Moment, bei dem der erste gezogene Stab σ_s,adm erreicht – gerissen, präzise, eigenes φ')],
      ['σ_s,adm', t('je Stab nach Tab. 17 mit seinem ⌀; verschmiert: fiktiver ⌀ bei 150 mm Teilung')],
    ],
    formel: 'Σ A_s·σ_s,adm ≥ N_Riss    M_s,adm ≥ M_Riss',
  },
  quasistaendig: {
    zeilen: [
      [t('Weg'), t('Ebene am gerissenen Querschnitt; schief dreht die Nulllinie, bis N, M_y und M_z stimmen')],
      [t('Grenze'), t('je gezogenem Stab aus der Rissbreite, mit seinem ⌀; massgebend der kleinste Erfüllungsgrad')],
    ],
  },
  haeufig: {
    zeilen: [
      [t('Weg'), t('Ebene am gerissenen Querschnitt, wie quasi-ständig')],
    ],
  },
  schubwaende: {
    zeilen: [
      [t('Wand'), t('eine Linie über dem Querschnitt, Länge = Hebelarm')],
      ['α', t('ganzgradig zwischen α_min und α_max; bei Normalzug α_min mindestens 40°')],
      [t('Längszug'), t('ΔN = |V|·cot α je Wand, in der Wandmitte; geht in M-N ein')],
    ],
    formel: 'V_Rd = min(A_sw/s·l·f_yd·cot α ; b_w·l·k_c·f_cd·sin α·cos α)',
  },
};

/**
 * Die Spalten der Fälle einer Analyse, wie der Kern sie nennt
 * (`VORGABEN` der Fälle in opencivil/projekt/qa_lastfaelle.py; bis
 * 2026-12-03 standen sie hier):
 * einachsig ohne M_z und V_y. Was eine Blechverbunddecke (`decke`) nicht
 * trägt (5.4.1.1), steht nur, solange einer der `faelle` dort noch eine
 * Zahl hat (`nur_mit_zahl`) -- der Kern meldet sie gelb, und hier lässt sie
 * sich löschen.
 */
function fallspalten(klasse, analyse, faelle, decke) {
  // `!!`: die Felder stehen unter «false|…», und eine Bauweise ohne `decke`
  // fand mit «undefined|…» keine -- bis 2026-12-17 blieb so jede Zeile leer.
  return vorgabefelder(klasse, { blechverbund: !!decke, einachsig: !!analyse.einachsig })
    .filter((s) => !s.nur_mit_zahl || faelle.some((fall) => fall[s.feld]));
}

/** Was im Verbund unter den Werten je Material steht: der Beton rechnet immer gleich. */
const VERBUND_RECHNET = t('Im Verbund rechnet der Querschnitt plastisch: der Beton mit 0.85 · f_cd '
  + 'über die ganze Druckzone und ohne Zug, Baustahl und Betonstahl mit ihrer Fliessgrenze '
  + '(SIA 264, 5.1.2.1). Eine Rechenart des Betons gibt es darum hier nicht.');

/** Dasselbe in einer Blechverbunddecke -- mit dem Blech. */
const BLECH_RECHNET = t('Die Blechverbunddecke rechnet plastisch wie der Verbundträger: der Beton '
  + 'mit 0.85 · f_cd über die ganze Druckzone und ohne Zug, Betonstahl und Blech mit ihrer '
  + 'Fliessgrenze – das Blech nur gezogen und bei negativem Moment gar nicht (SIA 264, 5.4.3.2). '
  + 'Eine Rechenart des Betons gibt es darum hier nicht.');

/** Ob mit Kopfbolzendübeln gerechnet wird -- sonst gilt die Verdübelung als voll. */
function mitDuebeln(analyse) {
  return analyse.verduebelung === 'kopfbolzen';
}

/**
 * Im Verbund mit Kopfbolzendübeln, je Lastfall: wie viele Dübel zwischen
 * seinem Schnitt und dem nächsten Momentennullpunkt sitzen -- N in (29) --
 * und wie weit die Momentennullpunkte auseinander liegen, L_e. Leer,
 * solange nichts angegeben ist: dann sagt der Nachweis grau, was fehlt --
 * nur wo er es braucht, ohne Moment etwa nicht.
 */
function duebelzeile(fall, aendern) {
  const zahl = (feld, titel) => zahlfeld({
    wert: fall[feld], leer: null, titel,
    angabe: feldangabe('qalastfall', feld),
    beiAenderung: (v) => aendern((x) => { x[feld] = v; }),
  });
  return el('div.qa-duebelzeile', {}, [
    el('span.postenname', { text: t('Dübel bis zum Momentennullpunkt') }),
    zahl('duebelzahl', t('Kopfbolzendübel zwischen diesem Schnitt und dem nächsten '
      + 'Momentennullpunkt – N in (29)')),
    el('span'),
    el('span.postenname', {}, [`${t('Abstand der Momentennullpunkte')} `, span('L_e')]),
    zahl('L_e', t('Abstand der Momentennullpunkte – im positiven Moment bestimmt er den kleinsten '
      + 'Verdübelungsgrad (29)')),
    el('span.einheit', { text: feldangabe('qalastfall', 'L_e').einheit }),
  ]);
}

// ===========================================================================
// Querschnitt
// ===========================================================================

function querschnittGruppe(analyse) {
  const aendern = (veraenderer) => eintragAendern(analyse.kennung, veraenderer);
  return panel({
    schluessel: 'analyse/Querschnitt', titel: t('Querschnitt'), zusatz: t('y nach rechts, z nach oben, mm'),
    breit: true,
  }, [
    bezeichnung(analyse, aendern),
    zeichenbereich(analyse, uebersicht),
    el('div.unterkapitel', {}, [
      // Freier Text, der in keine Rechnung eingeht -- wie bei der Platte.
      beschreibung(analyse, aendern, { stil: { marginTop: 0 } }),
    ]),
  ]);
}

// ===========================================================================
// Tragsicherheit
// ===========================================================================

/**
 * Womit die Tragsicherheit rechnet: je Material im Querschnitt seine Werte,
 * beim Beton dazu seine Rechenart -- dieselben Zeilen wie die Rechenwahl
 * jedes Moduls (`werkstoffzeilen`), ohne Kriechzahl: der Bruch rechnet ohne
 * Kriechen. Duktilität und sprödes Versagen rechnen am selben Querschnitt.
 * Im Verbund und in der Blechverbunddecke rechnet der Beton immer
 * plastisch: dort steht statt seiner Rechenart, wie (`plastisch` der Kachel).
 */
function rechenwahl(analyse, plastisch) {
  return el('div.rechenwahl', {}, [
    el('span.rechenwahl-titel', { text: t('Rechenwahl') }),
    werkstoffzeilen(analyse, (veraenderer) => eintragAendern(analyse.kennung, veraenderer), {
      ...werkstoffeVon(analyse.kennung), klasse: 'querschnittsanalyse', mitRechenart: !plastisch,
    }),
    plastisch ? el('p.qa-erlaeuterung', { text: plastisch }) : null,
  ]);
}

/**
 * Was allein Querkraft und Torsion brauchen -- die Schubwände rechnen damit,
 * und mit ihnen die Längszugkraft, wenn sie zählt.
 */
function schubwandAngaben(analyse) {
  const aendern = (veraenderer) => eintragAendern(analyse.kennung, veraenderer);
  return el('div.unterkapitel', {}, [
    el('div.unterkapitel-kopf', {}, [el('span', { text: t('Querkraft und Torsion: Fachwerk je Wand') }),
      erklaerung(HILFE.schubwaende.zeilen, HILFE.schubwaende.formel)]),
    el('div.neigungszeile', {}, [
      el('span.postenname', { text: t('Neigung') }),
      ...[['alpha_min', String.raw`\alpha_{min}`,
        t('Kleinste Neigung der Druckdiagonalen, ganze °; bei Normalzug mindestens 40°')],
      ['alpha_max', String.raw`\alpha_{max}`, t('Grösste Neigung der Druckdiagonalen, ganze °')],
      ].flatMap(([schluessel, symbol, titel]) => {
        const angabe = feldangabe('querschnittsanalyse', schluessel);
        return [
          span(symbol),
          zahlfeld({
            wert: analyse[schluessel], angabe, titel,
            beiAenderung: (v) => aendern((a) => { a[schluessel] = v; }),
          }),
          el('span.einheit', { text: angabe.einheit }),
        ];
      }),
    ]),
    feld([`${t('Druckdiagonale')} `, span('k_c')], zahlfeld({
      wert: analyse.k_c, schritt: 0.05, angabe: feldangabe('querschnittsanalyse', 'k_c'),
      titel: t('Abminderung f_cd in der Druckdiagonalen'),
      beiAenderung: (v) => aendern((a) => { a.k_c = v; }),
    }), '', t('Abminderung f_cd in der Druckdiagonalen')),
    el('div.duktilitaetszeile.ist-breit', {}, [
      hakenSchalter(!!analyse.laengszugkraft,
        (wert) => aendern((a) => { a.laengszugkraft = wert; }), t('Längszugkraft')),
      el('span.postenname', { text: t('Längszugkraft aus Querkraft und Torsion berücksichtigen') }),
      el('span'),
    ]),
  ]);
}

/**
 * Tragsicherheit: womit gerechnet wird und die Lastfälle -- beim Stahlbeton
 * dazu, was Querkraft und Torsion brauchen (`schubwandAngaben`). Was bei
 * einer Bauweise anders ist, bringt ihre Kachel mit (`tragsicherheit`): das
 * Holz hat keine Wahl, wie es rechnet -- dort steht, wie (`rechnet`). Stahl
 * und Verbund wählen die Werte je Material. Eine Blechverbunddecke trägt
 * in einer Richtung (`decke`): statt der Wahl der Biegung steht, was sie
 * trägt -- vom Kern --, und das Bild der Vorzeichen hat weder M_z noch V_y
 * noch T.
 */
function lastfallAngaben(analyse, art) {
  const aendern = (veraenderer) => eintragAendern(analyse.kennung, veraenderer);
  const faelle = analyse.lastfaelle;
  return [
    art.rechnet ? el('p.qa-erlaeuterung', { text: art.rechnet }) : rechenwahl(analyse, art.plastisch),
    el('div.qa-kopfzeile', {}, [
      el('div.qa-schalter', {}, [art.decke
        ? el('p.qa-erlaeuterung', { text: katalog('querschnittsanalyse', 'blechdecke').richtung })
        : biegungsWahl(analyse)]),
      vorzeichenbild(analyse.einachsig || art.decke, { torsion: !art.decke }),
    ]),
    faelle.length ? lastfallKopf(analyse, art) : null,
    ...(faelle.length
      ? faelle.map((_, i) => lastfallZeile(analyse, i, art))
      : [el('div.leer', { text: t('Ohne Lastfall kein Nachweis.') })]),
    anfuegenKnopf(t('Lastfall'), (name) => aendern((a) => a.lastfaelle.push(
      ausVorlage('qalastfall', { name: name(a.lastfaelle) })))),
  ];
}

/** In welchen Richtungen Duktilität, sprödes Versagen und Zwängung auf Biegung geführt werden. */
function richtungstext(analyse) {
  return analyse.einachsig ? t('Zug unten und oben') : t('Zug unten, oben, links, rechts');
}

/**
 * Ein Lastfall: Schalter, Name, die Schnittgrössen, Entfernen. Alle sechs
 * stehen auf einer Zeile, N bis T; das Fenster ist dafür breit (Benutzer,
 * 2026-11-20 -- bis dahin drei je Zeile). Reicht der Platz nicht, brechen sie
 * nach drei um (`schmal`). Der Kopf trägt nur ihre Symbole; die Einheiten
 * stehen in der Überschrift des Kapitels.
 */
function lastfallKopf(analyse, art) {
  return fallkopf(fallspalten('qalastfall', analyse, analyse.lastfaelle, art.decke)
    .map((s) => span(s.zeichen)), { schmal: 3 });
}

function lastfallZeile(analyse, index, art) {
  const fall = analyse.lastfaelle[index];
  const aendern = (veraenderer) => eintragAendern(analyse.kennung, (a) => veraenderer(a.lastfaelle[index]));
  return fallzeile({
    fall, aendern, was: t('Lastfall'), nameTitel: t('Bezeichnung des Lastfalls'),
    unten: (art.dauer && [dauerSchalter(fall, aendern)])
      || (art.duebel && mitDuebeln(analyse) && [duebelzeile(fall, aendern)]) || null,
    zahlen: fallspalten('qalastfall', analyse, analyse.lastfaelle, art.decke).map((s) => zahlfeld({
      // Eine Last, die man leert, ist keine Last: das sagt der Kern (`leer`).
      wert: fall[s.feld], schritt: s.schritt, titel: spaltentitel('qalastfall', s), leer: s.leer,
      angabe: feldangabe('qalastfall', s.feld),
      beiAenderung: (v) => aendern((x) => { x[s.feld] = v; }),
    })),
    schmal: 3,
    entfernenTitel: t('Lastfall entfernen'),
    entfernen: () => eintragAendern(analyse.kennung, (a) => {
      a.lastfaelle.splice(index, 1);
    }),
  });
}

/**
 * Das kleine Bild der Vorzeichen: Achsen mit V_y und V_z, der Drehsinn von
 * T, und dick die Kanten, die ein positives Moment zieht. Einachsig ohne
 * M_z und V_y, ohne `torsion` auch ohne T.
 */
function vorzeichenbild(einachsig, { torsion = true } = {}) {
  const teile = [t('N > 0 Zug'), t('M_y > 0 Zug unten'),
    ...(einachsig ? [] : [t('M_z > 0 Zug links'), t('V_y nach rechts')]),
    t('V_z nach oben'), ...(torsion ? [t('T im Gegenuhrzeigersinn')] : [])];
  const bild = svgEl('svg', {
    viewBox: '0 0 168 120', width: 168, height: 120, class: 'vorzeichenbild',
    role: 'img', 'aria-label': t('Vorzeichen: {teile}', { teile: teile.join(', ') }),
  });
  const text = (x, y, inhalt, klasse = '', anker = 'middle') => {
    const knoten = svgEl('text', { x, y, 'text-anchor': anker, class: klasse });
    knoten.textContent = inhalt;
    return knoten;
  };
  const pfeil = (x1, y1, x2, y2, klasse) => {
    const g = svgEl('g', { class: klasse });
    const winkel = Math.atan2(y2 - y1, x2 - x1);
    const spitze = (w) => `${x2 - 7 * Math.cos(winkel + w)},${y2 - 7 * Math.sin(winkel + w)}`;
    g.append(
      svgEl('line', { x1, y1, x2, y2 }),
      svgEl('polygon', { points: `${x2},${y2} ${spitze(0.42)} ${spitze(-0.42)}` }),
    );
    return g;
  };

  // Der Querschnitt, der Schwerpunkt S in seiner Mitte.
  const [l, o, r, u] = [52, 26, 112, 96];
  const [sx, sy] = [(l + r) / 2, (o + u) / 2];
  bild.append(svgEl('rect', {
    x: l, y: o, width: r - l, height: u - o, class: 'vz-flaeche',
  }));

  // Gezogene Kanten bei positivem Moment.
  bild.append(svgEl('line', { x1: l, y1: u, x2: r, y2: u, class: 'vz-zug' }));
  bild.append(text(sx, u + 15, t('Zug: M_y > 0'), 'vz-zugtext'));
  if (!einachsig) {
    bild.append(svgEl('line', { x1: l, y1: o, x2: l, y2: u, class: 'vz-zug' }));
    const zugtext = text(l - 8, sy, t('Zug: M_z > 0'), 'vz-zugtext');
    zugtext.setAttribute('transform', `rotate(-90 ${l - 8} ${sy})`);
    bild.append(zugtext);
  }

  // Achsen in Richtung der positiven Querkräfte.
  bild.append(pfeil(sx, sy, r + 20, sy, 'vz-achse'));
  bild.append(text(r + 23, sy + 4, einachsig ? 'y' : 'y, V_y', 'vz-achstext', 'start'));
  bild.append(pfeil(sx, sy, sx, 6, 'vz-achse'));
  bild.append(text(sx + 6, 12, 'z, V_z', 'vz-achstext', 'start'));

  bild.append(svgEl('circle', { cx: sx, cy: sy, r: 2.2, class: 'vz-schwerpunkt' }));
  if (torsion) bild.append(...drehsinn(sx, sy, text));
  return el('div.vorzeichen', { title: t('N > 0: Zug. Bezugspunkt: Schwerpunkt S') }, [bild]);
}

/** Der Drehsinn von T im Bild der Vorzeichen -- ein Bogen um S mit Spitze am Ende, und sein Name. */
function drehsinn(sx, sy, text) {
  const rad = 13;
  const punkt = (w) => [sx + rad * Math.cos(w), sy - rad * Math.sin(w)];
  const [ax, ay] = punkt(-0.6);
  const [ex, ey] = punkt(3.6);
  const tangente = 3.6 + Math.PI / 2;
  const spitze = (w) => `${ex - 6 * Math.cos(tangente + w)},${ey + 6 * Math.sin(tangente + w)}`;
  return [
    svgEl('path', { d: `M ${ax} ${ay} A ${rad} ${rad} 0 1 0 ${ex} ${ey}`, class: 'vz-drehung' }),
    svgEl('polygon', { points: `${ex},${ey} ${spitze(0.5)} ${spitze(-0.5)}`, class: 'vz-drehspitze' }),
    text(sx + rad + 4, sy + rad + 4, 'T', 'vz-achstext', 'start'),
  ];
}

// ===========================================================================
// Die Kapitel -- je ein Knopf, die Eingaben im Fenster (kapitel.js)
// ===========================================================================

/**
 * Die Kachel der Tragsicherheit, je Bauweise eine. Was bei ihr anders ist,
 * bringt sie mit, statt die Bauweise noch einmal zu fragen: die Hilfe,
 * Schubwände für Querkraft und Torsion (`schubwaende`), was statt der
 * Rechenwahl steht (`rechnet`) oder unter ihr ohne Rechenart
 * (`plastisch`), ob ein Fall die Dauer der Einwirkung (`dauer`) oder die
 * Dübel zeigt (`duebel`) und ob der Querschnitt eine Decke ist, die in
 * einer Richtung trägt (`decke`).
 */
function tragsicherheit(art) {
  return {
    schluessel: 'tragsicherheit',
    name: t('Trag\u00adsicherheit'), titel: t('Tragsicherheitsnachweise'),
    breit: 6,
    bezug: () => t('N, V in kN · M, T in kNm'),
    hilfe: art.hilfe,
    inhalt: (analyse) => [...lastfallAngaben(analyse, art),
      art.schubwaende ? schubwandAngaben(analyse) : null],
    stand: (a) => zeilenstand(a.lastfaelle, (n) => t('{n} {n:Lastfall|Lastfälle}', { n }), t('kein Lastfall')),
  };
}

/**
 * Stahlbeton, mit Querkraft und Torsion auf den Schubwänden. Die übrigen
 * Nachweise führt er wie die Platte (`nachweisKapitel`).
 */
const TRAGSICHERHEIT = tragsicherheit({ hilfe: HILFE.tragsicherheit, schubwaende: true });

/** Stahl, nach SIA 263: ohne Schubwände -- die Querkraft tragen die Profile. */
const TRAGSICHERHEIT_STAHL = tragsicherheit({ hilfe: HILFE.tragsicherheitStahl });

/**
 * Verbund, nach SIA 264: auch ohne Schubwände -- die Querkraft trägt der
 * Stahl allein (4.3.2.2). Der Beton rechnet plastisch.
 */
const TRAGSICHERHEIT_VERBUND = tragsicherheit({
  hilfe: HILFE.tragsicherheitVerbund, plastisch: VERBUND_RECHNET, duebel: true,
});

/** Holz, nach SIA 265: es rechnet immer gleich, je Fall stossartig oder nicht. */
const TRAGSICHERHEIT_HOLZ = tragsicherheit({
  hilfe: HILFE.tragsicherheitHolz, rechnet: HOLZ_RECHNET, dauer: true,
});

/**
 * Blechverbunddecke, nach SIA 264, 5.4: ohne Schubwände -- die Querkraft
 * trägt die Decke nach (26) --, plastisch und in einer Richtung.
 */
const TRAGSICHERHEIT_BLECH = tragsicherheit({
  hilfe: HILFE.tragsicherheitBlech, plastisch: BLECH_RECHNET, decke: true,
});

/** Die Feuchteklasse der Analyse -- oder die des Kerns, solange keine gewählt ist. */
function feuchteklasse(analyse) {
  return analyse.feuchteklasse ?? feldangabe('querschnittsanalyse', 'feuchteklasse').vorgabe;
}

/** Die gewählte Feuchteklasse aus dem Katalog: Beschriftung, was sie heisst, ihr Stand. */
function feuchteVon(analyse) {
  const gewaehlt = feuchteklasse(analyse);
  return stellung(katalog('querschnittsanalyse', 'feuchteklassen'), gewaehlt);
}

/**
 * Wie feucht das Holz im Bauwerk ist -- einmal für die Analyse, je Klasse
 * ein Bild, darunter, was die gewählte heisst. Ihr η_w mindert jeden
 * Nachweis.
 */
const FEUCHTEKLASSE = {
  schluessel: 'feuchteklasse',
  name: t('Feuchte\u00adklasse'), titel: t('Feuchteklasse nach SIA 265'),
  hilfe: HILFE.feuchteklasse,
  inhalt: (analyse) => [
    wahlBlock(t('Feuchteklasse'), wahlSchalter({
      werte: katalog('querschnittsanalyse', 'feuchteklassen'),
      gewaehlt: feuchteklasse(analyse),
      setzen: (wert) => eintragAendern(analyse.kennung, (a) => { a.feuchteklasse = wert; }),
      titel: t('Wie feucht das Holz im Bauwerk im Mittel ist'),
    })),
    el('p.qa-erlaeuterung', { text: feuchteVon(analyse).titel }),
  ],
  stand: (a) => ({ an: true, text: feuchteVon(a).stand }),
};

/** Die gewählte Verdübelung aus dem Katalog: Beschriftung und was sie heisst. */
function verduebelungVon(analyse) {
  return stellung(katalog('querschnittsanalyse', 'verduebelungen'), analyse.verduebelung);
}

/** Die Masse und der Stahl eines Kopfbolzendübels: Feld, Beschriftung, Titel. */
const DUEBELFELDER = [
  ['duebel_d', [`${t('Durchmesser')} `, span('d')], 1, t('Durchmesser des Schafts')],
  ['duebel_h', [`${t('Länge')} `, span('h_D')], 5, t('Länge des Dübels, aufgeschweisst, mit dem Kopf')],
  ['duebel_f_u', [`${t('Zugfestigkeit')} `, span('f_u')], 10,
    t('Zugfestigkeit des Dübelstahls – Vorgabe nach SIA 263, Tabelle 3')],
];

/**
 * Der Kopfbolzendübel der Analyse, je Feld mit den Grenzen des Kerns --
 * dort steht auch, dass d höchstens ein Viertel von h_D ist. Darunter, wo
 * die Zahl der Dübel hingehört: sie gilt je Lastfall.
 */
function duebelAngaben(analyse) {
  const aendern = (veraenderer) => eintragAendern(analyse.kennung, veraenderer);
  return el('div.unterkapitel', {}, [
    el('div.unterkapitel-kopf', {}, [el('span', { text: t('Kopfbolzendübel') })]),
    ...DUEBELFELDER.map(([schluessel, beschriftung, schritt, titel]) => {
      const angabe = feldangabe('querschnittsanalyse', schluessel);
      return feld(beschriftung, zahlfeld({
        wert: analyse[schluessel], schritt, angabe, titel,
        beiAenderung: (v) => aendern((a) => { a[schluessel] = v; }),
      }), angabe.einheit, titel);
    }),
    el('p.qa-erlaeuterung', {
      text: t('Wie viele Dübel bis zum Momentennullpunkt sitzen und wie weit die '
        + 'Momentennullpunkte auseinander liegen, steht je Lastfall in der Tragsicherheit.'),
    }),
  ]);
}

/**
 * Wie Stahl und Beton verbunden sind -- einmal für die Analyse: voll
 * angenommen, wie 5.1.2.1, oder mit Kopfbolzendübeln. Je Stellung ein Bild,
 * die Dehnung über dem Querschnitt; darunter, was die gewählte heisst.
 */
const VERDUEBELUNG = {
  schluessel: 'verduebelung',
  name: t('Ver\u00addübelung'), titel: t('Verdübelung nach SIA 264'),
  hilfe: HILFE.verduebelung,
  inhalt: (analyse) => [
    wahlBlock(t('Verdübelung'), wahlSchalter({
      werte: katalog('querschnittsanalyse', 'verduebelungen'),
      gewaehlt: analyse.verduebelung,
      setzen: (wert) => eintragAendern(analyse.kennung, (a) => { a.verduebelung = wert; }),
      titel: t('Stahl und Beton voll verdübelt angenommen oder mit Kopfbolzendübeln gerechnet'),
    })),
    el('p.qa-erlaeuterung', { text: verduebelungVon(analyse).titel }),
    mitDuebeln(analyse) ? duebelAngaben(analyse) : null,
  ],
  stand: (a) => ({
    an: true,
    text: mitDuebeln(a) ? t('Kopfbolzen ⌀{d} × {h} mm', { d: a.duebel_d, h: a.duebel_h })
      : verduebelungVon(a).beschriftung,
  }),
};


/** Die Zugseiten einer Analyse aus dem Katalog -- und wie dann ihre Ränder heissen. */
function zugseite(wert) {
  return stellung(katalog('querschnittsanalyse', 'zugseiten'), wert);
}

/**
 * Die Wahl der Zugseite: ein Schalter mit je einem Pfeil, der auf die
 * gezogene Seite zeigt -- «Zug unten» steht im Titel. Vier Wörter passten in
 * die schmale Spalte der Analysen nicht (Benutzer, 2026-10-23: keine
 * Auswahllisten).
 */
function zugseitenWahl(gewaehlt, setzen, titel) {
  return wahlSchalter({
    werte: katalog('querschnittsanalyse', 'zugseiten')
      .map((z) => ({ wert: z.wert, beschriftung: z.pfeil, titel: z.beschriftung })),
    gewaehlt, titel, setzen, klasse: '.ist-pfeile',
  });
}

/**
 * Wo die Kapitel eines gezeichneten Querschnitts stehen und was bei ihm
 * anders ist (vgl. `PLATTE` in plattenkapitel.js): die Richtung ist die Zugseite,
 * die Seite, die ein positives Moment zieht. «oben» heisst dann der Rand
 * gegenüber.
 */
const ORT = {
  klasse: 'querschnittsanalyse',
  vorlage: 'qaspannungsfall',
  // Welche Materialien es sind, zählt der Kern mit der Zeichnung.
  werkstoffe: (a) => werkstoffeVon(a.kennung),
  richtung: (k, setzen) => mitKopf(t('Zug'), zugseitenWahl(
    k.richtung, setzen, t('Zugseite: die Seite, die ein positives Moment zieht'))),
  raender: (k) => zugseite(k.richtung).raender,
  bezug: () => t('N in kN · M in kNm'),
  hilfe: HILFE,
  // Nachgewiesen wird in jeder Richtung: vor einem Schalter steht keine
  // Tragrichtung, dahinter steht, in welchen Richtungen -- die Zwängung auf
  // Normalkraft gilt dem ganzen Querschnitt.
  marke: () => null,
  hinweis: (a, feld) => (['zwaengung', 'sproede_zug'].includes(feld)
    ? t('ganzer Querschnitt') : richtungstext(a)),
  // Duktilität und sprödes Versagen unter Biegung rechnen am Querschnitt der
  // Tragsicherheit, das spröde Versagen unter Zug mit f_yd.
  rechenwerte: {
    duktilitaet: t('Gerechnet mit den Rechenwerten der Tragsicherheit.'),
    sproede: t('Unter Biegung mit den Rechenwerten der Tragsicherheit, unter Zug mit f_yd.'),
  },
  // Das Knicken je Fall zu seiner Zugseite -- sie steht neben dem Namen.
  // Die Spalten nennt der Kern (`QAKnickEintrag.VORGABEN`).
  knick: {
    vorlage: 'qaknick',
    richtung: (k, setzen) => zugseitenWahl(
      k.richtung, setzen, t('Zugseite: die Seite, zu der sich der Stab biegt')),
    leer: t('Kein Knicknachweis.'),
    // Gerechnet wird mit jeder Lage -- es fehlt keine Richtung.
    fehlt: () => '',
  },
  // Die Lastfälle unter Gebrauchslast: wie die der Tragsicherheit, ohne
  // Querkraft und Torsion.
  gebrauch: {
    liste: 'qagebrauchsliste',
    wahl: 'qagebrauchswahl',
    // Woraus «aus der Tragsicherheit» ableitet: die Lastfälle der Analyse,
    // auch die aus einem Balkensystem.
    aus: (a) => [...a.lastfaelle, ...stellenVon(a)],
    vorlage: 'qagebrauchsfall',
    // Nur der Stahlbeton weist Stahlspannungen nach -- eine Decke ist er nie.
    spalten: (a, faelle) => fallspalten('qagebrauchsfall', a, faelle, false).map((s) => ({
      feld: s.feld, kopf: [s.zeichen, feldangabe('qagebrauchsfall', s.feld).einheit], schritt: s.schritt,
      // `wort` ist der Schlüssel «häufig» oder «quasi-ständig» (nachweise.js): je ein ganzer Satz.
      titel: (wort) => (wort === 'häufig'
        ? t('{titel}, unter häufiger Einwirkung', { titel: spaltentitel('qagebrauchsfall', s) })
        : t('{titel}, unter quasi-ständiger Einwirkung', { titel: spaltentitel('qagebrauchsfall', s) })),
    })),
  },
};

/**
 * Die Nachweise je Bauweise, wie der Kern sie nennt (`Bauweise` in
 * opencivil/querschnitt/bauweise.py; tests/test_qa_bauweisen_js.py hält
 * beide gleich): beim Stahlbeton die Tragsicherheit und die Nachweise der
 * Platte, beim Stahl die Tragsicherheit und Knicken und Kippen nach
 * SIA 263, beim Holz dazu davor die Feuchteklasse, nach SIA 265, im
 * Verbund die Verdübelung, die Tragsicherheit und die Verbundstütze nach
 * SIA 264, in einer Blechverbunddecke der Längsschub und die Tragsicherheit
 * nach SIA 264, 5.4. Hier fragt die Seite die Bauweise, einmal; jede Kachel
 * bringt mit, was bei ihr anders ist.
 */
const NACHWEISE = {
  stahlbeton: () => [TRAGSICHERHEIT, ...nachweisKapitel(ORT)],
  stahl: () => [TRAGSICHERHEIT_STAHL, STABILITAET],
  verbund: () => [VERDUEBELUNG, TRAGSICHERHEIT_VERBUND, STABILITAET_VERBUND],
  blechverbund: () => [LAENGSSCHUB, TRAGSICHERHEIT_BLECH],
  holz: () => [FEUCHTEKLASSE, TRAGSICHERHEIT_HOLZ, STABILITAET_HOLZ],
};

/**
 * Die Kacheln der Nachweise einer Bauweise. Eine, die hier fehlt, wirft:
 * bis 2026-12-10 zeigte sie still die des Stahlbetons, auch eine Mischung,
 * die der Kern gar nicht rechnet.
 */
function nachweiseDer(bauweise) {
  const kacheln = NACHWEISE[bauweise];
  if (!kacheln) {
    throw new Error(`Eine Bauweise «${bauweise}» kennt die Analyse nicht – sie gehört in NACHWEISE.`);
  }
  return kacheln();
}

/**
 * Die Kacheln der Analyse: die Nachweise ihrer Bauweise (`nachweiseDer`).
 * Ohne Bauweise -- noch kein Material, eine Mischung -- und aus mehreren
 * Hölzern hat sie keine; statt ihrer steht grau, warum, vom Kern
 * (`ohneNachweiseVon`), vor seiner ersten Antwort, dass er liest. Die
 * Spannung-Dehnung-Analysen hat jeder ausser dem Verbund und der Decke
 * (`ohneAnalysenVon`), den Schubfluss in den Schnitten jeder
 * (qa_schubfluss.js). Was in den Kacheln eingestellt ist, bleibt.
 */
function kapitel(analyse) {
  const gruppe = (titel, ohne, kacheln) => (ohne ? { titel, hinweis: ohne, kapitel: [] }
    : { titel, kapitel: kacheln() });
  // Gleich nach den eigenen Lastfällen die aus einem Balkensystem.
  const mitSystem = (kacheln) => kacheln.flatMap((k) => (k.schluessel === TRAGSICHERHEIT.schluessel
    ? [k, AUS_SYSTEM] : [k]));
  return [
    gruppe(t('Nachweise'), ohneNachweiseVon(analyse.kennung),
      () => mitSystem(nachweiseDer(bauweiseVon(analyse.kennung)))),
    gruppe(t('Spannung-Dehnung-Analysen'), ohneAnalysenVon(analyse.kennung),
      () => analysenKapitel(ORT)),
    gruppe(t('Schnitte'), '', () => [SCHUBFLUSS]),
  ];
}

/** Die mittlere Tafel für eine Querschnittsanalyse: oben der Querschnitt, darunter die Knöpfe. */
export function analyseEditor(analyse) {
  return [
    querschnittGruppe(analyse),
    kapitelPanel(analyse, kapitel(analyse),
      { schluessel: 'analyse/Kapitel', titel: t('Nachweise und Analysen') }),
  ];
}

/** Das offene Fenster einer Querschnittsanalyse -- oder null. */
export function analyseFenster(analyse, schluessel) {
  return kapitelFenster(analyse, kapitel(analyse), schluessel);
}
