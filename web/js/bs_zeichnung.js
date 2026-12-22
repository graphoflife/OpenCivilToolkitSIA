/**
 * bs_zeichnung.js -- das Zeichenfenster eines Balkensystems: der Adapter.
 *
 * Gezeichnet werden Knoten und Linien, in Metern -- in der Ebene x nach
 * rechts und z nach oben, im Raum mit x, y und z, aus einer Richtung, die
 * sich drehen lässt (cad_raum.js). Welche Achsen ein System hat und was sich
 * an ihm wählen lässt, sagt sein Katalog (bs_teile.js); der Code ist für
 * beide Arten derselbe. Eine Linie ist ein Stab, sobald sie einen
 * Querschnitt hat; daneben kann sie ein Linienlager sein, quer und längs
 * (die Bettung, im Fenster eingeklappt). Lager sind eigene Einträge an einem
 * Knoten -- so überstehen sie das Zusammenführen von Knoten --, gewählt wird
 * aber der Knoten.
 *
 * Die Seitenleiste mit den Feldern des Gewählten steht in
 * `bs_eigenschaften.js`, was beide brauchen in `bs_teile.js`: auch der
 * Lastfall, den das Fenster zeigt, und die Antwort des Kerns.
 *
 * ZUGSEITE:
 * Die gestrichelte Faser liegt, wohin z des Stabs zeigt. Die Achsen jeder
 * Linie legt der Kern, eben und im Raum, und schickt sie mit seiner Antwort
 * (`a.bs.achsen`); bis sie da ist, fehlen einer neuen Linie die Faser und
 * die Lasten quer. Wohin eine neue Linie läuft, sagt der Katalog
 * (`laufrichtungen`): in der Ebene nach rechts, eine senkrechte nach unten
 * -- so liegt ihre Zugseite unten bzw. links (Benutzer, 2026-10-24). Der
 * Schalter «Zugseite» im Fenster kehrt die Linie um, wie «Umkehren»; im
 * Raum dreht der Winkel β die Faser.
 *
 * LASTEN:
 * Jede Last ist für sich zu wählen und zu löschen, ein Anhang des
 * Zeichenfensters (`anhaenge`): ein Klick auf ihren Pfeil, ihr Band oder ihre
 * Zahl (Benutzer, 2026-10-23). Angelegt wird sie mit dem Werkzeug «Last» --
 * ein Klick auf eine Linie, eine Einzellast oder ein Moment auch an einen
 * Knoten; eine Einzellast auf einer Linie steht dort, wo geklickt wurde, in
 * % der Linie. Gezeigt werden die Lasten des gewählten Lastfalls -- im Raum
 * eine Kraft, die fast auf den Betrachter zeigt, als Kreis, ein Moment als
 * Pfeil mit zwei Spitzen (bs_symbole.js). Die Lasten
 * auf einem Stab stehen an seiner Linie und gehen mit ihr, wenn sie kopiert,
 * geteilt oder gelöscht wird; die an einem Knoten sind eigene Einträge an
 * ihm.
 *
 * VERBUNDEN:
 * Ein Rahmen hängt an seinen Knoten (`verbunden` im Zeichenfenster): ein
 * Klick an einem Knoten wählt den Knoten, ein verschobener Stab nimmt seine
 * Knoten mit, und die Stäbe daneben bleiben angeschlossen.
 *
 * WAS HIER GERECHNET WIRD -- UND WAS NICHT:
 * Nichts, was in die Rechnung geht. Teilen und Umkehren schickt die Linie an
 * den Kern (Anfrage `balkensystem_bearbeiten`): dabei entstehen Lastwerte --
 * der Wert einer Trapezlast am Schnitt, gespiegelte Stellen. Die Meldungen,
 * die Knoten ohne Drehsteifigkeit und was sich bewegt, wenn das System
 * beweglich ist, kommen vom Kern (Anfrage `zeichnung`) und gelten
 * nur, solange die Zeichnung dieselbe ist, nach der gefragt wurde. Gezeichnet
 * wird hier -- auch die Länge eines Lastpfeils, die nur dem Auge dient.
 */

