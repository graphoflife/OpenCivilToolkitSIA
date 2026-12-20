/**
 * achsen.js -- ein Achsenkreuz für alle Diagramme.
 *
 * Massstab, Gitter mit Teilung, Nulllinien, Rahmen und Achsentitel: was jedes
 * Diagramm braucht und vorher jedes selbst baute, sechsmal fast gleich und mit
 * kleinen Abweichungen, die niemand gewollt hatte. Die Diagramme zeichnen nur
 * noch ihre Daten hinein.
 *
 * Die Reihenfolge im Bild ist fest: Gitter und Nulllinien zuunterst, darüber
 * die Daten (`daten`), zuoberst die Achsentitel.
 *
 * Titel und Zahlen setzen die Bilder aus den Grössen des Kerns zusammen
 * (`achsentitel`, `masszahl`): Zeichen, Einheit und Stellen kommen mit den
 * Daten. Bis 2026-11-20 schrieb jedes Bild sie selbst, und die Pfahlskizze
 * sagte kN/m², wo die Maske kPa zeigt.
 *
 * Dazu, was mehrere Diagramme gleich zeichnen: den Bemessungspunkt mit
 * seinem Weg zum Widerstand, die Farbe eines Urteils und die Legende unter
 * dem Bild (`bemessungspunkt`, `urteilsfarbe`, `legende`), einen Verlauf
 * mit seiner Farbe und seinem Extremwert (`verlaufskurve`, `verlaufsfarbe`,
 * `extrempunkt`).
 */

import { el, mitTitel, stilfarbe, svgEl, wegDurch } from './dom.js';
import { katalog, stellungWort } from './zustand.js';

export const NR = 'http://www.w3.org/2000/svg';

/** Wie weit ein Strich der Teilung ohne Gitter aus dem Rahmen ragt. */
const STRICH = 4;

/**
 * «M [kNm]», «N [kN]   (Zug positiv)» -- der Achsentitel einer Grösse des
 * Kerns (`Anzeigegroesse`), mit ihrem Vorzeichen, wo sie eines nennt.
 */
export const achsentitel = (g) => `${g.zeichen} [${g.einheit}]${g.vorzeichen ? `   (${g.vorzeichen})` : ''}`;

/**
 * Eine Zahl mit `stellen` Nachkommastellen, ohne «-0.0»: was gerundet null
 * ist, steht ohne Vorzeichen. Bis 2026-12-11 dreimal geschrieben, in den
 * Teilungen, den Balkendiagrammen und dem Spannungsbild.
 */
export function fest(wert, stellen) {
  return (Math.abs(wert) < 0.5 * 10 ** -stellen ? 0 : Number(wert)).toFixed(stellen);
}

/**
 * «12.3 kNm», «30°» -- eine Zahl mit der Einheit, die der Kern ihr gibt:
 * einer Grösse (`Anzeigegroesse`) mit deren Stellen, oder eines Felds
 * (`feldangabe`) mit `stellen`.
 */
export function masszahl(wert, angabe, stellen = angabe.stellen) {
  const { einheit = '', klebt = false } = angabe;
  return `${fest(wert, stellen)}${einheit && !klebt ? ' ' : ''}${einheit}`;
}

/** Der Bereich der `werte`, um `luft` ihrer Spanne weiter -- eine Spanne null zählt als 1. */
export function bereichMitLuft(werte, luft = 0.08) {
  const min = Math.min(...werte);
  const max = Math.max(...werte);
  const spanne = (max - min) || 1;
  return [min - spanne * luft, max + spanne * luft];
}

/** Sucht einen runden Schrittabstand für die Achsenteilung. */
export function schrittweite(spanne, zielAnzahl = 8) {
  const roh = spanne / zielAnzahl;
  const groesse = 10 ** Math.floor(Math.log10(Math.abs(roh) || 1));
  const rest = roh / groesse;
  const gewaehlt = rest >= 5 ? 10 : rest >= 2 ? 5 : rest >= 1 ? 2 : 1;
  return gewaehlt * groesse;
}

/** Der Schritt einer Teilung: fest, sonst ein runder aus `ziel` Strichen. */
function schrittDerTeilung([a, b], { ziel = 8, schritt } = {}) {
  return schritt ?? schrittweite(Math.abs(b - a), ziel);
}

