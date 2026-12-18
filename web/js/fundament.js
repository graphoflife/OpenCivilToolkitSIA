/**
 * fundament.js -- Mittlere Tafel: Eingaben eines Einzel- oder Streifenfundaments.
 *
 * Von oben nach unten:
 *
 *     Fundament  Bezeichnung und Beschreibung
 *     Eingaben   je eine Kachel mit Sinnbild und dem Wichtigsten, ein Klick
 *                öffnet ihr Fenster: Form -- mit dem Beton --, Stütze oder
 *                Wand, Auflast, Bewehrung -- mit dem Betonstahl und wie die
 *                Stäbe enden --, in der Vertiefung die Bodenplatte,
 *                Konstruktion, Beiwerte, Baugrund -- Sohle und Grundwasser
 *                --, die Schichten ab Terrain, Grundbruch und Setzung und
 *                die Kombinationen am Kopf, je der Tragsicherheit oder dem
 *                Gebrauch
 *
 * Einzel- und Streifenfundament teilen die Maske; was der Streifen anders
 * hat -- die Wand, wo die Bodenplatte liegt, die Kräfte je Meter --, sagt
 * seine Art (`EINZEL`, `STREIFEN`). Felder, Gruppen und Zeichen kommen aus
 * dem Kern (`katalog.vorgaben`, opencivil/fundament/bauteil.py und
 * opencivil/projekt/fundament.py), die Stellungen der Schalter mit ihren
 * Bildern aus `katalog.fundament`. Gerechnet wird nichts: die Nachweise
 * stehen rechts in der Zusammenfassung, Schnitt, Grundriss und Pressung
 * unter «Diagramme» (fu_zeichnung.js). Den Grundbruch und je Kombination
 * des Gebrauchs eine Setzung zeigen deren Apps, gebunden an das Fundament
 * (apps.js); die Kachel «Grundbruch und Setzung» führt zu ihnen.
 */

import {
  beschreibung, feld, materialFehlt, materialliste, materialwahl, panel, verhaltenSchalter,
  wahlBlock, wahlSchalter, zweiSchalter,
} from './bausteine.js';
import { api } from './api.js';
import { bezeichnung, eingabegruppen, vorgabefelder, vorgabetitel } from './maske.js';
import { el, melden, zahlfeld } from './dom.js';
import { anfuegenKnopf, fallkopf, fallzeile, schichtKnopf } from './faelle.js';
import {
  gruppenkapitel, kapitelFenster, kapitelPanel, standOhne, zeilenstand,
} from './kapitel.js';
import { t } from './sprache.js';
import {
  eintragAendern, feldangabe, katalog, kernTat, stellungWort, zeigen, zustand,
} from './zustand.js';

/**
 * Was die beiden Arten unterscheidet: ihre Klasse im Katalog und die ihrer
 * Kombinationen, und deren Zahlen -- Schlüssel, Schritt, was sie meint.
 */
const EINZEL = {
  klasse: 'einzelfundament',
  kombination: 'fundamentkombination',
  titel: t('Einzelfundament'),
  zahlen: [
    ['N', 50, t('Normalkraft am Fuss der Stütze, Druck positiv')],
    ['M_x', 10, t('Moment, das die Pressung am Rand +x erhöht – wie eine Last, die in +x neben der Achse steht')],
    ['M_y', 10, t('Moment, das die Pressung am Rand +y erhöht')],
    ['V_x', 10, t('Querkraft in +x am Fuss der Stütze; an der Sohle kommt V_x · h zum Moment')],
    ['V_y', 10, t('Querkraft in +y am Fuss der Stütze; an der Sohle kommt V_y · h zum Moment')],
  ],
};
const STREIFEN = {
  klasse: 'streifenfundament',
  kombination: 'streifenkombination',
  titel: t('Streifenfundament'),
  zahlen: [
    ['N', 20, t('Normalkraft je Meter am Fuss der Wand, Druck positiv')],
    ['M', 5, t('Moment je Meter um die Achse der Wand: erhöht die Pressung am Rand +x')],
    ['V', 5, t('Querkraft je Meter, quer zur Wand in +x; an der Sohle kommt V · h zum Moment')],
  ],
};

