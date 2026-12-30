---
erzeugt: 989aa612d61b
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/einspannung.py
> woraus ein eingespannter Stützenfuss für seine Nachweise besteht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/einspannung.py)

## VERANTWORTUNG

Der Fuss einer Stütze ([[opencivil.verbindungen.fuss#Fuss|Fuss]]), dazu die
Anker und ihre Hebelarme ([[opencivil.verbindungen.einspannung#Einspannung|Einspannung]]), und wie sich N und M auf
Druck und Zug verteilen ([[opencivil.verbindungen.einspannung#druck_und_zug|druck_und_zug]]).


## DAS MODELL (nach Vorgabe, nicht nachgeschlagen)

Ein Kräftepaar. Der Druck liegt in der Mitte des Streifens unter einem Flansch
(z_c neben der Achse), der Zug in den Ankern der anderen Seite (z_t). Was unter
dem Steg drückt, zählt nicht. Hält der Druck das Moment allein, drücken beide
Flansche, und die Anker bekommen nichts; zieht die Stütze so stark, dass keiner
drückt, ziehen beide Reihen. Jede Verteilung steht im Gleichgewicht mit N und
M. Sie setzt voraus, dass die Anker fliessen, bevor etwas reisst (SIA 263:2013,
6.8.2.1).


## EINHEITEN

SI-Basis.

## Inhalt

### druck_und_zug

```python
def druck_und_zug(P: float, M: float, z_c: float, z_t: float) -> Tuple[float, float]
```

Der grösste Druck unter einem Flansch und der grösste Zug einer Ankerreihe
– `P` als Druck positiv, `M` nie negativ.

### Einspannung

```python
@dataclass(frozen=True, kw_only=True)
class Einspannung(Fuss)
```

Die Bausteine eines Fusses mit Ankern beidseits der Stütze.

- `anker: Ankerreihe`
- `z_c: float` – Von der Achse der Stütze zur Mitte des Drucks unter einem Flansch.
- `z_t: float` – Von der Achse der Stütze zu den Ankern.
- `m: float` – Von der Aussenseite des Flanschs zu den Ankern: so weit kragt die Platte aus.
- `b_t: float` – Wie breit die Platte am Flansch den Zug einer Reihe trägt.
- `c_x: float` – Überdeckung der Anker zum Rand des Betons, in der Richtung des Moments.
- `c_y: float` – Überdeckung der Anker zum Rand des Betons, quer dazu.

#### Einspannung.C_Rd

```python
@property
def C_Rd(self) -> float
```

Was der Streifen unter einem Flansch trägt.

#### Einspannung.je_anker

```python
def je_anker(self, T: float) -> float
```

Was ein Anker vom Zug seiner Reihe bekommt.

### Einspannwirkung

```python
class Einspannwirkung(NamedTuple)
```

Was eine Kombination an der Unterkante der Fussplatte bewirkt. `N`, `V`
und `M` heissen wie beim gelenkigen Fuss
([[opencivil.verbindungen.fuss#Fusswirkung|Fusswirkung]]).

- `N: float`
- `V: float`
- `M: float` – Aus der Knagge, V · z – null, wo die Reibung V hält.
- `M_Ed: float` – Das Moment der Kombination, ohne Vorzeichen.
- `C: float` – Der grösste Druck unter einem Flansch.
- `T: float` – Der grösste Zug einer Ankerreihe.

#### Einspannwirkung.M_ges

```python
@property
def M_ges(self) -> float
```


## Braucht

- [[opencivil.verbindungen.fuss]]
- [[opencivil.verbindungen.mittel.anker]]

## Gebraucht von

- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.nachweise_einspannung]]
