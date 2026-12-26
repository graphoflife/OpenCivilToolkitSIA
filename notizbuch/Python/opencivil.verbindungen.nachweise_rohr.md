---
erzeugt: 84f0d1feb1f6
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_rohr.py
> was ein geschlitztes Rohr an seinem Blech trägt.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_rohr.py)

## VERANTWORTUNG

Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus dem
Baustein [[opencivil.verbindungen.rohrschlitz#Rohrschlitz|Rohrschlitz]]:

- die vier Nähte längs, gleichmässig belastet (SIA 263:2013, 6.3.2);
- das Rohr: voll, neben den Nähten auf Schub (5.1.4.1) und am Ende des Schlitzes
  ohne ihn (5.1.2.1), mit dem Schubverzug ([[opencivil.verbindungen.rohrschlitz|.rohrschlitz]]);
- das Blech: der Block zwischen den Nähten, der ausreisst (6.2.4).


## NACH VORGABE, NICHT NACHGESCHLAGEN

Unter Druck reisst nichts: am Ende des Schlitzes gilt dann die Streckgrenze auf
der Fläche ohne ihn, ohne Schubverzug. Der Block im Blech ist gerechnet wie an
Schrauben, mit den Nähten als Scherlinien; Löcher hat er keine.


## EINHEITEN

SI-Basis.

## Inhalt

### Rohrnaht

```python
class Rohrnaht(Verbindungsnachweis)
```

Die vier Kehlnähte zwischen Rohr und Blech.

- `THEMA = T('Nähte am Rohr')`
- `ART = 'FwR'`
- `FELD = 'rohrnaht'`

#### Rohrnaht.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```

### RohrAmSchlitz

```python
class RohrAmSchlitz(Verbindungsnachweis)
```

Das Rohr selbst: voll, neben den Nähten und am Ende des Schlitzes.

- `THEMA = T('Rohr am Schlitz')`
- `ART = 'NR'`
- `FELD = 'rohr'`

#### RohrAmSchlitz.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```

#### RohrAmSchlitz._schubverzug

```python
@staticmethod
def _schubverzug(e: Eingaben, p: Protokoll, w: Zwischenwerte, rohr: Rohrschlitz) -> Wert
```

Der Beiwert U – siehe [[opencivil.verbindungen.rohrschlitz|.rohrschlitz]].

### Blechblock

```python
class Blechblock(Verbindungsnachweis)
```

Der Block des Blechs zwischen den Nähten, der unter Zug ausreisst.

- `THEMA = T('Block im Knotenblech')`
- `ART = 'bl'`
- `FELD = 'blechblock'`

#### Blechblock.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```


## Konstanten

- `NACHWEISE = (Rohrnaht, RohrAmSchlitz, Blechblock)` – In der Folge der Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.rohrschlitz]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.rohr]]

## Formeln aus diesem Modul

- [[Ausreissen des Blechs zwischen zwei Nähten]] · `Blechblock.fall`
- [[Druck im geschlitzten Rohr]] · `RohrAmSchlitz.fall`
- [[Fläche eines geschlitzten Rohrs]] · `RohrAmSchlitz.fall`
- [[Schub in der Rohrwand neben den Nähten]] · `RohrAmSchlitz._neben_den_naehten`
- [[Schubverzug an einem geschlitzten Rohr]] · `RohrAmSchlitz._schubverzug`
- [[Schwerpunkt eines halben Rechteckrohrs]] · `RohrAmSchlitz._schubverzug`
- [[Schwerpunkt eines halben Rundrohrs]] · `RohrAmSchlitz._schubverzug`
- [[Vier Nähte längs unter N, je Länge]] · `Rohrnaht.fall`
- [[Zug im geschlitzten Rohr]] · `RohrAmSchlitz.fall`
- [[Zug im vollen Querschnitt]] · `RohrAmSchlitz._voll`
