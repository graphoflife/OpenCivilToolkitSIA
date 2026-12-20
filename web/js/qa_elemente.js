/**
 * qa_elemente.js -- die Elemente der Querschnittsanalyse, soweit sie keine eigene Datei haben.
 *
 * Wie im Kern (opencivil/projekt/qa_elemente.py): die Fläche, der Stab, die
 * Stablinie, die Schubwand und die Hilfslinie. Das Spannglied
 * (qa_spannglied.js), der Schnitt (qa_schnitt.js), das Stahlprofil
 * (qa_profile.js) und die Blechverbunddecke (qa_blechdecke.js) stehen in
 * ihrer eigenen. Bis 2026-12-11 fragte das Zeichenfenster an gut zwanzig
 * Stellen, welche Art ein Element hat; seither sagt jede Art selbst, was zu
 * ihr gehört, und eine neue braucht dort keine Zeile.
 *
 * JEDE ART SAGT -- dem allgemeinen Fenster (cad_modell.js):
 *   liste, klasse  in welcher Liste der Analyse sie steht und unter welchem
 *                  Namen der Katalog Vorlage und Felder führt (`ausVorlage`,
 *                  `feldangabe`); die Vorsilbe ihrer Kennungen kommt vom Kern
 *   form           woran sie hängt: 'punkt', 'linie' oder 'flaeche'
 *   rang           welche Ecke ein Klick nimmt, wo mehrere aufeinander liegen
 *                  und keines ihrer Elemente gewählt ist -- zuerst die
 *                  Bewehrung, dann die anderen Linien, zuletzt die Flächen; je
 *                  Art die zuletzt gezeichnete
 *   teilbar, umkehren(e)
 *                  ob sich eine Linie teilen lässt, und was beim Umkehren
 *                  mit ihr die Seite wechselt
 * -- und dem Zeichenfenster der Analyse (qa_zeichnung.js):
 *   felder(wert, setzen, info)
 *                  ihre Felder in der Seitenleiste, für die Vorgabe eines
 *                  Werkzeugs wie für gewählte Elemente: `wert(feld)` ist der
 *                  Wert, bei mehreren der gemeinsame oder VAR; `setzen(feld)(w)`
 *                  schreibt (`zugleich` und `vorgabe` in cad_app.js). `info`
 *                  ist, was der Kern zu einem einzelnen gewählten weiss
 *   titel(e, wert) was sie ist, für den Titel des Fensters -- `e` ist das
 *                  gewählte, bei mehreren null
 *   info(info, e)  was der Kern zu einem gewählten weiss, als Zeilen
 *   bild(a, e, k)  wie ein Element über den Flächen aussieht, als Teile des
 *                  Bilds: `k.ort` gibt die Lage eines Knotens, `k.klassen`
 *                  färbt rot, was der Kern beanstandet, `k.texte` sind seine
 *                  Sätze dazu, `k.info` ist, was er zur jetzigen Zeichnung weiss
 *   neu(v)         was ihr Werkzeug mit der Vorgabe `v` anlegt, in Worten --
 *                  ohne: der Name des Werkzeugs
 *   vorschau(a, v, punkte)
 *                  was beim Zeichnen am Zeiger erscheint -- ohne: nichts dazu
 *   radius(a, e)   wie weit vom Knoten oder der Linie ein Klick sie trifft, in mm
 *   ohneMaterial   was ein Element ohne Material ist -- nur, wo leer eine Wahl
 *                  ist und nicht heisst, dass eines fehlt: die Aussparung
 * Was davon eine Art nicht braucht, lässt sie weg. Die Flächen zeichnet das
 * Fenster selbst, mit Profilen und Decken nach ihrer Tiefe; was eine Art mit
 * einem Umriss vom Kern dazu sagt, steht in qa_umriss.js.
 *
 * WAS HIER GERECHNET WIRD -- UND WAS NICHT:
 * Nichts. Die Stäbe einer Linie und ihre tatsächliche Teilung, A_sw/s einer
 * Wand, das gerückte Polygon der Überdeckung kommen mit der Antwort des Kerns
 * zur Zeichnung, unter dem Namen ihrer Liste.
 */

import {
  VAR, hakenSchalter, materialliste, mitVar, wahlSchalter,
} from './bausteine.js';
import {
  nachBild, pfad, text, zahlText,
} from './cad_ansicht.js';
import { jaNein, zahlfeldMitVar } from './cad_app.js';
import { abstand } from './cad_modell.js';
import { cadZeile } from './cad_palette.js';
import { el, mitTitel, svgEl, zahlfeld } from './dom.js';
import { sinnbild } from './sinnbilder.js';
import { t } from './sprache.js';
import { anzeigename, eintragVon, feldangabe, katalog } from './zustand.js';