import { api } from './api.js';
import {
  eigenschaften, neuEigenschaften, vorgabeMaterial, vorgabeQuerschnitt,
} from './bs_eigenschaften.js';
import { nachBild, umrissVon, zahlText } from './cad_ansicht.js';
import {
  cadApp, cadBereichMitListe, frischeAntwort, meldungenJe, teilname,
} from './cad_app.js';
import { NAEHE } from './cad_eingabe.js';
import {
  KOORDINATEN, abstand, aufStrecke, einheit, innen, minus, skalar,
} from './cad_modell.js';
import {
  GROESSE, faserSymbol, gelenkSymbol, imBild, kraft, kraftband, lagerSymbol, linienlagerSymbol,
  moment, momentband, raumlagerSymbol, unbestimmtSymbol,
} from './bs_symbole.js';
import {
  elemente, istStab, knotenlastart, lagertext, lastart, lastrichtung, lastVon, mitQuerschnitt, naechsteLast,
  systemart, systemkatalog, systemliste, werkzeuglastart,
} from './bs_teile.js';
import { KOORDINATEN_GENAU, zahlen } from './bs_zahlen.js';
import { el, melden, mitTitel, svgEl, wegDurch } from './dom.js';
import { aktiverLastfall, lastfallFuerNeue, lastfallLeiste } from './lastfaelle.js';
import { t } from './sprache.js';
import { ausGebaeude, genommen } from './sw_last.js';
import { ausVorlage, eintragVon, kernAntwort } from './zustand.js';

/** So hoch ist das Band einer Last aus Schnee und Wind, solange sie keinen Wert hat, px. */
const OHNE_WERT = 12;

/** Meter statt Millimeter, zwei Werkzeuge, ein Rahmen hängt an seinen Knoten. */
const EINSTELLUNG = {
  werkzeuge: [
    { name: 'linie', text: t('Linie'), zeichen: 'cad-linie', taste: 'l', form: 'linie',
      titel: t('Linie – ein Stab, sobald sie einen Querschnitt hat') },
    { name: 'knoten', text: t('Knoten'), zeichen: 'cad-knoten', taste: 'k', form: 'knoten' },
    { name: 'last', text: t('Last'), zeichen: 'cad-last', taste: 'q', form: 'anhang',
      titel: t('Last – auf eine Linie klicken, eine Einzellast oder ein Moment auch an einen Knoten') },
  ],
  einheit: 'm',
  raster: { stufen: [0.05, 0.1, 0.25, 0.5, 1, 2], vorgabe: 0.5 },
  stellen: 3,
  massstab: [0.2, 20000],
  verbunden: true,
};

/**
 * Das Balkensystem analytisch: Lagen in Vielfachen von L, als Bruch
 * gespeichert (bs_zahlen.js), das Raster in Achteln bis Ganzen -- jede Linie
 * ist ein Stab, mit 1 · EI und 1 · EA.
 */
const EINSTELLUNG_GENAU = {
  ...EINSTELLUNG,
  werkzeuge: [
    { name: 'linie', text: t('Stab'), zeichen: 'cad-linie', taste: 'l', form: 'linie',
      titel: t('Stab – mit 1 · EI und 1 · EA, zu ändern, wenn er gewählt ist') },
    ...EINSTELLUNG.werkzeuge.slice(1),
  ],
  einheit: 'L',
  raster: { stufen: [1 / 8, 1 / 6, 1 / 4, 1 / 3, 1 / 2, 1], vorgabe: 1 / 2 },
  koordinaten: KOORDINATEN_GENAU,
};

// ===========================================================================
// Das Fenster eines Systems
// ===========================================================================

/** Das Zeichenfenster eines Systems, samt der Liste darunter. Die Tafel ruft das bei jedem Neubau. */
export function zeichenbereich(system, listeBauen) {
  const a = fensterVon(system.kennung);
  const bereich = cadBereichMitListe(a, listeBauen);
  lastfallLeiste(a, a.bs, a.bs.lastfallHuelle);
  return bereich;
}

/**
 * Die Zeichenfenster der Systeme, je Kennung eines (cad_app.js) -- eben und
 * im Raum: die Kennungen beider Arten sind verschieden. Was das System an
 * der Ansicht braucht -- Art, Vorgaben, Lastfall, die Achsen der Linien --,
 * hängt als `a.bs` am Fenster.
 */
const fensterVon = cadApp('bs', adapter, (a) => { a.bs = a.adapter.bs; });

// ===========================================================================
// Der Adapter
// ===========================================================================

/**
 * Was die Werkzeuge als Nächstes anlegen. Querschnitt und Material einer
 * Linie: noch keiner gewählt heisst der erste des Systems
 * (`vorgabeQuerschnitt`, `vorgabeMaterial`) -- auch einer, der erst nach dem
 * Öffnen des Fensters dazukommt. «– kein Stab –» ist eine Wahl, kein Rest.
 * Eine Last beginnt wie die Vorlage des Kerns; bis 2026-12-11 standen ihre
 * Art, Richtung und Werte hier noch einmal.
 */
