---
erzeugt: 34e78b22abe3
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/konstruktive_regeln.py
> die konstruktiven Regeln der Platte.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/konstruktive_regeln.py)

## VERANTWORTUNG

Drei Regeln der Norm haelt die Bewehrung einer Platte ein, gleich wie sie
belastet ist (Benutzer, 2026-12-03: «drei fest, zwei als Hinweis»):

* **Teilung**: die Staebe der Hauptbewehrung – der x-Lagen – liegen
  hoechstens `min(1.2 h; 300 mm)` auseinander (SIA 262:2025, 5.5.3.1);
* **lichter Abstand**: zwischen zwei Staeben einer Lage bleibt mindestens
  `max(D_max; ⌀; 20 mm)` frei (5.2.3.2), in jeder Lage;
* **Buegelgehalt**: traegt die Platte Buegel, ist ihr Gehalt mindestens der
  von Gl. (116) (5.5.3.4 mit 5.5.2.2).

Eingegebene Bewehrung, die eine verletzt, ist rot wie jeder Nachweis, der
nicht aufgeht. Zwei Regeln laesst die Norm mit Ausnahmen zu, und sie stehen
darum nur als grauer Hinweis da, in der Herleitung und bei der Bewehrung:
Staebe dicker als 30 mm (5.2.1) und eine Querbewehrung unter 20 % der
Hauptbewehrung ihrer Seite (5.5.3.2).


## BEREICH DER GROESSTEN BEANSPRUCHUNG

Die Teilung gilt dort. Das Werkzeug nimmt an, der Querschnitt der Platte sei
dieser Bereich – er ist der, den man nachweist. Wo er es nicht ist, schaltet
man die Regeln aus; ausgeschaltet rechnen sie still weiter wie jeder Nachweis.


## DIE SUCHE

Die Bewehrungssuche haelt dieselben Regeln ein, statt gegen sie zu suchen
([[opencivil.bewehrungssuche]]): sie versucht keine Teilung ueber
`s_max`, keinen Schritt unter den lichten Abstand und keinen Buegel unter
dem kleinsten Gehalt – mit denselben Funktionen wie hier. Gegen eine
y-Lage, die der Benutzer gelegt hat, koennte sie nichts tun.


## GRUND UND ZULAGE

