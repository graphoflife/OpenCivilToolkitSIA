/**
 * decke.js -- Mittlere Tafel: Eingaben einer Stahlbetondecke, und was rechts von ihr steht.
 *
 * Von oben nach unten:
 *
 *     Decke       Bezeichnung, Zeichnung samt Liste, Beschreibung
 *     Eingaben    Knöpfe, je mit einem Fenster (`KAPITEL`): das Verfahren --
 *                 die Streifenmethode mit der Breite der Streifen und wie
 *                 die Last auf die zwei Richtungen geht, oder die FEM mit
 *                 ihrer Netzweite --, die Lastfälle und Lastkombinationen
 *                 (lastfaelle.js), und welche Ergebnisbilder rechts stehen
 *                 -- über die ganze Platte oder längs eines Schnitts
 *
 * Rechts im Reiter «Diagramme» in der Streifenmethode der Grundriss mit der
 * Aufteilung und einer mit den Streifen, in der FEM einer mit dem Netz,
 * darunter je Zeile der Ergebnisse ein Bild der Schnittkräfte oder Lager
 * (dk_ergebnis.js); in der Zusammenfassung die Streifen je Richtung oder
 * das Netz, je Fall die Last und was die Lager tragen -- auch je Lager --,
 * und die Meldungen. Gerechnet wird im Kern (opencivil/decke); hier stehen
 * nur seine Zahlen.
 */

import {
  beschreibung, erklaerung, feld, karte, klappgruppe, meldungshinweise, panel, tabelle, wahlBlock,
  wahlSchalter,
} from './bausteine.js';
import { bezeichnung } from './maske.js';
import { zahlText } from './cad_ansicht.js';
import { listengruppen, listenzeilen, meldungsliste } from './cad_app.js';
import { ergebnisKarten } from './dk_ergebnis.js';
import { anteilText, grundrissBild, legende } from './dk_grundriss.js';
import { unterlageVon, zeichenbereich } from './dk_zeichnung.js';
import {
  auswahl, el, leerzustand, zahlfeld,
} from './dom.js';
import { kapitelFenster, kapitelPanel, zeilenstand } from './kapitel.js';
import { diagrammzeilen, lastenKapitel, lastfallWaehlen } from './lastfaelle.js';
import { t } from './sprache.js';
import {
  anzeigename, eintragAendern, eintragVon, feldangabe, katalog, stellungWort, zustand,
} from './zustand.js';

/** Ob eine Decke nach der FEM rechnet -- sonst nach der Streifenmethode. */
const nachFem = (decke) => decke.verfahren === 'fem';

/** Was die Streifenmethode einstellt, im Fenster «Verfahren». */
const STREIFEN = [
  [t('Breite'), t('höchstens so breit; geteilt wird zudem an jeder Ecke, jedem Rand eines Trägers und Stützenbereichs und jedem Ende eines Linienlagers')],
  [t('automatisch'), t('je Stelle die Richtung, die Lager hat – trägt keine, fällt die Last dort aus; tragen beide, nahe einem Rand (ein Viertel der kürzeren Spannweite) zu ihm, in den Ecken je zur Hälfte, sonst mehr in die kürzere Spannweite – je ungleicher die Spannweiten, desto mehr; Folie 31, verallgemeinert nach Vorgabe')],
  [t('fest'), t('überall derselbe Anteil in Richtung 1')],
  [t('Zonen'), t('gehen beidem vor: dort gilt ihr Anteil – zu zeichnen im Fenster mit «Zone»')],
  [t('Bänder'), t('nur bei «automatisch»: die Rechnung legt sie selbst – durch jede Stütze, von Lager zu Lager, und an freien Rändern und Lochrändern, wo die Streifen quer dazu schon ein Lager haben. Ein Band liegt auf zwei Lagern oder mehr; ein eigener Träger oder eine Wand längs ersetzt es. Im Grundriss fein gestrichelt, nach Vorgabe')],
];

