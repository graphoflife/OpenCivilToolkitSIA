/**
 * plattenkapitel.js -- was von einer Platte verlangt wird, Kapitel für Kapitel.
 *
 * Die Kapitel der Platte (`plattenKapitel`): ihre Tragsicherheit samt den
 * Angaben zur Querkraft, die Nachweise, die sie mit dem gezeichneten
 * Querschnitt teilt (`nachweise.js`), die Verformung, die sechs
 * Spannung-Dehnung-Analysen und das Werkzeug, das die Bewehrung sucht
 * (`bewehrungssuche.js`). Dazu ihr Ort `PLATTE`: was bei der Platte anders
 * ist als beim gezeichneten Querschnitt, und was hinter ihren Fragezeichen
 * steht.
 *
 * Eigenes Modul, weil die beiden Hälften wenig miteinander zu tun haben: in
 * `editor.js` steht, was die Platte *ist* -- Abmessungen, Material, Lagen
 * --, hier, was von ihr *verlangt* wird.
 *
 * Gerechnet wird hier nichts. Jede Zeile beschreibt eine Eingabe; die Zahlen
 * dazu bildet der Kern, sobald der Nachweis läuft.
 */

import {
  erklaerung, feld, hakenSchalter, zweiSchalter,
} from './bausteine.js';
import { SUCHE } from './bewehrungssuche.js';
import { el, zahlfeld } from './dom.js';
import { anfuegenKnopf, fallkopf, fallzeile } from './faelle.js';
import { fallstand, fehltHinweis, schalter, standOhne, zeilenstand } from './kapitel.js';
import { xLagen } from './lagen.js';
import { span } from './mathe.js';
import {
  analysenKapitel, kriechzahlName, nachweisKapitel, rechenwahlZeile,
} from './nachweise.js';
import { sinnbild } from './sinnbilder.js';
import {
  ausVorlage, eintragAendern, feldangabe, katalog, zustand,
} from './zustand.js';
import { t } from './sprache.js';

/**
 * Was hinter den Fragezeichen der Platte steht: Rechenweg, Werte (Bemessung
 * oder charakteristisch), φ -- als Stichworte, dazu die Bedingung. Alle an
 * einer Stelle, damit sie gleich gebaut sind. Die Begründungen stehen in der
 * Dokumentation, nicht hier.
 *
 * Knicken und die beiden Stahlspannungen rechnet der gezeichnete Querschnitt
 * gleich: dort steht hier nur, was bei der Platte dazukommt, das Übrige
 * steht bei den Kapiteln (`nachweisKapitel` in nachweise.js).
 */
/**
 * Wie die beiden Ränder der Platte heissen -- in den Analysen und an der
 * Zugseite eines Verformungsfalls. Der Katalog nennt für die Zugseite nur
 * ihren Schlüssel ('oben', 'unten').
 */
const RAND = { oben: t('oben', {}, 'rand'), unten: t('unten', {}, 'rand') };

