/**
 * mauerwerk.js -- Mittlere Tafel: Eingaben einer Wand aus Mauerwerk, und was rechts von ihr steht.
 *
 * Oben die Wand: Bezeichnung, Zeichnung samt Liste, Beschreibung. Darunter
 * die Kacheln:
 *
 *     Mauerwerk     das Material und die Dicke -- mit den üblichen Dicken
 *                   seiner Sorte als Schalter (`katalog.mauerwerk.dicken`) --,
 *                   wie die Wand über die Dicke gemauert ist und wie die
 *                   Stossfugen, je mit Bild; darunter, was der Kern zu
 *                   Mauerwerk und Dicke sagt
 *     Ränder        Kopf und Fuss gelenkig oder eingespannt -- ein gelenkiger
 *                   Fuss mit der Ausmitte e_u --, links und rechts frei oder
 *                   gehalten, je mit Bild
 *     Gebrauch      die Anforderung der Tabelle 8 mit Bild und die Höhe einer
 *                   Lage; darunter, ob schon eine Kombination für ihn gilt
 *     Konstruktion  wo die Wand steht und wie eine Decke auf ihr liegt, mit
 *                   Bild -- bindet sie teilweise ein, wie tief --, die Länge
 *                   der Steine und die Überbindemasse
 *     Brand         der Feuerwiderstand in Minuten, ob die Wand einen Raum
 *                   abschliesst und ob sie verputzt ist, je mit Bild; darunter,
 *                   was der Kern dazu sagt -- auf der Kachel seine Klasse,
 *                   «REI 60»
 *     Lastfälle,    wie in Balkensystem und Decke (lastfaelle.js); die Lasten
 *     Kombinationen zeichnet man im Zeichenfenster, eine Kombination gilt der
 *                   Tragsicherheit oder dem Gebrauch
 *     Querlasten    zwischen beiden: was quer zur Wand wirkt, von Hand oder aus
 *                   dem Erdbeben (mw_querlasten.js) -- man zeichnet sie nicht
 *
 * Dicke, Ausmitte, Höhe einer Lage und die Masse der Konstruktion sind
 * Vorgaben der Rechnung: Felder, Zeichen und Kacheln kommen aus dem Kern (`katalog.vorgaben.mauerwerk`,
 * opencivil/mauerwerk/werk.py).
 *
 * Rechts im Reiter «Diagramme» die Ansicht der Wand mit Öffnungen, Stürzen,
 * Rändern, Pfeilern und ihren Urteilen; die Zusammenfassung ist die jedes
 * Bauteils mit Nachweisen, mit Angaben und Bemessungswerten der Wand
 * darüber (opencivil/mauerwerk/uebersicht.py). Gerechnet wird im Kern
 * (opencivil/mauerwerk); hier stehen nur seine Zahlen.
 */

import {
  beschreibung, erklaerung, karte, materialwahl, meldungshinweise, panel, wahlBlock, wahlSchalter,
} from './bausteine.js';
import { bezeichnung, eingabegruppen } from './maske.js';
import { zahlText } from './cad_ansicht.js';
import { listengruppen, listenzeilen, meldungsliste } from './cad_app.js';
import { el, leerzustand } from './dom.js';
import {
  gruppenkapitel, kapitelFenster, kapitelPanel, standOhne,
} from './kapitel.js';
import { lastenKapitel, lastfallWaehlen } from './lastfaelle.js';
import { wandBild, wandLegende } from './mw_bild.js';
import { QUERLASTEN } from './mw_querlasten.js';
import { zeichenbereich } from './mw_zeichnung.js';
import { t } from './sprache.js';
import {
  anzeigename, eintragAendern, eintragVon, katalog, stellungWort, zustand,
} from './zustand.js';

const HILFE = {
  zeilen: [
    [t('Achsen'), t('die Wand in der Ansicht: x nach rechts, y nach oben, in m')],
    [t('Wand'), t('ihr Umriss, ein Rechteck aus zwei Ecken – eine schräge Krone, etwa die eines Giebels, rechnet das Werkzeug noch nicht')],
    [t('Öffnung'), t('eine Türe oder ein Fenster, ebenso ein Rechteck; über jeder liegt ein Sturz, so breit wie sie und auf jeder Seite um a länger')],
    [t('Pfeiler'), t('das Mauerwerk zwischen zwei Öffnungen und zwischen einer Öffnung und dem Ende der Wand – Öffnungen übereinander bilden zusammen eine Lücke')],
    [t('Linienlast'), t('waagrecht von Punkt zu Punkt, etwa eine Decke; mit ihrer Ausmitte e quer zur Wand')],
    [t('Punktlast'), t('an einem Knoten, etwa ein Träger; ebenso mit Ausmitte')],
    [t('Querlast'), t('quer zur Wand über ihre ganze Ansicht, angelegt unter «Querlasten» – im Bild Kreise auf der Wand: mit Punkt, wo sie zum Betrachter drückt, mit Kreuz, wo von ihm weg, beides im Wechsel beim Erdbeben; ihre Werte stehen unter der Wand')],
    [t('Lastfall'), t('die Lasten gehören zu dem, der in der Leiste über der Zeichnung gewählt ist – wie sie zu den Pfeilern kommen, sagt die Herleitung')],
    [t('Farben'), t('jeder Pfeiler und jedes Sturzauflager in der Farbe seines Urteils, mit dem Erfüllungsgrad der ungünstigsten Kombination')],
  ],
};

