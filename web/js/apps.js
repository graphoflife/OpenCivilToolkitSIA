/**
 * apps.js -- die Apps der linken Tafel, je eine Zeile.
 *
 * Eine App hat links einen Knopf: die Materialien, je Bauteilart einen
 * (ARTEN, arten.js) und Python. Was Baum, Editor und rechte Tafel von ihr
 * wissen müssen, steht in ihrer Zeile: ihre Liste im Projekt und die Gruppen
 * unter dem Knopf, wie ein Eintrag heisst und was rechts in ihm steht, wie er
 * entsteht und wie er weggeht, sein Editor, sein Fenster, was er rechts
 * zeigt und ob er in die Rechnung eingeht (`rechnet`). Die gemeinsamen
 * Abläufe schlagen nur noch hier nach.
 *
 * Bis 2026-10-18 liefen Material und Python als Sonderwege durch baum.js,
 * editor.js, zustand.js und app.js, und was eine Bauteilart im Baum und im
 * Editor ausmacht, stand in sieben Tabellen.
 *
 * GEBUNDENE EINTRÄGE (seit 2026-12-18): ein Fundament oder eine Stützmauer
 * bindet einen Grundbruch und Setzungen. Sie stehen in der Liste ihrer App hinter den
 * eigenen, aus der letzten Lösung (`gebundeneIn`, zustand.js) -- die der
 * Sandbox eines Fundaments nur, solange sie gewählt sind (`gelistet`) --,
 * mit einem Hinweis über den Eingaben, woher sie kommen, und gesperrt:
 * ändern lässt sich nur das Fundament, kopieren gibt einen freien Eintrag.
 */

import { ARTEN, artVon } from './arten.js';
import { el, ersetzen, melden } from './dom.js';
import { api } from './api.js';
import { unfertigHinweis } from './bausteine.js';
import { sandboxHinweis } from './beispiele.js';
import { nichtsGezeichnet } from './cad_app.js';
import { materialAnlegen } from './materialwahl.js';
import { materialEditor, materialHinweis, sortenmarke } from './material.js';
import { plattenEditor, plattenFenster } from './platte.js';
import { analyseApp } from './querschnittsanalyse.js';
import { balkensystemEditor, balkensystemFenster } from './balkensystem.js';
import { analytischApp } from './analytisch.js';
import { analytischKarten, analytischZusammenfassung } from './an_diagramme.js';
import { deckeApp, deckenKarten, deckenZusammenfassung } from './decke.js';
import { durchstanzApp, stellenmass } from './durchstanzen.js';
import { fachwerkApp, fachwerkKarten, fachwerkZusammenfassung } from './fachwerkmodell.js';
import { mauerwerkApp, mauerwerkKarten } from './mauerwerk.js';
import { grundbruchApp } from './grundbruch.js';
import { setzungApp } from './setzung.js';
import { pfahlApp } from './pfahl.js';
import { boeschungApp, boeschungKarten } from './boeschung.js';
import { schneeWindApp, schneeWindKurztext } from './schnee_wind.js';
import { erddruckApp, erddruckKurztext } from './erddruck.js';
import { erdbebenApp } from './erdbeben.js';
import { einzelfundamentApp, fundamentKurztext, streifenfundamentApp } from './fundament.js';
import { fundamentKarten } from './fu_zeichnung.js';
import { stuetzmauerApp } from './stuetzmauer.js';
import { stuetzmauerKarten } from './sm_zeichnung.js';
import { verbindungApp, verbindungKurztext } from './verbindung.js';
import { verbindungKarten } from './vb_zeichnung.js';
import { skriptZeichnen } from './python.js';
import { t } from './sprache.js';
import { variablenZeichnen } from './variablen.js';
import { plattenkarten } from './platte_bilder.js';
import { analyseKarten } from './qa_diagramme.js';
import { spannungskarten } from './spannungsbild.js';
import { systemKarten, systemZusammenfassung } from './bs_diagramme.js';
import { durchstanzKarten } from './ds_grundriss.js';
import { situationKarten } from './gb_zeichnung.js';
import { setzungKarten } from './sz_zeichnung.js';
import { pfahlKarten } from './pf_zeichnung.js';
import { erdbebenKarten } from './eb_zeichnung.js';
import { schneeWindKarten, schneeWindUebersicht } from './sw_zeichnung.js';
import { erddruckKarten, erddruckUebersicht } from './ed_zeichnung.js';
import {
  ansichtVergessen, anzeigename, eintragVon, gebundeneIn, gebundenVon, istSandbox, katalog,
  kernTat, waehlen, zeigen, zustand,
} from './zustand.js';

