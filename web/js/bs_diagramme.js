/**
 * bs_diagramme.js -- die Ergebnisse eines Balkensystems, rechts.
 *
 * Unter «Diagramme» je Zeile der Statik-Analyse ein Diagramm -- ihr Fall,
 * Lastfall oder Kombination, und ihre Grösse (Benutzer, 2026-10-23):
 *
 *   Schnittgrösse  je Stab der Verlauf, quer zum Stab aufgetragen, positive
 *                  Werte zu der Achse des Stabs, die der Katalog nennt: in
 *                  der Ebene zur gestrichelten Faser -- das Moment also auf
 *                  der Zugseite --, im Raum M_y und V_z zu z, M_z und V_y
 *                  zu y. N und T haben keine Seite: sie stehen zu der Achse
 *                  quer zum Stab, die man im Bild länger sieht;
 *   Verschiebung   das System verschoben, überhöht -- das unverformte blass;
 *   Verdrehung     (in der Ebene) je Stab die Verdrehung φ des Querschnitts,
 *                  aufgetragen wie ein Verlauf, im Gegenuhrzeigersinn positiv;
 *   Lagerkräfte    je Lager die Kräfte und Momente auf das Tragwerk.
 *
 * Angeschrieben sind die Werte an den Enden und je Stab die grössten, an
 * ihrer Stelle ein Punkt, im Feld dazu die Stelle x -- bei der Verschiebung
 * die grössten Durchbiegungen. Deckte eine Zahl eine
 * frühere, rückt sie weiter (`freistellen`). Die Extremwerte rechnet der
 * Kern genau; sie stehen in seiner Übersicht, nicht in den Proben. Welche
 * Grössen es gibt, wie sie heissen und welche Einheit sie haben, sagt der
 * Katalog der Art (`ergebnisse`) -- eben und im Raum zeichnet derselbe Code.
 *
 * IM RAUM:
 * Ein System im Raum sieht man parallel projiziert wie im Zeichenfenster
 * (cad_raum.js); über jedem Diagramm wählt ein Schalter die Ansicht: schräg
 * von oben, Grundriss x-y, Ansicht x-z, Ansicht y-z. Ein Verlauf liegt in
 * der Ebene aus dem Stab und seiner Achse und erscheint verkürzt wie sie --
 * sieht man die Achse von vorne, sieht man den Verlauf von der Seite. Die
 * Ansicht ist Darstellung: sie gilt, bis das Projekt neu geladen wird, und
 * wird nicht abgelegt.
 *
 * Fahren mit der Maus -- auf dem Handy: Tippen -- über einen Knoten zeigt
 * seine Verschiebung und Drehung, oder «Verdrehung nicht bestimmbar, da keine
 * Steifigkeit»; über einem Stab den Wert an dieser Stelle.
 *
 * Unter «Zusammenfassung» je System eine Tabelle: je Fall die grössten und
 * kleinsten Schnittgrössen und die massgebenden Durchbiegungen über alle
 * Stäbe und die Lagerkräfte -- aus der Rechnung, die mit jeder Eingabe läuft.
 *
 * Die Beschriftung (`anschreiben`) und das Fahren mit der Maus
 * (`zeigerEinrichten`) stehen in achsen.js: das Bild längs eines Schnitts
 * durch eine Decke (dk_schnitt.js) zeigt seine Grösse wie an einem Balken,
 * und die Bilder der Konsole zeigen beim Darüberfahren ihre Punkte.
 *
 * Den Rahmen -- vom System ins Bild, die Richtung der Ordinaten, die leere
 * Fläche -- nimmt auch das Balkensystem analytisch (an_diagramme.js).
 *
 * Die Verläufe kommen mit der Zeichnung in einem Fall (Anfrage `zeichnung`),
 * erst wenn jemand sie sehen will (fallantwort.js) -- wie die Diagramme der
 * Querschnittsanalyse. Gerechnet wird hier nichts: die Werte kommen fertig
 * aus dem Kern, mit den Extremstellen, den Grenzwerten über alle Stäbe und
 * der grössten Verschiebung; zwischen seinen dichten Proben wird für die
 * Anzeige beim Darüberfahren nur gerade verbunden.
 */

