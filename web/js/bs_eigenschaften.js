/**
 * bs_eigenschaften.js -- die Seitenleiste im Zeichenfenster eines
 * Balkensystems.
 *
 * Was ein Werkzeug als Nächstes anlegt (`neuEigenschaften`) und was gewählt
 * ist (`eigenschaften`): je Knoten, Linie oder Last ihre Felder. Sind
 * mehrere gewählt, ändert das Fenster alle zugleich -- was sie gemeinsam
 * haben, steht da, sonst «Var» (Benutzer, 2026-10-24).
 *
 * Vom Zeichenfenster kennt es nur `a`: den Zustand (`a.bs`, mit der Art des
 * Systems), das Modell (`a.modell`) und den Adapter (`a.adapter`), über den
 * es die Zeichnung liest und Linien umkehrt. Welche Felder ein Lager, ein
 * Linienlager und eine Last haben, sagt der Katalog der Art -- eben und im
 * Raum derselbe Code. Was jedes Fenster mit Zeichnung gleich hat -- die
 * Auswahl nach Listen, Felder für mehrere, die Lage der Knoten, die
 * Meldungen --, steht in cad_app.js. So hängt `bs_zeichnung.js` an dieser
 * Datei und nicht umgekehrt.
 * Gerechnet wird hier nichts.
 */

import {
  VAR, gemeinsam, mitVar, wahlBlock, wahlSchalter,
} from './bausteine.js';
import {
  istStab, knotenlastart, lastart, lastVon, materialname, mitQuerschnitt, systemkatalog, werkzeuglastart,
  werkzeuglastarten,
} from './bs_teile.js';
import { texte } from './bs_texte.js';
import { zahlen } from './bs_zahlen.js';
import {
  auswahlEigenschaften, auswahltitel, bruchfeldMitVar, feldSetzen, feldwert, frischeAntwort, jaNein, laengenzeile, lagefelder,
  meldungszeilen, vorgabe, zahlfeldMitVar, zugleich,
} from './cad_app.js';
import { knotenname } from './cad_modell.js';
import { cadZeile, schalterzeile } from './cad_palette.js';
import { auswahl, el } from './dom.js';
import { aktiverLastfall, lastfallWaehlen, lastfallZeile } from './lastfaelle.js';
import { t } from './sprache.js';
import { herkunftFelder, genommen, quellenschalter } from './sw_last.js';
import { ausVorlage, feldangabe, katalog, stellung } from './zustand.js';

/**
 * Das Material, das eine neue Linie bekommt: das gewählte, solange es das
 * gibt, sonst das erste des Systems.
 */
export function vorgabeMaterial(a, z) {
  const v = a.bs.vorgaben.linie.material;
  const gibt = v === systemkatalog(a.bs.art, 'material_des_querschnitts')
    || (z.stabmaterialien || []).some((m) => m.kennung === v);
  return gibt ? v : z.stabmaterialien?.[0]?.kennung || '';
}

/**
 * Der Querschnitt, den eine neue Linie bekommt: der gewählte, solange es ihn
 * gibt, sonst der erste des Systems; «– kein Stab –» nur, wenn man es wählt.
 * Bis 2026-11-19 galt, was beim Öffnen der erste war: ein neues System
 * zeichnete auch mit Querschnitt jede Linie als «kein Stab», und ein
 * gelöschter blieb die Vorgabe -- die Linie bekam ihn trotzdem.
 */
export function vorgabeQuerschnitt(a, z) {
  const v = a.bs.vorgaben.linie.querschnitt;
  if (v === '') return '';
  const alle = z.querschnitte || [];
  return alle.some((q) => q.kennung === v) ? v : alle[0]?.kennung || '';
}

/** Wie die Vorwahlen eines Lagers heissen -- der Katalog nennt nur ihren Schlüssel. */
const LAGERARTEN = { gelenkig: t('gelenkig'), verschieblich: t('verschieblich'), eingespannt: t('eingespannt') };

/** Wie die Zugseite einer Linie in der Ebene heisst, je Stellung des Schalters. */
const SEITEN = { unten: t('unten'), oben: t('oben'), links: t('links'), rechts: t('rechts') };