const HILFE = {
  tragsicherheit: {
    zeilen: [
      ['M-N', t('Resistenzlinie nach Rechenwahl; Vorgabe Handrechnung: Block 0.85·x, Druckstahl weggelassen')],
      ['V', t('ohne Bügel k_d·τ_cd·d_v mit m_Rd, mit Bügeln Fachwerk bei günstigster Neigung')],
      [t('Längszug'), t('nur mit Bügeln: ΔN = |V|·cot α, halb in jedem Gurt; geht in M-N ein')],
      [t('Werte'), t('M-N je Material nach Rechenwahl: Bemessung (f_cd, f_yd → M_Rd), '
        + 'charakteristisch (f_ck, f_yk → M_Rk), gemischt M_R; V immer mit Bemessungswerten')],
      ['φ', t('nach Rechenwahl, nur präzise → E_c,eff = E_cm / (1 + φ)')],
      [t('Drillung'), t('nicht gerechnet – ein Drillmoment selbst zum Moment zählen: '
        + 'm_xd + |m_xyd| ≤ m_xRd (SIA 262:2025, 4.3.2.6)')],
    ],
    formel: t('α_eff = Widerstand / Einwirkung ≥ 1'),
  },
  duktilitaet: {
    zeilen: [
      [t('Weg'), t('Druckzone aus Kräftegleichgewicht bei M_Ed = 0; beide x-Lagen, gezeigt die ungünstigere')],
      [t('Werte'), t('Bemessung (f_cd, f_yd)')],
      ['φ', '–'],
    ],
    formel: '0.85·x·b·f_cd = A_s·f_yd    x/d ≤ k·435/f_yd',
  },
  sproede: {
    zeilen: [
      [t('Biegung'), t('M_Rd bei N = 0 gegen Rissmoment des ungerissenen Querschnitts')],
      [t('Werte'), t('M_Rd immer mit Bemessungswerten (f_cd, f_yd), M_Riss Mittelwert (f_ctm)')],
      [t('Zug'), t('je x-Lage A_s·f_yd gegen die Risskraft ihrer Hälfte, über die ganze Dicke (ohne Begrenzung auf 500 mm)')],
      ['φ', '–'],
    ],
    formel: 'M_Rd(N_Ed = 0) ≥ M_Riss = f_ct,eff · h²·b / 6    A_s·f_yd ≥ N_Riss = h/2 · b · f_ct,eff',
  },
  zwang: {
    zeilen: [
      [t('Weg'), t('Risskraft des ungerissenen Querschnitts gegen A_s bei σ_s,adm')],
      [t('Werte'), t('f_ctm, f_yk; σ_s,adm nach Tab. 17 und Rissanforderung')],
      ['φ', t('Normalkraft: –; Biegung: eigenes φ → n = E_s/E_cm · (1 + φ)')],
      ['500 mm', t('nur massige Bauteile: je Rand 250 mm Zugzone, k_t für 500 mm (SIA 262:2025, 4.4.2.3.7)')],
    ],
    formel: 'σ_s,adm ≥ N_Riss / A_s    N_Riss = h_eff/2 · b · f_ct,eff',
  },
  quasistaendig: {
    zeilen: [
      [t('Weg'), t('Stahlspannung am gerissenen Querschnitt, an der am stärksten gezogenen Lage')],
      [t('Grenze'), t('σ_s,adm mit dem dicksten Stab der Tragrichtung')],
    ],
  },
  haeufig: {
    zeilen: [
      [t('Weg'), t('Stahlspannung am gerissenen Querschnitt, an der am stärksten gezogenen Lage')],
    ],
  },
  verformung: {
    zeilen: [
      [t('Weg'), t('w mit E_cm ermittelt, mal Vergrösserungsfaktor ω_w der gezogenen Seite')],
      ['ω_w', t('das Grössere von ungerissen (103) und gerissen (104), SIA 262:2025, 4.4.3.2 – je Platte und gezogene Seite einmal gerechnet')],
      [t('Grenze'), t('w_max = L/350 – SIA 260:2013, Tab. 3: häufige Last, Funktionstüchtigkeit und Komfort')],
      ['φ', t('oben im Fenster, für alle Fälle der Platte; Vorgabe 2')],
    ],
    formel: 'w_eff = ω_w · w ≤ w_max = L/350',
  },
  knicken: {
    zeilen: [
      [t('Richtung'), t('nur Tragrichtung x')],
      [t('Linie'), t('Widerstand gleich gewählt wie die Tragsicherheit: deren Linie')],
    ],
  },
  konstruktion: {
    zeilen: [
      [t('Teilung'), t('SIA 262:2025, 5.5.3.1 – nur x, im Bereich der grössten Beanspruchung')],
      [t('Lichter Abstand'), t('5.2.3.2 – Grundbewehrung und Zulage liegen abwechselnd (nach Vorgabe)')],
      [t('Bügel'), t('5.5.3.4 mit Gl. (116) aus 5.5.2.2; eine Bügelzahl in y gilt über b')],
      [t('Hinweise'), t('Stäbe über ⌀30: 5.2.1; Querbewehrung: 5.5.3.2')],
    ],
    formel: 'ρ_w,min = 0.001 · √(f_ck / 30) · 500 / f_yk',
  },
};

/**
 * Die Kapitel der Platte in ihren Gruppen: die Nachweise, die Analysen und
 * das Werkzeug, das die Bewehrung sucht.
 */
