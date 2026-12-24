---
erzeugt: ac03b1a2d2ed
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/versatz.py
> eine Strebe, die in einem Einschnitt auf einen Gurt drückt.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/versatz.py)

## VERANTWORTUNG

Die Geometrie eines Versatzes und seine Regeln (SIA 265:2012, 6.9.2): wie tief
der Einschnitt sein darf, wie lang das Holz davor abschert, und wie viel Holz
unter einem Winkel zur Faser trägt.


## DIE FORM

Einfach: die Stirn halbiert den stumpfen Winkel zwischen Strebe und Gurt, so
drückt sie auf beide Hölzer unter β/2 zur Faser. Doppelt: vorn eine solche
Stirn, dahinter eine zweite, rechtwinklig zur Strebe und tiefer. Beide
Einschnitte teilen sich die Länge, auf der die Strebe steht.


## EINHEITEN

m und rad.

## Inhalt

### schief

```python
def schief(f_0: float, f_90: float, alpha: float) -> float
```

Die Druckfestigkeit unter dem Winkel `alpha` zur Faser, (113).

### Versatz

```python
@dataclass(frozen=True)
class Versatz
```

Ein einfacher Versatz – mit `t_2` ein doppelter.

- `b: float` – Die Breite, auf der Strebe und Gurt aufeinander liegen.
- `d: float` – Die Höhe der Strebe.
- `h: float` – Die Höhe des Gurts.
- `beta: float`
- `a_v: float` – Das Vorholz an der Oberkante des Gurts, bis zum Einschnitt.
- `t_1: float`
- `t_2: Optional[float]`
- `abheben: str` – Was gilt, wenn die Strebe zieht statt drückt, ein Satz.

#### Versatz.tiefen

```python
@property
def tiefen(self) -> Tuple[float, ...]
```

#### Versatz.t

```python
@property
def t(self) -> float
```

Was an Tiefe zusammen drückt.

#### Versatz.e

```python
@property
def e(self) -> float
```

Die Länge, auf der die Strebe auf dem Gurt steht.

#### Versatz.hinten

```python
@property
def hinten(self) -> float
```

Vom Beginn des Einschnitts bis unter die hinterste Stirn.

#### Versatz.a

```python
@property
def a(self) -> float
```

Die Länge, auf der das Vorholz abschert, bis zur Spitze des tiefsten Einschnitts.

#### Versatz.alpha

```python
@property
def alpha(self) -> float
```

Unter welchem Winkel zur Faser die Stirn im Mittel drückt.

#### Versatz.tiefst

```python
@property
def tiefst(self) -> float
```

#### Versatz.h_net

```python
@property
def h_net(self) -> float
```

#### Versatz.grenzen

```python
def grenzen(self) -> Tuple[float, ...]
```

Je Einschnitt seine grösste Tiefe (Tabelle 38).

#### Versatz.passt

```python
def passt(self) -> bool
```

Ob die Einschnitte auf der Länge Platz haben, auf der die Strebe steht.


## Konstanten

- `REFERENZ_VORHOLZ = 'SIA 265:2012, 6.9.2.1, (114)'`
- `REFERENZ_EINSCHNITT = 'SIA 265:2012, 6.9.2.1, (115)'`
- `REFERENZ_STREBE = 'SIA 265:2012, 6.9.2.1, (116)'`
- `REFERENZ_SCHIEF = 'SIA 265:2012, 6.9.1.2, (113)'`
- `REFERENZ_TIEFE = 'SIA 265:2012, 6.9.2.2, Tabelle 38'`
- `VORHOLZ_AB = 0.15` – So lang ist das Vorholz mindestens, m (Figur 40).
- `STUFE = 0.01` – Um so viel liegt die zweite Stirn tiefer als die erste, m.
- `LAENGS = 0.8` – Was ein Stoss von Holz auf Holz längs der Faser trägt, bezogen auf f_c,0,d.

## Gebraucht von

- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.versatz]]
- [[opencivil.verbindungen.nachweise_versatz]]