/**
 * Eine Richtung des Lagers mit ihrem Schalter -- frei, fest oder Feder. Die
 * Beschriftung ist ein Zeichen (x, z, φ, φ_x) und braucht nur eine schmale
 * Spalte. Ein «div», kein «label»: ein Klick auf das Zeichen löste sonst die
 * erste Stellung aus.
 */
function richtungszeile(beschriftung, schalter) {
  return el('div.cad-zeile.ist-richtung', {}, [el('span', { text: beschriftung }), schalter]);
}

/**
 * Ob ein Querschnitt ein Material mitbringt: nur einer, der auf eine Platte
 * oder Analyse zeigt -- das sagt der Katalog (`bezug` seiner Art).
 */
function bringtMaterial(art, q) {
  return Boolean(q && stellung(systemkatalog(art, 'querschnittsarten'), q.art).bezug);
}

/**
 * Die Querschnitte des Systems -- und «kein Stab»: dann ist die Linie nur
 * eine Linie, etwa für eine Bettung. Nimmt die Linie das Material ihres
 * Querschnitts, stehen nur die da, die eines mitbringen (Benutzer,
 * 2026-10-24) -- und der gewählte.
 */
function querschnittWahl(art, z, gewaehlt, setzen, material = '') {
  const nurMitMaterial = material === systemkatalog(art, 'material_des_querschnitts');
  const werte = [
    {
      wert: '',
      beschriftung: (z.querschnitte || []).length ? t('– kein Stab –') : t('– kein Stab: noch kein Querschnitt –'),
    },
    ...(z.querschnitte || []).filter((q) => !nurMitMaterial || bringtMaterial(art, q) || q.kennung === gewaehlt)
      .map((q) => ({ wert: q.kennung, beschriftung: q.name || q.kennung })),
  ];
  return auswahl({
    werte: mitVar(werte, gewaehlt), gewaehlt, beiAenderung: setzen,
    titel: t('Die Querschnitte: Knopf «Querschnitte» unter der Zeichnung'),
  });
}

/**
 * Warum die Liste der Querschnitte kürzer ist: mit dem Material «gemäss
 * Querschnitt» stehen nur die zur Wahl, die einen Beton mitbringen. Bis
 * 2026-11-19 fehlten die anderen ohne ein Wort.
 */
function nurMitMaterialHinweis(art, z, material) {
  const fehlen = material === systemkatalog(art, 'material_des_querschnitts')
    && (z.querschnitte || []).some((q) => !bringtMaterial(art, q));
  return fehlen ? el('p.cad-hinweis-klein', {
    text: t('Mit dem Material «gemäss Querschnitt» stehen nur Querschnitte aus einer Platte oder '
      + 'Querschnittsanalyse zur Wahl – nur sie bringen einen Beton mit.'),
  }) : null;
}

/**
 * Das Material einer Linie: eines des Systems -- oder «gemäss Querschnitt»,
 * wenn ihr Querschnitt eines mitbringt (`bringt`: Platte, Analyse).
 */
function materialWahl(art, z, bringt, gewaehlt, setzen) {
  const eigenes = systemkatalog(art, 'material_des_querschnitts');
  const werte = [
    ...(z.stabmaterialien || []).map((m) => ({ wert: m.kennung, beschriftung: materialname(m) })),
    ...(bringt || gewaehlt === eigenes ? [{ wert: eigenes, beschriftung: t('gemäss Querschnitt') }] : []),
  ];
  return auswahl({
    werte: gewaehlt === VAR || werte.some((x) => x.wert === gewaehlt) ? mitVar(werte, gewaehlt)
      : [{
        wert: gewaehlt,
        beschriftung: werte.length ? t('– Material wählen –') : t('– noch kein Material im System –'),
      }, ...werte],
    gewaehlt,
    titel: t('Die Materialien: Knopf «Material» unter der Zeichnung – «gemäss Querschnitt»: '
      + 'der Beton der Platte oder Analyse'),
    beiAenderung: setzen,
  });
}

