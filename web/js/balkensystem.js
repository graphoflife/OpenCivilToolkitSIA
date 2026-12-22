/**
 * balkensystem.js -- Mittlere Tafel: Eingaben eines Balkensystems, eben
 * oder im Raum.
 *
 * Von oben nach unten:
 *
 *     System          Bezeichnung, Zeichnung samt Liste, Beschreibung
 *     Eingaben        fünf Knöpfe, je mit einem Fenster (`KAPITEL`):
 *                     Material -- die Materialien als Tabelle --,
 *                     Querschnitte -- je einer eine Zeile mit Bild, jeder
 *                     mit eigenem Fenster --, Lastfälle, Lastkombinationen
 *                     und die Statik-Analyse -- die Diagramme rechts, je
 *                     Zeile ein Fall und eine Grösse, wie in der
 *                     Spannung-Dehnung-Analyse
 *
 * Gerechnet wird nichts: die Kennwerte der Querschnitte, die Steifigkeiten
 * und alles Weitere bildet der Kern; hier stehen nur seine Zahlen.
 *
 * Das 2D- und das 3D-Balkensystem teilen sich diese Tafel. Was eine Art
 * anders hat -- die Kennwerte eines Querschnitts und eines Materials, die
 * Linienlager, die Diagramme --, sagt ihr Katalog (bs_teile.js); wie sie es
 * erklärt, auch ihre Vorzeichen und deren kleines Bild, bs_texte.js.
 */

import { formelText } from './achsen.js';
import {
  bauteilliste, erklaerung, feld, materialliste, meldungshinweise, wahlBlock,
  wahlSchalter,
} from './bausteine.js';
import { kopfPanel, namensfeld } from './maske.js';
import {
  knotenlastart, lagertext, lastart, lastrichtung, materialname, systemart, systemkatalog, systemliste, teilart,
} from './bs_teile.js';
import { texte } from './bs_texte.js';
import { UNENDLICH, vielfaches, zahlen } from './bs_zahlen.js';
import { zeichenbereich } from './bs_zeichnung.js';
import { einpassung, pfad, umrissVon, zahlText } from './cad_ansicht.js';
import { frischeAntwort, listengruppen, listenzeilen, meldungsliste } from './cad_app.js';
import {
  auswahl, el, melden, svgEl, zahlfeld,
} from './dom.js';
import { fenster, fensterOeffnen } from './fenster.js';
import { kapitelFenster, kapitelPanel, zeilenstand } from './kapitel.js';
import { groessenZeilen, reihenSchalter } from './profilwahl.js';
import { diagrammzeilen, lastenKapitel, lastfallWaehlen } from './lastfaelle.js';
import { rechenwahlZeile } from './nachweise.js';
import { aufzaehlen, t } from './sprache.js';
import { vomKern, genommen } from './sw_last.js';
import {
  ausVorlage, eintragAendern, eintragVon, feldangabe, istSandbox, katalog, kennwertId, naechsterName, neueKennung,
  stellung, zustand,
} from './zustand.js';

// ===========================================================================
// Unter der Zeichnung
// ===========================================================================

/**
 * Wie die Steifigkeit eines Stabs im System analytisch in der Liste steht:
 * «2EI», «EA = ∞».
 */
const steifigkeit = (wert, zeichen) => (wert === UNENDLICH ? `${zeichen} = ${UNENDLICH}` : vielfaches(wert, zeichen));

/**
 * Meldungen des Kerns und je Linie, Lager und Last eine Zeile (cad_app.js)
 * -- ein Klick wählt im Fenster, ein Lager über seinen Knoten; bei einer
 * Last zeigt die Zeichnung dann ihren Lastfall. Im System analytisch steht
 * an einem Stab seine Steifigkeit, an einer Last ihr Vielfaches.
 */
