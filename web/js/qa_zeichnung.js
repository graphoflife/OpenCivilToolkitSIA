/**
 * qa_zeichnung.js -- das Zeichenfenster der Querschnittsanalyse: der Adapter.
 *
 * Das allgemeine Fenster (`cad_fenster.js`) kennt nur Knoten und Elemente
 * in drei Formen. Was sie im Querschnitt sind, sagt jede Art selbst
 * (qa_elemente.js): ihre Felder, ihr Bild, was der Kern zu ihr weiss. Hier
 * steht, was allen gemeinsam ist, und je Art ein Werkzeug mit eigenem Knopf
 * (Benutzer, 2026-10-23 und 2026-11-27):
 *
 *   Querschnitt zeichnen
 *                eine Fläche aus Beton, Baustahl oder Holz, Ecke um Ecke --
 *                ohne Material eine Aussparung; bis 2026-11-27 «Polygon»
 *   Bewehrung    eine Linie mit Stäben (nach Anzahl, Teilung oder verschmiert)
 *                oder ein einzelner Stab -- wie, sagt der Schalter in der
 *                Seitenleiste
 *   Stahlprofil  ein Stahlprofil der Tabelle, an seiner Mitte eingesetzt
 *                (qa_vorlagen.js, qa_profile.js)
 *   Blechverbunddecke
 *                eine Decke mit ihrem Beton und Blech, ebenso eingesetzt
 *                (qa_vorlagen.js, qa_blechdecke.js)
 *   Spannstahl   ein Spannglied je Klick (qa_spannglied.js)
 *   Schubwand    eine Linie mit Dicke und Bügeln
 *   Schnitt      eine Strecke quer durch den Querschnitt, ein Pfeil zum Teil,
 *                den sie abtrennt -- für den Schubfluss (qa_schnitt.js)
 *   Hilfspunkt   ein Knoten ohne Element, zum Fangen
 *   Hilfslinie   eine Linie, die nicht mitrechnet
 *   Vorlage      Rechteck, T-Balken, Doppel-T, Trapez, Hohlkasten, Platte
 *                mit Aufbeton oder Kreis, an einem Punkt
 *                eingesetzt (qa_vorlagen.js)
 *
 * In der Seitenleiste steht immer nur eine Art: beim Zeichnen die des
 * Werkzeugs, bei der Auswahl die des Gewählten. Eine gezeichnete Linie
 * wechselt ihre Art nicht -- bis 2026-10-23 tat sie das über ein
 * Auswahlfeld «Art», und die Linie hiess im Knopf nur «Linie». Bis
 * 2026-12-11 fragte dieses Fenster an gut zwanzig Stellen, in welcher Liste
 * ein Element steht.
 *
 * WAS HIER GERECHNET WIRD -- UND WAS NICHT:
 * Nichts, was in die Rechnung geht. Die Stäbe einer Linie und ihre
 * tatsächliche Teilung, der Schwerpunkt, die Zellen der Schubwände, welches
 * Polygon in welchem liegt, jede Meldung und jeder Name («Linie 2») kommen
 * vom Kern über die Anfrage `geometrie` -- auch das gerückte Polygon der
 * Überdeckung und wohin «Überdeckung beachten» die Bewehrung schiebt. Diese
 * Antwort gilt nur, solange die Zeichnung dieselbe ist, nach der gefragt
 * wurde.
 */

import { api } from './api.js';
import { wahlSchalter } from './bausteine.js';
import {
  nachBild, pfad, text, umrissVon as rahmenVon, zahlText,
} from './cad_ansicht.js';
import {
  auswahlEigenschaften, cadApp, cadBereichMitListe, frischeAntwort, kernfehler, laengenzeile,
  lagefelder, meldungenJe, meldungszeilen, vorgabe, zugleich,
} from './cad_app.js';
import { knotenname } from './cad_modell.js';
import { el, mitTitel, svgEl } from './dom.js';
import { aktionen } from './qa_aktionen.js';
import { BLECHDECKE } from './qa_blechdecke.js';
import {
  FLAECHE, HILFSLINIE, SCHUBWAND, STAB, STABLINIE, flaechenklasse,
} from './qa_elemente.js';
import { PROFIL } from './qa_profile.js';
import { SCHNITT, SCHNITTWERKZEUG } from './qa_schnitt.js';
import { SPANNGLIED, SPANNSTAHL } from './qa_spannglied.js';
import {
  aussenVon, fangVon, umrissVon,
} from './qa_umriss.js';
import { VORLAGEN, vorlagenInhalt, vorlagenText } from './qa_vorlagen.js';
import { t } from './sprache.js';
import {
  ausVorlage, eintragVon, gueltigesMaterial, katalog, mitteAendern, zustand,
} from './zustand.js';

