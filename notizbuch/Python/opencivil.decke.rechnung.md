---
erzeugt: 544cd1c678e0
art: modul
tags: [modul]
---
> [!abstract] opencivil/decke/rechnung.py
> die Streifenmethode, Fall für Fall.
> Paket [[opencivil.decke]] · [Quelltext](../../opencivil/decke/rechnung.py)

## VERANTWORTUNG

Die ganze Rechnung einer Decke: die Richtungen, wo eine Platte sie selbst
wählt ([[opencivil.decke.richtungen|richtungen]]), die Bänder, die sie bei
automatischer Aufteilung selbst legt ([[opencivil.decke.baender|baender]]), zerlegen
([[opencivil.decke.streifen|streifen]]), die Last aufteilen ([[opencivil.decke.aufteilung|aufteilung]]), je Lastfall auf die
Streifen legen ([[opencivil.decke.lasten|lasten]]), und dann je Lastfall und
Kombination die Durchlaufträger rechnen – von unten nach oben:

1. die Feldstreifen (Stufe 0),
2. die Träger, nach Stufe aufsteigend. Was ein Streifen in einen
   Träger gibt, liegt auf diesem als Last – mit umgekehrtem Vorzeichen
   die Pressung, mit der dieser ihn trägt, über die Fläche, die beide
   teilen (Stahlbeton II, 7.2 Platten, Folie 33: die Pressung des
   Flächenlagers wird zur Last des Trägers).
3. Was in Linienlager und Stützen geht, sind die Lagerkräfte der Decke.

Am Ende eine Probe: alle Lagerkräfte zusammen sind die Last, abzüglich
dessen, was neben den Platten liegt oder auf einem Streifen, der nicht trägt.


## DIE LAGERKRÄFTE

