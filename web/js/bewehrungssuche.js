/**
 * bewehrungssuche.js -- das Werkzeug, das die Bewehrung einer Platte sucht.
 *
 * Ein Kapitel der Platte (`SUCHE`, eingereiht in `plattenkapitel.js`): der
 * Modus, Teilungen und Durchmesser, die Obergrenze je Lage und der Knopf,
 * der einmal sucht und das Ergebnis in die Lagen schreibt. Gesucht wird im
 * Kern (`api.bewehrungSuchen`); hier stehen die Maske und, ob gerade
 * gesucht wird.
 */

import { api } from './api.js';
import { erklaerung, feld, hakenSchalter, wahlSchalter } from './bausteine.js';
import { geprueftTun } from './maske.js';
import { el, melden, zahlfeld } from './dom.js';
import { t } from './sprache.js';
import {
  aendern, eintragAendern, feldangabe, katalog, kernAntwort, projektAendern, zustand,
} from './zustand.js';

/**
 * Welche Platte gerade durchsucht wird.
 *
 * Nur das: der Knopf soll währenddessen «sucht …» heissen und nicht zweimal
 * auslösen. Das Ergebnis steht danach in den Lagen und in der
 * Zusammenfassung -- dort sieht man, ob es aufgeht. Ein Satz daneben, grün
 * oder rot, sagte dasselbe ein zweites Mal und blieb stehen, bis man etwas
 * anderes tat.
 *
 * Ausserhalb des Projekts: das ist ein Vorgang und keine Eigenschaft der
 * Platte, und niemand will ihn in der abgelegten Datei.
 */
const laufendeSuche = new Set();

/** Das Kapitel der Suche -- solange sie läuft, heisst sein Knopf «sucht …». */
export const SUCHE = {
  schluessel: 'automatik',
  name: t('Bewehrung suchen'), titel: t('Automatische Bewehrung'),
  inhalt: automatikInhalt,
  stand: (q) => (laufendeSuche.has(q.kennung) ? { an: true, text: t('sucht …') }
    : { an: false, text: q.automatik_dicke ? t('mit Dicke') : '' }),
};

/**
 * Was «Bügel mitsuchen» bewirkt. Seit 2026-11-19 trägt die Querkraft dann,
 * was die Bügelsuche findet, und die Längssuche lässt sie weg (Benutzer).
 */
const BUEGEL_MITSUCHEN = [
  [t('an', {}, 'schalter'),
    t('erst die Längsbewehrung ohne die Querkraft, dann die Bügel für sie – keine, wo es ohne geht')],
  [t('aus', {}, 'schalter'),
    t('die Längsbewehrung wird auch gegen die Querkraft gesucht, mit den Bügeln, wie sie liegen')],
];

/**
 * «Automatische Bewehrung» -- die Bewehrung suchen lassen, statt sie zu setzen.
 *
 * Ein einzelner Knopf, kein Automatismus im Hintergrund: was hier
 * herauskommt, wird in die Lagen geschrieben und steht dann da wie eine
 * Eingabe von Hand -- man sieht es, kann es ändern und kann es lassen.
 * Eine Bewehrung, die sich bei jeder Zahl neu setzt, wäre keine Eingabe mehr.
 *
 * Gesucht wird gegen die Nachweise, die eingeschaltet sind. Die Schalter
 * weiter unten steuern damit unmittelbar, wonach gesucht wird.
 */