/** Was die FEM einstellt und wie sie rechnet, im Fenster «Verfahren». */
const FEM = [
  [t('Netzweite'), t('so weit liegen die Knoten des Netzes höchstens auseinander – feiner rechnet genauer, aber länger; mehr als 3000 Knoten rechnet sie nicht')],
  [t('Platte'), t('linear elastisch und ungerissen, mit E_cm und ν_c ihres Betons; Dreiecke nach Kirchhoff (DKT) – umgelagert wird nichts')],
  [t('Stützen'), t('halten die Platte als Punkt: über ihnen wachsen die Momente mit feinerem Netz ohne Grenze')],
  [t('Träger'), t('ein Balken in der Platte: b × (h + h_T) ohne den Teil der Platte, ohne Drillsteifigkeit')],
  [t('Zonen'), t('zählen nur in der Streifenmethode')],
];

const HILFE = {
  decke: (d) => ({
    zeilen: [
      [t('Achsen'), t('x nach rechts, y nach oben, in m; Dicken und Stützen in mm')],
      [t('Platte'), nachFem(d)
        ? t('ein Umriss mit Dicke und Beton – E_cm, ν_c und Gewicht vom Beton, mit g = 10 m/s²')
        : t('ein Umriss mit Dicke und Beton – E_cm und Gewicht vom Beton, mit g = 10 m/s²; '
          + 'ihre Streifen tragen in Richtung 1 und 2, in Grad gegen x')],
      [t('Linienlager'), t('eine Wand oder ein Rand: vertikal gehalten, eingespannt oder beides – eingespannt allein wie eine Symmetrieachse')],
      [t('Stütze'), nachFem(d) ? t('an einem Knoten: sie hält die Platte dort als Punkt')
        : t('an einem Knoten, b_x × b_y; die Streifen geben ihre Last über den Stützenbereich ab')],
      [t('Träger'), nachFem(d)
        ? t('ein Unterzug oder ein Überzug, h_T über oder unter die Platte: die FEM rechnet ihn als Balken '
          + 'in der Platte. Sein M und V unter «Ergebnisse», aus Balken und Platte über seine Breite b')
        : t('ein Unterzug oder ein Überzug: die Streifenmethode rechnet ihn als starken Streifen der Breite b '
          + 'in der Platte – er liegt auf Lagern, Stützen und Trägern höherer Stufe. Sein M und V unter «Ergebnisse»')],
      [t('Zone'), nachFem(d) ? t('zählt nur in der Streifenmethode')
        : t('dort geht ihr Anteil der Last in Richtung 1, der Rest in Richtung 2')],
      [t('Schnitt'), t('eine Linie, längs der ein Ergebnisbild die Schnittkraft wie an einem Balken zeigt – er rechnet nicht mit')],
    ],
    formel: nachFem(d) ? t('FEM: die Platte linear elastisch, D = E_cm · h³ / (12 · (1 − ν_c²))')
      : t('Streifenmethode: jede Last in Streifen zweier Richtungen; die Streifen tragen ohne Drillmoment, '
        + 'schiefe Richtungen geben in x, y ein m_xy'),
  }),
  verfahren: (d) => ({
    zeilen: [
      [t('Streifenmethode'), t('jede Last in Streifen zweier Richtungen – ein Gleichgewicht für die Tragsicherheit')],
      ['FEM', t('die Platte mit finiten Elementen, wie sie sich elastisch verformt – auch die Durchbiegung')],
      ...(nachFem(d) ? FEM : STREIFEN),
    ],
    formel: nachFem(d) ? 'D = E_cm · h³ / (12 · (1 − ν_c²))' : 'q₁ = α · q   q₂ = (1 − α) · q',
  }),
  ergebnisse: (d) => ({
    zeilen: [
      [t('Fall'), t('ein Lastfall oder eine Kombination – gerechnet wird jeder Fall')],
      [t('Wo'), t('über die ganze Platte, längs eines Schnitts oder in einem Träger – längs wie an einem Balken, positive Werte unten, die Stelle s ab seinem Anfang. Ein Schnitt zeigt die Lager, die er kreuzt, und die Träger und Bänder, durch die er läuft, als Fläche')],
      ['M, V', nachFem(d)
        ? t('Moment und Querkraft eines Trägers über seine ganze Breite, in kNm und kN – '
          + 'sein Balken und die Platte über seine Breite b zusammen')
        : t('Moment und Querkraft eines Trägers über seine ganze Breite, in kNm und kN – '
          + 'wie er als Durchlaufträger gerechnet ist, auf seinen Lagern')],
      ['m_x, m_y', nachFem(d) ? t('die Momente je Meter in x und y, positiv mit Zug unten')
        : t('die Momente je Meter in x und y, positiv mit Zug unten – bei schiefen Streifen aus m_η umgerechnet')],
      ['m_xy', nachFem(d) ? t('das Drillmoment je Meter')
        : t('das Drillmoment je Meter: nur, wo ein Streifen schief zu x und y trägt')],
      ['v_x, v_y, v_0', t('die Querkräfte je Meter und die Hauptquerkraft v_0 = √(v_x² + v_y²)')],
      ...(nachFem(d) ? [['w', t('die Durchbiegung in mm, positiv nach unten – nur in der FEM')]] : []),
      ['m_xu, m_yu, m′_xu, m′_yu', nachFem(d)
        ? t('die erforderlichen Biegewiderstände je Meter nach der linearisierten '
          + 'Fliessbedingung, SIA 262:2025, 4.3.2.6, (34): unten m_x + |m_xy|, oben −m_x + |m_xy|, in y ebenso – '
          + 'null, wo keiner nötig ist')
        : t('die erforderlichen Biegewiderstände je Meter nach der linearisierten '
          + 'Fliessbedingung, SIA 262:2025, 4.3.2.6, (34): unten m_x + |m_xy|, oben −m_x + |m_xy|, in y ebenso – '
          + 'null, wo keiner nötig ist; ohne die Lastverteilelemente über Stützen und Einzellasten, die im Bericht stehen')],
      [t('Lager'), t('je Linienlager der Verlauf seiner Kraft über die Länge; darunter je Lager die Summe, eingespannt auch sein Moment, negativ, wo es oben zieht')],
      [t('Farben'), nachFem(d)
        ? t('über jedem Dreieck des Netzes linear zwischen den Werten an seinen Ecken – an einem Knoten gemittelt '
          + 'über die Dreiecke um ihn, ausser über Lager, Träger und Linienlasten hinweg')
        : t('in jeder Zelle ein Verlauf – längs eines Streifens glatt, quer springen die Werte an den Grenzen '
          + 'der Streifen, weil jeder seinen Teil der Last trägt')],
      [t('Angeschrieben'), t('der grösste und der kleinste Wert, mit Punkt an seiner Stelle; über einer Zelle der Wert in ihrer Mitte')],
    ],
  }),
};