/**
 * Die Felder einer Last: Richtung, Wert -- verteilt Anfang und Ende --,
 * die Stelle einer einzelnen in % der Linie, und ob eine verteilte je Meter
 * Projektion zählt. `wert(feld)` ist der Wert der Last, der Vorgabe des
 * Werkzeugs oder das Gemeinsame mehrerer Lasten derselben Art (VAR, wo sie
 * sich unterscheiden); `setzen(feld)(w)` schreibt; `ort`: wo sie liegt --
 * 'linie', 'knoten' oder, als Vorgabe des Werkzeugs, noch nirgends (null).
 * Eine Stelle hat nur eine Last auf einer Linie: bis 2026-11-20 zeigte
 * auch eine an einem Knoten das Feld, und eine Zahl darin hielt das System
 * an. Eine Richtung hat in der Ebene nur eine Kraft, im Raum auch ein
 * Moment: es dreht um sie (`gerichtet` im Katalog). `ergebnis`: was der
 * Kern zu einer Last aus einem Gebäude fand (sw_last.js).
 */
function lastFelder(a, wert, setzen, ort, ergebnis = null) {
  const amKnoten = ort === 'knoten';
  const aufLinie = ort === 'linie';
  // Zahlen mit Einheit, im System analytisch Vielfache ihres Zeichens (bs_zahlen.js).
  const za = zahlen(a.bs.art);
  const art = (amKnoten ? knotenlastart : aufLinie ? lastart : werkzeuglastart)(a.bs.art, wert('art'));
  const alle = systemkatalog(a.bs.art, 'richtungen');
  const knotenrichtungen = systemkatalog(a.bs.art, 'knotenrichtungen');
  const richtungen = amKnoten || art.zwang ? alle.filter((x) => knotenrichtungen.includes(x.wert)) : alle;
  const wertFeld = amKnoten ? 'wert' : 'wert_a';
  const text = texte(a.bs.art);
  // Eine Linienlast kann aus der App «Schnee und Wind» kommen -- im System analytisch nicht.
  const mitHerkunft = art.verteilt && art.kraft && !amKnoten && wert('aus.quelle') !== undefined;
  const herkunft = mitHerkunft ? quellenschalter(wert, setzen) : null;
  if (mitHerkunft && wert('aus.quelle') !== 'hand') {
    return [herkunft, ...herkunftFelder(wert, setzen, {
      kennung: a.bs.kennung, stab: a.bs.klassen.stabherkunft, imRaum: a.adapter.achsen.length === 3, ergebnis,
    })];
  }
  return [
    herkunft,
    art.gerichtet ? wahlBlock(art.kraft ? t('Richtung') : t('Drehachse'), wahlSchalter({
      werte: mitVar(richtungen, wert('richtung')), gewaehlt: wert('richtung'), setzen: setzen('richtung'),
      titel: art.kraft ? text.kraftrichtung : text.momentrichtung, klasse: '.ist-umbruch',
    })) : null,
    cadZeile(art.verteilt ? t('Anfang') : t('Wert'), za.feld({
      wert: wert(wertFeld), schritt: 5,
      titel: art.kraft ? t('Positiv in Pfeilrichtung') : art.zwang ? text.drehsinn : text.momentsinn,
      beiAenderung: setzen(wertFeld),
    }), za.einheit(art.einheit)),
    art.verteilt ? cadZeile(t('Ende'), za.feld({
      wert: wert('wert_b'), schritt: 5, leer: null, platzhalter: t('wie Anfang'),
      titel: t('Wert am Ende der Linie – leer: wie am Anfang'), beiAenderung: setzen('wert_b'),
    }), za.einheit(art.einheit)) : null,
    !art.verteilt && aufLinie ? cadZeile(t('Stelle'), za.feld({
      wert: wert('stelle'), schritt: 5, angabe: feldangabe(a.bs.klassen.stablast, 'stelle'),
      titel: za.genau ? t('Wo die Last steht: als Anteil der Stablänge ℓ ab ihrem Anfang, etwa 1/3')
        : t('Wo die Last steht: in % der Linie ab ihrem Anfang'),
      beiAenderung: setzen('stelle'),
    }), za.stelle.einheit) : null,
    art.verteilt && art.kraft && wert('richtung') !== VAR && stellung(alle, wert('richtung')).im_system && aufLinie
      ? schalterzeile(t('projiziert'), jaNein(wert('projiziert'), setzen('projiziert'),
        text.projiziert), za.genau ? t('je Länge der Projektion') : t('je m Projektion')) : null,
  ];
}

/**
 * Wechselt das Werkzeug «Last» zwischen einer Last und einem Lager, das sich
 * bewegt, beginnt der Wert bei der Vorgabe der neuen Art -- 1 mm, 1 rad
 * (Benutzer, 2026-12-17) oder wie eine neue Last --, und die Richtung ist
 * eine, die es an einem Knoten gibt: 10 kN/m würden sonst 10 mm.
 */
