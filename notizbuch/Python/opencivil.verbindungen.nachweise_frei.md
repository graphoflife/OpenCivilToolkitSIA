---
erzeugt: 6cf480a53fa5
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_frei.py
> die Nachweise eines freien Stahlknotens (SIA 263:2013).
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_frei.py)

## VERANTWORTUNG

Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus den Teilen und
Fugen ([[opencivil.verbindungen.frei.bausteine|.frei.bausteine]]) und dem, was das Gleichgewicht in ihnen verlangt
([[opencivil.verbindungen.frei.kraftweg|.frei.kraftweg]]):

- die Kehlnähte unter Kraft und Moment im Raum (6.3.2);
- die Schrauben auf Abscheren und Zug (Tabelle 16, (73) bis (78));
- die Lochleibung in beiden Wänden (76);
- was neben den Schrauben und Nähten ausreisst oder fliesst (6.2.4, 5.1.2);
- jeder Teil in jedem Schnitt, auch durch seine Löcher (4.3.5.4);
- gedrückte Bleche, bis sie knicken (4.5.1);
- die Wand, auf der ein Blech steht (4.6.2, 4.6.3).

Jeder sucht die Stelle, die am meisten ausgenützt ist, und schreibt nur ihre
Herleitung; die übrigen stehen in einer Tabelle.


## WAS OFFEN BLEIBT

Wo eine Kraft zwei Wege hat, wo Schrauben an einem Blech ziehen und es biegen, wo ein
Stab nur zum Teil anliegt, und wo eine Kraft quer auf eine Wand oder in einen Rand
trifft, für die es hier keine Formel gibt. Dann ist der Nachweis nicht erfüllt, sondern
offen, und sagt, warum.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Nähte und Schrauben teilen sich Kraft und Moment elastisch. Eine Kraft breitet sich in
einem Blech unter 30° aus. Die Längs- und die Schubspannung eines Schnitts zählen
zusammen, als träfen sich ihre grössten Werte an einem Punkt. Die Wand unter einem
Blech rechnet wie die Stütze eines Stahlknotens ([[opencivil.verbindungen.nachweise_einleitung|.nachweise_einleitung]]); ein
Moment um die Kante des Blechs biegt dazu den Steg oder die Wand. Liegen zwei Bleche
flach aufeinander und zieht die Kraft, richten sie sich auf: das Moment aus ihrem
Versatz biegt sie dann nicht. Drückt sie, zählt es ganz, vergrössert wie in (51); ein
eigenes Moment zählt immer. Ein Blech knickt von der Stelle, die es hält, so weit der
Druck reicht, mit den gedrückten Blechen, die in seiner Ebene anschliessen.


## EINHEITEN

SI-Basis.

## Inhalt

### Stelle

```python
class Stelle(NamedTuple)
```

Ein Ort, wie sehr er ausgenützt ist, und wie er seine Herleitung schreibt.

- `name: str`
- `eta: float`
- `schreiben: Callable[[Protokoll, Zwischenwerte], Vergleich]`

### Freinachweis

```python
class Freinachweis(Verbindungsnachweis)
```

Ein Nachweis an einem freien Knoten: es zählt die Stelle, die am meisten ausgenützt ist.

#### Freinachweis.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```

#### Freinachweis.stellen

```python
def stellen(self, e: Eingaben, k: Freibausteine, s: Kraefte) -> Tuple[List[Stelle], List[str]]
```

Die Stellen dieser Kombination, und je ein Satz, was offen bleibt.

### _fugen

```python
def _fugen(k: Freibausteine, s: Kraefte, art: Any, offen: List[str]) -> List[Tuple[Any, str, Kraft]]
```

Je Fuge einer Art, durch die etwas geht, sie, ihr Name und die Kraft – was zwei Wege hat, ist offen.

### _ohne_hebel

```python
def _ohne_hebel(f: Schraubengruppe, name: str) -> str
```

Warum diese Schrauben das Moment nicht tragen, das durch sie ginge.

### _verteilung_schreiben

```python
def _verteilung_schreiben(p: Protokoll, f: Fuge, kraft: Kraft, M: Vektor) -> None
```

Was in der Mitte einer Fuge wirkt, und wie es sich verteilt.

### Freienaht

```python
class Freienaht(Freinachweis)
```

Die Kehlnähte, wo sie am stärksten beansprucht sind.

- `THEMA = T('Kehlnähte')`
- `ART = 'w'`
- `FELD = 'freienaht'`

#### Freienaht.stellen

```python
def stellen(self, e, k, s)
```

### Freieschraube

```python
class Freieschraube(Freinachweis)
```

Die am stärksten belastete Schraube auf Abscheren und Zug.

- `THEMA = T('Schrauben')`
- `ART = 'Fvt'`
- `FELD = 'freieschraube'`

#### Freieschraube.stellen

```python
def stellen(self, e, k, s)
```

#### Freieschraube._gezogen