/** Was die letzte Rechnung zu einer Wand zeichnet -- oder null. */
const zeichendaten = (kennung) => zustand.loesung?.zeichendaten?.[kennung] || null;

/** Die Stellungen eines Schalters der Wand, wie der Kern sie nennt: «mauerung», «halterung» … */
const stellungen = (liste) => katalog('mauerwerk', liste);

/**
 * Die Hilfe einer Kachel: `zeilen`, dann je Stellung ihrer Schalter `listen`
 * ihr Wort und was der Kern dazu sagt -- so steht jede Regel nur dort.
 */
const hilfeMit = (zeilen, listen) => () => ({
  zeilen: [...zeilen, ...listen.flatMap((liste) => stellungen(liste).map((s) => [s.beschriftung, s.titel]))],
});

const HILFE_MAUERWERK = hilfeMit([
  [t('Mauerwerk'), t('ein Standardmauerwerk der SIA 266 oder ein eigenes, etwa ein deklariertes – angelegt unter «Materialien»')],
  [t('Dicke'), t('meist so dick, wie die Steine der Sorte sind; eine andere Dicke geht auch, ein grauer Hinweis sagt es')],
], ['mauerung', 'stossfugen']);

const HILFE_GEBRAUCH = hilfeMit([
  [t('Kombination'), t('gerechnet wird mit jeder Kombination der Art «Gebrauch», quasi-ständig – eine neue Wand hat «GZG quasi-ständig» mit g + 0.3 · q')],
  [t('Rissbreite'), t('je Pfeiler, wo die Lagerfuge unter der Last aufgeht')],
  [t('Verformung'), t('Stockwerksverschiebung und Randdehnung je Pfeiler, wo eine Kombination des Gebrauchs in der Wandebene schiebt')],
  ['h_0', t('die Höhe einer Lage, Stein und Lagerfuge')],
], ['anforderung']);

const HILFE_KONSTRUKTION = hilfeMit([
  [t('Mindestdicke'), t('geprüft für eine tragende Wand – eine, die ausser ihrem Eigengewicht Lasten trägt –, strenger, wo eine Last sie in ihrer Ebene schiebt (SIA 266:2015, 5.1.3.1)')],
  ['ü', t('um wie viel die Stossfugen zweier Lagen längs der Wand versetzt sind, gemessen an der Länge der Steine (5.1.1.2); im Verband auch quer zur Wand (5.1.1.3)')],
  ['a_D', t('nur bei einer Aussenwand, auf der eine Decke teilweise liegt: wie tief diese einbindet (5.1.3.4)')],
], ['decke']);

const HILFE_BRAND = hilfeMit([
  [t('Feuerwiderstand'), t('wie lange die Wand einem Brand widerstehen muss, in Minuten – geprüft wird ihre Dicke nach SIA 266:2015, Tabelle 10')],
  [t('Tragend'), t('eine Wand, die ausser ihrem Eigengewicht Lasten trägt: das sagen ihre Lasten, kein Schalter')],
  [t('Lasten im Brand'), t('die einer Kombination des Gebrauchs, quasi-ständig – ist eine tragende Wand stark ausgenutzt, muss sie dicker sein')],
  [t('Pfeiler'), t('ein Pfeiler unter 1 m Breite muss zudem breit genug sein')],
], ['raumabschluss', 'verputz']);

const HILFE_RAENDER = hilfeMit([
  [t('Kopf und Fuss'), t('gelenkig oder eingespannt')],
  ['e_u', t('nur bei gelenkigem Fuss: so weit neben der Mitte der Wand steht die Normalkraft an ihm')],
  [t('Links und rechts'), t('frei oder gehalten – gehaltene Ränder tragen nur Querlast ab')],
], ['halterung', 'seitenrand']);

