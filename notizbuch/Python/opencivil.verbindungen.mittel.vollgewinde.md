---
erzeugt: 3a130e91fa33
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/mittel/vollgewinde.py
> schräge Vollgewindeschrauben, in ihrer Achse belastet.
> Paket [[opencivil.verbindungen.mittel]] · [Quelltext](../../opencivil/verbindungen/mittel/vollgewinde.py)

## VERANTWORTUNG

Was eine Schraube im Holz auf Ausziehen und Eindrücken trägt ([[opencivil.verbindungen.mittel.vollgewinde#f_ax_k|f_ax_k]],
[[opencivil.verbindungen.mittel.vollgewinde#f_v_alpha|f_v_alpha]]), ihre Mindestabstände ([[opencivil.verbindungen.mittel.vollgewinde#Gewindegroesse|Gewindegroesse]]) und wie sich
Querkraft und Normalkraft auf die Schrauben einer Fuge verteilen
([[opencivil.verbindungen.mittel.vollgewinde#Schraubenanschluss|Schraubenanschluss]]): gekreuzt als Fachwerk aus Zug- und
Druckschrauben, oder alle auf Zug und der Rest über den Druck in der Fuge. Nach
SIA 265:2012, 6.5.3.


## DIE GRUPPE

n Schrauben tragen n^0.9-mal so viel wie eine, (103). Verschieden belastete
Schrauben stehen darum je gegen n^-0.1 des Widerstands einer einzigen; n zählt
alle Schrauben der Verbindung, auch die gekreuzten der anderen Richtung.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Die Norm nennt keinen Abstand für Schrauben, die sich kreuzen: es gilt der für
gleich gerichtete. Kleinere kommen aus dem Datenblatt.


## EINHEITEN

SI-Basis; die Gleichungen der Norm in mm und N/mm².

## Inhalt

### Gewindegroesse

```python
class Gewindegroesse(Wahl)
```

Der Nenndurchmesser einer Vollgewindeschraube – (106) gilt von 6 bis 12 mm.

- `D6 = ('6', '⌀6')`
- `D8 = ('8', '⌀8')`
- `D10 = ('10', '⌀10')`
- `D12 = ('12', '⌀12')`

#### Gewindegroesse.d

```python
@property
def d(self) -> float
```

In mm.

#### Gewindegroesse.abstand

```python
@property
def abstand(self) -> float
```

a_1 der Tabelle 36 in m: rechtwinklig zu den Schrauben, in einer Ebene längs der Faser.

#### Gewindegroesse.ende

```python
@property
def ende(self) -> float
```

a_1,CG: vom Hirnholz bis zum Schwerpunkt des Gewindes, m.

#### Gewindegroesse.rand

```python
@property
def rand(self) -> float
```

a_2,CG: vom Rand bis zum Schwerpunkt des Gewindes, m.

#### Gewindegroesse.dicke

```python
@property
def dicke(self) -> float
```

Ab welcher Holzdicke die Tabelle 36 gilt, m.

#### Gewindegroesse.gewinde_ab

```python
@property
def gewinde_ab(self) -> float
```

Das kürzeste Gewinde auf der Seite der Spitze, m.

#### Gewindegroesse.im_hirnholz_ab

```python
@property
def im_hirnholz_ab(self) -> float
```

Das kürzeste Gewinde in einem Holz, in das sie durch das Hirnholz geht, m.

### f_ax_k

```python
def f_ax_k(d: float, l: float, rho_k: float) -> float
```

(106), rechtwinklig zur Faser, N/mm² – d und l in mm, ρ_k in kg/m³.

### f_v_alpha

```python
def f_v_alpha(f_ax: float, alpha: float) -> float
```

(104), N/mm² – `alpha` zwischen Schraube und Faser in Grad, ab 30°.

### Gewinde

```python
@dataclass(frozen=True)
class Gewinde
```

Das Stück jeder Schraube in einem der beiden Hölzer.

- `rolle: str`
- `ort: str`
- `laenge: str` – Wie das Feld der Vorgaben heisst, das `l` angibt.
- `l: float`
- `zur_faser: float` – Der Winkel zwischen Schraube und Faser, Grad.
- `hoehe: str` – Wie das Feld der Höhe dieses Holzes heisst.
- `h: float`
- `oben: float` – Von der Oberkante des Holzes bis zum obersten Schwerpunkt eines Gewindes, m.
- `unten: float` – Von der Unterkante bis zum untersten.

### Eigenwiderstand

```python
class Eigenwiderstand(NamedTuple)
```

Was die Schraube selbst aushält, als Bemessungswerte aus ihrem Datenblatt, N.

- `zug: float`
- `knicken: float`
- `quelle: str`

### Schraegkraefte

```python
class Schraegkraefte(NamedTuple)
```

Was eine Kombination in der Fuge bewirkt, N.

- `V: float`
- `N: float`
- `zugschraube: float` – In einer Schraube, die unter V nach unten Zug bekommt – negativ: Druck.
- `druckschraube: float` – In einer, die sie kreuzt – null, wo es keine gibt.
- `kontakt: float` – Was die Hölzer aneinander drückt; negativ, wo es sie trennte.

#### Schraegkraefte.zug

```python
@property
def zug(self) -> float
```

Der grösste Zug in einer Schraube.

#### Schraegkraefte.druck

```python
@property
def druck(self) -> float
```

### Schraubenanschluss

```python
@dataclass(frozen=True)
class Schraubenanschluss
```

Ein Nebenträger, der stirnseitig mit schrägen Schrauben an einem Hauptträger hängt.

- `d: float`
- `alpha: float` – Wie steil die Schrauben gegen die Achse des Nebenträgers stehen, rad.
- `je_richtung: int` – Wie viele Schrauben gleich gerichtet sind.
- `gekreuzt: bool`
- `gewinde: Tuple[Gewinde, Gewinde]` – Im Nebenträger, dann im Hauptträger.
- `kontakt: Tuple[float, float]` – Die Fläche, auf der die Hölzer aneinander drücken, wo die Schrauben nur ziehen: b und h, m.
- `verstaerkt: bool`
- `eigen: Optional[Eigenwiderstand]` – `None`: gerechnet ist nur nach der Norm.

#### Schraubenanschluss.n

```python
@property
def n(self) -> int
```

Alle Schrauben der Verbindung.

#### Schraubenanschluss.kraefte

```python
def kraefte(self, V: float, N: float) -> Schraegkraefte
```

V nach unten positiv am Nebenträger, N als Zug positiv.


## Konstanten

- `REFERENZ_GRUPPE = 'SIA 265:2012, 6.5.3.5, (103)'`
- `REFERENZ_FESTIGKEIT = 'SIA 265:2012, 6.5.3.6, (104)'`
- `REFERENZ_AUSZIEHEN = 'SIA 265:2012, 6.5.3.7, (106)'`
- `REFERENZ_ABSTAENDE = 'SIA 265:2012, Tabelle 36'`
- `REFERENZ_GEWINDE = 'SIA 265:2012, 6.5.3.4'`
- `REFERENZ_HIRNHOLZ = 'SIA 265:2012, 6.5.3.1'`
- `REFERENZ_VERSAGEN = 'SIA 265:2012, 6.5.3.2'`
- `K_ALPHA = 0.62` – Der Beiwert k_α in (104): er enthält γ_M und η_M.
- `GRUPPE = -0.1` – Der Exponent, um den eine Gruppe weniger trägt als ihre Schrauben einzeln.
- `WINKEL_AB = 30.0` – Ab welchem Winkel zwischen Kraft und Faser (104) gilt, in Grad.
- `HEBT_AB = T('Die Querkraft hebt den Nebenträger an: Schrauben, die alle auf Zug…` – Warum eine Verbindung nur aus Zugschrauben etwas nicht trägt.
- `KLAFFT = T('Der Zug zieht die Hölzer auseinander: Schrauben, die alle auf Zug …`

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.nachweise_vollgewinde]]
- [[opencivil.web.verbindungsdaten]]
