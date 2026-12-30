---
erzeugt: c364b0f30773
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/nagelstoss.py
> zwei Hölzer, mit genagelten Laschen gestossen.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/nagelstoss.py)

## VERANTWORTUNG

Derselbe Stoss wie in [[opencivil.verbindungen.arten.laschenstoss|.laschenstoss]], mit denselben Laschen und
Kräften, aber genagelt: von beiden Seiten je ein Nagel durch die Lasche in den
Stab. Was genagelte Verbindungen gemeinsam haben, steht in [[opencivil.verbindungen.arten.genagelt|.genagelt]].


## WAS DICK GENUG IST

Jedes Holz hat eine Mindestdicke, und eine Lasche trägt erst ab 9 Durchmessern
voll (SIA 265:2012, Tabellen 23 und 28).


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
class Form(GenagelteForm, laschenstoss.Form)
```

Die Masse einer Seite des Stosses in m.

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.nagelstoss#Nagelstoss|Nagelstoss.WAHLEN]]) und je Feld seiner Zahl in SI.

#### Form.eindringung

```python
@property
def eindringung(self) -> Optional[float]
```

#### Form.duennstes

```python
@property
def duennstes(self) -> float
```

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

#### Form.bausteine

```python
def bausteine(self, holzart: Callable[[str], Holzart]) -> Bausteine
```

Dieselben Hölzer: in jeder Lasche stecken die Nägel einer Seite, im Stab die beider.

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Ansicht und Schnitt der einen Seite.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Nagelstoss

```python
class Nagelstoss(MitNaegeln, Holzverbindung)
```

Ein Stab zwischen zwei genagelten Laschen – `stoffe` wie beim Laschenstoss.

- `WAS = T('Genagelte Laschen')`
- `HILFE = HILFE`
- `WAHLEN = (*Holzverbindung.WAHLEN, 'bohrung', 'nagelart')`
- `VORGABEN = (*VORGABEN_NAEGEL, *VORGABEN_ANSCHLUSS)`
- `FORM = Form`
- `MASSE = (*Holzverbindung.MASSE, 't_L', 'l')`
- `NACHWEISE = am_holz.NACHWEISE`
- `HEBELARM = T('Hebelarm von der Mitte des Stosses zu den Nägeln')`
- `STEIFIGKEIT = laschenstoss.Laschenstoss.STEIFIGKEIT`
- `STELLEN_D = 1`
- `nagelart: Nagelart`

#### Nagelstoss.lagen_schreiben

```python
def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Nagelstoss.annahme

```python
def annahme(self) -> str
```

#### Nagelstoss.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `STUFE = 5.0` – Worauf die üblichen Abstände der Nägel untereinander aufgerundet sind, mm (nach Vorgabe).
- `VORGABEN_NAEGEL = (Gruppe(T('Nägel'), nagelfelder), Gruppe(T('Abstände der Nägel'), _ab…` – Die Zahlen der Nägel.
- `VORGABEN_ANSCHLUSS = laschenstoss.VORGABEN_ANSCHLUSS` – Die Zahlen des Stabs und der Laschen.
- `HILFE = {'holz': {'zeilen': [[T('Mitte des Stosses'), T('dort gelten V, N und…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.material.holz]]
- [[opencivil.verbindungen.arten.genagelt]]
- [[opencivil.verbindungen.arten.holz_bild]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.mittel.nagel]]
- [[opencivil.verbindungen.nachweise_nagel]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.web.verbindungsdaten]]
