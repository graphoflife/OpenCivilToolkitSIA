/**
 * kopierleiste.js -- die Knöpfe Word, TeX und MD an einer Formel oder Tabelle.
 *
 * Stehen an jedem Block, der LaTeX hergibt: in der Herleitung und im
 * Notizbuch. Einmal geschrieben, damit sie überall dieselben sind.
 */

import { el, melden } from './dom.js';
import {
  kopiereFormelnFuerWord, kopiereFuerWord, kopiereTabelleFuerWord, kopiereText,
} from './mathe.js';
import { t } from './sprache.js';

export function werkzeugKnopf(text, titel, tun) {
  return el('button.knopf.knopf-zart', {
    text, title: titel,
    on: {
      click: async (e) => { e.stopPropagation(); await tun(); },
    },
  });
}

/**
 * Die drei Kopierknöpfe.
 *
 * @param block  `{latex, markdown}`, bei einer Tabelle dazu `{kopf, zeilen}`:
 *   Word bekommt dann eine echte Tabelle statt einer Formel. Das Markdown
 *   kommt fertig aus dem Kern -- der Block, wie er im Markdown-Bericht steht.
 */
export function werkzeugleiste(block) {
  const tabelle = block.kopf !== undefined;
  const titel = tabelle ? t('Als Tabelle für Word kopieren') : t('Als Formel für Word kopieren');
  const kopiert = tabelle ? t('Tabelle kopiert → in Word Strg+V.')
    : t('Formel kopiert → in Word Strg+V.');
  return el('div.gleichung-werkzeug', {}, [
    werkzeugKnopf('Word', titel, async () => {
      await (tabelle
        ? kopiereTabelleFuerWord(block.kopf, block.zeilen)
        : kopiereFuerWord(block.latex));
      melden(kopiert);
    }),
    werkzeugKnopf('TeX', t('LaTeX-Quelltext kopieren'), async () => {
      await kopiereText(block.latex);
      melden(t('LaTeX kopiert.'));
    }),
    block.markdown
      ? werkzeugKnopf('MD', t('Als Markdown kopieren'), async () => {
        await kopiereText(block.markdown);
        melden(t('Markdown kopiert.'));
      })
      : null,
  ]);
}

/**
 * Dieselben drei Knöpfe für mehrere Formeln auf einmal -- die Kurzform
 * eines Nachweises. Word bekommt jede als eigene Gleichung, mit Titel und
 * Normstelle davor; TeX jede in `\[ … \]`.
 *
 * @param bloecke  Gleichungen `{titel, referenz, latex, markdown}`
 */
export function formelnLeiste(bloecke) {
  const titel = (b) => [b.titel, b.referenz ? `(${b.referenz})` : ''].filter(Boolean).join(' ');
  return el('div.formeln-werkzeug', {}, [
    werkzeugKnopf('Word', t('Alle Formeln für Word kopieren'), async () => {
      await kopiereFormelnFuerWord(bloecke.map((b) => ({ titel: titel(b), latex: b.latex })));
      melden(t('Formeln kopiert → in Word Strg+V.'));
    }),
    werkzeugKnopf('TeX', t('Alle Formeln als LaTeX kopieren'), async () => {
      await kopiereText(bloecke.map((b) => `\\[\n${b.latex}\n\\]`).join('\n\n'));
      melden(t('LaTeX kopiert.'));
    }),
    werkzeugKnopf('MD', t('Alle Formeln als Markdown kopieren'), async () => {
      await kopiereText(bloecke.map((b) => b.markdown).join('\n\n'));
      melden(t('Markdown kopiert.'));
    }),
  ]);
}
