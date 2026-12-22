/**
 * an_diagramme.js -- die Ergebnisse eines Balkensystems analytisch, rechts.
 *
 * Wie beim Balkensystem (bs_diagramme.js) je Zeile der Statik-Analyse ein
 * Diagramm, im selben Rahmen -- nur steht an jedem Wert seine Formel:
 *
 *   Verlauf       N, V, M, u_x, u_z oder φ je Stab, quer zum Stab
 *                 aufgetragen: N, V, M und φ positiv zur gestrichelten
 *                 Faser, u_x und u_z zu der Seite, in die ihre Achse zeigt
 *                 (die Achse dafür schickt der Kern je Stab); angeschrieben
 *                 die Werte an den Enden und die Extremwerte dazwischen mit
 *                 ihrer Stelle: «qL²/8», «x = L/2» -- eine Stelle, die nur
 *                 genähert ist, mit «≈»;
 *   Verschiebung  das System verschoben, überhöht; je Stab der grösste
 *                 Ausschlag mit Formel und Stelle;
 *   Lagerkräfte   je Lager seine Kräfte und sein Moment mit ihrer Formel.
 *
 * Die Form eines Bildes braucht Zahlen: der Kern rechnet sie mit L, EI und
 * q gleich 1 und den Verhältnissen unter «Vereinfachen»
 * (opencivil/web/analytischdaten.py) -- wo sie offen sind, steht unter dem
 * Bild, womit gezeichnet ist. Hängt die Stelle eines Extremwerts davon ab,
 * wie zwei Zeichen zueinander stehen, steht keine, und ein Satz unter dem
 * Bild sagt warum (Benutzer, 2026-12-17). Fahren mit der Maus zeigt über
 * einem Stab die Formeln des Stücks, über einem Knoten seine Verschiebung.
 *
 * Unter «Zusammenfassung» je Fall eine Tabelle: je Stab die Extremwerte
 * jeder Grösse mit ihrer Stelle, als Formel, und die Lagerkräfte. Gerechnet
 * wird hier nichts: Formeln, Stellen und Zahlen kommen fertig vom Kern.
 */

import {
  anschreiben, freistellen, verlaufsfarbe, verlaufskurve, zeigerEinrichten,
} from './achsen.js';
import { api } from './api.js';
import { karte, meldungshinweise } from './bausteine.js';
import {
  AUSSCHLAG, BREITE, amStab, auftrag, bildflaeche, bildrahmen, zwischen,
} from './bs_diagramme.js';
import { imBild, kraft, moment } from './bs_symbole.js';
import { systemkatalog } from './bs_teile.js';
import { text } from './cad_ansicht.js';
import { abstand, aufStrecke } from './cad_modell.js';
import { el, leerzustand, svgEl, wegDurch } from './dom.js';
import { antwortZu } from './fallantwort.js';
import { fallname, ohneFall } from './lastfaelle.js';
import { span } from './mathe.js';
import { t } from './sprache.js';
import { eintragVon, stellung, zustand } from './zustand.js';

const ART = 'balkensystem_analytisch';

/** Warum an einem Verlauf keine Stelle steht -- unter dem Bild und der Tabelle. */
const offen = () => t('Wo die Stelle offen ist, hängt sie davon ab, wie die Zeichen zueinander stehen – '
  + 'unter «Vereinfachen» lassen sie sich festlegen.');

// ===========================================================================
// Die Bilder
// ===========================================================================

/** Die Seite gegenüber -- für einen negativen Wert. */
const gegen = (n) => [-n[0], -n[1]];

/**
 * Ein Verlauf: je Stab die Fläche zwischen Stab und Ordinate, daran die
 * Marken des Kerns -- Formel, Stelle, ob ein Punkt dazugehört. `g`: die
 * Grösse mit ihrem Feld, ihrer Achse und ihrer Farbe.
 */