const HILFE = {
  form: {
    zeilen: [
      [t('Quader'), t('freistehend, die Seiten senkrecht')],
      [t('Trog'), t('freistehend, die Seiten um α geneigt: oben breiter als die Sohle')],
      [t('Anzug'), t('die Oberseite fällt vom Absatz a_A um die Stütze bis auf h_R am Rand')],
      [t('Vertiefung'), t('in einer Bodenplatte, oben bündig mit ihr; unten ist sie etwas schmaler als an der Unterkante der Platte')],
      ['h', t('von der Sohle bis zur Oberkante an der Stütze oder Wand')],
    ],
  },
  auflast: {
    zeilen: [
      ['h_A', t('Boden oder Belag über dem Fundament, von seiner Oberkante an; mit seinem Gewicht drückt er wie das Fundament auf die Sohle')],
    ],
  },
  bewehrung: {
    zeilen: [
      [t('Unten'), t('in beiden Richtungen; zuunterst liegt die Lage mit dem grösseren d')],
      [t('Oben'), t('nur, wo die Pressung klafft und das Gewicht darüber oben Zug erzeugt')],
      [t('Endausbildung'), t('wie die Stäbe am Rand enden – danach richtet sich die Verankerung hinter dem Schnitt der Biegung')],
    ],
  },
  beiwerte: {
    zeilen: [
      ['γ_G,sup, γ_G,inf', t('das Gewicht von Fundament und Auflast ungünstig und günstig; je Kombination der Tragsicherheit rechnen Grundbruch und Gleiten mit beiden (SIA 267:2013, 8.5.2.4)')],
      ['γ_G,inf,1', t('das Gewicht im Kippen, einem Grenzzustand Typ 1 (SIA 260:2013, 4.4.3.2, Tabelle 1)')],
    ],
  },
  baugrund: {
    zeilen: [
      ['t', t('von der Oberkante des Terrains bis zur Sohle')],
      ['t₁', t('bis zum höchsten Grundwasserspiegel; er zählt auch für die Spannung vor dem Aushub')],
      [t('Wasser'), t('das Grundwasser, eine Flüssigkeit aus den Materialien')],
    ],
  },
  schichten: {
    zeilen: [
      [t('Folge'), t('vom Terrain an nach unten; die Schicht unter der Sohle trägt den Grundbruch, die ab der Sohle gehen in die Setzung ein')],
      [t('Boden'), t('je Schicht ein Boden aus den Materialien: seine Raumlasten, seine Festigkeit und seine M_E-Werte gelten für sie')],
    ],
  },
  geotechnik: {
    zeilen: [
      [t('Grundbruch'), t('mit dem Boden unter der Sohle und je Kombination der Tragsicherheit den Kräften an der Sohle, einmal mit γ_G,sup und einmal mit γ_G,inf')],
      [t('Setzung'), t('je Kombination des Gebrauchs mit der Pressung an der Sohle: bis zur Spannung vor dem Aushub als Wiederbelastung, darüber als Erstbelastung')],
      [t('Kippen', {}, 'fundament'), t('prüft das Fundament selbst, nach Typ 1 – im Grundbruch steht es darum nicht ein zweites Mal')],
    ],
  },
  kombinationen: {
    zeilen: [
      [t('Tragsicherheit'), t('Bemessungswerte am Kopf: Biegung, Querkraft, Durchstanzen, Kippen und die Kräfte für Grundbruch und Gleiten')],
      [t('Gebrauch'), t('quasi-ständig: die Resultierende im Kern und die Pressung für die Setzung')],
    ],
  },
};

/** Ein Schalter aus den Stellungen des Katalogs: das Wort, die Erklärung darüber, wo eines ist das Bild. */
function schalter(liste, gewaehlt, setzen, titel = '') {
  return wahlSchalter({ werte: katalog('fundament', liste), gewaehlt, setzen, titel });
}

/** Die Sohle in der Liste links: «2×2 m» beim Einzelfundament, «B = 1.2 m» beim Streifen. */
export function fundamentKurztext(f) {
  return f.B_y === undefined ? `B = ${f.B_x} m` : `${f.B_x}×${f.B_y} m`;
}

function kopfPanel(art, f) {
  const aendern = (veraenderer) => eintragAendern(f.kennung, veraenderer);
  return panel({ schluessel: `${art.klasse}/Situation`, titel: art.titel }, [
    el('div.unterkapitel', {}, [bezeichnung(f, aendern), beschreibung(f, aendern)]),
  ]);
}

// ===========================================================================
// Schichten und Kombinationen
// ===========================================================================