export function uebersicht(a) {
  const z = eintragVon(a.bs.kennung);
  if (!z) return [];
  const { art } = a.bs;
  const za = zahlen(art);
  const zeile = listenzeilen(a);
  const name = (q) => z.querschnitte.find((x) => x.kennung === q)?.name || q || '–';
  // Das Material eines Stabs ist eines des Systems -- es heisst, wie es im
  // Fenster «Material» heisst. Bis 2026-11-19 stand hier bei jedem «–»: es
  // wurde unter den Materialien des Projekts gesucht.
  const stoff = (m) => {
    if (m === systemkatalog(art, 'material_des_querschnitts')) return t('gemäss Querschnitt');
    const da = (z.stabmaterialien || []).find((x) => x.kennung === m);
    return da ? materialname(da) : '–';
  };
  const linienlager = systemkatalog(art, 'linienlager');
  const linien = z.linien.map((l) => {
    const gelenke = l.gelenk_anfang && l.gelenk_ende ? t('Gelenk Anfang, Ende')
      : (l.gelenk_anfang && t('Gelenk Anfang')) || (l.gelenk_ende && t('Gelenk Ende')) || '';
    const lager = linienlager.filter((x) => l[x.feld] !== 'frei')
      .map((x) => (l[x.feld] === 'feder' ? t('{achse} gebettet', { achse: x.kurz }) : t('{achse} fest', { achse: x.kurz })));
    const stab = za.genau ? `${steifigkeit(l.ei, 'EI')} · ${steifigkeit(l.ea, 'EA')}`
      : (l.querschnitt && `${name(l.querschnitt)} · ${stoff(l.material)}`) || t('kein Stab');
    return zeile({
      kennung: l.kennung,
      was: `${l.von} → ${l.bis}`,
      wert: [
        stab,
        // Der Drehwinkel β einer Linie im Raum, wenn sie gedreht ist.
        l.drehung ? `β = ${l.drehung}°` : '',
        gelenke,
        ...lager,
      ].filter(Boolean).join(' · '),
    });
  });
  const lager = z.lager.map((l) => zeile({ kennung: l.kennung, was: t('an {knoten}', { knoten: l.knoten }), wert: lagertext(art, l) }));
  const lastfall = (lf) => z.lastfaelle.find((x) => x.kennung === lf)?.name || lf;
  const lastzeile = (last, wo, text) => zeile({
    kennung: last.kennung, was: wo, wert: `${text} · ${lastfall(last.lastfall)}`,
    vorher: () => lastfallWaehlen(a, a.bs, last.lastfall),
  });
  // Die Richtung einer Kraft -- im Raum auch die Achse eines Moments; in
  // der Ebene dreht jedes Moment um dieselbe (`gerichtet` im Katalog).
  const richtung = (last, la) => (la.gerichtet ? ` · ${lastrichtung(art, last.richtung).beschriftung}` : '');
  // Ein Wert mit Einheit wie getippt -- im System analytisch als Vielfaches: «q/2», «0 … q».
  const lastwert = (la, wa, wb = null) => {
    if (za.genau) return wb === null || wb === undefined ? za.text(wa, la.einheit) : za.bereich(wa, wb, la.einheit);
    return `${wb === null || wb === undefined ? `${wa}` : `${wa} … ${wb}`} ${la.einheit}`;
  };
  const stelleText = (last) => (za.genau ? t('bei {stelle}', { stelle: za.stelle.text(last.stelle) })
    : t('bei {stelle} %', { stelle: last.stelle }));
  const lasten = [
    ...z.linien.flatMap((l) => l.lasten.map((last) => {
      const la = lastart(art, last.art);
      if (la.verteilt && la.kraft && vomKern(last)) {
        const vomKern = genommen(frischeAntwort(a), last.kennung, last.lastfall);
        return lastzeile(last, t('auf {stab}', { stab: l.kennung }), vomKern
          ? `${zahlText(vomKern.last, 2)} ${la.einheit} · ${vomKern.name}` : t('noch ohne Wert'));
      }
      const stelle = la.verteilt ? '' : ` ${stelleText(last)}`;
      return lastzeile(last, t('auf {stab}', { stab: l.kennung }),
        `${la.beschriftung} ${lastwert(la, last.wert_a, last.wert_b)}${stelle}${richtung(last, la)}`);
    })),
    ...z.knotenlasten.map((p) => {
      const la = knotenlastart(art, p.art);
      return lastzeile(p, t('an {knoten}', { knoten: p.knoten }), `${la.beschriftung} ${lastwert(la, p.wert)}${richtung(p, la)}`);
    }),
  ];
  return [meldungsliste(a), ...listengruppen(a, [[t('Linien'), linien], [t('Lager', {}, 'mehrzahl'), lager], [t('Lasten'), lasten]])];
}

// ===========================================================================
// System
// ===========================================================================

export function systemGruppe(system) {
  const art = systemart(system.kennung);
  const texteDerArt = texte(art);
  // Der Lastfall der Zeichnung steht in ihrer Leiste, neben «Last».
  return kopfPanel(system, { schluessel: `${art}/System`, titel: t('System'), zusatz: texteDerArt.zusatz, breit: true }, {
    hilfe: erklaerung(texteDerArt.hilfe.vorzeichen.zeilen, texteDerArt.hilfe.vorzeichen.formel),
    mitte: [zeichenbereich(system, uebersicht)], zeichnung: true,
    unten: [el('details.bs-vorzeichen-huelle', {}, [el('summary', { text: t('Vorzeichen') }), texteDerArt.vorzeichenbild()])],
  });
}

// ===========================================================================
// Materialien
// ===========================================================================

/**
 * Die Materialien der Stäbe als Tabelle (Benutzer, 2026-10-24): je Zeile
 * ein Beton, Baustahl oder Holz des Projekts -- seine Kennwerte gesperrt,
 * gerechnet vom Kern -- oder ein eigenes mit Kennwerten von Hand: E und ρ,
 * im Raum dazu G. Betonstahl steht nicht zur Wahl: aus ihm ist kein Stab.
 * Daneben, welche Linien es nehmen.
 */