/**
 * Die Arten, deren Umriss nur der Kern kennt -- Stahlprofil und
 * Blechverbunddecke (qa_umriss.js): ein Punkt mit einer Fläche, eingesetzt
 * mit ihrer Vorlage.
 */
const UMRISSE = [PROFIL, BLECHDECKE];

/**
 * Die Arten des Querschnitts. In dieser Folge geht das allgemeine Fenster
 * ihre Elemente durch -- beim Kopieren etwa bekommen sie in ihr ihre neuen
 * Kennungen.
 */
const ARTEN = [FLAECHE, STAB, SPANNGLIED, STABLINIE, SCHUBWAND, HILFSLINIE, SCHNITT, ...UMRISSE];

/**
 * Was über den Flächen liegt, von unten nach oben: die Wände unter der
 * Bewehrung, zuoberst ein Profil oder eine Decke, deren Umriss der Kern noch
 * nicht kennt. Die Flächen selbst liegen nach ihrer Tiefe darunter.
 */
const ZEICHENFOLGE = [SCHUBWAND, HILFSLINIE, SCHNITT, STABLINIE, STAB, SPANNGLIED, ...UMRISSE];

/** Was die Werkzeuge anlegen: jede Art ausser denen, die eine Vorlage einsetzt. */
const GEZEICHNET = ARTEN.filter((art) => !UMRISSE.includes(art));

/**
 * Die Werkzeuge, in der Folge ihrer Knöpfe, je mit der Art, die es anlegt
 * (`art`), und was in der Seitenleiste über deren Feldern steht (`kopf`).
 * Die Bewehrung zeichnet als Linie oder als Punkt, je nach ihrem Schalter.
 * Stahlprofil, Blechverbunddecke und Vorlage setzen etwas Fertiges an einem
 * Punkt ein, mit ihrem eigenen Befehl.
 */
const WERKZEUGE = [
  { name: 'polygon', text: t('Querschnitt zeichnen'), zeichen: 'cad-querschnitt', taste: 'p', form: 'polygon',
    titel: t('Querschnitt zeichnen: Ecke um Ecke eine Fläche aus Beton, Baustahl oder Holz – '
      + 'ohne Material eine Aussparung'),
    art: FLAECHE },
  { name: 'bewehrung', text: t('Bewehrung'), zeichen: 'cad-bewehrung', taste: 'b',
    form: (a) => (punktweise(a) ? 'knoten' : 'linie'),
    titel: t('Bewehrung: eine Linie mit Stäben oder einzelne Stäbe'),
    art: (a) => (punktweise(a) ? STAB : STABLINIE), kopf: formWahl },
  VORLAGEN.stahlprofil,
  VORLAGEN.blechdecke,
  SPANNSTAHL,
  { name: 'schubwand', text: t('Schubwand'), zeichen: 'cad-schubwand', taste: 'w', form: 'linie',
    titel: t('Schubwand: eine Wand mit Bügeln, für Querkraft und Torsion'), art: SCHUBWAND },
  SCHNITTWERKZEUG,
  { name: 'hilfspunkt', text: t('Hilfspunkt'), zeichen: 'cad-hilfspunkt', taste: 'k', form: 'knoten',
    titel: t('Hilfspunkt: ein Knoten ohne Element, zum Fangen'),
    kopf: () => hinweis(t('Ein Knoten ohne Element: daran fängt der Zeiger.')) },
  { name: 'hilfslinie', text: t('Hilfslinie'), zeichen: 'cad-hilfslinie', taste: 'h', form: 'linie',
    titel: t('Hilfslinie: rechnet nicht mit – geschlossen wird sie zur Fläche'), art: HILFSLINIE,
    kopf: () => hinweis(t('Rechnet nicht mit. Gewählt und geschlossen, werden Hilfslinien zu einer Fläche.')) },
  VORLAGEN.vorlage,
];