function vorgabenNeu(klassen) {
  return {
    linie: {
      querschnitt: null,
      material: '',
    },
    last: ausVorlage(klassen.stablast),
  };
}

/**
 * Was der Adapter eines Systems über die gemeinsame Grundlage hinaus weiss
 * (cad_app.js). `klassen`: unter welchem Namen die Vorlagen seiner Teile
 * stehen; `achsen`: je Linie ihre Achsen vom Kern. Ob es im Raum liegt, weiss
 * das Fenster (`a.raum`, cad_raum.js); bis 2026-12-11 führte er es noch einmal.
 * Von der Zeichnung, die das Fenster beim Kern holt, nimmt er die
 * Übersicht; die Achsen gelten, bis die nächste Antwort neue bringt -- auch wenn sich
 * die Zeichnung inzwischen geändert hat: so springt die Faser nicht bei
 * jeder Eingabe weg und wieder her.
 */
function adapter(kennung) {
  const art = systemart(kennung);
  const klassen = systemkatalog(art, 'klassen');
  const bs = {
    kennung, art, klassen, vorgaben: vorgabenNeu(klassen), lastfall: null, achsen: {},
  };
  const achsen = systemkatalog(art, 'achsen');
  const einstellung = zahlen(art).genau ? EINSTELLUNG_GENAU : EINSTELLUNG;
  return {
    bs,
    einstellung,
    achsen,
    arten: elemente(art),
    leisteZusatz: () => {
      bs.lastfallHuelle = el('span.bs-lastfallwahl');
      return bs.lastfallHuelle;
    },
    name: elementname,
    neuText,
    punktAnlegen: () => null,
    linieAnlegen,
    anhangAnlegen: lastAnlegen,
    anhangFrage: lastFrage,
    zeichnen,
    waehlbar: (art) => art.liste === 'linien',
    anhaenge: {
      hat: (z, kennung) => Boolean(z && lastVon(z, kennung)),
      treffer: lastenGetroffen,
      // Knotenlasten sind Elemente des Fensters, die löscht es selbst.
      loeschen: (z, weg) => {
        for (const l of z.linien) l.lasten = l.lasten.filter((x) => !weg.has(x.kennung));
      },
      rahmen: lastenRahmen,
    },
    umriss: () => umriss(eintragVon(kennung), achsen, einstellung.koordinaten),
    nehmen: (_, { zeichnung }) => {
      if (zeichnung.achsen) bs.achsen = zeichnung.achsen;
      // Im System analytisch je Linie ihre Länge, genau: «√2·L».
      if (zeichnung.laengen) bs.laengen = zeichnung.laengen;
      return { ...zeichnung.uebersicht, aus_schnee_wind: zeichnung.aus_schnee_wind };
    },
    eigenschaften,
    neuEigenschaften,
    // Teilen bietet das Fenster nur an, wenn allein Linien gewählt sind.
    teilen: (a, kennungen) => kernBearbeiten(
      a, kennungen.map((linie) => ({ aktion: 'teilen', linie, anteil: 0.5 })), kennungen),
    umkehren: (a, kennungen, auswahlDanach = kennungen) => kernBearbeiten(
      a, [{ aktion: 'umkehren', linien: kennungen }], auswahlDanach),
    // Der Punkt, wie die Zeichnung ihn schriebe -- im System analytisch ein Bruch.
    linieTeilen: (a, linie, p) => kernBearbeiten(
      a, [{ aktion: 'teilen', linie, punkt: p.map(a.modell.koordinaten.schreiben) }], [linie]),
  };
}

/**
 * Wie ein Element heisst: wie jedes Teil einer Zeichnung (`teilname`), eine
 * Linie, die ein Stab ist (`istStab`), aber «Stab». Bis 2026-12-11 erkannte
 * es die Art an Vorsilben, die hier noch einmal standen.
 */
function elementname(a, kennung) {
  const linie = eintragVon(a.bs.kennung)?.linien.find((l) => l.kennung === kennung);
  return linie && istStab(linie) ? t('Stab {stab}', { stab: kennung }) : teilname(a, kennung);
}

function neuText(a, werkzeug) {
  if (werkzeug !== 'linie') return t('Knoten');
  return !mitQuerschnitt(a.bs.art) || vorgabeQuerschnitt(a, a.adapter.zeichnung()) ? t('Stab') : t('Linie');
}

/**
 * Eine neue Linie mit den Vorgaben des Werkzeugs. Sie läuft, wie herum man
 * sie auch zeichnet, in die erste Laufrichtung des Katalogs, auf der sie
 * nicht senkrecht steht -- in der Ebene nach rechts, sonst nach unten, damit
 * ihre Zugseite unten bzw. links liegt. Im Raum hat der Katalog keine: sie
 * läuft, wie sie gezeichnet ist.
 */
