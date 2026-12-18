/**
 * pfahl.js -- Mittlere Tafel: Eingaben eines Pfahls.
 *
 * Von oben nach unten:
 *
 *     Pfahl      Bezeichnung, Bohr- oder Mikropfahl, Beschreibung
 *     Eingaben   je eine Kachel mit Sinnbild und dem Wichtigsten
 *                (Benutzer, 2026-11-25), ein Klick öffnet ihr Fenster: je
 *                Gruppe der Vorgaben eine -- Masse, Querschnitt,
 *                Grundwasser, äusserer Widerstand, Fuss, Querlast --, dazu
 *                die Schichten vom Terrain an nach unten, je eine Karte
 *                (Dicke, Boden -- ein Material mit Raumlasten,
 *                Festigkeit und Steifemodul, seit 2026-12-18 --,
 *                drainiert oder undrainiert, die Mantelreibung gerechnet
 *                oder eingegeben), und die Einwirkungen: N_Ed am Kopf,
 *                Druck positiv, H_Ed und -- am frei drehbaren Kopf -- M_Ed
 *
 * Kacheln, Felder, Zeichen und Hinweise kommen aus dem Kern, wie beim
 * Grundbruch (`katalog.vorgaben`, opencivil/pfahl/pfahl.py): nur die Felder,
 * die er mit den gewählten Stellungen liest, beim Umrechnungsfaktor η_a mit
 * dem Grenzwert seiner Grundlage -- aus der Grundlage grau, von Hand bis zu
 * ihm (seit 2026-11-27). Hier stehen nur die Schalter und die
 * Materialien, je bei ihrer Gruppe -- das Wasser seit 2026-11-27 beim
 * Grundwasser, statt der Zahl γ_w. Bis 2026-11-20 standen die Felder hier
 * ein zweites Mal. Gerechnet wird nichts: die Widerstände und die Federn am
 * Kopf stehen rechts in der Zusammenfassung, die Situation und die Verläufe
 * über die Tiefe unter «Diagramme». Einheiten und Grenzen kommen aus dem
 * Katalog (`katalog.felder`), die Stellungen der Schalter und die Hilfe je
 * Kapitel ebenso (`katalog.pfahl`).
 */

import {
  beschreibung, feld, karte, materialFehlt, materialwahl, panel, verhaltenSchalter, wahlBlock,
  wahlSchalter,
} from './bausteine.js';
import { bezeichnung, eingabegruppen, eingabezeilen, namensfeld } from './maske.js';
import { el, zahlfeld } from './dom.js';
import { span } from './mathe.js';
import {
  anfuegenKnopf, fallkopf, fallzeile, schichtKnopf,
} from './faelle.js';
import {
  gruppenkapitel, kapitelFenster, kapitelPanel, standOhne, zeilenstand,
} from './kapitel.js';
import {
  ausVorlage, eintragAendern, feldangabe, katalog, stellung, stellungWort,
} from './zustand.js';
import { t } from './sprache.js';

const aenderer = (pfahl) => (veraenderer) => eintragAendern(pfahl.kennung, veraenderer);

/**
 * Ein Schalter aus den Stellungen des Katalogs: das Wort auf dem Knopf, die
 * Erklärung darüber und, wo er eines nennt, das Bild.
 */
function schalter(gewaehlt, liste, setzen, titel = '') {
  return wahlSchalter({ werte: katalog('pfahl', liste), gewaehlt, setzen, titel });
}

/** Ob R_a,k aus einem Versuch kommt: dann gehen die Schichten nicht in ihn ein. */
function ausVersuch(pfahl) {
  return stellung(katalog('pfahl', 'grundlagen'), pfahl.grundlage).versuch;
}

/** Das Wort einer Stellung, wie der Katalog es nennt: «gerechnet», «frei drehbar». */
function wortVon(liste, wert) {
  return stellungWort(katalog('pfahl', liste), wert);
}

