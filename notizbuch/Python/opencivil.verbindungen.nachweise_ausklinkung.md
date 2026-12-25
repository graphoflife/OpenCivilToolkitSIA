---
erzeugt: e9bc42f1254e
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_ausklinkung.py
> die Nachweise eines ausgeklinkten Trägerendes aus Beton.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_ausklinkung.py)

## VERANTWORTUNG

In der Nase gilt dasselbe Stabwerk wie in einer Konsole
([[opencivil.verbindungen.nachweise_stabwerk|.nachweise_stabwerk]]), nur auf dem Kopf. Dazu kommt, was die
Auflagerkraft in den Träger bringt (SIA 262:2025):

- die Bügel gleich hinter der Ausklinkung hängen sie auf: sie tragen die ganze
  Kraft nach oben (4.3.3.4.5);
- die Stäbe unten im Träger halten die Strebe, die am Fuss dieser Bügel ansetzt;
- sie sind dort verankert, (108) und 5.2.5.8.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Die Strebe im Träger steht unter 45°, die Stäbe unten halten also so viel, wie die
Bügel aufhängen. Verankert sind sie zwischen der Stirne und dem hinteren Rand der
Aufhängung, das Zugband der Nase erst dahinter.


## EINHEITEN

SI-Basis.

## Inhalt

### Nasenlaenge

```python
class Nasenlaenge(Zugbandlaenge)
```

Ob die Stäbe der Nase vorn und hinter der Aufhängung lang genug sind.

- `ORTE = (T('in der Nase'), T('im Träger'))`

#### Nasenlaenge.innen

```python
def innen(self, e, p, w, s)
```

### _AmTraeger

```python
class _AmTraeger(Verbindungsnachweis)
```

Ein Nachweis im Träger, der nur die Auflagerkraft braucht.

#### _AmTraeger.fall

```python
def fall(self, e, p, w, b, wirkung: Stabkraefte) -> Fallausgang
```

#### _AmTraeger.vergleich

```python
def vergleich(self, e, p, w, s: Ausklinkung, F: float) -> Vergleich
```

### Aufhaengungszug

```python
class Aufhaengungszug(_AmTraeger)
```

Die Auflagerkraft gegen das, was die Bügel tragen.

- `THEMA = T('Aufhängebewehrung')`
- `ART = 'Fh'`
- `FELD = 'aufhaengung'`

#### Aufhaengungszug.vergleich

```python
def vergleich(self, e, p, w, s, F) -> Vergleich
```

### Laengszug

```python
class Laengszug(_StaebeUnten)
```

Der Zug unten im Träger gegen das, was seine Stäbe halten.

- `THEMA = T('Stäbe unten im Träger')`
- `ART = 'Tu'`
- `FELD = 'stab_unten'`

#### Laengszug.vergleich

```python
def vergleich(self, e, p, w, s, F) -> Vergleich
```

### Laengslaenge

```python
class Laengslaenge(_StaebeUnten)
```

Ob die Stäbe unten am Ende des Trägers lang genug verankert sind.

- `THEMA = T('Verankerung der Stäbe unten')`
- `ART = 'lu'`
- `FELD = 'stab_unten_laenge'`

#### Laengslaenge.vergleich

```python
def vergleich(self, e, p, w, s, F) -> Vergleich
```


## Konstanten

- `REFERENZ_AUFHAENGUNG = 'SIA 262:2025, 4.3.3.4.5'`
- `EIGENE = (Aufhaengungszug, Laengszug, Laengslaenge)` – Was nur das ausgeklinkte Auflager nachweist.
- `NACHWEISE = (Lagerdruck, Strebe, Zugbandzug, Nasenlaenge, *EIGENE)` – Seine Nachweise, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.nachweis]]
- [[opencivil.core.sprache]]
- [[opencivil.nachweis.verankerung]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_stabwerk]]
- [[opencivil.verbindungen.stabwerk]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.betonauflager]]

## Formeln aus diesem Modul

- [[Länge der Stäbe unten an einem ausgeklinkten Auflager]] · `Laengslaenge.vergleich`
- [[Länge des Zugbands hinter einer Aufhängung]] · `Nasenlaenge.innen`
- [[Lichter Abstand der Stäbe eines Zugbands]] · `Laengslaenge.vergleich`
- [[Stahlquerschnitt einer Aufhängung]] · `Aufhaengungszug.vergleich`
- [[Stahlquerschnitt eines Zugbands]] · `_StaebeUnten.flaeche_schreiben`
- [[Stahlspannung in einem Zugband]] · `Laengslaenge.vergleich`
- [[Widerstand einer Aufhängung]] · `Aufhaengungszug.vergleich`
- [[Zug unten an einem ausgeklinkten Auflager]] · `_StaebeUnten.zug_schreiben`
- [[Zugwiderstand eines Zugbands]] · `Laengszug.vergleich`