function verlaufsbild(r, daten, g) {
  const svg = bildflaeche(r, daten.staebe);
  const groesste = Math.max(0, ...Object.values(daten.staebe).flatMap((s) => s.proben.map((p) => Math.abs(p[g.feld]))));
  const k = groesste > 1e-12 ? AUSSCHLAG / groesste : 0;
  for (const s of Object.values(daten.staebe)) {
    // Die Achse quer zum Stab, zu der positive Werte stehen: die Faser, für
    // u_x und u_z ihre eigene.
    const { d, seite: n } = auftrag(r, { achsen: { x: s.achsen.x, z: s.achsen[g.achse || 'z'] } }, 'z');
    const ordinate = (x, v) => {
      const [bx, by] = r.bild(amStab(s, x));
      return [bx + d[0] * k * v, by + d[1] * k * v];
    };
    svg.append(...verlaufskurve(s.proben.map((p) => [p.x, p[g.feld]]), ordinate, g.klasse));
    for (const m of s.marken[g.feld] || []) {
      anschreiben(svg, ordinate(m.x, m.v), m.v >= 0 ? n : gegen(n), m.text,
        { punkt: m.punkt, stelle: m.stelle ?? null, klasse: g.klasse });
    }
  }
  return svg;
}

/** Die Verschiebung an der Stelle x eines Stabs, je Achse des Systems -- fürs Auge. */
const verschiebungBei = (s, x) => [0, 1].map((i) => zwischen(s.proben, x, (p) => p.u[i]));

/**
 * Die Verschiebung: das System verschoben, überhöht -- das unverformte
 * blass darunter. Je Stab der grösste Ausschlag mit Formel und Stelle,
 * auf der Seite, zu der er ausschlägt.
 */
function verformungsbild(r, daten) {
  const svg = bildflaeche(r, daten.staebe);
  const groesste = daten.groesste_verschiebung;
  // Überhöht, bis die grösste Verschiebung ein Zwölftel des Systems ist.
  const faktor = groesste > 1e-12 ? (r.groesse / 12) / groesste : 0;
  const verschoben = (lage, u) => r.bild(lage.map((w, i) => w + faktor * u[i]));
  const massstab = text(BREITE - 8, r.hoehe - 8, faktor ? t('überhöht gezeichnet') : t('keine Verschiebung'),
    'bs-d-text bs-d-zusatz', 'end');
  freistellen(svg, [massstab]);
  for (const s of Object.values(daten.staebe)) {
    svg.append(svgEl('path', { d: wegDurch(s.proben.map((p) => verschoben(amStab(s, p.x), p.u))), class: 'bs-d-verformt' }));
  }
  for (const s of Object.values(daten.staebe)) {
    const m = s.verschiebung;
    if (!m) continue;
    const vorher = r.bild(amStab(s, m.x));
    const nachher = verschoben(amStab(s, m.x), verschiebungBei(s, m.x));
    const weg = [nachher[0] - vorher[0], nachher[1] - vorher[1]];
    const l = Math.hypot(...weg);
    const seite = l > 1 ? [weg[0] / l, weg[1] / l] : auftrag(r, s, 'z').seite;
    anschreiben(svg, nachher, seite, m.text, { punkt: true, stelle: m.stelle, klasse: 'bs-d-w' });
  }
  for (const w of Object.values(daten.knoten)) {
    const [x, y] = verschoben(w.lage, w.u);
    const klasse = w.unbestimmt ? 'bs-d-knoten ist-unbestimmt' : 'bs-d-knoten';
    svg.append(svgEl('circle', { cx: x.toFixed(1), cy: y.toFixed(1), r: 2.5, class: klasse }));
  }
  svg.append(massstab);
  return svg;
}

/**
 * Die Lagerkräfte: je Lager seine Kräfte als Pfeil in ihrer Achse und sein
 * Moment -- daneben die Formel; der Pfeil zeigt, wohin die Kraft im Bild
 * wirkt, die Formel ist ihr Betrag (vom Kern).
 */
function lagerbild(r, daten, e) {
  const svg = bildflaeche(r, daten.staebe);
  const richtung = (achse) => e.achsen.map((a) => (a === achse ? 1 : 0));
  for (const l of daten.lager) {
    const w = daten.knoten[l.knoten];
    if (!w) continue;
    const p = r.bild(w.lage);
    for (const kr of l.kraefte) {
      const zeichen = kr.moment
        ? moment(r.v, p, null, kr.v, kr.text, 'bs-last bs-reaktion')
        : kraft(p, imBild(r.v, richtung(kr.achse)), kr.v, 34, kr.text, 'bs-last bs-reaktion');
      svg.append(zeichen);
      freistellen(svg, [zeichen.querySelector('text')]);
    }
  }
  return svg;
}

// ===========================================================================
// Fahren mit der Maus
// ===========================================================================

