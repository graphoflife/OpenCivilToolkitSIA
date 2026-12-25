/**
 * vb_maske.js -- was die Masken aller Arten einer Verbindung teilen: die
 * Schalter aus dem Katalog, die Wahl eines I-Profils, eines Winkels und der
 * Schrauben, die Kacheln der Ausklinkung und der Bauteile eines Trägers und
 * die Hilfe ihrer Kapitel.
 */

import { feld, karte, materialwahl, wahlBlock, wahlSchalter } from './bausteine.js';
import { auswahl, el } from './dom.js';
import { gruppenkapitel, standOhne } from './kapitel.js';
import { eingabegruppen } from './maske.js';
import { groessenZeilen, reihenSchalter } from './profilwahl.js';
import { t } from './sprache.js';
import { katalog } from './zustand.js';

/** Was hinter dem Fragezeichen eines Kapitels einer Art steht (opencivil/verbindungen/hilfe.py). */
export const hilfeVon = (art, kapitel) => katalog('verbindung', 'hilfe', art, kapitel);

/** Ein Schalter aus den Stellungen des Katalogs. */
export const schalter = (liste, gewaehlt, setzen, titel) => wahlSchalter({
  werte: katalog('verbindung', liste), gewaehlt, setzen, titel,
});

/** Woher der Widerstand der Verstärkung kommt: freier Text, er steht in der Herleitung. */
export const datenblatt = (s, setzen) => feld(t('Quelle'), el('input', {
  type: 'text', value: s.datenblatt, title: t('Produkt und Datenblatt, aus denen der Widerstand kommt'),
  on: { change: (ereignis) => setzen(ereignis.target.value) },
}), '');

/** Ein Profil: seine Reihe als Schalter, seine Grösse als Liste -- nur I-Profile. */
export const profilZeilen = (profil, setzen) => [
  wahlBlock(t('Reihe'), reihenSchalter(profil, setzen, '', katalog('verbindung', 'reihen'))),
  ...groessenZeilen(profil, setzen, feld),
];

/** Welche Schrauben: Grösse, Festigkeitsklasse und was in der Scherfuge liegt. */
export function schraubenwahl(s, aendern) {
  const setzen = (schluessel) => (w) => aendern((x) => { x[schluessel] = w; });
  return [
    wahlBlock(t('Grösse'), schalter('groessen', s.groesse, setzen('groesse'), t('Der Durchmesser der Schrauben'))),
    wahlBlock(t('Festigkeitsklasse'), schalter('klassen', s.klasse, setzen('klasse'), t('Die Festigkeitsklasse der Schrauben'))),
    wahlBlock(t('In der Scherfuge'), schalter('fugen', s.fuge, setzen('fuge'), t('Welcher Teil der Schraube abschert'))),
  ];
}

/** Ein Winkel aus der Tabelle, darunter `schenkel` -- nur wo seine Schenkel verschieden lang sind. */
export function winkelwahl(gewaehlt, setzen, schenkel) {
  const winkel = katalog('verbindung', 'winkel');
  return [
    feld(t('Profil'), auswahl({
      werte: winkel.map((w) => ({ wert: w.name, beschriftung: w.name })), gewaehlt,
      titel: t('Der Winkel, seine Masse nach der Tabelle'), beiAenderung: setzen,
    })),
    ...(winkel.find((w) => w.name === gewaehlt)?.ungleich ? schenkel : []),
  ];
}

/** Die beiden Profile in der Liste links: «IPE 300 – HEA 200». */
export const traegerKurztext = (e) => `${e.traeger} – ${e.tragend}`;

/** Die Kachel «Ausklinkung» eines Trägers bei der Art `art`: ob, wie lang und wie tief. */
export function ausklinkungkachel(art, e, aendern) {
  const ende = e[art].traegerende;
  const amEnde = (veraenderer) => aendern((x) => veraenderer(x[art].traegerende));
  const gruppen = eingabegruppen('traegerende', ende, amEnde);
  const kachel = gruppenkapitel(gruppen, 'Ausklinkung', {
    zeichen: 'vb-ausklinkung', hilfe: hilfeVon(art, 'ausklinkung'), werte: ['l_A', 'h_o'],
    wort: ende.ausklinkung === 'keine' ? t('keine', {}, 'ausklinkung') : '',
    vor: [wahlBlock(t('Ende des Trägers'), schalter('ausklinkungen', ende.ausklinkung,
      (w) => amEnde((x) => { x.ausklinkung = w; }), t('Was am Ende des Trägers wegfällt')))],
  });
  gruppen.vollstaendig();
  return kachel;
}

/**
 * Die Kachel «Bauteile» eines Trägers: beide Profile mit ihrem Stahl und woran
 * er bei der Art `art` angeschlossen wird -- die Stellungen aus `liste`; ohne
 * sie geht es nur an eine Stütze.
 */
export function bauteilkachel(art, liste, titel, e, aendern) {
  const setzen = (schluessel) => (w) => aendern((x) => { x[schluessel] = w; });
  const stahl = (schluessel, titel) => materialwahl('verbindung', e, schluessel, {
    text: t('Baustahl'), titel, setzen: setzen(schluessel),
  });
  const traeger = stahl('stahl_traeger', t('Der Stahl des Trägers'));
  const tragend = stahl('stahl_tragend', t('Der Stahl der Stütze oder des Hauptträgers'));
  return {
    schluessel: 'vb-bauteile', name: t('Bauteile'), titel: t('Bauteile'), hilfe: hilfeVon(art, 'bauteile'),
    inhalt: () => [
      karte(t('Träger'), [...profilZeilen(e.traeger, setzen('traeger')), traeger.zeile]),
      karte(liste ? t('Tragendes Bauteil') : t('Stütze'), [
        liste && wahlBlock(t('Angeschlossen an'), schalter(liste, e[art].anschluss,
          (w) => aendern((x) => { x[art].anschluss = w; }), titel)),
        ...profilZeilen(e.tragend, setzen('tragend')), tragend.zeile,
      ]),
    ],
    stand: () => standOhne({
      an: true,
      text: t('{traeger} an {tragend}', { traeger: e.traeger, tragend: e.tragend }),
    }, traeger.fehlt || tragend.fehlt),
  };
}

/** Die Kachel «Bauteile», wo auf beiden Seiten dasselbe Profil liegt. */
export function profilkachel(art, e, aendern) {
  const setzen = (schluessel) => (w) => aendern((x) => { x[schluessel] = w; });
  const stahl = materialwahl('verbindung', e, 'stahl_traeger', {
    text: t('Baustahl'), titel: t('Der Stahl des Trägers'), setzen: setzen('stahl_traeger'),
  });
  return {
    schluessel: 'vb-bauteile', name: t('Bauteile'), titel: t('Bauteile'), hilfe: hilfeVon(art, 'bauteile'),
    inhalt: () => [karte(t('Träger'), [...profilZeilen(e.traeger, setzen('traeger')), stahl.zeile])],
    stand: () => standOhne({ an: true, text: e.traeger }, stahl.fehlt),
  };
}
