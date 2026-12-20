/**
 * dom.js -- Kleine Helfer für den Aufbau von DOM-Bäumen.
 *
 * Kein Rahmenwerk, keine Übersetzung: die Oberfläche ist klein genug, dass
 * ausgeschriebenes DOM lesbarer bleibt als eine Vorlagensprache -- und sie
 * läuft ohne Bauschritt direkt im Browser.
 *
 * Durchgehend wird `textContent` gesetzt und nie `innerHTML` mit fremden
 * Zeichenketten. Namen von Materialien und Nachweisen kommen vom Benutzer und
 * dürfen kein Markup einschleusen können.
 */

import { t } from './sprache.js';

/**
 * Baut ein Element.
 * @param {string} tag        z.B. 'div' oder 'div.klasse.andere'
 * @param {Object} [eigen]    Attribute; `class`, `text`, `html`, `dataset`,
 *                            `on` (Ereignisse) und `style` werden gesondert behandelt
 * @param {Array}  [kinder]
 */
export function el(tag, eigen = {}, kinder = []) {
  const [name, ...klassen] = tag.split('.');
  const knoten = document.createElement(name || 'div');
  if (klassen.length) knoten.classList.add(...klassen);

  for (const [schluessel, wert] of Object.entries(eigen)) {
    if (wert === null || wert === undefined || wert === false) continue;
    if (schluessel === 'class') knoten.classList.add(...String(wert).split(' ').filter(Boolean));
    else if (schluessel === 'text') knoten.textContent = String(wert);
    else if (schluessel === 'html') knoten.innerHTML = wert;
    else if (schluessel === 'dataset') Object.assign(knoten.dataset, wert);
    else if (schluessel === 'style') stileSetzen(knoten, wert);
    else if (schluessel === 'on') {
      for (const [art, hoerer] of Object.entries(wert)) knoten.addEventListener(art, hoerer);
    } else if (schluessel in knoten) knoten[schluessel] = wert;
    else knoten.setAttribute(schluessel, wert);
  }

  for (const kind of [].concat(kinder)) {
    if (kind === null || kind === undefined || kind === false) continue;
    knoten.append(kind instanceof Node ? kind : document.createTextNode(String(kind)));
  }
  return knoten;
}

/**
 * Die Stile eines Knotens -- eigene Eigenschaften (`--felder`) über
 * `setProperty`: `Object.assign` setzt sie nicht, und bis 2026-10-18 kam so
 * das `--felder` der Gebrauchsfälle nie an.
 */
function stileSetzen(knoten, stile) {
  for (const [eigenschaft, wert] of Object.entries(stile)) {
    if (eigenschaft.startsWith('--')) knoten.style.setProperty(eigenschaft, wert);
    else knoten.style[eigenschaft] = wert;
  }
}

/**
 * Dasselbe für SVG: eigener Namensraum, sonst zeichnet der Browser nichts.
 *
 * Steht neben `el`, weil es dieselbe Aufgabe hat. Vorher lag es in
 * `diagramm.js` -- solange dort alles gezeichnet wurde, fiel das nicht auf.
 * `text` setzt wie dort den Inhalt, kein Attribut.
 */
export function svgEl(name, attribute = {}) {
  const knoten = document.createElementNS('http://www.w3.org/2000/svg', name);
  for (const [k, v] of Object.entries(attribute)) {
    if (v === null || v === undefined) continue;
    if (k === 'text') knoten.textContent = String(v);
    else knoten.setAttribute(k, String(v));
  }
  return knoten;
}

/** Ein Teil einer Zeichnung mit Titel, zu lesen beim Darüberfahren: ein Text oder eine Liste, je Zeile einer. */
export function mitTitel(knoten, texte) {
  if (texte?.length) knoten.append(svgEl('title', { text: [].concat(texte).join('\n') }));
  return knoten;
}

/**
 * Der Weg durch `punkte`, je `[x, y]` im Bild, als `d` eines SVG-Pfads:
 * offen; wer ihn schliesst, hängt « Z» an. Bis 2026-12-03 baute jede
 * Zeichnung ihn selbst, an neunzehn Stellen.
 */
export function wegDurch(punkte) {
  return punkte.map(([x, y], i) => `${i ? 'L' : 'M'}${x.toFixed(1)} ${y.toFixed(1)}`).join(' ');
}