/** Das Wort einer Stellung, wie der Kern es nennt: «Verbandmauerwerk». */
const wortVon = (liste, wert) => stellungWort(stellungen(liste), wert);

/** Das Material der Wand, wie es im Projekt steht -- oder undefined. */
const materialVon = (w) => zustand.projekt.materialien.find((m) => m.kennung === w.material && m.art === 'mauerwerk');

/** «1.00 × 2.10 m»: Breite und Höhe dessen, was gezeichnet ist -- nur fürs Auge, gerechnet wird im Kern. */
function masse(eintrag, knoten) {
  const punkte = knoten.map((k) => eintrag.knoten.find((x) => x.kennung === k)).filter(Boolean);
  if (punkte.length < 3) return '';
  const spanne = (achse) => Math.max(...punkte.map((p) => p[achse])) - Math.min(...punkte.map((p) => p[achse]));
  return `${zahlText(spanne('x'), 2)} × ${zahlText(spanne('y'), 2)} m`;
}

// ===========================================================================
// Unter der Zeichnung
// ===========================================================================

/**
 * Meldungen des Kerns und je Teil eine Zeile (cad_app.js): ein Klick wählt
 * im Fenster -- eine Last zeigt es dazu in ihrem Lastfall.
 */
function liste(a) {
  const w = eintragVon(a.mw.kennung);
  if (!w) return [];
  const zeile = listenzeilen(a);
  const fall = (lf) => w.lastfaelle.find((x) => x.kennung === lf)?.name || t('kein Lastfall');
  const last = (e, was, wert) => zeile({
    kennung: e.kennung, was, wert: `${wert} · ${fall(e.lastfall)}`, vorher: () => lastfallWaehlen(a, a.mw, e.lastfall),
  });
  const ausmitte = (e) => (e.e ? `, e = ${zahlText(e.e, 0)} mm` : '');
  return [
    meldungsliste(a),
    ...listengruppen(a, [
      [t('Wand'), w.waende.map((u) => zeile({ kennung: u.kennung, was: masse(w, u.knoten) }))],
      [t('Öffnungen'), w.oeffnungen.map((o) => zeile({
        kennung: o.kennung, was: masse(w, o.knoten), wert: wortVon('sturz', o.sturz),
      }))],
      [t('Lasten'), [
        ...w.linienlasten.map((e) => last(e, `${e.von} → ${e.bis}`, `q = ${zahlText(e.wert, 1)} kN/m${ausmitte(e)}`)),
        ...w.punktlasten.map((e) => last(e, t('an {knoten}', { knoten: e.knoten }), `Q = ${zahlText(e.wert, 1)} kN${ausmitte(e)}`)),
      ]],
    ]),
  ];
}

// ===========================================================================
// Die Wand
// ===========================================================================

function wandGruppe(w) {
  const aendern = (veraenderer) => eintragAendern(w.kennung, veraenderer);
  return panel({
    schluessel: 'mauerwerk/Wand', titel: t('Wand'), zusatz: t('in der Ansicht, x nach rechts, y nach oben, m'),
    breit: true,
  }, [
    bezeichnung(w, aendern, erklaerung(HILFE.zeilen)),
    zeichenbereich(w, liste),
    el('div.unterkapitel', {}, [beschreibung(w, aendern)]),
  ]);
}

// ===========================================================================
// Die Kacheln
// ===========================================================================

/** Ein Schalter der Wand mit den Stellungen des Kerns, je mit dem Bild, das er nennt (sinnbilder_mauerwerk.js). */
function schalter(w, feldname, liste, titel) {
  return wahlSchalter({
    werte: stellungen(liste), gewaehlt: w[feldname], titel,
    setzen: (wert) => eintragAendern(w.kennung, (x) => { x[feldname] = wert; }),
  });
}

/**
 * Die üblichen Dicken der Sorte des Mauerwerks als Schalter -- eine andere
 * Zahl im Feld darüber geht auch, dann ist keine Stellung an. Ohne
 * Mauerwerk keine.
 */
function dickenWahl(w) {
  const sorte = materialVon(w)?.sorte;
  const dicken = sorte ? katalog('mauerwerk', 'dicken')[sorte] : null;
  if (!dicken?.length) return null;
  return wahlBlock(t('Übliche Dicken, {sorte}', { sorte }), wahlSchalter({
    werte: dicken.map((d) => ({ wert: d, beschriftung: String(d), titel: `t_w = ${d} mm` })),
    gewaehlt: w.t, titel: t('So dick sind die Steine der Sorte {sorte} meist, in mm', { sorte }),
    setzen: (d) => eintragAendern(w.kennung, (x) => { x.t = d; }),
  }));
}

