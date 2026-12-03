/**
 * cad_auswahl.js -- was der Zeiger trifft, und wie eine Auswahl entsteht.
 *
 * Gezogen wird nichts: ein Element wählt man aus und verschiebt es danach
 * mit einem Befehl, mit Startpunkt und Ziel. Wer eine Ecke an eine bestimmte
 * Stelle will, tippt sie in die Seitenleiste.
 *
 *   Klick              wählt, was unter dem Zeiger liegt: eine Ecke vor
 *                      Punkten vor Linien vor Flächen, die kleinste zuerst.
 *                      Liegen Ecken aufeinander, immer nur eine (`treffer`)
 *   noch ein Klick     an derselben Stelle: das nächste darunter
 *   Shift+Klick        nimmt dazu oder weg
 *   Rahmen ziehen      nach rechts: was ganz drin liegt, und jede Ecke im
 *                      Rahmen; nach links: auch, was er schneidet (wie in
 *                      AxisVM und AutoCAD)
 *
 * Trifft ein Klick einen Knoten -- eine Ecke, einen Stab, einen freien
 * Knoten --, merkt sich das Fenster ihn (`a.anker`): beim Verschieben und
 * Kopieren beginnt der Vektor dort. Ein Rahmen und das Abwählen vergessen ihn.
 *
 * In einer verbundenen Zeichnung (`a.einstellung.verbunden`, ein Rahmen)
 * gibt es keine Ecken: an einem Knoten wird der Knoten gewählt, und ein
 * Rahmen nimmt die Knoten darin. Was der Adapter nicht wählbar nennt
 * (`waehlbar`), trifft weder Klick noch Rahmen.
 *
 * Getroffen wird im Bild, in Bildpunkten -- im Raum trifft ein Klick, was
 * man an dieser Stelle sieht, vorne oder hinten.
 *
 * Ein Punkt kann eine Fläche haben -- ein Stahlprofil an seiner Mitte: den
 * Umriss sagt der Adapter (`punktUmriss`). Dann trifft, wählt und zeigt er
 * sich wie eine Fläche, ein Klick in sein Loch trifft ihn nicht; bewegt wird
 * er wie ein Punkt, mit seinem Knoten.
 */

import { nachBild, pfad } from './cad_ansicht.js';
import {
  abstand, auswahlTeil, aufStrecke, flaecheVon, innen, schnitt, streckenVon,
} from './cad_modell.js';
import { NAEHE } from './cad_eingabe.js';
import { el, svgEl } from './dom.js';

/** Die Elemente, um die es gerade geht: die gewählten, und wem eine gewählte Ecke gehört. */
export function imSpiel(a) {
  return new Set([...a.auswahl].map((s) => auswahlTeil(s).kennung));
}

/** Ob ein Schlüssel der Auswahl einen Anhang meint -- eine Last, kein Element. */
export function istAnhang(a, schluessel) {
  return Boolean(a.adapter.anhaenge?.hat(a.adapter.zeichnung(), auswahlTeil(schluessel).kennung));
}

/**
 * Vor dem Verschieben und Kopieren: die Auswahl ohne Anhänge -- sie gehen mit
 * ihrem Element, und eine Last an einem Knoten nähme sonst den Knoten mit.
 * Gibt zurück, ob danach etwas gewählt ist.
 */
export function ohneAnhaenge(a) {
  a.auswahl = new Set([...a.auswahl].filter((s) => !istAnhang(a, s)));
  return a.auswahl.size > 0;
}

/**
 * Die Umrisse eines Punkts mit Fläche in der Zeichnung, der erste aussen,
 * die weiteren Löcher -- sonst null: ein Stab ist ein Kreis (`trefferradius`).
 */
export function teileVon(a, art, e) {
  return (art.form === 'punkt' && a.adapter.punktUmriss?.(a, art, e)) || null;
}

/** Dieselben im Bild, in Bildpunkten -- oder null. */
function bildteile(a, art, e) {
  return teileVon(a, art, e)?.map((teil) => teil.map((p) => nachBild(a.v, p))) || null;
}