// ===========================================================================
// Entstehen und Weggehen -- für alle Apps gleich
// ===========================================================================

/**
 * Eine Tat des Kerns an einem Eintrag der App `a` (`kernTat`): danach ist
 * gewählt, was der Kern nennt. Was er nicht tut, sagt seine Meldung, `wie`
 * davor -- «Nicht gelöscht: Material 'C30/37': bleibt, solange noch darauf
 * zeigt: Platte 'Decke über EG'.» Gibt die Antwort zurück, ohne Tat nichts.
 *
 * Wie ein neuer Eintrag aussieht, wie er und eine Kopie heissen, welche
 * Kennung sie bekommen und was ein Löschen verhindert, weiss nur der Kern
 * (opencivil/projekt/projekt.py). Bis 2026-12-11 stand es hier ein zweites
 * Mal, und «+» ohne Material wies die Seite ab: «Zuerst Beton anlegen». Jetzt
 * legt «+» an, und was fehlt, sagt der Eintrag grau (Benutzer, 2026-12-10).
 */
async function tun(a, frage, wie) {
  const antwort = await kernTat(frage)
    .catch((fehler) => melden(t('{wie}: {meldung}', { wie, meldung: fehler.message }), true));
  if (antwort?.kennung) waehlen({ art: a.app, kennung: antwort.kennung });
  return antwort;
}

/** «+»: ein neuer Eintrag am Ende der Liste, nach der Vorlage des Kerns -- «Platte 1». */
const anlegen = (a) => tun(a, (p) => api.eintragAnlegen(p, a.liste), t('Nicht angelegt'));

/**
 * ⧉: gleich hinter dem Original, alles wie dort, nur Kennung und Name neu --
 * «Decke über EG (Kopie)» (Benutzer, 2026-10-19); die Kopie der Sandbox
 * heisst wie ein neuer Eintrag (Benutzer, 2026-11-20), die eines Materials
 * ist ein eigenes, BE2.
 */
const kopieren = (a, eintrag) => tun(a, (p) => api.eintragKopieren(p, eintrag.kennung),
  t('Nicht kopiert'));

/**
 * ×: nur, wenn kein Bauteil mehr auf den Eintrag zeigt -- sonst sagt der
 * Kern, welche. Was sich die Ansichten zu ihm merkten, geht mit; war er
 * gewählt, ist es danach keiner.
 */
async function loeschen(a, eintrag) {
  if (!await tun(a, (p) => api.eintragLoeschen(p, eintrag.kennung), t('Nicht gelöscht'))) return;
  ansichtVergessen(eintrag.kennung);
  if (zustand.auswahl?.kennung === eintrag.kennung) waehlen(null);
}

/**
 * ↺ an der Sandbox, ohne Rückfrage (Benutzer, 2026-11-20): der Kern baut sie
 * neu, wie beim Laden der Seite -- Kennung, Name und Platz bleiben. Was sich
 * die Ansichten zu ihr merkten, geht vorher, mit dem alten Inhalt.
 */
async function zuruecksetzen(a, sandbox) {
  ansichtVergessen(sandbox.kennung);
  if (await tun(a, (p) => api.sandboxZuruecksetzen(p, a.liste), t('Nicht zurückgesetzt'))) {
    melden(t('Die Sandbox beginnt neu.'));
  }
}

// ===========================================================================
// Die Zeilen
// ===========================================================================