/** Die Striche einer Teilung: runde Vielfache im Bereich, aufsteigend. */
function striche(bereich, teilung) {
  const von = Math.min(...bereich);
  const bis = Math.max(...bereich);
  const s = schrittDerTeilung(bereich, teilung);
  const heraus = [];
  for (let v = Math.ceil(von / s) * s; v <= bis; v += s) heraus.push(v);
  return heraus;
}

/**
 * Die Schrift einer Teilung ohne eigene: so viele Nachkommastellen, wie ihr
 * Schritt verlangt -- ganze Zahlen machten aus 0.5 eine 1 --, ohne «-0».
 */
function schriftDerTeilung(bereich, teilung) {
  const stellen = Math.max(0, Math.ceil(-Math.log10(schrittDerTeilung(bereich, teilung)) - 1e-9));
  return (v) => fest(v, stellen);
}

const text = (inhalt, attribute) => svgEl('text', { ...attribute, text: inhalt });

/** Griechische Buchstaben, gross und klein, dazu ϑ, ϕ und ϵ. */
const GRIECHISCH = /([\u0391-\u03A9\u03B1-\u03C9\u03D1\u03D5\u03F5]+)/;

/** Ein Index: so tief und so gross, gemessen an der Schrift daneben. */
const INDEX = { tiefe: 0.3, groesse: 0.75 };

/**
 * Setzt `inhalt` in einen SVG-Textknoten -- als Formel, soweit es eine ist:
 * griechische Buchstaben in der kursiven Formelschrift von KaTeX, `_y` und
 * `_{Rd,u}` tiefgestellt. Gibt den Knoten zurück.
 *
 * JetBrains Mono zeichnet χ fast wie x. In einem Bild, in dem beide stehen --
 * die Krümmung und die Druckzonenhöhe --, hiess das raten.
 */
export function formelText(knoten, inhalt) {
  // Nach einem Index muss die Schrift wieder hoch -- mit dem Stück danach.
  let hoch = false;
  for (const teil of String(inhalt).split(/(_\{[^}]*\}|_[A-Za-z0-9]+)/)) {
    if (!teil) continue;
    const index = teil.startsWith('_');
    let ziel = knoten;
    if (index) {
      ziel = svgEl('tspan', {
        'font-size': `${INDEX.groesse * 100}%`, dy: `${INDEX.tiefe / INDEX.groesse}em`,
      });
    } else if (hoch) {
      ziel = svgEl('tspan', { dy: `${-INDEX.tiefe}em` });
    }
    if (ziel !== knoten) knoten.append(ziel);
    hoch = index;
    (index ? teil.replace(/^_\{?|\}$/g, '') : teil).split(GRIECHISCH).forEach((stueck, i) => {
      if (!stueck) return;
      if (i % 2) {
        ziel.append(svgEl('tspan', { 'font-family': 'KaTeX_Math', 'font-style': 'italic', text: stueck }));
      } else {
        ziel.append(document.createTextNode(stueck));
      }
    });
  }
  return knoten;
}

/**
 * Ein leeres Diagramm.
 *
 * @param {object} o
 * @param {number} o.breite   Breite des Bildes (viewBox)
 * @param {number} o.hoehe    Höhe des Bildes
 * @param {{oben: number, rechts: number, unten: number, links: number}} o.rand
 *   Platz um das Feld, für Teilung und Titel
 * @param {object} o.x   die waagrechte Achse, `o.y` die senkrechte, je mit
 *   - `bereich: [a, b]` -- a liegt links bzw. unten. Umgekehrt angegeben läuft
 *     die Achse andersherum, etwa die Höhe eines Schnitts nach unten.
 *   - `teilung` -- Gitter mit beschrifteten Strichen: `{ziel, schritt,
 *     format, nurStriche}`. `schritt` fest, sonst ein runder aus `ziel`
 *     Strichen; ohne `format` mit so vielen Nachkommastellen, wie der Schritt
 *     verlangt. Mit `nurStriche` keine Linien über das Feld, nur kurze
 *     Striche am Rand. Ohne `teilung` weder Gitter noch Striche.
 *   - `null` -- die Nulllinie betonen, sofern sie im Bereich liegt
 *   - `titel` -- der Achsentitel
 * @param {object} [o.attribute]  Attribute des svg-Elements
 * @param {boolean} [o.rahmen]    das Feld umrahmen
 * @param {{teilung: number, titel: number}} [o.schrift]  Schriftgrössen
 * @param {number} [o.titelLinks]  Abstand des senkrechten Titels vom Rand
 * @returns {{svg, daten, x: Function, y: Function, feld: object}}
 *   `daten` ist die Gruppe, in die das Diagramm zeichnet.
 */