/** Wo die Knoten im Bild liegen: Kennung -> [x, y] in Bildpunkten. */
function bildlagen(a, z) {
  return new Map([...a.modell.lagen(z)].map(([k, p]) => [k, nachBild(a.v, p)]));
}

/**
 * Alles unter dem Zeiger, in der Reihenfolge, in der es gewählt wird -- je
 * Eintrag der Schlüssel der Auswahl.
 *
 * Zuerst die Ecken, die nächste Stelle zuerst. Liegen dort mehrere Ecken
 * aufeinander, kommt zuerst die eines Elements, um das es gerade geht (es
 * ist gewählt, oder eine seiner Ecken); sonst nach dem Rang seiner Art, den
 * die App vorgibt (`art.rang`), und innerhalb der Art das zuletzt gezeichnete
 * -- die höchste Nummer. Ein Klick wählt so immer genau eine Ecke; ein
 * zweiter an derselben Stelle die nächste. Danach Punkte, Linien und Flächen
 * unter dem Zeiger, das kleinste zuerst.
 */
export function treffer(a, bild) {
  const z = a.adapter.zeichnung();
  const m = a.modell;
  const waehlbar = (art, e) => a.adapter.waehlbar?.(art, e) ?? true;
  const lagen = bildlagen(a, z);
  const spiel = imSpiel(a);
  const rang = (x) => x.art.rang ?? m.arten.indexOf(x.art);
  const nummer = (x) => Number(String(x.e.kennung).replace(/^\D+/, '')) || 0;
  const vorrang = (p, q) => (Number(spiel.has(q.e.kennung)) - Number(spiel.has(p.e.kennung)))
    || (rang(p) - rang(q)) || (nummer(q) - nummer(p)) || (p.i - q.i);

  const an = new Map();
  for (const x of m.ecken(z)) {
    if (waehlbar(x.art, x.e)) an.set(x.knoten, [...(an.get(x.knoten) || []), x]);
  }
  const liste = [];
  const nahe = (z.knoten || []).map((k) => ({ k, d: abstand(bild, lagen.get(k.kennung)) }))
    .filter((x) => x.d <= NAEHE).sort((p, q) => p.d - q.d);
  for (const { k } of nahe) {
    const ecken = an.get(k.kennung) || [];
    // Ein Knoten, an dem nichts hängt, ist selbst zu wählen -- in einer
    // verbundenen Zeichnung jeder.
    if (!ecken.length || a.einstellung.verbunden) {
      liste.push(k.kennung);
      continue;
    }
    for (const x of [...ecken].sort(vorrang)) if (!liste.includes(x.schluessel)) liste.push(x.schluessel);
  }
  // Die Anhänge der App -- die Pfeile der Lasten: nach den Knoten, vor
  // Punkten, Linien und Flächen, denn sie liegen über ihnen.
  for (const kennung of a.adapter.anhaenge?.treffer(a, bild) || []) {
    if (!liste.includes(kennung)) liste.push(kennung);
  }

  const punkte = [];
  const linien = [];
  const flaechen = [];
  // Der Radius, in dem ein Element trifft -- die App gibt ihn in Einheiten der Zeichnung.
  const radius = (art, e) => Math.max(NAEHE, (a.adapter.trefferradius?.(a, art, e) || 0) * a.v.massstab);
  for (const { art, e } of m.elemente(z)) {
    const orte = m.verweise(art, e).map((k) => lagen.get(k));
    if (orte.some((p) => !p) || !waehlbar(art, e)) continue;
    const teile = bildteile(a, art, e);
    if (art.form === 'punkt' && !teile) {
      const d = abstand(bild, orte[0]);
      if (d <= radius(art, e)) punkte.push({ kennung: e.kennung, d });
    } else if (art.form === 'linie' || art.form === 'zug') {
      // Ein Linienzug trifft wie eine Linie, an seinem nächsten Stück.
      const d = Math.min(...streckenVon(art.form, orte).map(([s, t]) => abstand(bild, aufStrecke(bild, s, t).q)));
      if (d <= radius(art, e)) linien.push({ kennung: e.kennung, d });
    } else {
      // Eine Fläche, auch ein Punkt mit Fläche: getroffen, wo sie Fläche hat, nicht in ihrem Loch.
      const [aussen, ...loecher] = teile || [orte];
      if (aussen.length >= 3 && innen(bild, aussen) && !loecher.some((loch) => innen(bild, loch))) {
        const netto = loecher.reduce((s, loch) => s - Math.abs(flaecheVon(loch)), Math.abs(flaecheVon(aussen)));
        flaechen.push({ kennung: e.kennung, d: netto });
      }
    }
  }
  const nach = (x, y) => x.d - y.d;
  for (const gruppe of [punkte, linien, flaechen]) {
    for (const x of gruppe.sort(nach)) if (!liste.includes(x.kennung)) liste.push(x.kennung);
  }
  return liste;
}

