/**
 * vb_stahlknoten.js -- die Kacheln eines Knotens mit mehreren Anschlüssen: die
 * Stütze und, je in einer Karte, welche Verbindung wo an ihr sitzt.
 *
 * Zur Wahl stehen die Verbindungen des Projekts, die an eine Stütze gehen
 * (`katalog.verbindung.am_knoten`). Was zusammenpasst, sagt der Kern
 * (opencivil/projekt/aufbau/stahlknoten.py).
 */

import { bauteilliste, feld, karte, materialwahl, wahlBlock } from './bausteine.js';
import { el, zahlfeld } from './dom.js';
import { anfuegenKnopf } from './faelle.js';
import { standOhne } from './kapitel.js';
import { t } from './sprache.js';
import { hilfeVon, profilZeilen, schalter } from './vb_maske.js';
import { ausVorlage, feldangabe, istSandbox, katalog, zustand } from './zustand.js';

/** Die Stütze und wie viel an ihr hängt: «HEA 200, 2 Anschlüsse». */
const stahlknotenKurztext = (e) => t('{stuetze}, {n} {n:Anschluss|Anschlüsse}', {
  stuetze: e.tragend, n: e.stahlknoten.anschluesse.length,
});

/** Die Verbindungen, die an einer Stütze sitzen können. */
const zurWahl = () => (zustand.projekt.verbindungen || [])
  .filter((v) => katalog('verbindung', 'am_knoten').includes(v.art));

function stuetze(e, aendern) {
  const stahl = materialwahl('verbindung', e, 'stahl_tragend', {
    text: t('Baustahl'), titel: t('Der Stahl der Stütze'), setzen: (w) => aendern((x) => { x.stahl_tragend = w; }),
  });
  const ende = katalog('verbindung', 'stuetzenenden').find((x) => x.wert === e.stahlknoten.stuetzenende);
  return {
    schluessel: 'vb-stuetze', name: t('Stütze'), titel: t('Stütze'), hilfe: hilfeVon('stahlknoten', 'stuetze'),
    inhalt: () => [karte('', [
      ...profilZeilen(e.tragend, (w) => aendern((x) => { x.tragend = w; })), stahl.zeile,
      wahlBlock(t('Am Knoten'), schalter('stuetzenenden', e.stahlknoten.stuetzenende,
        (w) => aendern((x) => { x.stahlknoten.stuetzenende = w; }), t('Ob die Stütze über dem Knoten weitergeht'))),
    ])],
    stand: () => standOhne({ an: true, text: `${e.tragend}, ${ende.beschriftung}` }, stahl.fehlt),
  };
}

/** Eine Karte: welche Verbindung, auf welcher Seite, wie hoch. */
function platz(e, i, aendern) {
  const a = e.stahlknoten.anschluesse[i];
  const setzen = (schluessel) => (w) => aendern((x) => { x.stahlknoten.anschluesse[i][schluessel] = w; });
  const angabe = feldangabe('knotenplatz', 'z');
  return karte(t('Anschluss {n}', { n: i + 1 }), [
    wahlBlock(t('Verbindung', {}, 'stahlbau'), bauteilliste({
      alle: zurWahl(), gewaehlt: a.verbindung, inSandbox: istSandbox(e.kennung), setzen: setzen('verbindung'),
      titel: t('Eine Verbindung aus diesem Projekt, die an einer Stütze sitzt'),
    })),
    wahlBlock(t('Seite'), schalter('seiten', a.seite, setzen('seite'), t('Wo sie an der Stütze sitzt'))),
    feld(t('Höhe z'), zahlfeld({
      wert: a.z, schritt: 10, angabe, leer: 0, beiAenderung: setzen('z'),
      titel: t('Wie hoch ihre Achse sitzt, nach oben positiv'),
    }), angabe.einheit),
    el('button.knopf', {
      text: t('Entfernen'), title: t('Anschluss vom Knoten nehmen – die Verbindung bleibt im Projekt'),
      on: { click: () => aendern((x) => { x.stahlknoten.anschluesse.splice(i, 1); }) },
    }),
  ]);
}

function anschluesse(e, aendern) {
  const liste = e.stahlknoten.anschluesse;
  const seiten = katalog('verbindung', 'seiten');
  const fehlt = liste.length ? '' : t('noch kein Anschluss');
  return {
    schluessel: 'vb-anschluesse', name: t('Anschlüsse'), titel: t('Anschlüsse an der Stütze'),
    hilfe: hilfeVon('stahlknoten', 'anschluesse'),
    inhalt: () => [
      ...(liste.length ? [] : [el('div.leer', {
        text: zurWahl().length
          ? t('Noch kein Anschluss: Träger und Streben, die an dieser Stütze sitzen, hier dazunehmen.')
          : t('Noch keine Verbindung an einer Stütze: zuerst etwa ein Fahnenblech oder einen Rahmenknoten anlegen.'),
      })]),
      ...liste.map((_, i) => platz(e, i, aendern)),
      anfuegenKnopf(t('Anschluss'), () => aendern((x) => {
        x.stahlknoten.anschluesse.push(ausVorlage('knotenplatz', {
          seite: seiten[(liste.length + 1) % seiten.length].wert,
        }));
      })),
    ],
    stand: () => standOhne({ an: true, text: t('{n} {n:Anschluss|Anschlüsse}', { n: liste.length }) }, fehlt),
  };
}

const stahlknotenKacheln = (e, aendern) => [stuetze(e, aendern), anschluesse(e, aendern)];

/** Je Art, was in der Liste links steht, und ihre Kacheln. */
export const ARTEN = {
  stahlknoten: { kurztext: stahlknotenKurztext, kacheln: stahlknotenKacheln },
};
