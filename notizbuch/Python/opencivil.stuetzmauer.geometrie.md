---
erzeugt: 657b2018d1fe
art: modul
tags: [modul]
---
> [!abstract] opencivil/stuetzmauer/geometrie.py
> die Form einer Winkelstützmauer und ihre Körper.
> Paket [[opencivil.stuetzmauer]] · [Quelltext](../../opencivil/stuetzmauer/geometrie.py)

## VERANTWORTUNG

Die Masse der Mauer ([[opencivil.stuetzmauer.geometrie#Form|Form]]), was an ihnen nicht stimmt
([[opencivil.stuetzmauer.geometrie#pruefen|pruefen]]), und die Körper, die auf die Sohle drücken: Wand und
Fussplatte ([[opencivil.stuetzmauer.geometrie#beton|beton]]), der Boden auf der Platte hinten und vorn
([[opencivil.stuetzmauer.geometrie#boden_hinten|boden_hinten]], [[opencivil.stuetzmauer.geometrie#boden_vorn|boden_vorn]]), je mit Gewicht und Lage
([[opencivil.stuetzmauer.geometrie#Koerper|Koerper]]).


## DIE MAUER IM SCHNITT

Je Meter. x zählt ab der Vorderkante der Sohle nach hinten, zum Boden, den
die Mauer stützt; z ab der Oberkante der Mauer nach unten, bis zur Sohle in
der Tiefe H. Die Rückseite der Wand ist lotrecht, die Vorderseite geneigt,
wo die Wand unten dicker ist als oben. Das Gelände hinter der Mauer beginnt
an ihrer Oberkante und steigt unter β; vorn liegt es waagrecht, die Sohle t
darunter.


## DER BODEN

Die Schichten liegen ab der Oberkante der Mauer waagrecht untereinander,
vorn wie hinten. Was über der Oberkante liegt, ist die oberste. Unter dem
Grundwasserspiegel wiegt der Boden gesättigt, γ_g; das Wasser unter der
Sohle hebt für sich ([[opencivil.stuetzmauer.kraefte|.kraefte]]).


## EINHEITEN

Längen in m, Raumlasten in kN/m³, Kräfte in kN/m, Winkel in Grad – blanke
Zahlen, wie beim Erddruck ([[opencivil.erddruck.wand]]).

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse einer Winkelstützmauer – siehe Dateikopf.

- `H: float` – Von der Sohle bis zur Oberkante, in m.
- `d_o: float` – Dicke der Wand oben.
- `d_u: float` – Dicke der Wand unten, an der Fussplatte.
- `h_F: float` – Dicke der Fussplatte.
- `l_V: float` – Wie weit die Fussplatte vor die Wand reicht.
- `l_H: float` – Wie weit sie hinter die Wand reicht.

#### Form.B

```python
@property
def B(self) -> float
```

Die Breite der Sohle.

#### Form.h_W

```python
@property
def h_W(self) -> float
```

Die Höhe der Wand über der Fussplatte.

#### Form.x_R

```python
@property
def x_R(self) -> float
```

Die Rückseite der Wand, ab der Vorderkante der Sohle.

#### Form.x_kopf

```python
@property
def x_kopf(self) -> float
```

Die Mitte der Wand an ihrer Oberkante: dort greift eine Last am Kopf an.

#### Form.dicke

```python
def dicke(self, z: float) -> float
```

Die Dicke der Wand in der Tiefe z.

#### Form.vorderseite

```python
def vorderseite(self, z: float) -> float
```

Wo die Vorderseite der Wand in der Tiefe z liegt.

### Koerper

```python
@dataclass(frozen=True)
class Koerper
```

Ein Körper, der auf die Sohle drückt: sein Gewicht je Meter und wo es angreift.

- `kurz: str`
- `name: str`
- `zeichen: str` – Sein Zeichen in der Herleitung, etwa `G_W`.
- `G: float` – In kN/m.
- `x: float` – Ab der Vorderkante der Sohle, in m.

### pruefen

```python
def pruefen(form: Form, t: float) -> List[str]
```

Was an der Form nicht stimmt, je ein Satz – leer, wo sie sich rechnen lässt.

### ohne_boden

```python
def ohne_boden(dicken: Sequence[float], H: float) -> Optional[str]
```

Was an den Schichten fehlt, damit unter der Sohle in der Tiefe `H`
Boden liegt – ein Satz ohne Punkt, `None`, wo nichts fehlt.

### beton

```python
def beton(form: Form, gamma: float) -> List[Koerper]
```

Wand und Fussplatte, mit der Raumlast `gamma` des Stahlbetons.

### _lagen

```python
def _lagen(schichten: Sequence[Schicht], t_w: float, oben: float, unten: float) -> List[Tuple[float, float, float]]
```

Der Boden zwischen zwei Tiefen in Lagen gleicher Raumlast: von, bis und
die Raumlast – über dem Spiegel `t_w` feucht, darunter gesättigt.

### boden_hinten

```python
def boden_hinten(form: Form, schichten: Sequence[Schicht], beta: float, t_w: float) -> List[Koerper]
```

Der Boden auf der Fussplatte hinter der Wand, bis zur Oberkante der
Mauer, und was unter geneigtem Gelände darüber liegt, ein Dreieck.

### boden_vorn

```python
def boden_vorn(form: Form, schichten: Sequence[Schicht], t: float, t_w: float) -> List[Koerper]
```

Der Boden auf der Fussplatte vor der Wand, vom Gelände vorn an – keiner,
wo die Platte bis ans Gelände reicht. `t_w` ist der Spiegel vorn, ab der
Oberkante der Mauer.

### last_vorn

```python
def last_vorn(form: Form, schichten: Sequence[Schicht], t: float, t_w: float) -> float
```

Was der Boden vorn je m² auf die Fussplatte drückt. Über einer geneigten
Vorderseite liegt dazu ein Keil auf der Wand: er gehört nicht hierher.


## Konstanten

- `TOLERANZ = 1e-09` – Wie nah zwei Längen beieinander liegen dürfen, um als dieselbe zu gelten, in m.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.erddruck.wand]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.kraefte]]
- [[opencivil.stuetzmauer.schnitte]]
