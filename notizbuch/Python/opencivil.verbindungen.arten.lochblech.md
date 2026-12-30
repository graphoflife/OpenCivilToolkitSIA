---
erzeugt: 3b8340502b6c
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/lochblech.py
> ein Holz zwischen zwei Lochblechen, genagelt.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/lochblech.py)

## VERANTWORTUNG

Das Ende eines Holzes mit je einem gleichen Lochblech auf beiden Seiten und
Rillennägeln, die nur durch das Blech gehen und im Holz stecken bleiben. Jedes
Blech bekommt die Hälfte. Was es mit den Blechen aussen teilt, auch wo die
Kräfte gelten, steht in [[opencivil.verbindungen.arten.holz_an_blech|.holz_an_blech]] und [[opencivil.verbindungen.arten.holzende|.holzende]]; der Nagel
in [[opencivil.verbindungen.mittel.nagel]].


## DIE LÖCHER

Ein Lochblech hat überall Löcher, auch wo kein Nagel steckt. Jeder Schnitt und
jede Risslinie zählt sie alle: von ihrer Länge bleibt das 1 − d_0/a_L-Fache.


## EINHEITEN

SI-Basis.

## Inhalt

### Nagelabstand

```python
class Nagelabstand(Wahl)
```

Woher die Abstände der Nägel kommen.

- `REGEL = ('regel', beschriftung(T('Regelabstände')), T('Die kleinsten der SIA …`
- `EIGENE = ('eigene', beschriftung(T('Eigene Abstände')), T('Frei, ab den Mindes…`

### Form

```python
@dataclass(frozen=True)
class Form(GenagelteForm, Blechende)
```

Die Masse des Anschlusses in m.

- `stift: Nagel`
- `lagen: Nagellagen`
- `raster: float`
- `BLECH = T('Blech')`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.lochblech#Genagelt|Genagelt.WAHLEN]]) und je Feld seiner Zahl in SI.

#### Form.lochraster

```python
@property
def lochraster(self) -> Optional[float]
```

#### Form.eindringung

```python
@property
def eindringung(self) -> Optional[float]
```

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Dazu, ob die Nägel in das Lochblech passen.

#### Form.neben_dem_raster

```python
def neben_dem_raster(self) -> List[str]
```

Welche Abstände der Nägel kein Vielfaches des Lochrasters sind.

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Ansicht und Schnitt.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Genagelt

```python
class Genagelt(MitNaegeln, HolzAnBlech)
```

Ein Holz zwischen zwei Lochblechen.

- `WAS = T('Lochbleche')`
- `HILFE = HILFE`
- `WAHLEN = (*HolzAnBlech.WAHLEN, 'bohrung')`
- `VORGABEN = (*VORGABEN_NAEGEL, *VORGABEN_ANSCHLUSS)`
- `FORM = Form`
- `MASSE = (*HolzAnBlech.MASSE, 'l')`
- `NACHWEISE = (*am_holz.NACHWEISE, am_blech.Lochleibung, am_blech.Lochriss, am_blec…`

#### Genagelt.lagen_schreiben

```python
def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Genagelt.annahme

```python
def annahme(self) -> str
```

#### Genagelt.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORGABEN_NAEGEL = (Gruppe(T('Nägel'), nagelfelder), Gruppe(T('Abstände der Nägel'), _ab…` – Die Zahlen der Nägel.
- `VORGABEN_ANSCHLUSS = (Gruppe(T('Holz'), holzfelder, nach=('lage', 'verstaerkung')), Gruppe…` – Die Zahlen des Holzes und der Bleche.
- `HILFE = {'holz': hilfe.HOLZENDE, 'naegel': {'zeilen': [[T('Was'), T('Rillennä…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.verbindungen.arten.genagelt]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.holz_bild]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.mittel.nagel]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_nagel]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.holz_bild]]
- [[opencivil.web.verbindungsdaten]]
