/**
 * qa_spannglied.js -- das Spannglied im Zeichenfenster der Querschnittsanalyse.
 *
 * Ein Werkzeug «Spannstahl»: ein Glied je Klick, an einem Knoten, aus einem
 * Spannstahl des Projekts. Alles steht am Glied selbst, wie Durchmesser und
 * Material beim Stab (Benutzer, 2026-11-25): wie viel Stahl, wie es wirkt,
 * die Faktoren der Spannungen nach dem Spannen und nach allen Verlusten, der
 * Verbund.
 *
 * WIE VIEL STAHL (Benutzer, 2026-11-27):
 * Ein Schalter «Menge» wählt, woher die Fläche kommt. Aus einem Erzeugnis:
 * je Art -- Draht, Litze, Stab -- eine Zeile mit den Durchmessern, die
 * Tabelle 7 der Sorte nennt (aus dem Katalog des Materials), und die Anzahl.
 * Eingegeben: die Fläche A_p und die Art, unter denen der Sorte. Gibt es das
 * Gewählte in der Sorte nicht, etwa nach dem Wechsel zu einem Stahl, den es
 * nur in Stäben gibt, ist nichts gewählt, und der Kern sagt grau, was fehlt.
 *
 * DIE SPANNUNGEN (Benutzer, 2026-11-27):
 * Eingegeben sind Faktoren, je höchstens 1, als Zeile wie die Formel:
 * «σ_p0 = [0.70] · f_pk = 1302 N/mm²». Wie die Zeile steht, sagt der
 * Katalog; die Spannung dahinter kommt vom Kern, sobald er das Glied kennt.
 * Bis 2026-11-27 waren σ_p0 und σ_p∞ selbst die Felder.
 *
 * WAS HIER GERECHNET WIRD -- UND WAS NICHT:
 * Nichts. Fläche, Spannungen und Spannkraft eines gezeichneten Glieds kommen
 * mit der Antwort des Kerns zur Zeichnung (`spannglieder`), aus derselben
 * Herleitung wie im Bericht -- auch wie gross es sich zeichnet: ein Kreis
 * mit seiner Fläche.
 *
 * Die Neigung β_p zählt nur mit Vordehnung: welche Wirkung sie zulässt und
 * was ihr Feld sagt, steht im Katalog. Schlaff steht an ihrer Stelle ein
 * Satz, warum sie fehlt -- die Zahl bleibt am Glied, für den Weg zurück.
 */

import { VAR, mitVar, wahlSchalter } from './bausteine.js';
import { zahlText } from './cad_ansicht.js';
import { mitTitel, zahlfeldMitVar } from './cad_app.js';
import { cadZeile, schalterzeile } from './cad_palette.js';
import { el } from './dom.js';
import { stabKreis, stoffzeile } from './qa_elemente.js';
import { t } from './sprache.js';
import { eintragVon, feldangabe, katalog, stellung } from './zustand.js';

/**
 * Wie gross ein Glied sich zeichnet -- ein Kreis mit seiner Fläche, vom
 * Kern; solange er sie nicht kennt, sein Nenndurchmesser. Auch eine ältere
 * Antwort taugt dafür: es ist nur das Bild.
 */
function gliedDurchmesser(a, e) {
  return a.adapter.kern.antwort?.spannglieder?.find((x) => x.kennung === e.kennung)?.durchmesser ?? e.durchmesser;
}

/**
 * Die Art der Elemente, wie qa_elemente.js sie beschreibt -- ein Punkt wie
 * ein Stab, gezeichnet als Kreis mit seiner Fläche.
 */
export const SPANNGLIED = {
  liste: 'spannglieder', klasse: 'spannglied', form: 'punkt', rang: 1,
  felder: gliedFelder,
  titel: (e) => (e ? gliedText(e) : t('Spannglied')),
  info: gliedInfo,
  bild: (a, e, k) => {
    const p = k.ort(e.knoten);
    return p ? [mitTitel(stabKreis(a, p, gliedDurchmesser(a, e), k.klassen(e.kennung, 'cad-spannglied')),
      k.texte(e.kennung))] : [];
  },
  neu: (v) => t('Spannglied {glied}', { glied: gliedText(v) }),
  vorschau: (a, v, [p]) => stabKreis(a, p, v.durchmesser, 'cad-spannglied cad-geist'),
  radius: (a, e) => gliedDurchmesser(a, e) / 2,
};

/** Das Werkzeug, in der Leiste nach der Bewehrung. */
export const SPANNSTAHL = {
  name: 'spannstahl', text: t('Spannstahl'), zeichen: 'cad-spannglied', taste: 's', form: 'knoten',
  titel: t('Spannstahl: ein Spannglied je Klick – Drähte, Litzen oder Stäbe'), art: SPANNGLIED,
};