export function achsenkreuz({
  breite, hoehe, rand, x: xAchse, y: yAchse, attribute = {},
  rahmen = false, schrift = { teilung: 11, titel: 12 }, titelLinks = 16,
}) {
  const feld = {
    links: rand.links, rechts: breite - rand.rechts,
    oben: rand.oben, unten: hoehe - rand.unten,
  };
  const feldBreite = feld.rechts - feld.links;
  const feldHoehe = feld.unten - feld.oben;
  const [x0, x1] = xAchse.bereich;
  const [y0, y1] = yAchse.bereich;
  // Ein Bereich ohne Ausdehnung zeichnete sonst alles ins Unendliche.
  const x = (v) => feld.links + ((v - x0) / ((x1 - x0) || 1)) * feldBreite;
  const y = (v) => feld.oben + (1 - (v - y0) / ((y1 - y0) || 1)) * feldHoehe;

  const svg = svgEl('svg', { ...attribute, viewBox: `0 0 ${breite} ${hoehe}` });
  // Die Achsen nehmen die Farben der Tabellen (Benutzer, 2026-12-03).
  const ton = {
    rahmen: stilfarbe('schrift-zart'), gitter: stilfarbe('linie'), teilung: stilfarbe('schrift-matt'),
    nulllinie: stilfarbe('rand-stark'), titel: stilfarbe('schrift'),
  };

  if (rahmen) {
    svg.append(svgEl('rect', {
      x: feld.links, y: feld.oben, width: feldBreite, height: feldHoehe,
      fill: 'none', stroke: ton.rahmen, 'stroke-width': 1,
    }));
  }

  if (xAchse.teilung || yAchse.teilung) {
    const gitter = svgEl('g');
    const format = (achse) => achse.teilung.format || schriftDerTeilung(achse.bereich, achse.teilung);
    // Je Strich der Teilung eine Linie über das Feld -- oder, mit
    // `nurStriche`, ein kurzer Strich aus dem Rahmen. Bis 2026-11-20 las das
    // hier niemand, und `plt.grid(False)` liess das Gitter stehen.
    const linie = (achse, ganz, kurz) => svgEl('line', achse.teilung.nurStriche
      ? { ...kurz, stroke: ton.rahmen, 'stroke-width': 1 }
      : { ...ganz, stroke: ton.gitter, 'stroke-width': 1 });
    if (xAchse.teilung) {
      for (const v of striche(xAchse.bereich, xAchse.teilung)) {
        gitter.append(linie(xAchse,
          { x1: x(v), y1: feld.oben, x2: x(v), y2: feld.unten },
          { x1: x(v), y1: feld.unten, x2: x(v), y2: feld.unten + STRICH }));
        gitter.append(text(format(xAchse)(v), {
          x: x(v), y: feld.unten + schrift.teilung + 5, 'text-anchor': 'middle',
          'font-size': schrift.teilung, fill: ton.teilung,
        }));
      }
    }
    if (yAchse.teilung) {
      for (const v of striche(yAchse.bereich, yAchse.teilung)) {
        gitter.append(linie(yAchse,
          { x1: feld.links, y1: y(v), x2: feld.rechts, y2: y(v) },
          { x1: feld.links - STRICH, y1: y(v), x2: feld.links, y2: y(v) }));
        gitter.append(text(format(yAchse)(v), {
          x: feld.links - 8, y: y(v) + 4, 'text-anchor': 'end',
          'font-size': schrift.teilung, fill: ton.teilung,
        }));
      }
    }
    svg.append(gitter);
  }

  // Nulllinien kräftiger, damit Zug und Druck auf einen Blick trennbar sind.
  const umfasstNull = ([a, b]) => Math.min(a, b) < 0 && Math.max(a, b) > 0;
  if (yAchse.null && umfasstNull(yAchse.bereich)) {
    svg.append(svgEl('line', {
      x1: feld.links, y1: y(0), x2: feld.rechts, y2: y(0),
      stroke: ton.nulllinie, 'stroke-width': 1.5,
    }));
  }
  if (xAchse.null && umfasstNull(xAchse.bereich)) {
    svg.append(svgEl('line', {
      x1: x(0), y1: feld.oben, x2: x(0), y2: feld.unten,
      stroke: ton.nulllinie, 'stroke-width': 1.5,
    }));
  }

  const daten = svgEl('g');
  svg.append(daten);

  // Die Titel als Formel: «χ [1/m]», «M_Ed [kNm]».
  const titel = { 'text-anchor': 'middle', 'font-size': schrift.titel, fill: ton.titel, 'font-weight': 600 };
  if (xAchse.titel) {
    svg.append(formelText(svgEl('text', {
      ...titel, x: feld.links + feldBreite / 2, y: hoehe - 8,
    }), xAchse.titel));
  }
  if (yAchse.titel) {
    const mitte = feld.oben + feldHoehe / 2;
    svg.append(formelText(svgEl('text', {
      ...titel, x: titelLinks, y: mitte, transform: `rotate(-90 ${titelLinks} ${mitte})`,
    }), yAchse.titel));
  }

  return { svg, daten, x, y, feld };
}