/**
 * Der Knoten, den ein Schlüssel der Auswahl meint -- der Knoten selbst, die
 * Ecke eines Elements oder ein Punkt wie ein Stab. Eine Linie oder Fläche als
 * Ganzes meint keinen: null.
 */
function knotenVon(a, schluessel) {
  if (!schluessel) return null;
  const { kennung, i } = auswahlTeil(schluessel);
  const da = a.modell.verzeichnis(a.adapter.zeichnung()).get(kennung);
  if (!da) return null;
  if (da.art === null) return kennung;
  const verweise = a.modell.verweise(da.art, da.e);
  if (i !== null) return verweise[i] ?? null;
  return da.art.form === 'punkt' ? verweise[0] : null;
}

/** Ein Klick ohne Befehl: wählen, dazunehmen, durchschalten. */
export function klickWaehlen(a, bild, e) {
  const liste = treffer(a, bild);
  const gleicheStelle = a.letzterKlick && abstand(a.letzterKlick.bild, bild) <= 3;
  let ziel = liste[0] || null;
  if (gleicheStelle && liste.length > 1) {
    const vorher = a.letzterKlick.ziel;
    ziel = liste[(liste.indexOf(vorher) + 1) % liste.length];
  }
  a.letzterKlick = { bild, ziel };
  // Ein Shift+Klick ins Leere ändert nichts -- auch nicht, wo der Vektor beginnt.
  if (ziel || !e.shiftKey) a.anker = knotenVon(a, ziel);
  if (e.shiftKey) {
    if (ziel) {
      if (a.auswahl.has(ziel)) {
        a.auswahl.delete(ziel);
      } else {
        a.auswahl.add(ziel);
        // Eine Ecke eines ganz gewählten Elements: nun sind es seine Ecken.
        const { kennung, i } = auswahlTeil(ziel);
        if (i !== null) a.auswahl.delete(kennung);
      }
    }
  } else {
    a.auswahl = new Set(ziel ? [ziel] : []);
  }
}

/** Liegt die Strecke p-q ganz oder teilweise im Rechteck? */
function streckeImRechteck(p, q, [y0, z0, y1, z1], ganz) {
  const drin = (x) => x[0] >= y0 && x[0] <= y1 && x[1] >= z0 && x[1] <= z1;
  if (ganz) return drin(p) && drin(q);
  if (drin(p) || drin(q)) return true;
  const ecken = [[y0, z0], [y1, z0], [y1, z1], [y0, z1]];
  return ecken.some((c, i) => schnitt([p, q], [c, ecken[(i + 1) % 4]]));
}

/**
 * Was ein Rahmen wählt. `start` und `ende` in Bildpunkten: nach rechts
 * gezogen, was ganz drin liegt -- und jede Ecke im Rahmen, auch die, die
 * genau aufeinander liegen. So zieht man die rechte Kante eines
 * Querschnitts samt allem, was dort endet, mit einem Rahmen auf. Nach links
 * gezogen jedes Element, das er schneidet. Dazu freie Knoten im Rahmen.
 * Alles im Bild.
 */