/** Die Erzeugnisse der Sorte eines Spannstahls, wie Tabelle 7 sie nennt -- leer ohne Spannstahl. */
function erzeugnisse(stahl) {
  const m = stahl && stahl !== VAR ? eintragVon(stahl) : null;
  if (!m || m.art !== 'spannstahl') return [];
  return katalog('materialarten', 'spannstahl', 'erzeugnisse')[m.sorte] || [];
}

/** Das Erzeugnis eines Glieds -- oder null, solange es keines hat. */
function erzeugnisVon(e) {
  return erzeugnisse(e.stahl).find((x) => x.durchmesser === e.durchmesser) || null;
}

/** Die Arten der Sorte eines Spannstahls, für die eingegebene Fläche -- wie Tabelle 7 sie nennt. */
function artenVon(stahl) {
  const da = new Set(erzeugnisse(stahl).map((x) => x.art));
  return katalog('querschnittsanalyse', 'spannglied').arten.filter((a) => da.has(a.wert));
}

/**
 * Was ein Glied ist, in Worten: «4 × Litze ⌀15.7» -- ohne Erzeugnis nur der
 * Durchmesser; mit eingegebener Fläche «Litzen A_p 1800 mm²».
 */
export function gliedText(e) {
  if (e.flaechenangabe === 'flaeche') {
    const art = stellung(katalog('querschnittsanalyse', 'spannglied', 'arten'), e.art);
    return `${art.mehrzahl} A_p ${zahlText(e.flaeche)} mm²`;
  }
  const erz = erzeugnisVon(e);
  return `${e.anzahl} × ${erz ? `${erz.beschriftung} ` : ''}⌀${zahlText(e.durchmesser)}`;
}

/**
 * Was statt der Felder steht, solange kein einzelner Spannstahl gewählt ist
 * -- sonst null. Bei mehreren verschiedenen sagt `beiMehreren` es, ein ganzer
 * Satz.
 */
function ohneStahl(stahl, beiMehreren) {
  if (stahl === VAR) return el('p.cad-hinweis-klein', { text: beiMehreren });
  if (!erzeugnisse(stahl).length) {
    return el('p.cad-hinweis-klein', { text: t('Erst einen Spannstahl wählen – dann seine Drähte, Litzen oder Stäbe.') });
  }
  return null;
}

/**
 * Je Art eine Zeile mit ihren Durchmessern in mm: «Litze ⌀ [12.9 | 15.3 |
 * 15.7]» -- ohne Einheit dahinter, sonst passten vier Stäbe nicht ins
 * Fenster. Gewählt ist, was das Glied hat -- bei mehreren verschiedenen
 * nichts, und ein Satz sagt es.
 */
function erzeugnisZeilen(wert, setzen) {
  const stahl = wert('stahl');
  const fehlt = ohneStahl(stahl,
    t('Die gewählten haben verschiedene Spannstähle – erst einen wählen, dann ihr Erzeugnis.'));
  if (fehlt) return [fehlt];
  const liste = erzeugnisse(stahl);
  const durchmesser = wert('durchmesser');
  const arten = [...new Set(liste.map((x) => x.art))];
  return [
    ...arten.map((art) => {
      const je = liste.filter((x) => x.art === art);
      return schalterzeile(`${je[0].beschriftung} ⌀`, wahlSchalter({
        werte: je.map((x) => ({
          wert: x.durchmesser, beschriftung: zahlText(x.durchmesser),
          titel: t('{bezeichnung}: ⌀{d} mm, {a} mm² je {art}', {
            bezeichnung: x.bezeichnung, d: zahlText(x.durchmesser), a: zahlText(x.flaeche), art: x.beschriftung,
          }),
        })),
        gewaehlt: durchmesser, setzen: setzen('durchmesser'),
        titel: t('{art}: Durchmesser in mm nach Tabelle 7', { art: je[0].beschriftung }), klasse: '.cad-wahl.ist-eng',
      }));
    }),
    durchmesser === VAR ? el('p.cad-hinweis-klein', {
      text: t('Die gewählten unterscheiden sich im Erzeugnis – was man wählt, gilt für alle.'),
    }) : null,
  ];
}

/**
 * Die Felder eines Glieds -- für die Vorgabe des Werkzeugs wie für gewählte
 * Glieder (qa_elemente.js). `info` ist, was der Kern zu einem einzelnen
 * weiss: mit ihm steht hinter jedem Faktor seine Spannung. Die Grenzen
 * jeder Zahl kommen aus dem Kern.
 */
