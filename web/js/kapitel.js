/**
 * kapitel.js -- die Kapitel eines Bauteils als Knöpfe, jedes mit seinem Fenster.
 *
 * Unter den Panels eines Bauteils stehen keine langen Eingabelisten, sondern
 * Knöpfe, in Gruppen: Nachweise, Analysen, Werkzeug. Ein Knopf zeigt sein
 * Zeichen, seinen Namen und darunter klein, was eingestellt ist --
 * «2 Einwirkungen», «aus». Ein Klick öffnet das Fenster mit den Eingaben
 * (`fenster.js`).
 *
 * Welche Kapitel ein Bauteil hat, sagt seine Art: die Platte in
 * `plattenkapitel.js`, die Querschnittsanalyse in `querschnittsanalyse.js`
 * -- die Nachweise, die beide gleich führen, und die Analysen baut für
 * beide `nachweise.js`. Hier steht nur, wie Knopf und Fenster daraus
 * werden. Ein Kapitel ist ein Eintrag mit
 *
 *   schluessel   zugleich der Name seines Zeichens (sinnbilder.js)
 *   name         auf dem Knopf -- mit weichem Trennstrich, wo ein Wort
 *                breiter ist als der Knopf
 *   titel        über dem Fenster
 *   bezug(e)     worauf sich die Eingaben beziehen, unter dem Titel (nicht jedes)
 *   hilfe        was hinter dem Fragezeichen steht: {zeilen, formel} -- oder
 *                eine Funktion des Eintrags, die das gibt (nicht jedes)
 *   inhalt(e)    die Knoten des Fensters
 *   stand(e)     die kleine Zeile des Knopfs: {an, text}
 *
 * `e` ist der Eintrag des Bauteils, wie er im Projekt steht.
 *
 * Wo die Eingaben eines Bauteils selbst Kacheln sind -- Durchstanzen,
 * Grundbruch, Setzung, Pfahl, Erdbeben (Benutzer, 2026-11-25) --, wird
 * jede Gruppe der Vorgaben des Kerns ein Kapitel (`gruppenkapitel`): ihr
 * Titel, ihre Felder, auf der Kachel klein ihre wichtigsten Werte.
 */

import { erklaerung, karte, panel } from './bausteine.js';
import { el } from './dom.js';
import { fenster, fensterOeffnen } from './fenster.js';
import { span } from './mathe.js';
import { sinnbild } from './sinnbilder.js';
import { t } from './sprache.js';
import { zeigen, zustand } from './zustand.js';

/** «1 Fall», «3 Fälle» -- der Stand der meisten Listen von Fällen. */
export const fallstand = (n) => t('{n} {n:Fall|Fälle}', { n });

/** Wie viele Zeilen einer Liste gerechnet werden -- ausgeschaltete stehen nur da. */
export const eingeschaltet = (liste) => (liste || []).filter((k) => k.aktiv !== false).length;

/**
 * Eine Liste als Stand: «2 Fälle», ohne eingeschaltete Zeile `keins` --
 * «kein Fall». `anzahl(n)` gibt den Satz zur Zahl, etwa `fallstand` -- oder
 * eine eigene Funktion, die eine Vorlage mit der Mehrzahl einsetzt.
 */
export function zeilenstand(liste, anzahl, keins) {
  const n = eingeschaltet(liste);
  return { an: n > 0, text: n ? anzahl(n) : keins };
}

/** Ein Schalter als Stand: ein oder aus. */
export const schalter = (an) => ({ an, text: an ? t('ein', {}, 'schalter') : t('aus', {}, 'schalter') });

/**
 * Ein Stand, dem noch etwas fehlt: der Knopf sagt, was -- nicht «1 Fall» in
 * Blau, wenn kein Fall rechnen kann (Benutzer, 2026-11-19: ein unfertiger
 * Zustand sagt am Ort, was fehlt). `fehlt` leer: der Stand, wie er ist.
 */
export function standOhne(stand, fehlt) {
  return stand.an && fehlt ? { an: false, text: fehlt } : stand;
}

