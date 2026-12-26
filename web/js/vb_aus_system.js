/**
 * vb_aus_system.js -- die Kachel «Aus dem Balkensystem» einer Verbindung.
 *
 * Ein ebenes oder räumliches Balkensystem und die Enden seiner Stäbe, an
 * denen diese Verbindung sitzt. Je Kombination der Tragsicherheit nimmt der
 * Kern dort, was die Verbindung von V, N und M trägt; jede ist eine
 * Kombination neben denen von Hand (opencivil/projekt/aufbau/von_stabenden.py).
 * Was daraus wird, sagt der Kern (`zeichendaten`); hier steht es nur da, und
 * nur, solange es zur jetzigen Wahl gehört.
 */

import { bauteilliste, hakenSchalter, meldungshinweise, tabelle, wahlBlock } from './bausteine.js';
import { el } from './dom.js';
import { t } from './sprache.js';
import { endenbild, staebeVon, systeme, systemVon } from './systemwahl.js';
import { eintragAendern, istSandbox, zustand } from './zustand.js';

/** Was der Kern unter `quelle` dazu sagt -- nur zur jetzigen `wahl`. */
export function befundVon(e, quelle, wahl) {
  const d = zustand.loesung?.zeichendaten?.[e.kennung]?.[quelle];
  return d && JSON.stringify(d.wahl) === JSON.stringify(wahl) ? d : null;
}

const befund = (e) => befundVon(e, 'aus_system', e.von_stabenden);

/** Ob die Verbindung nicht rechnet -- dann sagt der Kern, warum, und nicht, was vom Stabende kommt. */
const rechnetNicht = (e) => Boolean(zustand.loesung?.unfertige?.verbindungen?.[e.kennung]);

const listeVon = (amEnde) => (amEnde ? 'enden' : 'anfaenge');

/** Nimmt ein Stabende dazu oder weg. */
function umschalten(e, stab, amEnde) {
  eintragAendern(e.kennung, ({ von_stabenden: x }) => {
    const liste = x[listeVon(amEnde)];
    x[listeVon(amEnde)] = liste.includes(stab) ? liste.filter((s) => s !== stab) : [...liste, stab];
  });
}

/** Das Bild des Systems und je Stab zwei Schalter: sein Anfang und sein Ende. */
function endenwahl(e, system) {
  const staebe = staebeVon(system);
  if (!staebe.length) return [el('div.leer', { text: t('Das System hat noch keinen Stab.') })];
  const gewaehlt = (stab, amEnde) => e.von_stabenden[listeVon(amEnde)].includes(stab);
  const schalter = (stab, amEnde, was) => hakenSchalter(gewaehlt(stab, amEnde),
    () => umschalten(e, stab, amEnde), was);
  // Ein gelöschter Stab bleibt hier stehen, bis man ihn wegnimmt: sonst liesse er sich nicht abwählen.
  const da = new Set(staebe.map((s) => s.kennung));
  const fehlen = [...new Set([...e.von_stabenden.anfaenge, ...e.von_stabenden.enden])].filter((s) => !da.has(s));
  const zeile = ({ kennung, querschnitt }, weg = false) => el('div.eb-zeile', {}, [
    el('span', { text: weg ? t('{stab} – gelöscht', { stab: kennung })
      : querschnitt ? `${kennung} – ${querschnitt}` : kennung }),
    ...[[false, t('Anfang'), t('{stab} am Anfang', { stab: kennung })],
      [true, t('Ende'), t('{stab} am Ende', { stab: kennung })]]
      .map(([amEnde, wort, was]) => el('span.qa-stab', {}, weg && !gewaehlt(kennung, amEnde) ? []
        : [schalter(kennung, amEnde, was), el('span', { text: wort })])),
  ]);
  return [
    endenbild(system, { gewaehlt, umschalten: (stab, amEnde) => umschalten(e, stab, amEnde) }),
    el('p.qa-erlaeuterung', {
      text: t('Wo sitzt diese Verbindung? Ein Klick auf einen Kreis nimmt das Stabende dazu, noch einer nimmt es weg. Mehrere, wenn derselbe Anschluss mehrmals vorkommt.'),
    }),
    el('div.eb-liste', {}, [...staebe.map((s) => zeile(s)), ...fehlen.map((kennung) => zeile({ kennung }, true))]),
  ];
}