import {
  anschreiben, fest, freistellen, verlaufsfarbe, verlaufskurve, zeigerEinrichten,
} from './achsen.js';
import { api } from './api.js';
import { karte, meldungshinweise, wahlSchalter } from './bausteine.js';
import { imBild, kraft, linie as strecke, moment } from './bs_symbole.js';
import { systemart, systemkatalog } from './bs_teile.js';
import {
  einpassung, inBildebene, nachBild, text, umrissVon,
} from './cad_ansicht.js';
import { abstand, aufStrecke, skalar } from './cad_modell.js';
import { ANSICHTEN, achsenkreuz, basisAus } from './cad_raum.js';
import { el, leerzustand, svgEl, wegDurch } from './dom.js';
import { antwortZu } from './fallantwort.js';
import { fallname, ohneFall } from './lastfaelle.js';
import { t } from './sprache.js';
import { aendern, eintragVon, stellung, zustand } from './zustand.js';

export const BREITE = 640;
/** Wie weit die grösste Ordinate vom Stab absteht, in Bildpunkten. */
export const AUSSCHLAG = 44;
/**
 * Platz rund um das System, in Bildpunkten: für die grösste Ordinate und
 * dahinter ihren Wert mit Stelle -- bis 2026-10-24 waren es 58, und der Wert
 * an einer äusseren Stütze war halb abgeschnitten.
 */
const RAND = AUSSCHLAG + 46;

/** «M = 12.5 kNm» -- ein Wert mit Zeichen und Einheit einer Grösse des Katalogs. */
const wertText = (g, wert) => `${g.zeichen} = ${fest(wert, g.stellen)} ${g.einheit}`;

// ===========================================================================
// Rahmen: vom System ins Bild
// ===========================================================================

/** Ein Punkt eines Stabs an der Stelle x, in der Zeichnung. */
export const amStab = (s, x) => s.anfang.map((w, i) => w + x * s.achsen.x[i]);

/**
 * Massstab und Lage im Bild, ringsum Platz für die Ordinaten: eine Ansicht
 * wie die des Zeichenfensters (cad_ansicht.js) -- in der Ebene x nach rechts
 * und z nach oben, im Raum aus der Richtung `basis` (cad_raum.js). Dazu die
 * Achsen des Systems und seine Grösse, nach der die Verschiebung überhöht
 * wird -- in jeder Ansicht dieselbe.
 */
export function bildrahmen(staebe, basis, achsen) {
  const ecken = Object.values(staebe).flatMap((s) => [s.anfang, amStab(s, s.L)]);
  const umriss = umrissVon(ecken.map((p) => inBildebene({ basis }, p)));
  // Das System höchstens 380 Bildpunkte hoch, das Bild so hoch wie nötig.
  const { massstab, ursprung, hoehe } = einpassung(umriss, BREITE, 380 + 2 * RAND, { rand: RAND, nachInhalt: true });
  const v = { basis, massstab, ursprung, breite: BREITE, hoehe };
  const [klein, gross] = umrissVon(ecken);
  const groesse = Math.max(1e-9, ...gross.map((g, i) => g - klein[i]));
  return { v, achsen, hoehe, groesse, bild: (p) => nachBild(v, p) };
}

/**
 * Wohin die Ordinaten eines Stabs im Bild zeigen: zu seiner Achse `achse`,
 * verkürzt wie sie (`d`, je Bildpunkt Ausschlag) -- ohne Achse (N, T) zu
 * der quer zum Stab, die man länger sieht; in der Ebene gibt es nur z.
 * `seite` ist die Richtung, in der die Zahlen stehen: die der Achse, oder,
 * sieht man sie fast von vorne, quer zum Stab im Bild.
 */
export function auftrag(r, s, achse) {
  const quer = Object.fromEntries(['y', 'z'].filter((x) => s.achsen[x]).map((x) => [x, imBild(r.v, s.achsen[x])]));
  const a = quer[achse || (quer.y?.f > quer.z.f ? 'y' : 'z')];
  const d = [a.r[0] * a.f, a.r[1] * a.f];
  if (a.f > 0.2) return { d, seite: a.r };
  const laengs = imBild(r.v, s.achsen.x).r;
  const n = [-laengs[1], laengs[0]];
  return { d, seite: skalar(n, a.r) < 0 ? [-n[0], -n[1]] : n };
}