```python
@staticmethod
def _gezogen(f: Schraubengruppe, kraft: Kraft, M: Vektor) -> bool
```

Ob etwas die Bleche auseinander zieht: `M` ist das Moment ohne das aus ihrem Versatz.

#### Freieschraube._laenge

```python
@staticmethod
def _laenge(f: Schraubengruppe) -> float
```

Wie lang das Bild ist, für die Abminderung eines langen Anschlusses.

### Freierlochrand

```python
class Freierlochrand(Freinachweis)
```

Lochleibung in beiden Wänden, je in den zwei Richtungen des Schraubenbilds.

- `THEMA = T('Lochleibung')`
- `ART = 'Fb'`
- `FELD = 'freierlochrand'`

#### Freierlochrand.stellen

```python
def stellen(self, e, k, s)
```

### _Riss

```python
class _Riss(NamedTuple)
```

Eine Kraft in der Ebene einer Wand und der kleinere der zwei Widerstände: der Block, oder der Streifen.

- `F: float`
- `streifen: Streifen`
- `block: Optional[float]`
- `netto: Optional[float]` – Der Streifen ohne seine Löcher, wo ihn etwas zieht.
- `voll: float`
- `daneben: Optional[float] = None` – Reisst der Block bis zu einem Rand neben ihm und nicht auf beiden Seiten ab, wie weit der weg ist.

#### _Riss.R

```python
@property
def R(self) -> float
```

### Freierriss

```python
class Freierriss(Freinachweis)
```

Was neben den Schrauben ausreisst, und der Streifen, auf den sich die Kraft ausbreitet.

- `THEMA = T('Riss und Fliessen neben den Fugen')`
- `ART = 'R'`
- `FELD = 'freierriss'`

#### Freierriss.stellen

```python
def stellen(self, e, k, s)
```

### Freierteil

```python
class Freierteil(Freinachweis)
```

Jeder Teil in jedem Schnitt, elastisch – durch die Löcher ohne sie.

- `THEMA = T('Schnitte der Teile')`
- `ART = 'sig'`
- `FELD = 'freierteil'`

#### Freierteil.stellen

```python
def stellen(self, e, k, s)
```

#### Freierteil._an_der_naht

```python
def _an_der_naht(self, e: Eingaben, k: Freibausteine, f: Naht, kraft: Kraft, M: Vektor) -> List[Stelle]
```

Bleche an einer Naht längs einer ihrer Kanten, wo sie nicht mit ihrer ganzen Breite anliegen.

#### Freierteil.baustoff

```python
def baustoff(self, teil: Teil) -> Any
```

#### Freierteil._bei

```python
@staticmethod
def _bei(a: Abschnitt, x: float) -> Schnittgroessen
```

Zwischen den Enden eines Abschnitts ändern sich die Momente gerade.

### _buchstaben

```python
def _buchstaben(z: str) -> Tuple[str, str]
```

Unter welchen Namen eine Schnittgrösse und ihr Querschnittswert in einer Formel stehen.

### Freiesknicken

```python
class Freiesknicken(Freinachweis)
```

Jedes gedrückte Stück eines Blechs, und der Streifen, auf den sich ein Druck ausbreitet.

- `THEMA = T('Knicken der Bleche')`
- `ART = 'Kn'`
- `FELD = 'freiesknicken'`

#### Freiesknicken.stellen

```python
def stellen(self, e, k, s)
```

#### Freiesknicken._streifen

```python
def _streifen(self, e: Eingaben, k: Freibausteine, s: Kraefte, seite: Sequence[Abschnitt], hinaus: float, dazu: float, M_z: float) -> List[Stelle]
```

Der Druck gleich neben einer Fuge, durch die er in das Blech kommt oder es verlässt: `seite` sind die
Abschnitte auf einer Seite des Halts, `hinaus` sagt, in welcher Richtung ihrer Achse sie von ihm weg gehen.

#### Freiesknicken._stelle

```python
@staticmethod
def _stelle(e: Eingaben, teil: Teil, name: str, sigma: float, frei: float, b: float, M_z: float, einwirkung: Callable[[Protokoll, Zwischenwerte], Wert]) -> Stelle
```

`b` ist die Breite, die knickt, `M_z`, was sie quer biegt.

### Freieeinleitung

```python
class Freieeinleitung(Freinachweis)
```

Die Wand, auf der ein Blech mit seiner Kante steht: der Steg hinter dem Flansch, oder die Wand selbst.

- `THEMA = T('Wand hinter einem Blech')`
- `ART = 'F'`
- `FELD = 'freieeinleitung'`

#### Freieeinleitung.stellen

```python
def stellen(self, e, k, s)
```

#### Freieeinleitung._laengsspannung

```python
@staticmethod
def _laengsspannung(e: Eingaben, k: Freibausteine, s: Kraefte, i: int, x: float, stoff: Any) -> float
```