// ===========================================================================
// Was mehrere Arten brauchen
// ===========================================================================

/** Wie ein Material des Projekts heisst -- «–», wo keines ist. */
export function stoffname(kennung) {
  const m = eintragVon(kennung);
  return m ? anzeigename(m) : '–';
}

/**
 * Die Zeile eines Materialfelds `feld` eines Elements, dessen Art der
 * Katalog unter `klasse` führt: die Materialien des Projekts von den Arten,
 * die das Feld nimmt -- das sagt der Kern (`materialfeld`).
 */
export function stoffzeile(klasse, feld, wert, setzen, { beschriftung = t('Stahl'), zusatz = [] } = {}) {
  return cadZeile(beschriftung, materialliste({
    angabe: feldangabe(klasse, feld), gewaehlt: wert(feld), setzen: setzen(feld), zusatz,
  }));
}

/**
 * Die Zahlfelder eines Elements der Art `klasse`: `zahl(feld, titel,
 * optionen)`. Die Grenzen jeder Zahl kommen aus dem Kern.
 */
function zahlen(klasse, wert, setzen) {
  return (feld, titel, optionen = {}) => zahlfeldMitVar({
    wert: wert(feld), titel, schritt: 1, angabe: feldangabe(klasse, feld), ...optionen,
    beiAenderung: setzen(feld),
  });
}

/** Ein Stab: ein Kreis in seinem Durchmesser, aber nie kleiner als ein Punkt. */
export function stabKreis(a, p, durchmesser, klasse) {
  const [x, y] = nachBild(a.v, p);
  return svgEl('circle', {
    cx: x.toFixed(1), cy: y.toFixed(1),
    r: Math.max(2.4, (a.v.massstab * durchmesser) / 2).toFixed(1), class: klasse,
  });
}

/** Die Strecke einer Linie im Bild -- oder null, solange ein Knoten fehlt. */
function strecke(k, e) {
  const [p, q] = [k.ort(e.von), k.ort(e.bis)];
  return p && q ? [p, q] : null;
}

// ===========================================================================
// Die Fläche
// ===========================================================================

/** Was eine Fläche ohne Material ist. */
const AUSSPARUNG = t('Aussparung');

/**
 * Wie eine Fläche aussieht: in der Farbe ihres Materials, ohne eines als
 * Aussparung. Eines, das es nicht gibt oder das nicht passt, wie Beton --
 * seine Meldung sagt, was fehlt.
 */
export function flaechenklasse(material) {
  if (!material) return 'cad-loch';
  const art = eintragVon(material)?.art;
  return feldangabe('flaeche', 'material').stoffe.includes(art) ? `cad-${art}` : 'cad-beton';
}

/**
 * Die Fläche: Ecke um Ecke ein Polygon aus Beton, Baustahl oder Holz.
 * `ohneMaterial`: was eine ohne Material ist -- leer ist hier eine Wahl, wo
 * es bei den anderen Arten nur heisst, dass eines fehlt. Die Überdeckung c
 * ist eine Hilfe beim Zeichnen; bleibt vom Polygon nach ihr nichts übrig,
 * sagt es das Fenster rot.
 */
export const FLAECHE = {
  liste: 'flaechen', klasse: 'flaeche', form: 'flaeche', rang: 4,
  ohneMaterial: AUSSPARUNG,
  felder: (wert, setzen) => [
    stoffzeile('flaeche', 'material', wert, setzen, {
      beschriftung: t('Material'), zusatz: [{ wert: '', beschriftung: AUSSPARUNG }],
    }),
    cadZeile('c', zahlen('flaeche', wert, setzen)('ueberdeckung', t('Überdeckung c: das Polygon erscheint so '
      + 'weit nach innen gerückt – eine Aussparung nach aussen –, mit Ecken zum Fangen. 0: nicht. '
      + 'Rechnet nicht mit.'), { schritt: 5 }), 'mm'),
  ],
  titel: (e, wert) => {
    const material = wert('material');
    if (material === VAR) return t('Flächen');
    return material ? stoffname(material) : AUSSPARUNG;
  },
  info: (info, e) => [
    el('p.cad-info', { text: t('{n} Ecken', { n: e.knoten.length }) }),
    e.ueberdeckung > 0 && info && !info.ueberdeckung
      ? el('p.cad-meldung', { text: t('Die Überdeckung ist zu gross: vom Polygon bleibt nichts übrig.') }) : null,
  ],
  neu: (v) => (v.material ? t('Fläche {material}', { material: stoffname(v.material) }) : AUSSPARUNG),
};