/** Ob die Bewehrung einzelne Stäbe zeichnet, statt Linien mit Stäben. */
function punktweise(a) {
  return a.qa.vorgaben.bewehrung === 'punkt';
}

/** Ein Satz in der Seitenleiste, was ein Werkzeug tut. */
function hinweis(satz) {
  return el('p.cad-hinweis-klein', { text: satz });
}

/** Das Werkzeug `name` -- oder nichts. */
function werkzeugVon(name) {
  return WERKZEUGE.find((w) => w.name === name);
}

/** Die Art, die das Werkzeug `name` anlegt -- die der Bewehrung nach ihrem Schalter --, oder nichts. */
function artDes(a, name) {
  const art = werkzeugVon(name)?.art;
  return typeof art === 'function' ? art(a) : art;
}

// ===========================================================================
// Das Fenster einer Analyse
// ===========================================================================

/**
 * Das Zeichenfenster einer Analyse, samt der Liste darunter. Die Tafel ruft
 * das bei jedem Neubau.
 */
export function zeichenbereich(analyse, listeBauen) {
  return cadBereichMitListe(fensterVon(analyse.kennung), listeBauen);
}

/**
 * Die Zeichenfenster der Analysen, je Kennung eines (cad_app.js). Was die
 * Analyse an der Ansicht braucht -- Vorgaben, Antwort des Kerns, Namen --,
 * hängt als `a.qa` am Fenster.
 */
const fensterVon = cadApp('qa', adapter, (a) => { a.qa = a.adapter.qa; });

/**
 * Die Materialien, auf die die Analyse zeigt, wie der Kern sie zählt
 * (`QuerschnittsanalyseEintrag.materialien`, mit der Antwort zur Zeichnung)
 * -- null, solange die Antwort zur jetzigen Zeichnung aussteht.
 */
export function materialienVon(kennung) {
  return frischeAntwort(fensterVon(kennung))?.materialien ?? null;
}

/**
 * Für die Werte je Material einer Rechenwahl (`werkstoffzeilen` in
 * nachweise.js): die Materialien der Analyse -- und solange sie fehlen,
 * warum. Ein Balkensystem, dessen Querschnitt aus ihr kommt, nimmt sie aus
 * ihren Zeichendaten: sein Fenster ist nicht ihres.
 */
export function werkstoffeVon(kennung) {
  const materialien = materialienVon(kennung);
  return {
    materialien,
    wartet: (materialien === null && kernfehler(fensterVon(kennung))) || t('Der Kern liest die Zeichnung …'),
  };
}

/**
 * Was der Kern zuletzt über die Bauweise sagte: eine Angabe der letzten
 * Antwort, auch einer älteren -- sonst sprängen die Kacheln bei jeder
 * Änderung um, bis die neue da ist. Vor der ersten Antwort `wartend`: der
 * Fehler des Kerns oder dass er liest.
 */
function bauweisenangabe(kennung, schluessel, wartend = false) {
  const a = fensterVon(kennung);
  const antwort = frischeAntwort(a) || a.adapter.kern.antwort;
  if (antwort) return antwort[schluessel] || '';
  return wartend ? kernfehler(a) || t('Der Kern liest die Zeichnung …') : '';
}

/**
 * Wonach sich die Kacheln der Analyse richten: die Bauweise, warum Nachweise
 * oder Analysen fehlen, ob «Knicken und Kippen» eine Kurve und «Längsschub»
 * eine Angabe fehlt -- ohne Antwort, warum sie fehlt. Ändert sich das, zeigt
 * die Mitte andere Kacheln (`beantwortet` des Adapters).
 */
function kachelstand(a) {
  const { antwort } = a.adapter.kern;
  return antwort ? JSON.stringify(['bauweise', 'ohne_nachweise', 'ohne_analysen',
    'knickkurven_fehlen', 'laengsschub_fehlt'].map((s) => antwort[s] ?? '')) : kernfehler(a);
}