function materialienInhalt(system) {
  const art = systemart(system.kennung);
  const aendern = (veraenderer) => eintragAendern(system.kennung, veraenderer);
  // Je Art des Projekts, aus der ein Stab sein kann, die Kennwerte, die er nimmt.
  const kennwerte = systemkatalog(art, 'stabkennwerte');
  const spalten = systemkatalog(art, 'materialkennwerte');
  const klasse = systemkatalog(art, 'klassen', 'material');
  const titel = (stoffart) => katalog('materialarten', stoffart, 'titel');
  const stoffe = (stoffart) => zustand.projekt.materialien.filter((m) => m.art === stoffart);
  const angabe = (feldname) => feldangabe(klasse, feldname);
  const gesperrt = (stoff, kurz) => {
    const wert = stoff ? zustand.loesung?.werte?.[kennwertId(stoff, kennwerte[stoff.art][kurz])] : null;
    return el('span.bs-gesperrt', {
      text: wert ? wert.wert : '–', title: t('Vom Material des Projekts – zu ändern in der App «Materialien»'),
    });
  };
  const ausDemProjekt = (m, setzen) => {
    const stoff = stoffe(m.art).find((s) => s.kennung === m.stoff);
    // Das Feld nimmt jede Art, die Zeile die eine, die sie gewählt hat.
    const angabe = { stoffe: [m.art], keines: katalog('materialarten', m.art, 'kein') };
    return [
      materialliste({
        angabe, gewaehlt: m.stoff, titel: t('Ein {art} des Projekts', { art: titel(m.art) }), setzen: setzen('stoff'),
      }),
      el('span.bs-material-art', { text: titel(m.art) }),
      ...spalten.map((k) => gesperrt(stoff, k.kurz)),
    ];
  };
  const eigenes = (m, setzen) => [
    namensfeld({
      wert: m.name, setzen: setzen('name'), titel: t('Name des Materials – so steht es im Bericht'),
    }),
    el('span.bs-material-art', { text: t('eigenes') }),
    ...spalten.map((k) => zahlfeld({
      wert: m[k.kurz], schritt: k.schritt, angabe: angabe(k.kurz), titel: t('{kennwert} von Hand', { kennwert: k.beschreibung }),
      beiAenderung: setzen(k.kurz),
    })),
  ];
  const zeile = (m, i) => {
    const setzen = (feldname) => (wert) => aendern((s) => { s.stabmaterialien[i][feldname] = wert; });
    const benutzt = system.linien.filter((l) => l.material === m.kennung).map((l) => l.kennung);
    const weg = () => {
      if (benutzt.length) {
        melden(t('«{name}» trägt noch {staebe}.', { name: materialname(m), staebe: benutzt.join(', ') }), true);
        return;
      }
      aendern((s) => { s.stabmaterialien.splice(i, 1); });
    };
    const zellen = m.art === 'eigen' ? eigenes(m, setzen) : ausDemProjekt(m, setzen);
    return el('tr', {}, [
      ...zellen.map((z) => el('td', {}, [z])),
      el('td.bs-benutzt', {
        text: benutzt.join(', ') || '–', title: benutzt.length ? t('trägt {staebe}', { staebe: benutzt.join(', ') }) : t('trägt keinen Stab'),
      }),
      el('td', {}, [el('button.weg', { type: 'button', text: '×', title: t('Material löschen'), on: { click: weg } })]),
    ]);
  };
  const neu = (stoffart) => aendern((s) => {
    s.stabmaterialien.push(ausVorlage(klasse, {
      kennung: neueKennung(s, teilart(art, 'stabmaterialien').vorsilbe, s.stabmaterialien), art: stoffart,
      ...(stoffart === 'eigen' ? { name: naechsterName(t('Material'), s.stabmaterialien.map((m) => m.name)) }
        : { stoff: stoffe(stoffart)[0]?.kennung || '' }),
    }));
  });
  const kopf = [[t('Material')], [t('Art')], ...spalten.map((k) => [k.zeichen, angabe(k.kurz).einheit]), [t('trägt')], ['']];
  // Als Titel des Knopfs ohne Punkt, als Hinweis darunter mit.
  const fehlt = (stoffart) => t('Im Projekt gibt es {keinen} – anlegen in der App «Materialien»', {
    keinen: katalog('materialarten', stoffart, 'keinen'),
  });
  const fehltSatz = (stoffart) => t('Im Projekt gibt es {keinen} – anlegen in der App «Materialien».', {
    keinen: katalog('materialarten', stoffart, 'keinen'),
  });
  return [
    system.stabmaterialien.length ? el('div.tabelle-huelle', {}, [el('table.bs-materialien', {}, [
      el('thead', {}, [el('tr', {}, kopf.map(([text, einheit]) => el('th', {}, [
        text, einheit ? el('span.einheit', { text: ` ${einheit}` }) : null,
      ].filter(Boolean))))]),
      el('tbody', {}, system.stabmaterialien.map(zeile)),
    ])]) : el('p.leer-zeile', { text: t('Noch kein Material – ein Stab braucht eines.') }),
    el('div.bs-knopfreihe', {}, [
      ...Object.keys(kennwerte).map((stoffart) => el('button.knopf.knopf-klein', {
        type: 'button', text: `+ ${titel(stoffart)}`,
        title: stoffe(stoffart).length ? t('Ein {art} aus dem Projekt', { art: titel(stoffart) }) : fehlt(stoffart),
        disabled: !stoffe(stoffart).length, on: { click: () => neu(stoffart) },
      })),
      el('button.knopf.knopf-klein', {
        type: 'button', text: t('+ eigenes Material'), title: t('{kennwert} von Hand', { kennwert: aufzaehlen(spalten.map((k) => k.beschreibung)) }),
        on: { click: () => neu('eigen') },
      }),
    ]),
    // Warum ein Knopf gesperrt ist, sichtbar -- der Tooltip allein fehlt
    // auf dem Tablet (bis 2026-11-19).
    ...Object.keys(kennwerte).filter((stoffart) => !stoffe(stoffart).length)
      .map((stoffart) => el('p.hinweis', { text: fehltSatz(stoffart) })),
  ];
}

