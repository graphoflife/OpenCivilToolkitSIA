/**
 * cad_befehle.js -- was mit den Punkten geschieht, die die Eingabe liefert.
 *
 * Ein Befehl fragt nach Punkten und baut daraus etwas: einen Knoten, eine
 * Linie, einen Linienzug, einen Umriss, eine Verschiebung. Wie ein Punkt entsteht, weiss er
 * nicht -- das ist in `cad_eingabe.js` für alle gleich. Was er anlegt, fragt
 * er die App (`a.adapter`), mit dem Namen des Werkzeugs, das ihn gestartet
 * hat: eine Linie des Werkzeugs «schubwand» ist im Querschnitt eine
 * Schubwand. Knoten, Linie und Polygon tragen darum diesen Namen (`name`,
 * `neu`).
 *
 * Jeder Befehl hat dieselbe Gestalt:
 *
 *   start(a)          beim Start, wenn er schon etwas weiss (nicht jeder)
 *   frage(a)          was er gerade braucht -- steht in der Seitenleiste
 *   hinweis           was er sonst kann -- steht in der Statuszeile (nicht jeder)
 *   tasten            eigene Tasten, je {taste, zeichen, titel, tun(a, befehl),
 *                     an(befehl)} -- auch als Knopf im Fenster (nicht jeder)
 *   punkt(a, erg)     ein Punkt ist da: {p, art, knoten?}
 *   vorschau(a, g)    was er bis zum Zeiger zeigt
 *   enter(a)          Enter ohne getippte Werte: fertig, schliessen
 *   zurueck(a)        Esc: einen Schritt zurück -- false, wenn nichts mehr da ist
 *   rueckschritt(a)   Rücktaste: den letzten Punkt weg
 *   fangpunkte()      die Punkte, die er schon gesetzt hat -- an ihnen fängt
 *                     der Zeiger wie an Knoten (nicht jeder)
 *
 * Jede Änderung geht durch `a.aendern(veraenderer, {auswahl})`: ein Schritt
 * für «Rückgängig» je fertigem Stück, nie je Zwischenpunkt.
 */

import {
  nachBild, pfad, text, zahlText,
} from './cad_ansicht.js';
import { teileVon } from './cad_auswahl.js';
import {
  abstand, aufStrecke, eckeSchluessel, entlang, minus, streckenVon,
} from './cad_modell.js';
import { svgEl } from './dom.js';
import { NAEHE } from './cad_eingabe.js';
import { t } from './sprache.js';

/** Ein Zettel am Zeiger: Länge und Abstände des Stücks, das gerade entsteht. */
function zettel(g, [x, y], zeilen) {
  zeilen.forEach((z, i) => g.append(text(x + 14, y + 18 + i * 13, z, 'cad-zetteltext', 'start')));
}

function streckenzettel(a, g, p, q) {
  const s = a.einstellung.stellen;
  zettel(g, nachBild(a.v, q), [
    `L = ${zahlText(abstand(p, q), s)}`,
    a.adapter.achsen.map((x, i) => `Δ${x} = ${zahlText(q[i] - p[i], s)}`).join('  '),
  ]);
}

/** Ein Knoten für einen Punkt der Eingabe -- der gefangene, wenn es einer war. */
function knotenFuer(a, z, erg) {
  if (erg.knoten && (z.knoten || []).some((k) => k.kennung === erg.knoten)) return erg.knoten;
  return a.modell.knotenAn(z, erg.p);
}

// ===========================================================================
// Knoten
// ===========================================================================

export function knotenBefehl(werkzeug) {
  return {
    name: werkzeug,
    neu: werkzeug,
    frage: (a) => t('{was}: Punkt setzen', { was: a.adapter.neuText(a, werkzeug) }),
    punkt(a, erg) {
      let neu = null;
      a.aendern((z) => {
        const k = knotenFuer(a, z, erg);
        neu = a.adapter.punktAnlegen(a, z, k, werkzeug) || k;
      }, { auswahl: () => [neu] });
      a.eingabe.bezug = erg.p;
    },
    vorschau(a, g) {
      const f = a.zeiger?.fang;
      if (f) a.adapter.punktVorschau?.(a, g, f.p, werkzeug);
    },
    enter: () => false,
    zurueck: () => false,
  };
}