/**
 * Ob ein gebundener Eintrag in der Liste seiner App steht: ja, ausser er
 * gehört zur Sandbox eines Fundaments -- dann nur, solange er gewählt ist,
 * etwa nach dem Sprung aus dessen Tabelle. Sonst stünden in Grundbruch und
 * Setzung in jedem Projekt zwei Sandboxen mehr als die eine zuoberst
 * (Benutzer, 2026-11-20); so bis 2026-12-18.
 */
const gelistet = (e) => !istSandbox(e.kennung) || zustand.auswahl?.kennung === e.kennung;

/**
 * Die Zeile einer Bauteilart (ARTEN): Knopf, Liste und Wörter aus arten.js,
 * dazu was nur die Oberfläche kennt -- auch ihre Karten im Reiter
 * «Diagramme» (`karten(kennung, eintrag, loesung)`) und, wo sie keine
 * Nachweise führt, was die Zusammenfassung statt der Tabelle zeigt
 * (`uebersicht(kennung)`). Fehlt eines davon, meldet sich das beim Laden.
 * Ein Bauteil geht nur weg, wenn kein Balkensystem mehr seinen Querschnitt
 * nimmt (`loeschen`). `leer(e)` sagt, ob sein Editor selbst zeigt, dass noch
 * nichts da ist (`mitHinweis`).
 */
function bauteil(name, {
  kurztext, editor, karten, uebersicht = null, fenster = null, leer,
}) {
  const a = artVon(name);
  if (!karten) throw new Error(`apps.js: «${name}» hat keine Karten für die Diagramme.`);
  if (!a.nachweise && !uebersicht) {
    throw new Error(`apps.js: «${name}» führt keine Nachweise und hat keine Übersicht.`);
  }
  const zeile = {
    app: a.art, liste: a.liste, knopf: a.knopf, zeichen: a.zeichen,
    vorsilbe: a.vorsilbe, bereich: a.bereich,
    // Die eigenen, dahinter, was ein Fundament an diese App bindet.
    gruppen: (p) => [{
      titel: a.titel,
      leer: a.leer,
      eintraege: [...(p[a.liste] || []), ...gebundeneIn(a.liste).filter(gelistet)],
      plus: { titel: a.plus, tun: () => anlegen(zeile) },
    }],
    name: (e) => e.name,
    kurztext,
    loeschen: (e) => loeschen(zeile, e),
    kopieren: (e) => kopieren(zeile, e),
    zuruecksetzen: (e) => zuruecksetzen(zeile, e),
    hinweis: () => a.bezeichnung,
    editor: mitHinweis(a, editor, leer),
    fenster,
    karten,
    uebersicht,
  };
  return zeile;
}

/**
 * Die Eingaben eines Eintrags einer App -- `app` mit ihrer Liste im Projekt,
 * ihrem Titel und Zeichen -- und darüber, was ihm noch fehlt, dort, wo man
 * es nachträgt (Benutzer, 2026-11-19): einem Material wie einem Bauteil.
 * Bei der Sandbox zuoberst, wozu sie da ist, mit ihren Beispielen. Zeigt der
 * Editor selbst, dass noch nichts da ist (`leer`), schweigt der Hinweis:
 * bis 2026-11-21 stand über einer leeren Zeichnung «Nichts zu rechnen: noch
 * nichts gezeichnet.» und unter ihr «Noch nichts gezeichnet: Polygon P, …».
 *
 * Ein gebundener Eintrag sagt statt dessen, woher er kommt, und seine
 * Eingaben sind gesperrt (`.ist-gebunden` im Stilblatt): zu sehen, nicht
 * zu ändern -- auch in seinen Fenstern (editor.js).
 */
function mitHinweis(app, editor, leer = () => false) {
  return (behaelter, e) => {
    const teile = editor(e);
    const gebunden = gebundenVon(e.kennung);
    return ersetzen(behaelter,
      gebunden ? gebundenHinweis(app, e, gebunden) : sandboxHinweis(e, app),
      leer(e) ? null : unfertigHinweis(zustand.loesung?.unfertige?.[app.liste]?.[e.kennung]),
      ...(gebunden ? [el('div.ist-gebunden', {}, teile)] : teile));
  };
}