function lastartWechseln(a, v, wert) {
  const vorher = werkzeuglastart(a.bs.art, v.art);
  const neu = werkzeuglastart(a.bs.art, wert);
  if (Boolean(vorher?.zwang) === Boolean(neu.zwang)) return;
  const vorlage = ausVorlage(a.bs.klassen.stablast);
  v.wert_a = neu.zwang ? neu.vorgabe : vorlage.wert_a;
  v.wert_b = vorlage.wert_b;
  if (!systemkatalog(a.bs.art, 'knotenrichtungen').includes(v.richtung)) v.richtung = vorlage.richtung;
}

/** Die Felder für das, was ein Werkzeug als Nächstes anlegt. */
export function neuEigenschaften(a, werkzeug) {
  const z = a.adapter.zeichnung();
  const neu = () => a.neuZeichnen();
  let inhalt = [];
  if (werkzeug === 'linie' && !mitQuerschnitt(a.bs.art)) {
    inhalt = [el('p.cad-hinweis-klein', {
      text: t('Ein neuer Stab hat 1 · EI und 1 · EA – zu ändern, wenn er gewählt ist.'),
    })];
  } else if (werkzeug === 'linie') {
    const v = a.bs.vorgaben.linie;
    const art = a.bs.art;
    const querschnitt = vorgabeQuerschnitt(a, z);
    inhalt = [
      cadZeile(t('Querschnitt'), querschnittWahl(art, z, querschnitt, (w) => { v.querschnitt = w; neu(); },
        vorgabeMaterial(a, z))),
      nurMitMaterialHinweis(art, z, vorgabeMaterial(a, z)),
      querschnitt ? cadZeile(t('Material'), materialWahl(art, z,
        bringtMaterial(art, z.querschnitte.find((q) => q.kennung === querschnitt)),
        vorgabeMaterial(a, z), (w) => { v.material = w; neu(); })) : null,
    ];
  } else if (werkzeug === 'last') {
    const v = a.bs.vorgaben.last;
    const { wert, setzen } = vorgabe(a, v);
    // Der Lastfall steht oben neben «Last»; hier nur, wenn keiner gewählt ist.
    inhalt = [
      aktiverLastfall(a.bs) ? null : el('p.cad-hinweis-klein', {
        text: t('Kein Lastfall gewählt – oben neben «Last» einen wählen.'),
      }),
      wahlBlock(t('Art'), wahlSchalter({
        werte: werkzeuglastarten(a.bs.art).map((x) => ({
          wert: x.wert,
          beschriftung: x.beschriftung,
          titel: zahlen(a.bs.art).genau
            ? t('{art} als Vielfaches von {zeichen}', { art: x.beschriftung, zeichen: x.einheit })
            : t('{art} in {einheit}', { art: x.beschriftung, einheit: x.einheit }),
        })),
        gewaehlt: wert('art'), setzen: (w) => { lastartWechseln(a, v, w); setzen('art')(w); }, klasse: '.ist-umbruch',
        titel: t('Verteilt liegt eine Last auf der ganzen Linie; einzeln dort, wo geklickt wird, oder an einem Knoten. Ein Lager, das sich verschiebt oder dreht, an seinem Knoten.'),
      })),
      ...lastFelder(a, wert, setzen, null),
    ];
  }
  return {
    inhalt: inhalt.filter(Boolean),
    schluessel: JSON.stringify([werkzeug, a.bs.vorgaben, aktiverLastfall(a.bs),
      (z.querschnitte || []).map((q) => [q.kennung, q.name, q.art]),
      (z.stabmaterialien || []).map((m) => [m.kennung, materialname(m)])]),
  };
}

/** Was gewählt ist (cad_app.js): Knoten, Linien oder Lasten. */
export function eigenschaften(a) {
  return auswahlEigenschaften(a, {
    knoten: knotenEigenschaften, linien: linienEigenschaften, anhaenge: lastEigenschaften,
  }, [aktiverLastfall(a.bs), a.bs.bettungOffen]);
}


// -- Knoten ------------------------------------------------------------------