/** Was der Kern sagt: die Sätze grau und die äussersten Kräfte. */
export function ergebnis(e, d) {
  if (!d) {
    return rechnetNicht(e) ? [
      ...meldungshinweise(zustand.loesung.zeichendaten[e.kennung].meldungen),
      el('p.hinweis', { text: t('Die Kräfte stehen da, sobald die Verbindung rechnet.') }),
    ] : [el('p.hinweis', { text: t('Wird gerechnet …') })];
  }
  const spalten = d.nimmt.map((z) => [z, `${z} [${z === 'M' ? 'kNm' : 'kN'}]`]);
  return [
    ...d.hinweise.map((text) => el('p.hinweis', { text })),
    d.kraefte.length ? tabelle([t('Kombination'), ...spalten.map(([, kopf]) => kopf)],
      d.kraefte.map((k) => [k.name, ...spalten.map(([feld]) => k[feld].toFixed(1))])) : null,
    d.anzahl > d.kraefte.length ? el('p.qa-erlaeuterung', {
      text: t('Das sind die äussersten Werte. Gerechnet sind alle {n}.', { n: d.anzahl }),
    }) : null,
  ];
}

/** Das Fenster: was es tut, das System, die Stabenden und was daraus wird. */
function inhalt(e) {
  const wahl = e.von_stabenden;
  const system = systemVon(wahl.system);
  return [
    el('p.qa-erlaeuterung', {
      text: t('Je Kombination der Tragsicherheit die Kräfte an den gewählten Stabenden. Jede ist eine Kombination dieser Verbindung, neben denen von Hand; gezeigt wird die massgebende.'),
    }),
    wahlBlock(t('Balkensystem'), bauteilliste({
      alle: systeme(), gewaehlt: wahl.system, inSandbox: istSandbox(e.kennung),
      titel: t('Das System, dessen Stabenden Kombinationen dieser Verbindung geben – leer: keines'),
      setzen: (v) => eintragAendern(e.kennung, (x) => {
        x.von_stabenden = { ...x.von_stabenden, system: v, anfaenge: [], enden: [] };
      }),
    })),
    ...(wahl.system ? [...(system ? endenwahl(e, system) : []), ...ergebnis(e, befund(e))]
      : [el('div.leer', {
        text: systeme().length ? t('Kein System gewählt – die Verbindung rechnet nur ihre eigenen Kombinationen.')
          : t('Noch kein Balkensystem im Projekt.'),
      })]),
  ].filter(Boolean);
}

/** Was auf der Kachel steht: wie viele Kombinationen kommen -- grau, was fehlt. */
export function standVon(e, d) {
  if (!d) return { an: false, text: rechnetNicht(e) ? t('rechnet nicht') : t('wird gerechnet') };
  return d.anzahl ? { an: true, text: t('{n} {n:Kombination|Kombinationen}', { n: d.anzahl }) }
    : { an: false, text: t('keine Kombination') };
}

/** Die Kachel, für jede Art dieselbe. */
export const ausSystem = (e) => ({
  schluessel: 'aus_system',
  name: t('Aus dem Balken­system'),
  titel: t('Kombinationen aus dem Balkensystem'),
  hilfe: {
    zeilen: [
      [t('Stabende'), t('der Schnitt gleich neben dem Knoten. Es zählen nur die Kräfte dieses Stabs, nicht, was sonst am Knoten zieht oder drückt')],
      [t('Gelenk'), t('das Gelenk der Verbindung liegt im Knoten des Systems. Trägt sie kein Moment, braucht der Stab dort ein Gelenk oder ein freies Lager; sonst rechnet sie nicht und sagt, wie gross das Moment ist')],
      ['V', t('längs des Stegs, beim Stützenfuss je nach Wahl auch längs der Flansche')],
      [t('Vorzeichen'), t('vom Knoten in den Stab hinein geschaut, unten ist die gestrichelte Faser: M mit Zug unten positiv')],
      [t('Kombinationen'), t('nur die der Tragsicherheit, auch die, die sich selbst bilden')],
      [t('Stossartig'), t('gilt nur für eine Kombination von Hand')],
    ],
  },
  inhalt: () => inhalt(e),
  stand: () => (e.von_stabenden.system ? standVon(e, befund(e)) : { an: false, text: t('kein System') }),
});