// ===========================================================================
// Unter der Zeichnung
// ===========================================================================

/**
 * Meldungen des Kerns -- zur Decke und zum gezeigten Lastfall -- und je Teil
 * eine Zeile (cad_app.js): ein Klick wählt im Fenster, eine Stütze oder
 * Punktlast über ihren Knoten; bei einer Last zeigt die Zeichnung dann
 * ihren Lastfall.
 */
function liste(a) {
  const z = eintragVon(a.dk.kennung);
  if (!z) return [];
  const zeile = (kennung, was, wert, lastfall = undefined) => listenzeilen(a)({
    kennung, was, wert, vorher: lastfall === undefined ? undefined : () => lastfallWaehlen(a, a.dk, lastfall),
  });
  const fall = (lf) => z.lastfaelle.find((x) => x.kennung === lf)?.name || t('kein Lastfall');
  const flaeche = (w) => `q = ${zahlText(w, 2)} kN/m²`;
  const beton = (k) => {
    const m = eintragVon(k);
    return m ? anzeigename(m) : t('kein Beton');
  };
  // Von selbst die Richtungen der letzten Antwort -- auch einer alten, wie das Bild darunter.
  const vonSelbst = a.adapter.kern.antwort?.von_selbst || {};
  const richtungen = (p) => {
    const [r1, r2] = p.richtungen_von_hand ? [p.richtung_1, p.richtung_2] : vonSelbst[p.kennung] || [];
    if (r1 === undefined) return p.richtungen_von_hand ? t('Richtungen von Hand') : t('Richtungen automatisch');
    const winkel = { r1: zahlText(r1, 1), r2: zahlText(r2, 1) };
    return p.richtungen_von_hand ? t('Richtungen {r1}°, {r2}° von Hand', winkel)
      : t('Richtungen {r1}°, {r2}° automatisch', winkel);
  };
  const halt = (l) => {
    if (l.vertikal && l.eingespannt) return t('vertikal, eingespannt');
    if (l.vertikal) return t('vertikal');
    return l.eingespannt ? t('eingespannt') : t('hält nichts');
  };
  // Was nur die Streifenmethode liest, steht nur bei ihr.
  const streifen = !nachFem(z);
  const gruppen = [
    [t('Platten'), z.platten.map((p) => zeile(p.kennung, `${zahlText(p.h, 0)} mm`,
      [beton(p.beton), t('{n} Ecken', { n: p.knoten.length }), streifen ? richtungen(p) : ''].filter(Boolean).join(' · ')))],
    [t('Linienlager'), z.linienlager.map((l) => zeile(l.kennung, `${l.von} → ${l.bis}`, halt(l)))],
    [t('Stützen'), z.stuetzen.map((s) => zeile(s.kennung, t('an {knoten}', { knoten: s.knoten }),
      `${zahlText(s.b_x, 0)} × ${zahlText(s.b_y, 0)} mm`
        + (streifen && s.bereich_von_hand
          ? ` · ${t('Bereich {lx} × {ly} m', { lx: zahlText(s.l_x, 2), ly: zahlText(s.l_y, 2) })}` : '')))],
    [t('Träger'), z.traeger.map((u) => zeile(u.kennung, `${u.von} → ${u.bis}`,
      [`b = ${zahlText(u.breite, 2)} m`, u.h_T > 0 || !streifen ? `h_T = ${zahlText(u.h_T, 0)} mm` : '',
        streifen ? t('Stufe {stufe}', { stufe: u.stufe }) : ''].filter(Boolean).join(' · ')))],
    [t('Zonen'), z.zonen.map((x) => zeile(x.kennung, anteilText(x.anteil), t('{n} Ecken', { n: x.knoten.length })))],
    [t('Lasten'), [
      ...z.platten.flatMap((p) => p.lasten.map((q) => zeile(p.kennung, t('ganze Platte'),
        `${flaeche(q.wert)} · ${fall(q.lastfall)}`, q.lastfall))),
      ...z.flaechenlasten.map((f) => zeile(f.kennung, t('{n} Ecken', { n: f.knoten.length }),
        `${flaeche(f.wert)} · ${fall(f.lastfall)}`, f.lastfall)),
      ...z.linienlasten.map((l) => zeile(l.kennung, `${l.von} → ${l.bis}`,
        `q = ${zahlText(l.wert, 2)} kN/m · ${fall(l.lastfall)}`, l.lastfall)),
      ...z.punktlasten.map((e) => zeile(e.kennung, t('an {knoten}', { knoten: e.knoten }),
        `${t('Q = {q} kN über {lx} × {ly} m', { q: zahlText(e.wert, 1), lx: zahlText(e.l_x, 2), ly: zahlText(e.l_y, 2) })}`
          + ` · ${fall(e.lastfall)}`,
        e.lastfall)),
    ]],
  ];
  return [
    unterlageVon(a) === 'aufteilung' ? legende(a.adapter.kern.antwort) : null,
    meldungsliste(a),
    ...listengruppen(a, gruppen),
  ];
}