/**
 * Die Bauweise des Querschnitts, wie der Kern sie nennt: «stahlbeton»,
 * «stahl», «verbund», «blechverbund», «holz» -- leer ohne, dann sagt
 * `ohneNachweiseVon` warum.
 */
export function bauweiseVon(kennung) {
  return bauweisenangabe(kennung, 'bauweise');
}

/**
 * Warum der Querschnitt keinen Nachweis hat, vom Kern: ohne Bauweise -- noch
 * kein Material, eine Mischung -- und aus mehreren Hölzern; vor seiner
 * ersten Antwort, dass er liest. Leer, wo er Nachweise hat.
 */
export function ohneNachweiseVon(kennung) {
  return bauweisenangabe(kennung, 'ohne_nachweise', true);
}

/**
 * Warum der Querschnitt keine Spannung-Dehnung-Analyse hat, vom Kern: ohne
 * Bauweise wie bei den Nachweisen, im Verbund «Einen Verbundquerschnitt
 * rechnen …». Vor der ersten Antwort, dass er liest; leer, wo er sie hat.
 */
export function ohneAnalysenVon(kennung) {
  return bauweisenangabe(kennung, 'ohne_analysen', true);
}

/**
 * Was der Kern zu den Knickspannungskurven sagt: `eigene` je Achse die des
 * einzigen Profils, `{kurve, grund}` -- leer, wo der Querschnitt mehr ist
 * als ein Profil --, `fehlen` als Satz, welche den Fällen von Knicken und
 * Kippen fehlt, leer, wo keine fehlt.
 */
export function knickkurvenVon(kennung) {
  return {
    eigene: bauweisenangabe(kennung, 'knickkurven'),
    fehlen: bauweisenangabe(kennung, 'knickkurven_fehlen'),
  };
}

/**
 * Was dem Längsschub einer Blechverbunddecke fehlt, kurz für ihre Kachel:
 * «m, k und L fehlen». Leer, wo nichts fehlt -- und ohne Decke.
 */
export function laengsschubFehltVon(kennung) {
  return bauweisenangabe(kennung, 'laengsschub_fehlt');
}

// ===========================================================================
// Der Adapter
// ===========================================================================

/** Die Felder der Art `art`, die ein Material nehmen, je mit den Arten davon -- vom Kern (`materialfeld`). */
function stofffelder(art) {
  return Object.entries(katalog('felder', art.klasse)).filter(([, f]) => f.stoffe)
    .map(([feld, f]) => [feld, f.stoffe]);
}

/**
 * Was die Werkzeuge als Nächstes anlegen, je Liste -- jedes Material das
 * erste, das sein Feld nimmt --, dazu, ob die Bewehrung als Linie oder als
 * Punkt zeichnet. Ansichtssache, nicht Teil des Projekts.
 */
function vorgabenNeu() {
  return {
    bewehrung: 'linie',
    ...Object.fromEntries(GEZEICHNET.map((art) => [art.liste, ausVorlage(art.klasse, Object.fromEntries(
      stofffelder(art).map(([feld, stoffe]) => [feld, gueltigesMaterial(stoffe)]),
    ))])),
  };
}

/**
 * Die Vorgaben, geprüft gegen das Projekt: einem Material, das es nicht
 * mehr gibt, folgt das erste, das das Feld nimmt -- wie in einem neuen
 * Fenster. Bis 2026-11-19 blieb ein gelöschter Stahl in der Vorgabe, und
 * jeder neue Stab verwies ins Leere. Wo leer eine Wahl ist -- eine Fläche
 * ohne Material ist eine Aussparung --, bleibt leer leer; und gibt es keinen
 * Ersatz, bleibt der alte Verweis stehen: sonst wäre die Fläche still eine
 * Aussparung.
 */
function vorgaben(a) {
  const v = a.qa.vorgaben;
  for (const art of GEZEICHNET) {
    for (const [feld, stoffe] of stofffelder(art)) {
      const w = v[art.liste][feld];
      v[art.liste][feld] = art.ohneMaterial ? w && (gueltigesMaterial(stoffe, w) || w) : gueltigesMaterial(stoffe, w);
    }
  }
  return v;
}

