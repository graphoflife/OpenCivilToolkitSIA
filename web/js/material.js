/**
 * material.js -- der Editor eines Materials: Bezeichnung und Kennwerte.
 *
 * NORMSORTE ODER EIGENES MATERIAL:
 * Eine Normsorte nach SIA ist gesperrt -- kein Feld lässt sich anfassen, auch
 * die Sorte nicht. Wer abweichen will, legt ein eigenes Material an
 * (materialwahl.js): es heisst BE1, S1, ST1 oder SP1 und ist änderbar. So kann keine
 * abgewandelte Festigkeit unter einer Normbezeichnung im Bericht landen.
 * Das Wasser ist ebenso gesperrt, steht aber in keiner Norm: es heisst eine
 * feste Sorte (`festeSorte`).
 *
 * Angezeigt wird immer der Wert aus der letzten Lösung, nie ein in der
 * Oberfläche nachgerechneter. Bis 2026-10-18 stand der Editor in editor.js,
 * zusammen mit dem der Platte.
 */

import {
  feld, namensfeld, panel, zweiSchalter,
} from './bausteine.js';
import { el, zahlfeld } from './dom.js';
import { span } from './mathe.js';
import { eintragAendern, katalog, kennwertId, zustand } from './zustand.js';

function gerechnet(id) {
  return zustand.loesung?.werte?.[id] || null;
}

/**
 * Wie eine Sorte der Art `art` heisst, die bleibt, wie sie ist: nach SIA eine
 * «Normsorte» mit der Marke «SIA». Das Wasser steht in keiner Norm und ist
 * eine «feste Sorte», Marke «fest» -- ob eine Art aus einer Norm kommt, sagt
 * der Kern (`aus_norm`). `gross` beginnt einen Satz, `klein` steht in ihm.
 */
export function festeSorte(art) {
  return katalog('materialarten', art, 'aus_norm')
    ? {
      marke: 'SIA', stil: 'sia', lang: 'Normsorte nach SIA', gross: 'Normsorte',
      klein: 'Normsorte', grundwerte: 'Sortentabelle, Norm',
    }
    : {
      marke: 'fest', stil: 'fest', lang: 'Feste Sorte', gross: 'Feste Sorte',
      klein: 'feste Sorte', grundwerte: 'Sorte, nach Vorgabe',
    };
}

/**
 * Die Marke einer Sorte, die bleibt, wie sie ist -- vor ihrem Namen links
 * und über ihren Kennwerten: «SIA» rot, «fest» blau. Rot ist nur «SIA»
 * (Benutzer, 2026-12-03).
 */
export function sortenmarke(art) {
  const fest = festeSorte(art);
  return el(`span.${fest.stil}`, { text: fest.marke, title: `${fest.lang} – nicht änderbar` });
}

/**
 * Ein Kennwert eines Materials als Zeile: bei einer Normsorte gesperrt, bei
 * einem eigenen änderbar, ein gerechneter mit Haken zum Überschreiben.
 */
