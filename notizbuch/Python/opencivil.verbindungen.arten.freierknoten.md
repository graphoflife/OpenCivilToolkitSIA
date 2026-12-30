---
erzeugt: 4d43b0ddca31
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/freierknoten.py
> ein Stahlknoten, den man selbst zusammensetzt.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/freierknoten.py)

## VERANTWORTUNG

Stäbe und Bleche liegen, wo man sie hinlegt, und Nähte und Schrauben verbinden sie
([[opencivil.verbindungen.frei]]). Ein Ende eines Teils ist gehalten, an den übrigen
wirken die Kräfte. Was dazwischen geschieht, folgt aus dem Gleichgewicht.


## DIE KRÄFTE

V, N und M einer Kombination wirken an einem gewählten Ende; an jedem Ende kommt dazu,
was dort sonst noch eingegeben ist. Sie gelten in den Achsen des Teils: N zieht positiv,
M_y zieht unten, und V drückt nach unten, am Anfang wie am Ende.


## WANN SIE RECHNET

Hängt ein Teil an nichts, fehlt noch eine Fuge. Hat die Kraft irgendwo zwei Wege,
rechnet der Rest weiter, und der Nachweis dort bleibt offen.


## EINHEITEN

SI-Basis; die Masse der Profile kommen in mm.

## Inhalt

### Fugenangabe

```python
@dataclass(frozen=True)
class Fugenangabe
```

Eine Fuge, wie sie eingegeben ist: welche zwei Teile, und womit.

- `paar: Tuple[int, int]`
- `art: Fugenart`
- `a: float = 0.0`
- `kanten: Tuple[Kante, ...] = ()`
- `schraube: Optional[Schraube] = None`
- `bohrung: Bohrung = Bohrung.QUER`
- `x: float = 0.0`
- `neben: float = 0.0`
- `reihen: int = 1`
- `spalten: int = 1`
- `p_1: float = 0.0`
- `p_2: float = 0.0`

#### Fugenangabe.gebaut

```python
def gebaut(self, teile: Sequence[Teil]) -> Any
```

Die Fuge – oder ein Satz, warum es sie so nicht gibt.

### Last

```python
@dataclass(frozen=True)
class Last
```

Was an einem Ende eines Teils angreift.

- `teil: int`
- `ende: Teilende`
- `weg: float` – So weit vor dem Ende, m, gelten sie: bis zum Gelenk eines Trägers etwa.
- `s: Schnittgroessen`

#### Last.nach_unten

```python
@classmethod
def nach_unten(cls, teil: int, ende: Teilende, weg: float, s: Schnittgroessen) -> 'Last'
```

`s` mit Querkräften, die an beiden Enden gleich drücken: am Anfang kehrt sich die Schnittgrösse um.

#### Last.x

```python
def x(self, l: float) -> float
```

Wo das längs eines Teils der Länge `l` ist.

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Teile, was sie verbindet, und wo der Knoten gehalten ist.

- `teile: Tuple[Teil, ...]`
- `fugen: Tuple[Fuge, ...]`
- `gehalten: Optional[Tuple[int, Teilende]]`
- `meldungen: Tuple[str, ...] = ()` – Warum es eine Fuge so nicht gibt.

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Form.fehlt

```python
def fehlt(self) -> str
```

Was noch fehlt, ein Satzteil – leer, wo der Knoten zusammenhängt.

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

Was diese Verbindung nicht prüft, je ein Satz.

#### Form.netz

```python
def netz(self) -> Tuple[Netz, Schnitte]
```

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### FreierKnoten

```python
class FreierKnoten(Verbindung)
```

Ein selbst zusammengesetzter Knoten – `stoffe`: `stab` und `blech`.

- `WAS = T('Freier Knoten')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('teile', 'fugen', 'gehalten')`
- `NACHWEISE = pruefungen.NACHWEISE`
- `NIMMT = ('V', 'N', 'M')`
- `KRAEFTE = (Kraftspalte(Mathe(formeltext((als_text(T('Am Halt')), '\\ F_x\\ [\\m…`
- `teile: Sequence[Teil]`
- `fugen: Sequence[Fugenangabe]`
- `gehalten: Optional[Tuple[int, Teilende]]`
- `last: Optional[Tuple[int, Teilende, float]]`
- `lasten: Mapping[str, Sequence[Last]]`

#### FreierKnoten.wirkende

```python
def wirkende(self, k: Any) -> List[Last]
```

Was in der Kombination `k` angreift.

#### FreierKnoten.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Dazu die Elastizitätsmoduln: Bleche können knicken und Stege beulen.

#### FreierKnoten.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### FreierKnoten.nachweise

```python
def nachweise(self) -> List[pruefungen.Verbindungsnachweis]
```

Nur, was es hier gibt: ohne Schrauben etwa keine Lochleibung.

#### FreierKnoten.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Was wo liegt, was es verbindet und welche Kräfte wirken.

#### FreierKnoten.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORGABEN = (Gruppe(T('Schweissgut'), lambda: (Feld('f_uE', 'f_{uE}', N_PRO_MM2, …`
- `HILFE = {'teile': {'zeilen': [[T('Teil', zusammenhang='knoten'), T('ein Stab …` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.freierknoten_bild]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.frei.bausteine]]
- [[opencivil.verbindungen.frei.fugen]]
- [[opencivil.verbindungen.frei.kraftweg]]
- [[opencivil.verbindungen.frei.raum]]
- [[opencivil.verbindungen.frei.teile]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.nachweise_frei]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_frei]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.freierknoten_bild]]