/**
 * Was der Adapter einer Analyse über die gemeinsame Grundlage hinaus weiss
 * (cad_app.js). Den Kern fragt er nach der Zeichnung (Anfrage `geometrie`);
 * aus der Antwort behält er die Namen der Elemente, und ein offenes Fenster
 * baut sich neu -- es zeigt vielleicht, was erst jetzt feststeht, die
 * Materialien einer Rechenwahl (`werkstoffeVon`) oder warum sie fehlen.
 */
function adapter(kennung) {
  const qa = { kennung, vorgaben: vorgabenNeu(), namen: new Map() };
  const vorsilben = katalog('querschnittsanalyse', 'vorsilben');
  return {
    qa,
    einstellung: { werkzeuge: WERKZEUGE },
    achsen: ['y', 'z'],
    // Womit die Kennungen jeder Art beginnen, sagt der Kern: dort zählen
    // alle Linien gemeinsam, ob Bewehrung, Wand, Hilfslinie oder Schnitt.
    arten: ARTEN.map((art) => ({ ...art, vorsilbe: vorsilben[art.liste] })),
    name: elementname,
    neuText,
    // Ein Hilfspunkt ist der Knoten selbst und legt nichts an.
    punktAnlegen: (a, z, knoten, werkzeug) => anlegen(a, z, artDes(a, werkzeug), { knoten }),
    linieAnlegen: (a, z, von, bis, werkzeug) => anlegen(a, z, artDes(a, werkzeug), { von, bis }),
    flaecheAnlegen: (a, z, knoten) => anlegen(a, z, FLAECHE, { knoten }),
    zeichnen,
    punktVorschau: (a, g, p, werkzeug) => vorschau(a, g, werkzeug, 'punkt', [p]),
    linienVorschau: (a, g, p, q, werkzeug) => vorschau(a, g, werkzeug, 'linie', [p, q]),
    // Der Schwerpunkt und die Ecken der Überdeckung (Benutzer, 2026-10-23),
    // dazu der Rahmen jedes Profils -- so legt sich eine Platte auf den
    // Flansch -- und die Ecken des Betons einer Decke.
    fangpunkte: (a) => {
      const g = frischeAntwort(a);
      return [
        ...(g?.brutto ? [{ p: [g.brutto.y_S, g.brutto.z_S] }] : []),
        ...(g?.flaechen || []).flatMap((x) => (x.ueberdeckung || []).map((p) => ({ p }))),
        ...fangVon(a, UMRISSE, eintragVon(kennung)),
      ];
    },
    trefferradius: (a, art, e) => art.radius?.(a, e) ?? 0,
    punktUmriss: (a, art, e) => (UMRISSE.some((u) => u.liste === art.liste) ? umrissVon(a, art, e) : null),
    umriss: (a) => umriss(a, eintragVon(kennung)),
    // Die Masse eines Profils oder einer Decke kennt nur der Kern: bis zu
    // seiner Antwort fehlt das Element im Umriss.
    umrissVollstaendig: (a) => UMRISSE.every((art) => (eintragVon(kennung)?.[art.liste] || [])
      .every((e) => umrissVon(a, art, e))),
    fragen: () => api.geometrie(zustand.projekt, kennung),
    // Was der Kern je Element weiss, steht unter dem Namen seiner Liste.
    nehmen: (a, antwort) => {
      a.qa.namen = new Map(ARTEN.flatMap((art) => (antwort[art.liste] || []).map((x) => [x.kennung, x.element])));
      return antwort;
    },
    // Aus Holz oder Stahl statt Beton, die erste Antwort oder keine: die
    // Analyse zeigt andere Kacheln (`kachelstand`).
    beantwortet: (a) => {
      const stand = kachelstand(a);
      const anders = stand !== a.qa.kachelstand;
      a.qa.kachelstand = stand;
      if (zustand.fenster || anders) mitteAendern();
    },
    eigenschaften,
    neuEigenschaften,
    aktionen,
  };
}

/** Der Name eines Elements, wie er im Bericht steht -- vom Kern. Knoten heissen nach ihrer Kennung. */
export function elementname(a, kennung) {
  if (!kennung) return '';
  return knotenname(kennung) ?? (a.qa.namen.get(kennung) || kennung);
}