/**
 * Die Kachel «Ränder» aus der Gruppe der Vorgaben des Kerns: wie die Wand an
 * ihren vier Rändern gehalten ist -- die Ausmitte am Fuss steht gleich unter
 * seinem Schalter, wo er gelenkig ist.
 */
function raenderKapitel(w, vorgaben) {
  return gruppenkapitel(vorgaben, 'Ränder', {
    zeichen: 'mw-raender', hilfe: HILFE_RAENDER, werte: ['e_u'],
    wort: t('Kopf {kopf}, Fuss {fuss}; links {links}, rechts {rechts}', {
      kopf: wortVon('halterung', w.kopf), fuss: wortVon('halterung', w.fuss),
      links: wortVon('seitenrand', w.links), rechts: wortVon('seitenrand', w.rechts),
    }),
    vor: [
      wahlBlock(t('Kopf'), schalter(w, 'kopf', 'halterung', t('Wie die Wand oben gehalten ist'))),
      wahlBlock(t('Fuss'), schalter(w, 'fuss', 'halterung', t('Wie die Wand unten gehalten ist'))),
    ],
    nach: [
      wahlBlock(t('Links'), schalter(w, 'links', 'seitenrand', t('Ob eine Querwand den linken Rand hält'))),
      wahlBlock(t('Rechts'), schalter(w, 'rechts', 'seitenrand', t('Ob eine Querwand den rechten Rand hält'))),
      el('p.karte-hinweis', {
        text: t('Gehaltene Ränder links und rechts tragen nur Querlast ab, über ein waagrechtes Gewölbe.'),
      }),
    ],
  });
}

/**
 * Die Kachel «Gebrauch» aus der Gruppe der Vorgaben des Kerns: die
 * Anforderung, darunter, was der Kern zum Gebrauch sagt -- grau auch auf
 * der Kachel, solange keine Kombination für ihn gilt.
 */
function gebrauchKapitel(w, vorgaben, daten) {
  const hinweise = meldungshinweise(daten?.zum_gebrauch);
  return gruppenkapitel(vorgaben, 'Gebrauch', {
    zeichen: 'mw-gebrauch', hilfe: HILFE_GEBRAUCH, werte: ['h_0'],
    wort: t('Anforderung {anforderung}', { anforderung: wortVon('anforderung', w.anforderung) }),
    vor: [wahlBlock(t('Anforderung'), schalter(w, 'anforderung', 'anforderung',
      t('Wie streng Rissbreite und Verformungen begrenzt sind, SIA 266:2015, Tabelle 8')))],
    nach: hinweise,
    fehlt: hinweise.length ? t('keine Kombination des Gebrauchs') : '',
  });
}

/**
 * Die Kachel «Konstruktion» aus der Gruppe der Vorgaben des Kerns: zuerst,
 * wo die Wand steht und wie eine Decke auf ihr liegt -- die Einbindetiefe
 * steht gleich darunter, wo es sie braucht.
 */
function konstruktionKapitel(w, vorgaben) {
  return gruppenkapitel(vorgaben, 'Konstruktion', {
    zeichen: 'mw-konstruktion', hilfe: HILFE_KONSTRUKTION, werte: ['ue'],
    wort: wortVon('decke', w.decke),
    vor: [wahlBlock(t('Decke'), schalter(w, 'decke', 'decke',
      t('Wo die Wand steht und wie eine Decke auf ihr liegt, SIA 266:2015, 5.1.3.4')))],
  });
}

/**
 * Die Kachel «Brand»: Feuerwiderstand, Raumabschluss und Verputz, darunter,
 * was der Kern dazu sagt. Auf der Kachel die Klasse des Kerns, «REI 60» --
 * bevor er gerechnet hat, die Minuten; grau, solange einer tragenden Wand
 * die Lasten im Brand fehlen.
 */
