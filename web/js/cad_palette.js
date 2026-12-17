/**
 * cad_palette.js -- die Seitenleiste des Zeichenfensters.
 *
 * Sie steht rechts neben der Zeichnung und ist so hoch wie diese; ist das
 * Zeichenfenster schmaler als 640 px, etwa auf dem Handy, steht sie
 * darunter (Benutzer, 2026-11-27). Bis dahin schwebte ein Fenster von
 * 224 px in der Zeichnung, das man verschieben und zuklappen konnte, und
 * die Vorlagen hatten ein eigenes von 300 px. Wo die Seitenleiste steht und wie
 * breit sie ist, sagt das Stilblatt (60-zeichenfenster.css).
 *
 * Was darin steht, setzt `paletteZeichnen` je nach Lage: in Ruhe die
 * Koordinaten des Zeigers, Raster und Fang; während eines Befehls seine
 * Frage, die Eingabefelder -- je Achse eines -- und die Hilfen, darunter
 * die Felder dessen, was das Werkzeug anlegt; bei einer Auswahl, was die
 * App zu ihr zeigt. Im Raum steht in Ruhe und während eines Befehls dazu
 * die Arbeitsebene (cad_raum.js). Die Zeilen darin (`cadZeile`,
 * `schalterzeile`) sind dieselben, aus denen die Apps ihre Eigenschaften
 * bauen.
 */

import { hakenSchalter, wahlSchalter } from './bausteine.js';
import { zahlText } from './cad_ansicht.js';
import {
  feldeinheiten, feldnamen, felderLeeren, hilfstext, taste as eingabeTaste, zeigerFang,
} from './cad_eingabe.js';
import { EBENEN, ebeneSetzen } from './cad_raum.js';
import { el, zahlfeld } from './dom.js';
import { t } from './sprache.js';

/** Die Seitenleiste: oben ihr Titel, darunter, was gerade gilt -- es rollt, wenn es länger ist. */
export function paletteBauen() {
  const titel = el('span.cad-palette-titel');
  const koerper = el('div.cad-palette-koerper');
  const knoten = el('div.cad-palette', {}, [el('div.cad-palette-kopf', {}, [titel]), koerper]);
  return {
    knoten,
    /**
     * Titel und Inhalt setzen. Gebaut wird der Inhalt (`bauen()`) nur, wenn
     * `schluessel` ein anderer ist: Felder mit Fokus bleiben, und was eine
     * App aufhebt und wieder einsetzt -- die Felder einer Vorlage --, bleibt,
     * wo es steht.
     */
    setzen(text, bauen, schluessel = null) {
      titel.textContent = text;
      if (schluessel !== null && koerper.dataset.schluessel === schluessel) return;
      koerper.dataset.schluessel = schluessel ?? '';
      koerper.replaceChildren(...bauen().filter(Boolean));
    },
    koerper,
  };
}

// ===========================================================================
// Zeilen
// ===========================================================================

/** Eine Zeile in der Seitenleiste: Beschriftung, Feld, Einheit. */
export function cadZeile(beschriftung, eingabe, einheit = '') {
  return el('label.cad-zeile', {}, [
    el('span', { text: beschriftung }), eingabe, einheit ? el('span.einheit', { text: einheit }) : el('span'),
  ]);
}

/**
 * Wie `cadZeile`, für einen Schalter -- ein «div», kein «label»: ein Klick auf
 * den Text löste sonst die erste Stellung aus.
 */
export function schalterzeile(beschriftung, schalter, zusatz = '') {
  return el('div.cad-zeile', {}, [
    el('span', { text: beschriftung }), schalter, zusatz ? el('span.einheit', { text: zusatz }) : el('span'),
  ]);
}

// ===========================================================================
// Inhalt
// ===========================================================================

/** Die Koordinaten des Zeigers, mit Einheit -- in der Ruhe oben in der Seitenleiste. */
export function lageZeichnen(a) {
  const ziel = a.teile.lage;
  if (!ziel) return;
  const f = zeigerFang(a);
  const { stellen: s, einheit: e } = a.einstellung;
  ziel.textContent = f ? a.adapter.achsen.map((x, i) => `${x} ${zahlText(f.p[i], s)} ${e}`).join('   ') : '';
}

/**
 * Die Arbeitsebene im Raum: welche, als Schalter, und wo, als Zahlenfeld --
 * dorthin zeigt ein Klick ins Leere. In der Ebene nichts.
 */