export function plattenKapitel() {
  return [
    {
      titel: t('Nachweise'),
      kapitel: [TRAGSICHERHEIT, ...nachweisKapitel(PLATTE), VERFORMUNG, KONSTRUKTION],
    },
    { titel: t('Spannung-Dehnung-Analysen'), kapitel: analysenKapitel(PLATTE) },
    { titel: t('Werkzeug'), kapitel: [SUCHE] },
  ];
}

/** Die Tragsicherheit der Platte -- mit der Querkraft, und die gilt je Meter. */
const TRAGSICHERHEIT = {
  schluessel: 'tragsicherheit',
  name: t('Trag­sicherheit'), titel: t('Tragsicherheitsnachweise'),
  bezug: (q) => t('{bezug} · V je m', { bezug: jeB(q) }),
  hilfe: HILFE.tragsicherheit,
  inhalt: tragsicherheitInhalt,
  stand: (q) => zeilenstand(q.kombinationen, (n) => t('{n} {n:Einwirkung|Einwirkungen}', { n }), t('keine Einwirkung')),
};

const VERFORMUNG = {
  schluessel: 'verformung',
  name: t('Verformung'), titel: t('Begrenzung der Durchbiegung'),
  bezug: () => t('w in mm · L in m · nur x'),
  hilfe: HILFE.verformung,
  inhalt: verformungInhalt,
  stand: (q) => standOhne(zeilenstand(q.verformung?.faelle, fallstand, t('kein Fall')), ohneX(q)),
};

/**
 * Die konstruktiven Regeln: ein Schalter für alle drei, Vorgabe ein -- sie
 * sind fest (Benutzer, 2026-12-03); aus nur, wo der Querschnitt nicht im
 * Bereich der grössten Beanspruchung liegt. Was sie verlangen, steht offen
 * im Fenster, nicht erst hinter dem Fragezeichen -- wer es öffnet, soll
 * sehen, was der Schalter bewirkt.
 */
const KONSTRUKTION = {
  schluessel: 'konstruktion',
  name: t('Konstruktion'), titel: t('Konstruktive Regeln'),
  bezug: () => t('alle Lagen und die Bügel'),
  hilfe: HILFE.konstruktion,
  inhalt: konstruktionInhalt,
  stand: (q) => schalter(!!q.konstruktion),
};

/**
 * Wo die Kapitel eines Bauteils stehen und was bei ihm anders ist: die
 * Liste im Projekt, die Vorlage einer neuen Analyse und ihre Richtung -- bei
 * der Platte die Tragrichtung x oder y. Der gezeichnete Querschnitt hat seinen
 * eigenen Ort (`querschnittsanalyse.js`): dort ist die Richtung die Zugseite.
 * `raender(k)` sagt, wie die beiden Ränder einer Analyse heissen -- der
 * gedrückte und der gezogene.
 *
 * Für die Kapitel (`nachweisKapitel`, `analysenKapitel`): `bezug(e)` steht
 * unter dem Titel eines Fensters, `hilfe` hinter seinem Fragezeichen.
 * `marke()` und `hinweis(e, feld)` stehen vor und hinter den Zeilen mit
 * einem Schalter, `rechenwerte` unter Duktilität und sprödem Versagen.
 * `werkstoffe(e)` sagt, für welche Materialien eine Rechenwahl ihre Werte
 * wählt (`werkstoffzeilen` in nachweise.js). `gebrauch` und `knick` sind,
 * was die Stahlspannungen und das Knicken beim Bauteil anders zeigen.
 */
