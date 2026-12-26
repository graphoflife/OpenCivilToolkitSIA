---
erzeugt: bed63bccc575
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/fusskraefte.py
> was von einem Stahlknoten in den Stützenfuss darunter geht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/fusskraefte.py)

## VERANTWORTUNG

Aus dem, was unter dem untersten Anschluss eines Knotens in der Stütze bleibt
([[opencivil.verbindungen.stuetzenknoten#Knotenwirkung|Knotenwirkung]]), die Kräfte an der
Unterkante der Fussplatte ([[opencivil.verbindungen.fusskraefte#am_fuss|am_fuss]]) und ihre Herleitung
([[opencivil.verbindungen.fusskraefte#Fusskraefteherleitung|Fusskraefteherleitung]]). Sie haben dieselbe Form wie die eines Stabendes
([[opencivil.stabwerk.stabende]]): die Stütze ist ein Stab, der am Fuss anfängt.


## WAS NULL IST

Wie am Stabende: was unter einem Milliardstel der grössten Schnittgrösse der Stütze
liegt, ist Rundung.


## EINHEITEN

SI-Basis: N, Nm, m.

## Inhalt

### Fusskraefte

```python
@dataclass(frozen=True)
class Fusskraefte(Endkraefte)
```

Was in einer Kombination des Knotens am Fuss ankommt.

#### Fusskraefte.name

```python
@property
def name(self) -> str
```

Wie die Kombination im Knoten heisst: einen anderen Ort gibt es nicht.

### am_fuss

```python
def am_fuss(kombination: str, wirkung: Knotenwirkung, z: float, quer: str) -> Fusskraefte
```

N, V und M beider Achsen auf der Höhe `z`; `quer`: welche Querkraft der Fuss als V nimmt.

### Fusskraefteherleitung

```python
class Fusskraefteherleitung(Stabendenherleitung)
```

Woher die Kombinationen eines Fusses kommen: der Knoten, der Weg nach unten und die äussersten Werte.

- `THEMA = T('Kräfte aus dem Stahlknoten')`

#### Fusskraefteherleitung.ohne_kombination

```python
def ohne_kombination(self) -> str
```

#### Fusskraefteherleitung.woher

```python
def woher(self, p: Protokoll) -> None
```

#### Fusskraefteherleitung.annahmen

```python
def annahmen(self, p: Protokoll) -> None
```


## Braucht

- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.stabwerk.stabende]]
- [[opencivil.stabwerk.stellen]]
- [[opencivil.verbindungen.stuetzenknoten]]

## Gebraucht von

- [[opencivil.projekt.aufbau.vom_knoten]]