// ===========================================================================
// Querschnitte
// ===========================================================================

/** Die Kennwerte eines Querschnitts in Worten: «A und I», im Raum «A, I_y, I_z und I_T». */
const kennwertnamen = (art) => aufzaehlen(systemkatalog(art, 'kennwerte').map((k) => k.kurz));

/**
 * Die Art eines Querschnitts, wie der Katalog sie nennt: ihr kurzer Name
 * und, bei einer aus einer Platte oder Analyse, worauf er zeigt (`bezug`:
 * sein Feld mit der Kennung, die Liste des Projekts, wie eine heisst). Bis
 * 2026-12-11 fragte die Seite dafür fünfmal «ist es eine Platte?», und was
 * keine war, galt als Analyse.
 */
const querschnittsartVon = (art, q) => stellung(systemkatalog(art, 'querschnittsarten'), q.art);

/**
 * Die Materialien der Platte oder Querschnittsanalyse, auf die ein
 * Querschnitt zeigt -- für sie wählt E_eq seine Werte, wie in ihren eigenen
 * Kapiteln --, wie der Kern sie zählt (`materialien` in ihren
 * Zeichendaten). Ist noch keine gewählt, sagt es die Zeile. Bis 2026-12-11
 * baute die Seite dafür das Zeichenfenster der Analyse, ungesehen.
 */
function werkstoffeDerQuelle(bezug, q) {
  const kennung = q[bezug.feld];
  if (!kennung) return { materialien: [], leer: t('Noch keine {bauteil} gewählt.', { bauteil: bezug.heisst }) };
  return {
    materialien: zustand.loesung?.zeichendaten?.[kennung]?.materialien ?? null,
    wartet: t('Der Kern nennt die Materialien, sobald die {bauteil} rechnet.', { bauteil: bezug.heisst }),
  };
}

/**
 * Was der Kern zu einem Querschnitt gerechnet hat: seine Kennwerte, wie der
 * Katalog sie nennt -- und sein eigenes E --, oder nichts.
 */
function kennwerte(system, q) {
  const art = systemart(system.kennung);
  const zuordnung = zustand.loesung?.zuordnung?.[systemliste(art)]?.[system.kennung];
  const ids = zuordnung?.querschnitte?.[q.kennung];
  const werte = zustand.loesung?.werte || {};
  if (!ids) return null;
  const text = (id) => (werte[id] ? `${werte[id].wert} ${werte[id].einheit}` : '–');
  const E = zuordnung.module?.[q.kennung];
  return [...systemkatalog(art, 'kennwerte').map((k) => `${k.kurz} = ${text(ids[k.kurz])}`),
    ...(E ? [`E = ${text(E)}`] : [])].join(' · ');
}

/** Was der Kern zu einem Querschnitt meldet -- was ihm fehlt, oder ein Hinweis. */
function meldungenZu(system, q) {
  return (zustand.loesung?.zeichendaten?.[system.kennung]?.uebersicht?.meldungen || [])
    .filter((m) => m.elemente.includes(q.kennung));
}

/**
 * Ein kleines Bild eines Querschnitts: sein Umriss vom Kern, in die Box
 * eingepasst -- Aussparungen gerade-ungerade gefüllt. Ohne Umriss bei
 * Kennwerten von Hand ihre Namen, je zwei auf einer Zeile -- in der Ebene
 * «A, I», im Raum «A, I_y» und «I_z, I_T» --, sonst ein Fragezeichen: ein
 * Querschnitt, der nicht geht, oder noch ohne Platte oder Analyse.
 */