function linieAnlegen(a, z, von, bis) {
  const kennung = a.modell.naechsteKennung(z, a.modell.artVon.get('linien').vorsilbe);
  const querschnitt = vorgabeQuerschnitt(a, z);
  const lagen = a.modell.lagen(z);
  const d = minus(lagen.get(bis), lagen.get(von));
  const r = systemkatalog(a.bs.art, 'laufrichtungen')
    .find((x) => Math.abs(skalar(d, x)) > 1e-9 * Math.hypot(...d));
  if (r && skalar(d, r) < 0) [von, bis] = [bis, von];
  const stab = mitQuerschnitt(a.bs.art) ? { querschnitt, material: querschnitt ? vorgabeMaterial(a, z) : '' } : {};
  z.linien.push({ ...ausVorlage(a.bs.klassen.linie), kennung, von, bis, ...stab });
  return kennung;
}

// ===========================================================================
// Lasten
// ===========================================================================

/**
 * Wohin die Last des Werkzeugs gehört: an einen Knoten, auf eine Linie oder
 * beides. An einen Knoten nur, was dort eine Richtung hat: «quer» und
 * «längs» beziehen sich auf einen Stab, die Last kommt dann auf die Linie.
 * Bis 2026-11-19 wurde sie an einem Knoten still «senkrecht». Ein Moment in
 * der Ebene hat keine Richtung -- es dreht um dieselbe Achse wie jedes. Ein
 * Lager, das sich bewegt, gibt es nur an einem Knoten (`zwang`).
 */
function lastZiel(a) {
  const v = a.bs.vorgaben.last;
  const art = werkzeuglastart(a.bs.art, v.art);
  const knoten = art.zwang || (!art.verteilt && (!art.gerichtet
    || systemkatalog(a.bs.art, 'knotenrichtungen').includes(v.richtung)));
  return { art, knoten, linie: !art.zwang };
}

/** Was das Werkzeug «Last» fragt: wohin die gewählte Art gehört. */
function lastFrage(a) {
  const { art, knoten, linie } = lastZiel(a);
  const was = art.beschriftung;
  if (!linie) return t('{was}: auf einen Knoten mit Lager klicken', { was });
  if (!knoten) return t('{was}: auf eine Linie klicken', { was });
  return t('{was}: auf eine Linie oder einen Knoten klicken', { was });
}

/**
 * Eine Last, wo geklickt wurde -- im gewählten Lastfall, nach den Vorgaben
 * des Werkzeugs (:func:`lastZiel`). Eine Einzellast oder ein Moment an einem Knoten, wenn er
 * getroffen ist; sonst auf der nächsten Linie: verteilt auf der ganzen,
 * einzeln dort, wo geklickt wurde. Getroffen wird im Bild, wie beim Wählen:
 * im Raum zählt, was man an der Stelle sieht. Gibt die Kennung zurück, oder
 * null.
 */
function lastAnlegen(a, z, erg) {
  const lf = lastfallFuerNeue(a.bs);
  if (!lf) return null;
  const v = a.bs.vorgaben.last;
  const { art, knoten: amKnoten, linie: aufLinie } = lastZiel(a);
  const lagen = a.modell.lagen(z);
  const bild = (k) => (lagen.get(k) ? nachBild(a.v, lagen.get(k)) : null);
  const geklickt = nachBild(a.v, erg.p);
  if (amKnoten) {
    const knoten = erg.knoten || z.knoten.find((k) => {
      const p = bild(k.kennung);
      return p && abstand(p, geklickt) <= NAEHE;
    })?.kennung;
    if (knoten) {
      const kennung = naechsteLast(a.bs.art, z);
      z.knotenlasten.push({
        ...ausVorlage(a.bs.klassen.knotenlast), kennung, knoten, lastfall: lf,
        art: art.zwang ? art.wert : systemkatalog(a.bs.art, 'knotenlastarten').find((x) => x.auf_stab === v.art).wert,
        richtung: systemkatalog(a.bs.art, 'knotenrichtungen').includes(v.richtung) ? v.richtung : 'senkrecht',
        wert: v.wert_a,
      });
      return kennung;
    }
  }
  if (!aufLinie) {
    melden(t('Ein Lager, das sich verschiebt oder dreht, gehört an einen Knoten – dort klicken.'));
    return null;
  }
  let beste = null;
  for (const l of z.linien) {
    const [p, q] = [bild(l.von), bild(l.bis)];
    if (!p || !q) continue;
    // Im Bild wie in der Zeichnung derselbe Anteil der Linie: die Ansicht ist parallel.
    const { q: fuss, t: anteil } = aufStrecke(geklickt, p, q);
    const d = abstand(fuss, geklickt);
    if (d <= NAEHE && (!beste || d < beste.d)) beste = { l, anteil, d };
  }
  if (!beste) {
    melden(art.verteilt ? t('Eine verteilte Last gehört auf eine Linie – dort klicken.')
      : !amKnoten ? t('Diese Richtung bezieht sich auf einen Stab – auf eine Linie klicken.')
        : t('Auf eine Linie oder einen Knoten klicken.'));
    return null;
  }
  const kennung = naechsteLast(a.bs.art, z);
  beste.l.lasten.push({
    ...ausVorlage(a.bs.klassen.stablast), kennung, lastfall: lf, art: v.art, richtung: v.richtung,
    wert_a: v.wert_a, wert_b: art.verteilt ? v.wert_b : null,
    ...(v.aus ? { aus: structuredClone(v.aus) } : {}),
    // Dort, wo geklickt wurde: in % der Linie auf ein Zehntel, im System
    // analytisch als Bruch der Stablänge (bs_zahlen.js).
    ...(art.verteilt ? {} : { stelle: zahlen(a.bs.art).stelle.aus(beste.anteil) }),
  });
  return kennung;
}