/**
 * Eine Farbe aus dem Stil, etwa `stilfarbe('richtung-x')` für `--richtung-x`.
 *
 * Für die Zeichnungen, die ihre Farben als SVG-Attribut setzen: sie nehmen
 * den fertigen Wert aus dem Stil (`web/css/`), damit jede Farbe nur dort festgelegt ist.
 * Vorher stand das Blau der x-Lagen einmal im Stil und einmal hier -- und
 * eine neue Farbe hätte die Maske umgefärbt und das Querschnittsbild nicht.
 */
export function stilfarbe(name) {
  return getComputedStyle(document.documentElement).getPropertyValue(`--${name}`).trim();
}

export function leeren(knoten) {
  while (knoten.firstChild) knoten.removeChild(knoten.firstChild);
  return knoten;
}

export function ersetzen(knoten, ...kinder) {
  leeren(knoten).append(...kinder.filter(Boolean));
  return knoten;
}

/**
 * Nächster Wert in einer Richtung -- entweder aus einer Stufenliste oder in
 * gleichmässigen Schritten.
 *
 * Bei Stufen wird der nächste Listeneintrag genommen, bei gleichmässigen
 * Schritten das nächste Vielfache. Ein Wert zwischen zwei Stufen rastet also
 * beim ersten Druck ein, statt die Zwischenlage mitzuschleppen.
 *
 * Nach unten ist hier nichts begrenzt. Wo null die Grenze ist -- Durchmesser,
 * Teilung, Stabzahl --, sagt das Feld es über `min`. Eine eingebaute Sperre bei
 * null hielt dagegen auch die Schnittgrössen fest, und ein Moment darf negativ
 * sein.
 */
export function naechsteStufe(wert, richtung, { stufen, schritt = 1 } = {}) {
  const jetzt = Number.isFinite(wert) ? wert : 0;

  if (stufen?.length) {
    const sortiert = [...stufen].sort((a, b) => a - b);
    const naechster = richtung > 0
      ? sortiert.find((s) => s > jetzt + 1e-9)
      : [...sortiert].reverse().find((s) => s < jetzt - 1e-9);
    return naechster ?? (richtung > 0 ? sortiert.at(-1) : sortiert[0]);
  }

  // Auf das nächste Vielfache von `schritt` einrasten -- gerundet auf die
  // Stellen des Schritts: 6 · 0.05 ist in Gleitkomma 0.30000000000000004, und
  // genau das stand dann im Feld.
  const stufe = richtung > 0
    ? Math.floor(jetzt / schritt + 1e-9) + 1
    : Math.ceil(jetzt / schritt - 1e-9) - 1;
  const stellen = (String(schritt).split('.')[1] || '').length;
  return Number((stufe * schritt).toFixed(stellen));
}

/**
 * Wie ein Feld eine Eingabe übernimmt: `tat` ist, was es mit ihr täte. Ein
 * Versprechen mit dem Satz, warum nicht -- leer, wenn sie getan ist. Die App
 * setzt es beim Start (`eingabenPruefen`): dann fragt jedes Feld den Kern,
 * bevor es etwas am Projekt ändert (`geprueftTun` in maske.js). Ohne
 * App, etwa im Test, nimmt jedes Feld jede Zahl.
 */
let uebernahme = async (tat) => {
  tat();
  return '';
};

/** Wie die Felder eine Eingabe übernehmen -- einmal beim Start der App (`uebernahme`). */
export function eingabenPruefen(wie) {
  uebernahme = wie;
}

/**
 * Wie ein Bruchfeld seinen Text liest, bevor es ihn übernimmt: der Kern
 * kürzt ihn -- «0.25» wird «1/4» -- oder sagt, warum er keine Zahl ist
 * (Anfrage `genaue_zahl`). `{text}` oder `{grund}`. Die App setzt es beim
 * Start (`bruecheLesen`); ohne App, etwa im Test, nimmt das Feld den Text,
 * wie er dasteht.
 */
let bruchLesen = async (text) => ({ text });

/** Wie die Bruchfelder ihren Text lesen -- einmal beim Start der App (`bruchLesen`). */
export function bruecheLesen(wie) {
  bruchLesen = wie;
}

/**
 * Ein Feld für eine genaue Zahl: «2», «1/3», «0.25», «1/3 + 1/4» -- mit
 * `unendlich` auch «∞». Ein Textfeld ohne Pfeile: einen Bruch rückt man
 * nicht in Schritten. Was es nimmt, liest erst der Kern (`bruchLesen`) und
 * prüft dann, wie jedes Feld, ob es ins Projekt passt (`uebernahme`); was
 * er abweist, meldet es und stellt den alten Text zurück. Leer gilt `leer`,
 * wo es eines gibt -- sonst bleibt der alte Text.
 */
