---
erzeugt: c05c7c4c20c0
art: modul
tags: [modul]
---
> [!abstract] opencivil/geotechnik/profil.py
> ein Bodenprofil als Zahlen: Schichten, Raumlasten, Wasser.
> Paket [[opencivil.geotechnik]] · [Quelltext](../../opencivil/geotechnik/profil.py)

## VERANTWORTUNG

Die Schichten eines Baugrunds untereinander, vom Terrain an
([[opencivil.geotechnik.profil#Profil|Profil]]): ihre Grenzen, ihre Raumlasten über und unter dem
Grundwasser, und daraus die Spannungen in jeder Tiefe – dazu die Stücke,
in die ein Pfahl oder eine Wand die Schichten am Grundwasserspiegel teilt
([[opencivil.geotechnik.profil#Stueck|Stueck]]). Der Pfahl rechnet damit seine Mantelreibung, seinen
Fuss und seinen Erdwiderstand quer; die Dübel einer Böschung ihren
Erdwiderstand. Bis 2026-12-18 stand es beim Pfahl
([[opencivil.pfahl.boden]]), mit einer Raumlast je Schicht über und
unter dem Wasser.


## TIEFEN UND WASSER

z zählt ab Oberkante Terrain nach unten, in m; die Schichten liegen vom
Terrain an untereinander. Über dem Grundwasserspiegel t_w wiegt eine
Schicht feucht, γ, darunter gesättigt, γ_g (wie die Böschung und das Buch,
Lang, Huder, Amann, Puzrin, Bodenmechanik und Grundbau, 8. Aufl. 2007,
S. 111). Dort steht das Porenwasser unter u = γ_w · (z − t_w), und es zählt
die wirksame Spannung σ'_v = σ_v − u: unter dem Wasser also γ_g − γ_w.


## DIE STÜCKE DES MANTELS

Je Schicht der Teil des Pfahls, der in ihr steckt, am Grundwasserspiegel
noch einmal geteilt: innerhalb eines Stücks ändert sich σ'_v linear, der Wert
in seiner Mitte ist also sein Mittel, und die Summe über die Stücke das
Integral der Mantelreibung. Das Buch rechnet mit der Spannung auf halber
Einbindetiefe (Kap. 12.5) – dasselbe, solange kein Wasserspiegel das Stück
teilt.


## EINHEITEN

SI-Basis.

## Inhalt

### Stueck

```python
@dataclass(frozen=True)
class Stueck
```

Ein Stück des Mantels in einer Schicht, auf einer Seite des Wassers – z in m.

- `schicht: int` – Die Schicht, in der es liegt: ihr Platz in der Liste, ab null.
- `z_o: float`
- `z_u: float`

#### Stueck.h

```python
@property
def h(self) -> float
```

#### Stueck.mitte

```python
@property
def mitte(self) -> float
```

### grenzen

```python
def grenzen(dicken: Sequence[float]) -> List[Tuple[float, float]]
```

Ober- und Unterkante jeder Schicht, die Schichten untereinander ab null
– in der Einheit der Dicken. Für das Profil und die Bettung; bis
2026-12-11 zählte jedes selbst.

### Profil

```python
class Profil
```

Die Schichten als Zahlen: ihre Grenzen, ihre Raumlasten über dem Wasser
(`raumlasten`) und darunter (`gesaettigt`, ohne Angabe dieselben) und
das Wasser, in SI-Basis – woraus die Spannungen in jeder Tiefe folgen.

#### Profil.tiefe

```python
@property
def tiefe(self) -> float
```

Wie tief die unterste Schicht reicht.

#### Profil.schicht_bei

```python
def schicht_bei(self, z: float) -> int
```

Die Schicht, in der die Tiefe z liegt – an einer Grenze die untere:
ein Fuss auf der Grenze steht auf ihr.

#### Profil.sigma_v

```python
def sigma_v(self, z: float) -> float
```

Die totale Spannung aus dem Gewicht des Bodens darüber: jede Schicht
mit γ, und unter dem Wasser um γ_g − γ schwerer. So geschrieben, damit
mit γ_g = γ dieselbe Zahl herauskommt wie bis 2026-12-18, Bit für
Bit – der Zuschlag ist dann genau null.

#### Profil.u

```python
def u(self, z: float) -> float
```

Der Porenwasserdruck unter dem Grundwasserspiegel.

#### Profil.sigma_v_wirksam

```python
def sigma_v_wirksam(self, z: float) -> float
```

#### Profil.stuecke

```python
def stuecke(self, oben: float, unten: float) -> List[Stueck]
```

Der Mantel von `oben` bis `unten` in Stücken, je Schicht und Seite des Wassers.


## Braucht

- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.boeschung.halt]]
- [[opencivil.erddruck.wand]]
- [[opencivil.pfahl.aussen]]
- [[opencivil.pfahl.erdwiderstand]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.pfahl.steifigkeit]]
- [[opencivil.projekt.aufbau.fundament]]
