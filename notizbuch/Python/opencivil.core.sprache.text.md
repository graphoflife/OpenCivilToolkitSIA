---
erzeugt: b1c3ea7e9e7a
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/sprache/text.py
> ein Satz, der deutsch ist und weiss, wie
> Paket [[opencivil.core.sprache]] · [Quelltext](../../opencivil/core/sprache/text.py)

er in eine andere Sprache kommt.


## VERANTWORTUNG

[[opencivil.core.sprache.text#T|T]] ist ein `str`. Sein Wert ist der deutsche Satz, Zeichen für
Zeichen wie aus einem f-String; dazu merkt er sich seine Vorlage und die
eingesetzten Werte:

```python
T("{name} ist {d:.0f} mm dick.", name=platte.name, d=h)
```

Übersetzt wird erst am Ausgang ([[opencivil.core.sprache.text#auf|auf]]): an die Seite, in den Bericht,
an Claude. Bis dahin sieht jeder Vergleich, jeder Schlüssel und jedes
`json` den deutschen Satz – im Kern ändert sich nichts, und kein
Zwischenspeicher kennt eine Sprache.

Was einen Satz zu gewöhnlichem Text macht, verliert die Vorlage: f-String,
`+`, `join`, `.lower()`. Das ist Absicht. Der Rückfall ist der deutsche
Satz, nie ein Fehler, und die Prüfsprache ([[opencivil.core.sprache.text#Konstanten|PRUEFSPRACHE]]) findet ihn.
Ein Schlüssel wie `f"bericht.{titel.lower()}"` bleibt so von selbst
deutsch.


## VORLAGE

Wie `str.format`, nur mit Namen. Hinter dem Doppelpunkt gilt, was ein
f-String kennt (`{d:.2f}`, `{n:>3}`), dazu `{n:Lage|Lagen}`: die
Einzahl oder die Mehrzahl, nach der Regel der Sprache ([[opencivil.core.sprache.text#Konstanten|EINZAHL]]) –
Französisch nimmt auch für 0 die Einzahl. Eine Vorlage, die nicht aufgeht,
bricht schon ab, wo der Satz entsteht, nicht erst am Ausgang.


## ÜBERSETZUNG

Je Sprache ein Modul neben diesem (`en.py`, `fr.py`, `it.py`), darin
`SAETZE`: zur deutschen Vorlage die übersetzte, mit denselben Platzhaltern
und ihren Fachbegriffen aus dem Lexikon ([[opencivil.core.sprache.lexikon]]).
Geladen wird es erst, wenn ein Satz in diese Sprache soll. Fehlt eine
Vorlage, kommt der Satz deutsch an, seine Werte übersetzt. Was zur Sprache
der Vorlage gehört, bleibt dann deutsch: die Einzahl nach deutscher Regel,
ein Begriff in einer deutschen Form («einen Beton»).

## Inhalt

### _zerlegt

```python
@lru_cache(maxsize=4096)
def _zerlegt(vorlage: str) -> Tuple[Stueck, ...]
```

Die Stücke einer Vorlage, einmal je Vorlage – sie ist ein fester Text im Code.

### _schlicht

```python
@lru_cache(maxsize=4096)
def _schlicht(vorlage: str) -> bool
```

Ob die Vorlage nur Angaben hat, die `str.format` selbst kennt.

### sprachmodul

```python
@lru_cache(maxsize=None)
def sprachmodul(sprache: str) -> ModuleType
```

Das Modul einer Sprache aus [[opencivil.core.sprache.text#Konstanten|SPRACHEN]], erst geladen, wenn ein Satz in sie soll.

### gueltig

```python
def gueltig(sprache: str) -> str
```

`sprache`, wo das Werkzeug sie spricht – eine der [[opencivil.core.sprache.text#Konstanten|SPRACHEN]]
oder die Prüfsprache –, sonst ein `ValueError`. Für jeden Ausgang, der
die Sprache von aussen bekommt.

### _saetze

```python
@lru_cache(maxsize=None)
def _saetze(sprache: str) -> Dict[str, str]
```

Die übersetzten Vorlagen einer Sprache, ihre Begriffe aufgelöst
([[opencivil.core.sprache.lexikon#aufgeloest|aufgeloest]]) – einmal je Sprache.

### _vorlage_in

```python
def _vorlage_in(vorlage: str, sprache: str) -> Tuple[str, str]
```

Die Vorlage in `sprache` und die Sprache, in der sie steht: ihre
Übersetzung, sonst die deutsche Vorlage. Die Prüfsprache steht für sich.

### _zahlform

```python
def _zahlform(n: Any, angabe: str, sprache: str, grammatik: str) -> str
```

`{n:Lage|Lagen}`: die Form, die `n` nach der Regel der Vorlage verlangt.

### _feld

```python
def _feld(wert: Any, umwandlung: Optional[str], angabe: str, sprache: str, grammatik: str) -> str
```

Ein eingesetzter Wert, wie ihn ein f-String setzte – übersetzt, wo er ein Satz ist.

### _setzen

```python
def _setzen(vorlage: str, werte: Dict[str, Any], sprache: str, grammatik: str) -> str
```

Die Vorlage mit ihren Werten, in `sprache`. `grammatik` ist die
Sprache, in der die Vorlage steht ([[opencivil.core.sprache.text#_vorlage_in|_vorlage_in]]): nach ihr richten
sich die Einzahl und die Formen eines Begriffs.

### T

```python
class T(str)
```

Ein Satz: als `str` deutsch, dazu Vorlage und Werte für die anderen
Sprachen ([[opencivil.core.sprache.text#T.auf|auf]]). Er ändert sich nie; eine Kopie ist er selbst.

- `vorlage: str`
- `werte: Dict[str, Any]`

#### T.auf

```python
def auf(self, sprache: str) -> str
```

Der Satz in `sprache`, als gewöhnlicher Text.

#### T.gesetzt

```python
def gesetzt(self, umwandlung: Optional[str], angabe: str, sprache: str, grammatik: str) -> str
```

Wie der Satz in einem anderen steht: `{satz!r:>20}`, in `sprache`.
Was `grammatik` sagt, die Sprache des anderen, braucht nur ein
Begriff ([[opencivil.core.sprache.lexikon#Begriff|Begriff]]).

### Aufzaehlung

```python
class Aufzaehlung(T)
```

«A, B und C» ([[opencivil.core.sprache.text#aufgezaehlt|aufgezaehlt]]): die Teile und das Wort dazwischen, je übersetzt.

- `teile: Tuple[str, ...]`
- `wort: T`

#### Aufzaehlung.auf

```python
def auf(self, sprache: str) -> str
```

### Satzanfang

```python
class Satzanfang(T)
```

Ein Satz mit grossem Anfang ([[opencivil.core.sprache.text#satzanfang|satzanfang]]), in jeder Sprache.

- `satz: T`

#### Satzanfang.auf

```python
def auf(self, sprache: str) -> str
```

### aufgezaehlt

```python
def aufgezaehlt(teile: Sequence[str], wort: str='und') -> T
```

«A», «A und B», «A, B und C» – mit `wort` «oder»: «A, B oder C». In
jeder Sprache mit ihrem Wort; ein Teil, der ein Satz ist, übersetzt.

### satzanfang

```python
def satzanfang(text: str) -> str
```

Der Satzteil mit grossem Anfang: «an der Stufe von …» – «An der Stufe
von …». Ein Formelzeichen am Anfang bleibt, wie es ist ([[opencivil.core.sprache.text#ist_zeichen|ist_zeichen]]):
aus η_a würde sonst Η_a, aus h ein H – ein anderes Zeichen. Bis
2026-12-11 wurde jedes gross, und am Feld stand «Η_a = 0.8 liegt über 0.7».
Ein Satz ([[opencivil.core.sprache.text#T|T]]) bekommt den grossen Anfang in jeder Sprache.

### ist_zeichen

```python
def ist_zeichen(wort: str) -> bool
```

Ob `wort` ein Formelzeichen ist, kein Wort: ein einzelner Buchstabe
(h, b), eines mit Index (f_ck, α_min) oder eines mit einem griechischen
Buchstaben (γ, Δt).

### auf

```python
def auf(daten: Any, sprache: str) -> Any
```

`daten`, wie sie den Kern verlassen: jeder Satz ([[opencivil.core.sprache.text#T|T]]) darin als
gewöhnlicher Text in `sprache`. Die Schlüssel eines dict bleiben, wie
sie sind – sie sind Namen, keine Sätze –, Tupel werden Listen, wie in
`json`; `daten` selbst ändert sich nicht. Auf Deutsch kommt `daten`
selbst zurück: dort ist jeder Satz schon, was er heisst.

### meldung_von

```python
def meldung_von(fehler: BaseException) -> str
```

Was eine Ausnahme sagt: ihr Satz, wo er ein [[opencivil.core.sprache.text#T|T]] ist und ihr Text
ganz – so kommt er am Ausgang übersetzt an –, sonst ihr Text.


## Konstanten

- `SPRACHEN = {'de': 'Deutsch', 'en': 'English', 'fr': 'Français', 'it': 'Italiano'}` – Die Sprachen des Werkzeugs, je in ihren eigenen Worten – so stehen sie am Schalter und, in dieser Reihenfolge, als Abschnitte von «Was ist neu» ([[opencivil.fassung]]).
- `PRUEFSPRACHE = 'xx'` – Die Sprache, in der jedes Stück einer Vorlage in ‹…› steht. Was dann ausserhalb von ‹…› noch deutsch ist, ging durch keine Vorlage. Für die Sprachprobe; die Seite bietet sie nicht an.
- `EINZAHL = {'eins': _nur_eins, 'unter_zwei': _unter_zwei}` – Wann ein Wort in der Einzahl steht, je Regel (`EINZAHL` im Modul der Sprache): «eins» nur bei 1 – Deutsch, Englisch, Italienisch –, «unter_zwei» auch bei 0 und 1.5 – Französisch.
- `_FORMATIERER = string.Formatter()`
- `Stueck = Tuple[str, Optional[str], Optional[str], str]` – Ein Stück einer Vorlage: der Text davor, das Feld, seine Umwandlung (`!r`) und seine Angabe (`.2f`); im letzten Stück kein Feld.
- `_WOERTER = {'und': T('und'), 'oder': T('oder')}` – Die Wörter zwischen den letzten zwei Teilen einer Aufzählung.

## Braucht

- [[opencivil.core.sprache.lexikon]]

## Gebraucht von

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.lexikon]]