// ===========================================================================
// Die Bewehrung: Stab und Stablinie
// ===========================================================================

/** Der Stab: einer je Klick, an einem Knoten. */
export const STAB = {
  liste: 'staebe', klasse: 'stab', form: 'punkt', rang: 1,
  felder: (wert, setzen) => [
    cadZeile('⌀', zahlen('stab', wert, setzen)('durchmesser', t('Stabdurchmesser'), {
      stufen: katalog('durchmesser'),
    }), 'mm'),
    stoffzeile('stab', 'stahl', wert, setzen),
  ],
  titel: () => t('Punktbewehrung'),
  bild: (a, e, k) => {
    const p = k.ort(e.knoten);
    return p ? [mitTitel(stabKreis(a, p, e.durchmesser, k.klassen(e.kennung, 'cad-stab')), k.texte(e.kennung))]
      : [];
  },
  neu: (v) => t('Stab ⌀{d}', { d: zahlText(v.durchmesser) }),
  vorschau: (a, v, [p]) => stabKreis(a, p, v.durchmesser, 'cad-stab cad-geist'),
  radius: (a, e) => (e.durchmesser || 0) / 2,
};

/**
 * Was an einer Stablinie steht -- aus der Antwort des Kerns, also mit der
 * tatsächlichen Teilung: «3 ⌀16 @ 142.9 (gewählt 150)».
 */
export function linienText(linie, info) {
  if (!info || !info.punkte) return '';
  const n = info.punkte.length;
  if (linie.art === 'flaeche') {
    return `As = ${zahlText(info.flaeche, 0)} mm² (${zahlText(info.je_meter, 0)} mm²/m)`;
  }
  const teilung = info.teilung === null || info.teilung === undefined ? '' : zahlText(info.teilung);
  if (linie.art === 'teilung') {
    const gewaehlt = zahlText(linie.teilung);
    const d = zahlText(linie.durchmesser);
    return teilung === gewaehlt ? `${n} ⌀${d} @ ${teilung}`
      : t('{n} ⌀{d} @ {teilung} (gewählt {gewaehlt})', { n, d, teilung, gewaehlt });
  }
  return `${n} ⌀${zahlText(linie.durchmesser)}${teilung ? ` @ ${teilung}` : ''}`;
}

/**
 * Die Felder einer Stablinie: wie die Stäbe verteilt sind -- nach Anzahl,
 * Teilung oder als verschmierte Fläche, diese von Hand oder aus ⌀, s und L
 * (Benutzer, 2026-10-24) --, dann was dazu gehört. Bei einer aus Stäben
 * steht die Fläche, die der Kern daraus rechnet, grau darunter.
 */