// ===========================================================================
// Decke
// ===========================================================================

function deckeGruppe(decke) {
  const aendern = (veraenderer) => eintragAendern(decke.kennung, veraenderer);
  return panel({
    schluessel: 'decke/Decke', titel: t('Decke'), zusatz: t('x nach rechts, y nach oben, m'), breit: true,
  }, [
    bezeichnung(decke, aendern, erklaerung(HILFE.decke(decke).zeilen, HILFE.decke(decke).formel)),
    zeichenbereich(decke, liste),
    el('div.unterkapitel', {}, [beschreibung(decke, aendern)]),
  ]);
}

// ===========================================================================
// Verfahren
// ===========================================================================

/** Wie die Verfahren und die Aufteilung im Schalter heissen -- vom Kern. */
const VERFAHREN = () => katalog('decke', 'verfahren');
const AUFTEILUNGEN = () => katalog('decke', 'aufteilungen');

/**
 * Wie breit die Streifen höchstens sind und wie die Last auf die zwei
 * Richtungen geht: automatisch oder überall derselbe Anteil -- in einer
 * Zone deren.
 */
function streifenInhalt(decke) {
  const aendern = (veraenderer) => eintragAendern(decke.kennung, veraenderer);
  return [
    feld(t('Streifenbreite'), zahlfeld({
      wert: decke.streifenbreite, schritt: 0.05, angabe: feldangabe('decke', 'streifenbreite'),
      titel: t('So breit sind die Streifen höchstens – schmaler, wo eine Ecke oder ein Lager sie teilt'),
      beiAenderung: (w) => aendern((d) => { d.streifenbreite = w; }),
    }), feldangabe('decke', 'streifenbreite').einheit),
    wahlBlock(t('Aufteilung'), wahlSchalter({
      werte: AUFTEILUNGEN().map((x) => ({ wert: x.wert, beschriftung: x.beschriftung, titel: x.titel })),
      gewaehlt: decke.aufteilung, titel: t('Wie die Last ausserhalb der Zonen auf die zwei Richtungen geht'),
      setzen: (w) => aendern((d) => { d.aufteilung = w; }),
    })),
    decke.aufteilung === 'fest' ? feld(t('Anteil in Richtung 1'), zahlfeld({
      wert: decke.anteil, schritt: 10, angabe: feldangabe('decke', 'anteil'),
      titel: t('Dieser Anteil der Last geht in Richtung 1, der Rest in Richtung 2'),
      beiAenderung: (w) => aendern((d) => { d.anteil = w; }),
    }), feldangabe('decke', 'anteil').einheit) : feld(feldangabe('decke', 'bandbreite').heisst, zahlfeld({
      wert: decke.bandbreite, schritt: 0.25, angabe: feldangabe('decke', 'bandbreite'),
      titel: t('So breit sind die Bänder, die die Rechnung an offenen Rändern und über Stützen legt'),
      beiAenderung: (w) => aendern((d) => { d.bandbreite = w; }),
    }), feldangabe('decke', 'bandbreite').einheit),
    decke.aufteilung === 'fest' ? null : el('p.karte-hinweis', {
      text: t('Bänder legt die Rechnung selbst: durch jede Stütze und an freien Rändern und Lochrändern – '
        + 'fein gestrichelt im Grundriss.'),
    }),
    el('p.karte-hinweis', { text: t('In einer Zone gilt ihr eigener Anteil – gezeichnet im Fenster mit «Zone».') }),
  ].filter(Boolean);
}