export function rahmenWaehlen(a, start, ende, dazu) {
  const ganz = ende[0] >= start[0];
  const rechteck = [Math.min(start[0], ende[0]), Math.min(start[1], ende[1]),
    Math.max(start[0], ende[0]), Math.max(start[1], ende[1])];
  const z = a.adapter.zeichnung();
  const m = a.modell;
  const lagen = bildlagen(a, z);
  const neu = new Set(dazu ? a.auswahl : []);
  if (!dazu) a.anker = null;
  const ganzDrin = new Set();
  const verbunden = a.einstellung.verbunden;
  for (const { art, e } of m.elemente(z)) {
    const orte = m.verweise(art, e).map((k) => lagen.get(k));
    if (orte.some((x) => !x) || !(a.adapter.waehlbar?.(art, e) ?? true)) continue;
    const teile = bildteile(a, art, e);
    let gewaehlt;
    if (art.form === 'punkt' && !teile) gewaehlt = streckeImRechteck(orte[0], orte[0], rechteck, true);
    else if (art.form === 'linie' || art.form === 'zug') {
      const strecken = streckenVon(art.form, orte);
      gewaehlt = ganz ? strecken.every(([s, t]) => streckeImRechteck(s, t, rechteck, true))
        : strecken.some(([s, t]) => streckeImRechteck(s, t, rechteck, false));
    } else {
      // Eine Fläche, auch ein Punkt mit Fläche: der Rand seines Lochs ist auch Rand.
      const [aussen, ...loecher] = teile || [orte];
      const kanten = (t) => t.map((x, i) => [x, t[(i + 1) % t.length]]);
      const ecke = [rechteck[0], rechteck[1]];
      gewaehlt = ganz ? kanten(aussen).every(([s, t]) => streckeImRechteck(s, t, rechteck, true))
        : [aussen, ...loecher].some((t) => kanten(t).some(([s, q]) => streckeImRechteck(s, q, rechteck, false)))
          || (innen(ecke, aussen) && !loecher.some((loch) => innen(ecke, loch)));
    }
    if (gewaehlt) {
      neu.add(e.kennung);
      ganzDrin.add(e.kennung);
    }
  }
  const drin = (q) => q && streckeImRechteck(q, q, rechteck, true);
  if (ganz && !verbunden) {
    for (const x of m.ecken(z)) {
      if (!ganzDrin.has(x.e.kennung) && drin(lagen.get(x.knoten))) neu.add(x.schluessel);
    }
  }
  // Freie Knoten im Rahmen -- in einer verbundenen Zeichnung jeder.
  const benutzung = m.benutzung(z);
  for (const k of z.knoten || []) {
    if ((verbunden || !benutzung.get(k.kennung)) && drin(lagen.get(k.kennung))) neu.add(k.kennung);
  }
  a.auswahl = neu;
}

/**
 * Die Auswahl, hervorgehoben: über dem Modell, unter dem Zeiger. Eine
 * gewählte Ecke als volles Quadrat, und dünn gestrichelt das Element, dem
 * sie gehört -- so sieht man, wessen Ecke es ist, wo mehrere aufeinander
 * liegen.
 */