function gliedFelder(wert, setzen, info = null) {
  const sp = katalog('querschnittsanalyse', 'spannglied');
  const angabe = (feld) => feldangabe('spannglied', feld);
  const schalter = (feld, stellungen, titel) => wahlSchalter({
    werte: mitVar(stellungen.map((x) => ({ ...x, beschriftung: x.kurz || x.beschriftung })), wert(feld)),
    gewaehlt: wert(feld), setzen: setzen(feld), titel,
    klasse: stellungen.some((x) => x.zeichen) ? '.cad-wahl.ist-gross' : '.cad-wahl',
  });
  // «σ_p0 = [0.70] · f_pk = 1302 N/mm²» -- die Zahl hinten erst, wenn der Kern sie kennt.
  const faktor = (f) => {
    const gerechnet = info?.werte?.[f.spannung];
    return cadZeile(f.vor, zahlfeldMitVar({
      wert: wert(f.feld), titel: f.titel, schritt: 0.01, angabe: angabe(f.feld), beiAenderung: setzen(f.feld),
    }), gerechnet === undefined ? f.nach : `${f.nach} = ${zahlText(gerechnet, 0)} N/mm²`);
  };
  return [
    stoffzeile('spannglied', 'stahl', wert, setzen),
    schalterzeile(t('Menge'), schalter('flaechenangabe', sp.angaben, t('Woher die Fläche des Glieds kommt'))),
    ...mengenZeilen(wert, setzen, schalter),
    schalter('wirkung', sp.wirkungen, t('Wie das Glied im Widerstand zählt')),
    ...sp.faktoren.map(faktor),
    schalterzeile(t('Verbund'), schalter('verbund', sp.verbunde, t('Ob das Glied mit dem Beton verbunden ist'))),
    ...neigungZeilen(wert, setzen, sp),
  ];
}

/**
 * Was zur Wahl der Menge gehört: aus einem Erzeugnis seine Zeilen und die
 * Anzahl, eingegeben die Fläche und die Art. Haben mehrere Gewählte
 * verschiedene, sagt es ein Satz.
 */
function mengenZeilen(wert, setzen, schalter) {
  const angabe = (feld) => feldangabe('spannglied', feld);
  const zahl = (feld, titel, schritt) => cadZeile(angabe(feld).zeichen || angabe(feld).heisst, zahlfeldMitVar({
    wert: wert(feld), titel, schritt, angabe: angabe(feld), beiAenderung: setzen(feld),
  }), angabe(feld).einheit);
  const menge = wert('flaechenangabe');
  if (menge === VAR) {
    return [el('p.cad-hinweis-klein', {
      text: t('Die gewählten unterscheiden sich in der Menge – erst eine wählen, dann gelten ihre Felder für alle.'),
    })];
  }
  if (menge === 'erzeugnis') {
    return [...erzeugnisZeilen(wert, setzen), zahl('anzahl', t('Wie viele Drähte, Litzen oder Stäbe das Glied hat'), 1)];
  }
  const fehlt = ohneStahl(wert('stahl'),
    t('Die gewählten haben verschiedene Spannstähle – erst einen wählen, dann ihre Art.'));
  return [
    zahl('flaeche', t('Die Fläche des ganzen Glieds'), 10),
    fehlt || schalterzeile(t('Art'), schalter('art', artenVon(wert('stahl')), t('Draht, Litze oder Stab: daran hängt E_p'))),
  ];
}

/** Das Feld der Neigung mit seinem Satz darunter -- oder, wo sie nicht zählt, warum. */
function neigungZeilen(wert, setzen, sp) {
  const wirkung = wert('wirkung');
  const zaehlt = wirkung === VAR || sp.wirkungen.some((w) => w.wert === wirkung && w.neigung);
  if (!zaehlt) return [el('p.cad-hinweis-klein', { text: sp.neigung.ohne })];
  const angabe = feldangabe('spannglied', 'neigung');
  return [
    cadZeile(angabe.heisst, zahlfeldMitVar({
      wert: wert('neigung'), titel: sp.neigung.titel, schritt: 1, angabe, beiAenderung: setzen('neigung'),
    }), angabe.einheit),
    el('p.cad-hinweis-klein', { text: sp.neigung.hinweis }),
  ];
}

/** Was der Kern zu einem gezeichneten Glied weiss -- Erzeugnis, Fläche, Spannkraft --, als Zeilen. */
function gliedInfo(info, e) {
  const w = info?.werte;
  if (!w) return [];
  const vordehnung = e.verbund === 'mit' ? ` · ε_p = ${zahlText(w.eps_p, 2)} ‰` : '';
  return [
    `${w.bezeichnung} · A_p = ${zahlText(w.A_p, 0)} mm²`,
    `σ_p∞ = ${zahlText(w.sigma_pinf, 0)} N/mm²${vordehnung} · P∞ = ${zahlText(w.P_inf, 0)} kN`,
    // Nur geneigt mit Vordehnung: was es von einem gleich gerichteten V_z trägt.
    w.V_p === undefined ? null
      : t('β_p = {neigung}° · lotrecht P∞·sin β_p = {v} kN', { neigung: zahlText(e.neigung, 1), v: zahlText(w.V_p, 1) }),
  ].filter(Boolean).map((zeile) => el('p.cad-info', { text: zeile }));
}