/** Welche Vorwahl ein Lager trifft -- 'kein', eine der Lagerarten oder 'eigen'. */
function lagerart(art, lager) {
  if (!lager) return 'kein';
  const felder = systemkatalog(art, 'lagerfelder');
  const treffer = systemkatalog(art, 'lagerarten').find((x) => felder.every(({ feld }) => x[feld] === lager[feld]));
  return treffer ? treffer.wert : 'eigen';
}

function lagerSetzen(a, z, knoten, wahl) {
  z.lager = z.lager.filter((l) => l.knoten !== knoten || wahl !== 'kein');
  if (wahl === 'kein') return;
  let lager = z.lager.find((l) => l.knoten === knoten);
  if (!lager) {
    const kennung = a.modell.naechsteKennung(z, a.modell.artVon.get('lager').vorsilbe);
    lager = { ...ausVorlage(a.bs.klassen.lager), kennung, knoten };
    z.lager.push(lager);
  }
  const vorwahl = systemkatalog(a.bs.art, 'lagerarten').find((x) => x.wert === wahl);
  for (const { feld } of vorwahl ? systemkatalog(a.bs.art, 'lagerfelder') : []) lager[feld] = vorwahl[feld];
}

function lagerFelder(a, z, knoten) {
  const lager = knoten.map((k) => z.lager.find((l) => l.knoten === k) || null);
  const art = gemeinsam(lager.map((l) => lagerart(a.bs.art, l)));
  const setzen = (w) => a.aendern((zz) => { for (const k of knoten) lagerSetzen(a, zz, k, w); });
  // «je Richtung» ist keine Vorwahl, sondern was die Richtungen darunter
  // ergeben, wenn sie zu keiner passen -- es steht nur dann da. Bis
  // 2026-11-19 war es ein Knopf: ohne Lager legte er ein gelenkiges an, mit
  // Lager tat er nichts.
  const werte = [
    { wert: 'kein', beschriftung: t('kein'), titel: t('Kein Lager') },
    ...systemkatalog(a.bs.art, 'lagerarten').map((x) => ({ wert: x.wert, beschriftung: LAGERARTEN[x.wert] ?? x.wert })),
    ...(art === 'eigen' ? [{
      wert: 'eigen', beschriftung: t('je Richtung'), titel: t('Die Richtungen darunter passen zu keiner Vorwahl'),
    }] : []),
  ];
  const zeilen = [wahlBlock(t('Lager'), wahlSchalter({
    werte: mitVar(werte, art), gewaehlt: art, setzen, klasse: '.ist-umbruch',
    titel: t('Lager des Knotens – gelenkig hält jede Verschiebung, verschieblich nur die lotrechte, '
      + 'eingespannt alles; darunter jede Richtung für sich'),
  }))];
  // Je Richtung nur, wenn alle gewählten ein Lager haben -- sonst stünde da,
  // was nur für einige gilt.
  if (lager.some((l) => !l)) return zeilen;
  const { wert, setzen: richtungSetzen } = zugleich(a, z, 'lager', lager.map((l) => l.kennung));
  for (const { feld, zeichen, feder } of systemkatalog(a.bs.art, 'lagerfelder')) {
    const halt = wert(feld);
    zeilen.push(richtungszeile(zeichen, wahlSchalter({
      werte: mitVar(systemkatalog(a.bs.art, 'halt'), halt), gewaehlt: halt, setzen: richtungSetzen(feld),
      titel: t('Halt in {richtung}', { richtung: zeichen }),
    })));
    if (halt === 'feder') zeilen.push(federzeile(a, wert, richtungSetzen, { feld, zeichen, feder }));
  }
  return zeilen;
}

/**
 * Die Steifigkeit der Feder eines Lagers in einer Richtung: mit Einheit,
 * im System analytisch ein Vielfaches von k oder k_φ (`feder` der Richtung
 * im Katalog).
 */
function federzeile(a, wert, setzen, { feld, zeichen, feder }) {
  const za = zahlen(a.bs.art);
  const angabe = feldangabe(a.bs.klassen.lager, `k_${feld}`);
  return cadZeile(`  k_${zeichen}`, za.feld({
    wert: wert(`k_${feld}`), schritt: 1000, angabe,
    titel: t('Federsteifigkeit in {richtung}', { richtung: zeichen }), beiAenderung: setzen(`k_${feld}`),
  }), za.genau ? za.einheit(feder) : angabe.einheit);
}

