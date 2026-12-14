/**
 * dk_ergebnis.js -- die Ergebnisbilder einer Decke, rechts.
 *
 * Unter «Diagramme» je Zeile der Ergebnisse ein Bild: ihr Fall, Lastfall
 * oder Kombination, und ihre Grösse --
 *
 *   m_x, m_y, m_xy   die Momente je Meter in den Achsen x und y, auch wo
 *                    ein Streifen schief trägt (Benutzer, 2026-11-13);
 *   v_x, v_y, v_0    die Querkräfte je Meter und die Hauptquerkraft;
 *   w                nur in der FEM: die Durchbiegung;
 *   m_xu … m′_yu     die erforderlichen Biegewiderstände unten und oben,
 *                    in x und y -- null, wo keiner nötig ist;
 *   Lager            je Linienlager der Verlauf seiner Kraft über die
 *                    Länge; darunter je Lager die Summe, eingespannt auch
 *                    sein Moment, mit dem Vorzeichen der Platte.
 *
 * Die Schnittkräfte liegen in Farbe über dem Grundriss: positiv rot,
 * negativ blau, weiss bei null -- je kräftiger, desto näher am grössten
 * Betrag. In jeder Zelle verläuft die Farbe: durch den Wert in ihrer Mitte,
 * mit dem Gefälle, das der Kern aus den Werten an ihren Ecken ausgleicht
 * (Benutzer, 2026-11-16) -- längs eines Streifens so glatt wie sein Verlauf.
 * In der Streifenmethode springt das Bild quer an den Grenzen der Streifen:
 * jeder trägt seinen eigenen Teil der Last. In der FEM ist jede Zelle ein
 * Dreieck des Netzes. Angeschrieben sind der grösste und der kleinste Wert,
 * mit Punkt an ihrer Stelle; über einer Zelle steht der Wert in ihrer
 * Mitte.
 *
 * Wählt eine Zeile einen Schnitt, zeigt ihr Bild die Grösse längs ihm wie
 * an einem Balken, mit den Lagern, die er kreuzt (dk_schnitt.js). Wählt sie
 * einen Träger, zeigt sie sein M oder V über seine ganze Breite, auf den
 * Lagern, auf denen er liegt (Benutzer, 2026-11-16) -- im selben Bild. Die
 * Lagerkräfte zeigen immer die ganze Decke.
 *
 * Im Bild der Lager stehen nur ihre Namen, die Zahlen in der Tabelle
 * darunter: neben den Lagern deckten sie einander, wo zwei Lager nahe
 * beisammen liegen, und am Rand liefen sie aus dem Bild.
 *
 * Die Bilder kommen mit der Zeichnung in einem Fall (Anfrage `zeichnung`), erst wenn
 * jemand sie sehen will (fallantwort.js). Gerechnet wird hier nichts: Werte,
 * Extremstellen und Lagerkräfte kommen fertig aus dem Kern
 * (opencivil/web/deckendaten.py); hier stehen nur Lagen fürs Auge -- auf
 * welcher Seite eines Lagers sein Verlauf steht, wo eine Zahl.
 */

import { api } from './api.js';
import { karte, tabelle } from './bausteine.js';
import { nachBild, pfad, zahlText } from './cad_ansicht.js';
import { mitTitel } from './cad_app.js';
import {
  abstand, einheit, entlang, innen, minus,
} from './cad_modell.js';
import { grundrissBild } from './dk_grundriss.js';
import { schnittbild } from './dk_schnitt.js';
import { el, leerzustand, svgEl, wegDurch } from './dom.js';
import { antwortZu } from './fallantwort.js';
import { fallname, ohneFall } from './lastfaelle.js';
import { t } from './sprache.js';
import { katalog, stellung, stellungWort, zustand } from './zustand.js';

/** Stellen der angeschriebenen Werte. */
const STELLEN = 1;
/** So weit steht der grösste Verlauf eines Linienlagers von ihm ab, in Bildpunkten. */
const AUSSCHLAG = 28;
/** Platz um die Decke, in Bildpunkten: für Zahlen am Rand -- beim Bild der Lager für die Verläufe und Namen. */
const RAND = { feld: 34, lager: AUSSCHLAG + 34 };