// ===========================================================================
// Anhang -- ein Klick auf ein Element oder einen Knoten
// ===========================================================================

/**
 * Hängt etwas an, wo geklickt wird -- eine Last an eine Linie oder einen
 * Knoten. Was dort liegt und was entsteht, weiss die App
 * (`anhangAnlegen(a, z, erg, werkzeug)` gibt die Kennung des Neuen zurück,
 * oder null, wenn dort nichts ist, woran es hängen könnte). Das Werkzeug
 * bleibt: ein Klick, ein Anhang.
 */
export function anhangBefehl(werkzeug) {
  return {
    name: werkzeug,
    neu: werkzeug,
    frage: (a) => t('{was}: auf eine Linie oder einen Knoten klicken', { was: a.adapter.neuText(a, werkzeug) }),
    punkt(a, erg) {
      let neu = null;
      a.aendern((z) => {
        neu = a.adapter.anhangAnlegen(a, z, erg, werkzeug);
      }, { auswahl: () => (neu ? [neu] : [...a.auswahl]) });
    },
    // Ohne Vorschau: was der Klick anhängt, zeigt erst die Zeichnung danach.
    vorschau: () => {},
    enter: () => false,
    zurueck: () => false,
  };
}

// ===========================================================================
// Linie -- zwei Punkte, dann wieder ein neuer Anfang
// ===========================================================================

export function linienBefehl(werkzeug) {
  return {
    name: werkzeug,
    neu: werkzeug,
    start: null,
    frage(a) {
      const was = a.adapter.neuText(a, werkzeug);
      return this.start ? t('{was}: Endpunkt', { was }) : t('{was}: Anfangspunkt', { was });
    },
    punkt(a, erg) {
      if (!this.start) {
        this.start = erg;
      } else if (abstand(this.start.p, erg.p) > 1e-9) {
        const start = this.start;
        let neu = null;
        a.aendern((z) => {
          const von = knotenFuer(a, z, start);
          const bis = knotenFuer(a, z, erg);
          neu = a.adapter.linieAnlegen(a, z, von, bis, werkzeug);
        }, { auswahl: () => [neu] });
        // Keine Kette: die nächste Linie beginnt mit einem eigenen
        // Anfangspunkt (Benutzer, 2026-10-23). Getipptes gilt ab hier.
        this.start = null;
      }
      a.eingabe.bezug = erg.p;
    },
    vorschau(a, g) {
      const f = a.zeiger?.fang;
      if (!this.start || !f) return;
      a.adapter.linienVorschau?.(a, g, this.start.p, f.p, werkzeug);
      g.append(svgEl('path', { d: pfad(a.v, [this.start.p, f.p], false), class: 'cad-entwurf' }));
      streckenzettel(a, g, this.start.p, f.p);
    },
    enter() {
      if (!this.start) return false;
      this.start = null;
      return true;
    },
    // Esc wie die Rücktaste: der Anfangspunkt geht zurück; ohne ihn endet das
    // Werkzeug (Benutzer, 2026-10-23).
    zurueck(a) {
      return this.rueckschritt(a);
    },
    rueckschritt() {
      if (!this.start) return false;
      this.start = null;
      return true;
    },
  };
}

// ===========================================================================
// Polygon -- ein Umriss, der eine Fläche wird
// ===========================================================================

/** Die vier Ecken eines Rechtecks aus zwei gegenüberliegenden, der Reihe nach. */
function rechteckEcken(p, q) {
  return [p, [q[0], p[1]], q, [p[0], q[1]]];
}

/**
 * Ein Umriss Ecke um Ecke -- oder mit G ein Rechteck aus zwei
 * gegenüberliegenden Ecken, in jedem Zeichenfenster gleich (Benutzer,
 * 2026-11-27). Wechselt man mitten im Umriss zum Rechteck, ist der letzte
 * Punkt seine erste Ecke.
 */
