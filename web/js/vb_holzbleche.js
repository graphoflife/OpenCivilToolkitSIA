/**
 * vb_holzbleche.js -- die Kacheln eines Holzes mit Stiften: an Blechen in
 * Schlitzen mit Stabdübeln, zwischen Blechen aussen oder Laschen mit Bolzen,
 * zwischen Lochblechen oder Laschen mit Nägeln.
 * Je das Holz mit Feuchteklasse, Lage und Verstärkung, die Stifte, ihre
 * Abstände und die Bleche oder Laschen.
 *
 * Felder, Gruppen und Zeichen kommen aus dem Kern (`katalog.vorgaben`,
 * opencivil/verbindungen/arten/holzende.py).
 */

import { materialwahl, wahlBlock, wahlSchalter } from './bausteine.js';
import { gruppenkapitel } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { t } from './sprache.js';
import { datenblatt, hilfeVon, schalter } from './vb_maske.js';
import { katalog } from './zustand.js';

/** Das Holz und seine Stifte in der Liste links: «160 × 240, 12 × ⌀12». */
const kurztext = (s, stifte, groesse) => `${s.b} × ${s.h}, ${stifte.reihen * stifte.spalten} × ${groesse}`;

const schlitzblechKurztext = ({ schlitzblech: s }) => kurztext(s, s.stabduebel, `⌀${s.stabduebel.groesse}`);
const aussenblecheKurztext = ({ aussenbleche: s }) => kurztext(s, s.bolzen, s.bolzen.groesse);

/** Beide Seiten zusammen: «120 × 200, 2 × 20 × ⌀4». */
const genagelt = (s) => `${s.b} × ${s.h}, 2 × ${s.naegel.reihen * s.naegel.spalten} × ⌀${s.naegel.groesse}`;

const lochblechKurztext = ({ lochblech: s }) => genagelt(s);
const nagelstossKurztext = ({ nagelstoss: s }) => genagelt(s);

const laschenstossKurztext = ({ laschenstoss: s }) => kurztext(s, s.bolzen, s.bolzen.groesse);

/** Was die Arten teilen: ihre Gruppen, das Setzen eines Felds und die Kachel des Holzes. */
function holzende(art, e, aendern) {
  const s = e[art];
  const amAnschluss = (veraenderer) => aendern((x) => veraenderer(x[art]));
  const setzen = (schluessel) => (w) => amAnschluss((x) => { x[schluessel] = w; });
  const anschluss = eingabegruppen(art, s, amAnschluss);
  const hilfe = (kapitel) => hilfeVon(art, kapitel);
  const holz = materialwahl('verbindung', e, 'holz', {
    text: t('Holz'), titel: t('Das Holz, das angeschlossen wird'), setzen: (w) => aendern((x) => { x.holz = w; }),
  });
  const stahl = materialwahl('verbindung', e, 'stahl_blech', {
    text: t('Baustahl'), titel: t('Der Stahl der Bleche'), setzen: (w) => aendern((x) => { x.stahl_blech = w; }),
  });
  const holzkachel = (gruppe = 'Holz') => gruppenkapitel(anschluss, gruppe, {
    zeichen: 'vb-holz', hilfe: hilfe('holz'), werte: ['b', 'h'], fehlt: holz.fehlt,
    vor: [
      holz.zeile,
      wahlBlock(t('Feuchteklasse'), wahlSchalter({
        werte: katalog('querschnittsanalyse', 'feuchteklassen'), gewaehlt: s.feuchteklasse,
        setzen: setzen('feuchteklasse'), titel: t('Wie feucht das Holz im Bauwerk im Mittel ist'),
      })),
      wahlBlock(t('Lage der Reihen'), schalter('stiftlagen', s.lage, setzen('lage'),
        t('Wie hoch die Reihen im Holz sitzen'))),
      wahlBlock(t('Gegen Querzug'), schalter('verstaerkungen', s.verstaerkung, setzen('verstaerkung'),
        t('Was das Holz gegen Aufreissen quer zur Faser hält'))),
    ],
    nach: [s.verstaerkung === 'eigene' ? datenblatt(s, setzen('datenblatt')) : null],
  });
  return { s, amAnschluss, setzen, anschluss, hilfe, stahl, holzkachel };
}

