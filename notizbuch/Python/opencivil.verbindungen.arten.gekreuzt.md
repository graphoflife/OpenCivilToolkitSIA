---
erzeugt: a4564117f41a
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/gekreuzt.py
> zwei Hölzer kreuzen sich, mit Bolzen verbunden.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/gekreuzt.py)

## VERANTWORTUNG

Ein Stab endet an einem zweiten Holz, das unter einem Winkel durchläuft: beide
liegen nebeneinander, oder eines ist eine Zange aus zwei gleichen Hölzern und
fasst das andere. Was er mit den Blechen und Laschen teilt, steht in
[[opencivil.verbindungen.arten.holzende|.holzende]].


## DIE KRÄFTE

V, N und M sind die des Stabs, im Schnittpunkt der Achsen. Dort liegt die
Mitte der Bolzen, und der Stab geht um seinen Endabstand darüber hinaus: einen
Hebelarm gibt es nicht. Ein Holz einer Zange bekommt die Hälfte.


## ZWEI FASERN

Dieselbe Kraft liegt in jedem Holz unter einem anderen Winkel zur Faser; davon
hängen Lochleibung, Abstände und Querzug ab. Was für den Stab quer ist, ist
für ein rechtwinklig durchlaufendes Holz längs: darum verlangt die Regel in
beide Richtungen sieben Durchmesser.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Tabelle 20 nennt den Abstand zweier Bolzen längs und quer zur Faser; schräg
dazu gilt eine Ellipse mit diesen Halbachsen. Das Verschiebungsmodul gilt
längs des Stabs, mit dem Winkel des zweiten Holzes.


## EINHEITEN

SI-Basis.

## Inhalt

### Anordnung

```python
class Anordnung(Wahl)
```

Wie die Hölzer nebeneinander liegen.

- `EINZELN = ('einzeln', beschriftung(T('Nebeneinander')), T('Zwei Hölzer liegen a…`
- `ZANGE = ('zange', beschriftung(T('Stab als Zange')), T('Der Stab besteht aus …`
- `MITTE = ('mitte', beschriftung(T('Stab in der Mitte')), T('Das zweite Holz be…`

### Kreuzabstand

```python
class Kreuzabstand(Wahl)
```

Woher die Abstände der Bolzen kommen.

- `REGEL = ('regel', beschriftung(T('Regelabstände')), T('Nach Tabelle 20 der SI…`
- `EIGENE = ('eigene', beschriftung(T('Eigene Abstände')), T('Frei, ab den Mindes…`

### Form

```python
@dataclass(frozen=True)
class Form(Holzende)
```

Die Masse der Kreuzung in m, ihr Schnittpunkt bei null.

- `lagen: Union[Laschenlagen, Einzellagen]`
- `anordnung: Anordnung`
- `b_2: float`
- `h_2: float`
- `gamma: float` – Der Winkel des zweiten Holzes, Grad.
- `dreht: bool` – Ob eine Kombination ein Moment in die Bolzen bringt.

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.gekreuzt#Gekreuzt|Gekreuzt.WAHLEN]]) und je Feld seiner Zahl in SI.

#### Form.zweites_doppelt

```python
@property
def zweites_doppelt(self) -> bool
```

Ob das zweite Holz aus zweien besteht, zwischen denen der Stab liegt.

#### Form.zweites

```python
def zweites(self, art: Holzart) -> Holzanschluss
```

Das durchlaufende Holz, eines davon, wo es zwei sind.

#### Form.orte_im_zweiten

```python
@property
def orte_im_zweiten(self) -> List[Tuple[float, float]]
```

Wo die Bolzen im zweiten Holz sitzen: längs seiner Faser und über seiner Achse, m.

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Dazu die Abstände im zweiten Holz: zu seinem Rand und untereinander.

#### Form._luecken

```python
def _luecken(self, orte: List[Tuple[float, float]]) -> Iterator[Tuple[float, float]]
```

Je Abstand zweier Bolzen im zweiten Holz, m, wie viel des kleinsten er
ist. Vom obersten und vom untersten der ersten Spalte aus kommen alle vor.

#### Form.nur_einer

```python
def nur_einer(self) -> List[str]
```

Ein Gelenk darf ein einzelner Bolzen sein: gegen Verdrehen hält ihn, was am Stab sonst hängt.

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

#### Form.bausteine

```python
def bausteine(self, holzart: Callable[[str], Holzart]) -> Bausteine
```

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Die Kreuzung von der Seite und der Schnitt längs des Stabs.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Gekreuzt

```python
class Gekreuzt(MitBolzen)
```

Ein Stab an einem zweiten Holz – `stoffe` je Rolle: `holz` und `holz_2`.

- `WAS = T('Gekreuzte Hölzer')`
- `HILFE = HILFE`
- `VORGABEN = (*VORGABEN_BOLZEN, *VORGABEN_ANSCHLUSS)`
- `FORM = Form`
- `MASSE = (*MitBolzen.MASSE, 'b_2', 'h_2')`
- `NACHWEISE = am_holz.MIT_BOLZEN`
- `STEIFIGKEIT = T('Der ganzen Kreuzung längs des Stabs, mit der Holzfeuchte')`
- `WAHLEN = (*MitBolzen.WAHLEN, 'anordnung', 'dreht')`
- `anordnung: Anordnung`
- `dreht: bool`

#### Gekreuzt.lagen_schreiben

```python
def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Gekreuzt.hebelarm_schreiben

```python
def hebelarm_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Gekreuzt.annahme

```python
def annahme(self) -> str
```

#### Gekreuzt.schraeg_schreiben

```python
def schraeg_schreiben(self, K_1: Wert, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> Wert
```

Quer zur Faser ist ein Bolzen halb so steif, schräg geradlinig dazwischen (Tabelle 21).

#### Gekreuzt.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORGABEN_BOLZEN = (Gruppe(T('Bolzen'), anzahlfelder), Gruppe(T('Abstände der Bolzen'), …` – Die Zahlen der Bolzen.
- `VORGABEN_ANSCHLUSS = (Gruppe(T('Stab'), _stab, nach=('lage', 'verstaerkung')), Gruppe(T('Z…` – Die Zahlen der beiden Hölzer.
- `HILFE = {'holz': {'zeilen': [[T('Der Stab'), T('das Holz, das hier endet: V, …` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]
- [[opencivil.material.holz]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.kreuz_bild]]
- [[opencivil.verbindungen.arten.mit_bolzen]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.mittel.holz_an_holz]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.kreuz_bild]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Verschiebungsmodul eines Stifts schräg zur Faser]] · `Gekreuzt.schraeg_schreiben`