function umrissBild(system, q, breite, hoehe) {
  const polygone = zustand.loesung?.zeichendaten?.[system.kennung]?.umrisse?.[q.kennung] || [];
  const svg = svgEl('svg', {
    viewBox: `0 0 ${breite} ${hoehe}`, width: breite, height: hoehe, class: 'bs-umriss', 'aria-hidden': 'true',
  });
  const punkte = polygone.flat();
  if (!punkte.length) {
    const namen = q.art === 'kennwerte'
      ? systemkatalog(systemart(system.kennung), 'kennwerte').map((k) => k.kurz) : ['?'];
    const zeilen = [];
    for (let i = 0; i < namen.length; i += 2) zeilen.push(namen.slice(i, i + 2).join(', '));
    zeilen.forEach((zeile, i) => svg.append(formelText(svgEl('text', {
      x: breite / 2, y: hoehe / 2 + 4 + (i - (zeilen.length - 1) / 2) * 13, class: 'bs-umriss-text',
    }), zeile)));
    return svg;
  }
  const v = einpassung(umrissVon(punkte), breite, hoehe, { rand: 3 });
  const d = polygone.map((poly) => pfad(v, poly)).join(' ');
  svg.append(svgEl('path', { d, 'fill-rule': 'evenodd', class: 'bs-umriss-flaeche' }));
  return svg;
}

/**
 * Um welche Achse sich das Profil eines Querschnitts biegt, «y» oder «z» --
 * vom Kern, und nur, wo die Wahl etwas ändert: ein Rundrohr, ein
 * quadratisches Rohr, Vierkant- und Rundstahl sehen gedreht gleich aus
 * (Benutzer, 2026-11-27), und im Raum biegt sich jedes um beide Achsen.
 */
function biegeachse(system, q) {
  return zustand.loesung?.zeichendaten?.[system.kennung]?.biegeachsen?.[q.kennung] ?? null;
}

/** Die Masse einer Vorlage mit ihren Vorgaben, aus dem Katalog. */
function vorgabenDer(art, schluessel) {
  return Object.fromEntries((systemkatalog(art, 'vorlagen').find((v) => v.schluessel === schluessel)?.masse || [])
    .map((m) => [m.schluessel, m.vorgabe]));
}

/**
 * Woher ein Querschnitt kommt, in Worten -- die Platte oder Analyse beim
 * Namen; mit den Massen einer Vorlage; ein Profil mit der Achse, um die es
 * sich biegt, wo sie etwas ändert.
 */
function herkunftText(system, q) {
  const art = systemart(system.kennung);
  const { kurz, bezug } = querschnittsartVon(art, q);
  if (bezug) {
    const bauteil = zustand.projekt[bezug.liste].find((x) => x.kennung === q[bezug.feld]);
    return `${kurz} ${bauteil ? `«${bauteil.name}»` : t('– nicht gewählt –')}`;
  }
  if (q.art === 'vorlage') {
    const vorlage = systemkatalog(art, 'vorlagen').find((v) => v.schluessel === q.vorlage);
    const masse = (vorlage?.masse || []).map((m) => `${m.symbol} ${q.masse?.[m.schluessel] ?? m.vorgabe}`);
    return `${vorlage?.name || q.vorlage} · ${masse.join(' · ')} mm`;
  }
  if (q.art === 'profil') {
    const achse = biegeachse(system, q);
    return achse ? t('{profil} · um {achse}', { profil: q.profil, achse }) : q.profil;
  }
  if (q.art === 'kennwerte') return t('Kennwerte von Hand');
  throw new Error(`Woher ein Querschnitt der Art «${q.art}» kommt, sagt die Seite nicht.`);
}

/** Der Schlüssel des Fensters eines Querschnitts. */
const fensterVon = (kennung) => `querschnitt:${kennung}`;

/**
 * Ein Querschnitt als kompakte Zeile (Benutzer, 2026-10-24): links das
 * Bild -- ein Klick öffnet ihn im Fenster --, daneben Name, A und I und
 * woher er kommt.
 */
function querschnittZeile(system, q, i) {
  const art = systemart(system.kennung);
  const benutzt = system.linien.filter((l) => l.querschnitt === q.kennung).map((l) => l.kennung);
  // Ohne Kennwerte sagt die Meldung des Kerns, was dem Querschnitt fehlt.
  const werte = kennwerte(system, q);
  const fehler = meldungenZu(system, q).find((m) => m.fehler);
  const weg = () => {
    if (benutzt.length) {
      melden(t('«{name}» trägt noch {staebe}.', { name: q.name, staebe: benutzt.join(', ') }), true);
      return;
    }
    eintragAendern(system.kennung, (s) => { s.querschnitte.splice(i, 1); });
  };
  return el('div.bs-qzeile', {}, [
    el('button.bs-qbild', {
      type: 'button', title: t('Bearbeiten: woher {kennwerte} kommen, Masse', { kennwerte: kennwertnamen(art) }),
      on: { click: () => fensterOeffnen(fensterVon(q.kennung)) },
    }, [umrissBild(system, q, 44, 44)]),
    el('div.bs-qmitte', {}, [
      namensfeld({
        wert: q.name, titel: t('Name des Querschnitts'), klasse: '.bs-qname',
        setzen: (name) => eintragAendern(system.kennung, (s) => { s.querschnitte[i].name = name; }),
      }),
      werte ? el('div.bs-kennwerte', { text: werte })
        : el('div.bs-qfehler', { text: fehler?.text || t('{wo}: –', { wo: kennwertnamen(art) }), title: fehler?.text || '' }),
      el('div.bs-benutzt', {
        text: `${herkunftText(system, q)} · ${benutzt.length ? t('trägt {staebe}', { staebe: benutzt.join(', ') }) : t('trägt keinen Stab')}`,
      }),
    ]),
    el('button.weg', { type: 'button', text: '×', title: t('Querschnitt löschen'), on: { click: weg } }),
  ]);
}