/**
 * Was hinter dem Fragezeichen eines Kapitels steht, wie der Kern es sagt
 * (opencivil/pfahl/hilfe.py): mit den Zahlen, mit denen er rechnet. Bis
 * 2026-12-11 stand die Tafel hier und schrieb sie ab.
 */
function hilfeVon(kapitel) {
  return katalog('pfahl', 'hilfe', kapitel);
}

/** Was eine Stellung bewirkt, wie der Katalog es sagt -- grau unter ihrem Schalter. */
function erklaerungVon(liste, wert) {
  const { titel } = stellung(katalog('pfahl', liste), wert);
  return titel ? el('p.hinweis', { text: titel }) : null;
}

function kopfPanel(pfahl) {
  const aendern = aenderer(pfahl);
  return panel({ schluessel: 'pfahl/Situation', titel: t('Pfahl') }, [
    el('div.unterkapitel', {}, [
      bezeichnung(pfahl, aendern),
      feld(t('Pfahl'), schalter(pfahl.art, 'arten', (w) => aendern((x) => { x.art = w; }),
        t('Bohrpfahl aus Stahlbeton oder Mikropfahl mit einem Tragglied aus Stahl')), ''),
      beschreibung(pfahl, aendern),
    ]),
  ]);
}

/**
 * Eine Schicht als Karte: nur die Zahlen, die ihre Stellungen lesen
 * (`katalog.vorgaben`), die Schalter vor den Zahlen, nach denen sie fragen.
 * Nach der Dicke ihr Boden, ein Material, und womit er trägt: Raumlast,
 * Festigkeit und Steifemodul stehen am Boden (seit 2026-12-18).
 */
function schichtKarte(pfahl, i) {
  const s = pfahl.schichten[i];
  const aendern = (veraenderer) => eintragAendern(pfahl.kennung, (x) => veraenderer(x.schichten[i]));
  const weg = el('button.weg', {
    text: '×', title: t('Schicht entfernen'),
    on: { click: () => eintragAendern(pfahl.kennung, (x) => { x.schichten.splice(i, 1); }) },
  });
  const boden = materialwahl('pfahlschicht', s, 'boden', {
    text: t('Boden'),
    titel: t('Der Boden der Schicht – seine Raumlasten, seine Festigkeit und sein Steifemodul gelten für sie'),
    setzen: (w) => aendern((x) => { x.boden = w; }),
  });
  return karte(t('Schicht {nr}', { nr: i + 1 }), [
    feld(t('Bezeichnung'), namensfeld({
      wert: s.name, setzen: (name) => aendern((x) => { x.name = name; }),
    })),
    ...eingabezeilen('pfahlschicht', s, aendern, {
      dazu: {
        Schicht: {
          nach: [boden.zeile, feld(t('Verhalten'), verhaltenSchalter(s.verhalten,
            (w) => aendern((x) => { x.verhalten = w; })), '')],
        },
        Mantelreibung: {
          vor: [feld(t('Mantelreibung'), schalter(s.mantel, 'mantel',
            (w) => aendern((x) => { x.mantel = w; }), t('Gerechnet aus der Schicht oder eingegeben')),
          '')],
        },
      },
    }),
  ], { zusatz: weg });
}

/** Die Schichten: je eine Karte, vom Terrain an nach unten. */
const SCHICHTEN = {
  schluessel: 'schichten',
  name: t('Schichten'), titel: t('Schichten'),
  hilfe: () => hilfeVon('schichten'),
  inhalt: (pfahl) => [
    ausVersuch(pfahl) ? el('div.leer', {
      text: t('R_a,k kommt aus dem Versuch: die Schichten gehen nicht in den äusseren Widerstand ein.'),
    }) : null,
    pfahl.schichten.length ? null : el('div.leer', { text: t('Ohne Schicht lässt sich R_a,k nicht rechnen.') }),
    ...pfahl.schichten.map((_, i) => schichtKarte(pfahl, i)),
    el('div.unterkapitel', {}, [schichtKnopf(pfahl)]),
  ].filter(Boolean),
  // Grau «kein Boden», solange einer Schicht ihr Boden fehlt.
  stand: (pfahl) => standOhne(
    zeilenstand(pfahl.schichten, (n) => t('{n} {n:Schicht|Schichten}', { n }), t('keine Schicht')),
    pfahl.schichten.map((x) => materialFehlt('pfahlschicht', x, 'boden')).find(Boolean) || '',
  ),
};