function kennwertZeile(material, vorlage) {
  const gesperrt = !material.eigenstaendig;
  const wert = gerechnet(kennwertId(material, vorlage.kurzname));
  const istUeberschrieben = vorlage.kurzname in material.ueberschreibungen;
  const istAbweichend = vorlage.kurzname in material.abweichungen;

  let anzeige = null;
  if (istUeberschrieben) anzeige = material.ueberschreibungen[vorlage.kurzname];
  else if (istAbweichend) anzeige = material.abweichungen[vorlage.kurzname];
  else if (wert) anzeige = Number(wert.zahl.toFixed(vorlage.stellen));

  const schreibbar = !gesperrt && (!vorlage.berechnet || istUeberschrieben);

  const eingabe = zahlfeld({
    wert: anzeige,
    schritt: vorlage.stellen >= 3 ? 0.001 : (vorlage.stellen >= 1 ? 0.1 : 1),
    // Über null, wie der Kern es verlangt: bis 2026-11-19 führten die
    // Pfeile bis 0, und das Material rechnete nicht mehr.
    angabe: vorlage.angabe,
    readonly: !schreibbar,
    titel: gesperrt ? `${festeSorte(material.art).lang} – nicht änderbar`
      : (vorlage.berechnet && !istUeberschrieben
        ? 'Wird gerechnet – zum Überschreiben daneben «von Hand» wählen' : ''),
    // Leer: die eigene Zahl weg, der Wert der Sorte gilt wieder.
    leer: null,
    beiAenderung: (neu) => eintragAendern(material.kennung, (m) => {
      const topf = vorlage.berechnet ? m.ueberschreibungen : m.abweichungen;
      if (neu === null) delete topf[vorlage.kurzname];
      else topf[vorlage.kurzname] = neu;
    }),
  });

  // Überschrieben wird der gerechnete Wert. Fehlt er, weil das Material
  // nicht rechnet, gibt es nichts zu überschreiben -- bis 2026-11-19 setzte
  // der Haken dann eine 0, die der Kern abweist. Ein Schalter statt des
  // Hakens (Benutzer, 2026-11-19), der sagt, woher die Zahl kommt; eine
  // Normsorte hat keinen, an ihr ist nichts zu wählen.
  const ohneWert = !istUeberschrieben && anzeige === null;
  const schalter = vorlage.berechnet && !gesperrt
    ? zweiSchalter({
      stellungen: [[false, 'gerechnet'], [true, 'von Hand']],
      gewaehlt: istUeberschrieben, aus: ohneWert,
      titel: ohneWert ? 'Noch kein gerechneter Wert – überschreiben lässt er sich, sobald er gerechnet ist'
        : 'Gerechnet oder von Hand überschrieben – Klicken schaltet um',
      setzen: (vonHand) => eintragAendern(material.kennung, (m) => {
        if (vonHand) m.ueberschreibungen[vorlage.kurzname] = anzeige;
        else delete m.ueberschreibungen[vorlage.kurzname];
      }),
    })
    : null;

  const zuruecksetzen = (istAbweichend && !vorlage.berechnet && !gesperrt)
    ? el('button.knopf.knopf-zart', {
      text: '↺', title: 'Sortenwert zurücksetzen',
      on: {
        click: () => eintragAendern(material.kennung, (m) => {
          delete m.abweichungen[vorlage.kurzname];
        }),
      },
    })
    : el('span');

  return el('div.kennwert', {
    class: `${istUeberschrieben ? 'ist-ueberschrieben' : ''} ${schalter ? 'mit-schalter' : ''}`,
    // Die Normstelle des gerechneten Werts: sie kann je Sorte eine andere
    // sein -- beim Stahl II SIA 269/2:2011 statt SIA 262:2025.
    title: [vorlage.beschreibung, wert?.referenz || vorlage.referenz].filter(Boolean).join(' — '),
  }, [
    el('span.bezeichnung', {}, [span(vorlage.symbol), ' ', el('small', { text: vorlage.beschreibung })]),
    schalter,
    eingabe,
    el('span.einheit', { text: vorlage.einheit === '-' ? '' : vorlage.einheit }),
    zuruecksetzen,
  ]);
}

/**
 * Die Erzeugnisse der Sorte, wo die Art welche hat -- beim Spannstahl Drähte,
 * Litzen und Stäbe: woraus ein Spannglied sein kann, mit der Fläche aus der
 * Tabelle. Ein eigenes Material hat die seiner Vorlage.
 */
function erzeugnisPanel(material) {
  const art = katalog('materialarten', material.art);
  const liste = art.erzeugnisse?.[material.sorte];
  if (!liste?.length) return null;
  const kopf = ['Erzeugnis', '⌀ [mm]', 'A_p [mm²]', 'Bezeichnung'];
  return panel({ schluessel: 'material/Erzeugnisse', titel: 'Erzeugnisse', zusatz: art.erzeugnisquelle }, [
    el('table.gitter', {}, [
      el('thead', {}, [el('tr', {}, kopf.map((k) => el('th', { text: k })))]),
      el('tbody', {}, liste.map((e) => el('tr', {}, [
        el('td', { text: e.beschriftung }), el('td', { text: e.durchmesser.toFixed(1) }),
        el('td', { text: String(e.flaeche) }), el('td', { text: e.bezeichnung }),
      ]))),
    ]),
  ]);
}

