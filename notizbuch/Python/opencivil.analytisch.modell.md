---
erzeugt: 925c31079661
art: modul
tags: [modul]
---
> [!abstract] opencivil/analytisch/modell.py
> das ebene Stabwerk in Zeichen: Vielfache von L, EI, EA, k, q, F und M.
> Paket [[opencivil.analytisch]] · [Quelltext](../../opencivil/analytisch/modell.py)

## VERANTWORTUNG

Was ein analytisches Balkensystem beschreibt, ohne Oberflaeche und ohne
Projekt – wie [[opencivil.stabwerk.eben]] fuer das Balkensystem mit
Zahlen, aber ohne eine einzige Einheit. Jede Zahl hier ist ein Bruch
(`Fraction`) und ein Vielfaches eines Zeichens:

\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=  \=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=
Koordinaten eines Knotens   Vielfache von L
Steifigkeit eines Stabs     Vielfache von EI und EA – oder ∞
Feder eines Lagers          Vielfache von k, die Drehfeder von k_φ
Linienlast                  Vielfache von q, am Anfang und am Ende
Einzellast, Knotenkraft     Vielfache von F
Moment                      Vielfache von M
Lagerverschiebung           Vielfache von L, die Verdrehung in rad
\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=  \=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=

Eine Stelle auf einem Stab ist ein Anteil seiner Laenge, von 0 am Anfang
bis 1 am Ende: so steht die Mitte eines schraegen Stabs der Laenge √2·L
bei 1/2, und jede Stelle bleibt ein Bruch.


## DIE ACHSEN UND VORZEICHEN