/**
 * Die Vorlage als Auswahlliste, daneben ihr Bild mit den Massen dieses
 * Querschnitts (Benutzer, 2026-10-24), darunter die Masse -- Grenze, Satz
 * und Einheit jedes Masses kommen mit ihm aus dem Kern.
 */
function vorlageZeilen({ system, q, art, aendern }) {
  const vorlagen = systemkatalog(art, 'vorlagen');
  const vorlage = vorlagen.find((v) => v.schluessel === q.vorlage) || vorlagen[0];
  return [
    el('div.bs-qvorlage', {}, [
      feld(t('Vorlage'), auswahl({
        werte: vorlagen.map((v) => ({ wert: v.schluessel, beschriftung: v.name })),
        gewaehlt: q.vorlage,
        titel: t('Die Form des Querschnitts'),
        beiAenderung: (w) => aendern((x) => {
          x.vorlage = w;
          // Die Masse der neuen Vorlage, mit ihren Vorgaben -- die alten passten nicht.
          x.masse = vorgabenDer(art, w);
        }),
      })),
      umrissBild(system, q, 120, 90),
    ]),
    ...(vorlage?.masse || []).map((m) => feld(m.beschriftung, zahlfeld({
      wert: q.masse?.[m.schluessel] ?? m.vorgabe, schritt: m.schritt, angabe: m.angabe,
      titel: m.heisst,
      beiAenderung: (w) => aendern((x) => { x.masse = { ...x.masse, [m.schluessel]: w }; }),
    }), m.angabe.einheit)),
  ];
}

/**
 * Die Reihe als Schalter mit Bild, die Grösse als Liste -- beim Vollstahl
 * als Zahlen -- mit dem Bild daneben, wie die Vorlage (Benutzer,
 * 2026-10-24), und die Achse, wo sie etwas ändert. Dieselbe Wahl wie beim
 * Profil einer Querschnittsanalyse (profilwahl.js); einen Namen, der nicht
 * geht, meldet der Kern.
 */
function profilZeilen({ system, q, art, setzen }) {
  const achsen = biegeachse(system, q) ? systemkatalog(art, 'profilachsen') : [];
  return [
    wahlBlock(t('Reihe'), reihenSchalter(q.profil, setzen('profil'))),
    el('div.bs-qvorlage', {}, [
      el('div', {}, groessenZeilen(q.profil, setzen('profil'), feld)),
      umrissBild(system, q, 120, 90),
    ]),
    // Wie geschrieben: die Achsen heissen y und z, nicht Y und Z.
    achsen.length ? wahlBlock(t('Biegung'), wahlSchalter({
      werte: achsen, gewaehlt: q.achse, titel: t('Um welche Achse sich das Profil im Rahmen biegt'),
      setzen: setzen('achse'),
    })) : null,
  ];
}

/** Die Kennwerte von Hand, wie der Katalog sie nennt. */
function kennwerteZeilen({ q, art, aendern }) {
  return systemkatalog(art, 'kennwerte').map((k) => feld(k.kurz, zahlfeld({
    wert: q.kennwerte?.[k.kurz] ?? 0, schritt: k.schritt, angabe: k.angabe,
    titel: k.beschriftung,
    beiAenderung: (w) => aendern((x) => { x.kennwerte = { ...x.kennwerte, [k.kurz]: w }; }),
  }), k.angabe.einheit, k.beschriftung));
}

/** Die Zeilen einer Form, je Art -- einer aus einer Platte oder Analyse hat `bezugZeilen`. */
const FORMZEILEN = { vorlage: vorlageZeilen, profil: profilZeilen, kennwerte: kennwerteZeilen };

/** Die Platte oder Analyse, auf die ein Querschnitt zeigt, aus ihrer Liste im Projekt -- daneben sein Bild. */
function bezugZeilen({ system, q, kurz, bezug, setzen }) {
  return [el('div.bs-qvorlage', {}, [
    feld(kurz, bauteilliste({
      alle: zustand.projekt[bezug.liste], gewaehlt: q[bezug.feld], setzen: setzen(bezug.feld),
      inSandbox: istSandbox(system.kennung),
    })),
    umrissBild(system, q, 120, 90),
  ])];
}