export function materialEditor(material) {
  const vorlagen = katalog('materialarten', material.art, 'kennwerte');
  const gesperrt = !material.eigenstaendig;
  const fest = festeSorte(material.art);
  const anzahlUeberschrieben = Object.keys(material.ueberschreibungen).length;

  // Eine Normsorte bleibt, wie sie ist -- es gibt keinen Weg, sie zu ändern,
  // auch nicht ihre Sorte (Benutzer, 2026-10-16). Ein eigenes Material trägt
  // keine Sorte; seine Vorlage zählt nur beim Anlegen.
  const kopf = gesperrt
    ? el('div.gesperrt-hinweis', {}, [
      sortenmarke(material.art),
      el('div', { style: { flex: '1 1 220px' } }, [
        el('b', { text: `${fest.gross} ${material.sorte}` }),
        ` · ${katalog('materialarten', material.art, 'grundlagen', material.sorte)}; nicht `
        + 'änderbar. Abweichen: links «+» → eigenes Material.',
      ]),
    ])
    : el('div.gesperrt-hinweis', {
      style: { background: 'var(--warn-hell)', borderColor: 'var(--warn)' },
    }, [
      el('div', { style: { flex: '1 1 220px' } }, [
        el('b', { text: 'Eigenes Material' }),
        ' · Die Kennwerte sind änderbar und entsprechen nicht zwingend der Norm.',
      ]),
    ]);

  return [
    kopf,
    panel({ schluessel: 'material/Material', titel: 'Material' }, [
      feld('Bezeichnung', namensfeld({
        wert: material.name || material.sorte, gesperrt,
        titel: gesperrt ? `Eine ${fest.klein} trägt zwingend ihre Sortenbezeichnung` : '',
        pruefen: (name) => {
          if (katalog('materialarten', material.art, 'anlegen').includes(name)) {
            return `Den Namen «${name}» trägt eine ${fest.klein}`;
          }
          return vergeben(material, name) ? `Den Namen «${name}» trägt schon ein anderes Material` : '';
        },
        setzen: (name) => eintragAendern(material.kennung, (m) => { m.name = name; }),
      })),
    ]),

    panel({ schluessel: 'material/Grundwerte', titel: 'Grundwerte', zusatz: fest.grundwerte },
      vorlagen.filter((v) => !v.berechnet).map((v) => kennwertZeile(material, v))),

    panel({
      schluessel: 'material/Abgeleitete Kennwerte',
      titel: 'Abgeleitete Kennwerte',
      zusatz: anzahlUeberschrieben
        ? el('button.knopf.knopf-zart', {
          text: `${anzahlUeberschrieben} überschrieben — zurücksetzen`,
          on: {
            click: () => eintragAendern(material.kennung, (m) => { m.ueberschreibungen = {}; }),
          },
        })
        : (gesperrt ? 'gesperrt' : ''),
    }, vorlagen.filter((v) => v.berechnet).map((v) => kennwertZeile(material, v))),

    erzeugnisPanel(material),
  ];
}

/**
 * Ob ein anderes Material schon so heisst. Zwei gleich benannte hielten das
 * ganze Projekt an -- im Bericht liesse sich nicht erkennen, welches gemeint
 * ist (`Projekt.regeln`); darum weist schon das Feld den Namen ab. Ebenso
 * den einer Normsorte: ein eigenes Material darf nicht so heissen
 * (`MaterialEintrag.regeln`), bis 2026-11-19 merkte man es erst am Bauteil,
 * das nicht mehr rechnete.
 */
function vergeben(material, name) {
  return zustand.projekt.materialien
    .some((m) => m.kennung !== material.kennung && (m.name || m.sorte) === name);
}

/** Was über dem Editor steht: die Art, und ob es eine Normsorte ist -- oder eine feste Sorte. */
export function materialHinweis(material) {
  return katalog('materialarten', material.art, 'titel')
    + (material.eigenstaendig ? ' · eigenes Material' : ` · ${festeSorte(material.art).lang}`);
}