/**
 * Was das Werkzeug als Nächstes anlegt, in Worten -- für die Frage in der
 * Seitenleiste. Mit den geprüften Vorgaben: es nennt das Material,
 * das das neue Element wirklich bekommt.
 */
function neuText(a, werkzeug) {
  const v = vorgaben(a);
  if (VORLAGEN[werkzeug]) return vorlagenText(a, werkzeug);
  const art = artDes(a, werkzeug);
  return art?.neu ? art.neu(v[art.liste]) : werkzeugVon(werkzeug)?.text || '';
}

/** Legt ein Element der Art `art` nach den Vorgaben in der Seitenleiste an, an den Knoten `wo`. */
function anlegen(a, z, art, wo) {
  if (!art) return null;
  const kennung = a.modell.naechsteKennung(z, a.modell.artVon.get(art.liste).vorsilbe);
  z[art.liste].push({ ...structuredClone(vorgaben(a)[art.liste]), kennung, ...wo });
  return kennung;
}

/** Was im Bild sein soll: alle Knoten, Profile und Decken -- sonst ein Meter im Quadrat. */
function umriss(a, analyse) {
  return rahmenVon([...(analyse?.knoten || []).map((k) => [k.y, k.z]), ...aussenVon(a, UMRISSE, analyse)],
    [[0, 0], [1000, 1000]]);
}

// ===========================================================================
// Zeichnen
// ===========================================================================

/**
 * Rot, was der Kern beanstandet, mit seinen Sätzen als Titel; was nur noch
 * fehlt -- ein Material, das zu wählen ist --, färbt nicht: die Meldung
 * steht grau unter der Zeichnung, wie im Balkensystem.
 */
function zeichnen(a, g) {
  const z = eintragVon(a.qa.kennung);
  const geo = frischeAntwort(a);
  const roh = a.adapter.kern.antwort;
  const { fehler, texte } = meldungenJe(a);
  const lagen = a.modell.lagen(z);
  const ort = (k) => lagen.get(k);
  const klassen = (kennung, ...weitere) => [...weitere, fehler(kennung) ? 'ist-fehler' : ''].join(' ');
  // Was jedes Element zum Zeichnen braucht -- auch, was der Kern zur
  // jetzigen Zeichnung von ihm weiss.
  const infos = new Map(ARTEN.flatMap((art) => (geo?.[art.liste] || []).map((x) => [x.kennung, x])));
  const je = (e) => ({ ort, klassen, texte, info: infos.get(e.kennung) });

  const schraffur = svgEl('pattern', {
    id: `qa-schraffur-${a.qa.kennung}`, patternUnits: 'userSpaceOnUse',
    width: 7, height: 7, patternTransform: 'rotate(45)',
  });
  schraffur.append(svgEl('line', { x1: 0, y1: 0, x2: 0, y2: 7, class: 'cad-schraffurstrich' }));
  const defs = svgEl('defs');
  defs.append(schraffur);
  g.append(defs);

  // Flächen, Profile und Decken: die äusseren zuerst, damit die inneren
  // darüber liegen. Wie tief jedes liegt, sagt der Kern -- auch eine ältere
  // Antwort; was er noch nicht kennt, liegt zuunterst. Wie ein Element mit
  // einem Umriss vom Kern aussieht, sagt seine Art: ein Profil ist aus
  // Baustahl, sein Loch ausgespart. Ohne Umriss -- ein Name, den die Tabelle
  // nicht kennt -- zeigt es ein Punkt an seinem Knoten, weiter unten.
  const tiefe = new Map([FLAECHE, ...UMRISSE].flatMap((art) => (roh?.[art.liste] || [])
    .map((x) => [x.kennung, x.tiefe])));
  const flaechen = [
    ...z.flaechen.map((f) => {
      const punkte = f.knoten.map(ort);
      const gibt = punkte.length >= 2 && punkte.every(Boolean);
      return gibt && { kennung: f.kennung, d: pfad(a.v, punkte), klasse: flaechenklasse(f.material) };
    }),
    ...UMRISSE.flatMap((art) => (z[art.liste] || []).map((e) => {
      const teile = umrissVon(a, art, e);
      return teile && { kennung: e.kennung, d: teile.map((teil) => pfad(a.v, teil)).join(' '), ...art.flaeche };
    })),
  ].filter(Boolean).sort((p, q) => (tiefe.get(p.kennung) ?? 0) - (tiefe.get(q.kennung) ?? 0));
  for (const { kennung, klasse, ...pfadwerte } of flaechen) {
    g.append(mitTitel(svgEl('path', { ...pfadwerte, class: klassen(kennung, klasse) }), texte(kennung)));
  }
  // Was über allen Flächen zu einem Element gehört: das Blech einer Decke.
  for (const art of UMRISSE) {
    for (const e of z[art.liste] || []) {
      const bild = art.darueber?.(a, e, je(e));
      if (bild) g.append(mitTitel(bild, texte(e.kennung)));
    }
  }

  // Die Überdeckung: das gerückte Polygon, gepunktet -- eine Hilfe zum
  // Zeichnen, sie rechnet nicht mit.
  for (const p of geo?.flaechen || []) {
    if (p.ueberdeckung) g.append(svgEl('path', { d: pfad(a.v, p.ueberdeckung), class: 'cad-ueberdeckung' }));
  }

  for (const zelle of geo?.zellen || []) {
    g.append(svgEl('path', {
      d: pfad(a.v, zelle.punkte), class: 'cad-zelle', fill: `url(#qa-schraffur-${a.qa.kennung})`,
    }));
  }

  for (const art of ZEICHENFOLGE) {
    for (const e of z[art.liste] || []) g.append(...art.bild(a, e, je(e)).filter(Boolean));
  }

  const masse = masseZeichnen(a, z, ort);
  if (masse) g.append(masse);
  if (geo?.brutto) {
    const [x, y] = nachBild(a.v, [geo.brutto.y_S, geo.brutto.z_S]);
    const s = svgEl('g', { class: 'cad-schwerpunkt' });
    s.append(
      svgEl('circle', { cx: x, cy: y, r: 6 }),
      svgEl('path', { d: `M${x - 9} ${y} H${x + 9} M${x} ${y - 9} V${y + 9}` }),
      text(x + 9, y - 7, 'S', 'cad-schwerpunkttext', 'start'),
    );
    g.append(s);
  }
}

