---
erzeugt: dc1d2c5f3aa3
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/seitensprache.py
> die Sätze der Seite in jeder Sprache.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/seitensprache.py)

## VERANTWORTUNG

Die Seite übersetzt mit `t('…')` (`web/js/sprache.js`). Welche Sätze sie
so nennt, liest dieses Modul aus ihren Modulen ([[opencivil.web.seitensprache#saetze|saetze]]). Übersetzt
sind sie im Kern, in den Tafeln je Sprache ([[opencivil.core.sprache]]),
neben den Sätzen der Rechnung: eine Übersetzung steht an einer Stelle, und
dieselbe Prüfung nimmt sie an oder weist sie ab
([[opencivil.core.sprache.text#maengel|maengel]]). Daraus schreibt die Brücke
([[opencivil.web.bruecke]]) je Sprache ausser Deutsch die Tafel der Seite,
`web/sprachen/<sprache>.json` ([[opencivil.web.seitensprache#tafel|tafel]]), und in `sprache.js` die
Liste der Sprachen ([[opencivil.web.seitensprache#block|block]]) – die Seite kennt sie so, ohne den Kern
zu fragen, und ohne eine zweite Liste von Hand.


## WAS DIE SEITE EINSETZT

Nur `{name}` und `{n:Last|Lasten}`; Zahlen setzt sie vorher selbst. Die
Fälle in `tests/test_seitensprache.py` laufen im Kern und in der Seite.


## DER ZUSAMMENHANG

Ein dritter Wert von `t`, `t('Feld', {}, 'maske')`, ist ein fester
Text; der Satz heisst dann «Feld\|maske» ([[opencivil.core.sprache.text#schluessel|schluessel]]).


## DIE SEITE SELBST

Was `web/index.html` fest enthält, übersetzt `sprache.js` beim Start:
ein Element mit `data-t="text title aria-label"` bekommt seinen Text
und die genannten Attribute in der Sprache der Seite. Im HTML steht der
deutsche Satz; ihn liest [[opencivil.web.seitensprache#saetze_der_seite|saetze_der_seite]].

DER ERSTE WERT VON t:
Ist ein fester Text: ein Literal in einfachen oder doppelten Anführungen
oder ohne `${…}` in Backticks, auch mehrere mit `+` verbunden, wie ein
langer Satz über zwei Zeilen. Steht etwas anderes da, bricht das Lesen ab:
der Satz fehlte sonst still in jeder Tafel.

## Inhalt

### flucht

```python
def flucht(text: str, i: int) -> Tuple[str, int]
```

Das Zeichen, für das die Flucht ab `text[i]` (dem Rückstrich) steht,
und die Stelle dahinter – ValueError, wo der Leser sie nicht kennt.

### _literal

```python
def _literal(text: str, i: int) -> Tuple[str, int]
```

Das Literal ab `text[i]` und die Stelle dahinter – ValueError, wo keines steht.

### _erster_wert

```python
def _erster_wert(text: str, i: int) -> Tuple[str, int]
```

Der erste Wert eines Aufrufs ab `text[i]`: Literale, mit `+`
verbunden – und die Stelle dahinter.

### _bis

```python
def _bis(text: str, i: int, komma: bool) -> int
```

Die Stelle hinter einem Ausdruck ab `text[i]`: die erste schliessende
Klammer auf seiner Ebene, mit `komma` auch das erste Komma dort. Was in
Anführungen steht, zählt nicht.

### _hinter_literal

```python
def _hinter_literal(text: str, i: int) -> int
```

Die Stelle hinter dem Literal ab `text[i]`, auch einem mit `${…}`.

### _zusammenhang

```python
def _zusammenhang(text: str, i: int) -> Tuple[str, int]
```

Der Zusammenhang hinter dem ersten Wert ab `text[i]`, dem Komma
danach – `t('Feld', {}, 'maske')` – und die Stelle hinter ihm; leer
ohne einen.

### saetze_in

```python
def saetze_in(text: str, wo: str='') -> Iterator[str]
```

Jeder Satz, den `text` mit `t('…')` nennt – ValueError mit Ort, wo keiner fest ist.

### stellen_in

```python
def stellen_in(text: str, wo: str='') -> Iterator[Tuple[str, int, int]]
```

Wie [[opencivil.web.seitensprache#saetze_in|saetze_in]], je Satz mit der Stelle seines ersten Literals und
der hinter seinem letzten – für die Sperrklinke der Sprachen, die zählt,
was ausserhalb von `t` steht (`werkzeug/sprachquellen.py`).

### Markiert

```python
class Markiert(HTMLParser)
```

Was ein HTML mit `data-t` zum Übersetzen markiert: je Satz seine Zeile
([[opencivil.web.seitensprache#saetze|saetze]]) – der Text eines Elements, wo `data-t` «text» nennt,
und jedes Attribut, das es nennt. Ein Element mit Text darin darf keine
Kinder haben: `sprache.js` ersetzt seinen ganzen Text.

#### Markiert.handle_starttag

```python
def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None
```

#### Markiert.handle_data

```python
def handle_data(self, data: str) -> None
```

#### Markiert.handle_endtag

```python
def handle_endtag(self, tag: str) -> None
```

### saetze_der_seite

```python
def saetze_der_seite(text: str) -> List[Tuple[int, str]]
```

Je Satz, den `web/index.html` mit `data-t` markiert, seine Zeile und er selbst.

### saetze

```python
def saetze() -> List[str]
```

Die Sätze der Seite, die `t` oder `data-t` nennt, jeder einmal, sortiert.

### tafel

```python
def tafel(sprache: str) -> Dict[str, object]
```

Die Tafel der Seite in `sprache`: die Regel ihrer Einzahl und je Satz
der Seite seine Übersetzung, wo sie die Prüfung des Kerns besteht.

### dateien

```python
def dateien() -> List[Path]
```

Je Sprache ausser Deutsch die Datei ihrer Tafel – Deutsch braucht keine.

### tafeln

```python
def tafeln() -> Dict[Path, str]
```

Je Sprache ausser Deutsch ihre Datei und deren Inhalt.

### block

```python
def block() -> str
```

Was in `sprache.js` zwischen [[opencivil.web.seitensprache#Konstanten|ANFANG]] und [[opencivil.web.seitensprache#Konstanten|ENDE]] steht.


## Konstanten

- `WURZEL = Path(__file__).resolve().parents[2]`
- `JS = WURZEL / 'web' / 'js'`
- `ORDNER = WURZEL / 'web' / 'sprachen'`
- `SPRACHMODUL = JS / 'sprache.js'`
- `SEITE = WURZEL / 'web' / 'index.html'`
- `ANFANG = '// Sprachen: geschrieben von «python3 -m opencivil.web.bruecke», nic…`
- `ENDE = '// Ende der Sprachen'`
- `_AUFRUF = re.compile('(?<![\\w.$])t\\(')` – Ein Aufruf von `t` – nicht `x.t(`, nicht `set(`.
- `_FLUCHT = {'n': '\n', 't': '\t', "'": "'", '"': '"', '`': '`', '\\': '\\'}` – Was in einem Literal hinter einem Rückstrich steht.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.text]]

## Gebraucht von

- [[opencivil.web.bruecke]]
