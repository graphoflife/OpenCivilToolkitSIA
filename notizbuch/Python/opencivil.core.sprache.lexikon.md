---
erzeugt: 5a39f1b23424
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/sprache/lexikon.py
> die Fachbegriffe, damit jeder Satz
> Paket [[opencivil.core.sprache]] · [Quelltext](../../opencivil/core/sprache/lexikon.py)

dasselbe Wort nimmt.


## VERANTWORTUNG

Ein Begriff heisst nach seiner deutschen Einzahl («Beton») und hat in jeder
Sprache sein Wort: Einzahl, Mehrzahl, Geschlecht, Quelle
([[opencivil.core.sprache.formen#Wort|Wort]], im Modul der Sprache unter
`WOERTER`). Ändert man es dort, folgen alle Sätze: wird «l’armature» zu
«le ferraillage», steht überall «du ferraillage» statt «de l’armature».

Zwei Wege führen einen Begriff in einen Satz:

- **In der Übersetzung** steht er in eckigen Klammern, mit seiner Form
  ([[opencivil.core.sprache.formen]]): «Il manque [Bewehrung:du].»
  Aufgelöst wird beim Laden der Sprache ([[opencivil.core.sprache.lexikon#aufgeloest|aufgeloest]]). Ohne
  Doppelpunkt bleibt eine eckige Klammer, was sie ist: «[kN]»,
  `\sqrt[3]{x}`.
- **Eingesetzt**, wo erst die Rechnung weiss, welcher Begriff es ist: als
  [[opencivil.core.sprache.lexikon#Begriff|Begriff]] unter den Werten eines Satzes. ``T("{art:einen}",
  art=Begriff("Beton"))`` gibt «einen Beton», mit der Übersetzung
  `{art:un}` «un béton». Hinter dem Doppelpunkt steht eine Form oder je
  Geschlecht ein Wort: `{art:m=Neuer|f=Neue|n=Neues}`, mit `m'` vor
  einem Vokal (`{art:m=Nouveau|m'=Nouvel|f=Nouvelle}`). Mehrere Begriffe
  mit ihrem Artikel setzt [[opencivil.core.sprache.lexikon#Begriffe|Begriffe]] ein: «kein Beton, Betonstahl oder
  Holz».


## FEHLT ETWAS

Fehlt einer Sprache das Wort, steht es deutsch da, ohne Artikel; eine Wahl
nach Geschlecht nimmt dann das männliche. Fehlt die Übersetzung des Satzes,
bleibt ein Begriff in einer deutschen Form deutsch wie der Satz um ihn:
«… einen Beton …». Einzahl und Mehrzahl ohne Artikel kennt jede Sprache –
sie kommen auch dann in der Sprache des Ausgangs.

## Inhalt

### woerter

```python
def woerter(sprache: str) -> Dict[str, Wort]
```

Die Wörter einer Sprache, je Begriff.

### _Geformt

```python
class _Geformt(T)
```

Was eine Vorlage in eine Form setzt: ein Begriff oder mehrere. Als
`str` deutsch, ohne Artikel.

#### _Geformt.auf

```python
def auf(self, sprache: str) -> str
```

#### _Geformt.form

```python
def form(self, form: str, sprache: str) -> str
```

In `sprache` und der Form `form`: «einen Beton», «de l’armature».
Gross geschrieben beginnt sie gross: `Du` – «Du béton».

#### _Geformt.gesetzt

```python
def gesetzt(self, umwandlung: Optional[str], angabe: str, sprache: str, grammatik: str) -> str
```

### Begriff

```python
class Begriff(_Geformt)
```

Ein Begriff aus dem Lexikon, eingesetzt in einen Satz: als `str` seine
deutsche Einzahl, am Ausgang sein Wort in der Sprache, in der Form, die
die Vorlage verlangt.

- `schluessel: str`

#### Begriff.zerlegt

```python
def zerlegt(self, form: str, sprache: str) -> Tuple[str, str]
```

Artikel und Wort in `sprache` und der Form `form`; fehlt der
Sprache das Wort, das deutsche ohne Artikel.

#### Begriff._nach_geschlecht

```python
def _nach_geschlecht(self, angabe: str, sprache: str) -> str
```

`m=Neuer|f=Neue|n=Neues`: das Wort für das Geschlecht des Begriffs.

### Begriffe

```python
class Begriffe(_Geformt)
```

Begriffe einer Aufzählung, mit ihrem Artikel: `{arten:kein}` gibt «kein
Beton, Betonstahl oder Holz» – einen für alle, wo jeder denselben nimmt
und die Sprache ihn teilt
([[opencivil.core.sprache.formen#Konstanten|GETEILTER_ARTIKEL]]), sonst je
seinen: «kein Beton oder keine Flüssigkeit», «aucun béton ou aucun bois».

- `begriffe: Tuple[Begriff, ...]`
- `wort: str`

### aufgeloest

```python
def aufgeloest(vorlage: str, sprache: str) -> str
```

Die Vorlage einer Übersetzung mit ihren Begriffen: «Il manque
[Bewehrung:du].» – «Il manque de l’armature.» Ein Begriff, den es nicht
gibt, eine Form, die die Sprache nicht kennt, und ein Wort, das ihr
fehlt, brechen ab: die Übersetzung nennt den Begriff selbst, sein Wort
gehört in ihre Sprache.


## Konstanten

- `_VERWEIS = re.compile('\\[([^\\[\\]{}:]+):([^\\[\\]{}:]+)\\]')` – Ein Begriff in einer Übersetzung: `[Bewehrung:du]`.

## Braucht

- [[opencivil.core.sprache.formen]]
- [[opencivil.core.sprache.text]]

## Gebraucht von

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.text]]