/** Das Stück eines Stabs, in dem die Stelle x liegt. */
const stueckBei = (s, x) => s.stuecke.find((st) => x <= st.bis + 1e-9) || s.stuecke[s.stuecke.length - 1];

/**
 * Was unter dem Zeiger liegt: ein Knoten -- seine Verschiebung als Formel,
 * oder dass seine Drehung offen ist --, sonst der nächste Stab mit den
 * Formeln des Stücks, über dem er steht (`zeilen(stueck)`).
 */
function finden(r, daten, punkt, zeilen) {
  for (const [k, w] of Object.entries(daten.knoten)) {
    const [x, y] = r.bild(w.lage);
    if (abstand(punkt, [x, y]) <= 10) {
      return { ort: [x, y], text: [t('Knoten {knoten}', { knoten: k }), ...w.texte,
        ...(w.unbestimmt ? [daten.unbestimmt_text] : [])] };
    }
  }
  let beste = null;
  for (const [name, s] of Object.entries(daten.staebe)) {
    const { q, t: anteil } = aufStrecke(punkt, r.bild(amStab(s, 0)), r.bild(amStab(s, s.L)));
    const d = abstand(punkt, q);
    if (d <= AUSSCHLAG + 6 && (!beste || d < beste.d)) beste = { d, name, s, x: anteil * s.L, q };
  }
  if (!beste) return null;
  const st = stueckBei(beste.s, beste.x);
  return {
    ort: beste.q,
    text: [t('{stab}, {von} ≤ x ≤ {bis}', { stab: beste.name, von: st.von_text, bis: st.bis_text }), ...zeilen(st)],
  };
}

// ===========================================================================
// Blätter
// ===========================================================================

/** Ein Diagramm der Statik-Analyse als Karte: der Fall der Zeile, die Grösse der Zeile. */
function diagrammKarte(kennung, system, zeile) {
  const e = systemkatalog(ART, 'ergebnisse');
  const groesse = stellung(systemkatalog(ART, 'diagrammgroessen'), zeile.groesse);
  const { titel } = groesse;
  const fall = fallname(system, zeile.fall);
  if (fall === null) {
    return karte(titel, [leerzustand(ohneFall(zeile, system),
      t('Unter «Statik-Analyse» einen Lastfall oder eine Kombination wählen.'))]);
  }
  const eintrag = antwortZu(kennung, fall, (f) => api.zeichnung(zustand.projekt, kennung, f));
  if (eintrag.fehler) return karte(`${titel} – ${fall}`, [el('p.hinweis.hinweis-warnung', { text: eintrag.fehler })]);
  const antwort = eintrag.daten || eintrag.alt;
  const daten = antwort?.im_fall;
  if (!daten) return karte(`${titel} – ${fall}`, [leerzustand(t('Diagramm wird gerechnet …'))]);
  const r = bildrahmen(daten.staebe, null, e.achsen);
  const unten = [];
  let svg;
  // Über einem Stab seine Verschiebung -- in einem Verlauf dessen Formel.
  let zeilen = (st) => [`u_x(x) = ${st.formeln.ux}`, `u_z(x) = ${st.formeln.uz}`];
  if (zeile.groesse === 'verschiebung') {
    svg = verformungsbild(r, daten);
  } else if (zeile.groesse === 'lagerkraefte') {
    svg = lagerbild(r, daten, e);
  } else {
    const g = {
      ...e.groessen[groesse.feld], feld: groesse.feld, achse: groesse.achse, klasse: verlaufsfarbe(groesse.feld),
    };
    svg = verlaufsbild(r, daten, g);
    zeilen = (st) => [`${g.zeichen}(x) = ${st.formeln[g.feld]}`];
    // Wo die Stelle offen bleibt, sagt es ein Satz -- sonst sucht man sie.
    if (Object.values(daten.staebe).some((s) => s.unklar.includes(groesse.feld))) {
      unten.push(el('p.bs-einheiten', { text: offen() }));
    }
  }
  if (daten.form) unten.push(el('p.bs-einheiten', { text: daten.form }));
  const huelle = el('div.bs-diagramm-huelle', {}, [svg]);
  zeigerEinrichten(huelle, svg, (punkt) => finden(r, daten, punkt, zeilen));
  return karte(`${titel} – ${daten.fall}`, [huelle, ...unten], {
    bild: svg, klasse: eintrag.daten ? '' : 'ist-veraltet',
  });
}