/** Die Kacheln, in der Folge, in der man ein Schlitzblech entwirft. */
function schlitzblechKacheln(e, aendern) {
  const { s, amAnschluss, setzen, anschluss, hilfe, stahl, holzkachel } = holzende('schlitzblech', e, aendern);
  const d = s.stabduebel;
  const anDuebeln = (veraenderer) => amAnschluss((x) => veraenderer(x.stabduebel));
  const duebel = eingabegruppen('stabduebelbild', d, anDuebeln);
  const amDuebel = (schluessel) => (w) => anDuebeln((x) => { x[schluessel] = w; });
  const kacheln = [
    holzkachel(),
    gruppenkapitel(duebel, 'Stabdübel', {
      zeichen: 'vb-stabduebel', hilfe: hilfe('stabduebel'), wort: `${d.reihen} × ${d.spalten} ⌀${d.groesse}`,
      vor: [wahlBlock(t('Durchmesser'), schalter('stabduebel', d.groesse, amDuebel('groesse'),
        t('Der Durchmesser der Stabdübel')))],
    }),
    gruppenkapitel(duebel, 'Abstände der Stabdübel', {
      zeichen: 'vb-abstaende', name: t('Abstände'), hilfe: hilfe('abstaende'), werte: ['a_1', 'a_2'],
      vor: [wahlBlock(t('Abstände'), schalter('holzabstaende', d.abstaende, amDuebel('abstaende'),
        t('Übliche oder eigene Abstände')))],
    }),
    gruppenkapitel(anschluss, 'Schlitzbleche', {
      zeichen: 'vb-schlitzbleche', hilfe: hilfe('bleche'), wort: `${s.bleche} ×`, werte: ['t'], fehlt: stahl.fehlt,
      vor: [
        stahl.zeile,
        wahlBlock(t('Anzahl Bleche'), schalter('blechzahlen', s.bleche, setzen('bleche'),
          t('Wie viele Bleche im Holz stecken'))),
        s.bleche === '1' ? null : wahlBlock(t('Teilung'), schalter('teilungen', s.teilung, setzen('teilung'),
          t('Wo die Schlitze in der Breite liegen'))),
      ],
    }),
  ];
  anschluss.vollstaendig();
  duebel.vollstaendig();
  return kacheln;
}

/**
 * Die Kacheln «Bolzen» und «Abstände» eines Anschlusses im Holz: `b` sind seine
 * Bolzen, `beschreibung` ihr Name im Kern und `wahl` die ihrer Abstände.
 */