function automatikInhalt(querschnitt) {
  const aendern = (veraenderer) => eintragAendern(querschnitt.kennung, veraenderer);
  const quer = querschnitt.automatik_querkraft === true;
  const dicke = querschnitt.automatik_dicke === true;

  // Die Teilungen als Text: «100, 150» liest und tippt sich schneller als
  // eine Liste aus Zahlenfeldern mit Plus- und Minusknöpfen. Was keine
  // Teilung ist, weist das Feld ab, mit dem Satz des Kerns, und die alten
  // bleiben -- bis 2026-11-19 wurde aus «-150» still 150 und aus «abc»
  // nichts. Leer gelassen: die alten wieder, wie bei einem Zahlenfeld.
  const teilungsfeld = (feld, titel) => {
    const alt = (querschnitt[feld] || []).join(', ');
    return el('input', {
      type: 'text', value: alt, title: titel,
      on: {
        change: async (e) => {
          const teile = e.target.value.split(/[\s,;]+/).filter(Boolean);
          const zahlen = teile.map(Number);
          const keine = teile.find((_, i) => !Number.isFinite(zahlen[i]));
          if (!teile.length) {
            e.target.value = alt;
            return;
          }
          const grund = keine !== undefined ? t('«{wert}» ist keine Zahl', { wert: keine })
            : await geprueftTun(() => aendern((q) => { q[feld] = zahlen; }));
          if (!grund) return;
          melden(t('{grund}: «{alt}» bleibt.', { grund, alt }), true);
          e.target.value = alt;
        },
      },
    });
  };
  const hakenzeile = (an, setzen, text, zusatz = el('span')) => el('div.duktilitaetszeile.ist-breit', {}, [
    hakenSchalter(an, setzen, text),
    el('span.postenname', { text }),
    zusatz,
  ]);

  // Die Modi kommen aus dem Kern: ihre Namen stehen dort, wo sie gesucht
  // werden, und nicht ein zweites Mal hier. Ein Schalter mit den Modi
  // untereinander, ohne Beschriftung davor -- der längste braucht die Zeile.
  return [el('div.automatik', {}, [
    wahlSchalter({
      werte: katalog('suchmodi'),
      gewaehlt: querschnitt.automatik_modus,
      titel: t('Modus. Ohne Kräfte: Duktilität, sprödes Versagen, Riss unter Zwang'),
      setzen: (v) => aendern((q) => { q.automatik_modus = v; }),
      klasse: '.ist-senkrecht',
    }),
    // Ein Schalter neben dem Modus: je Dicke sucht das Werkzeug im gewählten
    // Modus. Die Mindestdicke gehört dazu und steht nur dann da.
    hakenzeile(dicke, (wert) => aendern((q) => {
      q.automatik_dicke = wert;
    }), t('Plattendicke optimieren')),
    ...(dicke ? [feld(t('Mindestdicke'), zahlfeld({
      wert: querschnitt.automatik_mindestdicke, schritt: 10,
      angabe: feldangabe('querschnitt', 'automatik_mindestdicke'),
      titel: t('Dünner sucht die Dickenoptimierung keine Platte'),
      beiAenderung: (v) => aendern((q) => { q.automatik_mindestdicke = v; }),
    }), 'mm')] : []),
    feld(t('Teilungen'), teilungsfeld('automatik_teilungen',
      t('mm, durch Komma getrennt. Grund und Zulage einer Lage: gleiche Teilung')), 'mm'),
    // Leer heisst: kein Mindestdurchmesser -- dann darf eine Lage leer
    // bleiben. Die Null zeigt das Feld darum als leer, und die Pfeile gehen
    // wie bei der Obergrenze durch die Durchmesser: von leer aus auf 2 mm
    // hiesse einen Stab, den es nicht gibt.
    feld(t('Mindestdurchmesser'), zahlfeld({
      wert: querschnitt.automatik_mindestdurchmesser || null,
      stufen: katalog('durchmesser'), angabe: feldangabe('querschnitt', 'automatik_mindestdurchmesser'),
      titel: t('Grundbew. jeder Lage mindestens mit diesem ⌀; leer: Lage darf leer bleiben'),
      leer: 0,
      beiAenderung: (v) => aendern((q) => { q.automatik_mindestdurchmesser = v; }),
    }), 'mm'),
    ...obergrenze(querschnitt, aendern),
    hakenzeile(querschnitt.automatik_y_wie_x === true, (wert) => aendern((q) => {
      q.automatik_y_wie_x = wert;
    }), t('y-Grundbew. wie x')),
    hakenzeile(quer, (wert) => aendern((q) => {
      q.automatik_querkraft = wert;
    }), t('Bügel mitsuchen'), erklaerung(BUEGEL_MITSUCHEN)),
    ...(quer ? [feld(t('Bügelteilungen'),
      teilungsfeld('automatik_querkraft_teilungen', t('mm, Raster quadratisch: s_x = s_y')),
      'mm')] : []),
    automatikLeiste(querschnitt),
  ])];
}

/**
 * Die Obergrenze je Lage: Grund und Zulage je als ⌀ @ Teilung, gebaut wie
 * die Lagenzeilen. Es zählt nur die Summe -- wie die Suche sie verteilt, ist
 * frei. Die Summe rechnet der Kern (`obergrenzen` der Lösung).
 */
