---
erzeugt: b6abe61be6d5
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
Zwischenspeicher kennt eine Sprache. Die Werte liest der Satz, wo er
entsteht, wie der f-String: `{p.name}` bleibt der Name von damals, in
jeder Sprache, auch wenn die Platte später anders heisst.

Was einen Satz zu gewöhnlichem Text macht, verliert die Vorlage: f-String,
`+`, `join`, `.lower()`. Das ist Absicht. Der Rückfall ist der deutsche
Satz, nie ein Fehler, und die Prüfsprache ([[opencivil.core.sprache.text#Konstanten|PRUEFSPRACHE]]) findet ihn.
Ein Schlüssel wie `f"bericht.{titel.lower()}"` bleibt so von selbst
deutsch.


## SÄTZE

Was am Ausgang übersetzt wird, ist ein [[opencivil.core.sprache.text#Satz|Satz]]: ein `T`, eine
Aufzählung ([[opencivil.core.sprache.text#aufgezaehlt|aufgezaehlt]]), Teile mit einem Trenner dazwischen
([[opencivil.core.sprache.text#verbunden|verbunden]]), ein Satz mit grossem Anfang ([[opencivil.core.sprache.text#satzanfang|satzanfang]]) oder
ohne Punkt am Ende ([[opencivil.core.sprache.text#ohne_punkt|ohne_punkt]]), ein Begriff aus dem Lexikon. Eine
Vorlage hat nur `T`. Wer Sätze zu einem verbindet, nimmt eines davon –
`join`, `+` und ein f-String gäben deutschen Text. Stehen unter den
Werten eines Satzes Teile, die kein Text sind – Formeln in einer Zeile –,
zerlegt [[opencivil.core.sprache.text#Gemischt|Gemischt]] ihn erst am Ausgang, an den Stellen der Sprache.


## VORLAGE

Wie `str.format`, nur mit Namen. Hinter dem Doppelpunkt gilt, was ein
f-String kennt (`{d:.2f}`, `{n:>3}`, [[opencivil.core.sprache.text#ist_formatangabe|ist_formatangabe]]), dazu
`{n:Lage|Lagen}`: die Einzahl oder die Mehrzahl, nach der Regel der
Sprache ([[opencivil.core.sprache.text#Konstanten|EINZAHL]]) – Französisch nimmt auch für 0 die Einzahl. Eine
Vorlage, die nicht aufgeht, bricht schon ab, wo der Satz entsteht, nicht
erst am Ausgang.


## ÜBERSETZUNG

Je Sprache ein Paket neben diesem (`en/`, `fr/`, `it/`), darin
`SAETZE` ([[opencivil.core.sprache.teile]]): zur deutschen Vorlage die
übersetzte, mit denselben Platzhaltern und ihren Fachbegriffen aus dem
Lexikon ([[opencivil.core.sprache.lexikon]]).
Geladen wird es erst, wenn ein Satz in diese Sprache soll. Fehlt eine
Vorlage, kommt der Satz deutsch an, seine Werte übersetzt. Was zur Sprache
der Vorlage gehört, bleibt dann deutsch: die Einzahl nach deutscher Regel,
ein Begriff in einer deutschen Form («einen Beton»).


## ZUSAMMENHANG

Ein Wort, das an zwei Stellen Verschiedenes heisst – «Feld» einer Maske,
«Feld» eines Balkens –, bekommt an einer davon einen Zusammenhang:
`T("Feld", zusammenhang="maske")`, in der Seite ``t('Feld', {},
'maske')``. Auf Deutsch ist es derselbe Satz; übersetzt steht er unter dem
Schlüssel «Feld\|maske» ([[opencivil.core.sprache.text#schluessel|schluessel]]), und ohne Übersetzung dort
gilt die von «Feld». Ein Zusammenhang ist ein Name aus Kleinbuchstaben.

Eine Übersetzung, die nicht zu ihrer Vorlage passt – andere Platzhalter,
eine Form, die ihre Sprache nicht kennt, eine offene Klammer –, lädt
nicht, und ihr Satz kommt wie ohne sie; was nicht passt, nennt
[[opencivil.core.sprache.text#maengel|maengel]], ein Test wacht darüber. Geht eine Übersetzung erst mit den
Werten eines Satzes nicht auf, etwa `{h:d}` mit einer Kommazahl, kommt er
ebenso. Eine Übersetzung kostet so nie eine Antwort.

## Inhalt

### _Gelesen

```python
class _Gelesen(string.Formatter)
```

Setzt eine Angabe mit Feldern darin (`{d:.{stellen}f}`) aus den gelesenen Werten.

#### _Gelesen.get_field

```python
def get_field(self, field_name: str, args: Sequence[Any], kwargs: Mapping[str, Any]) -> Tuple[Any, str]
```

### ist_formatangabe

```python
def ist_formatangabe(angabe: str) -> bool
```

Ob `angabe` hinter dem Doppelpunkt eine ist, wie `format` sie kennt:
`.2f`, `>8`, auch `|^10` mit «\|» als Füllzeichen. Was keine ist,
sagt die Mehrzahl (`Lage|Lagen`), eine Form eines Begriffs (`einen`)
oder eine Wahl nach seinem Geschlecht (`m=Neuer|f=Neue`).

### _zerlegt

```python
@lru_cache(maxsize=_GEMERKT)
def _zerlegt(vorlage: str) -> Tuple[Stueck, ...]
```

Die Stücke einer Vorlage, einmal je Vorlage.

### _felder

```python
@lru_cache(maxsize=_GEMERKT)
def _felder(vorlage: str) -> Tuple[str, ...]
```

Die Felder einer Vorlage, je einmal – auch die in einer Angabe
(`{d:.{stellen}f}`). Ein Feld ohne Namen (`{}`, `{0}`) bricht ab:
ein Satz bekommt seine Werte beim Namen.

### _schlicht

```python
@lru_cache(maxsize=_GEMERKT)
def _schlicht(vorlage: str) -> bool
```

Ob `str.format_map` die Vorlage allein setzt: jedes Feld ein Name, jede
Angabe ohne «\|», ohne Feld darin und ohne feste Stellen
([[opencivil.core.sprache.text#Konstanten|_STELLEN]]).

### _gelesen

```python
def _gelesen(vorlage: str, werte: Mapping[str, Any]) -> Dict[str, Any]
```

Je Feld der Vorlage sein Wert, gelesen wie ein f-String ihn liest: `p.name`, `h[1]`.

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

### _angabe_falsch

```python
def _angabe_falsch(angabe: str, sprache: str) -> str
```

Was an der Angabe `angabe` einer Übersetzung in `sprache` nicht
stimmt – leer, wenn `format` sie kennt, sie die Mehrzahl ist, eine
Form der Sprache oder eine Wahl nach ihren Geschlechtern.

### _geprueft

```python
def _geprueft(deutsch: str, vorlage: str, sprache: str) -> Tuple[str, str]
```

Die Übersetzung `vorlage` der deutschen Vorlage `deutsch`, ihre
Begriffe aufgelöst – und was an ihr nicht stimmt, leer, wenn sie
passt: dieselben Felder wie die deutsche, jede Angabe eine ihrer Sprache.

### _saetze

```python
@lru_cache(maxsize=None)
def _saetze(sprache: str) -> Dict[str, str]
```

Die übersetzten Vorlagen einer Sprache, ihre Begriffe aufgelöst – einmal
je Sprache. Was nicht passt ([[opencivil.core.sprache.text#maengel|maengel]]), fehlt hier: sein Satz
kommt wie ohne Übersetzung.

### uebersetzungen

```python
def uebersetzungen(sprache: str) -> Mapping[str, str]
```

Je deutsche Vorlage ihre Übersetzung in `sprache`, die die Prüfung
besteht – für die Tafeln der Seite ([[opencivil.web.seitensprache]]).
Deutsch hat keine: es ist die Vorlage.

### maengel

```python
def maengel(sprache: str) -> List[str]
```

Was an den Übersetzungen einer Sprache nicht passt, je ein Satz.

### schluessel

```python
def schluessel(vorlage: str, zusammenhang: str='') -> str
```

Unter welchem Schlüssel die Übersetzung von `vorlage` in ihrem
Zusammenhang steht: «Feld\|maske», ohne einen die Vorlage selbst.

### _vorlage_in

```python
def _vorlage_in(vorlage: str, sprache: str, zusammenhang: str='') -> Tuple[str, str]
```

Die Vorlage in `sprache` und die Sprache, in der sie steht: ihre
Übersetzung in ihrem Zusammenhang, sonst ihre gewöhnliche, sonst die
deutsche Vorlage. Die Prüfsprache steht für sich.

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

### _wahlwort

```python
def _wahlwort(wert: Any) -> bool
```

Ob `wert` die Stellung einer Wahl ist, deren Wert ein Wort ist (kein Kürzel wie GZT).

### _setzen

```python
def _setzen(vorlage: str, werte: Mapping[str, Any], sprache: str, grammatik: str) -> str
```

Die Vorlage mit den Werten ihrer Felder ([[opencivil.core.sprache.text#_gelesen|_gelesen]]), in
`sprache`. `grammatik` ist die Sprache, in der die Vorlage steht
([[opencivil.core.sprache.text#_vorlage_in|_vorlage_in]]): nach ihr richten sich die Einzahl und die Formen
eines Begriffs.

### Satz

```python
class Satz(str)
```

Was am Ausgang übersetzt wird ([[opencivil.core.sprache.text#Satz.auf|auf]]): als `str` deutsch, in jeder
anderen Sprache, was [[opencivil.core.sprache.text#Satz.auf|auf]] sagt. Er ändert sich nie; eine Kopie ist
er selbst, gespeichert wird er als deutscher Text.

#### Satz.auf

```python
def auf(self, sprache: str) -> str
```

Der Satz in `sprache`, als gewöhnlicher Text – auf Deutsch er selbst.

#### Satz.gesetzt

```python
def gesetzt(self, umwandlung: Optional[str], angabe: str, sprache: str, grammatik: str) -> str
```

Wie der Satz in einem anderen steht: `{satz!r:>20}`, in `sprache`.
Was `grammatik` sagt, die Sprache des anderen, braucht nur ein
Begriff ([[opencivil.core.sprache.lexikon#Begriff|Begriff]]).

### T

```python
class T(Satz)
```

Ein Satz aus einer Vorlage: als `str` deutsch, dazu die Vorlage, ihr
Zusammenhang (siehe Dateikopf) und je Feld sein Wert, gelesen, wo der
Satz entsteht.

- `vorlage: str`
- `werte: Dict[str, Any]`
- `zusammenhang: str`

### Aufzaehlung

```python
class Aufzaehlung(Satz)
```

«A, B und C» ([[opencivil.core.sprache.text#aufgezaehlt|aufgezaehlt]]): die Teile und das Wort dazwischen, je übersetzt.

- `teile: Tuple[str, ...]`
- `wort: Satz`

### Satzanfang

```python
class Satzanfang(Satz)
```

Ein Satz mit grossem Anfang ([[opencivil.core.sprache.text#satzanfang|satzanfang]]), in jeder Sprache.

- `satz: Satz`

### Beschriftung

```python
class Beschriftung(Satz)
```

Ein Satz, der für sich mit grossem Anfang steht, eingesetzt aber mitten in
einem anderen ([[opencivil.core.sprache.text#beschriftung|beschriftung]]).

- `satz: Satz`

### _im_satz

```python
def _im_satz(wert: Any, text: str, davor: str, sprache: str) -> str
```

`text`, der übersetzte `wert`, mit kleinem Anfang, wo er eine
[[opencivil.core.sprache.text#Beschriftung|Beschriftung]] ist und nicht am Anfang eines Satzes steht – ausser
auf Deutsch und in der Prüfsprache.

### _beginnt_mit_beschriftung

```python
def _beginnt_mit_beschriftung(wert: Any) -> bool
```

Ob `wert` eine [[opencivil.core.sprache.text#Beschriftung|Beschriftung]] ist oder eine Aufzählung, die mit einer beginnt.

### Verbunden

```python
class Verbunden(Satz)
```

Teile mit einem Trenner dazwischen, der in jeder Sprache derselbe ist
([[opencivil.core.sprache.text#verbunden|verbunden]]): die Teile je übersetzt.

- `teile: Tuple[str, ...]`
- `trenner: str`

### verbunden

```python
def verbunden(teile: Sequence[str], trenner: str=' ') -> str
```

`trenner.join(teile)`, das seine Teile behält: ein Satz, wo einer der
Teile einer ist, sonst gewöhnlicher Text. `trenner` ist einer, der in
jeder Sprache gleich ist ([[opencivil.core.sprache.text#Konstanten|TRENNER]]), oder «; » und «: » – sie
gehen über eine Vorlage, Teil um Teil.

### OhnePunkt

```python
class OhnePunkt(Satz)
```

Ein Satz ohne Punkt am Ende ([[opencivil.core.sprache.text#ohne_punkt|ohne_punkt]]), in jeder Sprache.

- `satz: Satz`

### Eingesetzt

```python
class Eingesetzt(Satz)
```

Ein Satz, in dem ein Zeichen durch einen anderen Satz ersetzt ist
([[opencivil.core.sprache.text#eingesetzt|eingesetzt]]) – «#» durch «Schicht 2» –, in jeder Sprache.

- `satz: str`
- `zeichen: str`
- `einsatz: str`

### eingesetzt

```python
def eingesetzt(text: str, zeichen: str, einsatz: str) -> str
```

`text.replace(zeichen, einsatz)`, das einen Satz bleibt, wo `text`
oder `einsatz` einer ist – `str.replace` gäbe gewöhnlichen,
deutschen Text zurück. Ohne `zeichen` im Text: `text` selbst.

### ohne_punkt

```python
def ohne_punkt(text: str) -> str
```

Der Satz ohne Punkt am Ende – ein Satz ([[opencivil.core.sprache.text#Satz|Satz]]) in jeder Sprache.

### Gemischt

```python
class Gemischt(list)
```

Ein Satz, unter dessen Werten Teile stehen, die kein Text sind – die
Formeln einer Zeile unter einem Bild: «Nachweisschnitt im Abstand {a}.»
mit `a` einer Formel. Als Liste die Stücke des deutschen Satzes, Text
und Teile der Reihe nach, je durch `als`; am Ausgang ([[opencivil.core.sprache.text#Gemischt.auf|auf]])
dieselbe Liste in der Sprache, die Teile dort, wo ihre Übersetzung sie
hat. So bleibt die Zeile ein Satz mit einer Vorlage, statt in Stücke zu
zerfallen, deren jedes für sich übersetzt würde.

- `satz: T`
- `teile: List[Any]`
- `als: Callable[[Any], Any]`

#### Gemischt.auf

```python
def auf(self, sprache: str) -> List[Any]
```

Die Stücke in `sprache` – auf Deutsch die Liste selbst.

### aufgezaehlt

```python
def aufgezaehlt(teile: Sequence[str], wort: str='und') -> Satz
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
Ein Satz ([[opencivil.core.sprache.text#Satz|Satz]]) bekommt den grossen Anfang in jeder Sprache.

### beschriftung

```python
def beschriftung(text: str) -> str
```

Ein Satz, der für sich steht und auch mitten in einem anderen: «Zug
unten» als Titel, aber «Vergrösserungsfaktor, Zug unten». Auf Deutsch
bleibt er, wie er ist – ein Nomen bleibt gross –, eingesetzt mitten in
einen Satz beginnt er sonst klein: «Facteur d’amplification, traction en
bas», nicht «…, Traction en bas» ([[opencivil.core.sprache.text#_im_satz|_im_satz]]). Ein Formelzeichen
und eine Abkürzung (GZT, SIA) bleiben.

### _einbuchstabig

```python
def _einbuchstabig(sprache: str) -> FrozenSet[str]
```

Die Wörter aus einem Buchstaben, die keine Formelzeichen sind: «a», «à»,
«è» (`EINBUCHSTABIG` im Modul der Sprache).

### ist_zeichen

```python
def ist_zeichen(wort: str) -> bool
```

Ob `wort` ein Formelzeichen ist, kein Wort: ein einzelner Buchstabe
(h, b), eines mit Index (f_ck, α_min) oder eines mit einem griechischen
Buchstaben (γ, Δt).

### Uebersetzbar

```python
class Uebersetzbar
```

Ein Ding ausser einem Satz, das am Ausgang ([[opencivil.core.sprache.text#Uebersetzbar.auf|auf]]) in die Sprache
kommt: etwa eine Zelle mit Mathematik, in der ein Wort steht
([[opencivil.core.latex#Mathe|Mathe]]). [[opencivil.core.sprache.text#Uebersetzbar.auf|auf]] gibt es in
`sprache` zurück – ein neues, oder sich selbst, wo nichts zu
übersetzen ist.

#### Uebersetzbar.auf

```python
def auf(self, sprache: str) -> Any
```

### auf

```python
def auf(daten: Any, sprache: str) -> Any
```

`daten`, wie sie den Kern verlassen: jeder Satz ([[opencivil.core.sprache.text#Satz|Satz]]) darin
als gewöhnlicher Text in `sprache`. Die Schlüssel eines dict bleiben,
wie sie sind – sie sind Namen, keine Sätze. Eine Liste, ein Tupel, ein
dict mit einem Satz darin kommt neu, von derselben Art (ein Tupel als
gewöhnliches Tupel); eines ohne kommt selbst zurück, so auch eine lange
Reihe von Zahlen. `daten` selbst ändert sich nie. Auf Deutsch kommt
`daten` selbst zurück: dort ist jeder Satz schon, was er heisst.

### _neu

```python
def _neu(werte: Any, sprache: str) -> Optional[List[Any]]
```

Die Werte, übersetzt – `None`, wo keiner sich ändert.

### meldung_von

```python
def meldung_von(fehler: BaseException) -> str
```

Was eine Ausnahme sagt: ihr Satz, wo er ein [[opencivil.core.sprache.text#Satz|Satz]] ist und ihr
Text ganz – so kommt er am Ausgang übersetzt an –, sonst ihr Text.


## Konstanten

- `SPRACHEN = {'de': 'Deutsch', 'en': 'English', 'fr': 'Français', 'it': 'Italiano'}` – Die Sprachen des Werkzeugs, je in ihren eigenen Worten – so stehen sie am Schalter und, in dieser Reihenfolge, als Abschnitte von «Was ist neu» ([[opencivil.fassung]]).
- `PRUEFSPRACHE = 'xx'` – Die Sprache, in der jedes Stück einer Vorlage in ‹…› steht. Was dann ausserhalb von ‹…› noch deutsch ist, ging durch keine Vorlage. Für die Sprachprobe; die Seite bietet sie nicht an.
- `EINZAHL = {'eins': _nur_eins, 'unter_zwei': _unter_zwei}` – Wann ein Wort in der Einzahl steht, je Regel (`EINZAHL` im Modul der Sprache): «eins» nur bei 1 – Deutsch, Englisch, Italienisch –, «unter_zwei» auch bei 0 und 1.5 – Französisch.
- `_FORMATIERER = string.Formatter()`
- `_GELESEN = _Gelesen()`
- `_FORMATANGABE = re.compile('(?:.?[<>=^])?[-+ ]?z?#?0?\\d*[_,]?(?:\\.\\d+[_,]?)?[bcdeE…` – Was hinter dem Doppelpunkt eines f-Strings stehen kann, jedes Stück nach Wahl: die Ausrichtung mit ihrem Füllzeichen, das Vorzeichen, z, #, 0, die Breite, ihre Gruppierung, die Stellen mit ihrer und die Art.
- `_STELLEN = re.compile('\\.(\\d+)f')` – Eine feste Stellenzahl, `.2f`: sie rundet wie jede Zahl, die dasteht ([[opencivil.core.einheiten#fest|fest]]).
- `Stueck = Tuple[str, Optional[str], Optional[str], str]` – Ein Stück einer Vorlage: der Text davor, das Feld, seine Umwandlung (`!r`) und seine Angabe (`.2f`); im letzten Stück kein Feld.
- `_GEMERKT = 1 << 15`
- `_NAME = re.compile('[^.\\[]*')` – Der Name, mit dem ein Feld beginnt: `p` in `{p.name}`, `h` in `{h[1]}`.
- `ZUSAMMENHANG = '|'` – Was im Schlüssel einer Übersetzung die Vorlage von ihrem Zusammenhang trennt.
- `_ZUSAMMENHANG_NAME = re.compile('[a-z_]+')`
- `TRENNER = frozenset({' ', ', ', '\n', '\n\n', ' – ', ' · ', ' + '})` – Was zwischen Teilen in jeder Sprache gleich steht.
- `_TRENNVORLAGEN = {'; ': lambda a, b: T('{a}; {b}', a=a, b=b), ': ': lambda a, b: T('{a…` – Was nicht in jeder Sprache gleich steht – im Französischen mit Leerzeichen davor –, als Vorlage für zwei Teile.
- `_MARKE = re.compile('\ue000(\\d+)\ue001')` – Wo in einem gemischten Satz ([[opencivil.core.sprache.text#Gemischt|Gemischt]]) ein Teil steht: Zeichen aus dem privaten Bereich, die in keinem Text und keiner Übersetzung stehen.
- `_WOERTER = {'und': T('und'), 'oder': T('oder')}` – Die Wörter zwischen den letzten zwei Teilen einer Aufzählung.
- `_SCHLICHT = frozenset({str, int, float, bool, type(None)})` – Was nie ein Satz ist und keinen enthält: am Ausgang geht es durch, wie es ist.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache.formen]]
- [[opencivil.core.sprache.lexikon]]

## Gebraucht von

- [[opencivil.core.latex]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.lexikon]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.sprache.teile]]
- [[opencivil.projekt.meldung]]
- [[opencivil.web.seitensprache]]