/**
 * Über einem gebundenen Eintrag, wo bei der Sandbox ihr Hinweis steht:
 * woher er kommt und dass er sich nur dort ändern lässt -- der Satz des
 * Kerns --, ein Knopf zu dem, der ihn bindet, und einer, der ihn als
 * freien Eintrag kopiert.
 */
function gebundenHinweis(app, e, von) {
  return el('div.hinweis.hinweis-gebunden', {}, [
    el('span', { text: von.herkunft }),
    el('span.hinweis-knoepfe', {}, [
      el('button.knopf', {
        type: 'button', text: t('Zu «{name}»', { name: von.name }),
        on: { click: () => zeigen(von.kennung) },
      }),
      el('button.knopf', {
        type: 'button', text: t('Frei kopieren'),
        title: t('Eine Kopie als gewöhnlicher Eintrag – sie hängt nicht mehr am Fundament'),
        // `app` ist die Art aus arten.js; kopieren kann die App, die zu ihr
        // gehört -- bis 2026-12-18 tat der Knopf nichts.
        on: { click: () => appVon(app.art).kopieren(e) },
      }),
    ]),
  ]);
}

/**
 * Die Materialien: unter dem Knopf eine Liste je Art. Im Eintrag steht keine
 * Sorte -- eine Normsorte heisst wie sie, ein eigenes Material trägt keine
 * (Benutzer, 2026-10-16) --, aber ob es eine Normsorte ist.
 */
const MATERIAL = {
  app: 'material', liste: 'materialien', bereich: 'allgemein', knopf: t('Mate\u00ADrialien'), zeichen: 'material',
  gruppen: (p) => Object.entries(katalog('materialarten'))
    .map(([art, { titel, kein }]) => ({
      titel, leer: kein, eintraege: p.materialien.filter((m) => m.art === art),
      plus: { titel: t('{art} hinzufügen', { art: titel }), tun: () => materialAnlegen(art) },
    })),
  name: anzeigename,
  marke: (m) => (m.eigenstaendig ? el('span.eigen', { text: t('eigen') }) : sortenmarke(m.art)),
  kurztext: () => '',
  loeschen: (m) => loeschen(MATERIAL, m),
  // Die Kopie eines Materials heisst nicht nach ihm, sondern wie jedes eigene: das sagt die Meldung.
  kopieren: async (m) => {
    const antwort = await kopieren(MATERIAL, m);
    if (antwort) melden(t('«{name}» angelegt, eine Kopie von {vorlage}.', {
      name: eintragVon(antwort.kennung).name, vorlage: anzeigename(m),
    }));
  },
  hinweis: materialHinweis,
  // Die Materialien haben keine Sandbox, also auch keine Beispiele.
  editor: mitHinweis({ liste: 'materialien' }, materialEditor),
};

/**
 * «300×600 mm» -- Breite und Höhe dessen, was gezeichnet ist. Die
 * Platte zeigt an derselben Stelle h × b; eine Analyse hat statt zweier
 * Masse die Ecken ihrer Flächen, und die äussersten davon sind dasselbe.
 * Ihre Stahlprofile stehen mit Namen dahinter: «400×400 mm + HEB 300»,
 * ohne Polygon allein; eine Blechverbunddecke mit ihrer Dicke, «Blechdecke
 * h 140» -- kurz, sonst bliebe vom Namen davor kaum etwas. Ohne all das
 * heisst sie «leer» nur, wenn auch keine Bewehrung da ist.
 */