/**
 * Gewählte Knoten: ihre Lage (cad_app.js), ihr Lager, ob sie sich drehen
 * können, und die Meldungen zu ihnen und ihren Lagern -- hier tippt man ihr
 * k. Bis 2026-11-19 standen die Meldungen nur unter der Zeichnung.
 */
function knotenEigenschaften(a, z, knoten) {
  const u = frischeAntwort(a);
  const lager = z.lager.filter((l) => knoten.includes(l.knoten)).map((l) => l.kennung);
  return {
    titel: knoten.length === 1 ? knotenname(knoten[0]) : t('{n} Knoten', { n: knoten.length }),
    inhalt: [
      ...lagefelder(a, z, knoten),
      ...lagerFelder(a, z, knoten),
      ...knoten.filter((k) => u?.unbestimmt?.includes(k))
        .map((k) => el('p.cad-hinweis-klein', { text: t('{wo}: {grund}.', { wo: k, grund: u.unbestimmt_text }) })),
      ...meldungszeilen(a, [...knoten, ...lager]),
    ].filter(Boolean),
  };
}

// -- Linien ------------------------------------------------------------------

function lagerAnLinie(a, wert, setzen) {
  // Die Feder heisst an einer Linie Bettung -- wie, sagt der Katalog.
  const werte = systemkatalog(a.bs.art, 'halt').map((x) => ({ ...x, beschriftung: x.an_linie }));
  const zeilen = [];
  for (const { feld, beschriftung, zeichen, titel } of systemkatalog(a.bs.art, 'linienlager')) {
    const halt = wert(feld);
    zeilen.push(wahlBlock(beschriftung, wahlSchalter({
      werte: mitVar(werte, halt), gewaehlt: halt, titel, setzen: setzen(feld),
    })));
    if (halt === 'feder') {
      const angabe = feldangabe(a.bs.klassen.linie, `k_${feld}`);
      zeilen.push(cadZeile(`  k_${zeichen}`, zahlfeldMitVar({
        wert: wert(`k_${feld}`), schritt: 1000, angabe, titel: t('Bettungsziffer je Meter Stab'),
        beiAenderung: setzen(`k_${feld}`),
      }), angabe.einheit));
    }
  }
  return zeilen;
}

/**
 * Wohin die Achse z einer Linie in der Ebene zeigt -- dort liegt ihre
 * gestrichelte Faser: 'unten' oder 'oben', an einer senkrechten 'links' oder
 * 'rechts'. Ohne Achsen vom Kern null.
 */
function zugseite(achsen) {
  if (!achsen) return null;
  const [x, z] = achsen.z;
  if (Math.abs(z) > 1e-9) return z < 0 ? 'unten' : 'oben';
  return x < 0 ? 'links' : 'rechts';
}

/**
 * In der Ebene: die Zugseite der gewählten Linien als Schalter -- solange
 * der Kern ihre Achsen geschickt hat und sie alle senkrecht oder alle nicht
 * senkrecht liegen. Umschalten kehrt eine Linie im Kern um: die Faser
 * wechselt die Seite, die Lasten bleiben, wo sie wirken, und die Gelenke an
 * ihren Knoten.
 */
function zugseitenzeile(a, z, linien) {
  const seiten = new Map(z.linien.filter((l) => linien.includes(l.kennung))
    .map((l) => [l.kennung, zugseite(a.bs.achsen[l.kennung])]));
  const stellungen = [['unten', 'oben'], ['links', 'rechts']]
    .find((paar) => [...seiten.values()].every((s) => paar.includes(s)));
  if (!stellungen) return null;
  const seite = gemeinsam([...seiten.values()]);
  return schalterzeile(t('Zugseite'), wahlSchalter({
    werte: mitVar(stellungen.map((s) => ({ wert: s, beschriftung: SEITEN[s] })), seite),
    gewaehlt: seite,
    titel: t('Die gestrichelte Faser: dort zieht ein positives Moment'),
    setzen: (w) => a.adapter.umkehren(a, linien.filter((k) => seiten.get(k) !== w), linien),
  }));
}

/**
 * Im Raum: der Drehwinkel β der gewählten Linien -- er dreht y und z des
 * Stabs um seine Achse, mit ihnen die gestrichelte Faser und die
 * Linienlager quer.
 */
