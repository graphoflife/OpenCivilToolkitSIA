---
erzeugt: 43b3af636956
art: modul
tags: [modul]
---
> [!abstract] opencivil/spannungsanalyse/art.py
> welche der sechs Fragen eine Analyse stellt.
> Paket [[opencivil.spannungsanalyse]] · [Quelltext](../../opencivil/spannungsanalyse/art.py)

## VERANTWORTUNG

Die Wahl einer Spannung-Dehnung-Analyse: aus Schnittgroessen, aus
Randdehnungen, die beiden Linien und der aequivalente Modul ueber jeder
([[opencivil.spannungsanalyse.art#Analyseart|Analyseart]]).

## Inhalt

### Analyseart

```python
class Analyseart(Wahl)
```

Welche der sechs Fragen gestellt wird.

- `SCHNITTGROESSEN = ('schnittgroessen', T('Aus N und M'))`
- `DEHNUNGEN = ('dehnungen', T('Aus Randdehnungen'))`
- `MOMENT_KRUEMMUNG = ('moment_kruemmung', T('Momenten-Krümmungs-Linie'))`
- `NORMALKRAFT_DEHNUNG = ('normalkraft_dehnung', T('Normalkraft-Dehnungs-Linie'))`
- `MOMENT_EMODUL = ('moment_emodul', T('Äquivalenter E-Modul über dem Moment'))`
- `NORMALKRAFT_EMODUL = ('normalkraft_emodul', T('Äquivalenter E-Modul über der Normalkraft'))`

#### Analyseart.kurz

```python
@property
def kurz(self) -> str
```

Fuer die Auswahl in der Zeile.

#### Analyseart.linie

```python
@property
def linie(self) -> Optional['Analyseart']
```

Die Linie, auf der diese Frage laeuft: M-chi oder N-eps – der Modul
ist dieselbe Linie, umgerechnet. `None` fuer die beiden Bilder.

#### Analyseart.ueber_moment

```python
@property
def ueber_moment(self) -> bool
```

Ob die Linie ueber dem Moment laeuft – die M-chi-Linie und der Modul
ueber ihr; sonst ueber der Normalkraft. Fuer die Linien gefragt, nicht
fuer die beiden Bilder.

#### Analyseart.eingaben

```python
@property
def eingaben(self) -> Tuple[str, ...]
```

Die Felder des Falls, die diese Frage braucht, in der Folge der Maske:
N und M, die beiden Randdehnungen – oder bei einer Linie das, was auf
ihr festgehalten wird: N auf der M-chi-Linie, M auf der N-eps-Linie.

#### Analyseart.modul

```python
@property
def modul(self) -> bool
```

Ob gefragt ist, welchen E-Modul ein reiner Betonquerschnitt braeuchte.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]

## Gebraucht von

- [[opencivil.spannungsanalyse]]
- [[opencivil.spannungsanalyse.analysen]]
- [[opencivil.spannungsanalyse.linie]]
- [[opencivil.spannungsanalyse.modul]]