function text([x, y], inhalt, klasse, anker = 'start') {
  const marke = svgEl('text', { x: x.toFixed(1), y: y.toFixed(1), class: klasse, 'text-anchor': anker });
  marke.textContent = inhalt;
  return marke;
}

/** Steht ein Wert als «0» da, wird er nicht angeschrieben. */
const nennbar = (wert) => zahlText(Math.abs(wert), STELLEN) !== '0';

// ===========================================================================
// Schnittkräfte
// ===========================================================================

/**
 * Die Farbskala eines Bilds: symmetrisch um null, so weit wie der grösste
 * Betrag -- nur positiv von weiss nach rot, nur negativ von blau nach weiss.
 * Die Extremwerte zählen mit: über einer Stütze liegen sie zwischen den
 * Schwerpunkten der Zellen.
 */
function skala(werte, extrem) {
  const alle = [...werte, ...(extrem ? [extrem.groesst.wert, extrem.kleinst.wert] : [])];
  const hoch = Math.max(0, ...alle);
  const tief = Math.min(0, ...alle);
  return { hoch, tief, weit: Math.max(hoch, -tief) };
}

/** Die Farbe eines Werts in der Skala. */
function farbe(wert, { weit }) {
  const stark = weit > 0 ? Math.max(-1, Math.min(1, wert / weit)) : 0;
  const ton = stark < 0 ? '--feld-minus' : '--feld-plus';
  return `color-mix(in srgb, var(${ton}) ${(100 * Math.abs(stark)).toFixed(1)}%, var(--feld-null))`;
}

/** Damit jedes Bild seinen Verläufen eigene Namen gibt: sie gelten im ganzen Dokument. */
let bilder = 0;

/**
 * Die Füllung einer Zelle: ändert sich ihr Wert über sie, ein Verlauf längs
 * ihres Gefälles, von der Ecke mit dem kleinsten bis zu der mit dem grössten
 * Wert -- mit einem Halt, wo er null oder die Skala voll wird: dort knickt
 * die Farbe. Sonst ihre Farbe.
 */
function fuellung(v, verlaeufe, name, ecken, mitte, wert, [gx, gy], s) {
  const g2 = gx * gx + gy * gy;
  // Wie weit jede Ecke längs des Gefälles liegt -- in Einheiten des Gefälles.
  const lagen = ecken.map(([x, y]) => (gx * (x - mitte[0]) + gy * (y - mitte[1])) / (g2 || 1));
  const von = Math.min(...lagen);
  const bis = Math.max(...lagen);
  const wa = wert + von * g2;
  const wb = wert + bis * g2;
  if (!(Math.abs(wb - wa) > 1e-9 * (s.weit || 1))) return farbe(wert, s);
  const halte = [[0, wa], ...[-s.weit, 0, s.weit].filter((k) => (k - wa) * (k - wb) < 0)
    .map((k) => [(k - wa) / (wb - wa), k]).sort((a, b) => a[0] - b[0]), [1, wb]];
  const [x1, y1] = nachBild(v, [mitte[0] + von * gx, mitte[1] + von * gy]);
  const [x2, y2] = nachBild(v, [mitte[0] + bis * gx, mitte[1] + bis * gy]);
  const verlauf = svgEl('linearGradient', {
    id: name, gradientUnits: 'userSpaceOnUse',
    x1: x1.toFixed(1), y1: y1.toFixed(1), x2: x2.toFixed(1), y2: y2.toFixed(1),
  });
  for (const [anteil, w] of halte) {
    verlauf.append(svgEl('stop', { offset: anteil.toFixed(4), style: `stop-color: ${farbe(w, s)}` }));
  }
  verlaeufe.append(verlauf);
  return `url(#${name})`;
}