/** Breite und Höhe dessen, was Material hat -- auch der Profile und Decken --: eine Masslinie unten, eine links. */
function masseZeichnen(a, z, ort) {
  const punkte = [...z.flaechen.filter((f) => f.material).flatMap((f) => f.knoten.map(ort)),
    ...aussenVon(a, UMRISSE, z)].filter(Boolean);
  if (punkte.length < 2) return null;
  const ys = punkte.map((p) => p[0]);
  const zs = punkte.map((p) => p[1]);
  const [y0, y1, z0, z1] = [Math.min(...ys), Math.max(...ys), Math.min(...zs), Math.max(...zs)];
  const [xl, hu] = nachBild(a.v, [y0, z0]);
  const [xr, ho] = nachBild(a.v, [y1, z1]);
  const g = svgEl('g');
  const unten = Math.min(hu + 22, a.v.hoehe - 8);
  const links = Math.max(xl - 22, 8);
  if (xr - xl > 30) {
    g.append(
      svgEl('path', {
        d: `M${xl} ${unten} H${xr} M${xl} ${unten - 5} V${unten + 5} M${xr} ${unten - 5} V${unten + 5}`,
        class: 'cad-mass',
      }),
      text((xl + xr) / 2, unten - 4, zahlText(y1 - y0), 'cad-masstext'),
    );
  }
  if (hu - ho > 30) {
    const hoehenmass = text(links - 4, (hu + ho) / 2, zahlText(z1 - z0), 'cad-masstext');
    hoehenmass.setAttribute('transform', `rotate(-90 ${(links - 4).toFixed(1)} ${((hu + ho) / 2).toFixed(1)})`);
    g.append(svgEl('path', {
      d: `M${links} ${ho} V${hu} M${links - 5} ${ho} H${links + 5} M${links - 5} ${hu} H${links + 5}`,
      class: 'cad-mass',
    }), hoehenmass);
  }
  return g;
}

/**
 * Was am Zeiger erscheint, während das Werkzeug zeichnet -- nach der Vorgabe
 * der Art, die es anlegt, und nur, wo sie die `form` hat, nach der das
 * Fenster fragt: ein Punkt oder eine Linie.
 */