function linie(r, p, q, klasse) {
  return strecke(r.bild(p), r.bild(q), klasse);
}

/** Ein leeres Bild mit dem System -- im Raum unten links die Achsen, wie man sie sieht. */
export function bildflaeche(r, staebe) {
  const svg = svgEl('svg', { viewBox: `0 0 ${BREITE} ${r.hoehe}`, class: 'bs-diagramm' });
  const g = svgEl('g');
  for (const s of Object.values(staebe)) g.append(linie(r, amStab(s, 0), amStab(s, s.L), 'bs-d-system'));
  svg.append(g);
  if (r.v.basis) svg.append(achsenkreuz(r.v, r.achsen));
  return svg;
}

// ===========================================================================
// Die Bilder
// ===========================================================================

/** Ob zwei Stellen eines Stabs dieselbe sind -- auf ein Tausendstel seiner Länge. */
const gleicheStelle = (s, a, b) => Math.abs(a - b) <= 1e-3 * s.L;

/**
 * Ein Verlauf: je Stab die Fläche zwischen Stab und Ordinate. Angeschrieben
 * die Werte an den Enden und der grösste und der kleinste -- `extreme` vom
 * Kern, je Stab und Grösse `{kleinst: [x, v], groesst: [x, v], massgebend:
 * [x, v]}`. `g`: die Grösse aus dem Katalog mit ihrem Feld, ihrer Achse und
 * ihrer Farbe.
 */
function verlaufsbild(r, daten, g, extreme) {
  const svg = bildflaeche(r, daten.staebe);
  const alle = Object.values(daten.staebe).flatMap((s) => s.proben.map((p) => Math.abs(p[g.feld])));
  const groesste = Math.max(0, ...alle);
  const k = groesste > 1e-9 ? AUSSCHLAG / groesste : 0;
  for (const [name, s] of Object.entries(daten.staebe)) {
    const { d, seite: n } = auftrag(r, s, g.achse);
    const ordinate = (x, v) => {
      const [bx, by] = r.bild(amStab(s, x));
      return [bx + d[0] * k * v, by + d[1] * k * v];
    };
    svg.append(...verlaufskurve(s.proben.map((p) => [p.x, p[g.feld]]), ordinate, g.klasse));
    const e = extreme[name]?.[g.feld];
    const spitzen = e ? [e.groesst, e.kleinst] : [];
    const zaehlt = (v) => Math.abs(v) >= groesste * 0.01;
    const seite = (v) => (v >= 0 ? n : [-n[0], -n[1]]);
    const enden = [[0, s.proben[0][g.feld]], [s.L, s.proben[s.proben.length - 1][g.feld]]];
    for (const [x, v] of enden) {
      if (!zaehlt(v)) continue;
      const istSpitze = spitzen.some(([xs, vs]) => gleicheStelle(s, xs, x) && vs === v);
      anschreiben(svg, ordinate(x, v), seite(v), fest(v, g.stellen), { punkt: istSpitze, klasse: g.klasse });
    }
    // Ein Extremwert im Feld bekommt seinen Punkt und seine Stelle; einer
    // an einem Ende steht schon dort.
    const gezeigt = [];
    for (const [x, v] of spitzen) {
      if (!zaehlt(v) || enden.some(([xe]) => gleicheStelle(s, xe, x))) continue;
      if (gezeigt.some((xg) => gleicheStelle(s, xg, x))) continue;
      gezeigt.push(x);
      anschreiben(svg, ordinate(x, v), seite(v), fest(v, g.stellen), { punkt: true, stelle: x, klasse: g.klasse });
    }
  }
  return svg;
}

/**
 * Die Verschiebung: das System verschoben, überhöht -- das unverformte blass
 * darunter. Je Stab angeschrieben die massgebenden Durchbiegungen gegenüber
 * den Auflagern, mit Punkt und Stelle -- `extreme` vom Kern, wie beim Verlauf; in
 * der Ebene w, im Raum f_y und f_z, die nicht verschwinden. Die grösste
 * Verschiebung, auf die überhöht wird, kommt auch vom Kern.
 */