function drehwinkelzeile(a, wert, setzen) {
  const angabe = feldangabe(a.bs.klassen.linie, 'drehung');
  return cadZeile(t('Drehwinkel β'), zahlfeldMitVar({
    wert: wert('drehung'), schritt: 15, angabe, beiAenderung: setzen('drehung'),
    titel: t('Wie weit der Querschnitt um die Achse des Stabs gedreht ist – er dreht y und z des Stabs, '
      + 'die gestrichelte Faser und die Linienlager quer'),
  }), angabe.einheit);
}

/** Wie die Steifigkeiten eines Stabs im System analytisch heissen, je Feld der Linie. */
const STEIFIGKEITEN = {
  ei: {
    name: t('Biegesteifigkeit'),
    titel: t('Ein Vielfaches von EI, etwa 2 oder 1/3 – ∞, getippt auch «inf»: der Stab biegt sich nicht'),
  },
  ea: {
    name: t('Dehnsteifigkeit'),
    titel: t('Ein Vielfaches von EA, etwa 2 oder 1/3 – ∞, getippt auch «inf»: der Stab dehnt sich nicht'),
  },
};

/**
 * Im System analytisch: die Steifigkeiten der gewählten Stäbe als
 * Vielfache von EI und EA -- «∞» heisst biege- oder dehnstarr. Welche
 * Felder es sind und ob sie ∞ nehmen, sagt der Katalog (`felder` der
 * Linie).
 */
function steifigkeitszeilen(a, wert, setzen) {
  return Object.entries(katalog('felder', a.bs.klassen.linie)).filter(([, f]) => f.bruch)
    .map(([feld, f]) => cadZeile(STEIFIGKEITEN[feld]?.name ?? f.heisst, bruchfeldMitVar({
      wert: wert(feld), unendlich: f.unendlich, titel: STEIFIGKEITEN[feld]?.titel, beiAenderung: setzen(feld),
    }), `· ${f.heisst}`));
}

/**
 * Eine Linie: Querschnitt -- «kein Stab» heisst nur eine Linie --, beim
 * Stab das Material, die Zugseite oder im Raum der Drehwinkel β und die
 * Gelenke. Die Bettung steht eingeklappt darunter: sie braucht man selten
 * (Benutzer, 2026-10-23). Im System analytisch ist jede Linie ein Stab, mit
 * einem Vielfachen von EI und EA statt Querschnitt und Material, und ohne
 * Bettung.
 */