export function hervorheben(a, kennungen, klasse) {
  const g = svgEl('g', { class: klasse });
  if (!kennungen.size) return g;
  const z = a.adapter.zeichnung();
  const m = a.modell;
  const lagen = m.lagen(z);
  const quadrat = (p, extra = '') => {
    const [x, y] = nachBild(a.v, p);
    return svgEl('rect', { x: x - 4.5, y: y - 4.5, width: 9, height: 9, class: extra });
  };
  for (const k of z.knoten || []) if (kennungen.has(k.kennung)) g.append(quadrat(m.lage(k)));
  const eigner = new Set();
  for (const x of m.ecken(z)) {
    const p = lagen.get(x.knoten);
    if (!p || x.art.form === 'punkt' || !kennungen.has(x.schluessel)) continue;
    g.append(quadrat(p, 'cad-ecke'));
    eigner.add(x.e.kennung);
  }
  for (const { art, e } of m.elemente(z)) {
    const ganz = kennungen.has(e.kennung);
    if (!ganz && !eigner.has(e.kennung)) continue;
    const orte = m.verweise(art, e).map((k) => lagen.get(k));
    if (orte.some((p) => !p)) continue;
    if (!ganz) {
      g.prepend(svgEl('path', {
        d: pfad(a.v, orte, art.form === 'flaeche'), class: art.form === 'zug' ? 'cad-eigner cad-offen' : 'cad-eigner',
      }));
      continue;
    }
    const teile = teileVon(a, art, e);
    if (teile) {
      g.append(svgEl('path', { d: teile.map((teil) => pfad(a.v, teil)).join(' '), 'fill-rule': 'evenodd' }));
    } else if (art.form === 'punkt') {
      const [x, y] = nachBild(a.v, orte[0]);
      const r = Math.max(5, (a.adapter.trefferradius?.(a, art, e) || 0) * a.v.massstab + 3);
      g.append(svgEl('circle', { cx: x, cy: y, r }));
    } else {
      g.append(svgEl('path', {
        d: pfad(a.v, orte, art.form === 'flaeche'), class: art.form === 'zug' ? 'cad-offen' : '',
      }));
    }
  }
  return g;
}

/** Wo die Auswahl im Bild liegt -- [x0, y0, x1, y1] oder null. */
function auswahlRahmen(a) {
  if (!a.auswahl.size) return null;
  const z = a.adapter.zeichnung();
  const m = a.modell;
  const lagen = m.lagen(z);
  const punkte = [];
  for (const k of z.knoten || []) if (a.auswahl.has(k.kennung)) punkte.push(m.lage(k));
  for (const x of m.ecken(z)) {
    const p = lagen.get(x.knoten);
    if (p && (a.auswahl.has(x.e.kennung) || a.auswahl.has(x.schluessel))) {
      punkte.push(...(teileVon(a, x.art, x.e)?.[0] || [p]));
    }
  }
  const bild = punkte.map((p) => nachBild(a.v, p));
  // Gewählte Anhänge liegen dort, wo die App sie zeichnet.
  const anhaenge = a.adapter.anhaenge?.rahmen?.(a);
  if (anhaenge) bild.push([anhaenge[0], anhaenge[1]], [anhaenge[2], anhaenge[3]]);
  if (!bild.length) return null;
  const xs = bild.map((p) => p[0]);
  const ys = bild.map((p) => p[1]);
  return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)];
}

/**
 * Die kleine Leiste neben der Auswahl: nur, was für sie geht. Steht oben
 * rechts an der Auswahl, im Bild gehalten.
 */
export function leisteZeichnen(a) {
  const ziel = a.teile.leiste;
  const r = a.befehl ? null : auswahlRahmen(a);
  if (!r) {
    ziel.hidden = true;
    return;
  }
  // Neu gebaut nur, wenn sich Zeichnung oder Auswahl geändert haben -- beim
  // Verschieben der Ansicht wandert die Leiste bloss mit.
  const schluessel = JSON.stringify([a.version, [...a.auswahl]]);
  if (ziel.dataset.schluessel !== schluessel) {
    ziel.dataset.schluessel = schluessel;
    ziel.replaceChildren(...a.aktionen().map((x) => el('button.cad-aktion', {
      type: 'button', title: x.titel || x.text,
      on: { click: (e) => { e.preventDefault(); x.tun(); } },
    }, [el('span.cad-aktionszeichen', { text: x.zeichen }), el('span', { text: x.text }),
      x.taste ? el('kbd', { text: x.taste }) : null])));
  }
  ziel.hidden = false;
  const breite = ziel.offsetWidth || 260;
  const hoehe = ziel.offsetHeight || 30;
  let x = r[2] + 12;
  let y = r[1] - hoehe - 8;
  if (y < 4) y = r[3] + 10;
  if (x + breite > a.v.breite - 4) x = Math.max(4, r[0] - breite - 12);
  y = Math.min(Math.max(4, y), a.v.hoehe - hoehe - 4);
  ziel.style.left = `${Math.round(x)}px`;
  ziel.style.top = `${Math.round(y)}px`;
}