/** Die Kräfte am Kopf: N_Ed und H_Ed, M_Ed nur am frei drehbaren Kopf -- sonst ist es Reaktion. */
function kraefte(pfahl) {
  return [
    ['N_Ed', 50, t('Am Pfahlkopf, Druck positiv, Zug negativ')],
    ['H_Ed', 10, t('Querkraft am Pfahlkopf')],
    pfahl.kopf === 'frei' ? ['M_Ed', 10, t('Moment am Kopf, positiv, wenn es dreht wie H_Ed über dem Kopf')] : null,
  ].filter(Boolean);
}

function kombinationZeile(pfahl, i) {
  const k = pfahl.kombinationen[i];
  const aendern = (veraenderer) => eintragAendern(pfahl.kennung, (x) => veraenderer(x.kombinationen[i]));
  return fallzeile({
    fall: k, aendern, was: t('Kombination'), nameTitel: t('Bezeichnung der Kombination'),
    zahlen: kraefte(pfahl).map(([schluessel, schritt, titel]) => zahlfeld({
      wert: k[schluessel], schritt, angabe: feldangabe('pfahlkombination', schluessel), titel,
      leer: 0, beiAenderung: (v) => aendern((x) => { x[schluessel] = v; }),
    })),
    entfernenTitel: t('Kombination entfernen'),
    entfernen: () => eintragAendern(pfahl.kennung, (x) => { x.kombinationen.splice(i, 1); }),
  });
}

/** Die Kombinationen: je eine Zeile, darunter der Knopf für eine weitere. */
const EINWIRKUNGEN = {
  schluessel: 'kombinationen',
  name: t('Einwirkungen'), titel: t('Einwirkungen'),
  hilfe: () => hilfeVon('einwirkungen'),
  inhalt: (p) => [el('div.unterkapitel', {}, [
    p.kombinationen.length
      ? fallkopf(kraefte(p).map(([schluessel]) => [schluessel.replace('_Ed', '_{Ed}'),
        feldangabe('pfahlkombination', schluessel).einheit]))
      : el('div.leer', { text: t('Ohne Kombination kein Nachweis.') }),
    ...p.kombinationen.map((_, i) => kombinationZeile(p, i)),
    anfuegenKnopf(t('Kombination'), (name) => eintragAendern(p.kennung, (x) => {
      x.kombinationen.push(ausVorlage('pfahlkombination', { name: name(x.kombinationen) }));
    })),
  ])],
  stand: (pfahl) => zeilenstand(pfahl.kombinationen,
    (n) => t('{n} {n:Kombination|Kombinationen}', { n }), t('keine Kombination')),
};

/**
 * Die Kacheln: je Gruppe der Vorgaben eine, mit den Schaltern und
 * Materialien, nach denen sie fragt, dazu Schichten und Einwirkungen. Aus
 * einem Versuch trägt der Fuss mit -- der Versuch hat den ganzen Pfahl
 * belastet --, und er hat keine Kachel.
 */
