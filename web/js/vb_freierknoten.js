/**
 * vb_freierknoten.js -- die Kacheln eines Stahlknotens, den man selbst
 * zusammensetzt: seine Teile, die Fugen zwischen ihnen, das gehaltene Ende und
 * was an den übrigen wirkt.
 *
 * Fugen und Kräfte nennen ein Teil mit seiner Kennung. Was noch fehlt und ob
 * sich zwei Teile berühren, sagt der Kern (opencivil/projekt/verbindung_frei.py
 * und opencivil/verbindungen/frei/).
 */

import {
  feld, hakenSchalter, karte, materialwahl, wahlBlock,
} from './bausteine.js';
import { auswahl, el, zahlfeld } from './dom.js';
import { anfuegenKnopf, fallkopf } from './faelle.js';
import { standOhne } from './kapitel.js';
import { eingabegruppen, namensfeld } from './maske.js';
import { t } from './sprache.js';
import {
  hilfeVon, profilZeilen, schalter, schraubenwahl,
} from './vb_maske.js';
import {
  ausVorlage, feldangabe, katalog, neueKennung,
} from './zustand.js';

/** Wie viel er hat: «3 Teile, 2 Fugen». */
const freierknotenKurztext = (e) => t('{n} {n:Teil|Teile}, {m} {m:Fuge|Fugen}', {
  n: e.freierknoten.teile.length, m: e.freierknoten.fugen.length,
});

/** Zahlen nebeneinander, je unter ihrem Zeichen: `[Feld, Zeichen, Titel, Schritt]`. */
function nebeneinander(klasse, x, spalten, setzen) {
  return [
    fallkopf(spalten.map(([name, zeichen]) => [zeichen, feldangabe(klasse, name).einheit])),
    el('div.fallzeile', { style: { '--felder': spalten.length } }, [
      el('div.fall-zahlen', {}, spalten.map(([name, , titel, schritt]) => zahlfeld({
        wert: x[name], schritt, angabe: feldangabe(klasse, name), titel, leer: 0, beiAenderung: setzen(name),
      }))),
    ]),
  ];
}

/** Eines der Teile -- ein gelöschtes steht als solches da. */
function teilwahl(k, gewaehlt, setzen, titel) {
  const da = k.teile.some((x) => x.kennung === gewaehlt);
  return auswahl({
    werte: [
      ...(gewaehlt && !da ? [{ wert: gewaehlt, beschriftung: t('– gelöscht, neu wählen –') }] : []),
      { wert: '', beschriftung: k.teile.length ? t('– wählen –') : t('– noch kein Teil –') },
      ...k.teile.map((x) => ({ wert: x.kennung, beschriftung: x.name })),
    ],
    gewaehlt, titel, beiAenderung: setzen,
  });
}

/** Ein Teil und sein Ende. */
const endwahl = (k, x, setzen, titel) => [
  feld(t('Teil', {}, 'knoten'), teilwahl(k, x.teil, setzen('teil'), titel)),
  wahlBlock(t('An welchem Ende'), schalter('teilenden', x.ende, setzen('ende'), titel)),
];

/** Dasselbe, wo etwas wirkt: dazu, wie weit vor dem Ende. */
const lastwahl = (k, x, setzen, titel) => [
  ...endwahl(k, x, setzen, titel),
  feld(t('Abstand vom Ende'), zahlfeld({
    wert: x.weg, schritt: 10, angabe: feldangabe('lastende', 'weg'), leer: 0, beiAenderung: setzen('weg'),
    titel: t('So weit vor dem Ende gelten die Kräfte, etwa bis zum Gelenk'),
  }), feldangabe('lastende', 'weg').einheit),
];

const entfernen = (text, tun) => el('button.knopf', { text: t('Entfernen'), title: text, on: { click: tun } });