/** Dasselbe im Fenster, über den Fällen, grau wie alles, was nur fehlt -- oder nichts. */
export function fehltHinweis(fehlt) {
  return fehlt ? el('p.hinweis', { text: t('Noch {fehlt} – so rechnet kein Fall.', { fehlt }) }) : null;
}

/**
 * Was eine Gebrauchsliste rechnet: der Anteil der Tragsicherheit, wenn er
 * eingeschaltet ist, die eigenen Lastfälle und die `stellen` aus einem
 * Balkensystem -- «60 % + 1 Fall + 9 Stellen».
 * Abgeleitet wird aus den eingeschalteten `einwirkungen` der Tragsicherheit;
 * ohne eine rechnet der Anteil nichts. Bis 2026-11-19 stand dann trotzdem
 * «60 %» in Blau.
 */
export function gebrauchsstand(liste, einwirkungen, stellen = 0) {
  const eigene = eingeschaltet(liste.faelle);
  const teile = [
    liste.aus_tragsicherheit && eingeschaltet(einwirkungen) ? `${liste.anteil} %` : null,
    eigene ? fallstand(eigene) : null,
    stellen ? t('{n} {n:Stelle|Stellen}', { n: stellen }) : null,
  ].filter(Boolean);
  if (teile.length) return { an: true, text: teile.join(' + ') };
  return { an: false, text: liste.aus_tragsicherheit ? t('keine Einwirkung') : t('kein Fall') };
}

/**
 * «M–E_eq» mit tiefgestelltem eq: was hinter einem Unterstrich steht, ist
 * ein Index.
 */
function mitIndex(text) {
  return text.split(/_(\w+)/).map((teil, i) => (i % 2 ? el('sub', { text: teil }) : teil));
}

/**
 * Eine Gruppe der Vorgaben als Kapitel. `vorgaben` sind die Gruppen des
 * Eintrags (`eingabegruppen` in maske.js), `gruppe` ihr Schlüssel. Auf
 * der Kachel stehen ihr Sinnbild `zeichen`, ihr Titel -- oder `name`, wo
 * ein Wort einen weichen Trennstrich braucht -- und klein darunter `wort`
 * -- ein Wort oder mehrere, «Lockergestein, drainiert» -- und die Werte der
 * Felder `werte`, soweit sie gelten: «b = 2 m, L = 3 m». Das Fenster heisst
 * wie die Gruppe oder `fenster` und zeigt `vor`,
 * ihre Zeilen und `nach`. `fehlt` sagt grau auf der Kachel, was ihr noch
 * fehlt, etwa «kein Beton».
 *
 * Eine Gruppe, die nach den Wahlen nichts zu zeigen hat, wird keine Kachel
 * (null) -- etwa die Sohlreibung im undrainierten Boden.
 */
export function gruppenkapitel(vorgaben, gruppe, {
  zeichen, name = vorgaben.titel(gruppe), fenster: fenstertitel = vorgaben.titel(gruppe),
  wort = '', werte = [], vor = [], nach = [], hilfe = null, fehlt = '',
}) {
  const zeilen = [...vor, ...vorgaben.zeilen(gruppe), ...nach].filter(Boolean);
  if (!zeilen.length) return null;
  const teile = [...[].concat(wort), ...vorgaben.werte(gruppe, werte).map(kachelwert)].filter(Boolean);
  return {
    schluessel: zeichen,
    name,
    titel: fenstertitel,
    hilfe,
    inhalt: () => [karte('', zeilen)],
    stand: () => standOhne({ an: true, text: teile.flatMap((teil, i) => (i ? [', ', teil] : [teil])) }, fehlt),
  };
}

/** Ein Wert auf einer Kachel: «φ_k = 30°» -- er bricht nicht um, nur zwischen zweien. */
function kachelwert({ zeichen, wert, einheit }) {
  return el('span.kachel-wert', {}, [
    span(`${zeichen} = ${wert}`), einheit === '°' || !einheit ? einheit : ` ${einheit}`,
  ]);
}