function kapitel(pfahl) {
  const aendern = aenderer(pfahl);
  const vorgaben = eingabegruppen('pfahl', pfahl, aendern);
  const setzen = (schluessel) => (w) => aendern((x) => { x[schluessel] = w; });
  // Die Wahl eines Materials, wie beim Durchstanzen -- null, wo es nicht
  // wirkt: der Beton nur am Bohrpfahl, das sagt der Kern am Feld.
  const material = (schluessel, text) => materialwahl('pfahl', pfahl, schluessel, {
    text, setzen: setzen(schluessel),
  });
  const bohrpfahl = pfahl.art === 'bohrpfahl';
  const beton = material('beton', t('Beton'));
  const stahl = material('stahl', bohrpfahl ? t('Längsbewehrung') : t('Stahl'));
  const wasser = material('wasser', t('Wasser'));
  const kacheln = [
    gruppenkapitel(vorgaben, 'Pfahl', { zeichen: 'pfahl', werte: ['D', 'L'], hilfe: hilfeVon('pfahl') }),
    gruppenkapitel(vorgaben, 'Querschnitt', {
      zeichen: 'pfahlquerschnitt', werte: ['n', 'phi_l', 'd_a', 't_r'], hilfe: hilfeVon('querschnitt'),
      vor: [beton?.zeile, stahl.zeile,
        bohrpfahl ? null : feld(t('Tragglied'), schalter(pfahl.tragglied, 'tragglieder', setzen('tragglied'),
          t('Ein Stahlrohr oder ein Vollstab')), '')],
      fehlt: beton?.fehlt || stahl.fehlt,
    }),
    SCHICHTEN,
    gruppenkapitel(vorgaben, 'Grundwasser', {
      zeichen: 'grundwasser', werte: ['t_w'], hilfe: hilfeVon('grundwasser'),
      nach: [wasser.zeile],
      fehlt: wasser.fehlt,
    }),
    gruppenkapitel(vorgaben, 'Äusserer Widerstand', {
      zeichen: 'widerstand', wort: wortVon('grundlagen', pfahl.grundlage), werte: ['eta_a'],
      hilfe: hilfeVon('aussen'),
      vor: [wahlBlock(t('Grundlage'), schalter(pfahl.grundlage, 'grundlagen', setzen('grundlage'),
        t('Worauf R_a,k beruht – danach richtet sich, wie gross η_a höchstens ist'))),
      wahlBlock([span('\\eta_a')], schalter(pfahl.umrechnung, 'umrechnungen', setzen('umrechnung'),
        t('Ob η_a der Grenzwert der Grundlage ist oder eine Zahl von Hand'))),
      erklaerungVon('umrechnungen', pfahl.umrechnung)],
    }),
    gruppenkapitel(vorgaben, 'Fuss', ausVersuch(pfahl) ? { zeichen: 'pfahlfuss' } : {
      zeichen: 'pfahlfuss', wort: wortVon('spitzen', pfahl.spitze), werte: ['q_b'], hilfe: hilfeVon('fuss'),
      vor: [wahlBlock(t('Spitzendruck'), schalter(pfahl.spitze, 'spitzen', setzen('spitze'),
        t('Ob und wie der Fuss trägt')))],
      nach: pfahl.spitze === 'rechnen'
        ? [feld(t('Abscheren'), schalter(pfahl.abscheren, 'abscheren', setzen('abscheren'),
          t('Wie der Boden am Fuss bricht, wenn er drainiert trägt')), '')]
        : [],
    }),
    gruppenkapitel(vorgaben, 'Querlast', {
      zeichen: 'querlast', wort: wortVon('koepfe', pfahl.kopf), hilfe: hilfeVon('querlast'),
      vor: [feld(t('Kopf'), schalter(pfahl.kopf, 'koepfe', setzen('kopf'),
        t('Wie der Pfahlkopf gehalten ist')), '')],
    }),
    EINWIRKUNGEN,
  ];
  vorgaben.vollstaendig();
  return [{ titel: '', kapitel: kacheln.filter(Boolean) }];
}

export function pfahlEditor(pfahl) {
  return [kopfPanel(pfahl),
    kapitelPanel(pfahl, kapitel(pfahl), { schluessel: 'pfahl/Kapitel', titel: t('Eingaben') })];
}

/** Das offene Fenster eines Pfahls -- oder null. */
export function pfahlFenster(pfahl, schluessel) {
  return kapitelFenster(pfahl, kapitel(pfahl), schluessel);
}