/** Die Zellen in ihrer Farbe, jede mit ihrem Verlauf -- über jeder der Wert in ihrer Mitte. */
function zellen(v, ergebnis, groesse, s, zeichen, einheit) {
  const g = svgEl('g', { class: 'dk-zellen' });
  const verlaeufe = svgEl('defs');
  const bild = ++bilder;
  ergebnis.zellen.forEach((ecken, i) => {
    const wert = ergebnis.werte[groesse][i];
    const f = fuellung(v, verlaeufe, `dk-verlauf-${bild}-${i}`, ecken, ergebnis.mitten[i], wert,
      ergebnis.gefaelle[groesse][i], s);
    g.append(mitTitel(svgEl('path', { d: pfad(v, ecken), class: 'dk-zelle', style: `fill: ${f}; stroke: ${f}` }),
      [t('{zeichen} = {wert} {einheit} in der Mitte der Zelle', { zeichen, wert: zahlText(wert, STELLEN), einheit })]));
  });
  g.prepend(verlaeufe);
  return g;
}

/** Der grösste und der kleinste Wert, je mit Punkt -- was als «0» dastünde, nicht. */
function extremwerte(v, ergebnis, groesse, einheit) {
  const e = ergebnis.extreme[groesse];
  if (!e) return [];
  const heraus = [];
  for (const [art, klasse] of [['groesst', 'ist-plus'], ['kleinst', 'ist-minus']]) {
    const { wert, ort } = e[art];
    if (!nennbar(wert) || (klasse === 'ist-plus' ? wert < 0 : wert > 0)) continue;
    const [x, y] = nachBild(v, ort);
    const links = x > v.breite - 90;
    heraus.push(
      svgEl('circle', { cx: x.toFixed(1), cy: y.toFixed(1), r: 3.5, class: `dk-extrem ${klasse}` }),
      text([x + (links ? -7 : 7), y - 7], `${zahlText(wert, STELLEN)} ${einheit}`, 'dk-extremtext',
        links ? 'end' : 'start'),
    );
  }
  return heraus;
}

/** Unter dem Bild, was die Farben heissen: von der kleinsten bis zur grössten Zahl der Skala. */
function farblegende(s, einheit) {
  const von = s.hoch > 0 && s.tief >= 0 ? 0 : -s.weit;
  const bis = s.tief < 0 && s.hoch <= 0 ? 0 : s.weit;
  const farben = [von < 0 ? 'var(--feld-minus)' : null, 'var(--feld-null)', bis > 0 ? 'var(--feld-plus)' : null]
    .filter(Boolean);
  return el('div.dk-farblegende', {}, [
    el('span', { text: zahlText(von, STELLEN) }),
    el('span.dk-farbbalken', { style: { background: `linear-gradient(to right, ${farben.join(', ')})` } }),
    el('span', { text: `${zahlText(bis, STELLEN)} ${einheit}` }),
  ]);
}

/** Wie eine Grösse im Bild heisst: «m_x». */
const zeichenVon = (groesse) => stellungWort(katalog('decke', 'diagrammgroessen'), groesse);

function feldInhalt(decke, daten, ergebnis, groesse) {
  // Eine alte Antwort aus dem anderen Verfahren hat die Grösse vielleicht nicht -- die neue kommt.
  if (!ergebnis.werte[groesse]) return { teile: [leerzustand(t('Bild wird gerechnet …'))] };
  const einheit = ergebnis.einheiten[groesse];
  const zeichen = zeichenVon(groesse);
  const s = skala(ergebnis.werte[groesse], ergebnis.extreme[groesse]);
  const bild = grundrissBild(decke, daten, 'nichts', {
    rand: RAND.feld,
    unter: (v) => zellen(v, ergebnis, groesse, s, zeichen, einheit),
    oben: (v) => extremwerte(v, ergebnis, groesse, einheit),
  });
  return { teile: [el('div.gb-bildhuelle', {}, [bild]), farblegende(s, einheit)], bild };
}

/**
 * Was ein Bild längs zeigt: einen Schnitt oder einen Träger -- je wie er
 * heisst, seine Liste in der Decke und in der Antwort (beide gleich
 * benannt), wie der Titel ihn nennt und was der Hinweis unter dem Bild
 * dazu sagt.
 */