Die Längsspannung des Teils neben der Stelle `x`, als Teil von f_yd – eins, wo sie nicht bekannt ist.

#### Freieeinleitung._am_flansch

```python
def _am_flansch(self, e: Eingaben, k: Freibausteine, s: Kraefte, f: Naht, name: str, teil: Teil, a: Aufgesetzt, g: '_Druck') -> List[Stelle]
```

Das Blech steht über dem Steg eines I-Profils: (14), und unter Druck (15).

#### Freieeinleitung._an_der_wand

```python
def _an_der_wand(self, e: Eingaben, k: Freibausteine, s: Kraefte, f: Naht, name: str, teil: Teil, a: Aufgesetzt, g: '_Druck') -> List[Stelle]
```

Das Blech steht auf einem Steg oder auf der Wand eines Rohrs: Fliesslinien und Schub.

### _Druck

```python
class _Druck(NamedTuple)
```

Was ein Blech auf die Wand gibt, auf der es steht.

- `N: float` – Quer zur Wand, weg von ihr positiv.
- `V: float`
- `M_l: float` – Das Moment, das am einen Ende der Kante zieht und am andern drückt.
- `M_s: float` – Das Moment um die Kante.

#### _Druck.schreiben

```python
def schreiben(self, p: Protokoll, w: Zwischenwerte) -> dict
```

#### _Druck.quer

```python
def quer(self, p: Protokoll, w: Zwischenwerte) -> Wert
```


## Konstanten

- `KLEIN = 1.0` – Darunter wirkt nichts, N und Nm: so klein ist nur, was beim Rechnen übrig bleibt.
- `FAST_SO_BREIT = 0.85` – Ist ein Blech breiter als dieser Teil der Wand, auf der es steht, tragen es ihre Ränder (nach Vorgabe).
- `NACHWEISE = (Freienaht, Freieschraube, Freierlochrand, Freierriss, Freierteil, Fr…` – In der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.stahlbau.klasse]]
- [[opencivil.stahlbau.stabilitaet]]
- [[opencivil.verbindungen.frei.bausteine]]
- [[opencivil.verbindungen.frei.fugen]]
- [[opencivil.verbindungen.frei.kraftweg]]
- [[opencivil.verbindungen.frei.raum]]
- [[opencivil.verbindungen.frei.teile]]
- [[opencivil.verbindungen.mittel.blechknicken]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.mittel.krafteinleitung]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_knotenblech]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.freierknoten]]

## Formeln aus diesem Modul

- [[Abscheren und Zug einer Schraube]] · `Freieschraube._schreiben`
- [[Abstand eines Blechs zum Halt einer Wand]] · `Freieeinleitung._biegung`
- [[Ausreissen eines Blocks am freien Knoten]] · `Freierriss._schreiben`
- [[Biegespannung quer zu einem Blech]] · `Freiesknicken._stelle`
- [[Druck eines Blechs auf den Steg am freien Knoten]] · `Freieeinleitung._ausweichen`
- [[Druck und Biegung quer in einem Blech]] · `Freiesknicken._stelle`
- [[Druckspannung im Streifen eines Blechs]] · `Freiesknicken._im_streifen`
- [[Druckspannung in einem Blech am freien Knoten]] · `Freiesknicken._voll`
- [[Fliessmoment einer Wand]] · `Freieeinleitung._biegung`
- [[Knicklänge eines Blechs am freien Knoten]] · `Freiesknicken._stelle`
- [[Kraft einer Naht im Raum je Länge]] · `Freienaht._schreiben`
- [[Kraft eines Blechs quer auf eine Wand]] · `Freieeinleitung._biegung`
- [[Kraft im Raum auf Nähte verteilt]] · `_verteilung_schreiben`
- [[Kraft im Raum auf Schrauben verteilt]] · `_verteilung_schreiben`
- [[Kraft in einem Streifen]] · `Freierriss._schreiben`
- [[Kritische Spannung eines Blechs]] · `Freiesknicken._stelle`
- [[Länge des Stegs hinter einem Blech am freien Knoten]] · `Freieeinleitung._fliessen`
- [[Längsspannung eines Teils am freien Knoten]] · `Freierteil._schreiben`
- [[Lochleibung in zwei Richtungen zusammen]] · `Freierlochrand._schreiben`
- [[Riss in zwei Richtungen zusammen]] · `Freierriss._schreiben`
- [[Schub im Steg hinter einem Blech am freien Knoten]] · `Freieeinleitung._fliessen`
- [[Schub in einer Wand neben einer Naht]] · `Freieeinleitung._schub`
- [[Schubspannung eines Teils am freien Knoten]] · `Freierteil._schreiben`
- [[Spannung im Steg hinter einem Blech, im Raum]] · `Freieeinleitung._fliessen`
- [[Wand mit Fliesslinien um ein Blech]] · `Freieeinleitung._biegung`
- [[Zug in einem Streifen mit Löchern]] · `Freierriss._schreiben`