/**
 * Welche Lasten ein Klick trifft, die nächste zuerst: ihre Formen im Bild
 * stehen vom letzten Zeichnen da (`a.bs.lastformen`), dazu ihre Zahl. Ein
 * Band zählt nicht bis an seine Linie heran und ein Pfeil nicht bis an seine
 * Spitze: dort soll ein Klick die Linie oder den Knoten treffen.
 */
function lastenGetroffen(a, bild) {
  const ecke = a.teile.bild.getBoundingClientRect();
  const treffer = [];
  for (const f of a.bs.lastformen || []) {
    let d = f.formen.reduce((m, x) => Math.min(m, formAbstand(x, bild)), Infinity);
    const r = f.text?.isConnected ? f.text.getBoundingClientRect() : null;
    if (r && bild[0] >= r.left - ecke.left - 2 && bild[0] <= r.right - ecke.left + 2
        && bild[1] >= r.top - ecke.top - 2 && bild[1] <= r.bottom - ecke.top + 2) d = 0;
    if (d <= 0) treffer.push({ kennung: f.kennung, d: abstand(bild, f.mitte) });
  }
  return treffer.sort((p, q) => p.d - q.d).map((x) => x.kennung);
}

/** Null, wenn der Bildpunkt die Form trifft -- sonst etwas Positives. */
function formAbstand(form, p) {
  if (form.art === 'band') {
    const [a, b] = form.linie;
    const vonLinie = abstand(p, aufStrecke(p, a, b).q);
    return innen(p, form.punkte) && vonLinie >= 4 ? 0 : 1;
  }
  if (form.art === 'strecke') {
    return abstand(p, aufStrecke(p, form.von, form.bis).q) <= 5 ? 0 : 1;
  }
  // Ein Bogen: auf dem Ring um seinen Mittelpunkt.
  return Math.abs(abstand(p, form.mitte) - form.r) <= 5 ? 0 : 1;
}

/** Wo die gewählten Lasten im Bild liegen -- [x0, y0, x1, y1] oder null. */
function lastenRahmen(a) {
  const ecke = a.teile.bild.getBoundingClientRect();
  const rahmen = (a.bs.lastformen || []).filter((f) => a.auswahl.has(f.kennung) && f.knoten.isConnected)
    .map((f) => f.knoten.getBoundingClientRect());
  if (!rahmen.length) return null;
  return [Math.min(...rahmen.map((r) => r.left)) - ecke.left, Math.min(...rahmen.map((r) => r.top)) - ecke.top,
    Math.max(...rahmen.map((r) => r.right)) - ecke.left, Math.max(...rahmen.map((r) => r.bottom)) - ecke.top];
}

/**
 * Was im Bild sein soll: alle Knoten -- sonst ein Feld von 6 × 4 m, im Raum
 * 6 × 4 × 3 m. Die Lagen liest es, wie die Zeichnung sie schreibt (`koordinaten`).
 */
function umriss(system, achsen, { lesen } = KOORDINATEN) {
  const vorgabe = achsen.length === 3 ? [[0, 0, 0], [6, 4, 3]] : [[0, 0], [6, 4]];
  return umrissVon((system?.knoten || []).map((k) => achsen.map((x) => lesen(k[x]))), vorgabe);
}

