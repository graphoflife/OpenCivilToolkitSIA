/**
 * erddruck.js -- Mittlere Tafel: Eingaben eines Erddrucks auf eine Wand.
 *
 * Von oben nach unten:
 *
 *     Erddruck   Bezeichnung und Beschreibung
 *     Eingaben   je eine Kachel mit Sinnbild und dem Wichtigsten, ein Klick
 *                öffnet ihr Fenster: die Wand -- Höhe und Neigung, mit
 *                einem Bild, wohin α zählt --, Gelände und Auflast, die
 *                Schichten vom Kopf der Wand an nach unten, je eine Karte
 *                (Dicke, Boden -- ein Material mit Raumlasten und
 *                Festigkeit --, drainiert oder undrainiert), das
 *                Grundwasser mit dem Wasser, ein Material, die Art des
 *                Erddrucks -- je Stellung ein Bild, wie weit die Wand
 *                nachgibt --, Wandreibung und Zugzone, die Bemessung
 *
 * Kacheln, Felder, Zeichen und Hinweise kommen aus dem Kern, wie beim Pfahl
 * (`katalog.vorgaben`, opencivil/erddruck/werk.py): nur die Felder, die er
 * mit den gewählten Stellungen liest -- μ nur beim erhöhten aktiven
 * Erddruck, t_w nur mit Grundwasser, γ_M nur beim Erdwiderstand. Die
 * Stellungen der Schalter, was sie heissen und die Hilfe je Kapitel ebenso
 * (`katalog.erddruck`). Gerechnet wird nichts: die Bemessungswerte stehen
 * rechts in der Zusammenfassung, das Bild der Wand mit Druckfigur, Kräften
 * und Gleitkeil unter «Diagramme» (ed_zeichnung.js).
 */

import {
  beschreibung, feld, karte, materialFehlt, materialwahl, panel, verhaltenSchalter, wahlBlock,
  wahlSchalter,
} from './bausteine.js';
import { neigungsbild } from './ed_zeichnung.js';
import { schichtKnopf } from './faelle.js';
import {
  gruppenkapitel, kapitelFenster, kapitelPanel, standOhne, zeilenstand,
} from './kapitel.js';
import { bezeichnung, eingabegruppen, eingabezeilen, namensfeld } from './maske.js';
import { el } from './dom.js';
import { t } from './sprache.js';
import { eintragAendern, katalog, stellung, stellungWort } from './zustand.js';

const aenderer = (e) => (veraenderer) => eintragAendern(e.kennung, veraenderer);

/**
 * Ein Schalter aus den Stellungen des Katalogs: das Wort auf dem Knopf, die
 * Erklärung darüber und, wo er eines nennt, das Bild.
 */
function schalter(gewaehlt, liste, setzen, titel = '') {
  return wahlSchalter({ werte: katalog('erddruck', liste), gewaehlt, setzen, titel });
}

/** Das Wort einer Stellung, wie der Katalog es nennt: «aktiv», «rau». */
function wortVon(liste, wert) {
  return stellungWort(katalog('erddruck', liste), wert);
}

/** Was eine Stellung bewirkt, wie der Katalog es sagt -- grau unter ihrem Schalter. */
function erklaerungVon(liste, wert) {
  const { titel } = stellung(katalog('erddruck', liste), wert);
  return titel ? el('p.hinweis', { text: titel }) : null;
}

/** Was hinter dem Fragezeichen eines Kapitels steht, wie der Kern es sagt (opencivil/erddruck/hilfe.py). */
function hilfeVon(kapitel) {
  return katalog('erddruck', 'hilfe', kapitel);
}

function kopfPanel(e) {
  const aendern = aenderer(e);
  return panel({ schluessel: 'erddruck/Situation', titel: t('Erddruck') }, [
    el('div.unterkapitel', {}, [bezeichnung(e, aendern), beschreibung(e, aendern)]),
  ]);
}

/**
 * Eine Schicht als Karte: Bezeichnung, Dicke, ihr Boden -- ein Material:
 * Raumlasten und Festigkeit stehen am Boden -- und wie er trägt.
 */
function schichtKarte(e, i) {
  const s = e.schichten[i];
  const aendern = (veraenderer) => eintragAendern(e.kennung, (x) => veraenderer(x.schichten[i]));
  const weg = el('button.weg', {
    text: '×', title: t('Schicht entfernen'),
    on: { click: () => eintragAendern(e.kennung, (x) => { x.schichten.splice(i, 1); }) },
  });
  const boden = materialwahl('erddruckschicht', s, 'boden', {
    text: t('Boden'),
    titel: t('Der Boden der Schicht – seine Raumlasten und seine Festigkeit gelten für sie'),
    setzen: (w) => aendern((x) => { x.boden = w; }),
  });
  return karte(t('Schicht {nr}', { nr: i + 1 }), [
    feld(t('Bezeichnung'), namensfeld({
      wert: s.name, setzen: (name) => aendern((x) => { x.name = name; }),
    })),
    ...eingabezeilen('erddruckschicht', s, aendern, {
      dazu: {
        Schicht: {
          nach: [boden.zeile, feld(t('Verhalten'), verhaltenSchalter(s.verhalten,
            (w) => aendern((x) => { x.verhalten = w; })), '')],
        },
      },
    }),
  ], { zusatz: weg });
}

/**
 * Die Schichten: je eine Karte, vom Kopf der Wand an nach unten. Ohne eine
 * sagt das Fenster, was fehlt, mit dem Satz des Kerns.
 */