function verformungsbild(r, daten, extreme, e) {
  const svg = bildflaeche(r, daten.staebe);
  const groesste = daten.groesste_verschiebung;
  // Überhöht, bis die grösste Verschiebung ein Zwölftel des Systems ist.
  const faktor = groesste > 1e-12 ? (r.groesse / 12) / (groesste / 1000) : 0;
  const verschoben = (lage, u) => r.bild(lage.map((w, i) => w + (faktor * u[i]) / 1000));
  const durchbiegungen = Object.entries(daten.staebe).flatMap(([name, s]) => e.durchbiegungen
    .map(({ feld, achse }) => {
      const w = extreme[name]?.[feld];
      if (!w) return null;
      const [x, v] = w.massgebend;
      return { s, x, v, g: e.groessen[feld], achse };
    })).filter(Boolean);
  const groessteW = Math.max(0, ...durchbiegungen.map((d) => Math.abs(d.v)));
  // Der Massstab unten rechts steht zuerst fest -- die Zahlen weichen ihm
  // aus --, gezeichnet wird er zuletzt, über allem.
  const massstab = text(BREITE - 8, r.hoehe - 8,
    faktor ? t('grösste Verschiebung {u} mm · überhöht {faktor}-fach', { u: fest(groesste, 2), faktor: Math.round(faktor) })
      : t('keine Verschiebung'),
    'bs-d-text bs-d-zusatz', 'end');
  freistellen(svg, [massstab]);
  for (const s of Object.values(daten.staebe)) {
    const d = wegDurch(s.proben.map((p) => verschoben(amStab(s, p.x), p.u)));
    svg.append(svgEl('path', { d, class: 'bs-d-verformt' }));
  }
  // Nur, was zählt: ein Stab, der sich bloss mitbewegt, biegt sich kaum.
  for (const { s, x, v, g, achse } of durchbiegungen) {
    if (Math.abs(v) < Math.max(1e-3, groessteW * 0.05)) continue;
    // Ein positiver Wert biegt zur Achse -- die Zahl steht aussen davor.
    const { seite: n } = auftrag(r, s, achse);
    anschreiben(svg, verschoben(amStab(s, x), verschiebungBei(s, x)), v >= 0 ? n : [-n[0], -n[1]],
      wertText(g, v), { punkt: true, stelle: x, klasse: 'bs-d-w' });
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
 * Die Lagerkräfte: je Lager seine Kräfte und Momente auf das Tragwerk, wie
 * der Katalog sie nennt -- eine Kraft als Pfeil in ihrer Achse, ein Moment
 * um seine; was man von vorne sieht, als Kreis oder Bogen (bs_symbole.js).
 */
function lagerbild(r, daten, lagerkraefte, e) {
  const svg = bildflaeche(r, daten.staebe);
  const richtung = (achse) => e.achsen.map((a) => (a === achse ? 1 : 0));
  for (const l of lagerkraefte) {
    const w = l.knoten && daten.knoten[l.knoten];
    if (!w) continue;
    const p = r.bild(w.lage);
    for (const g of e.lagerkraefte) {
      const wert = l[g.zeichen];
      if (Math.abs(wert) <= 1e-6) continue;
      const achse = g.achse && richtung(g.achse);
      const zeichen = g.moment
        ? moment(r.v, p, achse, wert, `${fest(wert, g.stellen)} ${g.einheit}`, 'bs-last bs-reaktion')
        : kraft(p, imBild(r.v, achse), wert, 34, `${fest(Math.abs(wert), g.stellen)} ${g.einheit}`,
          'bs-last bs-reaktion');
      svg.append(zeichen);
      freistellen(svg, [zeichen.querySelector('text')]);
    }
  }
  return svg;
}

// ===========================================================================
// Fahren mit der Maus
// ===========================================================================

/** Ein Wert an der Stelle x eines Stabs -- zwischen zwei Proben gerade verbunden; `wert(probe)` liest ihn. */
export function zwischen(proben, x, wert) {
  for (let i = 1; i < proben.length; i += 1) {
    const [a, b] = [proben[i - 1], proben[i]];
    if (x >= a.x && x <= b.x) {
      const anteil = b.x > a.x ? (x - a.x) / (b.x - a.x) : 0;
      return wert(a) + (wert(b) - wert(a)) * anteil;
    }
  }
  return wert(proben[proben.length - 1]);
}

/** Die Verschiebung an der Stelle x eines Stabs, in mm je Achse des Systems. */
const verschiebungBei = (s, x) => s.proben[0].u.map((_, i) => zwischen(s.proben, x, (p) => p.u[i]));

/** «u_x = 1.20 mm   u_z = −3.40 mm» */
const verschiebungText = (e, u) => e.achsen.map((a, i) => `u_${a} = ${fest(u[i], 2)} mm`).join('   ');

/**
 * Was unter dem Zeiger liegt: ein Knoten -- seine Verschiebung und Drehung
 * --, sonst die nächste Stelle eines Stabs und ihr Wert. `zeilen(stab, x)`
 * sagt, was an einer Stelle steht.
 */
function finden(r, daten, e, punkt, zeilen) {
  for (const [k, w] of Object.entries(daten.knoten)) {
    const [x, y] = r.bild(w.lage);
    if (abstand(punkt, [x, y]) <= 10) {
      const drehung = w.unbestimmt ? daten.unbestimmt_text
        : e.drehungen.map((z, i) => `${z} = ${fest(w.phi[i], 3)} mrad`).join('   ');
      return { ort: [x, y], text: [t('Knoten {knoten}', { knoten: k }), verschiebungText(e, w.u), drehung] };
    }
  }
  let beste = null;
  for (const [name, s] of Object.entries(daten.staebe)) {
    const { q, t: anteil } = aufStrecke(punkt, r.bild(amStab(s, 0)), r.bild(amStab(s, s.L)));
    const d = abstand(punkt, q);
    if (d <= AUSSCHLAG + 6 && (!beste || d < beste.d)) beste = { d, name, s, x: anteil * s.L, q };
  }
  if (!beste) return null;
  return { ort: beste.q, text: [t('{stab} bei x = {x} m', { stab: beste.name, x: fest(beste.x, 2) }), ...zeilen(beste.s, beste.x)] };
}

// ===========================================================================
// Blätter
// ===========================================================================

/** Je Diagramm im Raum seine Ansicht -- am Eintrag der Zeile, nicht im Projekt. */
const ansichten = new WeakMap();

/** Der Schalter über einem Diagramm im Raum: aus welcher Richtung es das System zeigt. */
function ansichtsschalter(zeile, gewaehlt) {
  return wahlSchalter({
    werte: ANSICHTEN.map((x) => ({ wert: x.name, beschriftung: x.text, titel: x.titel })),
    gewaehlt, titel: t('Aus welcher Richtung das Diagramm das System zeigt'),
    setzen: (name) => { ansichten.set(zeile, name); aendern(); },
    klasse: '.bs-d-ansicht',
  });
}

/**
 * Ein Diagramm der Statik-Analyse als Karte: der Fall der Zeile, die Grösse
 * der Zeile. Über dem Diagramm sein Titel und der Fall, im Raum dazu die
 * Wahl der Ansicht.
 */
function diagrammKarte(kennung, system, zeile) {
  const art = systemart(kennung);
  const e = systemkatalog(art, 'ergebnisse');
  const groesse = stellung(systemkatalog(art, 'diagrammgroessen'), zeile.groesse);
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
  const raum = e.achsen.length === 3;
  const ansicht = ANSICHTEN.find((x) => x.name === ansichten.get(zeile)) || ANSICHTEN[0];
  const r = bildrahmen(daten.staebe, raum ? basisAus(ansicht) : null, e.achsen);
  const uebersicht = antwort.zeichnung.uebersicht.faelle.find((f) => f.name === daten.fall);
  const extreme = uebersicht?.staebe || {};
  let svg;
  const durchbiegungBei = (s, x) => e.durchbiegungen
    .map(({ feld }) => wertText(e.groessen[feld], zwischen(s.proben, x, (p) => p[feld]))).join('   ');
  let zeilen = (s, x) => [verschiebungText(e, verschiebungBei(s, x)), t('{durchbiegung} gegenüber den Auflagern', { durchbiegung: durchbiegungBei(s, x) })];
  const unten = [];
  if (zeile.groesse === 'verschiebung') {
    svg = verformungsbild(r, daten, extreme, e);
  } else if (zeile.groesse === 'lagerkraefte') {
    const lager = uebersicht?.lagerkraefte || [];
    svg = lagerbild(r, daten, lager, e);
    // Was keinen Knoten hat -- eine Stelle auf einem Stab, die Summe von
    // Linienlager oder Bettung --, steht unter dem Bild. Ohne sie ginge das
    // Gleichgewicht am Bildschirm nicht auf.
    unten.push(...lager.filter((l) => !l.knoten).map((l) => el('p.bs-einheiten', {
      text: t('{wo}: {grund}', {
        wo: l.wo, grund: e.lagerkraefte.map((g) => wertText(g, l[g.zeichen])).join(' · '),
      }),
    })));
    if (lager.some((l) => l.summe)) unten.push(el('p.bs-einheiten', { text: antwort.uebersicht.summen_text }));
  } else {
    const g = {
      ...e.groessen[groesse.feld], feld: groesse.feld, achse: groesse.achse,
      // Die Farbe nach der Familie: N; V, V_y, V_z; M, M_y, M_z; T; φ.
      klasse: verlaufsfarbe(groesse.feld.split('_')[0]),
    };
    svg = verlaufsbild(r, daten, g, extreme);
    zeilen = (s, x) => [wertText(g, zwischen(s.proben, x, (p) => p[g.feld]))];
  }
  const huelle = el('div.bs-diagramm-huelle', {}, [svg]);
  zeigerEinrichten(huelle, svg, (punkt) => finden(r, daten, e, punkt, zeilen));
  return karte(`${titel} – ${daten.fall}`, [huelle, ...unten], {
    bild: svg, klasse: eintrag.daten ? '' : 'ist-veraltet',
    zusatz: raum ? ansichtsschalter(zeile, ansicht.name) : null,
  });
}

/**
 * Die Diagramme eines Systems -- je Zeile der Statik-Analyse eine Karte. Das
 * Panel darum baut bericht.js.
 */
export function systemKarten(kennung) {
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

/** Ein Grenzwert über alle Stäbe vom Kern, `{stab, x, wert}` -- mit Stab und Stelle. */
function wertzelle(w, stellen) {
  return el('td.bs-zahl', { title: t('{stab} bei x = {x} m', { stab: w.stab, x: fest(w.x, 2) }) }, [
    fest(w.wert, stellen), el('span.bs-wo', { text: ` ${w.stab}` })]);
}

/** «N_min», «M_y,max» -- ein Grenzwert im Kopf der Tabelle. */
const grenzname = (zeichen, wo) => (zeichen.includes('_') ? `${zeichen},${wo}` : `${zeichen}_${wo}`);

/**
 * Welche Einheiten die Tabelle hat, je Einheit ihre Grössen: «N, V in kN ·
 * M in kNm · w in mm gegenüber den Auflagern · …».
 */
function einheitenText(e) {
  const gruppen = new Map();
  for (const feld of e.schnittgroessen) {
    const g = e.groessen[feld];
    gruppen.set(g.einheit, [...(gruppen.get(g.einheit) || []), g.zeichen]);
  }
  const biegung = e.durchbiegungen.map(({ feld }) => e.groessen[feld]);
  return [
    ...[...gruppen].map(([einheit, zeichen]) => t('{groessen} in {einheit}', { groessen: zeichen.join(', '), einheit })),
    t('{groessen} in {einheit} gegenüber den Auflagern', {
      groessen: biegung.map((g) => g.zeichen).join(', '), einheit: biegung[0].einheit,
    }),
    t('der Stab mit dem Wert steht klein daneben'),
  ].join(' · ');
}

/**
 * Die Zusammenfassung eines Systems als Karten: Meldungen, je Fall die
 * Grenzwerte, die Lagerkräfte. Das Panel darum baut bericht.js.
 */
export function systemZusammenfassung(kennung) {
  const u = zustand.loesung?.zeichendaten?.[kennung]?.uebersicht;
  if (!u?.gerechnet) return [karte(null, [leerzustand(t('Noch nicht gerechnet.'))])];
  const meldungen = meldungshinweise(u.meldungen);
  // Ein System, das nicht rechnet, hat keine Fälle -- auch mit Lastfällen:
  // dann sagen es seine Meldungen, nicht «Kein Lastfall.».
  if (!u.gueltig) return [karte(null, meldungen)];
  if (!u.faelle.length) return [karte(null, [...meldungen, leerzustand(t('Kein Lastfall.'))])];
  const e = systemkatalog(systemart(kennung), 'ergebnisse');
  const schnitt = e.schnittgroessen.map((feld) => ({ feld, ...e.groessen[feld] }));
  const biegung = e.durchbiegungen.map(({ feld }) => ({ feld, ...e.groessen[feld] }));
  const kopf = [t('Fall'), ...schnitt.flatMap((g) => [grenzname(g.zeichen, 'min'), grenzname(g.zeichen, 'max')]),
    ...biegung.map((g) => grenzname(g.zeichen, 'max'))].map((kopftext) => el('th', { text: kopftext }));
  const zeilen = u.faelle.map((f) => el('tr', {}, [
    el('td', { text: f.kombination ? t('{fall} (Kombination)', { fall: f.name }) : f.name }),
    ...schnitt.flatMap((g) => [wertzelle(f.grenzen[g.feld].kleinst, g.stellen),
      wertzelle(f.grenzen[g.feld].groesst, g.stellen)]),
    ...biegung.map((g) => wertzelle(f.grenzen[g.feld].massgebend, g.stellen)),
  ]));
  // Alle Zeilen, wie in der Herleitung -- auch die Summen von Linienlager
  // und Bettung. Mit den Knoten allein gingen die Kräfte nicht auf.
  const lagerzeilen = u.faelle.flatMap((f) => f.lagerkraefte.map((l) => el('tr', {}, [
    el('td', { text: f.name }), el('td', { text: l.wo }),
    ...e.lagerkraefte.map((g) => el('td.bs-zahl', { text: fest(l[g.zeichen], g.stellen) })),
  ])));
  // Je Fall und Feld die grösste Durchbiegung -- der Kern sagt, von wo bis wo.
  const f = biegung.length > 1 ? 'f' : biegung[0].zeichen;
  const feldzeilen = u.faelle.flatMap((fall) => fall.felder.map((w) => el('tr', {}, [
    el('td', { text: fall.name }),
    el('td', { text: w.kragarm ? t('{feld} (Kragarm)', { feld: w.feld }) : w.feld }),
    ...(biegung.length > 1 ? [el('td', { text: e.groessen[w.groesse].zeichen })] : []),
    el('td.bs-zahl', { text: w.L ? fest(w.L, 2) : '–' }), el('td', { text: w.stab }),
    el('td.bs-zahl', { text: fest(w.x, 2) }), el('td.bs-zahl', { text: fest(w.wert, 2) }),
    el('td.bs-zahl', { text: w.verhaeltnis ? fest(w.verhaeltnis, 0) : '–' }),
  ])));
  const summen = u.faelle.some((f) => f.lagerkraefte.some((l) => l.summe));
  return [
    karte(t('Grenzwerte je Fall'), [
      ...meldungen,
      el('p.bs-einheiten', { text: einheitenText(e) }),
      el('div.tabelle-huelle', {}, [
        el('table.bs-tabelle', {}, [el('thead', {}, [el('tr', {}, kopf)]), el('tbody', {}, zeilen)]),
      ]),
    ]),
    feldzeilen.length ? karte(t('Durchbiegung gegenüber den Auflagern'), [
      el('div.tabelle-huelle', {}, [el('table.bs-tabelle', {}, [
        el('thead', {}, [el('tr', {}, [t('Fall'), t('Feld', {}, 'balken'), ...(biegung.length > 1 ? [t('Grösse')] : []),
          'L [m]', t('Stab'), 'x [m]', `${f} [${biegung[0].einheit}]`, `L/|${f}|`].map((kopftext) => el('th', { text: kopftext })))]),
        el('tbody', {}, feldzeilen),
      ])]),
      el('p.bs-einheiten', { text: t('kurzzeitig und ungerissen, mit dem eingesetzten E; beim Kragarm ist L die doppelte Länge') }),
    ]) : null,
    lagerzeilen.length ? karte(t('Lagerkräfte auf das Tragwerk'), [
      el('div.tabelle-huelle', {}, [el('table.bs-tabelle', {}, [
        el('thead', {}, [el('tr', {}, [t('Fall'), t('Lager'), ...e.lagerkraefte.map((g) => `${g.zeichen} [${g.einheit}]`)]
          .map((kopftext) => el('th', { text: kopftext })))]),
        el('tbody', {}, lagerzeilen),
      ])]),
      summen ? el('p.bs-einheiten', { text: u.summen_text }) : null,
    ]) : null,
  ];
}
