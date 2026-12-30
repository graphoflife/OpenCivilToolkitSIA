---
erzeugt: 38a83cdc2931
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/holzfuss.py
> woraus ein Holz auf Beton für seine Nachweise besteht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/holzfuss.py)

## VERANTWORTUNG

Eine Stütze oder eine Schwelle aus Holz drückt auf Mörtel und Beton, und etwas
hält sie gegen Schieben und Abheben ([[opencivil.verbindungen.holzfuss#Holzfuss|Holzfuss]]). Davon lesen die
Nachweise ([[opencivil.verbindungen.nachweise_holzfuss|.nachweise_holzfuss]]).


## WAS SIE HÄLT ([[opencivil.verbindungen.holzfuss#Halt|Halt]])

Die Reibung mit dem Druck derselben Kombination, oder ein Produkt – ein
Stützenschuh, ein Winkel, ein Anker –, dessen Widerstand aus dem Datenblatt
kommt. Was ein Anker aus dem Beton reisst, regeln SIA 262 und SIA 265 nicht;
darum rechnet hier nichts den Anker selbst.


## EINHEITEN

SI-Basis.

## Inhalt

### Halt

```python
class Halt(Wahl)
```

Was das Holz gegen Schieben und Abheben hält.

- `REIBUNG = ('reibung', beschriftung(T('Reibung')), T('Nur der Druck, der gleichz…`
- `PRODUKT = ('produkt', beschriftung(T('Nach Datenblatt')), T('Ein Stützenschuh, …`

### Holzfuss

```python
@dataclass(frozen=True)
class Holzfuss
```

Was ein Holz auf Beton trägt.

- `A_H: float` – Die Fläche des Holzes, die drückt.
- `f_H: float` – Was es dort trägt, ohne η.
- `laengs: bool` – Ob es längs seiner Faser gedrückt ist – eine Schwelle ist es quer dazu.
- `A_B: float` – Die Fläche, die auf den Mörtel drückt.
- `f_B: float` – Was Mörtel und Beton dort tragen.
- `halt: Halt`
- `V_R: float = 0.0` – Der Widerstand aller Verbindungsmittel zusammen, nach Datenblatt.
- `Z_R: float = 0.0`

#### Holzfuss.R_B

```python
@property
def R_B(self) -> float
```

Was Mörtel und Beton unter der ganzen Fläche tragen.

### Fusskraefte

```python
class Fusskraefte(NamedTuple)
```

Was eine Kombination bewirkt, N.

- `P: float` – Der Druck auf den Beton – negativ, wo es abhebt.
- `V: float`

#### Fusskraefte.Z

```python
@property
def Z(self) -> float
```

Was abhebt.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz_beton]]
- [[opencivil.verbindungen.arten.holz_beton]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.nachweise_holzfuss]]
- [[opencivil.web.verbindungsdaten]]