Eine Stütze bekommt die Summe der Kräfte aller Durchlaufträger auf ihr. Ein
Linienlager bekommt von jedem Durchlaufträger, der es kreuzt, dessen Kraft –
gleichmässig verteilt über das Stück des Lagers, über das der Durchlaufträger geht –
und bei Einspannung dessen Moment ebenso: ein Verlauf in kN/m und kNm/m
längs des Lagers, das Moment mit dem Vorzeichen der Platte
([[opencivil.decke.rechnung#lagerverlauf|lagerverlauf]]).

## Inhalt

### Lagerkraft

```python
@dataclass(frozen=True)
class Lagerkraft
```

Was ein Lager auf einen Durchlaufträger ausübt: `F` nach oben in N,
`C` im Gegenuhrzeigersinn in Nm.

- `auflager: Auflager`
- `F: float`
- `C: float`

### Durchlauftraegerergebnis

```python
@dataclass
class Durchlauftraegerergebnis
```

- `durchlauftraeger: Durchlauftraeger`
- `lasten: List[Teillast]` – Was auf ihm liegt, ohne seine Lagerkräfte – in m ab seinem Anfang.
- `lagerkraefte: List[Lagerkraft]`
- `stuecke: List[EbenesIntervall]` – Querkraft und Moment längs des Durchlaufträgers, für den ganzen Streifen (N, Nm) – aus [[opencivil.decke.durchlauftraeger#statik|statik]].

#### Durchlauftraegerergebnis.last

```python
@property
def last(self) -> float
```

Was auf ihm liegt, zusammen, in N.

#### Durchlauftraegerergebnis.beidseits

```python
def beidseits(self, s: float) -> Tuple[float, float]
```

`M` knapp vor und knapp nach der Stelle `s`, in Nm – vor seinem Anfang und nach seinem Ende null.

### Wandkraft

```python
@dataclass(frozen=True)
class Wandkraft
```

Was ein Durchlaufträger in ein Linienlager gibt – gleichmässig über das Stück `a → b`.

- `durchlauftraeger: str`
- `a: Punkt`
- `b: Punkt`
- `F: float` – Nach unten auf das Lager, in N.
- `vor: float`
- `nach: float` – Hält das Lager die Drehung, das Moment des Durchlaufträgers knapp vor und knapp nach ihm, in Nm, `M > 0` zieht unten – vor seinem Anfang und nach seinem Ende null. Was das Lager hält, ist der Unterschied. Ein Lager, das die Drehung nicht hält, hält kein Moment: dann beide null.
- `n: Punkt` – Die Richtung des Durchlaufträgers: in ihr liegt `nach` hinter dem Lager.

#### Wandkraft.laenge

```python
@property
def laenge(self) -> float
```

#### Wandkraft.r

```python
@property
def r(self) -> float
```

Die Kraft je Meter des Lagers, in N/m.

### Ausfall

```python
@dataclass(frozen=True)
class Ausfall(Meldung)
```

Was in einem Fall ausfaellt, weil Streifen nicht tragen: der ganze Satz
in `text` – «… 80 kN fallen aus.» –, dazu `grund` ohne die Kraft
und die Kraft `F` in N. Ueber die Faelle gesammelt
([[opencivil.decke.rechnung#Ergebnis|Ergebnis.fallmeldungen]]), steht der Grund einmal und die Kraft
je Fall dahinter. Grau: es fehlt ein Lager oder ein Traeger, und der
Rest rechnet (Benutzer, 2026-11-19).

- `fehler: bool = False`
- `grund: str = ''`
- `F: float = 0.0`

### Faelle

```python
class Faelle
```

Was die Ergebnisse beider Verfahren gleich haben – der Streifenmethode
und der FEM ([[opencivil.decke.fem.rechnung#Femergebnis|Femergebnis]]): ihre
Fälle, je mit `name` und `meldungen`.

- `faelle: list`

#### Faelle.fall

```python
def fall(self, name: str)
```

#### Faelle.fallmeldungen

```python
def fallmeldungen(self) -> List[Meldung]
```

Was die Faelle melden, jede Meldung einmal, vorn die Faelle, in denen
sie steht: «In allen Fällen: …», sonst ««LF 1», «GZT»: …». Ein
[[opencivil.decke.rechnung#Ausfall|Ausfall]] aus demselben Grund in mehreren Faellen steht einmal,
die Kraft je Fall dahinter: «… Es fallen aus: «g» 80 kN, «GZT»
228 kN.» Bis 2026-11-20 stand jede Meldung je Fall – in vier
Lastfaellen und drei Kombinationen siebenmal derselbe Satz (Benutzer).

### Fall

```python
class Fall
```

Was ein Fall beider Verfahren gleich hat: `summe`, `daneben` und
`nicht_getragen` in N, `stuetzen` und `linienlager` nach Namen, was
jedes trägt (`stuetzenkraft`, `wandkraft`), längs eines Linienlagers
seine Stufen (`lagerstufen`) und seine `meldungen`.

#### Fall.lagerkraft

```python
@property
def lagerkraft(self) -> float
```

Alle Kräfte in Linienlager und Stützen zusammen.

#### Fall.fehlbetrag

```python
@property
def fehlbetrag(self) -> float
```

Was die Lager weniger tragen, als getragen werden muss – null bis auf Rundung.

#### Fall.probe

```python
def probe(self, worauf: str) -> None
```

Geht die Probe nicht auf, sagt es eine Meldung – `worauf` liegt, was getragen werden muss.

### Fallergebnis

```python
@dataclass
class Fallergebnis(Fall)
```

- `name: str`
- `summe: float` – Die ganze Last, in N.
- `daneben: float` – Was davon neben den Platten liegt.
- `durchlauftraeger: Dict[str, Durchlauftraegerergebnis] = field(default_factory=dict)`
- `stuetzen: Dict[str, List[Tuple[str, float]]] = field(default_factory=dict)` – Je Stütze, was jeder Durchlaufträger auf ihr in sie gibt, in N.
- `linienlager: Dict[str, List[Wandkraft]] = field(default_factory=dict)`
- `nicht_getragen: float = 0.0` – Was auf Durchlaufträgern liegt, die nicht tragen.
- `meldungen: List[Meldung] = field(default_factory=list)`

#### Fallergebnis.stuetzenkraft

```python
def stuetzenkraft(self, name: str) -> float
```

#### Fallergebnis.wandkraft

```python
def wandkraft(self, name: str) -> float
```

#### Fallergebnis.lagerstufen

```python
def lagerstufen(self, lager: Linienlager) -> List[Tuple[float, float, float, float]]
```

Längs des Linienlagers `lager` die Stufen `(u_a, u_b, r, m)` ([[opencivil.decke.rechnung#lagerverlauf|lagerverlauf]]).

### Ergebnis

```python
@dataclass
class Ergebnis(Faelle)
```

- `decke: Decke` – Wie sie gerechnet ist – mit den Richtungen, die ihre Platten selbst wählten, und den Bändern, die sie selbst legte.
- `zerlegung: Zerlegung`
- `aufteilungen: Optional[Aufteilungen]`
- `faelle: List[Fallergebnis]`
- `meldungen: List[Meldung]`

### rechnen

```python
def rechnen(decke: Decke) -> Ergebnis
```

Die Decke nach der Streifenmethode, je Lastfall und Kombination – vorher
wählt jede Platte mit `von_selbst` ihre Richtungen ([[opencivil.decke.richtungen#festgelegt|festgelegt]]),
und dann legt die Decke ihre Bänder ([[opencivil.decke.baender#gelegt|gelegt]]).

### fall

```python
def fall(name: str, belastung: Belastung, zerlegung: Zerlegung) -> Fallergebnis
```

Ein Lastfall oder eine Kombination: alle Durchlaufträger, von den Feldstreifen zu
den Trägern. Was auf Durchlaufträgern liegt, die nicht tragen, sagt eine
Meldung je Grund – bis 2026-11-19 eine je Durchlaufträger, und eine Platte ohne
Lager gab je Fall vierzig gleiche Zeilen. Ebenso eine für alle Streifen
mit Last, die auf keiner Platte liegen (bis 2026-11-20 eine je Streifen).

### auf_durchlauftraeger

```python
def auf_durchlauftraeger(streifen: Streifen, lasten: Sequence[Teillast]) -> List[Tuple[Durchlauftraeger, List[Teillast]]]
```

Die Lasten eines Streifens (in `s` seiner Richtung) auf seine Durchlaufträger,
in m ab deren Anfang. Was zwischen oder hinter den Durchlaufträgern liegt – an
einem schiefen Rand ein Zwickel –, kommt als Einzellast an das nächste
Ende.

### gegenkraefte

```python
def gegenkraefte(kraefte: Sequence[Lagerkraft]) -> List[Teillast]
```

Die Lagerkräfte als Lasten auf den Durchlaufträger: ein Linienlager als Punkt, ein
Flächenlager als gleichmässige Pressung über seine Fläche – nach oben,
also negativ.

### _weitergeben

```python
def _weitergeben(k: Lagerkraft, ergebnis: Durchlauftraegerergebnis, zerlegung: Zerlegung, heraus: Fallergebnis, uebertragen: Dict[str, List[Teillast]]) -> None
```

Die Kraft eines Lagers auf den Durchlaufträger geht, umgekehrt, in das, worauf er liegt.

### lagerverlauf

```python
def lagerverlauf(lager: Linienlager, kraefte: Sequence[Wandkraft]) -> List[Tuple[float, float, float, float]]
```

Längs eines Linienlagers, was die Durchlaufträger in es geben: Stufen
`(u_a, u_b, r, m)` von seinem Anfang bis zu seinem Ende, `u` in m ab
`lager.a`, `r` nach unten in N/m und `m` in Nm/m: das Moment, das
es hält, mit dem Vorzeichen der Platte – negativ, wo es oben zieht, wie
herum das Lager auch gezeichnet ist ([[opencivil.decke.rechnung#gehalten|gehalten]]). Wo zwei Durchlaufträger
dasselbe Stück tragen, zählen beide; ein schiefer gibt quer zum Lager
cos² seines Winkels weiter, wie die Platte (Folie 14).

### gehalten

```python
def gehalten(links: float, rechts: float) -> float
```

Was ein Lager an Moment hält, je Meter, wenn die Platte links von ihm
mit `links` an ihm zieht und rechts mit `rechts`: den Unterschied,
mit dem Vorzeichen der Seite, die stärker zieht. An einem Rand ist die
andere Seite null – dann ist es das Moment der Platte dort.

### spitzen

```python
def spitzen(stufen: Sequence[Tuple[float, float, float, float]]) -> Tuple[float, float]
```

Aus den Stufen eines Linienlagers ([[opencivil.decke.rechnung#lagerverlauf|lagerverlauf]]): je der Wert von
`r` und `m` mit dem grössten Betrag.

### _schwerpunkt

```python
def _schwerpunkt(l: Streckenlast) -> float
```

Wo die Resultierende einer Streckenlast liegt, ab ihrem Anfang.


## Konstanten

- `PROBE = 1e-06` – Unter diesem Anteil der Last gilt die Probe als erfüllt.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.decke.aufteilung]]
- [[opencivil.decke.baender]]
- [[opencivil.decke.durchlauftraeger]]
- [[opencivil.decke.geometrie]]
- [[opencivil.decke.lasten]]
- [[opencivil.decke.modell]]
- [[opencivil.decke.richtungen]]
- [[opencivil.decke.streifen]]
- [[opencivil.stabwerk.system]]
- [[opencivil.stabwerk.verlauf]]

## Gebraucht von

- [[opencivil.decke.feld]]
- [[opencivil.decke.fem.rechnung]]
- [[opencivil.decke.herleitung]]
- [[opencivil.decke.schnitt]]
- [[opencivil.decke.werk]]
- [[opencivil.web.deckendaten]]