/**
 * Was ein Eintrag an Grundbruch und Setzung bindet -- ein Fundament, eine
 * Stützmauer --, je mit einem Knopf dorthin, aus der letzten Lösung; vor
 * der ersten Rechnung nichts.
 */
export function gebundeneKnoepfe(e) {
  const eintraege = Object.entries(zustand.loesung?.gebunden ?? {})
    .filter(([, g]) => g.von.kennung === e.kennung);
  if (!eintraege.length) return null;
  const satz = (g) => (g.liste === 'grundbrueche'
    ? t('Grundbruch «{name}» zeigen', { name: g.eintrag.name })
    : t('Setzung «{name}» zeigen', { name: g.eintrag.name }));
  return el('div.gebundene-knoepfe', {}, eintraege.map(([kennung, g]) => el('button.knopf', {
    type: 'button', text: satz(g), on: { click: () => zeigen(kennung) },
  })));
}

function kachel(eintrag, kapitel) {
  const { an, text } = kapitel.stand(eintrag);
  return el('button.kachel', {
    type: 'button', class: an ? 'ist-an' : '', title: kapitel.titel,
    'aria-haspopup': 'dialog',
    on: { click: () => fensterOeffnen(kapitel.schluessel) },
  }, [
    sinnbild(kapitel.schluessel),
    el('span.kachel-name', {}, mitIndex(kapitel.name)),
    el('span.kachel-stand', {}, Array.isArray(text) ? text : [text]),
  ]);
}

/**
 * Das Panel der Knöpfe: je Gruppe `{titel, kapitel}` eine Überschrift und
 * ihre Knöpfe -- ohne Titel ohne Überschrift. Hat eine Gruppe `hinweis`,
 * steht statt der Knöpfe grau, warum es keine gibt. `schluessel` merkt
 * sich, ob das Panel zugeklappt ist.
 */
export function kapitelPanel(eintrag, gruppen, { schluessel, titel }) {
  return panel({ schluessel, titel }, gruppen.flatMap((g) => [
    g.titel ? el('div.kachel-gruppe', { text: g.titel }) : null,
    g.hinweis ? el('p.hinweis', { text: g.hinweis })
      : el('div.kacheln', {}, g.kapitel.map((k) => kachel(eintrag, k))),
  ]));
}

/**
 * Das offene Fenster eines Bauteils -- oder null, wenn der Schlüssel zu
 * keinem seiner Kapitel gehört. Unter dem Titel steht der Name des Bauteils
 * und, wo Schnittgrössen eingegeben werden, worauf sie sich beziehen. Ein
 * Fragezeichen hat es, wo das Kapitel eine Hilfe mitbringt -- die Analysen
 * und die Suche haben keine.
 */
export function kapitelFenster(eintrag, gruppen, schluessel) {
  const kapitel = gruppen.flatMap((g) => g.kapitel).find((k) => k.schluessel === schluessel);
  if (!kapitel) return null;
  const hilfe = typeof kapitel.hilfe === 'function' ? kapitel.hilfe(eintrag) : kapitel.hilfe;
  return fenster({
    titel: kapitel.titel,
    zeichen: kapitel.schluessel,
    zusatz: [eintrag.name, kapitel.bezug?.(eintrag)].filter(Boolean).join(' · '),
    hilfe: hilfe ? erklaerung(hilfe.zeilen, hilfe.formel) : null,
    inhalt: kapitel.inhalt(eintrag),
    breit: kapitel.breit || 0,
  });
}

/**
 * Editor und Fenster einer App aus Kacheln: oben, was `oben(eintrag)`
 * gibt, darunter das Panel der Kacheln (`kapitel(eintrag)`) unter
 * `schluessel`, mit dem Titel `titel` -- ohne ihn «Eingaben».
 */
export function kachelApp(kapitel, schluessel, oben, titel) {
  return {
    editor: (e) => [...oben(e), kapitelPanel(e, kapitel(e), { schluessel, titel: titel ?? t('Eingaben') })],
    fenster: (e, wahl) => kapitelFenster(e, kapitel(e), wahl),
  };
}