/** Wie fein das Netz der FEM ist -- und was sie annimmt. */
function femInhalt(decke) {
  const aendern = (veraenderer) => eintragAendern(decke.kennung, veraenderer);
  return [
    feld(t('Netzweite'), zahlfeld({
      wert: decke.netzweite, schritt: 0.1, angabe: feldangabe('decke', 'netzweite'),
      titel: t('So weit liegen die Knoten des Netzes höchstens auseinander – feiner rechnet genauer und länger'),
      beiAenderung: (w) => aendern((d) => { d.netzweite = w; }),
    }), feldangabe('decke', 'netzweite').einheit),
    el('p.karte-hinweis', {
      text: t('Die Platte rechnet linear elastisch und ungerissen, mit E_cm und ν_c ihres Betons. Eine Stütze '
        + 'hält sie als Punkt, ein Träger ist ein Balken in ihr.'),
    }),
    decke.zonen.length ? el('p.karte-hinweis', { text: t('Die Zonen zählen nur in der Streifenmethode.') }) : null,
  ].filter(Boolean);
}

/** Nach welchem Verfahren die Decke rechnet, darunter, was es einstellt. */
function verfahrenInhalt(decke) {
  const aendern = (veraenderer) => eintragAendern(decke.kennung, veraenderer);
  return [
    wahlBlock(t('Verfahren'), wahlSchalter({
      werte: VERFAHREN(), gewaehlt: decke.verfahren,
      titel: t('Wie die Decke gerechnet wird'), setzen: (w) => aendern((d) => { d.verfahren = w; }),
    })),
    ...(nachFem(decke) ? femInhalt(decke) : streifenInhalt(decke)),
  ];
}