function obergrenze(querschnitt, aendern) {
  const zeile = (welcher, name) => {
    const posten = querschnitt.automatik_grenze[welcher];
    const setzen = (feldname, wert) => aendern((q) => {
      q.automatik_grenze[welcher][feldname] = wert;
    });
    return el('div.postenzeile', { class: posten.durchmesser > 0 ? '' : 'ist-leer' }, [
      el('span'),
      el('span.postenname', { text: name }),
      el('span.zeichen', { text: '⌀' }),
      zahlfeld({
        wert: posten.durchmesser || null, stufen: katalog('durchmesser'),
        angabe: feldangabe('posten', 'durchmesser'),
        titel: t('⌀ in mm; Grund und Zulage leer: keine Obergrenze'),
        leer: 0,
        beiAenderung: (v) => setzen('durchmesser', v),
      }),
      el('span.zeichen', { text: '@' }),
      zahlfeld({
        wert: posten.abstand, schritt: 25, angabe: feldangabe('posten', 'abstand'), titel: t('Teilung in mm'),
        beiAenderung: (v) => setzen('abstand', v),
      }),
      el('span.einheit', { text: 'mm' }),
    ]);
  };
  return [
    feld(t('Obergrenze je Lage'),
      el('span.obergrenze', { text: zustand.loesung?.obergrenzen?.[querschnitt.kennung] ?? '…' }),
      '', t('Grund + Zulage zusammen, in allen Modi; wie die Suche es verteilt, ist frei')),
    zeile('grund', t('Grund')),
    zeile('zulage', t('Zulage')),
  ];
}

function automatikLeiste(querschnitt) {
  const kennung = querschnitt.kennung;
  const laeuft = laufendeSuche.has(kennung);
  const dicke = querschnitt.automatik_dicke === true;
  return el('div.automatik-leiste', {}, [
    el('button.knopf.knopf-haupt', {
      class: laeuft ? 'ist-am-suchen' : '',
      title: dicke ? t('Dünnste Platte suchen, Dicke und Bewehrung übernehmen')
        : t('Einmal suchen, Ergebnis in die Lagen'),
      disabled: laeuft,
      on: { click: () => bewehrungErmitteln(kennung) },
    }, laeuft
      // Ein Balken, der läuft: die Suche dauert je nach Platte ein paar
      // Zehntelsekunden bis zu Sekunden. Ein Knopf, der bloss grau wird,
      // sieht in dieser Zeit aus wie einer, der nichts getan hat.
      ? [el('span.laufbalken'), el('span', { text: t('sucht …') })]
      : [el('span', { text: dicke ? t('Dicke und Bewehrung suchen') : t('Bewehrung suchen') })]),
  ]);
}

/**
 * Einmal suchen und das Ergebnis in die Lagen schreiben.
 *
 * Die Lagen bleiben stehen, bis das Ergebnis da ist; dass gesucht wird,
 * zeigt der Laufbalken. Früher wurden sie zuerst geleert -- dafür musste
 * die Oberfläche wissen, welche Posten der Kern sucht, und wusste es bald
 * nicht mehr (die Anhebung der y-Lagen kam dort nie an). Was herauskam,
 * sagt jetzt die Meldung, auch wenn dieselben Durchmesser zurückkommen.
 */
async function bewehrungErmitteln(kennung) {
  laufendeSuche.add(kennung);
  aendern();
  try {
    const antwort = await kernAntwort((p) => api.bewehrungSuchen(p, kennung));
    // Übernommen wird, was gefunden ist -- auch Bügel allein: geht die
    // Längsbewehrung nicht auf, etwa an der Biegung, passen sie zu der, die
    // liegen bleibt. Bis 2026-11-19 gingen sie dann verloren.
    if (antwort.gefunden || antwort.buegel?.gefunden) {
      // Der Kern gibt das fertige Projekt zurück; übernommen wird die eine
      // gesuchte Platte, damit die anderen unberührt bleiben -- mit der
      // neuen Dicke, wenn sie gesucht wurde.
      projektAendern((p) => {
        const alt = p.querschnitte.findIndex((x) => x.kennung === kennung);
        const neu = antwort.projekt?.querschnitte?.find((x) => x.kennung === kennung);
        if (alt >= 0 && neu) p.querschnitte[alt] = neu;
      });
    }
    melden(antwort.begruendung, !antwort.gefunden);
    // Was die Suche sonst sagt: zu den Bügeln und zur Duktilität, die sie
    // nicht mitsucht. Bis 2026-11-19 verschwiegen.
    if (antwort.buegel) melden(t('Bügel: {meldung}', { meldung: antwort.buegel.begruendung }), !antwort.buegel.gefunden);
    if (antwort.duktilitaet) melden(antwort.duktilitaet, antwort.duktilitaet_erfuellt === false);
  } catch (fehler) {
    melden(String(fehler.message || fehler), true);
  } finally {
    // Zuletzt und immer. Hing das Neuzeichnen am Zweig, blieb der Knopf auf
    // «sucht …» stehen, und man musste ein zweites Mal drücken.
    laufendeSuche.delete(kennung);
    aendern();
  }
}