function teilkarte(k, i, amKnoten) {
  const x = k.teile[i];
  const setzen = (name) => (w) => amKnoten((y) => { y.teile[i][name] = w; });
  const mass = (name, text, titel) => feld(text, zahlfeld({
    wert: x[name], schritt: name === 't' ? 1 : 10, angabe: feldangabe('freiesteil', name), titel,
    beiAenderung: setzen(name),
  }), feldangabe('freiesteil', name).einheit);
  return karte('', [
    feld(t('Name'), namensfeld({ wert: x.name, setzen: setzen('name'), titel: t('Wie dieses Teil heisst') })),
    wahlBlock(t('Woraus'), schalter('teilarten', x.art, setzen('art'), t('Woraus dieses Teil ist'))),
    ...(x.art === 'blech' ? [
      mass('b', t('Breite b'), t('Quer zu seiner Achse, ungedreht senkrecht')),
      mass('t', t('Dicke t'), t('Die Dicke des Blechs')),
    ] : profilZeilen(x.profil, setzen('profil'), 'freie_reihen')),
    mass('l', t('Länge l'), t('Vom Anfang bis zum Ende seiner Achse')),
    ...nebeneinander('freiesteil', x, [
      ['x', 'x', t('Wo seine Achse anfängt, nach rechts'), 10],
      ['y', 'y', t('Wo seine Achse anfängt, vom Betrachter weg'), 1],
      ['z', 'z', t('Wo seine Achse anfängt, nach oben'), 10],
    ], setzen),
    ...nebeneinander('freiesteil', x, [
      ['neigung', '\\alpha', t('Wie steil es steigt: 0° liegt es, 90° steht es'), 5],
      ['drehung', '\\varphi', t('Wohin es im Grundriss zeigt: 0° nach rechts, 90° vom Betrachter weg'), 15],
      ['rolle', '\\rho', t('Um die eigene Achse gedreht'), 15],
    ], setzen),
    entfernen(t('Teil löschen'), () => amKnoten((y) => { y.teile.splice(i, 1); })),
  ]);
}

/** Zum Anfangen: ein kleiner Knoten, der schon rechnet (der Kern sagt, welcher). */
function anfangen(e, aendern) {
  return el('button.knopf', {
    text: t('Mit einem Beispiel beginnen'), title: t('Setzt eine Stütze, ein Blech und einen schrägen Träger ein'),
    on: {
      click: () => aendern((x) => {
        const anfang = structuredClone(katalog('verbindung', 'freier_anfang'));
        const neu = new Map(anfang.teile.map((y) => [y.kennung, neueKennung(x, 'T', x.freierknoten.teile)]));
        const stelle = (y) => ({ ...y, teil: neu.get(y.teil) ?? '', ...(y.an ? { an: neu.get(y.an) } : {}) });
        Object.assign(x.freierknoten, {
          teile: anfang.teile.map((y) => ({ ...y, kennung: neu.get(y.kennung) })),
          fugen: anfang.fugen.map(stelle), gehalten: stelle(anfang.gehalten), last: stelle(anfang.last),
        });
      }),
    },
  });
}

function teile(e, aendern, amKnoten) {
  const k = e.freierknoten;
  const stahl = (schluessel, text, titel) => materialwahl('verbindung', e, schluessel, {
    text, titel, setzen: (w) => aendern((x) => { x[schluessel] = w; }),
  });
  const staehle = [
    stahl('stahl_stab', t('Stahl der Stäbe'), t('Der Baustahl aller Stäbe dieses Knotens')),
    stahl('stahl_blech', t('Stahl der Bleche'), t('Der Baustahl aller Bleche dieses Knotens')),
  ];
  return {
    schluessel: 'vb-teile', name: t('Teile', {}, 'knoten'), titel: t('Stäbe und Bleche'),
    hilfe: hilfeVon('freierknoten', 'teile'),
    inhalt: () => [
      karte('', staehle.map((x) => x.zeile)),
      ...(k.teile.length ? [] : [
        el('div.leer', { text: t('Noch kein Teil: zuerst die Stütze oder den Träger, dann, was daran hängt.') }),
        anfangen(e, aendern),
      ]),
      ...k.teile.map((_, i) => teilkarte(k, i, amKnoten)),
      anfuegenKnopf(t('Teil', {}, 'knoten'), (name) => aendern((x) => {
        const liste = x.freierknoten.teile;
        liste.push(ausVorlage('freiesteil', { kennung: neueKennung(x, 'T', liste), name: name(liste) }));
      })),
    ],
    stand: () => standOhne({ an: true, text: t('{n} {n:Teil|Teile}', { n: k.teile.length }) },
      staehle.map((x) => x.fehlt).find(Boolean) || (k.teile.length ? '' : t('noch kein Teil'))),
  };
}