// ===========================================================================
// Was mehrere Diagramme gleich zeichnen
// ===========================================================================

/**
 * Die Farbe eines Stands (`katalog.staende`): grün, rot oder grau, wie in
 * den Tabellen (`--stand-…` in 10-grundlage.css). Bis 2026-11-20 stand das
 * Paar in den Bildern als eigene Zahl, ein wenig anders als in den
 * Tabellen; bis 2026-12-11 kannte es nur erfüllt oder nicht, und was sich
 * nicht führen liess, stand rot.
 */
export function urteilsfarbe(stand) {
  const farbe = stilfarbe(`stand-${stand}`);
  if (!farbe) throw new Error(`Für den Stand «${stand}» gibt es keine Farbe.`);
  return farbe;
}

/** Das Wort eines Stands, wie der Kern es sagt: «nicht erfüllt». */
export const standwort = (stand) => stellungWort(katalog('staende'), stand);

/**
 * Ein Bemessungspunkt: die Einwirkung als gefüllter Punkt mit ihrem Namen
 * daneben, dazu -- wo es ihn gibt -- der Widerstand als hohler Punkt und der
 * gestrichelte Weg dorthin. Bis 2026-11-20 zeichnete ihn jedes Bild selbst,
 * viermal mit kleinen Abweichungen in Grösse und Strich.
 *
 * @param {SVGElement} daten  die Gruppe, in die gezeichnet wird
 * @param {object} p
 * @param {number[]} p.ein           die Einwirkung `[x, y]`, im Bild
 * @param {number[]} [p.widerstand]  der Widerstand `[x, y]`, im Bild
 * @param {string} p.farbe           meist die des Urteils (`urteilsfarbe`)
 * @param {string} p.name            die Beschriftung neben dem Punkt
 * @param {string} p.titel           was beim Darüberfahren steht
 * @param {boolean} [p.unten]        die Beschriftung unter statt über dem Punkt
 * @param {number} [p.deckung]       blass, wo der Punkt nicht zum gezeigten Bild gehört
 * @returns {SVGElement} der Punkt -- für einen Klick auf ihn
 */
export function bemessungspunkt(daten, {
  ein, widerstand = null, farbe, name, titel, unten = false, deckung = 1,
}) {
  if (widerstand) {
    daten.append(
      svgEl('line', {
        x1: ein[0], y1: ein[1], x2: widerstand[0], y2: widerstand[1],
        stroke: farbe, 'stroke-width': 1.4, 'stroke-dasharray': '5 3', opacity: 0.75 * deckung,
      }),
      svgEl('circle', {
        cx: widerstand[0], cy: widerstand[1], r: 3.5,
        fill: stilfarbe('flaeche'), stroke: farbe, 'stroke-width': 1.6, opacity: deckung,
      }),
    );
  }
  const kreis = mitTitel(svgEl('circle', {
    cx: ein[0], cy: ein[1], r: 6, fill: farbe, stroke: stilfarbe('flaeche'), 'stroke-width': 2,
    opacity: deckung,
  }), titel);
  daten.append(kreis, text(name, {
    x: ein[0] + 9, y: ein[1] + (unten ? 16 : -8),
    'font-size': 11, 'font-weight': 600, fill: farbe, opacity: deckung,
  }));
  return kreis;
}

