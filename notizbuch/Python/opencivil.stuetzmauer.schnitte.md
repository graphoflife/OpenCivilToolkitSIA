---
erzeugt: 7b869336f78a
art: modul
tags: [modul]
---
> [!abstract] opencivil/stuetzmauer/schnitte.py
> die Schnitte in Wand und Fussplatte einer Winkelstützmauer.
> Paket [[opencivil.stuetzmauer]] · [Quelltext](../../opencivil/stuetzmauer/schnitte.py)

## VERANTWORTUNG

Wo Wand und Fussplatte geschnitten werden und was dort wirkt und widersteht,
in Zahlen – die Herleitung schreiben die Nachweise ([[opencivil.stuetzmauer.beton|.beton]]). Dazu die
Bewehrung ([[opencivil.stuetzmauer.schnitte#Bewehrung|Bewehrung]]), je Lage und längs.


## DIE DREI KRAGARME

([[opencivil.stuetzmauer.schnitte#Kragarm|Kragarm]]), je mit der Lage, die er sonst zieht
- die Wand, eingespannt an der Oberseite der Fussplatte: hinten zieht es;
- die Fussplatte vorn, eingespannt an der Vorderseite der Wand: die Pressung
  hebt sie, unten zieht es;
- die Fussplatte hinten, eingespannt an der Rückseite der Wand: der Boden
  darauf drückt sie nieder, oben zieht es.
Dreht ein Moment das Vorzeichen, zieht die andere Lage, und sie zählt.


## WAS WIRKT (nach Vorgabe, dem Benutzer am 2026-12-22 vorgeschlagen)

- Im Beton gilt der Erddruck des Gebrauchs, in der Regel der erhöhte aktive,
  weil hinter der Mauer verdichtet wird (SIA 267:2013, 12.4.3.3, 12.4.3.6),
  mit den Lastbeiwerten der Tragsicherheit.
- Auf die Wand wirkt er auf ihre Rückseite, von der Oberkante der Mauer an,
  parallel zum Gelände wie an der gedachten Ebene; dazu das Wasser hinten und
  was am Kopf wirkt, alles ungünstig. Was vorn stützt – Boden und Wasser vor
  der Wand –, zählt nicht. Auch die Normalkraft zählt nicht: sie drückt und
  hilft der Biegung und der Querkraft.
- Auf die Fussplatte wirken von oben ihr Gewicht, der Boden darauf und die
  Auflast, am hinteren Ende die lotrechte Komponente des Erddrucks, von unten
  die Pressung und der Auftrieb. Ihre Fälle ([[opencivil.stuetzmauer.schnitte#Plattenfall|Plattenfall]]): das
  Gewicht ungünstig und günstig, je mit jeder Auswahl der veränderlichen
  lotrechten Lasten; Pressung und Lasten tragen im selben Fall dieselben
  Beiwerte. Die waagrechten Kräfte in der Platte zählen nicht: vorn drückt
  die Reibung sie zusammen, hinten greift sie unten an, beim Druck.


## WO GESCHNITTEN WIRD

- Biegung: am Anschnitt und an [[opencivil.stuetzmauer.schnitte#Konstanten|WEITERE]] Stellen bis zum freien Ende.
- Querkraft ohne Bügel: der erste Schnitt d_v/2 vom Anschnitt (SIA 262:2025,
  4.3.3.2.1), dann ebenso weiter. Die Platte hinten hängt an der Wand, statt
  auf ihr zu lagern: dort liegt der erste Schnitt am Anschnitt selbst (nach
  Vorgabe, nicht nachgeschlagen).


## WAS GEWÄHLT IST STATT NACHGEWIESEN

([[opencivil.stuetzmauer.schnitte#regeln|regeln]]): der Abstand der Stäbe
(SIA 262:2025, 5.5.3.1) und die Längseisen gegenüber der Bewehrung quer dazu
(5.5.3.2), je ein Hinweis, wo die Regel nicht eingehalten ist.


## EINHEITEN

Kräfte und Momente je Meter: die Posten in kN und kNm wie [[opencivil.stuetzmauer.kraefte|.kraefte]],
Schnitte und Widerstände in SI.

## Inhalt

### Lage

```python
class Lage(Wahl)
```

Eine Lage der Bewehrung quer zur Mauer.

- `WAND_HINTEN = ('wh', beschriftung(T('Wand hinten')))`
- `WAND_VORN = ('wv', beschriftung(T('Wand vorn')))`
- `PLATTE_OBEN = ('po', beschriftung(T('Fussplatte oben')))`
- `PLATTE_UNTEN = ('pu', beschriftung(T('Fussplatte unten')))`

#### Lage.wand

```python
@property
def wand(self) -> bool
```

#### Lage.ueberdeckung

```python
@property
def ueberdeckung(self) -> str
```

Das Feld ihrer Überdeckung.

#### Lage.index

```python
@property
def index(self) -> str
```

Ihr Index in einem Formelzeichen, in jeder Sprache derselbe.

### Laengslage

```python
class Laengslage(Wahl)
```

Ob die Längseisen innerhalb oder ausserhalb der Eisen quer zur Mauer liegen.

- `INNEN = ('innen', T('innen', zusammenhang='laengseisen'), T('Die Eisen quer z…`
- `AUSSEN = ('aussen', T('aussen', zusammenhang='laengseisen'), T('Die Längseisen…`

### Bewehrung

```python
@dataclass(frozen=True)
class Bewehrung
```

Die Bewehrung in m, je Lage Durchmesser, Teilung und Überdeckung, dazu die Längseisen.

- `phi: Dict[Lage, float]`
- `s: Dict[Lage, float]`
- `c: Dict[Lage, float]`
- `phi_l: float`
- `s_l: float`
- `laengs: Laengslage = Laengslage.INNEN`

#### Bewehrung.a_s

```python
def a_s(self, lage: Lage) -> float
```

#### Bewehrung.a_s_laengs

```python
@property
def a_s_laengs(self) -> float
```

Die Längseisen einer Seite.

#### Bewehrung.d

```python
def d(self, lage: Lage, h: float) -> float
```

Die statische Höhe der Lage bei der Dicke `h`.

#### Bewehrung.pruefen

```python
def pruefen(self, form: Form) -> List[str]
```

Ob beide Lagen mit ihren Längseisen in Wand und Platte passen, sonst je ein Satz.

### Kragarm

```python
class Kragarm(Wahl)
```

Ein Teil der Mauer, der auskragt – siehe Dateikopf.

- `WAND = ('wand', beschriftung(T('Wand')))`
- `VORN = ('vorn', beschriftung(T('Fussplatte vorn')))`
- `HINTEN = ('hinten', beschriftung(T('Fussplatte hinten')))`

#### Kragarm.lage

```python
@property
def lage(self) -> Lage
```

Die Lage, die sonst zieht.

#### Kragarm.andere

```python
@property
def andere(self) -> Lage
```

Die Lage gegenüber: sie zieht, wo das Moment sein Vorzeichen dreht.

#### Kragarm.laenge

```python
def laenge(self, form: Form) -> float
```

#### Kragarm.dicke

```python
def dicke(self, form: Form, s: float) -> float
```

Die Dicke im Abstand `s` vom Anschnitt.

### Plattenfall

```python
@dataclass(frozen=True)
class Plattenfall
```

Mit welchen Beiwerten die Fussplatte gerechnet wird, und die Summe an der Sohle.

- `sohle: Sohle`
- `dazu: Tuple[str, ...]` – Welche veränderlichen lotrechten Lasten zählen.

#### Plattenfall.name

```python
@property
def name(self) -> str
```

#### Plattenfall.gamma

```python
def gamma(self, gruppe: Gruppe, name: str='') -> float
```

Der Beiwert einer Gruppe – bei den veränderlichen lotrechten Lasten der Last `name`.

### Posten

```python
@dataclass(frozen=True)
class Posten
```

Was eine Einwirkung an einem Schnitt gibt, charakteristisch, in kN/m und
kNm/m – positiv, wo sie an der Lage zieht, die sonst zieht –, und ihr
Beiwert.

- `name: str`
- `V: float`
- `M: float`
- `gamma: float`

### Schnitt

```python
@dataclass(frozen=True)
class Schnitt
```

Ein Schnitt durch einen Kragarm, `s` vom Anschnitt; V und M in SI, als Beträge.

- `arm: Kragarm`
- `s: float`
- `h: float`
- `posten: Tuple[Posten, ...]`
- `fall: Optional[Plattenfall]` – Der Fall der Fussplatte – `None` an der Wand, dort gibt es nur einen.

#### Schnitt.V

```python
@property
def V(self) -> float
```

#### Schnitt.M_mit_vorzeichen

```python
@property
def M_mit_vorzeichen(self) -> float
```

#### Schnitt.M

```python
@property
def M(self) -> float
```

#### Schnitt.lage

```python
@property
def lage(self) -> Lage
```

Die Lage, die an diesem Schnitt zieht.

### Betonbefund

```python
@dataclass(frozen=True)
class Betonbefund
```

Was in Wand und Fussplatte zu rechnen ist: die Bewehrung und was auf beide wirkt.

- `mauer: Mauer`
- `bewehrung: Bewehrung`
- `koerper: Tuple[Koerper, ...]`
- `E_v: float` – Der Erddruck lotrecht am Ende der Fussplatte, charakteristisch, in kN/m.
- `wanddruck: erddruck.Befund` – Der Erddruck auf die Rückseite der Wand.
- `faelle: Tuple[Plattenfall, ...]` – Die Fälle der Fussplatte – siehe Dateikopf.

#### Betonbefund.ohne_pressung

```python
@property
def ohne_pressung(self) -> Optional[Plattenfall]
```

Ein Fall, dessen Resultierende die Sohle verlässt – `None`, wo es keinen gibt.

### beton

```python
def beton(b: Befund, bewehrung: Bewehrung) -> Betonbefund
```

Wand und Fussplatte einer gerechneten Mauer.

### _faelle

```python
def _faelle(m: Mauer, einwirkungen: Sequence[Einwirkung]) -> List[Plattenfall]
```

Die Fälle der Fussplatte – siehe Dateikopf. Der Erdwiderstand zählt in keinem.

### _in_der_wand

```python
def _in_der_wand(b: Betonbefund, s: float) -> List[Posten]
```

Was in der Wand `s` über der Fussplatte wirkt: alles von der Oberkante bis dorthin.

### _bis

```python
def _bis(strecken: Sequence[erddruck.Strecke], z: float) -> List[erddruck.Strecke]
```

Der Verlauf von oben bis in die Tiefe `z`: die letzte Strecke dort abgeschnitten.

### _in_der_platte

```python
def _in_der_platte(b: Betonbefund, fall: Plattenfall, arm: Kragarm, s: float) -> List[Posten]
```

Was auf dem Teil der Fussplatte jenseits des Schnitts wirkt, `s` vom
Anschnitt: die Gewichte mit γ_G, was die Sohle drückt, schon bemessen.

### stellen

```python
def stellen(arm: Kragarm, form: Form, erster: float=0.0) -> List[float]
```

Wo geschnitten wird, als Abstand vom Anschnitt – leer, wo der erste jenseits des Endes liegt.

### schnitte

```python
def schnitte(b: Betonbefund, arm: Kragarm, s: float) -> List[Schnitt]
```

Der Schnitt `s` vom Anschnitt: an der Wand einer, an der Platte je Fall.

### streifen

```python
def streifen(h: float) -> Querschnittsform
```

Der Querschnitt je Meter: ein Rechteck der Höhe `h`.

### Biegestelle

```python
@dataclass(frozen=True)
class Biegestelle
```

Ein Schnitt mit dem Biegewiderstand der Lage, die dort zieht.

- `schnitt: Schnitt`
- `d: float`
- `widerstand: Optional[Biegewiderstand]`

#### Biegestelle.grad

```python
@property
def grad(self) -> float
```

### Querkraftstelle

```python
@dataclass(frozen=True)
class Querkraftstelle
```

Ein Schnitt mit dem Querkraftwiderstand ohne Bügel.

- `schnitt: Schnitt`
- `d: float`
- `m_Rd: float`
- `punkt: Widerstandspunkt`

#### Querkraftstelle.grad

```python
@property
def grad(self) -> float
```

### biegung

```python
def biegung(b: Betonbefund, arm: Kragarm, *, f_yd: float, f_cd: float) -> List[Biegestelle]
```

Je Stelle und Fall das Moment und der Widerstand – leer, wo nichts auskragt.

### widerstand_der_lage

```python
def widerstand_der_lage(bew: Bewehrung, lage: Lage, h: float, *, f_yd: float, f_cd: float) -> Optional[Biegewiderstand]
```

Der Biegewiderstand einer Lage je Meter bei der Dicke `h` – `None`, wo er überbewehrt ist.

### erster_querkraftschnitt

```python
def erster_querkraftschnitt(b: Betonbefund, arm: Kragarm) -> float
```

Wo die Querkraft zuerst geschnitten wird – siehe Dateikopf. Die Zeichnung liest es auch.

### querkraft

```python
def querkraft(b: Betonbefund, arm: Kragarm, *, f_yd: float, f_cd: float, E_s: float, tau_cd: float, k_g: float) -> List[Querkraftstelle]
```

Je Stelle und Fall Querkraft und Widerstand – leer, wo der erste Schnitt jenseits des Endes liegt.

### regeln

```python
def regeln(b: Betonbefund) -> List[str]
```

Welche Regel der Bewehrung nicht eingehalten ist, je ein Satz – siehe Dateikopf.


## Konstanten

- `WEITERE = 8` – So viele Schnitte legt die Rechnung ausser dem ersten auf einen Kragarm.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wahl]]
- [[opencivil.erddruck.wand]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.fundament.schnitte]]
- [[opencivil.nachweis.konstruktive_regeln]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.stuetzmauer.geometrie]]
- [[opencivil.stuetzmauer.kraefte]]

## Gebraucht von

- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.beton]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.kraefte]]
- [[opencivil.web.stuetzmauerdaten]]
