/**
 * diagramm.js -- die Kurve eines Werkstoffgesetzes und die Hilfe, Beschriftungen
 * zu entzerren.
 *
 * Zeichnet die σ-ε-Linie, die der Rechenkern liefert -- wo es eine gibt, mit
 * einer zweiten Linie daneben: beim Beton dem Spannungsblock, beim Holz dem
 * Druck elastisch-plastisch. Die Bilder einer Platte -- Querschnitt,
 * M-N-Interaktionsdiagramm, M-V- und Neigungskurven -- stehen in
 * platte_bilder.js; bis 2026-11-10 standen sie hier, in einer Datei von fast
 * tausend Zeilen.
 *
 * Es wird nichts nachgerechnet: sämtliche Koordinaten kommen aus der Lösung.
 */

import { achsenkreuz, legende, NR, strich } from './achsen.js';
import { hakenSchalter } from './bausteine.js';
import { el, stilfarbe, svgEl } from './dom.js';
import { t } from './sprache.js';


/**
 * Schiebt Beschriftungen so weit auseinander, dass sie sich nicht überdecken.
 *
 * Vier Bewehrungslagen liegen nahe beieinander, teils in derselben Höhe
 * (Grundbewehrung und Zulage) -- ohne Entzerrung liegen die Zettel übereinander
 * und sind unlesbar.
 *
 * Zuerst wird von oben nach unten aufgeschoben, danach, falls unten der Platz
 * ausgeht, alles gemeinsam so weit angehoben, wie es noch reicht. Damit bleibt
 * die Reihenfolge erhalten, und das ist wichtiger als die genaue Höhe: welche
 * Lage gemeint ist, zeigt ohnehin der Anschlussstrich.
 *
 * @param {Array<{soll: number}>} zettel  zu platzierende Beschriftungen
 * @param {number} abstand                kleinster Abstand in Bildpunkten
 */
export function beschriftungenEntzerren(zettel, abstand, oben, unten) {
  const sortiert = [...zettel].sort((a, b) => a.soll - b.soll);

  let letzte = -Infinity;
  for (const z of sortiert) {
    z.y = Math.max(z.soll, letzte + abstand, oben);
    letzte = z.y;
  }

  const ueberstand = letzte - unten;
  if (ueberstand > 0) {
    // Nach oben zurückschieben, aber nur so weit, wie oben Platz bleibt.
    const luft = sortiert[0].y - oben;
    const schub = Math.min(ueberstand, Math.max(luft, 0));
    for (const z of sortiert) z.y -= schub;
  }
  return sortiert;
}

/**
 * Zeichnet eine Spannungs-Dehnungs-Beziehung.
 *
 * Die Punktfolge kommt fertig aus dem Rechenkern und stammt aus demselben
 * Werkstoffgesetz, das auch die Querschnittsintegration verwendet -- die Kurve
 * zeigt also, womit tatsächlich gerechnet wurde, und nicht eine nachgebaute
 * Fassung.
 *
 * Vorzeichen wie überall: Zug positiv. Der Beton liegt damit im dritten
 * Quadranten, der Stahl spannt sich über beide. Die Achsen laufen deshalb
 * durch den Nullpunkt.
 */
