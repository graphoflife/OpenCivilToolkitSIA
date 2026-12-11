---
erzeugt: 7bd1aa324750
art: modul
tags: [modul]
---
> [!abstract] opencivil/durchstanzen/bewehrung.py
> wo die Durchstanzbewehrung liegt, und welche reicht.
> Paket [[opencivil.durchstanzen]] · [Quelltext](../../opencivil/durchstanzen/bewehrung.py)

## VERANTWORTUNG

Die Leisten um die gestützte Fläche und ihre Anker ([[opencivil.durchstanzen.bewehrung#leisten_anordnen|leisten_anordnen]]),
der äussere Nachweisschnitt um die äussersten Anker ([[opencivil.durchstanzen.bewehrung#aeussere_kandidaten|aeussere_kandidaten]],
Figur 26) und die Suche nach der kleinsten Bewehrung des gewählten Systems
([[opencivil.durchstanzen.systeme|.systeme]]), die alle Bedingungen erfüllt ([[opencivil.durchstanzen.bewehrung#bemessen|bemessen]]). Hier
steht keine Herleitung: der Nachweis ([[opencivil.durchstanzen.nachweis|.nachweis]]) schreibt sie für die
Bewehrung, die hier gefunden wird.


## DIE ANORDNUNG

Die Leisten stehen senkrecht auf dem Rand der gestützten Fläche, an Ecken und
Rundungen radial. Ihre zweiten Anker liegen auf der Linie im Abstand r_2 um
die gestützte Fläche; entlang dieser Linie stehen zwei Leisten höchstens
e_max = 1.5·d_v auseinander (SIA 262:2025, 5.5.3.9), als Sehne gemessen. Auf
jeder geraden Seite steht an beiden Enden eine Leiste und dazwischen
gleichmässig so viele wie nötig, auf den Rundungen ebenso. Das ist der
Grundriss der Herstellerunterlagen, für Bügel ebenso; die Abstände der
Elemente sind die des Systems ([[opencivil.durchstanzen.systeme|.systeme]]). Wo hier «Anker» steht, ist
jedes Element gemeint, auch ein Bügelschenkel.


## WELCHE LEISTEN ZÄHLEN

(Gleichung (68))
An einer langen Seite der gestützten Fläche zählt der Nachweisschnitt nur
1.5·d_v von jeder Ecke her (Figur 23a). Ebenso zählt in (68) nur eine
Leiste, die ihn dort quert, wo er zählt ([[opencivil.durchstanzen.bewehrung#vor_dem_schnitt|vor_dem_schnitt]]; Benutzer,
2026-12-03). Die übrigen stehen trotzdem: zwei Leisten stehen höchstens
e_max auseinander (5.5.3.9). Bis dahin zählten alle.


## AN RÄNDERN UND AUSSPARUNGEN ([[opencivil.durchstanzen.bewehrung#setzen|setzen]])

Eine Leiste ist ein Stahlstück vom Rand der gestützten Fläche bis zu ihrem
letzten Anker: sie darf weder über den Plattenrand noch durch eine
Aussparung laufen, auch zwischen zwei Ankern nicht, und hält zu beiden die
Überdeckung c_nom (nach Vorgabe, nicht nachgeschlagen). Stösst sie an, endet
sie mit dem letzten Anker davor; behält sie die angerechneten Anker nicht
(Gleichung (68)), fällt sie weg. Ebenso fällt eine Leiste weg, deren
angerechnete Anker im Schatten einer Aussparung liegen, die näher als 5·d_v
am Nachweisschnitt ist: dort zählt der Schnitt nicht (Figur 23d), und
Bewehrung, die ihn quert, trägt nichts zur Stütze. Bis 2026-11-09 zählten nur
die Anker selbst, und eine Leiste konnte durch eine Aussparung laufen
(Benutzer).


## AN STUFEN VON PLATTENBEREICHEN ([[opencivil.durchstanzen.bereiche|.bereiche]])

Eine Leiste hat eine Höhe; über eine Stufe kann sie nicht laufen. Sie bleibt
in den Bereichen, in denen ihr Ansatz liegt, und ausserhalb der anderen, je
mit c_nom von der Stufe – wie von einer Aussparung (nach Vorgabe, nicht
nachgeschlagen).


## DER ÄUSSERE SCHNITT (Figur 26)

Er läuft im Abstand 0.5·d_v,out um die äussersten Anker; von einer geraden
Strecke zwischen zwei äussersten Ankern zählen höchstens 1.5·d_v,out von
jedem Ende her. Das ist die Regel der Ecken grosser Stützen (Figur 23a), mit
den äussersten Ankern als Ecken – gebaut wird er darum wie der Schnitt um
eine Stütze, deren Kern die konvexe Hülle der äussersten Anker und der
Stütze ist ([[opencivil.durchstanzen.schnitt#kandidaten_stuetze|kandidaten_stuetze]]). Am Plattenrand endet er
wie der innere, wenn er so kürzer wird.


## EINHEITEN

SI-Basis, Längen in m, Kräfte in N.

## Inhalt

### Leiste

```python
@dataclass(frozen=True)
class Leiste
```

Eine Leiste: wo sie am Rand der gestützten Fläche ansetzt, wohin sie läuft
und wie viele Anker sie trägt – null heisst: so viele, wie es Abstände gibt.

- `wurzel: Punkt`
- `richtung: Punkt`
- `anzahl: int = 0`
- `zaehlt: bool = True` – Ob sie den inneren Schnitt quert, wo er zählt – nur dann zählt sie in (68).

#### Leiste.bei

```python
def bei(self, r: float) -> Punkt
```

Wo sie im Abstand `r` vom Rand der gestützten Fläche liegt.

#### Leiste.anker

```python
def anker(self, radien: Sequence[float]) -> List[Punkt]
```

Die Anker im Abstand `radien` vom Rand der gestützten Fläche, so viele sie trägt.

### _normale

```python
def _normale(a: Punkt, b: Punkt) -> Punkt
```

Nach aussen, für einen Rand gegen den Uhrzeigersinn.

### leisten_anordnen

```python
def leisten_anordnen(stuecke: Sequence[Stueck], r_2: float, e_max: float) -> List[Leiste]
```

Die Leisten um eine gestützte Fläche – `stuecke` ist der geschlossene
Schnitt im Abstand `r_2` um sie (siehe Dateikopf).

### vor_dem_schnitt

```python
def vor_dem_schnitt(leisten: Sequence[Leiste], innen: Sequence[Stueck], abstand: float) -> List[Leiste]
```

Die Leisten, je mit `zaehlt`: ob sie den inneren Schnitt `innen`, der
`abstand` vor dem Rand der gestützten Fläche liegt, dort queren, wo er
zählt (siehe Dateikopf).

### setzen

```python
def setzen(leisten: Sequence[Leiste], radien: Sequence[float], angerechnet: int, *, raender: Sequence[Halbebene], aussparungen: Sequence[Sequence[Punkt]], schatten: Sequence[Schatten], achse: Punkt, ueberdeckung: float, hindernisse: Sequence[Sequence[Punkt]]=(), innerhalb: Sequence[Sequence[Punkt]]=()) -> List[Leiste]
```

Die Leisten, wie sie liegen dürfen (siehe Dateikopf): jede so lang, wie sie
die Überdeckung zum Plattenrand, zu jeder Aussparung und zu jeder Stufe
hält – mit ihren Ankern und mit dem Stahl dazwischen. `hindernisse`
sind die Bereiche, ausserhalb derer sie bleibt, `innerhalb` die, in
denen sie bleibt. Wer nicht wenigstens die ersten `angerechnet` Anker
behält oder mit ihnen im Schatten einer Aussparung liegt (Figur 23d),
fällt weg.

### aeussere_kandidaten

```python
def aeussere_kandidaten(leisten: Sequence[Leiste], radien: Sequence[float], umriss: Sequence[Punkt], raender: Sequence[Halbebene], d_v_out: float) -> List[Kandidat]
```

Die Kandidaten des äusseren Schnitts (Figur 26) – siehe Dateikopf.

### Vorschlag

```python
@dataclass(frozen=True)
class Vorschlag
```

Eine Durchstanzbewehrung: System, Element, Höhe, Abstände, die Leisten und
der äussere Schnitt um sie. Ob sie reicht, sagt ihre Prüfung
([[opencivil.durchstanzen.pruefung#Leistenpruefung|Leistenpruefung]]).

- `system: 'System'`
- `typ: produkte.Element`
- `h_A: float`
- `abstaende: Tuple[float, ...]`
- `leisten: Tuple[Leiste, ...]`
- `anrechenbar: int` – Wie viele Anker je Leiste zwischen 0.35·d_v und d_v liegen (Gleichung (68)).
- `aussen: Nachweisschnitt` – Der äussere Schnitt um die äussersten Anker (Figur 26), mit d_v,out.

#### Vorschlag.radien

```python
@property
def radien(self) -> Tuple[float, ...]
```

Die Abstände der Anker vom Rand der gestützten Fläche.

#### Vorschlag.zaehlend

```python
@property
def zaehlend(self) -> int
```

Wie viele Leisten den inneren Schnitt queren, wo er zählt – nur sie zählen in (68).

#### Vorschlag.A_sw

```python
@property
def A_sw(self) -> float
```

Die anrechenbare Durchstanzbewehrung: zählende Leisten mal Anker im Bereich mal Fläche.

#### Vorschlag.gruppen

```python
@property
def gruppen(self) -> List[Tuple[int, int]]
```

Je Länge der Leisten – Anker je Leiste – wie viele es sind; die längsten zuerst.

#### Vorschlag.name

```python
@property
def name(self) -> str
```

Wie das System ihn nennt: «12 × ancoPLUS DA3-0215», «12 × HDB ⌀14 mit
3 Ankern», «12 × 3 Bügelschenkel ⌀10».

### anrechenbar

```python
def anrechenbar(radien: Sequence[float], d_v: float) -> int
```

Die Anker zwischen 0.35·d_v und d_v vom Rand der gestützten Fläche (Gleichung (68)).

### mindestens

```python
def mindestens(radien: Sequence[float], d_v: float, kuerzeste: int) -> int
```

So viele Anker muss eine Leiste behalten: bis zum letzten angerechneten,
und wenigstens so viele, wie die kürzeste Leiste des Systems hat.

### bemessen

```python
def bemessen(*, system: 'System', d: float, d_v: float, d_v_out: float, h_A: float, r_2_zu: Callable[[float], Sequence[Stueck]], umriss: Sequence[Punkt], innen: Sequence[Stueck], raender: Sequence[Halbebene], aussparungen: Sequence[Sequence[Punkt]], schatten: Sequence[Schatten], achse: Punkt, ueberdeckung: float, pruefen: Callable[[Vorschlag], 'Leistenpruefung'], hindernisse: Sequence[Sequence[Punkt]]=(), innerhalb: Sequence[Sequence[Punkt]]=(), stelle: Optional[Callable[[Punkt], Any]]=None) -> Optional['Leistenpruefung']
```

Die kleinste Bewehrung des Systems, die reicht, mit ihrer Prüfung: der
kleinste Durchmesser, mit dem die Bewehrung trägt (66, 67), und dazu die
kleinste Zahl Anker je Leiste, mit der der äussere Schnitt hält. Erst wenn
kein Durchmesser trägt, stehen die Leisten dichter ([[opencivil.durchstanzen.bewehrung#Konstanten|DICHTEN]]).
`pruefen` rechnet die Prüfung eines Vorschlags ([[opencivil.durchstanzen.mit_bewehrung|.mit_bewehrung]]);
`r_2_zu(r)` gibt den geschlossenen Schnitt im Abstand r um die gestützte
Fläche, `innen` den inneren Nachweisschnitt, 0.5·d_v vor ihr – vor
welchen seiner Teile eine Leiste zählt ([[opencivil.durchstanzen.bewehrung#vor_dem_schnitt|vor_dem_schnitt]]);
`schatten` sind die Schatten der Aussparungen am inneren Schnitt
([[opencivil.durchstanzen.schnitt#schatten_am_schnitt|schatten_am_schnitt]]); `hindernisse` und
`innerhalb` die Bereiche, ausserhalb und innerhalb derer die Leisten
bleiben ([[opencivil.durchstanzen.bewehrung#setzen|setzen]]); `stelle` sagt, wessen d an einem Punkt gilt
– damit zählt der äussere Schnitt je Stelle ([[opencivil.durchstanzen.bereiche#Dicken.an|.bereiche.Dicken.an]]).

Reicht nichts, kommt der stärkste Versuch zurück – die dichtesten Leisten
mit dem grössten Durchmesser und neun Ankern –, und seine Prüfung sagt,
was fehlt. `None` nur, wo das System nichts bietet: die Platte ist zu
dünn, keine Höhe ist lieferbar, oder keine Leiste findet Platz.


## Konstanten

- `BEREICH_VON = 0.35` – Angerechnet wird die Durchstanzbewehrung zwischen 0.35·d_v und d_v vom Rand der gestützten Fläche (SIA 262:2025, 4.3.6.5.4, Gleichung (68)).
- `ECKENBEREICH_AUSSEN = 1.5` – Von einer Strecke des äusseren Schnitts zwischen zwei äussersten Ankern zählen höchstens 1.5·d_v,out von jedem Ende (SIA 262:2025, Figur 26).
- `DICHTEN = (1.0, 0.75, 0.5)` – Wie dicht die Suche die Leisten stellt, in Teilen von e_max: erst so weit wie erlaubt, dann enger, wenn kein Durchmesser reicht.

## Braucht

- [[opencivil.core.ebene]]
- [[opencivil.durchstanzen.produkte]]
- [[opencivil.durchstanzen.pruefung]]
- [[opencivil.durchstanzen.schnitt]]
- [[opencivil.durchstanzen.systeme]]
- [[opencivil.querschnitt.geometrie]]

## Gebraucht von

- [[opencivil.durchstanzen.mit_bewehrung]]
- [[opencivil.durchstanzen.pruefung]]
- [[opencivil.durchstanzen.systeme]]
- [[opencivil.web.durchstanzdaten]]