export function bolzenkacheln(b, anBolzen, hilfe, beschreibung = 'bolzenbild', wahl = 'holzabstaende') {
  const gruppen = eingabegruppen(beschreibung, b, anBolzen);
  const setzen = (schluessel) => (w) => anBolzen((x) => { x[schluessel] = w; });
  const kacheln = [
    gruppenkapitel(gruppen, 'Bolzen', {
      zeichen: 'vb-bolzen', hilfe: hilfe('bolzen'), wort: `${b.reihen} × ${b.spalten} ${b.groesse}`,
      vor: [
        wahlBlock(t('Grösse'), schalter('bolzen', b.groesse, setzen('groesse'), t('Der Durchmesser der Bolzen'))),
        wahlBlock(t('Festigkeitsklasse'), schalter('klassen', b.klasse, setzen('klasse'), t('Die Festigkeitsklasse der Bolzen'))),
      ],
    }),
    gruppenkapitel(gruppen, 'Abstände der Bolzen', {
      zeichen: 'vb-abstaende', name: t('Abstände'), hilfe: hilfe('abstaende'), werte: ['a_1', 'a_2'],
      vor: [wahlBlock(t('Abstände'), schalter(wahl, b.abstaende, setzen('abstaende'),
        t('Übliche oder eigene Abstände')))],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}

/** Die Kacheln eines Holzes zwischen zwei Blechen. */
function aussenblecheKacheln(e, aendern) {
  const { s, amAnschluss, anschluss, hilfe, stahl, holzkachel } = holzende('aussenbleche', e, aendern);
  const kacheln = [
    holzkachel(),
    ...bolzenkacheln(s.bolzen, (veraenderer) => amAnschluss((x) => veraenderer(x.bolzen)), hilfe),
    gruppenkapitel(anschluss, 'Bleche aussen', {
      zeichen: 'vb-aussenbleche', hilfe: hilfe('bleche'), wort: '2 ×', werte: ['t'], fehlt: stahl.fehlt,
      vor: [stahl.zeile],
    }),
  ];
  anschluss.vollstaendig();
  return kacheln;
}

/**
 * Die Kacheln «Nägel» und «Abstände»: `n` sind die Nägel einer Seite,
 * `beschreibung` ihr Name im Kern, `groessen` und `wahl` die Wahlen ihres
 * Durchmessers und ihrer Abstände. Ihre Art wählt man, wo sie eine haben.
 */
function nagelkacheln(n, anNaegeln, hilfe, { beschreibung, groessen, wahl }) {
  const gruppen = eingabegruppen(beschreibung, n, anNaegeln);
  const setzen = (schluessel) => (w) => anNaegeln((x) => { x[schluessel] = w; });
  const kacheln = [
    gruppenkapitel(gruppen, 'Nägel', {
      zeichen: 'vb-naegel', hilfe: hilfe('naegel'), wort: `2 × ${n.reihen} × ${n.spalten} ⌀${n.groesse}`,
      vor: [
        n.art === undefined ? null
          : wahlBlock(t('Schaft'), schalter('nagelarten', n.art, setzen('art'), t('Wie der Schaft der Nägel ist'))),
        wahlBlock(t('Durchmesser'), schalter(groessen, n.groesse, setzen('groesse'), t('Der Durchmesser der Nägel'))),
        wahlBlock(t('Im Holz'), schalter('bohrungen', n.bohrung, setzen('bohrung'), t('Ob das Holz vorgebohrt ist'))),
      ],
    }),
    gruppenkapitel(gruppen, 'Abstände der Nägel', {
      zeichen: 'vb-abstaende', name: t('Abstände'), hilfe: hilfe('abstaende'), werte: ['a_1', 'a_2'],
      vor: [wahlBlock(t('Abstände'), schalter(wahl, n.abstaende, setzen('abstaende'),
        t('Übliche oder eigene Abstände')))],
    }),
  ];
  gruppen.vollstaendig();
  return kacheln;
}

/** Die Kacheln eines Holzes zwischen zwei genagelten Lochblechen. */
function lochblechKacheln(e, aendern) {
  const { s, amAnschluss, anschluss, hilfe, stahl, holzkachel } = holzende('lochblech', e, aendern);
  const kacheln = [
    holzkachel(),
    ...nagelkacheln(s.naegel, (veraenderer) => amAnschluss((x) => veraenderer(x.naegel)), hilfe,
      { beschreibung: 'nagelbild', groessen: 'naegel', wahl: 'nagelabstaende' }),
    gruppenkapitel(anschluss, 'Lochbleche', {
      zeichen: 'vb-lochblech', hilfe: hilfe('bleche'), wort: '2 ×', werte: ['t'], fehlt: stahl.fehlt,
      vor: [stahl.zeile],
    }),
  ];
  anschluss.vollstaendig();
  return kacheln;
}

/** Die Kacheln eines Stosses mit zwei Laschen aus Holz: der Stab, die Laschen und, was `stifte` dazu gibt. */
function stosskacheln(art, e, aendern, stifte) {
  const { s, amAnschluss, anschluss, hilfe, holzkachel } = holzende(art, e, aendern);
  const laschen = materialwahl('verbindung', e, 'holz_2', {
    text: t('Holz'), titel: t('Das Holz der Laschen'), setzen: (w) => aendern((x) => { x.holz_2 = w; }),
  });
  const kacheln = [
    holzkachel('Stab'),
    gruppenkapitel(anschluss, 'Laschen', {
      zeichen: 'vb-laschen', hilfe: hilfe('laschen'), wort: '2 ×', werte: ['t_L'], fehlt: laschen.fehlt,
      vor: [laschen.zeile],
    }),
    ...stifte(s, amAnschluss, hilfe),
  ];
  anschluss.vollstaendig();
  return kacheln;
}

const laschenstossKacheln = (e, aendern) => stosskacheln('laschenstoss', e, aendern,
  (s, amAnschluss, hilfe) => bolzenkacheln(s.bolzen, (veraenderer) => amAnschluss((x) => veraenderer(x.bolzen)), hilfe));

const nagelstossKacheln = (e, aendern) => stosskacheln('nagelstoss', e, aendern,
  (s, amAnschluss, hilfe) => nagelkacheln(s.naegel, (veraenderer) => amAnschluss((x) => veraenderer(x.naegel)), hilfe,
    { beschreibung: 'stossnagel', groessen: 'stossnaegel', wahl: 'stossnagelabstaende' }));

const gekreuztKurztext = ({ gekreuzt: s }) => kurztext(s, s.bolzen, s.bolzen.groesse);

/** Die Kacheln zweier Hölzer, die sich kreuzen. */
function gekreuztKacheln(e, aendern) {
  const { s, amAnschluss, setzen, anschluss, hilfe, holzkachel } = holzende('gekreuzt', e, aendern);
  const zweites = materialwahl('verbindung', e, 'holz_2', {
    text: t('Holz'), titel: t('Das Holz, an dem der Stab endet'), setzen: (w) => aendern((x) => { x.holz_2 = w; }),
  });
  const kacheln = [
    holzkachel('Stab'),
    gruppenkapitel(anschluss, 'Zweites Holz', {
      zeichen: 'vb-holz2', hilfe: hilfe('zweites'), werte: ['b_2', 'h_2', 'gamma'], fehlt: zweites.fehlt,
      vor: [
        zweites.zeile,
        wahlBlock(t('Anordnung'), schalter('anordnungen', s.anordnung, setzen('anordnung'),
          t('Wie die Hölzer nebeneinander liegen'))),
      ],
    }),
    ...bolzenkacheln(s.bolzen, (veraenderer) => amAnschluss((x) => veraenderer(x.bolzen)), hilfe,
      'kreuzbolzen', 'kreuzabstaende'),
  ];
  anschluss.vollstaendig();
  return kacheln;
}

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  schlitzblech: { kurztext: schlitzblechKurztext, kacheln: schlitzblechKacheln },
  aussenbleche: { kurztext: aussenblecheKurztext, kacheln: aussenblecheKacheln },
  lochblech: { kurztext: lochblechKurztext, kacheln: lochblechKacheln },
  laschenstoss: { kurztext: laschenstossKurztext, kacheln: laschenstossKacheln },
  nagelstoss: { kurztext: nagelstossKurztext, kacheln: nagelstossKacheln },
  gekreuzt: { kurztext: gekreuztKurztext, kacheln: gekreuztKacheln },
};
