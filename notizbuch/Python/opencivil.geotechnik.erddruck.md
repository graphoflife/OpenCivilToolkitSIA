---
erzeugt: b62a07bb4f07
art: modul
tags: [modul]
---
> [!abstract] opencivil/geotechnik/erddruck.py
> die Regeln des Erddrucks auf eine Wand.
> Paket [[opencivil.geotechnik]] · [Quelltext](../../opencivil/geotechnik/erddruck.py)

## VERANTWORTUNG

Die Beiwerte des Erddrucks und ihre Grenzen, für jede App dieselben: der
aktive Erddruck und der Erdwiderstand nach Coulomb mit ebener Gleitfläche,
für eine geneigte Wand, geneigtes Gelände und Wandreibung (Kap. 9.3.13,
[[opencivil.geotechnik.erddruck#aktiv|aktiv]], [[opencivil.geotechnik.erddruck#passiv|passiv]]); ihre Komponenten ([[opencivil.geotechnik.erddruck#Beiwert|Beiwert]]); der
Ruhedruckbeiwert, auch für geneigtes Gelände (SIA 261:2020, Gl. (5),
[[opencivil.geotechnik.erddruck#ruhe|ruhe]]); die Wandreibungswinkel, wo die Wand rau ist (SIA 267:2013,
Gl. (74) bis (76)); das Glied der Kohäsion (SIA 261:2020, Gl. (3), (6));
die Neigung der ebenen Gleitfläche, wo der Keil den grössten aktiven oder
den kleinsten passiven Erddruck gibt (Kap. 14.5, [[opencivil.geotechnik.erddruck#gleitwinkel|gleitwinkel]]); und
zum Vergleich der Erdwiderstand nach Caquot-Kérisel mit gekrümmter
Gleitfläche aus Tabelle 10.6 ([[opencivil.geotechnik.erddruck#caquot_kerisel|caquot_kerisel]]). Rankine ist der
Sonderfall α = β = δ = 0.

Pfahl und Böschung rechnen ihren Erddruck noch selbst, nach Rankine
([[opencivil.pfahl.erdwiderstand]]); sie stellen später hierher um.


## VORZEICHEN (Kap. 9.3.13, Bild 9.3.12 und 9.3.13)

α ist die Neigung der Wand gegen die Lotrechte, positiv, wo ihr Kopf über
den Boden hängt; β die Neigung des Geländes, positiv, wo es von der Wand
weg steigt; δ der Winkel zwischen dem Erddruck und der Normalen der Wand,
positiv, wo der Boden an der Wand absinkt – beim aktiven Erddruck –,
negativ, wo er aufsteigt – beim passiven. ϑ ist die Neigung der
Gleitfläche gegen die Waagrechte.


## EIN BEIWERT

K gilt je Einheit der lotrechten Höhe: E = ½ · γ · H² · K, e = γ · z · K.
Der Erddruck wirkt unter δ zur Normalen der Wand, also unter δ − α zur
Waagrechten: K_h = K · cos(δ − α), K_v = K · sin(δ − α), K_v positiv, wo
der Boden die Wand nach unten zieht.


## UNDRAINIERT

Ohne Reibung, φ = 0, mit c = s_u und totalen Spannungen (Kap. 9.3.6). Die
Formeln nach Coulomb geben dann K_h = 1 und K_v = −tan α; das Gelände geht
nicht mehr ein, darum gelten sie nur bei waagrechtem Gelände.


## QUELLE

Lang, H.-J., Huder, J., Amann, P., Puzrin, A. M.: Bodenmechanik und
Grundbau. 8. Aufl., Springer, Berlin 2007 – «Kap.» meint dieses Buch.
Dazu SIA 261:2020, 4.3, und SIA 267:2013, 12.4.


## EINHEITEN

Winkel in rad, ausser in Tabelle 10.6 (Grad, wie das Buch); Spannungen in
kN/m², Raumlasten in kN/m³, Längen in m – blanke Zahlen.

## Inhalt

### Beiwert

```python
@dataclass(frozen=True)
class Beiwert
```

Ein Erddruckbeiwert mit seiner Richtung: K unter δ zur Normalen der Wand, die um α geneigt ist.

- `K: float`
- `delta: float` – Der Wandreibungswinkel, in rad.
- `alpha: float` – Die Neigung der Wand, in rad.

#### Beiwert.h

```python
@property
def h(self) -> float
```

K_h = K · cos(δ − α): was waagrecht wirkt.

#### Beiwert.v

```python
@property
def v(self) -> float
```

K_v = K · sin(δ − α): was lotrecht wirkt, positiv nach unten an der Wand.

#### Beiwert.neigung

```python
@property
def neigung(self) -> float
```

tan(δ − α) = K_v / K_h: das Lotrechte je Waagrechtes, auch der Glieder ohne K.

### aktiv

```python
def aktiv(phi: float, delta: float, alpha: float, beta: float) -> float
```

K_a nach Coulomb (Kap. 9.3.13) – erst [[opencivil.geotechnik.erddruck#grenze_aktiv|grenze_aktiv]] fragen.

### passiv

```python
def passiv(phi: float, delta: float, alpha: float, beta: float) -> float
```

K_p nach Coulomb (Kap. 9.3.13) – erst [[opencivil.geotechnik.erddruck#grenze_passiv|grenze_passiv]] fragen.

### _wurzel_passiv

```python
def _wurzel_passiv(phi: float, delta: float, alpha: float, beta: float) -> float
```

Die Wurzel im Nenner von K_p; unter eins, wo es einen endlichen Erdwiderstand gibt.

### ruhe

```python
def ruhe(phi: float, beta: float) -> float
```

K_0 für normal konsolidierten Boden unter Gelände der Neigung β (SIA 261:2020, Gl. (5)).

### delta_aktiv

```python
def delta_aktiv(phi: float) -> float
```

Der Wandreibungswinkel des aktiven Erddrucks an einer rauen Wand: 2/3 · φ'_k (SIA 267:2013, Gl. (74)).

### delta_ruhe

```python
def delta_ruhe(beta: float) -> float
```

Der Wandreibungswinkel des Ruhedrucks an einer rauen Wand: β, parallel zum Gelände (Gl. (75)).

### delta_passiv

```python
def delta_passiv(phi: float) -> float
```

Der Wandreibungswinkel des Erdwiderstands an einer rauen Wand: −φ'_k / 2 (Gl. (76)).

### auflastfaktor

```python
def auflastfaktor(alpha: float, beta: float) -> float
```

Wie viel eine Auflast q je waagrechte Fläche des Geländes mehr drückt als
K · q: 1 / (1 − tan α · tan β). Im Keil nach Coulomb wächst ihr Anteil
am Gewicht wie das Gewicht selbst mit der Breite d des Keils, also zählt
sie bei demselben ϑ; aus dem Gleichgewicht folgt der Faktor. Für α = 0
oder β = 0 ist er eins, wie in Kap. 9.3.10.

### kohaesionsglied

```python
def kohaesionsglied(c: float, K_h: float) -> float
```

2 · c · √K_h: was die Kohäsion vom aktiven Erddruck abzieht und dem passiven zufügt (SIA 261:2020, Gl. (3), (6)).

### grenze_wand

```python
def grenze_wand(alpha: float, beta: float) -> Optional[str]
```

Ob Wand und Gelände einen Keil einschliessen, als Satz – None, wenn ja.

### grenze_aktiv

```python
def grenze_aktiv(phi: float, delta: float, alpha: float, beta: float) -> Optional[str]
```

Warum es keinen aktiven Erddruck nach Coulomb gibt, als Satz – None, wenn es ihn gibt.

### grenze_passiv

```python
def grenze_passiv(phi: float, delta: float, alpha: float, beta: float) -> Optional[str]
```

Warum es keinen Erdwiderstand nach Coulomb gibt, als Satz – None, wenn es ihn gibt.

### grenze_ruhe

```python
def grenze_ruhe(phi: float, beta: float) -> Optional[str]
```

Warum der Ruhedruckbeiwert nicht gilt, als Satz – None, wenn er gilt (SIA 261:2020, 4.3.2.4).

### keilkraft

```python
def keilkraft(phi: float, delta: float, alpha: float, beta: float, theta: float, *, aktiv: bool, gamma: float=1.0, c: float=0.0, hoehe: float=1.0) -> float
```

Der Erddruck, den ein Keil mit ebener Gleitfläche unter ϑ gibt (Kap.
14.5), ohne Auflast. Der Fuss der Wand liegt im Ursprung, ihr Kopf um
H · tan α zum Boden hin; die Gleitfläche schneidet das Gelände um d
hinter dem Kopf:

```
d = H · (1 − tan ϑ · tan α) / (tan ϑ − tan β)
G = ½ · γ · H · d · (1 − tan α · tan β)
l = (H · tan α + d) / cos ϑ
E_a = (G · sin(ϑ − φ) − c · l · cos φ) / cos(ϑ − φ − δ + α)
E_p = (G · sin(ϑ + φ) + c · l · cos φ) / cos(ϑ + φ − δ + α)
```

Im Buch steht im Nenner von l cos α statt cos ϑ, ein Druckfehler: für
α = β = 0 gäbe es H / tan ϑ, die Gleitfläche ist aber H / sin ϑ lang.

### gleitwinkel

```python
def gleitwinkel(phi: float, delta: float, alpha: float, beta: float, *, aktiv: bool) -> Optional[float]
```

Die Neigung ϑ der ebenen Gleitfläche in rad: wo der Keil den grössten
aktiven oder den kleinsten passiven Erddruck gibt (Kap. 14.5). Ohne
Kohäsion – derselbe Keil, aus dem [[opencivil.geotechnik.erddruck#aktiv|aktiv]] und [[opencivil.geotechnik.erddruck#passiv|passiv]]
kommen; ϑ hängt dann weder von γ noch von H ab. Ohne Reibung (φ = 0,
undrainiert) treibt der Keil nur über seine Kohäsion: dann zählt sie.
None, wo das Extremum am Rand läge – der Keil hätte keine Ecke.

### _kleinstes

```python
def _kleinstes(wert: Callable[[float], float], tief: float, hoch: float) -> Optional[float]
```

Wo `wert` zwischen `tief` und `hoch` am kleinsten ist – None am Rand.

### caquot_kerisel

```python
def caquot_kerisel(phi_grad: float, anteil: float) -> Optional[float]
```

K_ph nach Caquot-Kérisel aus Tabelle 10.6, für δ = −anteil · φ' –
None, wo die Tabelle nicht reicht: ausserhalb von φ' = 15° bis 45° oder
für einen Anteil, den sie nicht hat.


## Konstanten

- `KAP_COULOMB = normstelle('Kap. 9.3.13')`
- `KAP_KOHAESION = normstelle('Kap. 9.3.5, 9.3.9')`
- `KAP_UNDRAINIERT = normstelle('Kap. 9.3.6')`
- `KAP_EBENE_GLEITFLAECHE = normstelle('Kap. 9.3.8, 10.3')`
- `KAP_AUFLAST = normstelle('Kap. 9.3.10')`
- `KAP_WANDREIBUNG = normstelle('Kap. 9.3.11')`
- `KAP_SCHICHTEN = normstelle('Kap. 9.3.12, 9.3.16')`
- `KAP_TABELLE = normstelle('Kap. 10.3, Tabelle 10.6')`
- `KAP_GLEITKEIL = normstelle('Kap. 14.5')`
- `SIA_CHARAKTERISTISCH = normstelle('SIA 261:2020, 4.3.2.1, Gl. (2)')`
- `SIA_ZUGZONE = normstelle('SIA 261:2020, 4.3.2.2')`
- `SIA_AKTIV = normstelle('SIA 261:2020, 4.3.2.3, Gl. (3), (4)')`
- `SIA_RUHE = normstelle('SIA 261:2020, 4.3.2.4, Gl. (5)')`
- `SIA_PASSIV = normstelle('SIA 261:2020, 4.3.2.5, Gl. (6), (7)')`
- `SIA_WANDREIBUNG = normstelle('SIA 267:2013, 12.4.2.2, Gl. (74) bis (76)')`
- `SIA_WIDERSTAND = normstelle('SIA 267:2013, 5.3.5.5 bis 5.3.5.7, Gl. (13), (14)')`
- `MINDESTDRUCK = 5.0` – Der kleinste Erddruck, wo die Kohäsion ihn rechnerisch unter null drückte, in kN/m² (SIA 261:2020, 4.3.2.2).
- `GAMMA_M = 1.4` – Der Widerstandsbeiwert des Erdwiderstands, mit η = 1.0 (SIA 267:2013, 5.3.5.6, Gl. (14); 5.3.5.7).
- `_STUETZSTELLEN = 720` – Wie dicht die Suche nach ϑ zuerst abtastet, bevor sie im besten Abschnitt mit dem goldenen Schnitt nachsetzt.
- `_GOLDEN = (math.sqrt(5.0) - 1.0) / 2.0`
- `TABELLE_PHI = (15.0, 17.5, 20.0, 22.5, 25.0, 27.5, 30.0, 32.5, 35.0, 37.5, 40.0, 45…` – Tabelle 10.6 des Buches, für eine lotrechte Wand und waagrechtes Gelände: φ' in Grad, je Zeile K_ph nach Caquot-Kérisel mit gekrümmter Gleitfläche für δ = −1/2, −2/3 und −1 · φ'. Abgelesen; zwischen den Zeilen linear.
- `TABELLE_ANTEILE = (0.5, 2.0 / 3.0, 1.0)`
- `TABELLE_CAQUOT_KERISEL = ((1.97, 2.06, 2.13), (2.24, 2.35, 2.46), (2.56, 2.71, 2.85), (2.89, 3…`

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]

## Gebraucht von

- [[opencivil.erddruck.herleitung]]
- [[opencivil.erddruck.hilfe]]
- [[opencivil.erddruck.wand]]
- [[opencivil.erddruck.werk]]
- [[opencivil.projekt.erddruck]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.hilfe]]
- [[opencivil.stuetzmauer.kraefte]]