function linienFelder(wert, setzen, info = null) {
  const zahl = zahlen('stablinie', wert, setzen);
  const durchmesser = katalog('durchmesser');
  const arten = katalog('querschnittsanalyse', 'linienarten');
  const verschmierungen = katalog('querschnittsanalyse', 'verschmierungen');
  const art = wert('art');
  const verschmiert = wert('verschmiert');
  const ausStaeben = art === 'flaeche' && verschmiert === 'staebe';
  const erklaert = {
    flaeche: t('Eine Stahlfläche, über die Linie verschmiert'),
    anzahl: t('n Stäbe, gleich verteilt'),
    teilung: t('Stäbe im Abstand s – gerundet auf einen, der aufgeht'),
  };
  // Dahinter ein Bild, was die Wahl meint -- etwa der Stab am Anfang der Linie.
  const haken = (beschriftung, feld, bild, bildtitel) => el('div.cad-zeile', {}, [
    el('span', { text: beschriftung }),
    wert(feld) === VAR ? jaNein(VAR, setzen(feld), beschriftung)
      : hakenSchalter(wert(feld) !== false, setzen(feld), beschriftung),
    bild ? el('span.zeilenbild', { title: bildtitel }, [bild]) : el('span'),
  ]);
  // Verschiedene Arten zugleich gewählt: ihre Felder unterscheiden sich.
  const erstWaehlen = el('p.cad-hinweis-klein', {
    text: t('Die gewählten unterscheiden sich in der Art – erst eine wählen, dann gelten ihre Felder für alle.'),
  });
  const stahl = stoffzeile('stablinie', 'stahl', wert, setzen);
  const artWahl = wahlSchalter({
    werte: mitVar(arten.map((x) => ({
      wert: x.wert, beschriftung: x.beschriftung, titel: erklaert[x.wert], zeichen: x.zeichen,
    })), art),
    gewaehlt: art, setzen: setzen('art'),
    titel: t('Wie die Stäbe auf der Linie verteilt sind'), klasse: '.cad-wahl.ist-gross',
  });
  if (art === VAR) return [artWahl, erstWaehlen, stahl];
  const verschmierung = art === 'flaeche' ? wahlSchalter({
    werte: mitVar(verschmierungen.map((x) => ({ wert: x.wert, beschriftung: x.beschriftung, titel: x.titel })),
      verschmiert),
    gewaehlt: verschmiert, setzen: setzen('verschmiert'),
    titel: t('Wie die Stahlfläche angegeben ist'), klasse: '.cad-wahl',
  }) : null;
  if (verschmiert === VAR && art === 'flaeche') return [artWahl, verschmierung, erstWaehlen, stahl];
  return [
    artWahl,
    verschmierung,
    art === 'flaeche' && !ausStaeben
      ? cadZeile('A_s', zahl('flaeche', t('Stahlfläche der ganzen Linie'), { schritt: 100 }), 'mm²') : null,
    art === 'anzahl' ? cadZeile('n', zahl('anzahl', t('Anzahl Stäbe'))) : null,
    art === 'teilung' ? cadZeile('s', zahl('teilung', t('Gewünschte Teilung'), { schritt: 25 }), 'mm') : null,
    art !== 'flaeche' || ausStaeben
      ? cadZeile('⌀', zahl('durchmesser', t('Stabdurchmesser'), { stufen: durchmesser }), 'mm') : null,
    ausStaeben ? cadZeile('s', zahl('teilung', t('Abstand der Stäbe'), { schritt: 25 }), 'mm') : null,
    ausStaeben ? cadZeile('L', zahl('laenge', t('Länge, über die die Stäbe liegen – leer: die der Linie'), {
      schritt: 100, leer: null, platzhalter: t('Linie'),
    }), 'mm') : null,
    ausStaeben ? cadZeile('A_s', zahlfeld({
      wert: info?.punkte ? Math.round(info.flaeche) : null, readonly: true,
      titel: t('Die verschmierte Stahlfläche L/s · π⌀²/4 – vom Kern gerechnet'),
    }), 'mm²') : null,
    art !== 'flaeche' ? haken(t('Starteisen'), 'starteisen', sinnbild('linie-starteisen'),
      t('Ein Stab genau am Anfang der Linie – aus: der Anfang bleibt frei')) : null,
    art !== 'flaeche' ? haken(t('Endeisen'), 'endeisen', sinnbild('linie-endeisen'),
      t('Ein Stab genau am Ende der Linie – aus: das Ende bleibt frei')) : null,
    stahl,
  ];
}

/**
 * Eine Stablinie im Bild: ihre Linie, darauf die Stäbe, die der Kern auf ihr
 * zählt, und daneben, was das ergibt -- links der Laufrichtung, also bei
 * einer Linie nach rechts oberhalb.
 */
function linienBild(a, l, k) {
  const ende = strecke(k, l);
  if (!ende) return [];
  const [p, q] = ende;
  const flaechig = l.art === 'flaeche';
  const teile = [mitTitel(svgEl('path', {
    d: pfad(a.v, [p, q], false),
    class: k.klassen(l.kennung, flaechig ? 'cad-linie-flaeche' : 'cad-linie'),
  }), k.texte(l.kennung))];
  const { info } = k;
  if (!info) return teile;
  if (!flaechig) {
    for (const s of info.punkte) teile.push(stabKreis(a, s, l.durchmesser, k.klassen(l.kennung, 'cad-stab')));
  }
  const beschriftung = linienText(l, info);
  if (beschriftung) {
    const [x0, y0] = nachBild(a.v, p);
    const [x1, y1] = nachBild(a.v, q);
    const lang = Math.hypot(x1 - x0, y1 - y0) || 1;
    const [nx, ny] = [(y1 - y0) / lang, -(x1 - x0) / lang];
    const versatz = 9 + (flaechig ? 3 : Math.max(2.4, (a.v.massstab * l.durchmesser) / 2));
    teile.push(text((x0 + x1) / 2 + nx * versatz, (y0 + y1) / 2 + ny * versatz + 4,
      beschriftung, k.klassen(l.kennung, 'cad-beschriftung cad-linientext')));
  }
  return teile;
}

