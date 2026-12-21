---
erzeugt: 29f98ffe3b87
art: modul
tags: [modul]
---
> [!abstract] opencivil/querschnitt/werkstoffgesetz.py
> Spannungs-Dehnungs-Beziehungen.
> Paket [[opencivil.querschnitt]] · [Quelltext](../../opencivil/querschnitt/werkstoffgesetz.py)

## VERANTWORTUNG

Jedes Werkstoffgesetz ist ein Objekt, das rechnet und sich selbst als Formel
schreibt – dieselben Werte, dieselben Aeste. Beton: die
Parabel-Rechteck-Beziehung (SIA 262:2025, 4.2.1.5 mit Figur 12, 4.2.1.6,
[[opencivil.querschnitt.werkstoffgesetz#Betongesetz|Betongesetz]]), der Spannungsblock 0.85·x (4.2.1.5,
[[opencivil.querschnitt.werkstoffgesetz#Spannungsblock|Spannungsblock]]) und ungerissen linear ([[opencivil.querschnitt.werkstoffgesetz#BetonUngerissen|BetonUngerissen]],
4.1.4.1.4). Bis 2026-11-25 gab es dazu den Beton linear ohne Zug, fuer die
gestrichene Rechenart «elastisch» ([[opencivil.querschnitt.gesetzwahl]]).
Betonstahl: bilinear, auf Zug und Druck getrennt begrenzt
([[opencivil.querschnitt.werkstoffgesetz#Stahlgesetz|Stahlgesetz]], 4.2.2.2 mit Figur 16), oder nur auf Zug. Baustahl:
elastisch – ideal plastisch, in Zug und Druck gleich
([[opencivil.querschnitt.werkstoffgesetz#Baustahlgesetz|Baustahlgesetz]], SIA 263:2013), mit einer Grenzdehnung nach Vorgabe.
Spannstahl: elastisch – ideal plastisch, nur auf Zug
([[opencivil.querschnitt.werkstoffgesetz#Spannstahlgesetz|Spannstahlgesetz]], 4.2.3.3 mit Figur 17). Holz: linear bis zum
Bruch ([[opencivil.querschnitt.werkstoffgesetz#Holzgesetz|Holzgesetz]], SIA 265:2012, 3.1.2.1), oder auf Druck
elastisch-plastisch ([[opencivil.querschnitt.werkstoffgesetz#HolzPlastisch|HolzPlastisch]], 3.1.2.2).

Bis 2026-10-16 rechneten Funktionen im Loeser, und gedruckt wurden Klassen
mit Platzhaltern oder Formeln von Hand. Jenseits von eps_c2d und beim
gedrueckten Stahl stand in der Herleitung etwas anderes, als gerechnet wurde.


## IN DIE HERLEITUNG

Jedes Gesetz schreibt sich selbst ([[opencivil.querschnitt.werkstoffgesetz#Gesetz.protokoll|Gesetz.protokoll]]): als Formel mit
den Zeichen der Werte, mit denen es rechnet, unter dem Namen seiner Seite im
Notizbuch, und danach diese Werte. Die Werte bringt, wer schreibt – je
Rolle ([[opencivil.querschnitt.werkstoffgesetz#Konstanten|Werte]]), denn wie ein Kennwert im Rechenwerk heisst, weiss die
Platte anders als der gezeichnete Querschnitt. Bis 2026-10-17 schrieben fuenf
Stellen die Gesetze an, jede mit eigener Weiche nach Art des Gesetzes.


## JENSEITS DER GRENZDEHNUNG

Null: eine Faser jenseits ihrer Bruchstauchung oder Bruchdehnung traegt
nicht, und eine Suche bleibt im gueltigen Bereich. Auf der Grenze selbst
gilt das Gesetz – auch um eine Rundung darueber ([[opencivil.querschnitt.werkstoffgesetz#Konstanten|RUNDUNG]]): wer den
Rand abfaehrt, die genaue Resistenzlinie, legt eine Lage genau auf `eps_ud`,
und die darf nicht an der letzten Stelle auf null kippen. Bis 2026-10-16
hielt der Loeser die Grenze hart und die Linie gar nicht – zwei Gesetze fuer
eines.


## VORZEICHEN (im ganzen Querschnittsmodul gleich)

```
Dehnung   eps > 0  =  Zug
Spannung  sig > 0  =  Zug
```


## SCHNELL

Die Gesetze laufen in der Faserintegration hunderttausendfach. Jedes baut
darum einmal seine Funktion (`funktion`) mit blanken SI-Zahlen; die Fasern
rufen sie unmittelbar, ohne den Umweg ueber `__call__`
([[opencivil.querschnitt.fasern]]). Wer `funktion` aendert, misst: ein
`max()` statt eines Vergleichs kostete 28 ms je Platte.

## Inhalt

### k_sigma

```python
def k_sigma(E_c: float, f_c: float) -> float
```

Der Beiwert der Parabel zum Modul `E_c`: `E_c/(400·f_c)`, nie unter 1.

### anteil_punkt_c

```python
def anteil_punkt_c(eps_c1d: float, eps_c2d: float) -> float
```

Wo der Punkt C liegt, als Anteil der Hoehe ab dem gedrueckten Rand:
`1 - eps_c1d/eps_c2d`. Ist der ganze Querschnitt gedrueckt, laufen die
Ebenen des Bruchs durch ihn, mit der Stauchung `-eps_c1d` – der reine
Druck endet darum bei `-eps_c1d`, nicht bei `-eps_c2d`. Bis
2026-10-16 stand die Formel dreimal da: im Faecher der Platte, in ihren
Grenzen und in der Interaktion des gezeichneten Querschnitts.

### _gebaut

```python
def _gebaut(gesetz, funktion: Funktion) -> None
```

Legt die Funktion an ein eingefrorenes Gesetz – einmal, beim Bauen.

### Gesetz

```python
@dataclass(frozen=True)
class Gesetz
```

Was jedes Werkstoffgesetz ist: es rechnet – `funktion`, einmal gebaut,
mit blanken SI-Zahlen –, es heisst wie seine Seite im Notizbuch
([[opencivil.querschnitt.werkstoffgesetz#Gesetz|NAME]]), und es schreibt sich selbst in eine Herleitung
([[opencivil.querschnitt.werkstoffgesetz#Gesetz.protokoll|protokoll]]). `mittel` hat nur ein Gesetz, das springt
([[opencivil.querschnitt.werkstoffgesetz#Spannungsblock.mittel|Spannungsblock.mittel]]).

- `NAME: ClassVar[str] = ''` – Die Seite im Notizbuch – gleich, wer das Gesetz unter welchem Titel aufschreibt.
- `WORT: ClassVar[str] = ''` – Wie ein Titel das Gesetz nennt: «Beton, Parabel-Rechteck».
- `REFERENZ: ClassVar[str] = ''` – Die Normstelle, wo es eine hat.
- `ROLLEN: ClassVar[Tuple[str, ...]] = ()` – Die Rollen seiner Werte ([[opencivil.querschnitt.werkstoffgesetz#Konstanten|Werte]]), in der Folge der Angabe.
- `WERTTITEL: ClassVar[str] = T('Werte des Betons')` – Was die Zeile mit den Werten heisst.
- `mittel: ClassVar[Optional[Callable[[float, float], float]]] = None`
- `NUR_DRUCK: ClassVar[bool] = False` – Ob es nur Druck traegt: gedehnt ist seine Spannung null. Die Summe ueber die Fasern ([[opencivil.querschnitt.fasern#Faserquerschnitt.kraefte|kraefte]]) fragt es dann fuer die gezogenen gar nicht erst.
- `funktion: Funktion = field(init=False, repr=False, compare=False)`

#### Gesetz.fliessbereich

```python
@property
def fliessbereich(self) -> Optional[Tuple[float, float]]
```

Zwischen welchen Dehnungen das Gesetz elastisch bleibt – jenseits
fliesst es: beim Stahl `±f/E`, beim Holz, das auf Druck plastisch
rechnet, `-f_c/E` bis ohne Grenze. `None` bei einem Gesetz, das
nicht fliesst: der Beton ist von Anfang an nichtlinear, das lineare
Holz bricht. Danach fragt der Fliessbeginn einer Linie an den Flaechen
eines Querschnitts ([[opencivil.querschnitt.interaktion#Richtung|fliessgrenzen]]).

#### Gesetz.spannung

```python
def spannung(self, eps: float) -> float
```

Spannung in N/m^2 zur Dehnung `eps`. Zug positiv.

#### Gesetz.formel

```python
def formel(self, werte: Werte) -> str
```

Das Gesetz als Formel, mit den Zeichen von `werte`.

#### Gesetz.protokoll

```python
def protokoll(self, p: Protokoll, werte: Werte, *, titel: str, basis: str='') -> None
```

Das Gesetz in die Herleitung, so wie gerechnet wird: die Formel mit den
Zeichen von `werte` und danach diese Werte. `basis` ordnet die
Zwischenwerte zu, wo ein Gesetz welche hat.

### Betongesetz

```python
@dataclass(frozen=True)
class Betongesetz(Gesetz)
```

Parabel-Rechteck-Beziehung nach SIA 262:2025, 4.2.1.5 (Figur 12) und
4.2.1.6, Gl. (27). Die Norm schreibt `zeta` fuer `eta`.

Mit `eta = |eps| / eps_c1d` gilt fuer den Druckbereich:

```
          k_sigma * eta - eta^2
sig = f_cd -----------------------      für 0 <= |eps| <= eps_c1d
          1 + (k_sigma - 2) * eta

sig = f_cd                              für eps_c1d < |eps| <= eps_c2d
```

Jenseits von `eps_c2d` null – siehe Dateikopf.

- `NAME = T('Parabel-Rechteck-Beziehung des Betons')`
- `WORT = T('Beton, Parabel-Rechteck')`
- `REFERENZ = 'SIA 262:2025, 4.2.1.5, Figur 12; 4.2.1.6, (27)'`
- `ROLLEN = ('f_c', 'eps_c1d', 'eps_c2d')`
- `NUR_DRUCK = True`
- `f_cd: float` – Festigkeit in N/m^2 (positiver Betrag) – je nach Werkstoffsatz `f_cd` oder `f_ck`.
- `eps_c1d: float` – Dehnung am Ende des ansteigenden Astes (positiver Betrag).
- `eps_c2d: float` – Bruchdehnung (positiver Betrag).
- `k_sigma: float` – Gerechnet wird mit mindestens [[opencivil.querschnitt.werkstoffgesetz#Konstanten|K_SIGMA_MIN]] – siehe dort.

#### Betongesetz.mit_modul

```python
@classmethod
def mit_modul(cls, *, f_c: float, E_c: float, eps_c1d: float, eps_c2d: float) -> 'Betongesetz'
```

Das Gesetz zum Modul `E_c` – `k_sigma` aus [[opencivil.querschnitt.werkstoffgesetz#k_sigma|k_sigma]], die eine Stelle.

#### Betongesetz.formel

```python
def formel(self, werte: Werte) -> str
```

#### Betongesetz.protokoll

```python
def protokoll(self, p: Protokoll, werte: Werte, *, titel: str, basis: str='') -> None
```

Vorab der Beiwert der Parabel, aus dem Modul `E_c` der Werte.

#### Betongesetz.latex

```python
def latex(self, f: str='f_{cd}') -> str
```

Als Formel – `f` ist das Zeichen der Festigkeit, `f_{ck}` bei charakteristischen Werten.

### Spannungsblock

```python
@dataclass(frozen=True)
class Spannungsblock(Gesetz)
```

Der vereinfachte, rechteckige Spannungsverlauf des Betons.

Unterhalb von `(1 - 0.85) * eps_c2d` keine Spannung, darueber
durchgehend `f_cd`. Liegt der gedrueckte Rand bei `eps_c2d` – im
Bruchzustand –, ist das genau der Block der Hoehe `0.85 x`, mit dem die
Handrechnung rechnet. Als Gesetz gilt er auch dort, wo der Rand nicht bei
`eps_c2d` liegt; so setzt ihn die Interaktionslinie des gezeichneten
Querschnitts ein.

Der Block steht in SIA 262:2025, 4.2.1.5 mit Figur 12: ein Rechteck der
Hoehe 0.85·x mit der Spannung f_cd. Die Schwelle `(1 - 0.85)·eps_c2d`
bildet ihn nach, wo der Rand `eps_c2d` erreicht; dass sie auch bei
kleinerer Randstauchung gilt (Rand bei 2 ‰: Block 0.74·x), ist eine
Vorgabe – die Norm regelt diesen Fall nicht.

- `NAME = T('Spannungsblock des Betons')`
- `WORT = T('Beton, Spannungsblock {BLOCKANTEIL}·x', BLOCKANTEIL=BLOCKANTEIL)`
- `REFERENZ = 'SIA 262:2025, 4.2.1.5, Figur 12'`
- `ROLLEN = ('f_c', 'eps_c2d')`
- `NUR_DRUCK = True`
- `f_cd: float` – Festigkeit des Blocks in N/m^2 (positiver Betrag) – je nach Werkstoffsatz `f_cd` oder `f_ck`.
- `eps_c2d: float` – Bruchdehnung (positiver Betrag).

#### Spannungsblock.eps_knick

```python
@property
def eps_knick(self) -> float
```

Ab dieser Stauchung (Betrag) setzt der Block ein.

#### Spannungsblock.mittel

```python
def mittel(self, eps_a: float, eps_b: float) -> float
```

Die mittlere Spannung, wenn die Dehnung linear von `eps_a` nach
`eps_b` laeuft – genau: `f_cd` mal der Anteil, der im Block liegt,
zwischen dem Knick und `-eps_c2d`.

Der Block springt. In der Mitte einer Faser gelesen, springt darum auch
N, sobald eine Faser den Knick ueberschreitet – am Kastentraeger um
gut 20 kN –, und keine Ebene trifft N_Ed genau. Ueber die Faser
gemittelt, waechst N stetig.

#### Spannungsblock.formel

```python
def formel(self, werte: Werte) -> str
```

#### Spannungsblock.latex

```python
def latex(self, f: str='f_{cd}') -> str
```

Als Formel – `f` ist das Zeichen der Festigkeit, `f_{ck}` bei charakteristischen Werten.

### Stahlgesetz

```python
@dataclass(frozen=True)
class Stahlgesetz(Gesetz)
```

Bilineare Beziehung nach SIA 262:2025, 4.2.2.2 (Figur 16), ohne
Verfestigung, wie 4.2.2.5 es zulaesst.

Zug und Druck werden getrennt begrenzt. Die Norm setzt beide gleich
(4.2.2.2); ein eigener Stahl darf auf Druck eine andere Fliessgrenze
haben. Den Stahl, der gedrueckt nichts traegt, rechnet [[opencivil.querschnitt.werkstoffgesetz#StahlNurZug|StahlNurZug]].

- `NAME = T('Bilineare Beziehung des Betonstahls')`
- `WORT = T('Stahl, bilinear')`
- `REFERENZ = 'SIA 262:2025, 4.2.2.2, Figur 16; 4.2.2.5'`
- `ROLLEN = ('f_s', 'f_s_druck', 'E_s', 'eps_ud')`
- `WERTTITEL = T('Werte des Stahls')`
- `E_s: float` – Elastizitaetsmodul in N/m^2.
- `f_yd: float` – Fliessgrenze auf Zug in N/m^2 – je nach Werkstoffsatz `f_yd` oder `f_yk`.
- `f_yd_druck: float` – Fliessgrenze auf Druck in N/m^2 (positiver Betrag).
- `eps_ud: float` – Grenzdehnung (positiver Betrag).

#### Stahlgesetz.eps_yd

```python
@property
def eps_yd(self) -> float
```

#### Stahlgesetz.fliessbereich

```python
@property
def fliessbereich(self) -> Tuple[float, float]
```

Elastisch bis zu den Plateaus, auf Zug und auf Druck.

#### Stahlgesetz.formel

```python
def formel(self, werte: Werte) -> str
```

#### Stahlgesetz.latex

```python
def latex(self, zug: str='f_{yd}', druck: str='f_{yd}^{-}') -> str
```

Als Formel – `zug` und `druck` sind die Zeichen der Plateaus.

### StahlNurZug

```python
@dataclass(frozen=True)
class StahlNurZug(Stahlgesetz)
```

Der Stahl der Handrechnung: gedrueckt traegt er nichts – so laesst sie
die Druckbewehrung weg. Er hat seine eigene Seite, keine Normstelle und
kein Plateau auf Druck. Bis 2026-11-10 war er ein Schalter `nur_zug`
am [[opencivil.querschnitt.werkstoffgesetz#Stahlgesetz|Stahlgesetz]], nach dem sechs Stellen fragten.

- `NAME = STAHL_NUR_ZUG`
- `WORT = T('Stahl, nur auf Zug')`
- `REFERENZ = ''`
- `ROLLEN = ('f_s', 'E_s', 'eps_ud')`

#### StahlNurZug.aus

```python
@classmethod
def aus(cls, stahl: Stahlgesetz) -> 'StahlNurZug'
```

Derselbe Stahl, nur auf Zug.

#### StahlNurZug.formel

```python
def formel(self, werte: Werte) -> str
```

#### StahlNurZug.latex

```python
def latex(self, zug: str='f_{yd}', druck: str='') -> str
```

Als Formel – `zug` ist das Zeichen des Plateaus; ein Druckplateau gibt es nicht.

### Baustahlgesetz

```python
@dataclass(frozen=True)
class Baustahlgesetz(Stahlgesetz)
```

Baustahl, elastisch – ideal plastisch und in Zug und Druck gleich: mit
`E_a` bis zur Streckgrenze, dann waagrecht bis zur Grenzdehnung. SIA
263:2013 nennt die Kennwerte (3.2.2.1, Tabelle 1) und den Bemessungswert
(4.1.1), keine Linie; die Grenzdehnung ist nach Vorgabe, nicht
nachgeschlagen ([[opencivil.material.baustahl#Konstanten|DUKTILITAET]]).

- `NAME = T('Elastisch-plastische Beziehung des Baustahls')`
- `WORT = T('Baustahl, elastisch-plastisch')`
- `REFERENZ = 'SIA 263:2013, 3.2.2.1; 4.1.1 – die Grenzdehnung nach Vorgabe'`
- `ROLLEN = ('f_s', 'E_s', 'eps_ud')`

#### Baustahlgesetz.gleich

```python
@classmethod
def gleich(cls, E_a: float, f_yd: float, eps_ud: float) -> 'Baustahlgesetz'
```

In Zug und Druck dieselbe Streckgrenze `f_yd` (in N/m^2).

#### Baustahlgesetz.formel

```python
def formel(self, werte: Werte) -> str
```

#### Baustahlgesetz.latex

```python
def latex(self, zug: str='f_{yd}', druck: str='') -> str
```

Als Formel – `zug` ist das Zeichen der Streckgrenze, auf Druck dieselbe.

### Profilblechgesetz

```python
class Profilblechgesetz(Baustahlgesetz)
```

Profilblechstahl nach SIA 264:2014 wie der Baustahl: elastisch – ideal
plastisch, in Zug und Druck gleich, mit `f_ypd = f_yp/γ_ap` (4.1.3,
(1)). Die Grenzdehnung ist nach Vorgabe, nicht nachgeschlagen
([[opencivil.material.profilblech]]).

- `NAME = T('Elastisch-plastische Beziehung des Profilblechstahls')`
- `WORT = T('Profilblechstahl, elastisch-plastisch')`
- `REFERENZ = 'SIA 264:2014, 3.1.1; 4.1.3 – die Grenzdehnung nach Vorgabe'`

### Spannstahlgesetz

```python
@dataclass(frozen=True)
class Spannstahlgesetz(Gesetz)
```

Spannstahl nach SIA 262:2025, Figur 17: mit `E_p` bis zur Fliessgrenze,
dann waagrecht bis `eps_ud` – ohne die Verfestigung, die 4.2.3.6
zuliesse, ideal plastisch wie 4.2.3.5. Die Figur zeigt nur den Zug
(4.2.3.3); gedrueckt traegt der Spannstahl hier nichts – nach Vorgabe,
nicht nachgeschlagen. Ein vorgespanntes Glied kommt dort nie hin: seine
Vordehnung ist groesser als jede Stauchung des Betons.

`E_p` ist der Modul des Erzeugnisses: 200 GPa fuer Draehte und Staebe,
195 GPa fuer Litzen (3.3.2.4).

- `NAME = T('Bilineare Beziehung des Spannstahls')`
- `WORT = T('Spannstahl, bilinear')`
- `REFERENZ = 'SIA 262:2025, 4.2.3.3, Figur 17; 4.2.3.5'`
- `ROLLEN = ('f_p', 'E_p', 'eps_ud')`
- `WERTTITEL = T('Werte des Spannstahls')`
- `E_p: float` – Elastizitaetsmodul in N/m^2.
- `f_pd: float` – Fliessgrenze in N/m^2 – je nach Werkstoffsatz `f_pd` oder `f_p0.1k`.
- `eps_ud: float` – Bruchdehnung, positiv.

#### Spannstahlgesetz.eps_pd

```python
@property
def eps_pd(self) -> float
```

Wo das Fliessen beginnt.

#### Spannstahlgesetz.formel

```python
def formel(self, werte: Werte) -> str
```

#### Spannstahlgesetz.latex

```python
def latex(self, zug: str='f_{pd}') -> str
```

Als Formel – `zug` ist das Zeichen der Fliessgrenze.

### Holzgesetz

```python
@dataclass(frozen=True)
class Holzgesetz(Gesetz)
```

Holz nach SIA 265:2012, 3.1.2.1: linear bis zum Bruch – auf Zug bis
`f_t`, auf Druck bis `f_c`, beides in Faserrichtung; jenseits traegt
es nichts mehr. Die Werte sind Bemessungswerte der Tabellen 6 und 7.

- `NAME = T('Lineare Beziehung des Holzes')`
- `WORT = T('Holz, linear')`
- `REFERENZ = 'SIA 265:2012, 3.1.2.1'`
- `ROLLEN = ('f_t', 'f_c', 'E')`
- `WERTTITEL = T('Werte des Holzes')`
- `E: float` – Elastizitaetsmodul in Faserrichtung, in N/m^2.
- `f_t: float` – Zugfestigkeit in Faserrichtung, in N/m^2, positiv.
- `f_c: float` – Druckfestigkeit in Faserrichtung, in N/m^2, positiv.

#### Holzgesetz.eps_t

```python
@property
def eps_t(self) -> float
```

Wo es auf Zug bricht.

#### Holzgesetz.eps_c

```python
@property
def eps_c(self) -> float
```

Wo es auf Druck die Festigkeit erreicht, positiv.

#### Holzgesetz.grenzstauchung

```python
@property
def grenzstauchung(self) -> float
```

Bis wohin es auf Druck traegt, positiv: linear bis zur Festigkeit, `eps_c`.

#### Holzgesetz.formel

```python
def formel(self, werte: Werte) -> str
```

#### Holzgesetz.latex

```python
def latex(self, f_t: str='f_{t,0,d}', f_c: str='f_{c,0,d}', E: str='E_{0,mean}') -> str
```

Als Formel, mit den Zeichen der Festigkeiten und des Moduls.

### HolzPlastisch

```python
@dataclass(frozen=True)
class HolzPlastisch(Holzgesetz)
```

Holz, auf Druck elastisch-plastisch (SIA 265:2012, 3.1.2.2): bei `f_c`
waagrecht weiter bis `eps_cu`; auf Zug linear bis zum Bruch wie
[[opencivil.querschnitt.werkstoffgesetz#Holzgesetz|Holzgesetz]]. Die Grenzstauchung ist nach Vorgabe, nicht
nachgeschlagen ([[opencivil.material.holz#Konstanten|STAUCHBARKEIT]]).

- `NAME = T('Elastisch-plastische Beziehung des Holzes')`
- `WORT = T('Holz, auf Druck elastisch-plastisch')`
- `REFERENZ = 'SIA 265:2012, 3.1.2.2 – die Grenzstauchung nach Vorgabe'`
- `ROLLEN = ('f_t', 'f_c', 'E', 'eps_cu')`
- `eps_cu: float` – Grenzstauchung, positiv.

#### HolzPlastisch.grenzstauchung

```python
@property
def grenzstauchung(self) -> float
```

Bis wohin es auf Druck traegt: bis zur Grenzstauchung `eps_cu`.

#### HolzPlastisch.fliessbereich

```python
@property
def fliessbereich(self) -> Tuple[float, float]
```

Elastisch bis zur Festigkeit auf Druck; auf Zug bricht es, ohne zu fliessen.

#### HolzPlastisch.formel

```python
def formel(self, werte: Werte) -> str
```

#### HolzPlastisch.latex

```python
def latex(self, f_t: str='f_{t,0,d}', f_c: str='f_{c,0,d}', E: str='E_{0,mean}', eps_cu: str='\\varepsilon_{cu}') -> str
```

Als Formel – wie [[opencivil.querschnitt.werkstoffgesetz#Holzgesetz.latex|Holzgesetz.latex]], mit der Grenzstauchung.

### _stahlfunktion

```python
def _stahlfunktion(E_s: float, f: float, f_druck: float, eps_ud: float) -> Funktion
```

Die Funktion des Stahls, je Fall eine eigene: in der Schleife entscheidet
sie nichts, was schon beim Bauen feststeht. Sind beide Plateaus gleich –
bei den Normsorten –, rechnet sie mit dem Betrag.

### BetonUngerissen

```python
@dataclass(frozen=True)
class BetonUngerissen(Gesetz)
```

Beton linear in beiden Richtungen – der ungerissene Vergleichszustand.

Ohne Abminderung im Zug und ohne Abbruch bei `f_ct`. Das ist Absicht:
gebraucht wird die *Steifigkeit* des ungerissenen Querschnitts, und wo er
reisst, sagt das Rissmoment – oberhalb davon gilt die Linie gerissen,
dieser Zustand steht dort nur noch zum Vergleich. Ein Gesetz, das bei
`f_ct` abfiele, waere ausserdem nicht mehr monoton, und die Bisektion
des Loesers braucht Monotonie.

- `NAME = T('Beton ungerissen, in Druck und Zug')`
- `WORT = T('Beton, linear in Druck und Zug')`
- `REFERENZ = 'SIA 262:2025, 4.1.4.1.4'`
- `ROLLEN = ('E_c',)`
- `E_c: float`

#### BetonUngerissen.formel

```python
def formel(self, werte: Werte) -> str
```

#### BetonUngerissen.latex

```python
def latex(self, E: str='E_{c,eff}') -> str
```

Als Formel – `E` ist der Modul.

### Dehnungsebene

```python
@dataclass(frozen=True)
class Dehnungsebene
```

Eine ebene Dehnungsverteilung ueber die Querschnittshoehe.

Die Bernoulli-Hypothese steckt genau hier: die Dehnung ist linear ueber z.
`z` wird von der Oberkante nach unten gemessen.

- `eps_oben: float` – Dehnung an der Oberkante (z = 0).
- `eps_unten: float` – Dehnung an der Unterkante (z = h).
- `h: float` – Querschnittshoehe in m.

#### Dehnungsebene.durch_zwei_punkte

```python
@classmethod
def durch_zwei_punkte(cls, eps_a: float, z_a: float, eps_b: float, z_b: float, h: float) -> 'Dehnungsebene'
```

Legt die Ebene durch zwei Dehnungspunkte – so wird der Fächer aufgebaut.

#### Dehnungsebene.bei

```python
def bei(self, z: float) -> float
```

Dehnung auf der Hoehe `z` (von Oberkante nach unten).

#### Dehnungsebene.kruemmung

```python
@property
def kruemmung(self) -> float
```

Kruemmung in 1/m.

#### Dehnungsebene.nulllinie

```python
@property
def nulllinie(self) -> float
```

Lage der Nulllinie in m von der Oberkante.

Bei reiner Zug- oder Druckbeanspruchung gibt es keine – dann ist das
Ergebnis unendlich, was die Auswertung sauber ueberspringt.


## Konstanten

- `Werte = Mapping[str, Wert]` – Womit ein Gesetz sich anschreibt: je Rolle der Wert, mit seinem Zeichen. Beim Beton die Festigkeit des Wertesatzes `f_c` (`f_cd` oder `f_ck`), der Modul `E_c`, an dem ein Gesetz haengt – der wirksame, wo Kriechen zaehlt –, und die Dehnungen `eps_c1d` und `eps_c2d`; beim Stahl die Plateaus `f_s` und `f_s_druck`, `E_s` und `eps_ud`.
- `RUNDUNG = 1e-12` – Um so viel darf eine Dehnung ueber ihrer Grenze liegen und gilt noch als auf ihr: eine Rundung. Ein Milliardstel Promille – weit unter allem, was eine Eingabe oder eine Suche unterscheidet, weit ueber der letzten Stelle.
- `K_SIGMA_MIN = 1.0` – Kleiner rechnet die Parabel `k_sigma` nicht. Darunter haette ihr Nenner `1 + (k_sigma - 2)·eta` im ansteigenden Ast eine Nullstelle, bei `eta = 1/(2 - k_sigma)` – die Spannung spraenge dort ins Unendliche und wechselte das Vorzeichen. So weit kommt es mit dem kriechweichen Modul: `E_cm/(1 + phi)` mit charakteristischen Werten und `phi = 2` gibt `k_sigma = 0.93`. Mit 1 ist der Beton bis `f_c` bei `eps_c1d` linear. Nach Vorgabe: SIA 262:2025, 4.2.1.6 kennt keine Untergrenze. Mit den Werten der Norm braucht es auch keine – `E_cd/(400·f_cd)` liegt fuer C12/15 bis C50/60 zwischen 2.6 und 8.5; unter 1 kommt erst der kriechweiche Modul mit `f_ck`.
- `K_SIGMA_LATEX = '\\max\\left(1;\\ \\frac{@E_c}{400 \\cdot @f_c}\\right)'` – Dieselbe Regel als Formel, fuer die Herleitung – mit `@E_c` und `@f_c`.
- `K_SIGMA_SEITE = T('Beiwert der Parabel')` – Ihre Seite im Notizbuch – eine fuer jede Herleitung, die sie anschreibt, mit welchem Modul auch immer.
- `STAHL_NUR_ZUG = T('Betonstahl nur auf Zug')` – Die Seite im Notizbuch fuer den Stahl der Handrechnung, der nur Zug traegt.
- `_BRUCHSTAUCHUNG = als_text(T('jenseits der Bruchstauchung'))` – Die Wörter in den Fällen der Gesetze, in jeder Sprache ([[opencivil.core.latex#als_text|als_text]]).
- `_BRUCHDEHNUNG = als_text(T('jenseits der Bruchdehnung'))`
- `_GEBROCHEN = als_text(T('sonst (gebrochen)'))`
- `_JENSEITS_BETON = formeltext((' 0 & |\\varepsilon_c| > \\varepsilon_{c2d} \\quad (', _B…` – Was jenseits der Bruchstauchung gilt – als Fall in der Formel der Parabel.
- `BLOCKANTEIL = 0.85` – Anteil der Druckzonenhoehe, ueber den der Spannungsblock wirkt. Steht hier und nirgends sonst: die Handrechnung der Platte, ihr Duktilitaetsnachweis, das Diagramm der Werkstoffgesetze und der gezeichnete Querschnitt meinen alle denselben Block.

## Braucht

- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.durchstanzen.rotation]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.schnitte]]
- [[opencivil.nachweis.duktilitaet]]
- [[opencivil.nachweis.handrechnung]]
- [[opencivil.nachweis.querschnittsloeser]]
- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.querschnitt.analyse]]
- [[opencivil.querschnitt.fasern]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.querschnitt.interaktion]]
- [[opencivil.querschnitt.spannglieder]]
- [[opencivil.querschnitt.werkstoffe]]
- [[opencivil.spannungsanalyse.bild]]
- [[opencivil.spannungsanalyse.linie]]
- [[opencivil.spannungsanalyse.riss]]
- [[opencivil.spannungsanalyse.rissfrei]]
- [[opencivil.spannungsanalyse.schnitt]]
- [[opencivil.web.werkstoffkurven]]

## Formeln aus diesem Modul

- [[Beiwert der Parabel]] · `Betongesetz.protokoll`
- [[Beton ungerissen, in Druck und Zug]] · `Gesetz.protokoll`
- [[Betonstahl nur auf Zug]] · `Gesetz.protokoll`
- [[Bilineare Beziehung des Betonstahls]] · `Gesetz.protokoll`
- [[Parabel-Rechteck-Beziehung des Betons]] · `Gesetz.protokoll`
- [[Spannglied im Querschnitt]] · `Gesetz.protokoll`
- [[Spannungsblock des Betons]] · `Gesetz.protokoll`