/**
 * Welches E ein Stab hat, der das Material des Querschnitts nimmt: nur
 * einer aus einer Platte oder Analyse bringt eines mit (Benutzer,
 * 2026-10-24), und nur, wenn ein Stab es nimmt, steht die Wahl da -- sonst
 * sagt ein Satz, wo man sie findet. Bei einer Form wartet sie, bis der
 * Querschnitt zurückschaltet. Mit E_eq dazu N, M und die Rechenwerte je
 * Material der Quelle.
 */
function modulZeilen({ system, q, art, bezug, aendern, setzen }) {
  if (!bezug) return [];
  const eigenes = systemkatalog(art, 'material_des_querschnitts');
  if (!system.linien.some((l) => l.querschnitt === q.kennung && l.material === eigenes)) {
    // Sonst sucht man den Schalter (bis 2026-11-19 ohne ein Wort).
    return [el('p.hinweis', {
      text: t('Ob E₀ oder E_eq, wählt man hier, sobald ein Stab das Material «gemäss Querschnitt» '
        + 'nimmt – sonst gilt das E seines Materials.'),
    })];
  }
  const wahl = wahlBlock(t('E-Modul'), wahlSchalter({
    werte: systemkatalog(art, 'e_module').map((x) => ({ wert: x.wert, beschriftung: x.beschriftung, titel: x.titel })),
    gewaehlt: q.e_modul, titel: t('Das E der Stäbe «gemäss Querschnitt»'), setzen: setzen('e_modul'),
  }));
  if (q.e_modul !== 'e_eq') return [wahl];
  const eq = (veraenderer) => aendern((x) => veraenderer(x.eq));
  const zahl = (name, schritt, titel) => feld(name, zahlfeld({
    wert: q.eq[name], schritt, leer: 0, titel,
    beiAenderung: (w) => eq((x) => { x[name] = w; }),
  }), feldangabe('modul', name).einheit);
  return [
    wahl,
    zahl('N', 50, t('Normalkraft, bei der E_eq gilt – Zug positiv')),
    zahl('M', 10, t('Moment, bei dem E_eq gilt – {vorzeichen}', { vorzeichen: bezug.moment })),
    rechenwahlZeile(t('Rechenwerte wie in der Analyse'), q.eq, eq, {
      phiImmer: true, werkstoffe: { ...werkstoffeDerQuelle(bezug, q), klasse: 'modul' },
    }),
  ];
}

/**
 * Das Fenster eines Querschnitts -- beim Anlegen und mit einem Klick auf
 * sein Bild (Benutzer, 2026-10-24): woher A und I kommen, die Zeilen seiner
 * Art, das E der Stäbe «gemäss Querschnitt» und darunter die Kennwerte, wie
 * der Kern sie rechnete, mit dem, was er zum Querschnitt meldet: was ihm
 * fehlt, oder dass y und z keine Hauptachsen sind. Bis 2026-11-19 stand
 * ohne Kennwerte nichts da -- oder noch die Werte der Art vor dem
 * Umschalten.
 */
function querschnittFenster(system, kennung) {
  const i = system.querschnitte.findIndex((x) => x.kennung === kennung);
  if (i < 0) return null;
  const art = systemart(system.kennung);
  const q = system.querschnitte[i];
  const { kurz, bezug } = querschnittsartVon(art, q);
  const aendern = (veraenderer) => eintragAendern(system.kennung, (s) => veraenderer(s.querschnitte[i], s));
  const setzen = (feldname) => (wert) => aendern((x) => { x[feldname] = wert; });
  const ort = { system, q, art, kurz, bezug, aendern, setzen };
  const werte = kennwerte(system, q);
  return fenster({
    titel: t('Querschnitt'), zeichen: 'querschnitte', zusatz: `${system.name} · ${q.name}`,
    hilfe: erklaerung(texte(art).hilfe.querschnitte.zeilen, texte(art).hilfe.querschnitte.formel),
    inhalt: [
      el('button.knopf.knopf-klein.bs-zurueck', {
        type: 'button', text: t('← alle Querschnitte'), on: { click: () => fensterOeffnen('querschnitte') },
      }),
      feld(t('Name'), namensfeld({ wert: q.name, setzen: setzen('name'), titel: t('Name des Querschnitts') })),
      wahlBlock(t('{kennwerte} aus', { kennwerte: kennwertnamen(art) }), wahlSchalter({
        werte: systemkatalog(art, 'querschnittsarten')
          .map((x) => ({ wert: x.wert, beschriftung: x.kurz, titel: x.beschriftung })),
        gewaehlt: q.art, titel: t('Woher {kennwerte} kommen', { kennwerte: kennwertnamen(art) }),
        // Jede Art hat ihre eigenen Felder: umschalten heisst nur die Art
        // setzen, und wer zurückschaltet, findet ihre alten Zahlen (Benutzer,
        // 2026-11-19). Bis dahin teilten sich die Arten Masse und Bezug, und
        // hier wurde abgeräumt, was der Kern sonst ablehnte -- dreimal
        // nachgebessert.
        setzen: setzen('art'),
      })),
      ...(bezug ? bezugZeilen(ort) : FORMZEILEN[q.art](ort)),
      ...modulZeilen(ort),
      werte ? el('p.bs-kennwerte', { text: werte }) : null,
      ...meldungshinweise(meldungenZu(system, q)),
    ],
  });
}

