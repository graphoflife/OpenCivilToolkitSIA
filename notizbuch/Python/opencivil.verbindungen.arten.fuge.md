---
erzeugt: f1a53b66bb24
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/fuge.py
> was Verbindungen teilen, in denen Beton an Beton betoniert ist.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/fuge.py)

## VERANTWORTUNG

Eine Betonierfuge ([[opencivil.verbindungen.arten.betonierfuge|.betonierfuge]]) und ein Bewehrungsanschluss
([[opencivil.verbindungen.arten.bewehrungsanschluss|.bewehrungsanschluss]]) sind dieselbe Fuge: ein Streifen der Breite b,
unten der ältere Beton, darauf der neuere, dazwischen eine mehr oder weniger
raue Fläche und Stäbe quer durch sie ([[opencivil.verbindungen.arten.fuge#Form|Form]], [[opencivil.verbindungen.arten.fuge#Betonverbindung|Betonverbindung]]).


## DIE KRÄFTE

Je Streifen b: N quer zur Fuge in der Mitte der Dicke, V in ihr, M um ihre
Mitte.


## EINHEITEN

SI-Basis; die Vorgaben in mm.

## Inhalt

### masse_der_fuge

```python
def masse_der_fuge() -> List[Feld]
```

### masse_der_staebe

```python
def masse_der_staebe(lage: Stablage) -> List[Feld]
```

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse in m, die Fuge bei null.

- `b: float`
- `d: float`
- `flaeche: Fugenflaeche`
- `staebe: Optional[Staebe]`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

#### Form.eigene

```python
@classmethod
def eigene(cls, w: SimpleNamespace, zahl: Callable[[str], float]) -> Dict[str, Any]
```

Was nur eine Art hat.

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Form.teilung_ab

```python
def teilung_ab(self, s: Staebe) -> float
```

Mehr als das braucht es von Achse zu Achse.

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

#### Form.auch_nicht_geprueft

```python
def auch_nicht_geprueft(self) -> Sequence[str]
```

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Betonverbindung

```python
class Betonverbindung(Verbindung)
```

Beton auf Beton – `stoffe` je Rolle: `beton` unten, `beton_2` oben, `betonstahl` für die Stäbe.

- `WAHLEN = ('flaeche', 'bewehrt', 'lage', 'ende')`
- `NACHWEISE = nachweise_fuge.NACHWEISE`
- `flaeche: Fugenflaeche`
- `bewehrt: bool = True`
- `lage: Stablage`
- `ende: Stabende`
- `gestossen = False`
- `plastisch = False`

#### Betonverbindung.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Dazu die Schubfestigkeit des Betons: nur hier zählt sie.

#### Betonverbindung.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Betonverbindung.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Betonverbindung.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `REFERENZ_FLAECHE = 'SIA 262:2025, 4.3.4.2'`
- `REFERENZ_QUER = 'SIA 262:2025, 5.2.6.2'`

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.material.basis]]
- [[opencivil.stuetzmauer.fugen]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.fuge_bild]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.nachweise_fuge]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.verbindungen.arten.betonierfuge]]
- [[opencivil.verbindungen.arten.bewehrungsanschluss]]
- [[opencivil.verbindungen.arten.fuge_bild]]