function umriss(analyse) {
  const ecken = new Set(analyse.flaechen.flatMap((f) => f.knoten));
  const punkte = (analyse.knoten || []).filter((k) => ecken.has(k.kennung)).map((k) => [k.y, k.z]);
  const anzahl = new Map();
  for (const p of analyse.profile || []) anzahl.set(p.profil, (anzahl.get(p.profil) || 0) + 1);
  const elemente = [...anzahl].map(([name, n]) => (n > 1 ? `${n} × ${name}` : name));
  for (const d of analyse.blechdecken || []) elemente.push(t('Blechdecke h {h}', { h: d.h }));
  if (!punkte.length) {
    if (elemente.length) return elemente.join(' + ');
    const bewehrt = ['staebe', 'stablinien', 'spannglieder', 'schubwaende'].some((liste) => analyse[liste]?.length);
    return bewehrt ? t('ohne Polygon') : t('leer');
  }
  const spanne = (i) => Math.max(...punkte.map((p) => p[i])) - Math.min(...punkte.map((p) => p[i]));
  return [`${Number(spanne(0).toFixed(1))}×${Number(spanne(1).toFixed(1))} mm`, ...elemente].join(' + ');
}

const PLATTE = bauteil('querschnitt', {
  kurztext: (q) => `${q.h}×${q.b} mm`,
  editor: plattenEditor,
  karten: plattenkarten,
  fenster: plattenFenster,
});

/**
 * Leer, aus dem Kern (Benutzer, 2026-10-19): gezeichnet wird danach, das
 * Rechteck gibt es als Vorlage im Zeichenfenster. Ein Material für die
 * Flächen -- Beton, Baustahl oder Holz -- braucht es erst zum Zeichnen; wo
 * keines im Projekt ist, sagt es die Wahl im Zeichenfenster. Bis 2026-12-11
 * verlangte es schon «+».
 */
const ANALYSE = bauteil('querschnittsanalyse', {
  kurztext: umriss,
  ...analyseApp,
  leer: nichtsGezeichnet,
  karten: (kennung, eintrag, loesung) => [
    ...analyseKarten(kennung), ...spannungskarten(kennung, loesung)],
});

/**
 * Leer, aus dem Kern (Benutzer, 2026-10-19) -- bis auf ein Material: der
 * erste Beton des Projekts, damit ein gezeichneter Stab gleich eines hat
 * (`MitStaeben.neu` im Kern). Das 2D- und das 3D-Balkensystem sind dieselbe
 * App, je mit ihrer Liste und ihrem Katalog (bs_teile.js).
 */
const balkensystem = (art) => bauteil(art, {
  kurztext: (s) => {
    const staebe = s.linien.filter((l) => l.querschnitt).length;
    return t('{n} {n:Stab|Stäbe}', { n: staebe });
  },
  editor: balkensystemEditor,
  karten: systemKarten,
  uebersicht: systemZusammenfassung,
  fenster: balkensystemFenster,
});
const SYSTEM = balkensystem('balkensystem');
const SYSTEM3D = balkensystem('balkensystem3d');

/**
 * Das Balkensystem analytisch: leer aus dem Kern, ohne Material und
 * Querschnitt -- jede Linie ein Stab mit 1 · EI und 1 · EA. Zeichnung und
 * Liste sind die des Balkensystems, die Eingaben und Ergebnisse seine eigenen.
 */
const SYSTEM_ANALYTISCH = bauteil('balkensystem_analytisch', {
  kurztext: (s) => t('{n} {n:Stab|Stäbe}', { n: s.linien.length }),
  ...analytischApp,
  karten: analytischKarten,
  uebersicht: analytischZusammenfassung,
});

/**
 * Leer, aus dem Kern -- gezeichnet wird danach. Einen Beton braucht erst
 * die erste Platte; fehlt er, sagt es die Platte grau. Bis 2026-12-11
 * verlangte ihn schon «+».
 */
const DECKE = bauteil('decke', {
  kurztext: (d) => t('{n} {n:Platte|Platten}', { n: d.platten.length }),
  ...deckeApp,
  karten: deckenKarten,
  uebersicht: deckenZusammenfassung,
});

/**
 * Eine Innenstütze mit den Vorgaben des Kerns, ohne Einwirkung -- Beton und
 * Betonstahl die ersten des Projekts, wie bei der Platte. Die Liste nennt sie
 * nach der Vorlage des Katalogs für ihre Lage und Form: «⌀{D} mm».
 */