function linienEigenschaften(a, z, linien) {
  // Ein neuer Stab bekommt das Material, das das Werkzeug vorgibt -- sonst fehlte es ihm.
  const { gewaehlt, wert, setzen } = zugleich(a, z, 'linien', linien, (l, feld, zz) => {
    if (feld === 'querschnitt' && l.querschnitt && !l.material) l.material = vorgabeMaterial(a, zz);
  });
  const art = a.bs.art;
  const staebe = gewaehlt.filter(istStab);
  const material = gemeinsam(staebe.map((l) => l.material));
  // Die gestrichelte Faser legt der Drehwinkel β, wo die Linie einen hat --
  // im Raum --, sonst ihre Richtung: dort heisst der Schalter Zugseite. Bis
  // 2026-12-11 fragte die Seite, ob das System im Raum liegt.
  const mitDrehung = 'drehung' in katalog('felder', a.bs.klassen.linie);
  const querschnitte = mitQuerschnitt(art);
  const inhalt = querschnitte ? [
    cadZeile(t('Querschnitt'), querschnittWahl(art, z, wert('querschnitt'), setzen('querschnitt'), material)),
    nurMitMaterialHinweis(art, z, material),
  ] : steifigkeitszeilen(a, wert, setzen);
  if (staebe.length) {
    // «gemäss Querschnitt» nur, wenn jeder Querschnitt der gewählten Stäbe eines mitbringt.
    const bringt = querschnitte
      && staebe.every((l) => bringtMaterial(art, z.querschnitte.find((q) => q.kennung === l.querschnitt)));
    const { gelenk } = texte(art);
    inhalt.push(
      querschnitte ? cadZeile(t('Material'), materialWahl(art, z, bringt, material, setzen('material'))) : null,
      mitDrehung ? null : zugseitenzeile(a, z, linien),
      schalterzeile(t('Gelenk Anfang'), jaNein(wert('gelenk_anfang'), setzen('gelenk_anfang'),
        t('{gelenk} am Anfang', { gelenk }))),
      schalterzeile(t('Gelenk Ende'), jaNein(wert('gelenk_ende'), setzen('gelenk_ende'), t('{gelenk} am Ende', { gelenk }))),
    );
  }
  // β dreht jede Linie -- mit einem Linienlager auch eine ohne Stab.
  if (mitDrehung) inhalt.push(drehwinkelzeile(a, wert, setzen));
  const linienlager = systemkatalog(art, 'linienlager');
  const gebettet = gewaehlt.some((l) => linienlager.some(({ feld }) => l[feld] !== 'frei'));
  // Linienlager hat das System analytisch nicht: ihre Lösung wäre kein Polynom.
  if (linienlager.length) {
    inhalt.push(el('button.cad-aufklapper', {
      type: 'button', text: `${a.bs.bettungOffen ? '▾' : '▸'} ${gebettet ? t('Bettung · gesetzt') : t('Bettung')}`,
      title: t('Linienlager {lager}: fest oder gebettet', { lager: linienlager.map((x) => x.kurz).join(', ') }),
      on: { click: () => { a.bs.bettungOffen = !a.bs.bettungOffen; a.neuZeichnen(); } },
    }));
    if (a.bs.bettungOffen) inhalt.push(...lagerAnLinie(a, wert, setzen));
  }
  // Im System analytisch sagt der Kern die Länge genau: «√2·L».
  if (gewaehlt.length === 1) inhalt.push(laengenzeile(a, z, gewaehlt[0], a.bs.laengen?.[gewaehlt[0].kennung]));
  inhalt.push(...meldungszeilen(a, linien));
  return {
    titel: auswahltitel(a, linien, 'linien'),
    inhalt: inhalt.filter(Boolean),
  };
}

// -- Lasten ------------------------------------------------------------------

/**
 * Die gewählten Lasten: ihr Lastfall und -- sind sie von derselben Art --
 * ihre Felder, mit «Var», wo sie sich unterscheiden. Ändert man den
 * Lastfall, zeigt die Zeichnung danach dessen Lasten -- sonst verschwände
 * die Last unter dem Zeiger.
 */
function lastEigenschaften(a, z, kennungen) {
  const da = kennungen.map((k) => lastVon(z, k));
  // Die Lasten hängen an ihren Linien, nicht in einer Liste -- darum nicht `zugleich`.
  const wert = (feld) => gemeinsam(da.map((d) => feldwert(d.last, feld)));
  const setzen = (feld) => (w) => a.aendern((zz) => {
    for (const k of kennungen) {
      const neu = lastVon(zz, k);
      if (neu) feldSetzen(neu.last, feld, w);
    }
  });
  const amKnoten = gemeinsam(da.map((d) => Boolean(d.knoten)));
  const inhalt = [lastfallZeile(z, wert('lastfall'), (w) => {
    setzen('lastfall')(w);
    lastfallWaehlen(a, a.bs, w);
  }, t('Zu welchem Lastfall die Lasten gehören'))];
  if (amKnoten !== VAR && wert('art') !== VAR) {
    const [{ last }] = da;
    inhalt.push(...lastFelder(a, wert, setzen, amKnoten ? 'knoten' : 'linie',
      da.length === 1 ? genommen(frischeAntwort(a), last.kennung, last.lastfall) : null));
  } else {
    inhalt.push(el('p.cad-hinweis-klein', { text: t('Verschiedene Arten – ihre Werte einzeln bearbeiten.') }));
  }
  if (da.length === 1) {
    const wo = da[0].knoten ? t('an {knoten}', { knoten: da[0].knoten })
      : t('auf {stab}', { stab: a.adapter.name(a, da[0].linie.kennung) });
    inhalt.push(el('p.cad-info', { text: wo }));
  }
  inhalt.push(...meldungszeilen(a, kennungen));
  const artText = (amKnoten ? knotenlastart : lastart)(a.bs.art, da[0].last.art).beschriftung;
  return {
    titel: da.length === 1 ? `${a.adapter.name(a, kennungen[0])} · ${artText}` : t('{n} Lasten', { n: da.length }),
    inhalt: inhalt.filter(Boolean),
  };
}