export function polygonBefehl(werkzeug) {
  return {
    name: werkzeug,
    neu: werkzeug,
    hinweis: t('Esc oder Rücktaste nimmt den letzten Punkt zurück · G Rechteck aus zwei Ecken'),
    punkte: [],
    rechteck: false,
    tasten: [{
      taste: 'g', zeichen: '▭', titel: t('Rechteck aus zwei Ecken (G)'),
      an: (befehl) => befehl.rechteck,
      tun: (a, befehl) => {
        befehl.rechteck = !befehl.rechteck;
        if (befehl.rechteck) befehl.punkte = befehl.punkte.slice(-1);
      },
    }],
    frage(a) {
      const n = this.punkte.length;
      if (this.rechteck) {
        return n ? t('Gegenüberliegende Ecke des Rechtecks')
          : t('{was}: erste Ecke des Rechtecks', { was: a.adapter.neuText(a, werkzeug) });
      }
      if (!n) return t('{was}: erster Punkt', { was: a.adapter.neuText(a, werkzeug) });
      return n < 3 ? t('Punkt {n}', { n: n + 1 }) : t('Punkt {n} – oder Enter schliesst', { n: n + 1 });
    },
    punkt(a, erg) {
      const n = this.punkte.length;
      if (this.rechteck && n) {
        const p = this.punkte[0].p;
        // Ohne Breite oder Höhe ist es kein Rechteck: der Punkt zählt nicht.
        if (Math.abs(erg.p[0] - p[0]) > 1e-9 && Math.abs(erg.p[1] - p[1]) > 1e-9) {
          const [, b, , d] = rechteckEcken(p, erg.p);
          this.punkte = [this.punkte[0], { p: b }, erg, { p: d }];
          this.schliessen(a);
        }
        return;
      }
      if (n >= 3) {
        const erster = this.punkte[0];
        const zu = (erg.knoten && erg.knoten === erster.knoten)
          || abstand(nachBild(a.v, erster.p), nachBild(a.v, erg.p)) <= NAEHE * 0.5;
        if (zu) { this.schliessen(a); return; }
      }
      const letzter = this.punkte[n - 1];
      if (!letzter || abstand(letzter.p, erg.p) > 1e-9) this.punkte.push(erg);
      a.eingabe.bezug = erg.p;
    },
    schliessen(a) {
      if (this.punkte.length < 3) return;
      const punkte = this.punkte;
      this.punkte = [];
      let neu = null;
      a.aendern((z) => {
        const knoten = punkte.map((erg) => knotenFuer(a, z, erg));
        neu = a.adapter.flaecheAnlegen(a, z, knoten, werkzeug);
      }, { auswahl: () => [neu] });
    },
    vorschau(a, g) {
      const f = a.zeiger?.fang;
      const punkte = this.punkte.map((x) => x.p);
      if (!punkte.length) return;
      if (this.rechteck) {
        if (!f) return;
        const ecken = rechteckEcken(punkte[0], f.p);
        g.append(svgEl('path', { d: pfad(a.v, ecken, true), class: 'cad-entwurf' }));
        streckenzettel(a, g, punkte[0], f.p);
        return;
      }
      const bis = f ? [...punkte, f.p] : punkte;
      g.append(svgEl('path', { d: pfad(a.v, bis, false), class: 'cad-entwurf' }));
      if (f && punkte.length >= 2) {
        g.append(svgEl('path', { d: pfad(a.v, [f.p, punkte[0]], false), class: 'cad-entwurf-schluss' }));
      }
      for (const p of punkte) {
        const [x, y] = nachBild(a.v, p);
        g.append(svgEl('circle', { cx: x, cy: y, r: 3, class: 'cad-entwurfpunkt' }));
      }
      if (f) streckenzettel(a, g, punkte.at(-1), f.p);
    },
    enter(a) {
      if (this.rechteck || this.punkte.length < 3) return false;
      this.schliessen(a);
      return true;
    },
    // Esc wie die Rücktaste: ein Punkt zurück (Benutzer, 2026-10-23). Erst
    // ohne Punkt ist der Befehl zu Ende.
    zurueck(a) {
      if (!this.punkte.length) return false;
      return this.rueckschritt(a);
    },
    rueckschritt(a) {
      this.punkte.pop();
      a.eingabe.bezug = this.punkte.at(-1)?.p || null;
      return true;
    },
    // Die gesetzten Ecken fangen den Zeiger -- auch die erste, an der das
    // Polygon schliesst.
    fangpunkte() {
      return this.punkte;
    },
  };
}