const LAENGS = {
  schnitt: {
    liste: 'schnitte',
    titel: (groesse, name) => t('{groesse} längs {name}', { groesse, name }),
    ohneKnoten: (name) => t('Dem Schnitt {name} fehlt ein Knoten.', { name }),
    daneben: (name) => t('Der Schnitt {name} liegt neben den Platten.', { name }),
    ohneLaenge: (name) => t('Der Schnitt {name} hat keine Länge.', { name }),
    hinweis: (werte) => t('Von {von} nach {bis}, die Stelle s ab {von} · {zeichen} in {einheit}, '
      + 'positive Werte unten.', werte),
  },
  traeger: {
    liste: 'traeger',
    titel: (groesse, name) => t('{groesse} im Träger {name}', { groesse, name }),
    ohneKnoten: (name) => t('Dem Träger {name} fehlt ein Knoten.', { name }),
    daneben: (name) => t('Der Träger {name} liegt neben den Platten.', { name }),
    ohneLaenge: (name) => t('Der Träger {name} hat keine Länge.', { name }),
    hinweis: (werte, u) => t('Von {von} nach {bis}, die Stelle s ab {von} · {zeichen} in {einheit} über seine '
      + 'ganze Breite von {breite} m, positive Werte unten.', { ...werte, breite: zahlText(u.breite, 2) }),
  },
};

/**
 * Wo das Bild einer Zeile längs hinsieht: `{art, eintrag}`, ein Schnitt
 * oder ein Träger der Decke; `eintrag` fehlt, wenn es ihn nicht mehr
 * gibt. `null` über die ganze Platte -- die Lagerkräfte zeigen immer sie.
 */
function laengsOrt(decke, zeile) {
  if (zeile.groesse === 'lager' || !zeile.schnitt) return null;
  for (const art of Object.values(LAENGS)) {
    const eintrag = decke[art.liste].find((x) => x.kennung === zeile.schnitt);
    if (eintrag) return { art, eintrag };
  }
  return { art: null, eintrag: null };
}

/**
 * Das Bild längs eines Schnitts oder in einem Träger, darunter, wie es zu
 * lesen ist. Fehlt er in der Antwort, ist sie von vor ihm -- `frisch`
 * nicht, die neue kommt -- oder ihm fehlt ein Knoten.
 */
function laengsInhalt({ art, eintrag }, ergebnis, groesse, frisch) {
  const { kennung, von, bis } = eintrag;
  const s = (ergebnis[art.liste] || []).find((x) => x.kennung === kennung);
  if (!s) {
    return { teile: [leerzustand(frisch ? art.ohneKnoten(kennung) : t('Bild wird gerechnet …'))] };
  }
  if (!s.stuecke.length) {
    return { teile: [leerzustand(s.L > 0 ? art.daneben(kennung) : art.ohneLaenge(kennung),
      t('Im Fenster seine Enden verschieben.'))] };
  }
  const zeichen = zeichenVon(groesse);
  const einheit = ergebnis.einheiten[groesse];
  const bild = schnittbild(s, groesse, { zeichen, einheit });
  const teile = [
    bild,
    el('p.karte-hinweis', { text: art.hinweis({ von, bis, zeichen, einheit }, eintrag) }),
  ];
  return { teile, bild };
}

// ===========================================================================
// Lager
// ===========================================================================

/**
 * Auf welcher Seite eines Linienlagers sein Verlauf steht -- als Normale in
 * m: links von a → b, ausser dort liegt Platte und rechts nicht.
 */
function seite(decke, a, b) {
  const L = abstand(a, b);
  const [ex, ey] = einheit(minus(b, a));
  const n = [-ey, ex];
  const m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
  const lagen = new Map(decke.knoten.map((k) => [k.kennung, [k.x, k.y]]));
  const platten = decke.platten.map((p) => p.knoten.map((k) => lagen.get(k))).filter((p) => p.every(Boolean));
  const auf = (d) => platten.some((p) => innen(entlang(m, n, d), p));
  return auf(0.05 * L) && !auf(-0.05 * L) ? [-n[0], -n[1]] : n;
}