const SCHICHTEN = {
  schluessel: 'schichten',
  name: t('Schichten'), titel: t('Schichten'),
  hilfe: () => hilfeVon('schichten'),
  inhalt: (e) => [
    e.schichten.length ? null : el('div.leer', {
      text: t('Noch keine Schicht – die Schichten hinter der Wand von oben nach unten eingeben.'),
    }),
    ...e.schichten.map((_, i) => schichtKarte(e, i)),
    el('div.unterkapitel', {}, [schichtKnopf(e)]),
  ].filter(Boolean),
  // Grau «kein Boden», solange einer Schicht ihr Boden fehlt.
  stand: (e) => standOhne(
    zeilenstand(e.schichten, (n) => t('{n} {n:Schicht|Schichten}', { n }), t('keine Schicht')),
    e.schichten.map((x) => materialFehlt('erddruckschicht', x, 'boden')).find(Boolean) || '',
  ),
};

/**
 * Die Kacheln: je Gruppe der Vorgaben eine, mit den Schaltern und dem
 * Wasser, nach denen sie fragt, dazu nach dem Gelände die Schichten -- sie
 * sind keine Gruppe der Vorgaben. Die Gruppen stehen unter ihrem Schlüssel
 * im Kern, in der Folge ihrer Kacheln. Die Zugzone zählt nur mit dem
 * aktiven Erddruck -- welche Art ihn hat, sagt der Katalog an ihrer
 * Stellung (`zugzone`).
 */
function kapitel(e) {
  const aendern = aenderer(e);
  const vorgaben = eingabegruppen('erddruck', e, aendern);
  const setzen = (schluessel) => (w) => aendern((x) => { x[schluessel] = w; });
  // Das Wasser nur mit Grundwasser -- das sagt der Kern am Feld.
  const wasser = materialwahl('erddruck', e, 'wasser', {
    text: t('Wasser'), titel: t('Das Grundwasser: seine Raumlast ist γ_w'), setzen: setzen('wasser'),
  });
  const mitZugzone = stellung(katalog('erddruck', 'arten'), e.art).zugzone;
  const gruppen = {
    Wand: {
      zeichen: 'ed-wand', werte: ['H', 'alpha'], hilfe: hilfeVon('wand'),
      nach: [neigungsbild('alpha')],
    },
    'Gelände und Auflast': {
      zeichen: 'ed-auflast', werte: ['beta', 'q_G', 'q_Q'], hilfe: hilfeVon('gelaende'),
      nach: [neigungsbild('beta')],
    },
    Grundwasser: {
      zeichen: 'grundwasser', wort: wortVon('grundwasser', e.grundwasser), werte: ['t_w'],
      hilfe: hilfeVon('grundwasser'),
      vor: [feld(t('Grundwasser'), schalter(e.grundwasser, 'grundwasser', setzen('grundwasser'),
        t('Ob hinter der Wand Grundwasser steht')), '')],
      nach: [wasser?.zeile],
      fehlt: wasser?.fehlt || '',
    },
    Erddruck: {
      zeichen: 'ed-art', wort: [wortVon('arten', e.art), wortVon('wandreibungen', e.wandreibung)],
      werte: ['mu'], hilfe: hilfeVon('erddruck'),
      vor: [
        wahlBlock(t('Wie weit die Wand nachgibt'), schalter(e.art, 'arten', setzen('art'),
          t('Danach richtet sich, welcher Erddruck auf die Wand wirkt'))),
        erklaerungVon('arten', e.art),
        feld(t('Wandreibung'), schalter(e.wandreibung, 'wandreibungen', setzen('wandreibung'),
          t('Ob die Wand Reibung aufnimmt')), ''),
        erklaerungVon('wandreibungen', e.wandreibung),
        mitZugzone ? wahlBlock(t('Zugzone'), schalter(e.zugzone, 'zugzonen', setzen('zugzone'),
          t('Was gilt, wo die Kohäsion den aktiven Erddruck rechnerisch unter null drückt'))) : null,
        mitZugzone ? erklaerungVon('zugzonen', e.zugzone) : null,
      ],
    },
    Bemessung: {
      zeichen: 'ed-bemessung', werte: ['gamma_GQ', 'gamma_W', 'gamma_M'], hilfe: hilfeVon('bemessung'),
    },
  };
  const [wand, gelaende, ...rest] = Object.entries(gruppen)
    .map(([gruppe, kachel]) => gruppenkapitel(vorgaben, gruppe, kachel));
  vorgaben.vollstaendig();
  return [{ titel: '', kapitel: [wand, gelaende, SCHICHTEN, ...rest].filter(Boolean) }];
}

export function erddruckEditor(e) {
  return [kopfPanel(e),
    kapitelPanel(e, kapitel(e), { schluessel: 'erddruck/Kapitel', titel: t('Eingaben') })];
}

/** Das offene Fenster eines Erddrucks -- oder null. */
export function erddruckFenster(e, schluessel) {
  return kapitelFenster(e, kapitel(e), schluessel);
}

/** Was die Liste links unter dem Namen zeigt: die Art, die Höhe, die Schichten -- «aktiv, H = 3 m, 2 Schichten». */
export function erddruckKurztext(e) {
  return [wortVon('arten', e.art), `H = ${e.H} m`, t('{n} {n:Schicht|Schichten}', { n: e.schichten.length })]
    .join(', ');
}