function schichtZeile(f, i) {
  const schicht = f.schichten[i];
  const aendern = (veraenderer) => eintragAendern(f.kennung, (x) => veraenderer(x.schichten[i]));
  return fallzeile({
    fall: schicht, aendern, nameTitel: t('Bezeichnung der Schicht'),
    vorn: el('span.schicht-nummer', {
      text: String(i + 1), title: t('{nummer}. Schicht unter dem Terrain', { nummer: i + 1 }),
    }),
    zahlen: [...vorgabefelder('schicht', schicht).map((x) => zahlfeld({
      wert: schicht[x.feld], schritt: x.schritt, angabe: feldangabe('schicht', x.feld),
      titel: vorgabetitel(x), beiAenderung: (v) => aendern((s) => { s[x.feld] = v; }),
    })), materialliste({
      angabe: feldangabe('schicht', 'boden'), gewaehlt: schicht.boden,
      titel: t('Der Boden der Schicht – seine Raumlasten, seine Festigkeit und seine M_E-Werte gelten für sie'),
      setzen: (w) => aendern((s) => { s.boden = w; }),
    })],
    entfernenTitel: t('Schicht entfernen'),
    entfernen: () => eintragAendern(f.kennung, (x) => { x.schichten.splice(i, 1); }),
  });
}

/** Die Schichten: je eine Zeile, vom Terrain an nach unten. */
const SCHICHTEN = {
  schluessel: 'schichten',
  name: t('Schichten'), titel: t('Schichten ab Terrain'),
  hilfe: HILFE.schichten,
  inhalt: (f) => [el('div.unterkapitel', {}, [
    f.schichten.length
      ? fallkopf([...vorgabefelder('schicht', f.schichten[0])
        .map((x) => [x.zeichen, feldangabe('schicht', x.feld).einheit]), t('Boden')])
      : el('div.leer', { text: t('Ohne Schicht kein Baugrund.') }),
    ...f.schichten.map((_, i) => schichtZeile(f, i)),
    schichtKnopf(f),
  ])],
  // Grau «kein Boden», solange einer Schicht ihr Boden fehlt.
  stand: (f) => standOhne(
    zeilenstand(f.schichten, (n) => t('{n} {n:Schicht|Schichten}', { n }), t('keine Schicht')),
    f.schichten.map((x) => materialFehlt('schicht', x, 'boden')).find(Boolean) || '',
  ),
};

function kombinationZeile(art, f, i) {
  const k = f.kombinationen[i];
  const aendern = (veraenderer) => eintragAendern(f.kennung, (x) => veraenderer(x.kombinationen[i]));
  return fallzeile({
    fall: k, aendern, was: t('Kombination'), nameTitel: t('Bezeichnung der Kombination'),
    oben: schalter('kombinationsarten', k.art, (w) => aendern((x) => { x.art = w; }),
      t('Tragsicherheit oder Gebrauch')),
    zahlen: art.zahlen.map(([schluessel, schritt, titel]) => zahlfeld({
      wert: k[schluessel], schritt, angabe: feldangabe(art.kombination, schluessel), titel,
      leer: 0, beiAenderung: (v) => aendern((x) => { x[schluessel] = v; }),
    })),
    schmal: art.zahlen.length > 3 ? 3 : null,
    entfernenTitel: t('Kombination entfernen'),
    entfernen: () => eintragAendern(f.kennung, (x) => { x.kombinationen.splice(i, 1); }),
  });
}

/**
 * Die Kombinationen am Kopf: je eine Zeile, Tragsicherheit oder Gebrauch.
 * «+ Kombination» legt der Kern an (`kombination_anlegen` im Dienst): er
 * vergibt die Kennung ihrer Setzung, und die bleibt, auch wenn die
 * Kombination später zum Gebrauch wechselt.
 */
function kombinationen(art) {
  return {
    schluessel: 'kombinationen',
    name: t('Kombinationen'), titel: t('Kombinationen am Kopf'),
    hilfe: HILFE.kombinationen,
    breit: art.zahlen.length > 3 ? 6 : 0,
    inhalt: (f) => [el('div.unterkapitel', {}, [
      f.kombinationen.length
        ? fallkopf(art.zahlen.map(([s]) => [s, feldangabe(art.kombination, s).einheit]),
          { schmal: art.zahlen.length > 3 ? 3 : null })
        : el('div.leer', { text: t('Ohne Kombination kein Nachweis.') }),
      ...f.kombinationen.map((_, i) => kombinationZeile(art, f, i)),
      anfuegenKnopf(t('Kombination'), () => kernTat((p) => api.kombinationAnlegen(p, f.kennung))
        .catch((fehler) => melden(t('Nicht angelegt: {meldung}', { meldung: fehler.message }), true))),
    ])],
    stand: (f) => zeilenstand(f.kombinationen,
      (n) => t('{n} {n:Kombination|Kombinationen}', { n }), t('keine Kombination')),
  };
}