/**
 * Ein Umriss, der als Rechteck aus zwei Ecken beginnt -- G wechselt zu Ecke
 * um Ecke: die Wand aus Mauerwerk, das Suchraster der Böschung. Als Fabrik
 * für das Feld `befehl` eines Werkzeugs (cad_fenster.js).
 */
export const rechteckBefehl = (werkzeug) => () => ({
  ...polygonBefehl(werkzeug), rechteck: true,
  hinweis: t('Esc oder Rücktaste nimmt den letzten Punkt zurück · G wechselt zwischen Rechteck und Ecke um Ecke'),
});

/**
 * Ein offener Linienzug, Punkt um Punkt -- Enter beendet ihn ab zwei
 * Punkten, ebenso ein Klick auf seinen letzten Punkt. Angelegt wird er wie
 * ein Umriss, nur ohne Schluss (`zugAnlegen` des Adapters): die Böschung
 * zeichnet so ihre Schichten und ihr Grundwasser.
 */
export function linienzugBefehl(werkzeug) {
  return {
    name: werkzeug,
    neu: werkzeug,
    hinweis: t('Enter oder ein Klick auf den letzten Punkt beendet den Linienzug · '
      + 'Esc oder Rücktaste nimmt den letzten Punkt zurück'),
    punkte: [],
    frage(a) {
      const n = this.punkte.length;
      if (!n) return t('{was}: erster Punkt', { was: a.adapter.neuText(a, werkzeug) });
      return n < 2 ? t('Punkt {n}', { n: n + 1 }) : t('Punkt {n} – oder Enter beendet', { n: n + 1 });
    },
    punkt(a, erg) {
      const letzter = this.punkte.at(-1);
      if (letzter && abstand(letzter.p, erg.p) <= 1e-9) {
        this.beenden(a);
        return;
      }
      this.punkte.push(erg);
      a.eingabe.bezug = erg.p;
    },
    beenden(a) {
      if (this.punkte.length < 2) return;
      const punkte = this.punkte;
      this.punkte = [];
      let neu = null;
      a.aendern((z) => {
        const knoten = punkte.map((erg) => knotenFuer(a, z, erg));
        neu = a.adapter.zugAnlegen(a, z, knoten, werkzeug);
      }, { auswahl: () => [neu] });
    },
    vorschau(a, g) {
      const f = a.zeiger?.fang;
      const punkte = this.punkte.map((x) => x.p);
      if (!punkte.length) return;
      g.append(svgEl('path', { d: pfad(a.v, f ? [...punkte, f.p] : punkte, false), class: 'cad-entwurf cad-offen' }));
      for (const p of punkte) {
        const [x, y] = nachBild(a.v, p);
        g.append(svgEl('circle', { cx: x, cy: y, r: 3, class: 'cad-entwurfpunkt' }));
      }
      if (f) streckenzettel(a, g, punkte.at(-1), f.p);
    },
    enter(a) {
      if (this.punkte.length < 2) return false;
      this.beenden(a);
      return true;
    },
    zurueck(a) {
      if (!this.punkte.length) return false;
      return this.rueckschritt(a);
    },
    rueckschritt(a) {
      this.punkte.pop();
      a.eingabe.bezug = this.punkte.at(-1)?.p || null;
      return true;
    },
    fangpunkte() {
      return this.punkte;
    },
  };
}

// ===========================================================================
// Verschieben und Kopieren -- ein Vektor vom Startpunkt zum Ziel
// ===========================================================================

/**
 * Was eine Auswahl bewegt, um es verschoben vorzuzeigen: je betroffenes
 * Element seine Ecken, `[p, mit]` -- `mit`, wenn die Ecke mitkommt. Ein
 * Element, von dem nur eine Ecke gewählt ist, zeigt sich so gedehnt. Beim
 * Kopieren nur, was ganz gewählt ist: einzelne Ecken kopiert es nicht. In
 * einer verbundenen Zeichnung kommt jede Ecke an einem bewegten Knoten mit --
 * die Stäbe daneben dehnen sich.
 */
