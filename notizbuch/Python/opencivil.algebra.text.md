---
erzeugt: 1f2edcc00c85
art: modul
tags: [modul]
---
> [!abstract] opencivil/algebra/text.py
> eine genaue Zahl als Text, und zurueck.
> Paket [[opencivil.algebra]] · [Quelltext](../../opencivil/algebra/text.py)

## VERANTWORTUNG

Was jemand als genaue Zahl eintippt – «2», «0.25», «1/3», «1/3 + 1/4»,
«−1/2» –, als Bruch ([[opencivil.algebra.text#bruch|bruch]]), ein Bruch als Text
([[opencivil.algebra.text#bruchtext|bruchtext]]) und beides zusammen: wie eine genaue Zahl abgelegt
wird ([[opencivil.algebra.text#gekuerzt|gekuerzt]]). Das Balkensystem analytisch speichert seine
Zahlen so: ein Drittel bleibt ein Drittel, in der Datei wie in der
Rechnung, und wird nicht zu 0.333… gerundet.


## GEKUERZT ABGELEGT

Was getippt ist, steht danach gekuerzt da – «0.25» als «1/4», «1/3 + 1/4»
als «7/12». Dieselbe Zahl, nur einmal geschrieben: umgedeutet wird nichts,
und wer «0.333» tippt, sieht «333/1000», nicht 1/3. So liest die Zeichnung
der Seite jede Zahl ohne diesen Leser, als `p/q`.


## WAS GELESEN WIRD

Eine Summe von Gliedern, jedes mit oder ohne Vorzeichen («+», «-» oder
«−»), jedes eine Zahl oder ein Bruch zweier Zahlen. Eine Zahl hat Ziffern,
vielleicht einen Dezimalpunkt – «.» oder «,» – und einen Exponenten
(«1e-3»). Leerzeichen zaehlen nicht. Wo es erlaubt ist, heisst «∞»
unendlich – getippt auch «inf», abgelegt «∞» –; heraus kommt dann `None`. Mehr nicht: kein Produkt, keine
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
`None` – immer gekuerzt, eine ganze Zahl ohne Bruchstrich.

### gekuerzt

```python
def gekuerzt(text: str, *, unendlich: bool=False) -> str
```

Wie eine getippte genaue Zahl abgelegt wird: gekuerzt – «0.25» als
«1/4», «1/3 + 1/4» als «7/12», «∞», wo `unendlich` es erlaubt (siehe
Dateikopf). Was sich nicht lesen laesst, wirft [[opencivil.algebra.text#Unlesbar|Unlesbar]] wie
[[opencivil.algebra.text#bruch|bruch]].


## Konstanten

- `UNENDLICH = '∞'` – Wie unendlich geschrieben wird.
- `_UNENDLICH_GETIPPT = (UNENDLICH, 'inf')` – Wie unendlich getippt werden darf – «∞» hat kaum eine Tastatur.
- `_ZAHL = '(?:\\d+(?:[.,]\\d*)?|[.,]\\d+)(?:[eE][+-]?\\d+)?'` – Eine Zahl: Ziffern, vielleicht mit Dezimalpunkt, vielleicht mit Exponent.
- `_GLIED = re.compile(f'([+-]?)({_ZAHL})(?:/({_ZAHL}))?')` – Ein Glied: Vorzeichen, Zahl, vielleicht ein Bruchstrich und eine zweite Zahl.

## Braucht

- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.projekt.aufbau.balkensystem_analytisch]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.projekt.lesen]]
- [[opencivil.web.analytischdaten]]
- [[opencivil.web.dienst]]