const DURCHSTANZEN = bauteil('durchstanzen', {
  kurztext: stellenmass,
  ...durchstanzApp,
  karten: durchstanzKarten,
});

/**
 * Leer, aus dem Kern -- gezeichnet wird danach. Ohne Material: ohne
 * Bemessung hängt ein Fachwerk nur von Form, Lagern und Lasten ab.
 */
const FACHWERKMODELL = bauteil('fachwerkmodell', {
  kurztext: (f) => t('{scheiben} {scheiben:Scheibe|Scheiben}, {lager} {lager:Lager|Lager}, '
    + '{lasten} {lasten:Last|Lasten}', {
    scheiben: f.scheiben.length, lager: f.lager.length, lasten: f.lasten.length,
  }),
  ...fachwerkApp,
  karten: fachwerkKarten,
  uebersicht: fachwerkZusammenfassung,
});

/**
 * Leer, aus dem Kern -- gezeichnet wird danach --, mit dem ersten
 * Mauerwerk des Projekts. Die Liste nennt, wie viele Öffnungen die Wand hat.
 */
const MAUERWERK = bauteil('mauerwerk', {
  kurztext: (w) => t('{n} {n:Öffnung|Öffnungen}', { n: w.oeffnungen.length }),
  ...mauerwerkApp,
  karten: mauerwerkKarten,
});

/** Ein Fundament mit den Vorgaben des Kerns und einer Kombination -- ohne Material. */
const GRUNDBRUCH = bauteil('grundbruch', {
  kurztext: (g) => `${g.b}×${g.L} m`,
  ...grundbruchApp,
  karten: situationKarten,
});

/** Ein Fundament ohne Pressung, mit einer Schicht aus dem Kern -- ohne Material. */
const SETZUNG = bauteil('setzung', {
  kurztext: (s) => `${s.B}×${s.L} m`,
  ...setzungApp,
  karten: setzungKarten,
});

/**
 * Ein Einzelfundament mit den Vorgaben des Kerns, einer Schicht und zwei
 * Kombinationen -- Beton und Betonstahl die ersten des Projekts, wie bei
 * der Platte. Die Liste nennt die Sohle: «2×2 m». Den Grundbruch und je
 * Kombination des Gebrauchs eine Setzung zeigen deren Apps, gebunden.
 */
const EINZELFUNDAMENT = bauteil('einzelfundament', {
  kurztext: fundamentKurztext,
  ...einzelfundamentApp,
  karten: fundamentKarten,
});

/** Der Streifen unter einer Wand, wie das Einzelfundament, je Meter: «B = 1.2 m». */
const STREIFENFUNDAMENT = bauteil('streifenfundament', {
  kurztext: fundamentKurztext,
  ...streifenfundamentApp,
  karten: fundamentKarten,
});

/**
 * Ein Bohrpfahl mit den Vorgaben des Kerns, einer Schicht und einer
 * Kombination -- Beton und Betonstahl die ersten des Projekts, wie bei der
 * Platte. Ein Mikropfahl braucht den Beton nicht; angelegt wird aber als
 * Bohrpfahl. Die Liste nennt Durchmesser und Länge: «⌀900 mm, 10 m».
 */
const PFAHL = bauteil('pfahl', {
  kurztext: (pfahl) => `⌀${pfahl.D} mm, ${pfahl.L} m`,
  ...pfahlApp,
  karten: pfahlKarten,
});

/**
 * Leer, aus dem Kern -- gezeichnet wird danach --, mit der ersten
 * Flüssigkeit des Projekts als Wasser. Ohne eine geht es auch: den Boden
 * trägt jede Schicht selbst, und das Wasser braucht erst ein
 * Grundwasserspiegel. Die Liste nennt, wie viele Schichten und
 * Gleitkreise sie hat, und die Gleitpolygone, Lasten, Wände und Anker, wo
 * es welche gibt -- unendlich lang Neigung und Tiefe des Hangs --, dazu, ob
 * sie im Erdbeben rechnet. Ein Hang ist nie leer: er rechnet, ohne dass
 * etwas gezeichnet ist.
 */