/**
 * Die Farbe je Grösse eines Verlaufs, nach ihrem Feld im Kern -- Kräfte und
 * Momente wie im Balkensystem, dazu Setzung, Verschiebung und Bettungsdruck
 * des Pfahls. Bis 2026-12-11 hatten Balkensystem und Pfahl je eine Liste.
 */
const VERLAUFSFARBEN = {
  N: 'bs-d-n', V: 'bs-d-v', M: 'bs-d-m', T: 'bs-d-t', phi: 'bs-d-phi', theta: 'bs-d-phi',
  w: 'pf-d-w', y: 'pf-d-w', p: 'pf-d-p', ux: 'bs-d-w', uz: 'bs-d-w',
};

/** Die Farbe eines Verlaufs -- ohne eine bliebe seine Linie unsichtbar. */
export function verlaufsfarbe(feld) {
  if (!VERLAUFSFARBEN[feld]) throw new Error(`Der Verlauf «${feld}» hat keine Farbe.`);
  return VERLAUFSFARBEN[feld];
}

/**
 * Ein Verlauf, wie ihn alle Bilder zeichnen: die Fläche zwischen der
 * Grundlinie und der Kurve, darüber die Kurve, in der Farbe `klasse` seiner
 * Grösse. `punkte` je `[Ort, Wert]`, wie der Kern sie schickt; `bild(ort,
 * wert)` gibt den Punkt im Bild, mit dem Wert null den auf der Grundlinie.
 * Bis 2026-12-11 baute jedes Bild die beiden Pfade selbst.
 */
export function verlaufskurve(punkte, bild, klasse) {
  const kurve = punkte.map(([ort, wert]) => bild(ort, wert));
  const grund = [bild(punkte[punkte.length - 1][0], 0), bild(punkte[0][0], 0)];
  return [
    svgEl('path', { d: `${wegDurch([...kurve, ...grund])} Z`, class: `bs-d-flaeche ${klasse}` }),
    svgEl('path', { d: wegDurch(kurve), class: `bs-d-kurve ${klasse}` }),
  ];
}

/** Der Punkt auf einem Extremwert eines Verlaufs, `p` im Bild. */
export function extrempunkt(p, klasse) {
  return svgEl('circle', {
    cx: p[0].toFixed(1), cy: p[1].toFixed(1), r: 3.2, class: `bs-d-extrem ${klasse}`,
  });
}

/** Wo `werte` den grössten Betrag haben -- beim ersten, wo es mehrere gibt. */
export function groessterBetrag(werte) {
  return werte.reduce((best, v, i) => (Math.abs(v) > Math.abs(werte[best]) ? i : best), 0);
}

// ===========================================================================
// Werte im Bild und der Zettel beim Darüberfahren -- bis 2026-12-11 in
// bs_diagramme.js, und der Schnitt durch eine Decke holte sie von dort
// ===========================================================================

/**
 * Wie gross eine Zahl im Bild ist, nachgemessen -- JetBrains Mono zu 13 px
 * (80-skizzen.css): je Zeichen die Breite, dazu wie weit die Schrift über und
 * unter ihre Grundlinie reicht, mit der kleineren Stelle bis unter deren
 * Zeile.
 */
const ZEICHEN = 7.1;
const OBEN = 12;
const UNTEN = 4;
const UNTEN_MIT_STELLE = 16;

/** Je Bild die Kästen der Zahlen, die schon darin stehen: links, oben, rechts, unten. */
const belegt = new WeakMap();
/** Wie viel Fläche zwei Kästen gemeinsam haben. */
const deckung = (a, b) => Math.max(0, Math.min(a[2], b[2]) - Math.max(a[0], b[0]))
  * Math.max(0, Math.min(a[3], b[3]) - Math.max(a[1], b[1]));