// ===========================================================================
// Grundbruch und Setzung
// ===========================================================================

/**
 * Was das Fundament an Grundbruch und Setzung bindet, je mit einem Knopf
 * dorthin -- aus der letzten Lösung; vor der ersten Rechnung nichts.
 */
function gebundene(f) {
  const eintraege = Object.entries(zustand.loesung?.gebunden ?? {})
    .filter(([, g]) => g.von.kennung === f.kennung);
  if (!eintraege.length) return null;
  const satz = (g) => (g.liste === 'grundbrueche'
    ? t('Grundbruch «{name}» zeigen', { name: g.eintrag.name })
    : t('Setzung «{name}» zeigen', { name: g.eintrag.name }));
  return el('div.gebundene-knoepfe', {}, eintraege.map(([kennung, g]) => el('button.knopf', {
    type: 'button', text: satz(g), on: { click: () => zeigen(kennung) },
  })));
}

// ===========================================================================
// Die Kacheln
// ===========================================================================

/** Die Kachel «Konstruktion»: worauf betoniert wird, die Umgebung, die Risse -- keine Gruppe der Vorgaben. */
function konstruktion(f, setzen) {
  return {
    schluessel: 'konstruktion',
    name: t('Konstruktion'), titel: t('Konstruktion'),
    inhalt: () => [el('div.unterkapitel', {}, [
      wahlBlock(t('Untergrund'), schalter('untergruende', f.untergrund, setzen('untergrund'),
        t('Worauf das Fundament betoniert wird – danach richtet sich die Überdeckung'))),
      wahlBlock(t('Expositionsklasse'), schalter('expositionsklassen', f.expositionsklasse,
        setzen('expositionsklasse'), t('Die Umgebung des Betons'))),
      wahlBlock(t('Anforderung an die Rissbreite'), wahlSchalter({
        werte: katalog('rissanforderungen'), gewaehlt: f.rissanforderung,
        setzen: setzen('rissanforderung'), titel: t('Normal, erhöht oder hoch'),
      })),
    ])],
    stand: () => ({
      an: true,
      text: [stellungWort(katalog('fundament', 'untergruende'), f.untergrund), ', ',
        f.expositionsklasse],
    }),
  };
}

/**
 * Die Kacheln: je Gruppe der Vorgaben eine, unter ihrem Schlüssel im Kern
 * (opencivil/projekt/fundament.py) und in der Folge der Kacheln, mit den
 * Schaltern und Materialien, nach denen sie fragt; dazu Konstruktion,
 * Schichten und Kombinationen. Die Bodenplatte hat Felder und damit eine
 * Kachel nur in der Vertiefung.
 */
