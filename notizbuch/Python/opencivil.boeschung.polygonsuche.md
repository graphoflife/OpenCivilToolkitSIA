---
erzeugt: ff5e407dc0e1
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/polygonsuche.py
> vom gefundenen Kreis zu einem ungünstigeren Gleitpolygon.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/polygonsuche.py)

## VERANTWORTUNG

Vom Gleitkörper des Kreises aus, den ein Suchraster fand, ein Gleitpolygon,
das nach Janbu ungünstiger ist ([[opencivil.boeschung.polygonsuche#polygon_suchen|polygon_suchen]]): in geschichtetem
Boden lässt SIA 267:2013, 14.4.3.4 Kreise allein nicht gelten (Plan vom
2026-11-27).


## DER START

nach Vorgabe, nicht nachgeschlagen
Ein Polygonzug durch die Enden des Kreises im Gelände und sechs Punkte auf
seinem Bogen dazwischen, gleich weit auseinander ([[opencivil.boeschung.polygonsuche#Konstanten|ECKEN]]).


## DIE SUCHE

nach Vorgabe, nicht nachgeschlagen
Der Simplex der Kreissuche ([[opencivil.boeschung.suche#kleinstes|kleinstes]])
verschiebt beide Enden längs des Geländes und die Punkte dazwischen
lotrecht; diese bleiben gleich weit auseinander. Er beginnt je um ein
Zehntel der Länge des Gleitkörpers neben dem Start, die Punkte um ein
Zwanzigstel, und rechnet höchstens [[opencivil.boeschung.polygonsuche#Konstanten|HOECHSTENS]] Polygonzüge. Einer
zählt wie ein Kreis – mit einem Gleitkörper, mindestens t_min tief, nicht
zur Hälfte oder mehr in einem ausgeschlossenen – und nur, wo er nach
unten gewölbt bleibt wie der Kreis: seine Neigung nimmt von links nach
rechts nie ab. Ein Knick nach oben gäbe einen Körper, der sich nicht als
Ganzes bewegen kann.


## EINHEITEN

Orte in m.

## Inhalt

### Polygonsuche

```python
@dataclass
class Polygonsuche
```

Was die Polygonsuche fand: von welchem Polygonzug sie ausging und wohin sie kam.

- `start: Linie` – Der Polygonzug durch den Kreis – siehe Dateikopf.
- `F_start: Optional[float]` – F des Starts nach Janbu – ∞, wo nichts treibt; None, wo er nicht zählt.
- `grund_start: str` – Warum der Start nicht zählt, als Satzteil – leer, wo er zählt.
- `gefunden: Linie`
- `F: float`
- `gerechnet: int` – Wie viele Polygonzüge sie rechnete, den Start mitgezählt.
- `zaehlt: bool` – Ob der gefundene zählt – keiner tut es nur, wo schon der Start nicht zählt und kein anderer.

#### Polygonsuche.angehalten

```python
@property
def angehalten(self) -> bool
```

Ob sie bei [[opencivil.boeschung.polygonsuche#Konstanten|HOECHSTENS]] anhielt, ehe der Simplex sich zusammenzog.

### polygon_suchen

```python
def polygon_suchen(rechner: Rechner, koerper: Gleitkoerper, name: str, t_min: float, aussen: Sequence[Gleitkoerper]) -> Polygonsuche
```

Vom Gleitkörper `koerper` eines Kreises aus das ungünstigste
Gleitpolygon nach Janbu, gerechnet wie jeder Gleitkörper des
`rechner` – siehe Dateikopf. `name` gibt dem Polygonzug den Namen,
`aussen` sind die Gleitkörper der ausgeschlossenen Kreise.

### _grund

```python
def _grund(bewerten: Bewertung) -> str
```

Warum der Start nicht zählt, als Satzteil – die Bewertung zählt jeden Grund.

### _innen

```python
def _innen(xa: float, xb: float) -> List[float]
```

Wo die Punkte zwischen den Enden liegen: gleich weit auseinander, in m.

### _zug

```python
def _zug(b: Boeschung, name: str, p: Sequence[float]) -> Optional[Linie]
```

Der Polygonzug zu den Zahlen `p` der Suche: x seiner Enden, die auf dem
Gelände liegen, und y der Punkte dazwischen – None, wo ein Ende neben
dem Schnitt liegt oder das rechte nicht rechts vom linken.

### _gewoelbt

```python
def _gewoelbt(zug: Linie) -> bool
```

Ob der Zug nach unten gewölbt ist: seine Neigung nimmt von links nach rechts nie ab.


## Konstanten

- `ECKEN = 6` – Wie viele Punkte das Gleitpolygon zwischen seinen Enden hat – siehe Dateikopf.
- `HOECHSTENS = 1500` – Wie viele Polygonzüge die Suche höchstens rechnet: im Hang des Prüfprojekts hielte sie nach 1935 von selbst an, F nur 0.01 % tiefer.

## Braucht

- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.rechner]]
- [[opencivil.boeschung.suche]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.werk]]
