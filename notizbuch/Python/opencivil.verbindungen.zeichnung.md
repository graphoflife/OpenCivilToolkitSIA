---
erzeugt: 8fa97660cdbd
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/zeichnung.py
> woraus das Bild einer Verbindung besteht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/zeichnung.py)

## VERANTWORTUNG

Die Wörter, in denen eine Art ([[opencivil.verbindungen.arten]]) ihr Bild
beschreibt: eine Ansicht ([[opencivil.verbindungen.zeichnung#Sicht|Sicht]]) aus Flächen, Kreisen und Linien,
jede mit ihrer Rolle, und aus Massen. Die Oberfläche kennt nur diese Wörter
und keine Art; eine neue Art braucht so kein neues Bild in JavaScript.


## EINHEITEN UND ACHSEN

mm; x nach rechts, die zweite Achse nach oben. Alle Sichten eines Bilds
stehen im selben Massstab untereinander und teilen x.

## Inhalt

### umriss

```python
def umriss(name: str, x: float, y: float, drehung: int=0) -> List[Punkt]
```

Der Umriss eines Profils, seine Mitte bei (x, y) – um 90° gedreht liegt der Steg längs x.

### Rolle

```python
class Rolle(Enum)
```

Was ein Teil des Bilds ist – danach färbt ihn die Oberfläche.

- `TRAGEND = 'tragend'`
- `TRAEGER = 'traeger'`
- `BLECH = 'blech'`
- `HOLZ = 'holz'`
- `LASCHE = 'lasche'` – Ein zweites Holz, das vor dem ersten liegt.
- `SCHLITZ = 'schlitz'`
- `BETON = 'beton'`
- `MOERTEL = 'moertel'`
- `WIRKSAM = 'wirksam'` – Die Fläche, die unter einer Platte wirklich drückt.
- `NAHT = 'naht'`
- `SCHRAUBE = 'schraube'` – Auch ein Stabdübel.
- `KANTE = 'kante'`
- `VERDECKT = 'verdeckt'`
- `ACHSE = 'achse'`

### Mass

```python
@dataclass(frozen=True)
class Mass
```

Eine Masslinie von `von` nach `bis` in der Stufe `stufe` ausserhalb
der Sicht, waagrecht darunter oder lotrecht rechts daneben. `mindestens`
ist gesetzt, wo das Mass kleiner ist als erlaubt: dann steht es rot.

- `zeichen: str`
- `von: float`
- `bis: float`
- `lotrecht: bool`
- `stufe: int = 0`
- `mindestens: Optional[float] = None`

#### Mass.als_dict

```python
def als_dict(self) -> Dict[str, Any]
```

### Sicht

```python
@dataclass
class Sicht
```

Eine Ansicht oder ein Schnitt; was zuerst kommt, liegt zuunterst.

- `titel: str`
- `teile: List[Dict[str, Any]] = field(default_factory=list)`
- `masse: List[Mass] = field(default_factory=list)`
- `vom_tragenden: int = 0` – Wie viele der ersten Teile das tragende Bauteil sind – an einem Knoten zeichnet sie nur einer.

#### Sicht.flaeche

```python
def flaeche(self, rolle: Rolle, punkte: Sequence[Punkt]) -> None
```

#### Sicht.rechteck

```python
def rechteck(self, rolle: Rolle, x: Punkt, y: Punkt) -> None
```

#### Sicht.linie

```python
def linie(self, rolle: Rolle, *punkte: Punkt) -> None
```

#### Sicht.kreis

```python
def kreis(self, rolle: Rolle, mitte: Punkt, r: float) -> None
```

#### Sicht.aufrecht

```python
def aufrecht(self) -> 'Sicht'
```

Dieselbe Sicht, gekippt: was waagrecht lag, steht.

#### Sicht.als_dict

```python
def als_dict(self) -> Dict[str, Any]
```

Für die Oberfläche, mit dem Rahmen um alle Teile.


## Braucht

- [[opencivil.stahlprofile.lage]]

## Gebraucht von

- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.arten.ankerplatte_bild]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.arten.betonauflager_bild]]
- [[opencivil.verbindungen.arten.blechform]]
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
- [[opencivil.verbindungen.raumbild]]
