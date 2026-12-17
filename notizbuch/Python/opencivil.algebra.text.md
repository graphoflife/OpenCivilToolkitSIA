---
erzeugt: 2fe6f92ff0c6
art: modul
tags: [modul]
---
> [!abstract] opencivil/algebra/text.py
> eine genaue Zahl als Text, und zurueck.
> Paket [[opencivil.algebra]] · [Quelltext](../../opencivil/algebra/text.py)

## VERANTWORTUNG

Was jemand als genaue Zahl eintippt – «2», «0.25», «1/3», «1/3 + 1/4»,
«−1/2» –, als Bruch ([[opencivil.algebra.text#bruch|bruch]]), und ein Bruch als Text
([[opencivil.algebra.text#bruchtext|bruchtext]]). Das Balkensystem analytisch speichert seine Zahlen so:
ein Drittel bleibt ein Drittel, in der Datei wie in der Rechnung, und wird
nicht zu 0.333… gerundet.


## WAS GELESEN WIRD

Eine Summe von Gliedern, jedes mit oder ohne Vorzeichen («+», «-» oder
«−»), jedes eine Zahl oder ein Bruch zweier Zahlen. Eine Zahl hat Ziffern,
vielleicht einen Dezimalpunkt – «.» oder «,» – und einen Exponenten
(«1e-3»). Leerzeichen zaehlen nicht. Wo es erlaubt ist, heisst «∞»
unendlich; heraus kommt dann `None`. Mehr nicht: kein Produkt, keine
Klammer – wer «2·1/3» meint, schreibt «2/3».

Was sich nicht lesen laesst, wirft [[opencivil.algebra.text#Unlesbar|Unlesbar]], mit einem Satz, der
sagt, was ginge. Umgedeutet wird nichts: «0.3333» ist 3333/10000, nicht 1/3.

## Inhalt

### Unlesbar

```python
class Unlesbar(ValueError)
```

Ein Text, der keine genaue Zahl ist – `grund` sagt, was ginge, klein beginnend.

### bruch

```python
def bruch(text: str, *, unendlich: bool=False) -> Optional[Fraction]
```

Der Bruch, den `text` meint – `None` fuer «∞», wenn `unendlich`
es erlaubt. Siehe Dateikopf.

### bruchtext

```python
def bruchtext(wert: Optional[Fraction]) -> str
```

Ein Bruch als Text, den [[opencivil.algebra.text#bruch|bruch]] wieder liest: «2», «-1/3», «∞» fuer
`None`. Fuer Zahlen, die der Kern selbst ausrechnet – die Stelle einer
Last nach dem Teilen eines Stabs; was jemand eintippt, bleibt, wie er es
schrieb.


## Konstanten

- `UNENDLICH = '∞'` – Wie unendlich geschrieben wird.
- `_ZAHL = '(?:\\d+(?:[.,]\\d*)?|[.,]\\d+)(?:[eE][+-]?\\d+)?'` – Eine Zahl: Ziffern, vielleicht mit Dezimalpunkt, vielleicht mit Exponent.
- `_GLIED = re.compile(f'([+-]?)({_ZAHL})(?:/({_ZAHL}))?')` – Ein Glied: Vorzeichen, Zahl, vielleicht ein Bruchstrich und eine zweite Zahl.

## Braucht

- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.projekt.aufbau.balkensystem_analytisch]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.projekt.lesen]]