/**
 * Rückt eine Beschriftung des Bilds `svg` -- ihre Zeilen, die erste die
 * Zahl --, senkrecht, bis sie keine frühere deckt: an einer Ecke, wo
 * zwei Stäbe enden, im Raum, wo f_y und f_z nahe beieinander liegen, an
 * einem Lager mit mehreren Kräften. Zuerst in halben Höhen in Richtung
 * `weg` (1 nach unten, -1 nach oben), höchstens dreimal ihre Höhe, dann in
 * die andere; sonst dorthin, wo sie am wenigsten deckt. Wie gross sie ist,
 * schätzt sie aus der Zahl ihrer Zeichen.
 */
export function freistellen(svg, zeilen, weg = 1) {
  const [erste] = zeilen;
  const x = Number(erste.getAttribute('x'));
  const y0 = Number(erste.getAttribute('y'));
  // Ein Zeichen Luft je Seite: «-24.9» und «-2.8» dicht an dicht läsen sich als eine Zahl.
  const breite = (Math.max(...zeilen.map((t) => t.textContent.length)) + 2) * ZEICHEN;
  const anker = erste.getAttribute('text-anchor');
  const links = anker === 'middle' ? x - breite / 2 : (anker === 'end' ? x + ZEICHEN - breite : x - ZEICHEN);
  const tiefe = zeilen.length > 1 ? UNTEN_MIT_STELLE : UNTEN;
  const kasten = (y) => [links, y - OBEN, links + breite, y + tiefe];
  const kaesten = belegt.get(svg) || [];
  belegt.set(svg, kaesten);
  const gedeckt = (y) => kaesten.reduce((summe, k) => summe + deckung(k, kasten(y)), 0);
  const schritte = [1, 2, 3, 4, 5, 6];
  const y = [...schritte, ...schritte.map((i) => -i)].map((i) => y0 + (weg * i * (OBEN + tiefe)) / 2)
    .reduce((beste, yi) => (gedeckt(yi) < gedeckt(beste) ? yi : beste), y0);
  kaesten.push(kasten(y));
  for (const t of zeilen) t.setAttribute('y', (Number(t.getAttribute('y')) + y - y0).toFixed(1));
}

/**
 * Wo ein Wert steht: «x = 2.50 m» -- oder, wo der Kern die Stelle als Text
 * schickt, «x = L/2», genähert «x ≈ 0.4226·L» (Balkensystem analytisch).
 */
function stellenText(buchstabe, stelle) {
  if (typeof stelle !== 'string') return `${buchstabe} = ${fest(stelle, 2)} m`;
  return stelle.startsWith('≈') ? `${buchstabe} ${stelle}` : `${buchstabe} = ${stelle}`;
}

/**
 * Ein Wert im Bild: die Zahl neben dem Punkt `p`, auf der Seite `n` -- mit
 * einem Punkt, wenn er ein Extremwert ist, und im Feld darunter seiner
 * Stelle, «x = 2.00 m»; längs eines Schnitts heisst sie s (`buchstabe`).
 * Deckt sie eine frühere, rückt sie vom Punkt weg (`freistellen`).
 */
export function anschreiben(svg, p, n, inhalt, {
  punkt = false, stelle = null, klasse = '', buchstabe = 'x',
} = {}) {
  if (punkt) {
    svg.append(extrempunkt(p, klasse));
  }
  const [x, y] = [p[0] + n[0] * 11, p[1] + n[1] * 11 + 4];
  const zeile = (dy, wort, art) => text(wort, {
    x: x.toFixed(1), y: (y + dy).toFixed(1), 'text-anchor': 'middle', class: art,
  });
  const zeilen = [zeile(0, inhalt, 'bs-d-text')];
  if (stelle !== null) zeilen.push(zeile(12, stellenText(buchstabe, stelle), 'bs-d-text bs-d-stelle'));
  svg.append(...zeilen);
  // Steht die Zahl über dem Punkt, rückt sie nach oben, sonst nach unten.
  freistellen(svg, zeilen, n[1] < -0.1 ? -1 : 1);
}

/**
 * Hängt das Fahren mit der Maus an ein Bild -- auf dem Handy das Tippen --:
 * ein Zettel und eine Marke an der Stelle. `finden(punkt)` sagt, was unter
 * dem Zeiger liegt, `punkt` in Bildpunkten der viewBox: `{ort, text,
 * farbe}` -- der Ort, die Zeilen des Zettels und, wo die Marke sie zeigen
 * soll, die Farbe --, oder null. `zettel` und `marke` geben dem Bild sein
 * Aussehen. Bis 2026-12-11 stand das zweimal da, für die Diagramme und für
 * die Bilder der Konsole.
 */
