---
erzeugt: deb5b4edcb39
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/bausteine.py
> woraus eine Verbindung für ihre Nachweise besteht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/bausteine.py)

## VERANTWORTUNG

Schraubengruppe, gelochtes Blech, Blechschnitt, Kehlnaht und Steg, je mit dem,
was ein Nachweis davon liest. Die Art einer Verbindung ([[opencivil.verbindungen.arten|.arten]]) stellt
sie zusammen; die Nachweise ([[opencivil.verbindungen.nachweise|.nachweise]]) kennen nur sie, nie die Art.


## DAS REISSEN EINES BLECHS

Ein Blech reisst entlang einer Linie ([[opencivil.verbindungen.bausteine#Linie|Linie]]): ihre Länge, weniger
die Löcher darauf. Ein Riss ([[opencivil.verbindungen.bausteine#Riss|Riss]]) hat eine Linie auf Zug, eine auf
Schub oder beide – der Block, der ausreisst (SIA 263:2013, 5.1.2 und 6.2.4).


## EINHEITEN

SI-Basis. `stahl` ist die Rolle eines Stahls in der Verbindung («blech»):
so heissen seine Kennwerte in den Eingaben, `f_u_blech`.

## Inhalt

### Linie

```python
class Linie(NamedTuple)
```

Eine Risslinie: ihre Länge und wie viele Löcher darauf liegen, auch halbe.

- `laenge: float`
- `loecher: float`

#### Linie.netto

```python
def netto(self, d_0: float) -> float
```

### Riss

```python
@dataclass(frozen=True)
class Riss
```

Eine Art, wie ein Blech reisst, unter V oder unter N.

- `kurz: str` – Der Index am Widerstand.
- `titel: str`
- `quer: bool` – Unter der Querkraft V – sonst unter der Zugkraft N.
- `zug: Optional[Linie] = None`
- `schub: Optional[Linie] = None`

### Lochblech

```python
@dataclass(frozen=True)
class Lochblech
```

Ein Blech, durch das die Schrauben gehen.

- `name: str`
- `index: str`
- `stahl: str`
- `t: float`
- `rand_x: Optional[float]` – Vom Loch zum Rand längs N – `None`, wo keiner ist.
- `rand_z: Optional[float]` – Vom Loch zum Rand längs V.
- `risse: Tuple[Riss, ...]`
- `hoehe: Optional[float] = None` – Die Höhe, wo das Blech in der Lochreihe auch das Moment der Schrauben trägt.

### Schraubengruppe

```python
@dataclass(frozen=True)
class Schraubengruppe
```

Schrauben, die zusammen eine Kraft übertragen, einschnittig durch ihre Bleche.

- `schraube: Schraube`
- `bild: Schraubenbild`
- `bleche: Tuple[Lochblech, ...]`

### Blechschnitt

```python
@dataclass(frozen=True)
class Blechschnitt
```

Ein voller Schnitt durch ein Blech, unter N, V und M in seiner Ebene.

- `stahl: str`
- `t: float`
- `hoehe: float`

### Nahtpaar

```python
@dataclass(frozen=True)
class Nahtpaar
```

Zwei Kehlnähte, beidseits eines Blechs, über die `laenge`.

- `a: float`
- `laenge: float`
- `staehle: Tuple[str, ...]` – Die Stähle, die sie verbindet: der schwächere zählt.

### Steg

```python
@dataclass(frozen=True)
class Steg
```

Der Steg, auf den ein Blech geschweisst ist, über dessen `hoehe`.

- `stahl: str`
- `t: float`
- `hoehe: float`

### Wirkung

```python
class Wirkung(NamedTuple)
```

Was eine Kombination in den Schrauben und an der Naht bewirkt.

- `schrauben: Schnittkraefte`
- `naht: Schnittkraefte`

### Bausteine

```python
@dataclass(frozen=True)
class Bausteine
```

Die Bausteine einer Verbindung – was es an ihr nicht gibt, ist `None`.

- `gruppe: Schraubengruppe`
- `schnitt: Blechschnitt`
- `naht: Nahtpaar`
- `steg: Optional[Steg] = None`


## Braucht

- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.schraube]]

## Gebraucht von

- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.nachweise]]