export function bruchfeld({
  wert, beiAenderung, titel, leer, platzhalter, unendlich = false, readonly,
}) {
  const zurueck = (grund) => {
    melden(t('{grund} – nicht übernommen.', { grund }), true);
    feld.value = wert ?? '';
  };
  const uebernehmen = async (neu) => {
    const grund = await uebernahme(() => beiAenderung(neu));
    if (grund) zurueck(grund);
  };
  const lesen = async (roh) => {
    try {
      const gelesen = await bruchLesen(roh, unendlich);
      if (gelesen.grund) zurueck(gelesen.grund);
      else await uebernehmen(gelesen.text);
    } catch (fehler) {
      zurueck(fehler.message);
    }
  };
  const feld = el('input.bruchfeld', {
    type: 'text', value: wert ?? '', title: titel, readOnly: !!readonly, placeholder: platzhalter,
    spellcheck: false, autocomplete: 'off',
    on: {
      change: (e) => {
        const roh = e.target.value.trim();
        if (roh !== '') lesen(roh);
        else if (leer !== undefined) uebernehmen(leer);
        else e.target.value = wert ?? '';
      },
    },
  });
  return feld;
}

/**
 * Zahlenfeld mit einheitlichem Verhalten.
 *
 * Die Pfeile sind eigene Knöpfe statt des Browser-Drehfelds, weil das nur
 * gleichmässige Schritte kann. Durchmesser springen aber von 22 auf 26 und
 * von 30 auf 34 -- eine Liste, kein Raster.
 *
 * Ein geleertes Feld behält seinen bisherigen Wert. Eigene Vorgaben kennt die
 * Oberfläche nicht -- die stehen im Kern, und vorher stand hier dieselbe Zahl
 * ein zweites Mal (`q.h = v ?? 300`). Nur wo leer etwas heisst, sagt das Feld
 * es mit `leer`: `0` für «keins» (kein Stab, keine Last), `null` für «zurück
 * zum Normwert».
 *
 * Die Pfeile gehen bis zu den Grenzen, die der Kern über das Feld sagt
 * (`angabe`, aus `katalog.felder`) -- eine ausgeschlossene rückt um einen
 * Schritt nach innen, «grösser als null» heisst beim Schritt 0.1 ab 0.1 --,
 * oder bis `min` und `max`. Ob es eine Zahl nimmt, fragt es den Kern, bevor
 * es sie übernimmt (`uebernahme`): eine Zahl ausserhalb, eine Kommazahl in
 * einem Feld für ganze, α_min über α_max, eine Platte, die Überdeckung und
 * Stäbe nicht fasst. Es sagt es mit den Worten des Kerns und behält seinen
 * Wert: bis 2026-10-18 rundete die Oberfläche eine Neigung von 37.5° still
 * auf 38°, bis 2026-11-19 hielt eine Stelle von 150 % erst beim Rechnen ihr
 * Bauteil an. Bis 2026-12-11 prüfte das Feld die Grenzen selbst, auch gegen
 * ein anderes Feld, und fragte den Kern nur für wenige.
 *
 * @param {number[]} [stufen]  erlaubte Werte; sonst wird `schritt` verwendet
 * @param {number|null} [leer] was ein geleertes Feld meldet; fehlt es, bleibt
 *                             der bisherige Wert
 * @param {string} [platzhalter] blass im leeren Feld -- was dann gilt
 * @param {Object} [angabe]    was der Kern über das Feld weiss: Grenzen für die Pfeile
 */