/** Je Linienlager der Verlauf seiner Kraft und dahinter sein Name. */
function linienlager(v, decke, ergebnis) {
  const groesst = Math.max(0, ...ergebnis.linienlager.flatMap((l) => l.stufen.map((s) => Math.abs(s[2]))));
  const k = groesst > 0 ? AUSSCHLAG / groesst : 0;
  const heraus = [];
  for (const l of ergebnis.linienlager) {
    const L = abstand(l.a, l.b);
    const e = einheit(minus(l.b, l.a));
    const n = seite(decke, l.a, l.b);
    // Im Bild zeigt y nach unten: die Normale dort mit umgekehrtem y.
    const nb = [n[0], -n[1]];
    const am = (u, r) => {
      const [x, y] = nachBild(v, [l.a[0] + u * e[0], l.a[1] + u * e[1]]);
      return [x + r * k * nb[0], y + r * k * nb[1]];
    };
    const punkte = [am(0, 0), ...l.stufen.flatMap(([ua, ub, r]) => [am(ua, r), am(ub, r)]), am(L, 0)];
    const titel = l.stufen.filter((s) => s[1] > s[0]).map(([ua, ub, r, m]) => {
      const werte = { von: zahlText(ua, 2), bis: zahlText(ub, 2), r: zahlText(r, STELLEN), m: zahlText(m, STELLEN) };
      return l.eingespannt ? t('{von} bis {bis} m: r = {r} kN/m, m = {m} kNm/m', werte)
        : t('{von} bis {bis} m: r = {r} kN/m', werte);
    });
    heraus.push(mitTitel(svgEl('path', {
      d: `${wegDurch(punkte)} Z`,
      class: 'dk-lagerverlauf',
    }), [t('Linienlager {name}', { name: l.name }), ...titel]));
    // Hinter dem Verlauf, in der Mitte des Lagers: so weit draussen, wie er höchstens absteht.
    const [x, y] = am(L / 2, 0);
    const weg = AUSSCHLAG + 10;
    const anker = Math.abs(nb[0]) < 0.3 ? 'middle' : (nb[0] > 0 ? 'start' : 'end');
    heraus.push(text([x + weg * nb[0], y + weg * nb[1] + 4], l.name, 'dk-lagertext', anker));
  }
  return heraus;
}

/**
 * Je Lager eine Zeile: die Summe, beim Linienlager der Wert von r mit dem
 * grössten Betrag -- eingespannt auch der von m, mit dem Vorzeichen der Platte.
 */
function lagertabelle(ergebnis) {
  const eingespannt = ergebnis.linienlager.some((l) => l.eingespannt);
  const zahl = (wert) => zahlText(wert, STELLEN);
  const moment = (l) => (eingespannt ? [l?.eingespannt ? zahl(l.m_max) : '–'] : []);
  return tabelle([t('Lager'), 'F [kN]', 'r_max [kN/m]', ...(eingespannt ? ['m_max [kNm/m]'] : [])], [
    ...ergebnis.stuetzen.map((s) => [`${s.name} · ${t('Stütze')}`, zahl(s.F), '–', ...moment(null)]),
    ...ergebnis.linienlager.map((l) => [`${l.name} · ${t('Linienlager')}`, zahl(l.F), zahl(l.r_max), ...moment(l)]),
  ]);
}

/** Was das Bild der Lager zeigt und wie es entsteht, je Verfahren. */
const LAGERHINWEIS = {
  streifen: t('Im Bild je Linienlager die Kraft r über seine Länge: '
    + 'was zwei Streifen auf dasselbe Stück geben, zählt zusammen. '
    + 'Das Moment eines eingespannten Lagers steht mit dem Vorzeichen der Platte da: negativ, wo es oben zieht.'),
  fem: t('Im Bild je Linienlager die Kraft r über seine Länge: '
    + 'aus den Kräften an den Knoten des Netzes, je über die halben Stücke daneben. An einer Ecke der Platte '
    + 'ist sie oft negativ: dort hält das Lager die Platte nieder. '
    + 'Das Moment eines eingespannten Lagers steht mit dem Vorzeichen der Platte da: negativ, wo es oben zieht.'),
};

function lagerInhalt(decke, daten, ergebnis) {
  const bild = grundrissBild(decke, daten, 'nichts', {
    rand: RAND.lager,
    oben: (v) => linienlager(v, decke, ergebnis),
  });
  const teile = [
    el('div.gb-bildhuelle', {}, [bild]),
    lagertabelle(ergebnis),
    el('p.karte-hinweis', { text: LAGERHINWEIS[daten.verfahren] || LAGERHINWEIS.streifen }),
  ];
  return { teile, bild };
}

// ===========================================================================
// Karten
// ===========================================================================