export function zeigerEinrichten(huelle, svg, finden, {
  zettel = el('div.bs-zettel'), marke = svgEl('circle', { r: 4, class: 'bs-d-marke' }),
} = {}) {
  const verbergen = () => {
    zettel.hidden = true;
    marke.setAttribute('visibility', 'hidden');
  };
  verbergen();
  svg.append(marke);
  huelle.append(zettel);
  const zeigen = (ereignis) => {
    const rahmen = svg.getBoundingClientRect();
    if (!rahmen.width) return;
    const f = svg.viewBox.baseVal.width / rahmen.width;
    const treffer = finden([(ereignis.clientX - rahmen.left) * f, (ereignis.clientY - rahmen.top) * f]);
    if (!treffer) {
      verbergen();
      return;
    }
    zettel.replaceChildren(...treffer.text.map((t) => el('div', { text: t })));
    zettel.hidden = false;
    marke.setAttribute('cx', treffer.ort[0].toFixed(1));
    marke.setAttribute('cy', treffer.ort[1].toFixed(1));
    if (treffer.farbe) marke.setAttribute('stroke', treffer.farbe);
    marke.setAttribute('visibility', 'visible');
    // Am rechten Rand bleibt der Zettel im Bild, so breit er ist.
    zettel.style.left = `${Math.max(0, Math.min(treffer.ort[0] / f + 12, rahmen.width - zettel.offsetWidth))}px`;
    zettel.style.top = `${treffer.ort[1] / f + 12}px`;
  };
  svg.addEventListener('pointermove', zeigen);
  svg.addEventListener('pointerdown', zeigen);
  svg.addEventListener('pointerleave', verbergen);
}

/**
 * Die Legende unter einem Diagramm. Ein Eintrag ist ein Paar `[probe, text]`
 * mit einer Probe aus `strich`, `punkt` oder `flaeche`, ein Text allein oder
 * schon ein fertiger Knoten; `null` fällt weg. Bis 2026-11-20 baute jedes
 * Bild sie von Hand, mit Punkten auch für Linien.
 */
export function legende(eintraege) {
  return el('div.mn-legende', {}, eintraege.map((e) => {
    if (typeof e === 'string') return el('span', { text: e });
    return Array.isArray(e) ? el('span', {}, e) : e;
  }));
}

/**
 * Je Stand, den einer der Punkte hat, ein Eintrag der Legende, in der Folge
 * des Kerns. Bis 2026-12-11 standen immer «erfüllt» und «nicht erfüllt»
 * da, auch wo es nur das eine gab.
 */
export function urteilslegende(punkte) {
  const da = new Set(punkte.map((p) => p.stand));
  return katalog('staende').filter((s) => da.has(s.wert))
    .map((s) => [punkt(urteilsfarbe(s.wert)), s.beschriftung]);
}

/** Ein Strich für die Legende, mit Muster und Breite der Linie im Bild. */
export function strich(farbe, { muster = null, breite = 2.2 } = {}) {
  const probe = svgEl('svg', { width: 26, height: 10, viewBox: '0 0 26 10', 'aria-hidden': 'true' });
  probe.append(svgEl('line', {
    x1: 1, y1: 5, x2: 25, y2: 5, stroke: farbe, 'stroke-width': breite,
    'stroke-dasharray': muster,
  }));
  return probe;
}

/** Ein Punkt für die Legende: gefüllt, oder hohl wie ein Widerstand; `deckung` macht ihn blass. */
export function punkt(farbe, { hohl = false, deckung = 1 } = {}) {
  const stil = hohl ? { background: 'var(--flaeche)', border: `2px solid ${farbe}`, boxSizing: 'border-box' }
    : { background: farbe };
  return el('i', { style: { ...stil, opacity: String(deckung) } });
}

/** Eine Fläche für die Legende, etwa Druck oder Zug. */
export function flaeche(farbe) {
  return el('i', {
    style: {
      background: farbe, opacity: 0.35, borderRadius: '2px', border: `1px solid ${farbe}`,
    },
  });
}