export function zahlfeld({
  wert, schritt = 1, stufen, min, max, beiAenderung, titel, readonly, leer, platzhalter, angabe = {},
}) {
  const unten = min ?? angabe.ab ?? (angabe.ueber === undefined ? undefined : angabe.ueber + schritt);
  const oben = max ?? angabe.bis ?? (angabe.unter === undefined ? undefined : angabe.unter - schritt);
  // Der Satz des Kerns nennt die Zahl schon, wo es auf sie ankommt («…, angegeben ist -5 mm»).
  const uebernehmen = async (neu) => {
    const grund = await uebernahme(() => beiAenderung(neu));
    if (!grund) return;
    melden(t('{grund} – nicht übernommen.', { grund }), true);
    feld.value = wert ?? '';
  };

  const feld = el('input', {
    type: 'number',
    value: wert ?? '',
    step: 'any',
    min: unten, max: oben, title: titel, readOnly: !!readonly, placeholder: platzhalter,
    on: {
      change: (e) => {
        const roh = e.target.value.trim();
        if (roh !== '') uebernehmen(Number(roh));
        else if (leer !== undefined) uebernehmen(leer);
        else e.target.value = wert ?? '';
      },
      keydown: (e) => {
        if (readonly || (e.key !== 'ArrowUp' && e.key !== 'ArrowDown')) return;
        e.preventDefault();
        ruecken(e.key === 'ArrowUp' ? 1 : -1);
      },
    },
  });

  const ruecken = (richtung) => {
    if (readonly) return;
    const jetzt = feld.value.trim() === '' ? null : Number(feld.value);
    let neu = naechsteStufe(jetzt ?? 0, richtung, { stufen, schritt });
    if (unten !== undefined && unten !== null) neu = Math.max(neu, unten);
    if (oben !== undefined && oben !== null) neu = Math.min(neu, oben);
    feld.value = String(neu);
    uebernehmen(neu);
  };

  if (readonly) return feld;

  const pfeil = (zeichen, richtung, beschriftung) => el('button.zahlpfeil', {
    text: zeichen, type: 'button', tabIndex: -1, title: beschriftung,
    on: { click: (e) => { e.preventDefault(); ruecken(richtung); } },
  });

  return el('div.zahlfeld', {}, [
    feld,
    el('div.zahlpfeile', {}, [
      pfeil('▴', 1, t('grösser')),
      pfeil('▾', -1, t('kleiner')),
    ]),
  ]);
}

/**
 * Ein Klick in ein Text- oder Zahlenfeld markiert seinen ganzen Inhalt: wer
 * dann tippt, ersetzt ihn (Benutzer, 2026-10-18). Erst ein zweiter Klick
 * setzt den Cursor an eine Stelle. Mehrzeilige Felder -- eine Beschreibung,
 * ein Skript -- bleiben aussen vor: dort ersetzte ein Tastendruck den ganzen
 * Text.
 *
 * Markiert wird beim Fokus, für die ganze Seite an einer Stelle. Fokussiert
 * ein Klick das Feld, hebt der Browser die Markierung beim Loslassen wieder
 * auf und setzt den Cursor -- dieses eine Loslassen wird darum abgefangen.
 * Über die Tastatur (Tab) kommt man ohnehin markiert hinein.
 */
export function inhaltMarkieren() {
  let geklickt = null;
  document.addEventListener('mousedown', (e) => {
    geklickt = einzeilig(e.target) && e.target !== document.activeElement ? e.target : null;
  }, true);
  document.addEventListener('focusin', (e) => {
    if (einzeilig(e.target)) e.target.select();
  });
  document.addEventListener('mouseup', (e) => {
    if (geklickt && e.target === geklickt) e.preventDefault();
    geklickt = null;
  }, true);
}

/** Ein Feld, in das man eine Zeile tippt: Text, Zahl oder Suche. */
function einzeilig(knoten) {
  return knoten instanceof HTMLInputElement && ['text', 'number', 'search'].includes(knoten.type);
}

/**
 * Eine Liste zum Wählen. Werte mit `gruppe` stehen unter deren Namen, je
 * eine Gruppe für die, die aufeinander folgen -- etwa die Materialien einer
 * Fläche nach ihrer Art; die ohne Gruppe davor oder danach.
 */
export function auswahl({ werte, gewaehlt, beiAenderung, titel }) {
  const option = ({ wert, beschriftung }) =>
    el('option', { value: wert, text: beschriftung, selected: wert === gewaehlt });
  const kinder = [];
  for (const w of werte) {
    const letzte = kinder.at(-1);
    if (!w.gruppe) kinder.push(option(w));
    else if (letzte?.tagName === 'OPTGROUP' && letzte.label === w.gruppe) letzte.append(option(w));
    else kinder.push(el('optgroup', { label: w.gruppe }, [option(w)]));
  }
  return el('select', { title: titel, on: { change: (e) => beiAenderung(e.target.value) } }, kinder);
}

/** Kurze Rückmeldung am unteren Bildschirmrand. */
export function melden(text, istFehler = false) {
  const melder = document.getElementById('melder');
  const zettel = el('div', { text, class: istFehler ? 'ist-fehler' : '' });
  melder.append(zettel);
  setTimeout(() => zettel.remove(), istFehler ? 6000 : 2800);
}

export function leerzustand(...zeilen) {
  return el('div.leer', {}, zeilen.map((z) => el('p', { text: z })));
}