/**
 * Ein Bild der Ergebnisse als Karte: der Fall der Zeile, die Grösse der
 * Zeile -- über die ganze Decke, längs ihres Schnitts oder in ihrem
 * Träger. M und V hat nur ein Träger, die Grössen der Platte nur sie:
 * passt beides nicht zusammen, sagt es die Karte, statt etwas anderes zu
 * zeigen. Jeder Inhalt gibt die Teile der Karte und ihr Bild (`karte`).
 */
function ergebnisKarte(kennung, decke, daten, zeile) {
  const groesse = stellung(katalog('decke', 'diagrammgroessen'), zeile.groesse);
  const ort = laengsOrt(decke, zeile);
  const titel = ort?.art ? ort.art.titel(groesse.titel, zeile.schnitt) : `${groesse.titel}`;
  const fall = fallname(decke, zeile.fall);
  if (fall === null) {
    return karte(titel, [leerzustand(ohneFall(zeile),
      t('Unter «Ergebnisse» einen Lastfall oder eine Kombination wählen.'))]);
  }
  if (ort && !ort.eintrag) {
    return karte(titel, [leerzustand(t('{name} gibt es nicht mehr.', { name: zeile.schnitt }),
      t('Unter «Ergebnisse» einen anderen Schnitt oder Träger wählen oder die ganze Platte.'))]);
  }
  if (Boolean(groesse?.traeger) !== (ort?.art === LAENGS.traeger)) {
    return karte(titel, [leerzustand(groesse?.traeger
      ? t('{groesse} gibt es nur in einem Träger.', { groesse: groesse.titel })
      : t('Im Träger {name} gibt es nur M und V.', { name: zeile.schnitt }),
    t('Unter «Ergebnisse» wählen, was das Bild zeigt.'))]);
  }
  if (groesse && !groesse.verfahren.includes(decke.verfahren)) {
    // Es gibt zwei Verfahren: eine Grösse, die dem einen fehlt, hat nur das andere.
    // «die Streifenmethode», «die FEM»: beide weiblich.
    const verfahren = katalog('decke', 'verfahren').find((v) => groesse.verfahren.includes(v.wert))?.beschriftung ?? '';
    return karte(titel, [leerzustand(
      t('{groesse} gibt es nur in der {verfahren}.', { groesse: groesse.titel, verfahren }),
      t('Unter «Verfahren» die {verfahren} wählen oder unter «Ergebnisse», was das Bild zeigt.', { verfahren }),
    )]);
  }
  const eintrag = antwortZu(kennung, fall, (f) => api.zeichnung(zustand.projekt, kennung, f));
  if (eintrag.fehler) return karte(`${titel} – ${fall}`, [el('p.hinweis.hinweis-warnung', { text: eintrag.fehler })]);
  const ergebnis = (eintrag.daten || eintrag.alt)?.im_fall;
  if (!ergebnis) return karte(`${titel} – ${fall}`, [leerzustand(t('Bild wird gerechnet …'))]);
  let inhalt;
  if (zeile.groesse === 'lager') inhalt = lagerInhalt(decke, daten, ergebnis);
  else if (ort) inhalt = laengsInhalt(ort, ergebnis, zeile.groesse, Boolean(eintrag.daten));
  else inhalt = feldInhalt(decke, daten, ergebnis, zeile.groesse);
  return karte(`${titel} – ${ergebnis.fall}`, inhalt.teile,
    { bild: inhalt.bild, klasse: eintrag.daten ? 'ist-breit' : 'ist-breit ist-veraltet' });
}

/**
 * Die Ergebnisbilder einer Decke -- je Zeile der Ergebnisse eine Karte.
 * `daten` ist, was der Kern mit jeder Rechnung zu ihr zeichnet: die Bänder
 * der Träger kommen von dort.
 */
export function ergebnisKarten(kennung, decke, daten) {
  if (!decke.diagramme?.length) {
    return [karte(null, [leerzustand(t('Noch kein Ergebnisbild.'), t('Anlegen unter «Ergebnisse» mit «+ Diagramm».'))])];
  }
  return decke.diagramme.map((zeile) => ergebnisKarte(kennung, decke, daten, zeile));
}