const BOESCHUNG = bauteil('boeschung', {
  kurztext: (b) => [
    ...(b.art === 'unendlich'
      ? [t('unendlich lang, α = {alpha}°, t = {tiefe} m', { alpha: b.hang.alpha, tiefe: b.hang.t })]
      : [[b.schichten.length, (n) => t('{n} {n:Schicht|Schichten}', { n })],
        [b.gleitkreise.length, (n) => t('{n} {n:Gleitkreis|Gleitkreise}', { n })],
        [b.polygone.length, (n) => t('{n} {n:Gleitpolygon|Gleitpolygone}', { n }), true],
        [b.lasten.length, (n) => t('{n} {n:Last|Lasten}', { n }), true],
        [b.waende.length, (n) => t('{n} {n:Wand|Wände}', { n }), true],
        [b.anker.length, (n) => t('{n} {n:Anker|Anker}', { n }), true]]
        .filter(([n, , wo]) => n || !wo)
        .map(([n, satz]) => satz(n))),
    ...(b.erdbeben === 'mit' ? [t('mit Erdbeben')] : []),
  ].join(', '),
  ...boeschungApp,
  leer: (b) => b.art !== 'unendlich' && nichtsGezeichnet(b),
  karten: boeschungKarten,
});

/**
 * Ein Gebäude mit den Vorgaben des Kerns. Es führt keinen Nachweis: die
 * Zusammenfassung zeigt seine Lasten als Kennzahlen.
 */
const SCHNEE_WIND = bauteil('schnee_wind', {
  kurztext: schneeWindKurztext,
  ...schneeWindApp,
  karten: schneeWindKarten,
  uebersicht: schneeWindUebersicht,
});

/**
 * Eine Wand mit den Vorgaben des Kerns und einer Schicht im ersten Boden
 * des Projekts -- ohne Grundwasser, darum ohne Wasser. Sie führt keinen
 * Nachweis: die Zusammenfassung zeigt über den Bemessungswerten des Kerns
 * nur ihre Hinweise (`uebersicht`).
 */
const ERDDRUCK = bauteil('erddruck', {
  kurztext: erddruckKurztext,
  ...erddruckApp,
  karten: erddruckKarten,
  uebersicht: erddruckUebersicht,
});

/**
 * Eine Stützmauer mit den Vorgaben des Kerns -- eine Winkelstützmauer -- und
 * einer Schicht im ersten Boden des Projekts. Die Liste nennt ihre Höhe. Den
 * Grundbruch und die Setzung zeigen deren Apps, gebunden.
 */
const STUETZMAUER = bauteil('stuetzmauer', {
  kurztext: (e) => `H = ${e.H} m`,
  ...stuetzmauerApp,
  karten: stuetzmauerKarten,
});

/** Eine Verbindung. Die Liste nennt, was verbunden wird: zwei Profile, oder Holz und Stabdübel. */
const VERBINDUNG = bauteil('verbindung', {
  kurztext: verbindungKurztext,
  ...verbindungApp,
  karten: verbindungKarten,
});

/**
 * Ein Gebäude mit den Vorgaben des Kerns und einem Geschoss ohne Last und
 * ohne Kern -- ohne Material: das nimmt der Kern aus seiner Analyse. Die
 * Liste nennt, wie viele Geschosse und wie viele Querschnitte ihre Kerne
 * haben: «4 Geschosse, 1 Kernquerschnitt», oder «ohne Kern».
 */
const ERDBEBEN = bauteil('erdbeben', {
  kurztext: (h) => {
    const n = new Set(h.geschosse.map((g) => g.kern).filter(Boolean)).size;
    const g = h.geschosse.length;
    return n ? t('{g} {g:Geschoss|Geschosse}, {n} {n:Kernquerschnitt|Kernquerschnitte}', { g, n })
      : t('{g} {g:Geschoss|Geschosse}, ohne Kern', { g });
  },
  ...erdbebenApp,
  karten: erdbebenKarten,
});