function ebenenzeilen(a) {
  if (!a.raum) return [];
  const { achse, lage } = a.v.ebene;
  const name = a.adapter.achsen[achse];
  return [
    schalterzeile(t('Ebene'), wahlSchalter({
      werte: EBENEN.map((x) => ({ wert: x.achse, beschriftung: x.kurz, titel: x.name })),
      gewaehlt: achse, titel: t('Wo ein Klick ins Leere hinzeigt – E legt sie durch den gefangenen Punkt'),
      setzen: (w) => { ebeneSetzen(a, w); a.neuZeichnen(); }, klasse: '.cad-wahl',
    })),
    cadZeile(t('bei {achse}', { achse: name }), zahlfeld({
      wert: lage, schritt: a.raster, titel: t('Die Lage der Arbeitsebene auf der Achse {achse}', { achse: name }),
      beiAenderung: (w) => { ebeneSetzen(a, achse, w); a.neuZeichnen(); },
    }), a.einstellung.einheit),
  ];
}

/** Was die Arbeitsebene in der Seitenleiste ausmacht -- ändert es sich, baut sie sich neu. */
const ebenenschluessel = (a) => (a.v.ebene ? [a.v.ebene.achse, a.v.ebene.lage] : null);

/** Ein Feld der Punkteingabe: schmal, rechtsbündig, ohne Pfeile. */
function eingabefeld(a, i, name) {
  const feld = el('input.cad-eingabe', {
    type: 'text', inputMode: 'decimal', value: a.eingabe.felder[i], placeholder: name,
    title: name, autocomplete: 'off',
    on: {
      input: (e) => { a.eingabe.felder[i] = e.target.value; },
      keydown: (e) => {
        // Buchstaben gehören den Hilfen, auch wenn ein Feld den Fokus hat.
        if (e.key.length === 1 && /[a-zA-Z]/.test(e.key) && !e.ctrlKey && !e.metaKey) {
          if (eingabeTaste(a, e)) {
            e.preventDefault();
            a.neuZeichnen();
          }
        }
      },
    },
  });
  feld.dataset.feld = String(i);
  return feld;
}

function hilfsknopf(a, zeichen, titel, tun, an = false) {
  return el('button.cad-hilfe', {
    type: 'button', title: titel, class: an ? 'ist-an' : '',
    on: { click: (e) => { e.preventDefault(); tun(); a.neuZeichnen(); } },
  }, [zeichen]);
}

/** Der Teil der Seitenleiste, der während eines Befehls nach dem Punkt fragt -- je Achse ein Feld und eine Taste. */
function punkteingabe(a) {
  const pe = a.eingabe;
  const einheiten = feldeinheiten(a);
  const modus = (wert, text, titel) => el('button.schalter-halb', {
    type: 'button', text, title: titel, class: pe.modus === wert ? 'ist-an' : '',
    on: { click: () => { pe.modus = wert; felderLeeren(pe); a.neuZeichnen(); } },
  });
  const fake = (k) => ({ key: k, preventDefault() {} });
  return [
    pe.bindung
      ? el('div.cad-bindung-zeile', {}, [
        el('span.cad-bindungsmarke', { text: pe.bindung.text }),
        el('button.weg', {
          type: 'button', text: '×', title: t('Bindung lösen (Esc)'),
          on: { click: () => { pe.bindung = null; a.neuZeichnen(); } },
        }),
      ])
      : el('span.schalter.cad-modus', {}, [
        modus('rel', 'Δ', t('Relativ zum Bezugspunkt')),
        modus('abs', t('abs'), t('Absolut')),
        modus('polar', 'L∠', t('Länge und Winkel ab dem Bezugspunkt')),
      ]),
    el('div.cad-felder', {}, [
      ...feldnamen(a).flatMap((name, i) => (name
        ? [eingabefeld(a, i, name), el('span.einheit', { text: einheiten[i] })] : [])),
      el('button.knopf.knopf-klein', {
        type: 'button', text: '↵', title: t('Punkt setzen (Enter)'),
        on: { click: () => a.getipptLiefern() },
      }),
    ]),
    el('div.cad-hilfen', {}, [
      // Was der Befehl selbst an Tasten hat -- beim Verschieben D.
      ...(a.befehl?.tasten || []).map((x) => hilfsknopf(
        a, x.zeichen, x.titel, () => x.tun(a, a.befehl), x.an?.(a.befehl))),
      hilfsknopf(a, 'R', t('Bezugspunkt auf den gefangenen Punkt (R)'), () => eingabeTaste(a, fake('r'))),
      ...a.adapter.achsen.map((x, i) => hilfsknopf(
        a, x.toUpperCase(), t('Entlang {achse} ({taste})', { achse: x, taste: x.toUpperCase() }),
        () => eingabeTaste(a, fake(x)), pe.bindung?.art === 'achse' && pe.bindung.achse === i)),
      hilfsknopf(a, '∥', t('Parallel zu einer Linie (P)'), () => eingabeTaste(a, fake('p')),
        pe.warten === 'parallel' || pe.bindung?.art === 'parallel'),
      hilfsknopf(a, '⊥', t('Senkrecht zu einer Linie (S)'), () => eingabeTaste(a, fake('s')),
        pe.warten === 'senkrecht' || pe.bindung?.art === 'senkrecht'),
      hilfsknopf(a, 'M', t('Mitte zweier Punkte (M)'), () => eingabeTaste(a, fake('m')),
        pe.warten?.art === 'mitte'),
    ]),
    a.befehl?.kopie ? el('label.cad-zeile', {}, [
      el('span', { text: t('Anzahl') }),
      el('input', {
        type: 'number', min: 1, step: 1, value: a.befehl.anzahl,
        on: { input: (e) => { a.befehl.anzahl = Number(e.target.value) || 1; a.obenBald(); } },
      }),
    ]) : null,
  ];
}