// ===========================================================================
// Der Kern
// ===========================================================================

/**
 * Lässt den Kern Linien teilen oder umkehren -- Auftrag für Auftrag, jeder
 * auf dem Ergebnis des vorigen -- und übernimmt das Ergebnis in einem
 * Schritt, den man rückgängig machen kann: die Listen und die Zählung der
 * Kennungen, denn beim Teilen vergibt der Kern eine Linie, einen Knoten und
 * Lasten. Bis 2026-12-10 blieb die Zählung der Seite stehen, und nach dem
 * Löschen der neuen Linie hiess die nächste wieder wie sie. Hat sich das
 * Projekt inzwischen geändert, gilt die Antwort nicht (`kernAntwort`).
 */
function kernBearbeiten(a, auftraege, auswahlDanach = []) {
  if (!auftraege.length) return;
  const kennung = a.bs.kennung;
  const liste = systemliste(a.bs.art);
  const neu = [];
  const bearbeiten = async (projekt) => {
    const kopie = structuredClone(projekt);
    const stelle = kopie[liste].findIndex((x) => x.kennung === kennung);
    for (const auftrag of auftraege) {
      const antwort = await api.balkensystemBearbeiten(kopie, kennung, auftrag);
      kopie[liste][stelle] = antwort.balkensystem;
      neu.push(...antwort.neu);
    }
    return kopie[liste][stelle];
  };
  kernAntwort(bearbeiten).then((fertig) => {
    a.aendern((z) => {
      for (const teil of a.listen) z[teil] = fertig[teil];
      z.vergeben = fertig.vergeben;
    }, { auswahl: () => [...auswahlDanach, ...neu] });
  }).catch((fehler) => melden(fehler.message, true));
}

// ===========================================================================
// Zeichnen
// ===========================================================================

/** Ein Wert mit seiner Einheit, wie er an einer Last steht. */
function wertText(wert, einheit) {
  return `${zahlText(wert, 2)} ${einheit}`;
}

/**
 * Wohin eine Last zeigt, in der Zeichnung: im System ihr Vektor, sonst die
 * Achse des Stabs (`achsen`) -- null, solange diese fehlen.
 */
function lastvektor(a, richtung, achsen) {
  const r = lastrichtung(a.bs.art, richtung);
  return r.vektor || achsen?.[r.stabachse] || null;
}