/** Ob die Zeile das Bild eines Trägers zeigt -- dann gelten M und V statt der Grössen der Platte. */
const imTraeger = (decke, zeile) => decke.traeger.some((u) => u.kennung === zeile.schnitt);

/**
 * Die Grössen, die eine Zeile zeigen kann: die eines Trägers oder die der
 * Platte -- soweit das Verfahren der Decke sie rechnet.
 */
const groessenDer = (decke, zeile) => katalog('decke', 'diagrammgroessen')
  .filter((g) => g.traeger === imTraeger(decke, zeile) && g.verfahren.includes(decke.verfahren));

/**
 * Wo ein Ergebnisbild hinsieht: über die ganze Platte, längs eines Schnitts
 * oder in einem Träger -- eine Wahl aus dem Projekt, darum eine Liste.
 * Nur, wenn es Schnitte oder Träger gibt; die Lagerkräfte zeigen immer
 * die ganze Decke. Was es nicht mehr gibt, steht als «– gelöscht, neu wählen –» da. Wer
 * zwischen Platte und Träger wechselt, bekommt dort die erste Grösse:
 * m_x hat ein Träger nicht, M die Platte nicht.
 */
function ortWahl(decke, zeile, aendern) {
  if (zeile.groesse === 'lager' || !(decke.schnitte.length || decke.traeger.length || zeile.schnitt)) return null;
  const werte = [{ wert: '', beschriftung: t('ganze Platte') },
    ...decke.schnitte.map((s) => ({ wert: s.kennung, beschriftung: t('längs Schnitt {name}', { name: s.kennung }) })),
    ...decke.traeger.map((u) => ({ wert: u.kennung, beschriftung: t('Träger {name}', { name: u.kennung }) }))];
  return auswahl({
    werte: werte.some((x) => x.wert === zeile.schnitt) ? werte
      : [{ wert: zeile.schnitt, beschriftung: t('– gelöscht, neu wählen –') }, ...werte],
    gewaehlt: zeile.schnitt,
    titel: t('Über die ganze Platte, längs eines Schnitts – zu zeichnen im Fenster mit «Schnitt» – '
      + 'oder in einem Träger: M und V über seine ganze Breite'),
    beiAenderung: (w) => aendern((z) => {
      z.schnitt = w;
      const moeglich = groessenDer(decke, z);
      if (!moeglich.some((g) => g.wert === z.groesse)) z.groesse = moeglich[0].wert;
    }),
  });
}

/**
 * Die Eingaben, die nicht im Zeichenfenster stehen -- als Knöpfe, jeder mit
 * seinem Fenster, wie im Balkensystem. Unter dem Namen klein, was gilt.
 */
const KAPITEL = [
  {
    titel: t('Tragwerk'),
    kapitel: [
      {
        schluessel: 'verfahren', name: t('Verfahren'), titel: t('Verfahren'), hilfe: HILFE.verfahren,
        inhalt: verfahrenInhalt,
        stand: (d) => ({
          an: true,
          text: nachFem(d) ? t('FEM · Netz {weite} m', { weite: zahlText(d.netzweite, 2) })
            : `${t('Streifenmethode · {breite} m', { breite: zahlText(d.streifenbreite, 2) })} · ${
              d.aufteilung === 'fest' ? anteilText(d.anteil)
                : `${stellungWort(AUFTEILUNGEN(), d.aufteilung)} · `
                  + t('Bänder {breite} m', { breite: zahlText(d.bandbreite, 2) })}`,
        }),
      },
    ],
  },
  lastenKapitel({
    klasse: 'decke',
    eigengewicht: {
      text: 'ρ · g · h',
      titel: t('Je Platte die Dichte des Stahlbetons mal g = 10 m/s² mal ihre Dicke'),
    },
  }),
  {
    titel: t('Analyse'),
    kapitel: [
      {
        schluessel: 'ergebnisse', name: t('Ergebnisse'), titel: t('Ergebnisse'), hilfe: HILFE.ergebnisse,
        inhalt: (d) => diagrammzeilen(d, {
          groessen: (zeile) => groessenDer(d, zeile), vorlage: 'deckendiagramm',
          zusatz: (zeile, aendern) => ortWahl(d, zeile, aendern),
        }),
        stand: (d) => zeilenstand(d.diagramme, (n) => t('{n} {n:Diagramm|Diagramme}', { n }), t('kein Diagramm')),
      },
    ],
  },
];