/**
 * Die Stablinie: Stäbe auf einer Linie. Sie lässt sich nicht teilen: die
 * Stäbe zweier Hälften wären andere als die des Ganzen (n Stäbe je Hälfte,
 * oder ein doppelter Stab in der Mitte). Umgekehrt tauschen Start- und
 * Endeisen mit -- die Stäbe bleiben, wo sie sind.
 */
export const STABLINIE = {
  liste: 'stablinien', klasse: 'stablinie', form: 'linie', rang: 0, teilbar: false,
  umkehren: (e) => { [e.starteisen, e.endeisen] = [e.endeisen, e.starteisen]; },
  felder: linienFelder,
  titel: () => t('Linienbewehrung'),
  info: (info, e) => (info?.punkte
    ? [el('p.cad-info', { text: `${linienText(e, info)} · A_s ${zahlText(info.flaeche, 0)} mm²` })] : []),
  bild: linienBild,
  neu: () => t('Linienbewehrung'),
  radius: (a, e) => (e.durchmesser || 0) / 2,
};

// ===========================================================================
// Schubwand und Hilfslinie
// ===========================================================================

/**
 * Die Ecken des Bandes einer Schubwand: die Achse, um b_w/2 nach beiden
 * Seiten versetzt; ohne Länge keine. So zeichnet sie auch das Bild des
 * Schubflusses (`qa_diagramme.js`), das bis 2026-12-11 eine eigene Rechnung
 * dafür hatte.
 */
export function band(von, bis, dicke) {
  const l = abstand(von, bis);
  if (!l) return null;
  const n = [(-(bis[1] - von[1]) / l) * (dicke / 2), ((bis[0] - von[0]) / l) * (dicke / 2)];
  return [
    [von[0] + n[0], von[1] + n[1]], [bis[0] + n[0], bis[1] + n[1]],
    [bis[0] - n[0], bis[1] - n[1]], [von[0] - n[0], von[1] - n[1]],
  ];
}

/** Die Schubwand: eine Wand mit Dicke und Bügeln, für Querkraft und Torsion -- im Bild ihr Band und ihre Achse. */
export const SCHUBWAND = {
  liste: 'schubwaende', klasse: 'schubwand', form: 'linie', rang: 2,
  felder: (wert, setzen) => {
    const zahl = zahlen('schubwand', wert, setzen);
    const schnitte = katalog('querschnittsanalyse', 'schnitte');
    return [
      cadZeile('b_w', zahl('dicke', t('Dicke der Schubwand'), { schritt: 10 }), 'mm'),
      cadZeile(t('Bügel ⌀'), zahl('durchmesser', t('Bügeldurchmesser; 0: ohne Bügel'), {
        stufen: katalog('durchmesser'),
      }), 'mm'),
      cadZeile('s', zahl('teilung', t('Bügelteilung in Längsrichtung'), { schritt: 25 }), 'mm'),
      cadZeile(t('Schnitte', {}, 'buegel'), zahl('schnitte', t('Wie viele Bügelschenkel die Wand kreuzen'), {
        min: schnitte[0], max: schnitte.at(-1),
      })),
      stoffzeile('schubwand', 'stahl', wert, setzen),
    ];
  },
  titel: () => t('Schubwand'),
  info: (info) => (info ? [el('p.cad-info', { text: `A_sw/s = ${zahlText(info.a_sw_s, 0)} mm²/m` })] : []),
  bild: (a, w, k) => {
    const ende = strecke(k, w);
    if (!ende) return [];
    const ecken = band(...ende, Math.max(w.dicke, 0));
    return [
      ecken ? mitTitel(svgEl('path', { d: pfad(a.v, ecken), class: k.klassen(w.kennung, 'cad-wand') }),
        k.texte(w.kennung)) : null,
      svgEl('path', { d: pfad(a.v, ende, false), class: k.klassen(w.kennung, 'cad-wandachse') }),
    ];
  },
  vorschau: (a, v, [p, q]) => {
    const ecken = band(p, q, v.dicke);
    return ecken && svgEl('path', { d: pfad(a.v, ecken), class: 'cad-wand cad-geist' });
  },
};

/** Die Hilfslinie: rechnet nicht mit -- gewählt und geschlossen, werden Hilfslinien zu einer Fläche. */
export const HILFSLINIE = {
  liste: 'hilfslinien', klasse: 'hilfslinie', form: 'linie', rang: 3,
  felder: () => [],
  titel: () => t('Hilfslinie'),
  bild: (a, h, k) => {
    const ende = strecke(k, h);
    return ende ? [svgEl('path', { d: pfad(a.v, ende, false), class: 'cad-hilfslinie' })] : [];
  },
};