export const PLATTE = {
  klasse: 'querschnitt',
  vorlage: 'spannungsfall',
  // Wie der Kern sie zählt -- bis 2026-12-11 schrieb die Seite die Regel nach.
  werkstoffe: (q) => ({
    materialien: zustand.loesung?.zeichendaten?.[q.kennung]?.materialien ?? null,
    wartet: t('Der Kern nennt die Materialien, sobald die Platte rechnet.'),
  }),
  // In den Farben der Lagen (`ist-x`, `ist-y`).
  richtung: (k, setzen) => zweiSchalter({
    stellungen: [['x', 'x', 'ist-x'], ['y', 'y', 'ist-y']],
    gewaehlt: k.richtung || 'x', setzen, klasse: '.schalter-richtung',
    titel: t('In welcher Tragrichtung nachgewiesen wird – Klicken schaltet um'),
  }),
  raender: () => [RAND.oben, RAND.unten],
  bezug: jeB,
  bezugAnalyse: jeBundY,
  hilfe: HILFE,
  // Nachgewiesen wird nur x: vor jedem Schalter die Marke der Tragrichtung,
  // wie in den Lagenzeilen -- dieselbe Angabe soll überall gleich aussehen,
  // sonst liest man sie zweimal verschieden.
  marke: () => el('span.richtung', {
    text: 'x', class: 'lage-x', title: t('Nur Tragrichtung x; es zählt die ungünstigere x-Lage'),
  }),
  // Ein eingeschalteter Nachweis ohne Bewehrung ist kein Fehler der
  // Eingabe -- er wird geführt und meldet selbst, dass er nicht geht. Hier
  // steht es trotzdem, damit man es beim Einschalten sieht.
  hinweis: (q, feld) => (q[feld] ? ohneX(q) : ''),
  // Womit Duktilität und sprödes Versagen rechnen, steht im Fragezeichen:
  // die beiden rechnen hier verschieden.
  rechenwerte: null,
  // Das Knicken: nur in x. Die Spalten nennt der Kern (`KnickEintrag.VORGABEN`).
  knick: {
    vorlage: 'knick',
    richtung: null,
    leer: t('Kein Knicknachweis (nur x).'),
    fehlt: ohneX,
  },
  // Die Lastfälle unter Gebrauchslast: Moment und Normalkraft je b.
  gebrauch: {
    liste: 'gebrauchsliste',
    wahl: 'gebrauchswahl',
    // Woraus «aus der Tragsicherheit» ableitet: die Einwirkungen der Platte.
    aus: (q) => q.kombinationen,
    vorlage: 'gebrauchsfall',
    // `wort` ist der Schlüssel der Art: 'quasi-ständig' oder 'häufig'.
    spalten: () => [
      {
        feld: 'M_Ed', kopf: ['M_{Ed}', 'kNm'], schritt: 10,
        titel: (wort) => (wort === 'häufig' ? t('Moment unter häufiger Einwirkung, in kNm')
          : t('Moment unter quasi-ständiger Einwirkung, in kNm')),
      },
      {
        feld: 'N_Ed', kopf: ['N_{Ed}', 'kN'], schritt: 10,
        titel: (wort) => (wort === 'häufig' ? t('Normalkraft unter häufiger Einwirkung, in kN – Zug positiv')
          : t('Normalkraft unter quasi-ständiger Einwirkung, in kN – Zug positiv')),
      },
    ],
  },
};

/** Ob in x Bewehrung liegt -- Grund oder Zulage einer x-Lage. */
function xBewehrt(querschnitt) {
  return xLagen(querschnitt).some((n) => querschnitt.lagen[n - 1].grund.durchmesser > 0
    || querschnitt.lagen[n - 1].zulage.durchmesser > 0);
}

/**
 * Worauf sich M und N beziehen: auf den Streifen b, nicht auf den Meter --
 * bei b = 500 mm heisst M_Ed = 50 kNm also 100 kNm/m. V gilt je Meter.
 */
function jeB(querschnitt) {
  return t('M, N je b = {b} mm', { b: querschnitt.b });
}

/**
 * Bei den Analysen gibt es auch y, und dort rechnet der Kern stets je
 * Laufmeter (`breite_y` im Katalog). Bis 2026-11-19 stand auch dort nur
 * «je b»: wer bei b = 500 mm in y 20 kNm je b meinte, bekam die Spannungen
 * zu 20 kNm je Meter -- für die Hälfte.
 */
function jeBundY(querschnitt) {
  const y = katalog('spannungsanalyse', 'breite_y');
  return querschnitt.b === y ? jeB(querschnitt)
    : t('{bezug} in x, je {y} mm in y', { bezug: jeB(querschnitt), y });
}

/**
 * Was Knicken, Verformung und die Schalterzeilen ohne x-Bewehrung sagen:
 * nachgewiesen wird nur in x. Leer, wenn sie da ist.
 */
