---
erzeugt: 6a4171841fd8
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/kerbe.py
> ein Träger aus Holz, am Auflager ausgeklinkt.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/kerbe.py)

## VERANTWORTUNG

Was unter Querkraft von ihm übrig ist ([[opencivil.verbindungen.mittel.kerbe#Kerbe|Kerbe]]), nach SIA 265:2012,
5.2.2 und Tabelle 12: neben dem Schub im Rest zählt, dass eine Ausklinkung auf
der Seite des Auflagers den Träger an ihrer Ecke quer zur Faser aufreisst.
Hält das eine Verstärkung, bekommt sie die Kraft nach Anhang D.3.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Die Grenzen der Tabelle 12 gelten hier auch mit einer Verstärkung.


## EINHEITEN

SI-Basis.

## Inhalt

### Kerbe

```python
@dataclass(frozen=True)
class Kerbe
```

Eine rechtwinklige Ausklinkung am Auflager eines Trägers.

- `rolle: str`
- `b: float`
- `h: float`
- `tiefe: float`
- `c: float` – Von der Auflagerkraft bis zur Ecke der Ausklinkung.
- `unten: bool` – Auf der Seite des Auflagers: das reisst den Träger quer zur Faser auf.
- `verstaerkt: bool`

#### Kerbe.h_ef

```python
@property
def h_ef(self) -> float
```

#### Kerbe.in_der_tabelle

```python
@property
def in_der_tabelle(self) -> bool
```

#### Kerbe.k_red

```python
def k_red(self, delta_h_0: float) -> float
```

#### Kerbe.zuganteil

```python
@property
def zuganteil(self) -> float
```

Welcher Teil der Querkraft quer zur Faser reisst, für die Verstärkung (141).


## Konstanten

- `TABELLE_12 = 'SIA 265:2012, Tabelle 12, (58)'`
- `REFERENZ_SCHUB = 'SIA 265:2012, 5.2.2.1, (57)'`
- `REFERENZ_QUERDRUCK = 'SIA 265:2012, Tabelle 12, (60)'`
- `REFERENZ_VERSTAERKT = 'SIA 265:2012, Anhang D.3, (141)'`
- `DELTA_H_0 = {Holzart.NADELHOLZ: 0.025, Holzart.BRETTSCHICHTHOLZ: 0.045}` – Δh_0 in Tabelle 12 in m, je Holzart – für Laubholz nennt sie keines.
- `RESTHOEHE_AB = 0.5` – Bis zu welcher Tiefe und welchem Abstand der Auflagerkraft Tabelle 12 gilt, bezogen auf h.
- `ABSTAND_BIS = 0.4`

## Braucht

- [[opencivil.material.holz]]

## Gebraucht von

- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.druckstoss]]
- [[opencivil.verbindungen.nachweise_druck]]