/** Die Fenster der Decke, nach ihrem Schlüssel: die Kapitel. */
export function deckeFenster(decke, schluessel) {
  return kapitelFenster(decke, KAPITEL, schluessel);
}

export function deckeEditor(decke) {
  return [deckeGruppe(decke), kapitelPanel(decke, KAPITEL, { schluessel: 'decke/Eingaben', titel: t('Eingaben') })];
}

// ===========================================================================
// Rechts: Diagramme und Zusammenfassung
// ===========================================================================

/** Was die letzte Rechnung zu einer Decke zeichnet -- oder null. */
const zeichendaten = (kennung) => zustand.loesung?.zeichendaten?.[kennung] || null;

/**
 * Eine frische Decke, in Diagrammen und Zusammenfassung gleich. Die
 * Zusammenfassung sagte bis 2026-11-19 «Nicht gerechnet.» unter einem
 * roten Fehler.
 */
function ohnePlatte() {
  return karte(null, [leerzustand(t('Noch keine Platte.'), t('Zeichnen im Fenster mit «Platte».'))]);
}

/** «127 Knoten, 208 Dreiecke, höchstens 0.50 m auseinander»: das Netz der letzten Rechnung. */
const netzText = (netz) => t('{knoten} Knoten, {dreiecke} Dreiecke, höchstens {weite} m auseinander.', {
  knoten: netz.knoten.length, dreiecke: netz.dreiecke.length, weite: zahlText(netz.weite, 2),
});

/**
 * Die Karten einer Decke im Reiter «Diagramme»: in der Streifenmethode der
 * Grundriss mit der Aufteilung und einer mit den Streifen, in der FEM einer
 * mit dem Netz -- darunter die Ergebnisbilder. Das Panel darum baut
 * bericht.js.
 */
export function deckenKarten(kennung) {
  const decke = eintragVon(kennung);
  const daten = zeichendaten(kennung);
  if (!decke?.platten.length) return [ohnePlatte()];
  if (!daten?.gerechnet) {
    return [karte(null, [...meldungshinweise(daten?.meldungen), leerzustand(t('Noch nicht gerechnet.'))])];
  }
  if (daten.verfahren === 'fem') {
    const netz = grundrissBild(decke, daten, 'netz');
    return [
      karte(t('Netz'), [
        ...meldungshinweise(daten.meldungen), el('div.gb-bildhuelle', {}, [netz]),
        el('p.karte-hinweis', { text: netzText(daten.netz) }),
      ], { bild: netz, klasse: 'ist-breit' }),
      ...ergebnisKarten(kennung, decke, daten),
    ];
  }
  const aufteilung = grundrissBild(decke, daten, 'aufteilung');
  const streifen = grundrissBild(decke, daten, 'streifen');
  return [
    karte(t('Lastaufteilung'), [
      ...meldungshinweise(daten.meldungen),
      el('div.gb-bildhuelle', {}, [aufteilung]), legende(daten),
    ], { bild: aufteilung, klasse: 'ist-breit' }),
    karte(t('Streifen'), [
      el('div.gb-bildhuelle', {}, [streifen]),
      el('p.karte-hinweis', {
        text: t('Gestrichelt die Stützenbereiche: über sie geben die Streifen ihre Last an die Stützen ab.'),
      }),
    ], { bild: streifen, klasse: 'ist-breit' }),
    ...ergebnisKarten(kennung, decke, daten),
  ];
}

/** Welche zugeklappten Meldungen offen sind -- Ansichtssache, nicht Teil des Projekts. */
const MELDUNGEN_OFFEN = new Set();

/**
 * Was der Kern zu den Fällen meldet, jede Meldung einmal, vorn ihre Fälle
 * (`fallmeldungen`). Mehr als drei klappen zusammen, mit ihrer Anzahl --
 * offen, solange eine davon ein Fehler ist (Benutzer, 2026-11-20).
 */
