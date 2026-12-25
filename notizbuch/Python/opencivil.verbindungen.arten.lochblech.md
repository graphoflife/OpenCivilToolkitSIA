---
erzeugt: ce1802460ff9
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
class Form(Blechende)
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

#### Form.mindest

```python
@property
def mindest(self) -> Holzabstaende
```

#### Form.abstandstabelle

```python
@property
def abstandstabelle(self) -> str
```

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Dazu, ob Nagel, Loch und Holz zusammenpassen, und die grössten Abstände.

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

### Genagelt

```python
class Genagelt(HolzAnBlech)
```

Ein Holz zwischen zwei Lochblechen.

- `WAS = T('Lochbleche')`
- `WAHLEN = (*HolzAnBlech.WAHLEN, 'bohrung')`
- `VORGABEN = (*VORGABEN_NAEGEL, *VORGABEN_ANSCHLUSS)`
- `FORM = Form`
- `MASSE = (*HolzAnBlech.MASSE, 'l')`
- `NACHWEISE = (*am_holz.NACHWEISE, am_blech.Lochleibung, am_blech.Lochriss, am_blec…`
- `groesse: Nagelgroesse`
- `bohrung: Bohrung`

#### Genagelt.beiwerte_anmelden

```python
def beiwerte_anmelden(self) -> None
```

#### Genagelt.lagen_schreiben

```python
def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Genagelt.annahme

```python
def annahme(self) -> str
```

#### Genagelt.steifigkeitstabelle

```python
@property
def steifigkeitstabelle(self) -> str
```

#### Genagelt.je_fuge_schreiben

```python
def je_fuge_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> Wert
```

Vorgebohrt wie ein Stabdübel (6.4.3.1.4), sonst nach Tabelle 25.


## Konstanten

- `VORGABEN_NAEGEL = (Gruppe(T('Nägel'), _naegel), Gruppe(T('Abstände der Nägel'), _abstae…` – Die Zahlen der Nägel.
- `VORGABEN_ANSCHLUSS = (Gruppe(T('Holz'), holzfelder, nach=('lage', 'verstaerkung')), Gruppe…` – Die Zahlen des Holzes und der Bleche.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.holz_bild]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.mittel.nagel]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_nagel]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.holz_bild]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Verschiebungsmodul eines Nagels, Stahl–Holz]] · `Genagelt.je_fuge_schreiben`
