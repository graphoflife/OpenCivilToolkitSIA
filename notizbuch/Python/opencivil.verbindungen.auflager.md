---
erzeugt: bba1bf5effb2
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/auflager.py
> woraus das Auflager eines Stahlträgers auf Beton für seine Nachweise besteht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/auflager.py)

## VERANTWORTUNG

Ein I-Profil liegt an seinem Ende auf einer Lagerplatte, die Platte auf Mörtel
und Beton ([[opencivil.verbindungen.auflager#Auflager|Auflager]]). Davon lesen die Nachweise
([[opencivil.verbindungen.nachweise_auflager|.nachweise_auflager]]).


## WO DIE PLATTE DRÜCKT (nach Vorgabe, nicht nachgeschlagen)

Quer zum Träger biegt sie sich neben dem Steg weg. Unter dem Flansch halten
Flansch und Platte zusammen, beide elastisch und ohne Verbund:
`f · c²/2 = (t_f² · f_yd,T + t² · f_yd,P)/6`. Neben dem Flansch hält nur die
Platte ([[opencivil.verbindungen.fuss#ueberstand|ueberstand]]).

Längs des Trägers verdreht sich sein Ende und drückt vorn mehr als hinten.
Gerechnet ist mit einer Pressung, die von der Vorderkante nach hinten bis auf
null abnimmt; das Gleichgewicht hält derselbe Druck gleichmässig auf den
vorderen zwei Dritteln ([[opencivil.verbindungen.auflager#Konstanten|VORN]]).


## EINHEITEN

SI-Basis.

## Inhalt

### mit_flansch

```python
def mit_flansch(t_f: float, f_T: float, t: float, f_P: float, f: float) -> float
```

Wie weit neben dem Steg Flansch und Platte zusammen die Pressung `f` elastisch halten.

### Auflager

```python
@dataclass(frozen=True)
class Auflager
```

Was unter dem Träger drückt, und was sein Steg darüber trägt.

- `l_eff: float`
- `b_eff: float`
- `f: float` – Was Mörtel und Beton dort tragen.
- `F_w: float` – Was der Steg einleitet, bis er fliesst.
- `druck: Ausweichen` – Und bis er ausweicht.

#### Auflager.R_P

```python
@property
def R_P(self) -> float
```

Was die Fläche trägt, die unter der Platte drückt.

#### Auflager.F_steg

```python
@property
def F_steg(self) -> float
```

Was der Steg ohne Rippen einleitet: er fliesst oder weicht aus.

### Auflagerkraefte

```python
class Auflagerkraefte(NamedTuple)
```

Was eine Kombination bewirkt, N.

- `A: float` – Die Auflagerkraft, nach unten positiv – negativ, wo der Träger abhebt.
- `H: float` – Die Kraft längs des Trägers, ohne Vorzeichen.


## Konstanten

- `VORN = 2.0 / 3.0` – Auf welchem Teil ihrer Länge die Lagerplatte drückt, von vorn gemessen.

## Braucht

- [[opencivil.verbindungen.mittel.krafteinleitung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.nachweise_auflager]]