function nahtzeilen(k, f, setzen, amFuge) {
  const stab = k.teile.find((x) => x.kennung === f.teil)?.art === 'stab';
  const kanten = katalog('verbindung', 'teilkanten')
    .filter(({ wert }) => f[wert] || !(stab && ['oben', 'unten'].includes(wert)));
  return [
    ...kanten.map(({ wert, beschriftung, titel }) => feld(beschriftung,
      hakenSchalter(f[wert], (an) => amFuge((x) => { x[wert] = an; }), t('Naht')), '', titel)),
    feld(t('Kehlnaht a'), zahlfeld({
      wert: f.a, schritt: 1, angabe: feldangabe('freiefuge', 'a'), titel: t('Die Dicke der Kehlnähte'),
      beiAenderung: setzen('a'),
    }), feldangabe('freiefuge', 'a').einheit),
  ];
}

function schraubenzeilen(f, setzen, amFuge) {
  return [
    ...schraubenwahl(f, amFuge),
    wahlBlock(t('Gebohrt'), schalter('freie_bohrungen', f.bohrung, setzen('bohrung'),
      t('Wodurch die Schrauben im ersten Teil gehen'))),
    ...nebeneinander('freiefuge', f, [
      ['x', 'x', t('Vom Anfang des ersten Teils bis zur Mitte der Schrauben'), 5],
      ['neben', 'e', t('Wie weit die Mitte der Schrauben neben der Achse liegt'), 5],
    ], setzen),
    ...nebeneinander('freiefuge', f, [
      ['reihen', 'n_1', t('Wie viele Schrauben längs hintereinander stehen'), 1],
      ['spalten', 'n_2', t('Wie viele Schrauben nebeneinander stehen'), 1],
      ['p_1', 'p_1', t('Ihr Abstand längs'), 5],
      ['p_2', 'p_2', t('Ihr Abstand quer'), 5],
    ], setzen),
  ];
}

function fugenkarte(k, i, amKnoten) {
  const f = k.fugen[i];
  const amFuge = (veraenderer) => amKnoten((y) => veraenderer(y.fugen[i]));
  const setzen = (name) => (w) => amFuge((x) => { x[name] = w; });
  return karte(t('Fuge {n}', { n: i + 1 }), [
    wahlBlock(t('Womit'), schalter('fugenarten', f.art, setzen('art'), t('Womit die zwei Teile zusammenhalten'))),
    feld(t('Teil', {}, 'knoten'), teilwahl(k, f.teil, setzen('teil'), f.art === 'naht'
      ? t('Das Teil, an dessen Kanten geschweisst wird') : t('Das Teil, in dessen Mass die Schrauben sitzen'))),
    feld(t('hängt an'), teilwahl(k, f.an, setzen('an'), t('Das Teil, an dem es anliegt'))),
    ...(f.art === 'naht' ? nahtzeilen(k, f, setzen, amFuge) : schraubenzeilen(f, setzen, amFuge)),
    entfernen(t('Fuge löschen'), () => amKnoten((y) => { y.fugen.splice(i, 1); })),
  ]);
}

