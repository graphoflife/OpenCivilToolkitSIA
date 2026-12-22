---
erzeugt: 8536d06ed798
art: modul
tags: [modul]
---
> [!abstract] opencivil/stuetzmauer/geometrie.py
> die Form einer Stützmauer und ihre Körper.
> Paket [[opencivil.stuetzmauer]] · [Quelltext](../../opencivil/stuetzmauer/geometrie.py)

## VERANTWORTUNG

Die Masse der Mauer je Bauart ([[opencivil.stuetzmauer.geometrie#Winkelform|Winkelform]], [[opencivil.stuetzmauer.geometrie#Gewichtsform|Gewichtsform]]),
was an ihnen nicht stimmt ([[opencivil.stuetzmauer.geometrie#pruefen|pruefen]]), und die Körper, die auf die
Sohle drücken: der Beton ([[opencivil.stuetzmauer.geometrie#Form.beton|Form.beton]]), der Boden dahinter und davor
([[opencivil.stuetzmauer.geometrie#boden_hinten|boden_hinten]], [[opencivil.stuetzmauer.geometrie#boden_vorn|boden_vorn]]), je mit Gewicht und Lage
([[opencivil.stuetzmauer.geometrie#Koerper|Koerper]]).


## DIE MAUER IM SCHNITT

Je Meter. x zählt ab der Vorderkante der Sohle nach hinten, zum Boden, den
die Mauer stützt; z ab der Oberkante der Mauer nach unten, bis zur Sohle in
der Tiefe H. Das Gelände hinter der Mauer beginnt an ihrer Oberkante und
steigt unter β; vorn liegt es waagrecht, die Sohle t darunter.

- Winkelstützmauer: eine Wand auf einer Fussplatte. Die Rückseite der Wand
  ist lotrecht, die Vorderseite geneigt, wo die Wand unten dicker ist als
  oben.
- Schwergewichtsmauer: ein Trapez, oben d_o breit. Unten reicht die
  Vorderseite um a_V weiter nach vorn, die Rückseite um a_H weiter nach
  hinten – negativ, wo sich die Mauer an den Boden lehnt.


## DER BODEN

Die Schichten liegen ab der Oberkante der Mauer waagrecht untereinander,
vorn wie hinten. Was über der Oberkante liegt, ist die oberste. Unter dem
Grundwasserspiegel wiegt der Boden gesättigt, γ_g; das Wasser unter der
Sohle hebt für sich ([[opencivil.stuetzmauer.kraefte|.kraefte]]).


## EINHEITEN

Längen in m, Raumlasten in kN/m³, Kräfte in kN/m, Winkel in Grad – blanke
Zahlen, wie beim Erddruck ([[opencivil.erddruck.wand]]).

## Inhalt

### Bauart

```python
class Bauart(Wahl)
```

Womit die Mauer den Boden hält.

- `WINKEL = ('winkel', T('Winkelstützmauer'), T('Eine bewehrte Wand auf einer Fus…`
- `GEWICHT = ('gewicht', T('Schwergewichtsmauer'), T('Eine dicke Mauer aus unbeweh…`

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

### Form

```python
class Form(ABC)
```

Was die Rechnung an der Sohle von jeder Bauart braucht – siehe Dateikopf.

- `VORN: str` – Wie der Boden heisst, der vorn auf ihr liegt.
- `H: float` – Von der Sohle bis zur Oberkante, in m.
- `B: float` – Die Breite der Sohle.
- `l_H: float` – Wie weit hinter der Mauer Boden auf ihrer Fussplatte liegt – null ohne Platte.
- `x_R: float` – Die Rückseite an der Oberkante, ab der Vorderkante der Sohle.
- `x_kopf: float` – Die Mitte der Mauer an ihrer Oberkante: dort greift eine Last am Kopf an.
- `h_W: float` – Wie hoch die Wand ist: von der Oberkante bis zur Fussplatte, ohne Platte bis zur Sohle.
- `alpha: float` – Die Neigung der Fläche, auf die der Erddruck wirkt, in Grad, wie beim Erddruck gezählt.

#### Form.vorderseite

```python
@abstractmethod
def vorderseite(self, z: float) -> float
```

Wo die Vorderseite in der Tiefe z liegt.

#### Form.druckflaeche

```python
@abstractmethod
def druckflaeche(self, z: float) -> float
```

Wo die Fläche, auf die der Erddruck wirkt, in der Tiefe z liegt.

#### Form.beton

```python
@abstractmethod
def beton(self, gamma: float) -> List[Koerper]
```

Der Beton, mit seiner Raumlast `gamma`.

#### Form.pruefen

```python
@abstractmethod
def pruefen(self) -> List[str]
```

Was an den Massen nicht stimmt, je ein Satz.

### Winkelform

```python
@dataclass(frozen=True)
class Winkelform(Form)
```

Die Masse einer Winkelstützmauer. Der Erddruck wirkt am Ende ihrer Fussplatte.

- `VORN = T('Boden auf der Fussplatte vorn')`
- `H: float` – Von der Sohle bis zur Oberkante, in m.
- `d_o: float` – Dicke der Wand oben.
- `d_u: float` – Dicke der Wand unten, an der Fussplatte.
- `h_F: float` – Dicke der Fussplatte.
- `l_V: float` – Wie weit die Fussplatte vor die Wand reicht.
- `l_H: float` – Wie weit sie hinter die Wand reicht.

#### Winkelform.B

```python
@property
def B(self) -> float
```

Die Breite der Sohle.

#### Winkelform.h_W

```python
@property
def h_W(self) -> float
```

Die Höhe der Wand über der Fussplatte.

#### Winkelform.x_R

```python
@property
def x_R(self) -> float
```

Die Rückseite der Wand, ab der Vorderkante der Sohle.

#### Winkelform.x_kopf

```python
@property
def x_kopf(self) -> float
```

Die Mitte der Wand an ihrer Oberkante: dort greift eine Last am Kopf an.

#### Winkelform.dicke

```python
def dicke(self, z: float) -> float
```

Die Dicke der Wand in der Tiefe z.

#### Winkelform.alpha

```python
@property
def alpha(self) -> float
```

#### Winkelform.vorderseite

```python
def vorderseite(self, z: float) -> float
```

#### Winkelform.druckflaeche

```python
def druckflaeche(self, z: float) -> float
```

#### Winkelform.beton

```python
def beton(self, gamma: float) -> List[Koerper]
```

Wand und Fussplatte.

#### Winkelform.pruefen

```python
def pruefen(self) -> List[str]
```

### Gewichtsform

```python
@dataclass(frozen=True)
class Gewichtsform(Form)
```

Die Masse einer Schwergewichtsmauer. Der Erddruck wirkt auf ihre Rückseite.

- `VORN = T('Boden auf der Vorderseite')`
- `H: float`
- `d_o: float` – Die Breite oben.
- `a_V: float` – Wie weit die Vorderseite unten weiter nach vorn reicht als oben.
- `a_H: float` – Wie weit die Rückseite unten weiter nach hinten reicht als oben – negativ: weniger weit.

#### Gewichtsform.B

```python
@property
def B(self) -> float
```

#### Gewichtsform.l_H

```python
@property
def l_H(self) -> float
```

#### Gewichtsform.x_R

```python
@property
def x_R(self) -> float
```

#### Gewichtsform.x_kopf

```python
@property
def x_kopf(self) -> float
```

#### Gewichtsform.h_W

```python
@property
def h_W(self) -> float
```

#### Gewichtsform.alpha

```python
@property
def alpha(self) -> float
```

#### Gewichtsform.vorderseite

```python
def vorderseite(self, z: float) -> float
```

#### Gewichtsform.druckflaeche

```python
def druckflaeche(self, z: float) -> float
```

#### Gewichtsform.bis

```python
def bis(self, z: float) -> 'Gewichtsform'
```

Die Mauer über der Tiefe `z`: wieder eine Schwergewichtsmauer, ihre Sohle ist die Fuge.

#### Gewichtsform.beton

```python
def beton(self, gamma: float) -> List[Koerper]
```

#### Gewichtsform.pruefen

```python
def pruefen(self) -> List[str]
```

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

Der Boden über der Sohle vor der Wand, vom Gelände vorn an: auf der
Fussplatte und auf einer geneigten Vorderseite – keiner, wo beides nur
bis ans Gelände reicht. `t_w` ist der Spiegel vorn, ab der Oberkante der
Mauer.

### last_vorn

```python
def last_vorn(form: Winkelform, schichten: Sequence[Schicht], t: float, t_w: float) -> float
```

Was der Boden vorn je m² auf die Fussplatte drückt. Über einer geneigten
Vorderseite liegt dazu ein Keil auf der Wand: er gehört nicht hierher.


## Konstanten

- `TOLERANZ = 1e-09` – Wie nah zwei Längen beieinander liegen dürfen, um als dieselbe zu gelten, in m.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.erddruck.wand]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.kraefte]]
- [[opencivil.stuetzmauer.schnitte]]
- [[opencivil.stuetzmauer.uebersicht]]
- [[opencivil.web.stuetzmauerdaten]]