/**
 * Python: ein Skript je Eintrag, nach der Vorlage des Kerns mit einem
 * Diagramm darin. Rechts stehen statt der Berechnung die Variablen der
 * Sitzung, wie in Spyder (Benutzer, 2026-10-15) -- Umfang und Reiter gelten
 * dann nicht.
 */
const SKRIPT = {
  app: 'skript', liste: 'skripte', knopf: 'Python', zeichen: 'python',
  vorsilbe: 'p', bereich: 'allgemein',
  gruppen: (p) => [{
    titel: t('Python-Skripte'), leer: t('kein Skript'), eintraege: p.skripte || [],
    plus: { titel: t('Skript hinzufügen'), tun: () => anlegen(SKRIPT) },
  }],
  name: (s) => s.name,
  kurztext: (s) => {
    const zeilen = (s.code || '').split('\n').filter((z) => z.trim()).length;
    return t('{n} {n:Zeile|Zeilen}', { n: zeilen });
  },
  loeschen: (s) => loeschen(SKRIPT, s),
  kopieren: (s) => kopieren(SKRIPT, s),
  zuruecksetzen: (s) => zuruecksetzen(SKRIPT, s),
  hinweis: () => 'Python',
  editor: skriptZeichnen,
  rechts: { titel: t('Variablen'), zeichnen: variablenZeichnen },
  // Ein Skript geht in keine Rechnung ein: es zu ändern, anzulegen, zu
  // kopieren oder zu löschen rechnet nicht neu (app.js, `rechenstand`).
  rechnet: false,
};

/** Die Apps, in der Folge ihrer Knöpfe: das Material, die Bauteilarten wie ARTEN, Python. */
export const APPS = [
  MATERIAL, PLATTE, ANALYSE, SCHNEE_WIND, SYSTEM, SYSTEM3D, SYSTEM_ANALYTISCH, DECKE,
  DURCHSTANZEN, FACHWERKMODELL, VERBINDUNG, MAUERWERK, GRUNDBRUCH, SETZUNG, EINZELFUNDAMENT,
  STREIFENFUNDAMENT, PFAHL, BOESCHUNG, ERDDRUCK, STUETZMAUER, ERDBEBEN, SKRIPT,
];

/**
 * Die Bereiche links, je mit den Apps, die dazu gehören: neunzehn Knöpfe ohne
 * Ordnung fand niemand mehr (Benutzer, 2026-12-21: «übersichtlich»). Die
 * Folge in Bericht und Rechnung bleibt die von ARTEN.
 */
export const BEREICHE = [
  { bereich: 'allgemein', titel: t('Allgemein') },
  { bereich: 'bauteile', titel: t('Querschnitte und Bauteile') },
  { bereich: 'tragwerke', titel: t('Tragwerke') },
  { bereich: 'baugrund', titel: t('Baugrund und Fundamente') },
].map((b) => ({ ...b, apps: APPS.filter((a) => a.bereich === b.bereich) }));

/** Die App, wie die Auswahl sie nennt: 'material', 'skript' oder eine Bauteilart. */
export function appVon(name) {
  return APPS.find((a) => a.app === name);
}

// Eine Bauteilart ohne Zeile hätte keinen Knopf und keinen Editor -- lieber
// laut beim Laden als still beim ersten Klick.
const ohneZeile = ARTEN.filter((a) => !appVon(a.art)).map((a) => a.art);
if (ohneZeile.length) throw new Error(`apps.js: keine Zeile für ${ohneZeile.join(', ')}.`);
const ohneBereich = APPS.filter((a) => !BEREICHE.some((b) => b.apps.includes(a))).map((a) => a.app);
if (ohneBereich.length) throw new Error(`apps.js: kein Bereich für ${ohneBereich.join(', ')}.`);

/** Der gewählte Eintrag samt seiner App -- `{app, eintrag}`, oder null. */
export function gewaehlt() {
  const app = appVon(zustand.auswahl?.art);
  const eintrag = app && eintragVon(zustand.auswahl.kennung);
  return eintrag ? { app, eintrag } : null;
}