function fugen(e, amKnoten) {
  const k = e.freierknoten;
  const gruppen = eingabegruppen('freierknoten', k, amKnoten);
  const schweissgut = k.fugen.some((f) => f.art === 'naht');
  const ohneTeil = k.fugen.some((f) => ![f.teil, f.an].every((x) => k.teile.some((y) => y.kennung === x)));
  return {
    schluessel: 'vb-fugen', name: t('Fugen'), titel: t('Nähte und Schrauben'), hilfe: hilfeVon('freierknoten', 'fugen'),
    inhalt: () => [
      ...(k.fugen.length ? [] : [el('div.leer', {
        text: t('Noch keine Fuge: je zwei Teile, die sich berühren, mit Nähten oder Schrauben verbinden.'),
      })]),
      ...k.fugen.map((_, i) => fugenkarte(k, i, amKnoten)),
      anfuegenKnopf(t('Fuge'), () => amKnoten((x) => { x.fugen.push(ausVorlage('freiefuge', {})); })),
      ...(schweissgut ? [karte(gruppen.titel('Schweissgut'), gruppen.zeilen('Schweissgut'))] : []),
    ],
    stand: () => standOhne({ an: true, text: t('{n} {n:Fuge|Fugen}', { n: k.fugen.length }) },
      !k.fugen.length ? t('noch keine Fuge') : ohneTeil ? t('Teil fehlt') : ''),
  };
}

function kraftkarte(e, i, amKnoten) {
  const k = e.freierknoten;
  const f = k.kraefte[i];
  const setzen = (name) => (w) => amKnoten((y) => { y.kraefte[i][name] = w; });
  const namen = e.kombinationen.map((x) => x.name);
  return karte(t('Kraft {n}', { n: i + 1 }), [
    feld(t('Kombination'), auswahl({
      werte: [
        ...(namen.includes(f.kombination) ? [] : [{ wert: f.kombination, beschriftung: f.kombination
          ? t('– gelöscht, neu wählen –') : t('– wählen –') }]),
        ...namen.map((name) => ({ wert: name, beschriftung: name })),
      ],
      gewaehlt: f.kombination, titel: t('In welcher Kombination sie wirkt'), beiAenderung: setzen('kombination'),
    })),
    ...lastwahl(k, f, setzen, t('Wo diese Kraft angreift')),
    ...nebeneinander('endkraft', f, [
      ['N', 'N', t('Normalkraft, Zug positiv'), 10],
      ['V_z', 'V_z', t('Querkraft in der Höhe des Querschnitts, nach unten positiv'), 10],
      ['M_y', 'M_y', t('Moment dazu, mit Zug unten positiv'), 5],
    ], setzen),
    ...nebeneinander('endkraft', f, [
      ['V_y', 'V_y', t('Querkraft quer dazu'), 10],
      ['M_z', 'M_z', t('Moment quer dazu'), 5],
      ['M_x', 'M_x', t('Moment, das das Teil verdreht'), 5],
    ], setzen),
    entfernen(t('Kraft löschen'), () => amKnoten((y) => { y.kraefte.splice(i, 1); })),
  ]);
}

function enden(e, amKnoten) {
  const k = e.freierknoten;
  const an = (stelle) => (name) => (w) => amKnoten((y) => { y[stelle][name] = w; });
  const halt = k.teile.find((x) => x.kennung === k.gehalten.teil);
  return {
    schluessel: 'vb-enden', name: t('Halt und Kräfte'), titel: t('Wo er gehalten ist und was an ihm wirkt'),
    hilfe: hilfeVon('freierknoten', 'enden'),
    inhalt: () => [
      karte(t('Gehalten'), endwahl(k, k.gehalten, an('gehalten'), t('Das Ende, das alle Kräfte aufnimmt'))),
      karte(t('V, N und M der Kombinationen'), lastwahl(k, k.last, an('last'), t('Das Ende, an dem sie wirken'))),
      ...k.kraefte.map((_, i) => kraftkarte(e, i, amKnoten)),
      anfuegenKnopf(t('Kraft'), () => amKnoten((x) => {
        x.kraefte.push(ausVorlage('endkraft', { kombination: e.kombinationen[0]?.name ?? '' }));
      }), { titel: t('Was an einem anderen Ende wirkt') }),
    ],
    stand: () => standOhne({ an: true, text: t('{teil} hält', { teil: halt?.name ?? '' }) },
      halt ? '' : t('nichts gehalten')),
  };
}

function freierknotenKacheln(e, aendern) {
  const amKnoten = (veraenderer) => aendern((x) => veraenderer(x.freierknoten));
  return [teile(e, aendern, amKnoten), fugen(e, amKnoten), enden(e, amKnoten)];
}

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  freierknoten: { kurztext: freierknotenKurztext, kacheln: freierknotenKacheln },
};