function zeichnen(a, g) {
  const z = eintragVon(a.bs.kennung);
  if (!z) return;
  const u = frischeAntwort(a);
  const { fehler, texte } = meldungenJe(a);
  const beweglich = new Set(u?.beweglich || []);
  const lagen = a.modell.lagen(z);
  const bild = (k) => {
    const p = lagen.get(k);
    return p ? nachBild(a.v, p) : null;
  };
  const linienlager = systemkatalog(a.bs.art, 'linienlager');

  // Linienlager unter allem, dann die Linien, ihre Faser und Gelenke.
  const linien = svgEl('g');
  const zeichen = svgEl('g');
  for (const l of z.linien) {
    const [p, q] = [bild(l.von), bild(l.bis)];
    if (!p || !q) continue;
    // Die Achsen vom Kern: x längs, z zur gestrichelten Faser, im Raum dazu
    // y. Bis er geantwortet hat, kennt die Zeichnung sie nicht.
    const achsen = a.bs.achsen[l.kennung];
    // Je Richtung quer ihre Seite im Bild -- dorthin zeigt ihre Achse.
    const quer = linienlager.filter((x) => x.achse !== 'x' && l[x.feld] !== 'frei' && achsen)
      .map((x) => ({ halt: l[x.feld], n: imBild(a.v, achsen[x.achse]).r }));
    // Im System analytisch gibt es keine Linienlager.
    const laengsfeld = linienlager.find((x) => x.achse === 'x')?.feld;
    const laengs = laengsfeld ? l[laengsfeld] : 'frei';
    if (quer.length || laengs !== 'frei') zeichen.append(linienlagerSymbol(p, q, quer, laengs));
    const klasse = [istStab(l) ? 'bs-stab' : 'bs-linie',
      fehler(l.kennung) || beweglich.has(l.kennung) ? 'ist-fehler' : ''].join(' ');
    linien.append(mitTitel(svgEl('path', { d: wegDurch([p, q]), class: klasse }), texte(l.kennung)));
    if (!istStab(l)) continue;
    // Die Faser nur, wo ihre Seite im Bild liegt -- nicht von vorne gesehen.
    const seite = achsen ? imBild(a.v, achsen.z) : null;
    const faser = seite && seite.f > 0.15 ? faserSymbol(p, q, seite.r) : null;
    if (faser) zeichen.append(faser);
    const tangente = einheit(minus(q, p));
    if (l.gelenk_anfang) zeichen.append(gelenkSymbol(p, tangente));
    if (l.gelenk_ende) zeichen.append(gelenkSymbol(q, [-tangente[0], -tangente[1]]));
  }
  g.append(zeichen, linien);

  // Lager -- im Raum steht das Dreieck nach −z, von oben gesehen nach unten im Bild.
  const felder = systemkatalog(a.bs.art, 'lagerfelder').map((x) => x.feld);
  const verschiebungen = felder.filter((f) => a.adapter.achsen.includes(f));
  const drehungen = felder.filter((f) => !a.adapter.achsen.includes(f));
  const unten = a.raum ? imBild(a.v, [0, 0, -1]) : null;
  for (const lager of z.lager) {
    const p = bild(lager.knoten);
    if (!p) continue;
    const klasse = fehler(lager.kennung) ? 'ist-fehler' : '';
    const symbol = a.raum
      ? raumlagerSymbol(p, {
        schieben: verschiebungen.map((f) => lager[f]), drehen: drehungen.map((f) => lager[f]),
      }, unten.f > 0.2 ? unten.r : [0, 1], klasse)
      : lagerSymbol(p, lager, klasse);
    g.append(mitTitel(symbol, [t('{wo}: {grund}', { wo: lager.kennung, grund: lagertext(a.bs.art, lager) }), ...texte(lager.kennung)]));
  }

  // Die Lasten des gewählten Lastfalls.
  const lf = aktiverLastfall(a.bs);
  a.bs.lastformen = [];
  if (lf) g.append(lastenZeichnen(a, z, lf, lagen));

  // Knoten ohne Drehsteifigkeit, bewegliche Knoten.
  for (const k of u?.unbestimmt || []) {
    const p = bild(k);
    if (p) g.append(unbestimmtSymbol(p, t('{wo}: {grund}', { wo: k, grund: u.unbestimmt_text })));
  }
  for (const k of z.knoten) {
    const p = bild(k.kennung);
    if (p && beweglich.has(k.kennung)) {
      g.append(mitTitel(svgEl('circle', { cx: p[0], cy: p[1], r: 8, class: 'bs-beweglich' }), texte(k.kennung)));
    }
  }
}

/**
 * Die Lasten eines Lastfalls: auf den Stäben die verteilten als Band,
 * Einzellasten und Momente einzeln; an den Knoten Kräfte und Momente --
 * welches Zeichen, sagt ihre Art im Katalog (`verteilt`, `kraft`), nicht
 * ihr Name (bis 2026-12-11). Die Pfeillänge einer verteilten Kraft folgt
 * ihrem Wert, im Verhältnis zur grössten, das Eigengewicht mitgezählt. Je
 * Last merkt sich das Fenster ihr Zeichen und seine Formen zum Wählen
 * (`a.bs.lastformen`); eine gewählte steht blau. Bekommt der Lastfall das
 * Eigengewicht, steht es grau dabei -- je Stab vom Kern, nicht zu wählen
 * und nicht zu löschen. Ein Moment dreht in der Ebene um die Achse auf den
 * Betrachter zu, im Raum um seine Richtung.
 */