function fallmeldungen(daten) {
  const meldungen = daten.fallmeldungen || [];
  const zeilen = meldungshinweise(meldungen);
  if (zeilen.length <= 3) return zeilen;
  const titel = t('Meldungen zu den Fällen');
  if (meldungen.some((m) => m.fehler)) MELDUNGEN_OFFEN.add(titel);
  return [klappgruppe(titel, zeilen, MELDUNGEN_OFFEN, 'meldungsgruppe')];
}

/**
 * Je Lastfall und Kombination die Last und was die Lager davon tragen -- die
 * Probe des Kerns --, darunter, was er zu den Fällen meldet. Was neben den
 * Platten liegt oder nicht getragen wird, nur, wo es das gibt.
 */
function faelleKarte(daten) {
  const faelle = daten.faelle || [];
  if (!faelle.length) return karte(t('Lasten'), [leerzustand(t('Kein Lastfall.'), t('Anlegen unter «Lastfälle».'))]);
  const spalten = [[t('Last'), 'summe'], [t('Lager'), 'lager'], [t('neben den Platten'), 'daneben'],
    [t('nicht getragen'), 'nicht_getragen']]
    .filter(([, feld], i) => i < 2 || faelle.some((f) => Math.abs(f[feld]) >= 5e-4));
  return karte(t('Lasten und Lagerkräfte'), [
    tabelle([t('Fall'), ...spalten.map(([wort]) => `${wort} [kN]`)],
      faelle.map((f) => [f.name, ...spalten.map(([, feld]) => zahlText(f[feld], 1))])),
    ...fallmeldungen(daten),
    el('p.karte-hinweis', {
      text: daten.verfahren === 'fem'
        ? t('Die Lager tragen die ganze Last ausser dem, was neben den Platten liegt oder auf einem Teil, '
          + 'der sich frei bewegen könnte.')
        : t('Die Lager tragen die ganze Last ausser dem, was neben den Platten liegt oder auf einem Streifen, '
          + 'der nicht trägt.'),
    }),
  ]);
}

/**
 * Je Lager, was es in jedem Fall trägt: jede Stütze ihre Kraft, jedes
 * Linienlager die Summe über seine Länge -- in kN.
 */
function lagerKarte(daten) {
  const faelle = daten.faelle || [];
  const lager = faelle[0]?.je_lager || [];
  if (!lager.length) return null;
  return karte(t('Lagerkräfte'), [
    tabelle([t('Lager'), ...faelle.map((f) => `${f.name} [kN]`)], lager.map((l, i) => [
      `${l.name} · ${l.art === 'stuetze' ? t('Stütze') : t('Linienlager')}`,
      ...faelle.map((f) => zahlText(f.je_lager[i].F, 1)),
    ])),
    el('p.karte-hinweis', { text: t('Den Verlauf längs eines Linienlagers zeigt das Bild «Lager» unter «Diagramme».') }),
  ]);
}

/**
 * Die Zusammenfassung einer Decke: die Meldungen, in der Streifenmethode je
 * Richtung, wie viele Feldstreifen sie hat, in der FEM das Netz, je Fall
 * Last und Lagerkraft und je Lager, was es trägt. Das Panel darum baut
 * bericht.js.
 */
export function deckenZusammenfassung(kennung) {
  const daten = zeichendaten(kennung);
  if (!eintragVon(kennung)?.platten.length) return [ohnePlatte()];
  if (!daten) return [karte(null, [leerzustand(t('Noch nicht gerechnet.'))])];
  if (!daten.gerechnet) return [karte(null, [...meldungshinweise(daten.meldungen), leerzustand(t('Nicht gerechnet.'))])];
  // Eine schräge Richtung heisst nach ihrem Winkel -- «71.57°» --, eine eigene Spalte dafür wiederholte ihn.
  return [
    daten.verfahren === 'fem'
      ? karte(t('Netz'), [...meldungshinweise(daten.meldungen), el('p', { text: netzText(daten.netz) })])
      : karte(t('Streifen'), [
        ...meldungshinweise(daten.meldungen),
        tabelle([t('Richtung'), t('Feldstreifen')], daten.richtungen.map((r) => [r.name, String(r.streifen)])),
      ]),
    faelleKarte(daten),
    lagerKarte(daten),
  ].filter(Boolean);
}