function auswahlGeometrie(a, nurGanze) {
  const z = a.adapter.zeichnung();
  const m = a.modell;
  const lagen = m.lagen(z);
  const formen = [];
  const bewegt = m.verbunden && !nurGanze ? m.bewegteKnoten(z, a.auswahl) : null;
  for (const { art, e } of m.elemente(z)) {
    const ganz = a.auswahl.has(e.kennung);
    if (nurGanze && !ganz) continue;
    const ecken = m.verweise(art, e).map((k, i) => [lagen.get(k), bewegt ? bewegt.has(k) : (ganz
      || a.auswahl.has(art.form === 'punkt' ? e.kennung : eckeSchluessel(e.kennung, i)))]);
    if (ecken.some(([p]) => !p) || !ecken.some(([, mit]) => mit)) continue;
    // Ein Punkt mit Fläche, wie ein Stahlprofil: sein Umriss geht mit.
    const teile = teileVon(a, art, e);
    if (teile) formen.push(...teile.map((teil) => ({ form: 'flaeche', ecken: teil.map((p) => [p, true]) })));
    else formen.push({ form: art.form, ecken });
  }
  for (const k of z.knoten || []) {
    if (a.auswahl.has(k.kennung)) formen.push({ form: 'punkt', ecken: [[m.lage(k), true]] });
  }
  return formen;
}

/**
 * Wo der zuletzt angeklickte Knoten liegt -- oder null, wenn keiner
 * angeklickt ist oder es ihn nicht mehr gibt.
 */
function ankerLage(a) {
  if (!a.anker) return null;
  return a.modell.lagen(a.adapter.zeichnung()).get(a.anker) || null;
}

/**
 * Verschieben oder Kopieren. Der Vektor beginnt am zuletzt angeklickten
 * Knoten, und der ist zugleich Bezugspunkt: getippte Δ sind die Verschiebung
 * selbst. Mit D wählt man einen anderen Startpunkt; Esc kehrt von dort zum
 * angeklickten zurück. Ist keiner angeklickt -- etwa nach einem Rahmen --,
 * fragt der Befehl zuerst nach dem Startpunkt.
 */
function bewegungsBefehl(kopie) {
  return {
    name: kopie ? 'kopieren' : 'verschieben',
    kopie,
    basis: null,
    /** Der Startpunkt ohne Zutun: der zuletzt angeklickte Knoten. */
    vorgabe: null,
    anzahl: 1,
    hinweis: t('D anderer Startpunkt'),
    tasten: [{
      taste: 'd', zeichen: 'D', titel: t('Anderer Startpunkt (D)'),
      an: (befehl) => !befehl.basis,
      tun: (a, befehl) => { befehl.basis = null; },
    }],
    start(a) {
      this.vorgabe = ankerLage(a);
      this.basisSetzen(a, this.vorgabe);
    },
    basisSetzen(a, p) {
      this.basis = p;
      if (p) a.eingabe.bezug = p;
    },
    frage(a) {
      if (kopie) return this.basis ? t('Kopieren: Zielpunkt') : t('Kopieren: Startpunkt');
      return this.basis ? t('Verschieben: Zielpunkt') : t('Verschieben: Startpunkt');
    },
    punkt(a, erg) {
      if (!this.basis) {
        this.basisSetzen(a, erg.p);
        return;
      }
      const d = minus(erg.p, this.basis);
      const auswahl = new Set(a.auswahl);
      let ergebnis = null;
      a.aendern((z) => {
        if (kopie) {
          ergebnis = a.modell.kopieren(z, auswahl, d, Math.max(1, Math.round(this.anzahl) || 1));
        } else {
          a.modell.verschieben(z, auswahl, d);
          ergebnis = [...auswahl];
        }
      }, { auswahl: () => ergebnis });
      this.basis = null;
      a.eingabe.bezug = erg.p;
      a.ende();
    },
    vorschau(a, g) {
      const f = a.zeiger?.fang;
      if (!this.basis || !f) return;
      const d = minus(f.p, this.basis);
      const formen = auswahlGeometrie(a, kopie);
      const n = kopie ? Math.max(1, Math.round(this.anzahl) || 1) : 1;
      for (let i = 1; i <= n; i += 1) {
        const schieben = ([p, mit]) => (mit ? entlang(p, d, i) : p);
        for (const { form, ecken } of formen) {
          if (form === 'punkt') {
            const [x, y] = nachBild(a.v, schieben(ecken[0]));
            g.append(svgEl('circle', { cx: x, cy: y, r: 3.5, class: 'cad-verschoben' }));
          } else {
            const d = pfad(a.v, ecken.map(schieben), form === 'flaeche');
            g.append(svgEl('path', { d, class: 'cad-verschoben' }));
          }
        }
      }
      g.append(svgEl('path', { d: pfad(a.v, [this.basis, f.p], false), class: 'cad-vektor' }));
      streckenzettel(a, g, this.basis, f.p);
    },
    enter: () => false,
    // Esc: ein selbst gewählter Startpunkt geht zurück auf den angeklickten
    // Knoten; steht der Vektor schon dort, ist der Befehl zu Ende.
    zurueck(a) {
      if (this.basis === this.vorgabe) return false;
      this.basisSetzen(a, this.vorgabe);
      return true;
    },
  };
}