function lastenZeichnen(a, z, lf, lagen) {
  const g = svgEl('g', { class: 'bs-lasten' });
  // Werte mit Einheit oder als Vielfache ihres Zeichens (bs_zahlen.js).
  const za = zahlen(a.bs.art);
  const formen = [];
  const ablegen = (kennung, zeichen) => {
    zeichen.classList.add('bs-lastgruppe');
    if (a.auswahl.has(kennung)) zeichen.classList.add('ist-gewaehlt');
    g.append(zeichen);
    const punkte = zeichen.formen.flatMap((f) => f.punkte || (f.von ? [f.von, f.bis] : [f.mitte]));
    const mitte = [0, 1].map((i) => punkte.reduce((s, p) => s + p[i], 0) / punkte.length);
    formen.push({ kennung, knoten: zeichen, formen: zeichen.formen, mitte, text: zeichen.querySelector('text') });
  };
  const eigen = z.lastfaelle.find((x) => x.kennung === lf)?.eigengewicht
    ? frischeAntwort(a)?.eigengewicht || {} : {};
  const verteilteKraft = (last) => {
    const art = lastart(a.bs.art, last.art);
    return art.verteilt && art.kraft;
  };
  const ausApp = (last) => verteilteKraft(last) && ausGebaeude(last);
  const betraege = z.linien.flatMap((l) => l.lasten)
    .filter((last) => last.lastfall === lf && verteilteKraft(last))
    .flatMap((last) => (ausApp(last) ? [genommen(frischeAntwort(a), last.kennung, lf)?.wert ?? 0]
      : [last.wert_a, last.wert_b ?? last.wert_a].map(za.wert)).map(Math.abs));
  const pfeil = GROESSE.pfeil / (Math.max(0, ...Object.values(eigen), ...betraege) || 1);
  const schwer = imBild(a.v, lastrichtung(a.bs.art, 'senkrecht').vektor);
  for (const l of z.linien) {
    const [pa, pb] = [lagen.get(l.von), lagen.get(l.bis)];
    if (!pa || !pb || !abstand(pa, pb)) continue;
    const achsen = a.bs.achsen[l.kennung];
    const ort = (anteil) => nachBild(a.v, pa.map((w, i) => w + (pb[i] - w) * anteil));
    const gk = eigen[l.kennung];
    if (gk) {
      g.append(kraftband(ort(0), ort(1), schwer, gk * pfeil, gk * pfeil,
        `g_k = ${wertText(gk, 'kN/m')}`, 'bs-last bs-eigengewicht'));
    }
    for (const last of l.lasten) {
      if (last.lastfall !== lf) continue;
      const art = lastart(a.bs.art, last.art);
      if (ausApp(last)) {
        // Ohne Wert -- noch nicht gerechnet, oder es fehlt etwas -- ein flaches Band: wählen lässt sie sich.
        const vomKern = genommen(frischeAntwort(a), last.kennung, lf);
        const wohin = lastvektor(a, vomKern?.richtung ?? 'senkrecht', achsen);
        const hoehe = vomKern ? vomKern.wert * pfeil : OHNE_WERT;
        if (wohin) {
          ablegen(last.kennung, kraftband(ort(0), ort(1), imBild(a.v, wohin), hoehe, hoehe,
            vomKern ? wertText(vomKern.last, art.einheit) : t('noch ohne Wert')));
        }
        continue;
      }
      const vektor = lastvektor(a, last.richtung, achsen);
      if (!vektor) continue;
      // Die Achse eines Moments, wo es eine wählt -- in der Ebene dreht es auf den Betrachter zu.
      const achse = art.gerichtet ? vektor : null;
      const wa = za.wert(last.wert_a);
      const text = za.text(last.wert_a, art.einheit);
      // Eine verteilte Last liegt auf der ganzen Linie, eine einzelne an ihrer Stelle.
      if (art.verteilt && art.kraft) {
        const wb = last.wert_b ?? last.wert_a;
        ablegen(last.kennung, kraftband(ort(0), ort(1), imBild(a.v, vektor), wa * pfeil, za.wert(wb) * pfeil,
          wb === last.wert_a ? text : za.bereich(last.wert_a, wb, art.einheit)));
      } else if (art.verteilt) {
        ablegen(last.kennung, momentband(a.v, ort(0), ort(1), achse, wa, text));
      } else if (art.kraft) {
        ablegen(last.kennung, kraft(ort(za.stelle.anteil(last.stelle)), imBild(a.v, vektor), wa, 38,
          za.betragText(last.wert_a, art.einheit)));
      } else {
        ablegen(last.kennung, moment(a.v, ort(za.stelle.anteil(last.stelle)), achse, wa, text));
      }
    }
  }
  for (const p of z.knotenlasten) {
    if (p.lastfall !== lf) continue;
    const q = lagen.get(p.knoten);
    const { vektor } = lastrichtung(a.bs.art, p.richtung);
    if (!q || !vektor) continue;
    const ort = nachBild(a.v, q);
    const art = knotenlastart(a.bs.art, p.art);
    // Ein Lager, das sich bewegt, gestrichelt -- im Pfeil die Richtung, im Text mm oder rad.
    const klasse = art.zwang ? 'bs-last bs-knotenlast bs-zwang' : 'bs-last bs-knotenlast';
    if (art.kraft) {
      ablegen(p.kennung, kraft(ort, imBild(a.v, vektor), za.wert(p.wert), 40, za.betragText(p.wert, art.einheit),
        klasse));
    } else {
      const achse = art.gerichtet ? vektor : null;
      ablegen(p.kennung, moment(a.v, ort, achse, za.wert(p.wert), za.text(p.wert, art.einheit), klasse));
    }
  }
  a.bs.lastformen = formen;
  return g;
}