/** Die Diagramme eines Systems -- je Zeile der Statik-Analyse eine Karte. Das Panel darum baut bericht.js. */
export function analytischKarten(kennung) {
  const system = eintragVon(kennung);
  const uebersicht = zustand.loesung?.zeichendaten?.[kennung]?.uebersicht;
  if (uebersicht && !uebersicht.gueltig) {
    return [karte(null, meldungshinweise((uebersicht.meldungen || []).filter((m) => m.fehler || m.unfertig)))];
  }
  if (!system?.diagramme?.length) {
    return [karte(null, [leerzustand(t('Noch kein Diagramm.'),
      t('Anlegen unter «Statik-Analyse» mit «+ Diagramm».'))])];
  }
  return system.diagramme.map((zeile) => diagrammKarte(kennung, system, zeile));
}

// ===========================================================================
// Zusammenfassung
// ===========================================================================

/** Wo ein Wert liegt, als Formel: «x = L/2», genähert «x ≈ 0.4227·L». */
const stelleFormel = (s) => span(s.startsWith('\\approx') ? `x ${s}` : `x = ${s}`);

/**
 * Die Zeilen einer Grösse auf einem Stab: je Extremwert eine -- wie er
 * heisst, seine Formel und seine Stelle --, oder eine, die sagt, dass die
 * Stelle offen ist. Stab und Grösse stehen in der ersten.
 */
function extremzeilen(stab, zeichen, x) {
  const kopf = (i) => [el('td', { text: i ? '' : stab }), el('td', { text: i ? '' : zeichen })];
  if (x.unklar) return [el('tr', {}, [...kopf(0), el('td.an-offen', { colSpan: 3, text: t('Stelle offen') })])];
  return x.werte.map((w, i) => el('tr', {}, [...kopf(i), el('td.an-art', { text: w.heisst }),
    el('td', {}, [span(w.wert)]),
    el('td.an-stelle', {}, w.stellen.flatMap((s, k) => [...(k ? [', '] : []), stelleFormel(s)]))]));
}

/**
 * Die Zusammenfassung eines Systems als Karten: Meldungen, womit gezeichnet
 * wird, und je Fall die Extremwerte je Stab und Grösse und die
 * Lagerkräfte, als Formeln. Das Panel darum baut bericht.js.
 */
export function analytischZusammenfassung(kennung) {
  const u = zustand.loesung?.zeichendaten?.[kennung]?.uebersicht;
  if (!u?.gerechnet) return [karte(null, [leerzustand(t('Noch nicht gerechnet.'))])];
  const meldungen = meldungshinweise(u.meldungen);
  if (!u.gueltig) return [karte(null, meldungen)];
  if (!u.faelle.length) return [karte(null, [...meldungen, leerzustand(t('Kein Lastfall.'))])];
  const e = systemkatalog(ART, 'ergebnisse');
  const kopf = (spalten) => el('thead', {}, [el('tr', {}, spalten.map((s) => el('th', { text: s })))]);
  return [
    ...(meldungen.length || u.form ? [karte(null, [...meldungen, u.form ? el('p.bs-einheiten', { text: u.form }) : null])] : []),
    ...u.faelle.map((f) => {
      const zeilen = Object.entries(f.staebe).flatMap(([stab, je]) => Object.entries(je)
        .filter(([, x]) => !x.null)
        .flatMap(([feld, x]) => extremzeilen(stab, e.groessen[feld].zeichen, x)));
      const lager = f.lagerkraefte.map((l) => el('tr', {}, [el('td', { text: l.knoten }),
        ...e.lagerkraefte.map((g) => el('td', {}, [span(l[g.zeichen])]))]));
      const stelleOffen = Object.values(f.staebe).some((je) => Object.values(je).some((x) => x.unklar));
      return karte(f.kombination ? t('{fall} (Kombination)', { fall: f.name }) : f.name, [
        el('div.tabelle-huelle', {}, [el('table.bs-tabelle.an-tabelle', {}, [
          kopf([t('Stab'), t('Grösse'), '', t('Wert'), t('Stelle')]), el('tbody', {}, zeilen)])]),
        stelleOffen ? el('p.bs-einheiten', { text: offen() }) : null,
        lager.length ? el('div.tabelle-huelle', {}, [el('table.bs-tabelle.an-tabelle', {}, [
          kopf([t('Lager'), ...e.lagerkraefte.map((g) => g.zeichen)]), el('tbody', {}, lager)])]) : null,
      ]);
    }),
  ];
}