export function kurveZeichnen(gesetz, { zeigeZweite = true, beiUmschalten } = {}) {
  // Die zweite Linie in der Farbe der Kurve: grün, wie für den Spannungsblock verlangt.
  const zweiteFarbe = stilfarbe('kurve');
  const punkte = gesetz.punkte || [];
  if (!punkte.length) return el('div.leer', { text: t('Keine Kurve vorhanden.') });

  // Die zweite Linie gehört ins Bild, wenn sie gezeigt wird: beim Holz reicht
  // sie weiter als die erste, bis ε_cu.
  const zweite = (gesetz.zweite && zeigeZweite) ? gesetz.zweite.punkte : [];
  const eps = [...punkte, ...zweite].map((p) => p.eps);
  const sig = [...punkte, ...zweite].map((p) => p.sigma);
  // Der Nullpunkt gehört immer ins Bild, sonst hängt die Kurve im Nichts.
  const spanne = (werte, luft = 0.08) => {
    const min = Math.min(0, ...werte);
    const max = Math.max(0, ...werte);
    const d = (max - min) || 1;
    return [min - d * luft, max + d * luft];
  };

  const { svg, daten, x, y } = achsenkreuz({
    breite: 560, hoehe: 360, rand: { oben: 18, rechts: 22, unten: 40, links: 68 },
    attribute: { class: 'mn', xmlns: NR, role: 'img', 'aria-label': gesetz.titel },
    x: {
      bereich: spanne(eps), teilung: { ziel: 6, format: (v) => Number(v.toFixed(2)) },
      null: true, titel: gesetz.x_titel,
    },
    y: { bereich: spanne(sig), teilung: { ziel: 6 }, null: true, titel: gesetz.y_titel },
  });

  // Die zweite Linie, wenn der Kern eine liefert und sie gezeigt wird -- unter
  // der Kurve: beim Holz deckt sie sich bis f_c,0,d mit ihr.
  if (zweite.length) {
    daten.append(svgEl('polyline', {
      points: zweite.map((p) => `${x(p.eps).toFixed(2)},${y(p.sigma).toFixed(2)}`).join(' '),
      fill: 'none', stroke: zweiteFarbe, 'stroke-width': 2,
      'stroke-linejoin': 'miter', 'stroke-linecap': 'butt',
    }));
  }

  // Kurve
  daten.append(svgEl('polyline', {
    points: punkte.map((p) => `${x(p.eps).toFixed(2)},${y(p.sigma).toFixed(2)}`).join(' '),
    fill: 'none', stroke: stilfarbe('blau'), 'stroke-width': 2.2,
    'stroke-linejoin': 'round', 'stroke-linecap': 'round',
  }));

  // Marken für die Grenzdehnungen
  for (const marke of gesetz.marken || []) {
    daten.append(svgEl('line', {
      x1: x(marke.eps), y1: y(0), x2: x(marke.eps), y2: y(marke.sigma),
      stroke: stilfarbe('schrift-zart'), 'stroke-width': 1, 'stroke-dasharray': '3 3',
    }));
    daten.append(svgEl('circle', {
      cx: x(marke.eps), cy: y(marke.sigma), r: 3.2,
      fill: stilfarbe('flaeche'), stroke: stilfarbe('blau'), 'stroke-width': 1.6,
    }));
    const schrift = svgEl('text', {
      x: x(marke.eps), y: y(marke.sigma) + (marke.sigma < 0 ? 15 : -8),
      'text-anchor': 'middle', 'font-size': 10.5, fill: stilfarbe('blau-tief'), 'font-weight': 600,
    });
    schrift.textContent = marke.text;
    daten.append(schrift);
  }

  if (!gesetz.zweite) return el('div.diagramm-huelle', {}, [svg]);

  // Ein Schalter, kein Haken (Benutzer, 2026-11-19) -- und darum kein
  // «label» um ihn: ein Klick auf den Text löste ihn sonst aus.
  const schalter = el('span.kurvenschalter', {
    title: gesetz.zweite.beschreibung || '',
  }, [
    hakenSchalter(zeigeZweite, (an) => beiUmschalten?.(an), gesetz.zweite.titel),
    strich(zweiteFarbe, { breite: 2 }),
    el('span', { text: gesetz.zweite.titel }),
  ]);

  return el('div.diagramm-huelle', {}, [
    svg,
    legende([
      [strich(stilfarbe('blau')), gesetz.titel],
      schalter,
      zeigeZweite && gesetz.zweite.beschreibung
        ? el('span', {
          text: gesetz.zweite.beschreibung,
          style: { color: 'var(--schrift-zart)' },
        })
        : null,
    ]),
  ]);
}