function vorschau(a, g, werkzeug, form, punkte) {
  const art = artDes(a, werkzeug);
  if (art?.form !== form) return;
  const bild = art.vorschau?.(a, a.qa.vorgaben[art.liste], punkte);
  if (bild) g.append(bild);
}

// ===========================================================================
// Felder in der Seitenleiste
// ===========================================================================

/**
 * Der Schalter der Bewehrung: eine Linie mit Stäben oder einzelne Stäbe --
 * ein Werkzeug, zwei Formen. Umgestellt startet das Werkzeug neu, mit dem
 * Befehl der anderen Form.
 */
function formWahl(a) {
  const v = a.qa.vorgaben;
  return wahlSchalter({
    werte: [
      { wert: 'linie', beschriftung: t('Linie'), zeichen: 'cad-linienbewehrung',
        titel: t('Linienbewehrung: Stäbe auf einer Linie, nach Anzahl, Teilung oder verschmiert') },
      { wert: 'punkt', beschriftung: t('Punkt'), zeichen: 'cad-punktbewehrung',
        titel: t('Punktbewehrung: ein Stab je Klick') },
    ],
    gewaehlt: v.bewehrung, titel: t('Wie die Bewehrung gezeichnet wird'), klasse: '.cad-wahl',
    setzen: (w) => { v.bewehrung = w; a.werkzeugStarten('bewehrung'); },
  });
}

/**
 * Die Vorgaben für das, was ein Werkzeug als Nächstes anlegt -- nur die
 * seiner Art, darüber, was das Werkzeug dazu sagt. Was eines einsetzt, das
 * eine Vorlage ist, zeigt qa_vorlagen.js.
 */
function neuEigenschaften(a, werkzeug) {
  const v = vorgaben(a);
  if (VORLAGEN[werkzeug]) return vorlagenInhalt(a, werkzeug, v);
  const art = artDes(a, werkzeug);
  const felder = () => {
    const { wert, setzen } = vorgabe(a, v[art.liste]);
    return art.felder(wert, setzen);
  };
  const inhalt = [werkzeugVon(werkzeug)?.kopf?.(a), ...(art ? felder() : [])];
  return { inhalt: inhalt.filter(Boolean), schluessel: JSON.stringify([werkzeug, v]) };
}

/** Was gewählt ist (cad_app.js): Ecken und Knoten mit ihrer Lage, sonst Elemente einer Art. */
function eigenschaften(a) {
  return auswahlEigenschaften(a, { sonst: elementEigenschaften });
}

/**
 * Gewählte Elemente einer Art: ihre Felder, bei mehreren je Feld der
 * gemeinsame Wert oder «Var», wie im Balkensystem und in der Decke -- bis
 * 2026-11-19 standen die Werte des ersten da, und ein getippter Wert galt
 * unsichtbar für alle. Ein einzelnes sagt dazu, was der Kern von ihm weiss,
 * eine Linie ihre Länge.
 */
function elementEigenschaften(a, z, kennungen, liste) {
  const art = a.modell.artVon.get(liste);
  const { gewaehlt, wert, setzen } = zugleich(a, z, liste, kennungen);
  // Ein Profil hängt mit seiner Mitte an einem Knoten, eine Decke mit ihrer
  // Ecke: deren Lage steht bei ihm.
  const lage = art.lage ? lagefelder(a, z, kennungen, art.lage) : [];
  if (gewaehlt.length > 1) {
    return {
      titel: `${gewaehlt.length} × ${art.titel(null, wert)}`,
      inhalt: [...art.felder(wert, setzen), ...lage].filter(Boolean),
    };
  }
  const [e] = gewaehlt;
  const info = frischeAntwort(a)?.[liste]?.find((x) => x.kennung === e.kennung);
  return {
    titel: `${elementname(a, e.kennung)} · ${art.titel(e, wert)}`,
    inhalt: [
      ...art.felder(wert, setzen, info),
      ...lage,
      art.form === 'linie' ? laengenzeile(a, z, e) : null,
      ...(art.info?.(info, e) || []),
      ...meldungszeilen(a, [e.kennung]),
    ].filter(Boolean),
  };
}