function kapitel(art, f) {
  const aendern = (veraenderer) => eintragAendern(f.kennung, veraenderer);
  const vorgaben = eingabegruppen(art.klasse, f, aendern);
  const setzen = (schluessel) => (w) => aendern((x) => { x[schluessel] = w; });
  const material = (schluessel, text, titel) => materialwahl(art.klasse, f, schluessel, {
    text, titel, setzen: setzen(schluessel),
  });
  const beton = material('beton', t('Beton'), t('Der Beton des Fundaments'));
  const stahl = material('stahl', t('Betonstahl'), t('Der Betonstahl des Fundaments'));
  const wasser = material('wasser', t('Wasser'), t('Das Grundwasser: seine Raumlast ist γ_w'));
  const streifen = art === STREIFEN;
  const vertiefung = f.form === 'vertiefung';
  const drainiert = f.verhalten === 'drainiert';
  const auflager = streifen
    ? { Wand: { zeichen: 'fu-wand', werte: ['c_x'] } }
    : {
      'Stütze': {
        zeichen: 'stuetze', werte: ['c_x', 'c_y', 'D'],
        vor: [feld(t('Form'), schalter('stuetzenformen', f.stuetzenform, setzen('stuetzenform'),
          t('Die Form der Stütze im Grundriss')), '')],
      },
    };
  const gruppen = {
    Form: {
      zeichen: 'fundament', werte: streifen ? ['B_x', 'h'] : ['B_x', 'B_y', 'h'], hilfe: HILFE.form,
      wort: stellungWort(katalog('fundament', 'formen'), f.form),
      vor: [
        wahlBlock(t('Form'), schalter('formen', f.form, setzen('form'),
          t('Freistehend oder als Vertiefung einer Bodenplatte'))),
        vertiefung ? feld(t('Seiten'), schalter('seiten', f.seiten, setzen('seiten'),
          t('Wie die Seiten der Vertiefung stehen')), '') : null,
        vertiefung && streifen ? feld(t('Bodenplatte'), schalter('plattenseiten', f.plattenseiten,
          setzen('plattenseiten'), t('Auf beiden Seiten der Wand oder nur auf einer')), '') : null,
        beton.zeile,
      ],
      fehlt: beton.fehlt,
    },
    ...auflager,
    Auflast: { zeichen: 'fu-auflast', werte: ['h_A'], hilfe: HILFE.auflast },
    Bewehrung: {
      zeichen: 'fu-bewehrung', hilfe: HILFE.bewehrung,
      wort: streifen ? `⌀${f.phi_x}@${f.s_x}`
        : `x ⌀${f.phi_x}@${f.s_x}, y ⌀${f.phi_y}@${f.s_y}`,
      vor: [
        stahl.zeile,
        feld(t('Oben'), zweiSchalter({
          stellungen: [[false, t('ohne')], [true, t('mit')]], gewaehlt: Boolean(f.oben),
          setzen: setzen('oben'), titel: t('Ob das Fundament oben eine Bewehrung hat'),
        }), ''),
        streifen ? null : feld(t('Zuunterst'), schalter('richtungen', f.zuunterst,
          setzen('zuunterst'), t('Welche Lage der unteren Bewehrung zuunterst liegt')), ''),
        wahlBlock(t('Endausbildung'), schalter('endausbildungen', f.endausbildung,
          setzen('endausbildung'), t('Wie die Stäbe am Rand enden'))),
      ],
      fehlt: stahl.fehlt,
    },
    Bodenplatte: { zeichen: 'fu-bodenplatte', name: t('Boden­platte') },
    Beiwerte: { zeichen: 'fu-beiwerte', werte: ['gamma_G_sup', 'gamma_G_inf'], hilfe: HILFE.beiwerte },
    Baugrund: {
      zeichen: 'fu-baugrund', werte: ['t', 't1'], hilfe: HILFE.baugrund,
      nach: [wasser.zeile], fehlt: wasser.fehlt,
    },
    'Grundbruch und Setzung': {
      zeichen: 'grundbruch', name: t('Grund­bruch und Setzung'), hilfe: HILFE.geotechnik,
      wort: stellungWort(katalog('verhalten'), f.verhalten),
      vor: [
        feld(t('Verhalten'), verhaltenSchalter(f.verhalten, setzen('verhalten')), ''),
        drainiert ? feld(t('Abscheren'), wahlSchalter({
          werte: katalog('grundbruch', 'abscheren'), gewaehlt: f.abscheren,
          setzen: setzen('abscheren'), titel: t('Wie der Boden unter dem Fundament bricht'),
        }), '') : null,
        drainiert && f.abscheren !== 'oertlich'
          ? el('p.hinweis', { text: katalog('grundbruch', 'hinweis_abscheren') }) : null,
      ],
      nach: [gebundene(f)],
    },
  };
  const [form, stuetze, auflast, bewehrung, bodenplatte, beiwerte, baugrund, geotechnik] = Object
    .entries(gruppen).map(([gruppe, kachel]) => gruppenkapitel(vorgaben, gruppe, kachel));
  vorgaben.vollstaendig();
  const kacheln = [form, stuetze, auflast, bewehrung, bodenplatte, konstruktion(f, setzen), beiwerte,
    baugrund, SCHICHTEN, geotechnik, kombinationen(art)];
  return [{ titel: '', kapitel: kacheln.filter(Boolean) }];
}

function editor(art) {
  return (f) => [kopfPanel(art, f),
    kapitelPanel(f, kapitel(art, f), { schluessel: `${art.klasse}/Kapitel`, titel: t('Eingaben') })];
}

export const einzelfundamentEditor = editor(EINZEL);
export const streifenfundamentEditor = editor(STREIFEN);

/** Das offene Fenster eines Fundaments -- oder null. Die Art sagt, ob es eine Breite in y hat. */
export function fundamentFenster(f, schluessel) {
  return kapitelFenster(f, kapitel(f.B_y === undefined ? STREIFEN : EINZEL, f), schluessel);
}