function ohneX(querschnitt) {
  return xBewehrt(querschnitt) ? '' : t('keine x-Bewehrung');
}

/**
 * Tragsicherheit: Rechenwahl, die Einwirkungen und die Angaben, die allein
 * die Querkraft braucht.
 */
function tragsicherheitInhalt(querschnitt) {
  const aendernAn = (veraenderer) => eintragAendern(querschnitt.kennung, veraenderer);
  return [
    rechenwahlZeile(t('Rechenwahl'), querschnitt.tragsicherheit_wahl,
      (veraenderer) => aendernAn((q) => veraenderer(q.tragsicherheit_wahl)),
      { werkstoffe: { ...PLATTE.werkstoffe(querschnitt), klasse: 'rechenwahl' } }),
    querschnitt.kombinationen.length
      ? fallkopf([['M_{Ed}', 'kNm'], ['N_{Ed}', 'kN'], ['V_{Ed}', 'kN/m']])
      : null,
    ...(querschnitt.kombinationen.length
      ? querschnitt.kombinationen.map((_, i) => einwirkungZeile(querschnitt, i))
      : [el('div.leer', { text: t('Ohne Einwirkung kein Nachweis.') })]),
    anfuegenKnopf(t('Einwirkung'), (name) => aendernAn((q) => q.kombinationen.push(
      ausVorlage('kombination', { name: name(q.kombinationen) }),
    ))),
    querkraftAngaben(querschnitt),
  ];
}

/**
 * Was allein der Querkraftnachweis braucht -- darum hier und nicht bei der
 * Platte: ohne Bügel die Einlage, mit Bügeln die Abminderung k_c und die
 * Grenzen der Neigung. In keinem anderen Nachweis spielen sie eine Rolle.
 * Das Grösstkorn steht seit 2026-12-03 bei der Platte: auch der lichte
 * Abstand der Stäbe braucht es.
 */
function querkraftAngaben(querschnitt) {
  const aendernAn = (veraenderer) => eintragAendern(querschnitt.kennung, veraenderer);
  const buegel = querschnitt.querkraftbewehrung;
  const aendernBuegel = (veraenderer) => aendernAn((q) => veraenderer(q.querkraftbewehrung));
  // Je nach Bügeln wirkt nur einer der beiden Blöcke -- Bügel liegen, sobald
  // ihr Durchmesser grösser als null ist. Der andere steht blass da, mit dem
  // Grund im Kopf; bis 2026-11-19 sahen beide gleich aus.
  const mitBuegeln = buegel.durchmesser > 0;
  const kopf = (titel, gilt, warum, stil = {}) => el('div.unterkapitel-kopf', { style: stil }, [
    el('span', { text: titel }),
    gilt ? null : el('span', { text: warum, style: { textTransform: 'none', fontWeight: 400 } }),
  ]);
  const blass = (gilt, knoten) => {
    if (!gilt) knoten.classList.add('ist-ohne-wirkung');
    return knoten;
  };
  const ohne = [
    feld([sinnbild('einlage'), t('Einlage, grösstes Mass')], zahlfeld({
      wert: querschnitt.einlagenhoehe, schritt: 5, angabe: feldangabe('querschnitt', 'einlagenhoehe'),
      titel: t('Breite oder Höhe der Einlage, das Grössere. Über d/6 gilt d_v = d − e'),
      leer: 0,
      beiAenderung: (v) => aendernAn((q) => { q.einlagenhoehe = v; }),
    }), 'mm', t('Breite oder Höhe der Einlage, das Grössere – über d/6 vermindert es d')),
  ];
  const mit = [
    feld([`${t('Druckdiagonale')} `, span('k_c')], zahlfeld({
      wert: querschnitt.k_c, schritt: 0.05, angabe: feldangabe('querschnitt', 'k_c'),
      titel: t('Abminderung f_cd in der Druckdiagonalen; nur mit Bügeln'),
      beiAenderung: (v) => aendernAn((q) => { q.k_c = v; }),
    }), '', t('Abminderung f_cd in der Druckdiagonalen')),
    ...[['alpha_min', String.raw`\alpha_{min}`, t('Kleinste Neigung der Druckdiagonalen, ganze °')],
      ['alpha_max', String.raw`\alpha_{max}`, t('Grösste Neigung der Druckdiagonalen, ganze °')],
    ].map(([schluessel, symbol, titel]) => {
      const angabe = feldangabe('querkraftbewehrung', schluessel);
      return feld([`${t('Neigung')} `, span(symbol)], zahlfeld({
        wert: buegel[schluessel], angabe,
        titel,
        beiAenderung: (v) => aendernBuegel((x) => { x[schluessel] = v; }),
      }), angabe.einheit);
    }),
  ];
  return el('div.unterkapitel', {}, [
    kopf(t('Querkraft ohne Bügel'), !mitBuegeln, t('gilt nicht: es liegen Bügel')),
    ...ohne.map((knoten) => blass(!mitBuegeln, knoten)),
    kopf(t('Querkraft mit Bügeln'), mitBuegeln, t('gilt erst mit Bügeln'), { marginTop: '8px' }),
    ...mit.map((knoten) => blass(mitBuegeln, knoten)),
  ]);
}