export const verschiebenBefehl = () => bewegungsBefehl(false);
export const kopierenBefehl = () => bewegungsBefehl(true);

// ===========================================================================
// Knoten einfügen -- in eine Kante der gewählten Fläche oder Linie
// ===========================================================================

/**
 * Die Kante des Elements `kennung`, die `p` im Bild am nächsten liegt: ihr
 * Index und der Punkt auf ihr. Bei einer Linie ist es die Linie selbst.
 */
function naechsteKante(a, z, kennung, p) {
  const da = a.modell.verzeichnis(z).get(kennung);
  if (!da?.art) return null;
  const lagen = a.modell.lagen(z);
  const orte = a.modell.verweise(da.art, da.e).map((k) => lagen.get(k));
  if (orte.some((x) => !x)) return null;
  const kanten = streckenVon(da.art.form, orte);
  const bild = nachBild(a.v, p);
  let beste = null;
  kanten.forEach(([s, ende], i) => {
    const { q: imBild, t: anteil } = aufStrecke(bild, nachBild(a.v, s), nachBild(a.v, ende));
    const d = abstand(bild, imBild);
    if (!beste || d < beste.d) beste = { i, q: entlang(s, minus(ende, s), anteil), d, s, t: ende };
  });
  return { ...beste, ...da };
}

export function knotenEinfuegenBefehl(kennung) {
  return {
    name: 'einfuegen',
    frage: () => t('Knoten einfügen: Punkt auf der Kante'),
    hinweis: t('Ein Punkt neben der Kante kommt senkrecht auf sie'),
    punkt(a, erg) {
      // Eine Linie teilt der Adapter, wenn er es selbst tun will.
      const kante = naechsteKante(a, a.adapter.zeichnung(), kennung, erg.p);
      if (kante?.art.form === 'linie' && a.adapter.linieTeilen) {
        a.adapter.linieTeilen(a, kennung, kante.q);
        a.ende();
        return;
      }
      let neu = null;
      a.aendern((z) => {
        const k = naechsteKante(a, z, kennung, erg.p);
        if (!k) return;
        if (k.art.form === 'linie') neu = a.modell.linieTeilen(z, k.art, k.e, k.q);
        else a.modell.eckeEinfuegen(z, k.e, k.i, k.q);
      }, { auswahl: () => [kennung, neu] });
      a.ende();
    },
    vorschau(a, g) {
      const f = a.zeiger?.fang;
      if (!f) return;
      const k = naechsteKante(a, a.adapter.zeichnung(), kennung, f.p);
      if (!k) return;
      g.append(svgEl('path', { d: pfad(a.v, [k.s, k.t], false), class: 'cad-streckenwahl' }));
      const [x, y] = nachBild(a.v, k.q);
      g.append(svgEl('circle', { cx: x, cy: y, r: 4, class: 'cad-entwurfpunkt' }));
    },
    enter: () => false,
    zurueck: () => false,
  };
}