Liegen in einer Lage beide, liegen sie abwechselnd: jeder Stab der weiter
geteilten Reihe mitten zwischen zwei Staeben der enger geteilten
([[opencivil.nachweis.konstruktive_regeln#lagenabstaende|lagenabstaende]]) – nach Vorgabe, nicht nachgeschlagen. Gleich
geteilt halbiert die Zulage so die Teilung; verschieden geteilt bleibt die
engere der groesste Achsabstand.


## EINHEITEN

Alles in SI-Basis.

## Inhalt

### groesste_teilung

```python
def groesste_teilung(h: float) -> float
```

Die groesste Teilung der Hauptbewehrung einer Platte der Dicke `h` (5.5.3.1).

### kleinster_lichter_abstand

```python
def kleinster_lichter_abstand(d_max: float, durchmesser: Sequence[float]) -> float
```

Der kleinste lichte Abstand zwischen Staeben dieser Durchmesser (5.2.3.2).

### buegelgehalt

```python
def buegelgehalt(a_s: float, s_x: float, s_y: float) -> float
```

Der Gehalt eines Buegelrasters: ein Schenkel `a_s` je Flaeche `s_x · s_y`.

### kleinster_buegelgehalt

```python
def kleinster_buegelgehalt(f_ck: float, f_yk: float) -> float
```

Der kleinste Gehalt einer Querkraftbewehrung, Gl. (116) – Festigkeiten in Pa.

### Stabreihe

```python
@dataclass(frozen=True)
class Stabreihe
```

Gleiche Staebe in gleichem Abstand – ein Posten einer Lage, in m.

- `durchmesser: float`
- `teilung: float`

### lagenabstaende

```python
def lagenabstaende(reihen: Sequence[Stabreihe]) -> Tuple[float, float]
```

Groesster Achsabstand und lichter Abstand einer Lage aus einer oder zwei
Reihen – zwei liegen abwechselnd (siehe Dateikopf). Der kleinste lichte
Abstand liegt dann zwischen einem Stab der engeren Reihe und dem der
anderen daneben.

### Regelfall

```python
@dataclass
class Regelfall(Fallausgang)
```

Wie eine Regel an einer Lage – oder an den Buegeln – ausging.

- `regel: str`
- `lage: Optional[int] = None`

### Regelbefund

```python
@dataclass
class Regelbefund(Fallbefund)
```

Die Faelle in der Folge ihrer Urteile, dazu die grauen Hinweise.

- `hinweise: List[str] = field(default_factory=list)`

### _Reihe

```python
@dataclass(frozen=True)
class _Reihe
```

Ein Posten in der Herleitung: Bezug, Teilung als Wert und die Zahlen.

- `posten: Postenbezug`
- `teilung: Wert`
- `reihe: Stabreihe`

### _mm

```python
def _mm(si: float) -> str
```

Eine Laenge in mm fuer einen Satz: ganz, wo sie ganz ist, sonst auf 0.1 mm.

### KonstruktiveRegeln

```python
class KonstruktiveRegeln(Nachweis)
```

Teilung, lichter Abstand und Buegelgehalt einer Platte – siehe Dateikopf.

- `THEMA = T('Konstruktive Regeln')`
- `ART = 'KR'`
- `EINLEITUNG = T('Drei Regeln der Norm hält die Bewehrung einer Platte ein, gleich w…`

#### KonstruktiveRegeln.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

#### KonstruktiveRegeln._reihe

```python
def _reihe(self, p: Protokoll, e: Eingaben, werte: Zwischenwerte, q: Postenbezug) -> _Reihe
```

Ein Posten als Reihe: seine Teilung – angegeben, oder aus der
Stabzahl ueber die Breite seiner Richtung, mit ihrer Zeile.

#### KonstruktiveRegeln._teilung

```python
def _teilung(self, p: Protokoll, werte: Zwischenwerte, n: int, reihen: List[_Reihe], s_max: Wert) -> Regelfall
```

Der groesste Achsabstand einer x-Lage gegen `s_max`.

#### KonstruktiveRegeln._abstand

```python
def _abstand(self, p: Protokoll, e: Eingaben, werte: Zwischenwerte, n: int, reihen: List[_Reihe]) -> Regelfall
```

Der lichte Abstand einer Lage gegen den kleinsten.

#### KonstruktiveRegeln._buegelgehalt

```python
def _buegelgehalt(self, p: Protokoll, e: Eingaben, werte: Zwischenwerte) -> Regelfall
```

Der Gehalt der Buegel gegen Gl. (116). Eine Stabzahl in y gilt ueber
die betrachtete Breite `b` – wie im Querkraftnachweis.

#### KonstruktiveRegeln._hinweise

```python
def _hinweise(self, e: Eingaben) -> List[str]
```

Was die Norm nur mit Ausnahmen zulaesst: dicke Staebe (5.2.1) und
eine schwache Querbewehrung (5.5.3.2) – grau, kein Urteil.

#### KonstruktiveRegeln._je_meter

```python
def _je_meter(self, e: Eingaben, seite: Zugseite, richtung: Richtung) -> float
```

Die Bewehrung einer Richtung auf einer Seite, je Meter Breite.


## Konstanten

- `REFERENZ_TEILUNG = 'SIA 262:2025, 5.5.3.1'`
- `TEILUNG_IN_DICKEN = 1.2` – Die groesste Teilung der Hauptbewehrung: so viele Plattendicken ...
- `TEILUNG_HOECHSTENS = 0.3` – ... und hoechstens so viel, in m.
- `REFERENZ_ABSTAND = 'SIA 262:2025, 5.2.3.2'`
- `ABSTAND_MINDESTENS = 0.02` – Der lichte Abstand zweier Staebe wenigstens, in m – dazu Groesstkorn und Durchmesser.
- `REFERENZ_BUEGEL = normstelle('SIA 262:2025, 5.5.3.4; 5.5.2.2, Gl. (116)')`
- `GEHALT_GRUNDWERT = 0.001` – Gl. (116): der kleinste Gehalt bei f_ck = 30 N/mm² und f_yk = 500 N/mm².
- `F_CK_BEZUG = 30000000.0`
- `F_YK_BEZUG = 500000000.0`
- `REFERENZ_DURCHMESSER = 'SIA 262:2025, 5.2.1'`
- `DURCHMESSER_AUSNAHME = 0.03` – Dicker als das nur ausnahmsweise, in m ...
- `DURCHMESSER_HOECHSTENS = 0.04` – ... und dicker als das sieht die Norm keine Staebe vor.
- `REFERENZ_QUER = 'SIA 262:2025, 5.5.3.2'`
- `QUER_ANTEIL = 0.2` – Die Querbewehrung einer Seite wenigstens, als Anteil ihrer Hauptbewehrung.
- `ABWECHSELND = T('Grundbewehrung und Zulage liegen abwechselnd: jeder Stab der weite…` – Was die Herleitung zu Grund und Zulage annimmt – siehe Dateikopf.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.querkraft_buegel]]
- [[opencivil.querschnitt.lagenaufbau]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.zugseite]]

## Gebraucht von

- [[opencivil.bewehrungssuche.bewertung]]
- [[opencivil.bewehrungssuche.buegel]]
- [[opencivil.bewehrungssuche.laengs]]
- [[opencivil.fundament.ausbildung]]
- [[opencivil.projekt.aufbau.platte]]
- [[opencivil.stuetzmauer.schnitte]]

## Formeln aus diesem Modul

- [[Grösste Teilung der Hauptbewehrung]] · `KonstruktiveRegeln.pruefe`
- [[Grösster Achsabstand einer Lage]] · `KonstruktiveRegeln._teilung`
- [[Kleinster lichter Abstand der Bewehrung]] · `KonstruktiveRegeln._abstand`
- [[Kleinster Querkraftbewehrungsgehalt]] · `KonstruktiveRegeln._buegelgehalt`
- [[Lichter Abstand einer Lage]] · `KonstruktiveRegeln._abstand`
- [[Querkraftbewehrungsgehalt einer Platte]] · `KonstruktiveRegeln._buegelgehalt`