/**
 * Der Schalter der konstruktiven Regeln, darunter die Regeln selbst, was
 * aus ihnen folgt und was angenommen ist.
 */
function konstruktionInhalt(querschnitt) {
  return [
    el('div.duktilitaetszeile.ist-breit', {}, [
      hakenSchalter(!!querschnitt.konstruktion, (wert) => eintragAendern(
        querschnitt.kennung, (q) => { q.konstruktion = wert; }), t('Konstruktive Regeln')),
      el('span.postenname', { text: t('Teilung, lichter Abstand und Bügelgehalt') }),
      el('span.kurvenhinweis', { text: '' }),
    ]),
    el('ul.eb-kriterien', {}, [
      t('Teilung der x-Lagen höchstens min(1.2 · h; 300 mm)'),
      t('lichter Abstand in jeder Lage mindestens max(D_max; ⌀; 20 mm)'),
      t('Bügel, wo welche liegen, mindestens ρ_w,min nach Gl. (116)'),
    ].map((text) => el('li', { text }))),
    el('p.hinweis', {
      text: t('Verletzt die Bewehrung eine Regel, ist sie rot; die Bewehrungssuche hält sie ein. '
        + 'Stäbe über ⌀30 und eine Querbewehrung unter 20 % der Hauptbewehrung ihrer Seite '
        + 'stehen grau bei der Bewehrung: dort lässt die Norm Ausnahmen zu.'),
    }),
    el('p.hinweis.hinweis-annahme', {
      text: t('Als Bereich der grössten Beanspruchung gilt die ganze Platte – wo sie es nicht '
        + 'ist, ausschalten. Grundbewehrung und Zulage liegen abwechselnd.'),
    }),
  ];
}

function einwirkungZeile(querschnitt, index) {
  const k = querschnitt.kombinationen[index];
  const aendern = (veraenderer) => eintragAendern(querschnitt.kennung,
    (q) => veraenderer(q.kombinationen[index]));

  // Eine Last, die man leert, ist keine Last.
  const zahl = (feld, titel, schritt = 10) => zahlfeld({
    wert: k[feld], schritt, titel, leer: 0,
    beiAenderung: (v) => aendern((x) => { x[feld] = v; }),
  });

  return fallzeile({
    fall: k, aendern, was: t('Lastfall'), nameTitel: t('Bezeichnung der Einwirkung'),
    zahlen: [
      zahl('M_Ed', t('Bemessungsmoment in kNm')),
      zahl('N_Ed', t('Normalkraft in kN – Zug positiv, Druck negativ')),
      zahl('V_Ed', t('Querkraft in kN/m – 0 heisst: kein Querkraftnachweis')),
    ],
    entfernenTitel: t('Einwirkung entfernen'),
    entfernen: () => eintragAendern(querschnitt.kennung, (q) => { q.kombinationen.splice(index, 1); }),
  });
}

/**
 * Die Verformung: zuoberst die Kriechzahl φ des Vergrösserungsfaktors ω_w,
 * darunter die Verformungsfälle -- je Fall w, die Spannweite L und die
 * Seite, die er zieht.
 *
 * φ gilt für die ganze Platte, nicht je Fall: ω_w hängt nur an der Platte
 * und an der gezogenen Seite und wird je Seite einmal gerechnet (Benutzer,
 * 2026-10-16). Vorher stand φ oben bei der Platte, nur für diesen Faktor.
 */
