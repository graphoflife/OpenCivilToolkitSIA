---
erzeugt: ee3d9da3c251
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/raumbild.py
> woraus die drehbare Ansicht einer Verbindung besteht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/raumbild.py)

## VERANTWORTUNG

Wie [[opencivil.verbindungen.zeichnung]] für die ebenen Bilder die Wörter
für das räumliche: Prismen und runde oder eckige Stifte, je mit ihrer Rolle.
Die Oberfläche zeichnet und dreht sie und kennt keine Art. Löcher haben die
Körper keine: eine Schraube steckt im Blech, und das sieht gleich aus.


## EINHEITEN UND ACHSEN

mm; x wie in der Ansicht nach rechts, z nach oben, y vom Betrachter der
Ansicht weg. Ein waagrechter Schnitt der ebenen Bilder zeigt darum x und y.

## Inhalt

### rechteck

```python
def rechteck(a: Spanne, b: Spanne) -> List[Punkt]
```

### zwischen

```python
def zwischen(umriss: Sequence[Punkt], unten: float, oben: float) -> List[Punkt]
```

Der Teil eines Umrisses, dessen zweite Koordinate zwischen `unten` und `oben` liegt.

### Raumbild

```python
@dataclass
class Raumbild
```

Die Körper einer Verbindung.

- `koerper: List[Dict[str, Any]] = field(default_factory=list)`

#### Raumbild.prisma

```python
def prisma(self, rolle: Rolle, grund: Sequence[Ort], weg: Ort) -> None
```

Eine Fläche, wo immer sie im Raum liegt, und wohin sie sich streckt.

#### Raumbild.quer

```python
def quer(self, rolle: Rolle, xz: Sequence[Punkt], y: Spanne) -> None
```

Eine Fläche der Ansicht, quer durch das Bild.

#### Raumbild.laengs

```python
def laengs(self, rolle: Rolle, yz: Sequence[Punkt], x: Spanne) -> None
```

Ein Querschnitt, längs x.

#### Raumbild.hoch

```python
def hoch(self, rolle: Rolle, xy: Sequence[Punkt], z: Spanne) -> None
```

Ein Grundriss, in die Höhe.

#### Raumbild.quader

```python
def quader(self, rolle: Rolle, x: Spanne, y: Spanne, z: Spanne) -> None
```

#### Raumbild.stift

```python
def stift(self, von: Ort, bis: Ort, d: float, ecken: int=0) -> None
```

Ein runder Stab – mit `ecken` ein Vieleck, `d` über Eck.

#### Raumbild.schraube

```python
def schraube(self, von: Ort, bis: Ort, d: float) -> None
```

Eine Schraube, die von `von` bis `bis` klemmt, aussen Kopf und Mutter.

#### Raumbild.nagel

```python
def nagel(self, spitze: Ort, kopf: Ort, d: float) -> None
```

Ein Nagel mit seinem Kopf aussen auf dem, was er hält.

#### Raumbild.naht

```python
def naht(self, ecke: Ort, laengs: Ort, erster: Ort, zweiter: Ort) -> None
```

Eine Kehlnaht: von `ecke` aus ihre zwei Schenkel, und wohin sie läuft.

#### Raumbild.als_liste

```python
def als_liste(self) -> List[Dict[str, Any]]
```

Für die Oberfläche: auf einen Tausendstel Millimeter, mehr sieht niemand.

#### Raumbild.aufrecht

```python
def aufrecht(self) -> 'Raumbild'
```

Dasselbe, gekippt: was längs x lag, steht.


## Konstanten

- `UEBER_ECK = 2.0 / math.sqrt(3.0)` – Ein Sechskant, über seine Ecken statt über seine Flächen gemessen.

## Braucht

- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.arten.ankerplatte_bild]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.arten.betonauflager_bild]]
- [[opencivil.verbindungen.arten.blechform_bild]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.druck_bild]]
- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.einspannung_bild]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.fahnenblech_bild]]
- [[opencivil.verbindungen.arten.formteil_bild]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.freierknoten_bild]]
- [[opencivil.verbindungen.arten.fuge]]
- [[opencivil.verbindungen.arten.fuge_bild]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.gewinde_bild]]
- [[opencivil.verbindungen.arten.holz_beton_bild]]
- [[opencivil.verbindungen.arten.holz_bild]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.knotenblech_bild]]
- [[opencivil.verbindungen.arten.koecher]]
- [[opencivil.verbindungen.arten.koecher_bild]]
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.arten.konsole_bild]]
- [[opencivil.verbindungen.arten.kreuz_bild]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.nagelstoss]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.profilstoss_bild]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.rahmenknoten_bild]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.rohr_bild]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.arten.schwelle]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.arten.stahlauflager_bild]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.arten.stahlknoten_bild]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stirnplatte_bild]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.arten.stuetzenfuss_bild]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
- [[opencivil.verbindungen.arten.versatz]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.arten.winkelanschluss_bild]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