/** Je Querschnitt eine Zeile; ein neuer öffnet gleich sein Fenster. */
function querschnitteInhalt(system) {
  const art = systemart(system.kennung);
  const klasse = systemkatalog(art, 'klassen', 'querschnitt');
  const neu = () => {
    let kennung;
    eintragAendern(system.kennung, (s) => {
      kennung = neueKennung(s, teilart(art, 'querschnitte').vorsilbe, s.querschnitte);
      const name = naechsterName(t('Querschnitt'), s.querschnitte.map((q) => q.name));
      s.querschnitte.push(ausVorlage(klasse, { kennung, name }));
    });
    fensterOeffnen(fensterVon(kennung));
  };
  return [
    ...(system.querschnitte.length ? system.querschnitte.map((q, i) => querschnittZeile(system, q, i))
      : [el('p.leer-zeile', { text: t('Noch kein Querschnitt.') })]),
    el('button.knopf.knopf-klein', { type: 'button', text: t('+ Querschnitt'), on: { click: neu } }),
  ];
}

// ===========================================================================
// Die Knöpfe der Eingaben
// ===========================================================================

/**
 * Material, Querschnitte, Lastfälle, Kombinationen und die Statik-Analyse
 * als Knöpfe, jeder mit seinem Fenster -- wie die Kapitel der
 * Querschnittsanalyse (Benutzer, 2026-10-24). Unter dem Namen klein, wie
 * viele es gibt. Dieselben für beide Arten, mit den Hilfen der Art.
 */
const kapitelVon = (art) => [
  {
    titel: t('Tragwerk'),
    kapitel: [
      {
        schluessel: 'material', name: t('Material'), titel: t('Materialien'), hilfe: texte(art).hilfe.materialien,
        inhalt: materialienInhalt,
        stand: (s) => zeilenstand(s.stabmaterialien, (n) => t('{n} {n:Material|Materialien}', { n }), t('kein Material')),
      },
      {
        schluessel: 'querschnitte', name: t('Querschnitte'), titel: t('Querschnitte'), hilfe: texte(art).hilfe.querschnitte,
        inhalt: querschnitteInhalt,
        stand: (s) => zeilenstand(s.querschnitte, (n) => t('{n} {n:Querschnitt|Querschnitte}', { n }), t('kein Querschnitt')),
      },
    ],
  },
  lastenKapitel({
    klasse: art,
    eigengewicht: {
      text: 'ρ · g · A',
      titel: t('Je Stab Dichte mal g = 10 m/s² mal Fläche – beim Beton die Dichte des Stahlbetons'),
    },
  }),
  {
    titel: t('Analyse'),
    kapitel: [
      {
        schluessel: 'statik', name: t('Statik-Analyse'), titel: t('Statik-Analyse'), hilfe: texte(art).hilfe.statik,
        inhalt: statikInhalt,
        stand: (s) => zeilenstand(s.diagramme, (n) => t('{n} {n:Diagramm|Diagramme}', { n }), t('kein Diagramm')),
      },
    ],
  },
];

/** Die Fenster des Systems, nach ihrem Schlüssel: die Kapitel und je Querschnitt seines. */
export function balkensystemFenster(system, schluessel) {
  const [wo, kennung] = String(schluessel).split(':');
  return wo === 'querschnitt' && kennung ? querschnittFenster(system, kennung)
    : kapitelFenster(system, kapitelVon(systemart(system.kennung)), schluessel);
}

// ===========================================================================
// Statik-Analyse
// ===========================================================================

/**
 * Welche Diagramme rechts stehen -- je Zeile ein Fall und was das Diagramm
 * von ihm zeigt (`diagrammzeilen`, Benutzer, 2026-10-23). Ein Knopf mit
 * Fenster wie die Eingaben (Benutzer, 2026-10-24).
 */
export function statikInhalt(system) {
  const art = systemart(system.kennung);
  return diagrammzeilen(system, {
    groessen: () => systemkatalog(art, 'diagrammgroessen'), vorlage: systemkatalog(art, 'klassen', 'diagramm'),
    // Analytisch sagt eine Kombination nicht, wofür sie gilt.
    huellen: 'automatisch' in system ? katalog('faelle', 'umhuellende') : [],
  });
}

// ===========================================================================

export function balkensystemEditor(system) {
  const art = systemart(system.kennung);
  return [systemGruppe(system),
    kapitelPanel(system, kapitelVon(art), { schluessel: `${art}/Eingaben`, titel: t('Eingaben') })];
}
