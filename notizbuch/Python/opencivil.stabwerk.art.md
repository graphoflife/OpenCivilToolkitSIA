---
erzeugt: 37fa7138578b
art: modul
tags: [modul]
---
> [!abstract] opencivil/stabwerk/art.py
> eben oder im Raum: was die beiden Balkensysteme unterscheidet.
> Paket [[opencivil.stabwerk]] · [Quelltext](../../opencivil/stabwerk/art.py)

## VERANTWORTUNG

Der Rechenkern ([[opencivil.stabwerk.system|system]]) rechnet jedes System im
Raum. Was ein ebenes von einem raeumlichen unterscheidet, steht hier, je
einmal in einer [[opencivil.stabwerk.art#Art|Art]] ([[opencivil.stabwerk.art#Konstanten|EBENE]], [[opencivil.stabwerk.art#Konstanten|RAUM]]) – wie seine
Achsen und Groessen heissen und was seine Herleitung anders sagt
([[opencivil.stabwerk.herleitung|herleitung]], eine fuer beide). Wie aus einem
ebenen System eines im Raum wird, sagt die Ebene selbst
([[opencivil.stabwerk.eben#im_raum|im_raum]]). Bis 2026-12-11 standen die
Namen der Ebene in Verlauf und Herleitung, und das 3D-Balkensystem hatte
eine eigene Herleitung.


## DIE EBENE

Ein ebenes System liegt in der x-z-Ebene und bleibt darin. Ein Ort
verschiebt sich nur in x und z und dreht sich nur um `-y`, im
Gegenuhrzeigersinn; ein Stab biegt sich nur in dieser Ebene und traegt
keine Torsion. Seine Achse y ist `-y` des Systems, z zeigt zur
gestrichelten Faser ([[opencivil.stabwerk.raumstab#achsen_eben|achsen_eben]]):
`N`, `V_z` und `M_y` sind damit `N`, `V` und `M` von Hand
([[opencivil.stabwerk.art#Art|Art.felder]]).

## Inhalt

### Ansatz

```python
@dataclass(frozen=True)
class Ansatz
```

Eine Formel der Herleitung: Titel, Name im Verzeichnis – und wo noetig ein Satz danach.

- `latex: str`
- `titel: str`
- `name: str`
- `satz: str = ''`

#### Ansatz.schreiben

```python
def schreiben(self, p: Protokoll) -> None
```

Die Formel ins Protokoll, ihr Satz dahinter. Hier, nicht in der
Herleitung: die Formelsammlung nennt als Ort, wer schreibt – so
zeigt sie auf dieses Modul, wo die Formeln der beiden Arten stehen.

### Saetze

```python
@dataclass(frozen=True)
class Saetze
```

Was die Herleitung ([[opencivil.stabwerk.herleitung|herleitung]]) je Art anders sagt.

- `annahme: str` – Was Steifigkeit und Gleichgewicht annehmen.
- `durchbiegung: str` – Was die Durchbiegung ist – und was sie nicht ist.
- `stab: Tuple[Ansatz, ...]` – Der Stab in seinen Achsen und seine Drehung in die des Systems.
- `bettung: str` – Der Titel der Bettung.
- `lasten: str` – Der Titel der arbeitsgleichen Knotenkraefte.
- `gelenk: str` – Was ein Gelenk am Stabende loest.
- `unbestimmt: str` – Warum eine Drehung gestrichen ist – nach der Liste der Knoten.
- `staebe_mit_matrix: int` – Bis zu so vielen Teilstaeben steht die Matrix jedes einzelnen mit Zahlen da.
- `stabmatrix: Callable[[Any], Any]` – Die Matrix eines Teilstabs, wie sie dasteht – aus der des Kerns, 12 × 12.
- `verlauf: Tuple[Ansatz, ...]` – Schnittgroessen und Biegelinie laengs des Stabs.

### Art

```python
@dataclass(frozen=True)
class Art
```

Was ein ebenes System von einem im Raum unterscheidet – siehe Dateikopf.

- `verschiebungen: Tuple[Tuple[str, Vektor], ...]` – Die Achsen des Systems, entlang derer sich ein Ort verschieben kann, mit Namen – in der Folge der Ergebnisse.
- `drehungen: Tuple[Tuple[str, Vektor], ...]` – Die Achsen, um die er sich drehen kann – in der Ebene eine ohne Namen, `-y`.
- `raeumlich: bool` – Ob ein Stab sich auch in seiner x-y-Ebene biegt und Torsion traegt – dann stehen in der Herleitung die beiden Enden eines Stabs je in einer Zeile.
- `steifigkeiten: Tuple[str, ...]` – Die Steifigkeiten, die ein tragender Stab braucht – Felder seines Modells.
- `ohne_steifigkeit: str` – Was die Meldung sagt, wenn eine davon nicht groesser als null ist.
- `gelenk: str` – Wie die Drehung eines Stabendes am Gelenk heisst – mit `{stab}`, `{ende}` und `{achse}`.
- `achsen: Callable[[Any, Any, float], Tuple[float, Tuple[Vektor, Vektor, Vektor]]]` – Laenge und Achsen eines Stabs von `a` nach `b` mit seinem Drehwinkel.
- `im_raum: Callable[[Any], System]` – Ein System dieser Art als eines im Raum.
- `schnittgroessen: Tuple[str, ...]` – Wie die Schnittgroessen eines Stabs heissen.
- `durchbiegungen: Tuple[str, ...]` – Wie seine Durchbiegungen gegen die Sehne heissen.
- `stabwinkel: Tuple[str, Callable[[Stab, Vektor], float]]` – Welcher Winkel eines Stabs in der Tabelle der Stäbe steht: sein Zeichen und wie er aus dem Stab und seiner Richtung folgt, in rad.
- `linienlager: Tuple[Tuple[str, str], ...]` – Je Richtung eines Linienlagers ihr Wort und das Feld des Stabs.
- `saetze: Saetze` – Was die Herleitung anders sagt.
- `felder: Mapping[str, str] = field(default_factory=dict, hash=False)` – Je Zeichen sein Feld im Raum, wo es anders heisst – im Verlauf eines Stabs ([[opencivil.stabwerk.verlauf|verlauf]]) und am Stab.

#### Art.feld

```python
def feld(self, zeichen: str) -> str
```

Das Feld im Raum, das so heisst.

#### Art.werte

```python
def werte(self, kraft: Sequence[float], moment: Sequence[float]) -> Werte
```

Eine Verschiebung und eine Drehung – oder Kraft und Moment – in den Achsen der Art.

#### Art.je_achse

```python
def je_achse(self, verschiebungen: Sequence[Achswert], drehungen: Sequence[Achswert]) -> Tuple[Achswert, ...]
```

Was je Achse des Systems gilt – etwa die Halte eines Lagers –, in
den Achsen der Art.

#### Art.lagerkraefte

```python
@property
def lagerkraefte(self) -> Tuple[Tuple[str, str], ...]
```

Die Werte einer Lagerkraft, in der Folge des Rechenkerns: Zeichen und Einheit.

#### Art.summen

```python
@property
def summen(self) -> Tuple[Tuple[str, str], ...]
```

Die Summen der Gleichgewichtsprobe – Momente um den Ursprung –, Zeichen und Einheit.

### drehzeichen

```python
def drehzeichen(achse: str) -> str
```

Wie die Drehung um eine Achse der Art heisst: `φ_x` – in der Ebene `φ`.

### _index

```python
def _index(achse: Vektor) -> int
```

Die Achse des Systems, auf der eine Achse der Art liegt.


## Konstanten

- `Werte = Tuple[float, ...]` – Was der Kern je Ort oder Lager abgibt: Verschiebungen, dann Drehungen – oder Kraefte, dann Momente.
- `RAUM = Art(verschiebungen=tuple(zip('xyz', ACHSEN)), drehungen=tuple(zip('xy…` – Ein System im Raum.
- `EBENE = Art(verschiebungen=(('x', ACHSEN[0]), ('z', ACHSEN[2])), drehungen=((…` – Ein System in der x-z-Ebene – Drehungen im Gegenuhrzeigersinn, um `-y`.

## Braucht

- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.stabwerk.eben]]
- [[opencivil.stabwerk.modell]]
- [[opencivil.stabwerk.raum]]
- [[opencivil.stabwerk.raumstab]]
- [[opencivil.stabwerk.stab]]
- [[opencivil.stabwerk.stabquerschnitt]]
- [[opencivil.stabwerk.verlauf]]

## Gebraucht von

- [[opencivil.analytisch.herleitung]]
- [[opencivil.projekt.aufbau.aus_schnee_wind]]
- [[opencivil.stabwerk.herleitung]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stabwerk.system]]
- [[opencivil.web.balkendaten]]

## Formeln aus diesem Modul

- [[Achsen eines Stabs im Raum]] · `Ansatz.schreiben`
- [[Biegelinie eines Stabs]] · `Ansatz.schreiben`
- [[Biegelinie eines Stabs im Raum]] · `Ansatz.schreiben`
- [[Drehung in die Achsen des Stabs]] · `Ansatz.schreiben`
- [[Schnittgrössen eines Stabs im Raum]] · `Ansatz.schreiben`
- [[Schnittgrössen längs eines Stabs]] · `Ansatz.schreiben`
- [[Steifigkeitsmatrix eines Stabs]] · `Ansatz.schreiben`
- [[Zerlegung eines Stabs im Raum]] · `Ansatz.schreiben`