function brandKapitel(w, daten) {
  const an = w.feuerwiderstand !== stellungen('feuerwiderstand')[0].wert;
  const fehlt = daten?.zum_brand?.some((m) => m.unfertig) ? t('keine Kombination des Gebrauchs') : '';
  const ohneKlasse = an ? `${wortVon('feuerwiderstand', w.feuerwiderstand)} min` : t('keine Anforderung');
  return {
    schluessel: 'mw-brand',
    name: t('Brand'),
    titel: t('Brand'),
    hilfe: HILFE_BRAND,
    inhalt: () => [karte('', [
      wahlBlock(t('Feuerwiderstand'), wahlSchalter({
        werte: stellungen('feuerwiderstand'), gewaehlt: w.feuerwiderstand,
        titel: t('Wie lange die Wand einem Brand widerstehen muss, in Minuten – SIA 266:2015, Tabelle 10'),
        setzen: (wert) => eintragAendern(w.kennung, (x) => { x.feuerwiderstand = wert; }),
      })),
      // Ohne Anforderung bewirken die beiden nichts: sie kommen erst mit ihr.
      ...(an ? [
        wahlBlock(t('Raumabschliessend'),
          schalter(w, 'raumabschluss', 'raumabschluss', t('Ob die Wand zwei Brandabschnitte trennt'))),
        wahlBlock(t('Verputz'), schalter(w, 'verputz', 'verputz', t('Ob die Wand auf beiden Seiten verputzt ist'))),
      ] : []),
      ...meldungshinweise(daten?.zum_brand),
    ])],
    stand: () => standOhne({ an, text: daten?.brandklasse || ohneKlasse }, fehlt),
  };
}

/**
 * Die Kacheln: «Mauerwerk», «Ränder», «Gebrauch» und «Konstruktion» aus den
 * Gruppen der Vorgaben des Kerns, mit Material und Schaltern um ihre Felder
 * herum, und «Brand»; dann Lastfälle, Querlasten und Kombinationen.
 */
function kapitel(w) {
  const aendern = (veraenderer) => eintragAendern(w.kennung, veraenderer);
  const vorgaben = eingabegruppen('mauerwerk', w, aendern);
  const daten = zeichendaten(w.kennung);
  const material = materialVon(w);
  const wahl = materialwahl('mauerwerk', w, 'material', {
    text: t('Mauerwerk'), titel: t('Woraus die Wand gemauert ist'),
    setzen: (k) => aendern((x) => { x.material = k; }),
  });
  const kacheln = [
    gruppenkapitel(vorgaben, 'Mauerwerk', {
      zeichen: 'mw-wand', hilfe: HILFE_MAUERWERK, werte: ['t'], wort: material ? anzeigename(material) : '',
      vor: [wahl.zeile],
      nach: [
        dickenWahl(w),
        ...meldungshinweise(daten?.zum_mauerwerk),
        wahlBlock(t('Gemauert'),
          schalter(w, 'mauerung', 'mauerung', t('Wie die Wand über ihre Dicke gemauert ist'))),
        wahlBlock(t('Stossfugen'),
          schalter(w, 'stossfugen', 'stossfugen', t('Ob auch die Stossfugen ganz mit Mörtel gefüllt sind'))),
      ],
      fehlt: wahl.fehlt,
    }),
    raenderKapitel(w, vorgaben),
    gebrauchKapitel(w, vorgaben, daten),
    konstruktionKapitel(w, vorgaben),
    brandKapitel(w, daten),
  ];
  vorgaben.vollstaendig();
  return [{ titel: '', kapitel: kacheln.filter(Boolean) }, lastenKapitel({
    klasse: 'mauerwerk',
    eigengewicht: {
      text: 'ρ · g · t_w', titel: t('Die Dichte des Mauerwerks mal g = 10 m/s² mal die Dicke der Wand, je m² Ansicht'),
    },
    dazu: [QUERLASTEN],
    arten: stellungen('kombinationsarten'),
  })];
}

export function mauerwerkEditor(w) {
  return [wandGruppe(w), kapitelPanel(w, kapitel(w), { schluessel: 'mauerwerk/Eingaben', titel: t('Eingaben') })];
}

/** Das offene Fenster einer Wand -- oder null. */
export function mauerwerkFenster(w, schluessel) {
  return kapitelFenster(w, kapitel(w), schluessel);
}

// ===========================================================================
// Rechts: Diagramme und Zusammenfassung
// ===========================================================================

/** Eine frische Wand, in den Diagrammen. */
function ohneWand() {
  return karte(null, [leerzustand(t('Noch keine Wand.'), t('Zeichnen im Fenster mit «Wand».'))]);
}

/**
 * Die Karte einer Wand im Reiter «Diagramme»: die Ansicht mit Öffnungen,
 * Stürzen, Rändern, den Massen der Pfeiler und den Urteilen -- darüber, was
 * der Kern meldet. Das Panel darum baut bericht.js.
 */
export function mauerwerkKarten(kennung) {
  const w = eintragVon(kennung);
  if (!w?.waende.length) return [ohneWand()];
  const daten = zeichendaten(kennung);
  const bild = wandBild(w, daten, katalog('mauerwerk'));
  return [karte(t('Ansicht'), [
    ...meldungshinweise(daten?.meldungen), el('div.gb-bildhuelle', {}, [bild]), wandLegende(katalog('mauerwerk')),
  ], { bild, klasse: 'ist-breit' })];
}
