---
erzeugt: f749fc5c8508
art: modul
tags: [modul]
---
> [!abstract] opencivil/decke/streifen.py
> die Decke in Streifen zerlegt.
> Paket [[opencivil.decke]] · [Quelltext](../../opencivil/decke/streifen.py)

## VERANTWORTUNG

Aus der [[opencivil.decke.modell#Decke|Decke]] die Streifen der
Streifenmethode: je Richtung der Lastabtragung ein Satz paralleler
Feldstreifen, dazu die Träger als Streifen eigener Breite.
Jeder Streifen zerfällt in Durchlaufträger – Stücke, die über Platten
durchlaufen – und jeder Durchlaufträger weiss, worauf er liegt.


## DIE STREIFEN EINER RICHTUNG

Alle Platten, die in einer Richtung tragen, bilden ihre Familie; über sie
hinweg laufen die Streifen dieser Richtung durch. Quer zur Richtung wird
die Familie an festen Stellen geteilt – an den Ecken der Platten, an den
Rändern paralleler Träger, an den Enden der Lager, an den Rändern der
Stützenbereiche und der Träger, die quer liegen. Was dazwischen liegt,
wird in gleich breite Streifen von höchstens
[[opencivil.decke.modell#Decke|streifenbreite]] geteilt. So liegt
keine Ecke im Innern eines Streifens, und ein Lager, ein Träger, ein
Stützenbereich überdeckt einen Streifen ganz oder gar nicht.


## WORAUF EIN DURCHLAUFTRÄGER LIEGT

* Auf einem **Linienlager**, das ihn quer schneidet – als Punkt; es hält
  die Höhe, die Drehung oder beides.
* Auf einem **Träger höherer Stufe**, den seine Achse quer kreuzt; die
  Feldstreifen haben Stufe 0. Ein Flächenlager mit gleichmässiger Pressung
  über die Fläche, die beide teilen (Stahlbeton II, 7.2 Platten, Folie 33).
* Auf einer **Stütze**, deren Stützenbereich seine Achse kreuzt – ebenso
  ein Flächenlager (Folie 36: «Lastverteilelemente als Flächenlager mit
  gleichmässiger Pressung»).

Liegen zwei davon an derselben Stelle – die eine in der Fläche der
anderen –, trägt das erste in dieser Folge: Linienlager, Träger (höhere
Stufe zuerst), Stütze. So liegt in der Musterlösung des Kolloquiums 4 der
Träger in x-Richtung über der Stütze auf den Trägern in y-Richtung,
und erst diese auf der Stütze.

Ein Träger parallel zu einer Richtung nimmt in seiner Fläche deren
Lastanteil auf; quer liegende Streifen laufen über ihn hinweg und legen
ihren Anteil auf ihn ([[opencivil.decke.lasten|lasten]]).

## Inhalt

### Richtung

```python
@dataclass(frozen=True)
class Richtung
```

Eine Richtung der Lastabtragung: Winkel in [0, π), `n` längs, `t` quer.

- `winkel: float`
- `n: Punkt`
- `t: Punkt`
- `name: str`

#### Richtung.parallel

```python
def parallel(self, andere: 'Richtung') -> bool
```

#### Richtung.schief

```python
@property
def schief(self) -> bool
```

Ob sie schief zu x und y liegt – ihre Streifen tragen dann in x und y auch mit Drillmoment.

#### Richtung.punkt

```python
def punkt(self, s: float, tau: float) -> Punkt
```

Der Punkt mit `p·n = s` und `p·t = τ`.

### richtung

```python
def richtung(winkel: float) -> Richtung
```

Die Richtung zu einem Winkel – auf [0, π) gebracht; `x` und `y` heissen so.

### richtung_der_strecke

```python
def richtung_der_strecke(a: Punkt, b: Punkt) -> Richtung
```

### Auflager

```python
@dataclass(frozen=True)
class Auflager
```

Worauf ein Durchlaufträger an einer Stelle liegt. `s` in m ab dem Anfang des
Durchlaufträgers – bei einem Flächenlager der Schwerpunkt der Fläche, die beide
teilen (`kontakt`). Dort drückt das Lager mit `pressung`, je Kraft
eins: ein Verlauf über `s`, dessen Integral eins ist.

- `s: float`
- `vertikal: bool`
- `eingespannt: bool`
- `art: str`
- `name: str`
- `kontakt: Tuple[Punkt, ...] = ()`
- `strecke: Tuple[Punkt, ...] = ()` – Bei einem Linienlager: das Stück von ihm, über das der Streifen geht.
- `pressung: Tuple[Streckenlast, ...] = ()`

#### Auflager.bereich

```python
@property
def bereich(self) -> Tuple[float, float]
```

Von wo bis wo das Lager drückt, in `s` des Durchlaufträgers.

### Lage

```python
@dataclass
class Lage
```

Wo eine Stelle auf ihrem Durchlaufträger liegt – für die Aufteilung der Last.

- `traegt: bool`
- `spannweite: float` – Die Spannweite des Felds, in dem sie liegt; bei einer Kragplatte das Doppelte ihrer Länge.
- `abstand: float` – Bis zum nächsten Lager, das die Höhe hält – null in seiner Fläche.
- `warum: Optional['Warum'] = None` – Warum ihr Durchlaufträger nicht trägt – `None`, wenn er trägt.

### Warum

```python
class Warum(NamedTuple)
```

Warum Streifen nicht tragen, in drei Wendungen: von einem gesagt, von
mehreren und von der Platte, in der sie liegen, nach «in x».

- `einer: str`
- `mehrere: str`
- `platte: str`

### Durchlauftraeger

```python
@dataclass
class Durchlauftraeger
```

Ein Stück eines Streifens, das von einem Ende zum anderen durchläuft.

- `name: str`
- `streifen: str`
- `s0: float`
- `s1: float` – Anfang und Ende in `s = p·n` der Richtung des Streifens.
- `abschnitte: Tuple[Tuple[float, float, float], ...]` – `(von, bis, EI)` in m ab dem Anfang und Nm².
- `auflager: List[Auflager]`
- `_balken: Optional[Balken] = field(default=None, repr=False)`

#### Durchlauftraeger.L

```python
@property
def L(self) -> float
```

#### Durchlauftraeger.balken

```python
@property
def balken(self) -> Balken
```

#### Durchlauftraeger.lage

```python
def lage(self, s: float) -> Lage
```

Spannweite und Abstand zum Lager an der Stelle `s` (m ab dem Anfang).

#### Durchlauftraeger.warum_nicht

```python
def warum_nicht(self) -> Warum
```

Warum er nicht trägt: er liegt auf nichts, nichts hält ihn in der Höhe, oder nichts seine Drehung.

### Streifen

```python
@dataclass
class Streifen
```

Ein Streifen: quer von `von` bis `bis` in `τ = p·t`. Ein
Feldstreifen hat Stufe 0; ein Träger seine Stufe, seinen Eintrag und
sein Gebiet – das Rechteck, das er belegt.

- `name: str`
- `richtung: Richtung`
- `von: float`
- `bis: float`
- `stufe: float = 0`
- `traeger: Optional[Traeger] = None`
- `gebiet: Tuple[Punkt, ...] = ()`
- `durchlauftraeger: List[Durchlauftraeger] = field(default_factory=list)`

#### Streifen.breite

```python
@property
def breite(self) -> float
```

#### Streifen.mitte

```python
@property
def mitte(self) -> float
```

#### Streifen.laengs

```python
@property
def laengs(self) -> Tuple[float, float]
```

Wie weit der Streifen längs reicht – ein Träger über sein Gebiet, ein Feldstreifen unbegrenzt.

#### Streifen.band

```python
def band(self, s_von: float, s_bis: float) -> List[Punkt]
```

Das Rechteck des Streifens von `s_von` bis `s_bis`, im Gegenuhrzeigersinn.

#### Streifen.durchlauftraeger_bei

```python
def durchlauftraeger_bei(self, s: float) -> Optional[Durchlauftraeger]
```

Der Durchlaufträger, auf dem `s = p·n` liegt – sonst der nächste.

### Gruppe

```python
@dataclass
class Gruppe
```

Platten mit denselben zwei Richtungen – für sie gilt eine Aufteilung der Last.

- `richtungen: Tuple[Richtung, Richtung]`
- `platten: List[Platte]`
- `stuecke: List[List[Punkt]]` – Die Platten in konvexen Stücken.

### Zerlegung

```python
@dataclass
class Zerlegung
```

- `richtungen: List[Richtung]`
- `streifen: List[Streifen]`
- `gruppen: List[Gruppe]`
- `stuetzenbereiche: Dict[str, List[Punkt]]`
- `parallele: Dict[str, List[Streifen]]` – Je Feldstreifen die Träger in seiner Richtung, in deren Breite er liegt.
- `meldungen: List[Meldung]`

#### Zerlegung.feldstreifen

```python
def feldstreifen(self, r: Richtung) -> List[Streifen]
```

Die Feldstreifen in Richtung `r` – je Richtung einmal gesucht:
Bilder und Bericht fragen an jeder Stelle.

#### Zerlegung.traeger

```python
@cached_property
def traeger(self) -> List[Streifen]
```

#### Zerlegung.durchlauftraeger

```python
@property
def durchlauftraeger(self) -> List[Durchlauftraeger]
```

### richtungen_der_platte

```python
def richtungen_der_platte(p: Platte) -> Tuple[Richtung, Richtung]
```

### nach_richtungen

```python
def nach_richtungen(platten: Sequence[Platte]) -> List[Tuple[Tuple[Richtung, Richtung], List[Platte]]]
```

Die Platten nach ihren zwei Richtungen: je Paar die Platten, die in beiden parallel tragen, in ihrer Folge.

### stuetzenbereich

```python
def stuetzenbereich(stuetze: Stuetze, traeger: Sequence[Traeger]) -> List[Punkt]
```

Die Fläche `lx × ly`, über die die Stütze trägt. Ohne Angabe ein
Quadrat, so breit wie der breiteste Träger über ihr und mindestens so
gross wie die Stütze – in der Musterlösung des Kolloquiums 4 die
1 m × 1 m, wo sich die Träger kreuzen. Nach Vorgabe, nicht
nachgeschlagen: Folie 39 lässt die Grösse frei.

### zerlegen

```python
def zerlegen(decke: Decke) -> Zerlegung
```

Die Streifen, ihre Durchlaufträger und deren Lager – oder, was dem im Weg steht.

### durchlauftraeger_eines_traegers

```python
def durchlauftraeger_eines_traegers(u: Traeger, decke: Decke, stuecke: Dict[str, List[List[Punkt]]]) -> List[Durchlauftraeger]
```

Die Durchlaufträger, die `u` in `decke` wäre, mit den Lagern, die
[[opencivil.decke.streifen#zerlegen|zerlegen]] ihnen gäbe – für die Bänder, die sich ihre Lager
suchen ([[opencivil.decke.baender|baender]]). `u` gehört nicht zu
`decke`; `stuecke` sind ihre Platten in Dreiecken.

### _quer_geteilt

```python
def _quer_geteilt(r: Richtung, decke: Decke, traeger: Sequence[Streifen], bereiche: Dict[str, List[Punkt]]) -> List[Tuple[float, float, int]]
```

Quer zu `r` die Abschnitte zwischen Ecken, Trägern und Lagern, je von,
bis und in wie viele Feldstreifen er zerfällt.

### _feldstreifen

```python
def _feldstreifen(r: Richtung, abschnitte: Sequence[Tuple[float, float, int]]) -> List[Streifen]
```

Die Feldstreifen einer Richtung, nach ihrer Lage quer geordnet und nummeriert.

### _durchlauftraeger

```python
def _durchlauftraeger(streifen: Streifen, platten: Sequence[Platte], decke: Decke, traeger: Sequence[Streifen], bereiche: Dict[str, List[Punkt]], stuecke: Dict[str, List[List[Punkt]]]) -> List[Durchlauftraeger]
```

Wo der Streifen über Platten läuft, ein Durchlaufträger je
zusammenhängendes Stück – mit Steifigkeit und Lagern.

### _abschnitte

```python
def _abschnitte(streifen: Streifen, s0: float, s1: float, teile: Sequence[Tuple[float, float, Platte]]) -> Tuple[Tuple[float, float, float], ...]
```

Die Biegesteifigkeit `E · b · h³/12` längs der Achse: je Platte, über
die die Achse läuft. Wo sie neben den Platten läuft – an einem schiefen
Rand –, gilt die der nächsten.

### _flaechenlager

```python
def _flaechenlager(streifen: Streifen, s0: float, L: float, achse: Tuple[Punkt, Punkt], gebiet: Sequence[Punkt], art: str, name: str) -> Optional[Auflager]
```

Ein Flächenlager, wenn die Achse des Streifens das Gebiet kreuzt – mit
Pressung über die Fläche, die beide auf dem Durchlaufträger teilen, und dort, wo
ihr Schwerpunkt liegt. Liegt die Fläche ganz hinter seinem Ende, ein
Punkt dort.

### pressung

```python
def pressung(kontakt: Sequence[Punkt], n: Punkt, s0: float=0.0) -> List[Streckenlast]
```

Eine gleichmässige Pressung je Kraft eins auf dem konvexen `kontakt`,
als Last je Länge längs `n`, in `s = p·n - s0`. Ihr Integral ist
eins, ihr Schwerpunkt der des Kontakts.

### _an_derselben_stelle

```python
def _an_derselben_stelle(a: Auflager, b: Auflager) -> bool
```

Ob zwei Lager an derselben Stelle liegen – das eine in der Fläche des anderen.

### pruefen

```python
def pruefen(decke: Decke) -> List[Meldung]
```

Was die Zerlegung aufhält – Fehler – und was auffällt – Hinweise.

Nur, was kein Feld sagen kann: wie die Teile liegen und zueinander
stehen, und der Elastizitätsmodul, der vom Beton kommt. Wo eine Zahl
liegen muss – eine Dicke, eine Breite, ein Anteil –, prüft ihr Feld
vor dem Rechnen ([[opencivil.projekt.decke]]). Bis 2026-11-20 stand
das hier ein zweites Mal, mit anderen Sätzen, und griff nie. Ebenso,
dass die zwei Richtungen einer Platte mindestens 5° auseinander liegen:
bis 2026-11-26 hielt das erst hier die Rechnung an.

### ueberlappen

```python
def ueberlappen(a: Sequence[Sequence[Punkt]], b: Sequence[Sequence[Punkt]]) -> bool
```

Ob sich zwei Flächen aus konvexen Stücken mehr als berühren.


## Konstanten

- `TEILUNG = 0.001` – Wie nahe zwei Teilungsstellen quer liegen dürfen, in m – näher gelten sie als eine.
- `RAND = 0.0001` – So weit über sein Ende hinaus sucht ein Durchlaufträger seine Lager, in m.
- `STREIFEN_HOECHSTENS = 4000` – Mehr Streifen rechnet die Decke nicht – sonst warten Benutzer und Browser zu lange.
- `PARALLEL = 1e-06` – Unter diesem Winkel gelten zwei Richtungen als parallel, in rad.
- `AUF_NICHTS = Warum(T('er liegt auf nichts.'), T('sie liegen auf nichts.'), T('lieg…` – Wo an einer Stelle kein Durchlaufträger ist.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.decke.durchlauftraeger]]
- [[opencivil.decke.geometrie]]
- [[opencivil.decke.modell]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.decke.aufteilung]]
- [[opencivil.decke.baender]]
- [[opencivil.decke.feld]]
- [[opencivil.decke.fem.rechnung]]
- [[opencivil.decke.herleitung]]
- [[opencivil.decke.lasten]]
- [[opencivil.decke.rechnung]]
- [[opencivil.decke.schnitt]]
