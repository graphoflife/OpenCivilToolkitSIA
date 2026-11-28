---
erzeugt: 6ac912dd69cf
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/lamellen.py
> ein Gleitkörper, in Lamellen geteilt.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/lamellen.py)

## VERANTWORTUNG

Was ein Gleitkreis aus der Böschung schneidet ([[opencivil.boeschung.lamellen#gleitkoerper|gleitkoerper]]): den
Gleitkörper zwischen dem unteren Bogen des Kreises und dem Gelände, geteilt
in senkrechte Lamellen ([[opencivil.boeschung.lamellen#Lamelle|Lamelle]]), je mit dem Gewicht ihres Bodens,
der Last darauf, der Neigung der Gleitfläche, der Schicht und dem
Porenwasserdruck an ihrer Sohle – dazu, was das Wasser über dem Gelände an
den Enden waagrecht gegen ihn drückt ([[opencivil.boeschung.lamellen#Wasserdruck|Wasserdruck]]). Schneidet der
Kreis keinen Gleitkörper, sagt ein Satzteil, warum. Was die Verfahren daraus
rechnen, steht in [[opencivil.boeschung.verfahren|verfahren]].


## WANN EIN KREIS EINEN GLEITKÖRPER SCHNEIDET

Der Gleitkörper liegt über dem unteren Halbkreis und unter dem Gelände, in
einem Stück. Schneidet der Kreis das Gelände nirgends oder an mehr als zwei
Stellen, gibt es keinen; ebenso, wenn das Gelände dort, wo der Halbkreis
endet, noch über ihm liegt – der Körper wäre oben offen –, oder wenn er
über den Rand des Schnitts hinaus reicht. Dass der obere Halbkreis nie
zählt, ist nach Vorgabe, nicht nachgeschlagen: eine Gleitfläche, die über
den Mittelpunkt stiege, liefe gegen die Drehung.


## DIE RICHTUNG

Der Gleitkörper dreht sich um den Mittelpunkt, dorthin, wohin ihn sein
Gewicht und das Wasser an seinen Enden treiben. α ist die Neigung der
Gleitfläche, positiv, wo sie in Richtung der Bewegung abfällt: sin α =
(x − x_M)/R für einen Körper, der nach links rutscht, mit umgekehrtem
Vorzeichen nach rechts – wie im Buch, Bild 9.1.6 und Tabelle 17.16.


## DIE LAMELLEN

Ihre Grenzen liegen an jeder Stelle, an der eine Linie knickt, zwei sich
kreuzen oder der Kreis eine schneidet: dazwischen ist jede Linie gerade,
und die Mitte steht für die ganze Lamelle. Wo ein Abschnitt breiter ist als
ein Zwanzigstel des Gleitkörpers ([[opencivil.boeschung.lamellen#Konstanten|LAMELLEN]]), teilen weitere Grenzen
ihn gleichmässig; Stellen, die näher als ein Zehntel davon beisammen
liegen, sind eine – nach Vorgabe, nicht nachgeschlagen: das Buch teilt, wo
sich die Randbedingungen ändern, und hält eine allzu feine Teilung für
sinnlos (Kap. 9.1.3).


## DAS WASSER

Unter dem Grundwasserspiegel wiegt der Boden γ_g, und an der Sohle drückt
das Porenwasser mit u = γ_w · (y_w − y), aus der lotrechten Tiefe unter dem
Spiegel – nach Vorgabe, nicht nachgeschlagen: strömt das Wasser, ist u
kleiner (Kap. 9.1.4 des Buches, mit cos² β), die Zahl liegt also auf der
sicheren Seite. Steht der Spiegel über dem Gelände, liegt das Wasser als
Last auf den Lamellen, und an jedem Ende des Gleitkörpers, über dem es
steht, drückt es waagrecht mit ½ · γ_w · (y_w − y)² gegen ihn, von der
Gleitfläche bis zum Spiegel: totale Gewichte mit absoluten
Porenwasserdrücken, wie in Kap. 9.1.4.


## EINHEITEN

Orte in m, Gewichte und Kräfte in kN je m Böschung, Drücke in kPa, Winkel
im Bogenmass.

## Inhalt

### Lamelle

```python
class Lamelle(NamedTuple)
```

Eine Lamelle des Gleitkörpers, gerechnet in ihrer Mitte – ein Tupel
statt einer Datenklasse: die Suche legt Hunderttausende an.

- `x: float` – Wo ihre Mitte liegt, in m.
- `b: float` – Ihre Breite Δx, in m.
- `y: float` – Wo die Gleitfläche in ihrer Mitte liegt, in m.
- `h: float` – Wie hoch der Boden über der Gleitfläche steht, in ihrer Mitte, in m.
- `alpha: float` – Die Neigung der Gleitfläche, im Bogenmass – positiv, wo sie in Richtung der Bewegung abfällt.
- `G: float` – Das Gewicht des Bodens in ihr, in kN/m.
- `V: float` – Die Last auf ihr, in kN/m: das Wasser über dem Gelände.
- `u: float` – Der Porenwasserdruck an ihrer Sohle, in kPa.
- `schicht: Schicht` – Die Schicht an ihrer Sohle: ihr Boden trägt.

### Wasserdruck

```python
@dataclass(frozen=True)
class Wasserdruck
```

Das Wasser über dem Gelände, das an einem Ende waagrecht gegen den Gleitkörper drückt.

- `x: float` – An welchem Ende, in m.
- `H: float` – Wie stark, in kN/m.
- `y: float` – Wo es angreift, in m: ein Drittel seiner Höhe über der Gleitfläche.
- `a: float` – Sein Hebelarm um den Mittelpunkt, in m, mit Vorzeichen: positiv, wo es den Körper in seine Richtung dreht – `H · a / R` zählt zu den treibenden Kräften.

### Gleitkoerper

```python
@dataclass(frozen=True)
class Gleitkoerper
```

Was ein Gleitkreis aus der Böschung schneidet, in Lamellen.

- `kreis: Gleitkreis`
- `lamellen: Tuple[Lamelle, ...]`
- `richtung: int` – Wohin er rutscht: -1 nach links, +1 nach rechts.
- `ein: Punkt` – Wo die Gleitfläche links aus dem Gelände tritt, in m.
- `aus: Punkt` – Wo rechts.
- `wasserdruecke: Tuple[Wasserdruck, ...] = ()`

### bogen

```python
def bogen(kreis: Gleitkreis, x: float) -> float
```

Wo der untere Halbkreis bei `x` liegt, in m.

### gleitkoerper

```python
def gleitkoerper(b: Boeschung, kreis: Gleitkreis, gamma_w: float=0.0) -> Union[Gleitkoerper, str]
```

Der Gleitkörper, den `kreis` aus der Böschung `b` schneidet – oder,
warum es keinen gibt, als Satzteil. `gamma_w` in kN/m³ zählt nur am
Grundwasser. `b` muss gezeichnet sein: ihre Linien lassen sich lesen.

### _schnitte

```python
def _schnitte(xa: float, ya: float, k: float, kreis: Gleitkreis) -> List[float]
```

Wo die Gerade durch (xa, ya) mit der Steigung k den Kreis schneidet: x, in m.

### _bereich

```python
def _bereich(b: Boeschung, kreis: Gleitkreis) -> Union[Tuple[float, float], str]
```

Von wo bis wo das Gelände über dem unteren Halbkreis liegt, in m – oder,
warum es keinen Gleitkörper gibt. Auf jeder geraden Strecke des Geländes
wechselt das nur, wo sie den Kreis schneidet oder die Höhe des
Mittelpunkts kreuzt: dazwischen sagt die Mitte, wie es steht.

### _grenzen

```python
def _grenzen(b: Boeschung, kreis: Gleitkreis, xa: float, xb: float) -> List[float]
```

Die Grenzen der Lamellen von `xa` bis `xb` – siehe Dateikopf.

### _roh

```python
def _roh(b: Boeschung, kreis: Gleitkreis, x0: float, x1: float, gamma_w: float) -> Tuple[float, float, float, float, float, float, float, Schicht]
```

Eine Lamelle von `x0` bis `x1`, noch ohne Neigung – die hängt an der
Richtung des ganzen Körpers: Mitte, Breite, Gleitfläche, Höhe, G, V, u
und die Schicht an der Sohle.


## Konstanten

- `LAMELLEN = 20` – In wie viele Lamellen der Gleitkörper mindestens geteilt wird – siehe Dateikopf.
- `KEIN_SCHNITT = 'schneidet das Gelände nicht'` – Warum ein Kreis keinen Gleitkörper schneidet – je ein Satzteil hinter «Der Gleitkreis G1».
- `MEHRFACH = 'schneidet das Gelände an mehr als zwei Stellen – der Gleitkörper zer…`
- `OFFEN = 'tritt höher als sein Mittelpunkt aus dem Gelände – der Mittelpunkt m…`
- `RAND = 'reicht über den Rand des Schnitts hinaus'`

## Braucht

- [[opencivil.boeschung.modell]]

## Gebraucht von

- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.suche]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.boeschung.werk]]
- [[opencivil.web.boeschungsdaten]]