/**
 * Füllt die Seitenleiste. Neu gebaut wird ihr Inhalt nur, wenn sich die
 * Lage ändert -- nicht bei jeder Zeigerbewegung, sonst verlöre ein Feld beim
 * Tippen den Fokus.
 */
export function paletteZeichnen(a) {
  const pal = a.teile.palette;
  if (a.befehl) {
    const pe = a.eingabe;
    const neuTeil = a.befehl.neu ? a.adapter.neuEigenschaften?.(a, a.befehl.neu) : null;
    const schluessel = JSON.stringify([
      'befehl', a.befehl.name, pe.modus, pe.runde, pe.bindung?.text, pe.warten?.art || pe.warten,
      a.befehl.kopie ? a.befehl.anzahl : null, neuTeil?.schluessel ?? null,
      (a.befehl.tasten || []).map((x) => !!x.an?.(a.befehl)), ebenenschluessel(a),
    ]);
    pal.setzen(hilfstext(a) || a.befehl.frage(a), () => [
      ...punkteingabe(a),
      ...ebenenzeilen(a),
      neuTeil?.inhalt.length
        ? el('div.cad-neu', {}, [el('div.cad-neu-titel', { text: t('Neu') }), ...neuTeil.inhalt]) : null,
    ], schluessel);
    return;
  }
  if (a.auswahl.size) {
    const teil = a.adapter.eigenschaften(a);
    pal.setzen(teil.titel, () => teil.inhalt,
      JSON.stringify(['auswahl', a.version, [...a.auswahl], teil.schluessel ?? null]));
    return;
  }
  pal.setzen(t('Zeiger'), () => ruhe(a), JSON.stringify(['ruhe', a.raster, a.fang, ebenenschluessel(a)]));
  a.teile.lage = pal.koerper.querySelector('.cad-lage');
  lageZeichnen(a);
}

/**
 * Die Seitenleiste in Ruhe: wo der Zeiger steht, das Raster als Schalter
 * mit seinen Stufen -- Auswahllisten gibt es nur für die Wahl eines
 * Materials (Benutzer, 2026-10-23) -- und der Fang, ein Schalter, kein Haken
 * (Benutzer, 2026-11-19). Sie baut sich neu, wenn Raster oder Fang
 * wechseln: beide stehen in ihrem Schlüssel.
 */
function ruhe(a) {
  // Ein Fenster mit genauen Koordinaten schreibt seine Stufen als Bruch: «L/8».
  const stufe = a.modell.koordinaten.text || String;
  const raster = wahlSchalter({
    werte: a.einstellung.raster.stufen.map((r) => ({ wert: r, beschriftung: stufe(r, a.einstellung.einheit) })),
    gewaehlt: a.raster, setzen: (w) => { a.raster = w; a.neuZeichnen(); },
    titel: t('Raster in {einheit}: daran fängt der Zeiger', { einheit: a.einstellung.einheit }), klasse: '.cad-wahl.cad-rasterwahl',
  });
  const fang = hakenSchalter(a.fang, (w) => { a.fang = w; a.neuZeichnen(); },
    t('Fang an Knoten, Linien und Raster (Alt hält ihn an)'));
  return [
    el('span.cad-lage'),
    el('div.cad-ruhe', {}, [
      el('span', { text: t('Raster in {einheit}', { einheit: a.einstellung.einheit }) }), el('span.cad-fang', {}, [t('Fang'), fang]),
    ]),
    raster,
    ...ebenenzeilen(a),
  ];
}