Wie im Balkensystem ([[opencivil.stabwerk.eben]]): `x` nach rechts,
`z` nach oben, Drehungen im Gegenuhrzeigersinn. Eine Kraftlast zeigt in
ihre [[opencivil.stabwerk.eben#Lastrichtung|Lastrichtung]], «senkrecht» nach
unten; eine Kraft am Knoten in den Achsen des Systems.


## UNENDLICH STEIF

Ein Stab ohne Dehnung oder ohne Biegung hat `EA = None` oder
`EI = None` – ∞. Gerechnet wird er als Grenzwert
([[opencivil.analytisch.rechnung|rechnung]]).


## VEREINFACHEN

Allgemein bleiben die Verhaeltnisse EA·L²/EI, k·L³/EI und k_φ·L/EI und die
der Lasten offen, und die Formeln tragen alle Zeichen. Grosse Systeme
werden so unlesbar; [[opencivil.analytisch.modell#Vereinfachung|Vereinfachung]] legt darum Verhaeltnisse fest:
alles in EI oder in EA, alle Lasten in q, F oder M.

## Inhalt

### Knoten

```python
@dataclass(frozen=True)
class Knoten
```

Ein Knoten bei `(x·L, z·L)`.

- `name: str`
- `x: Fraction`
- `z: Fraction`

### Stab

```python
@dataclass(frozen=True)
class Stab
```

Ein Stab von Knoten `a` nach `b` mit `EI`- und `EA`-fach der
Zeichen EI und EA – `None` heisst unendlich. Die Gelenke gelten fuer
das Moment am Ende.

- `name: str`
- `a: str`
- `b: str`
- `EI: Faktor = Fraction(1)`
- `EA: Faktor = Fraction(1)`
- `gelenk_a: bool = False`
- `gelenk_b: bool = False`
- `traegt = True` – Jeder Stab traegt – Linienlager wie im Balkensystem gibt es hier nicht.

#### Stab.biegestarr

```python
@property
def biegestarr(self) -> bool
```

#### Stab.dehnstarr

```python
@property
def dehnstarr(self) -> bool
```

### Lager

```python
@dataclass(frozen=True)
class Lager
```

Ein Lager an einem Knoten – je Richtung frei, fest oder eine Feder
([[opencivil.stabwerk.modell#Halt|Halt]]): in x und z ein Vielfaches von
k, um φ eines von k_φ.

- `name: str`
- `knoten: str`
- `x: Halt = FREI`
- `z: Halt = FREI`
- `phi: Halt = FREI`

### Stablast

```python
@dataclass(frozen=True)
class Stablast
```

Eine Last auf einem Stab: eine Linienlast in q, linear von `wert_a`
nach `wert_b`, eine Einzellast in F oder ein Moment in M bei `von`.
Stellen als Anteil der Stablaenge; `bis = None` heisst bis zum Ende.

- `stab: str`
- `art: Lastart`
- `wert_a: Fraction`
- `wert_b: Optional[Fraction] = None` – Am Ende des belasteten Bereichs – `None`: wie am Anfang.
- `richtung: Lastrichtung = Lastrichtung.SENKRECHT`
- `von: Fraction = Fraction(0)`
- `bis: Optional[Fraction] = None`
- `projiziert: bool = False`

#### Stablast.mal

```python
def mal(self, faktor: Fraction) -> 'Stablast'
```

### Knotenlast

```python
@dataclass(frozen=True)
class Knotenlast
```

Eine Last an einem Knoten: Kraefte in F, in x und z des Systems, und ein Moment in M.

- `knoten: str`
- `Fx: Fraction = Fraction(0)`
- `Fz: Fraction = Fraction(0)`
- `M: Fraction = Fraction(0)`

#### Knotenlast.mal

```python
def mal(self, faktor: Fraction) -> 'Knotenlast'
```

### Lagerverschiebung

```python
@dataclass(frozen=True)
class Lagerverschiebung
```

Ein Lager, das sich verschiebt und dreht: um `ux·L` und `uz·L` in den
Achsen des Systems und um `phi` rad im Gegenuhrzeigersinn
([[opencivil.stabwerk.eben#Lagerverschiebung|opencivil.stabwerk.eben.Lagerverschiebung]]).

- `knoten: str`
- `ux: Fraction = Fraction(0)`
- `uz: Fraction = Fraction(0)`
- `phi: Fraction = Fraction(0)`

#### Lagerverschiebung.mal

```python
def mal(self, faktor: Fraction) -> 'Lagerverschiebung'
```

### Steifigkeitsbezug

```python
class Steifigkeitsbezug(Wahl)
```

Worin die Steifigkeiten stehen: allgemein, oder alle in EI oder in EA.

- `ALLGEMEIN = 'allgemein'`
- `EI = 'EI'`
- `EA = 'EA'`

#### Steifigkeitsbezug.beschriftung

```python
@property
def beschriftung(self) -> str
```

### Lastbezug

```python
class Lastbezug(Wahl)
```

Worin die Lasten stehen: allgemein, oder alle in q, in F oder in M.

- `ALLGEMEIN = 'allgemein'`
- `Q = 'q'`
- `F = 'F'`
- `M = 'M'`

#### Lastbezug.beschriftung

```python
@property
def beschriftung(self) -> str
```

### Vereinfachung

```python
@dataclass(frozen=True)
class Vereinfachung
```

Welche Verhaeltnisse festliegen. In EI oder EA steht `EA = ea·EI/L²`,
`k = k·EI/L³` und `k_φ = k_phi·EI/L`; in q, F oder M steht
`F = f·qL` und `M = m·qL²`. Allgemein bleiben sie offen.

- `steifigkeit: Steifigkeitsbezug = Steifigkeitsbezug.ALLGEMEIN`
- `lasten: Lastbezug = Lastbezug.ALLGEMEIN`
- `ea: Fraction = Fraction(1000)`
- `k: Fraction = Fraction(1)`
- `k_phi: Fraction = Fraction(1)`
- `f: Fraction = Fraction(1)`
- `m: Fraction = Fraction(1)`

#### Vereinfachung.steifigkeit_fest

```python
@property
def steifigkeit_fest(self) -> bool
```

#### Vereinfachung.lasten_fest

```python
@property
def lasten_fest(self) -> bool
```

#### Vereinfachung.zeichen

```python
def zeichen(self, zeichen: str) -> Tuple[str, Fraction]
```

Worin eine Last im Zeichen `zeichen` – q, F oder M – gerechnet
wird, und mit welchem Faktor: in q steht `F = f·qL`, also wird
eine Last 1·F zu f·q.

### System

```python
@dataclass
class System
```

- `knoten: List[Knoten] = field(default_factory=list)`
- `staebe: List[Stab] = field(default_factory=list)`
- `lager: List[Lager] = field(default_factory=list)`
- `lastfaelle: List[Lastfall] = field(default_factory=list)`
- `kombinationen: List[Kombination] = field(default_factory=list)`
- `vereinfachung: Vereinfachung = field(default_factory=Vereinfachung)`

#### System.knoten_nach_name

```python
def knoten_nach_name(self) -> Dict[str, Knoten]
```


## Konstanten

- `Faktor = Optional[Fraction]` – Ein Faktor, `None` fuer unendlich.
- `ZEICHEN_DER_LAST = {Lastart.LINIENLAST: 'q', Lastart.EINZELLAST: 'F', Lastart.MOMENT: 'M…` – Je Art einer Last ihr Zeichen.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.stabwerk.eben]]
- [[opencivil.stabwerk.modell]]

## Gebraucht von

- [[opencivil.analytisch.darstellung]]
- [[opencivil.analytisch.herleitung]]
- [[opencivil.analytisch.rechnung]]
- [[opencivil.analytisch.werk]]
- [[opencivil.projekt.aufbau.balkensystem_analytisch]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.web.analytischdaten]]