function verformungInhalt(querschnitt) {
  const aendern = (veraenderer) => eintragAendern(querschnitt.kennung, (q) => veraenderer(q.verformung));
  const { kriechzahl, faelle } = querschnitt.verformung;
  return [
    faelle.length ? fehltHinweis(ohneX(querschnitt)) : null,
    feld([kriechzahlName('verformung')], zahlfeld({
      wert: kriechzahl, schritt: 0.1, angabe: feldangabe('verformung', 'kriechzahl'),
      titel: t('Kriechzahl φ im Vergrösserungsfaktor ω_w'),
      beiAenderung: (v) => aendern((l) => { l.kriechzahl = v; }),
    }), erklaerung([
      [t('Wofür'), t('den Vergrösserungsfaktor ω_w (SIA 262:2025, 4.4.3.2, Gl. (103) und (104))')],
      [t('Gilt für'), t('alle Verformungsfälle dieser Platte: ω_w wird je gezogene Seite einmal gerechnet')],
    ], 'ω_w = max[1 + φ; (1 − 20ρ′)/(10ρ^0.7) · (0.75 + 0.1φ) · (h/d)³]')),
    el('p.hinweis.hinweis-annahme', { text: t('w mit der Steifigkeit E_cm ermitteln.') }),
    faelle.length ? fallkopf([['w', 'mm'], ['L', 'm'], t('Zug')]) : null,
    ...(faelle.length
      ? faelle.map((_, i) => verformungsZeile(querschnitt, i))
      : [el('div.leer', { text: t('Noch kein Verformungsfall (nur x).') })]),
    anfuegenKnopf(t('Verformungsfall'), (name) => aendern((l) => {
      l.faelle.push(ausVorlage('verformungsfall', { name: name(l.faelle) }));
    })),
  ];
}

/** Ein Verformungsfall auf einer Zeile: w, L und die gezogene Seite. */
function verformungsZeile(querschnitt, index) {
  const k = querschnitt.verformung.faelle[index];
  const aendern = (veraenderer) => eintragAendern(querschnitt.kennung, (q) => {
    veraenderer(q.verformung.faelle[index]);
  });
  const seiten = katalog('verformung', 'zugseiten');
  return fallzeile({
    fall: k, aendern, was: t('Verformungsfall'), nameTitel: t('Bezeichnung des Verformungsfalls'),
    zahlen: [
      zahlfeld({
        wert: k.w, schritt: 1, leer: 0, angabe: feldangabe('verformungsfall', 'w'),
        titel: t('Durchbiegung w in mm, mit der Steifigkeit E_cm ermittelt'),
        beiAenderung: (v) => aendern((x) => { x.w = v; }),
      }),
      // Eine Spannweite null gibt es nicht -- geleert bleibt der bisherige Wert.
      zahlfeld({
        wert: k.laenge, schritt: 0.5, angabe: feldangabe('verformungsfall', 'laenge'),
        titel: t('Spannweite L in m – der Grenzwert ist L/350'),
        beiAenderung: (v) => aendern((x) => { x.laenge = v; }),
      }),
      seiten.length === 2
        ? zweiSchalter({
          // Mit dem Pfeil der Zugseite, wie in der Querschnittsanalyse.
          stellungen: seiten.map((s) => [s.wert, `${s.pfeil} ${RAND[s.wert] ?? s.beschriftung}`]),
          gewaehlt: k.zugseite, klasse: '.schalter-richtung',
          setzen: (wert) => aendern((x) => { x.zugseite = wert; }),
          titel: k.zugseite === 'oben' ? t('Zug oben: danach richtet sich ω_w – Klicken schaltet um')
            : t('Zug unten: danach richtet sich ω_w – Klicken schaltet um'),
        })
        : el('span'),
    ],
    entfernenTitel: t('Verformungsfall entfernen'),
    entfernen: () => eintragAendern(querschnitt.kennung, (q) => { q.verformung.faelle.splice(index, 1); }),
  });
}
