---
erzeugt: c628a4fa1db5
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/balkensystem_analytisch.py
> ein Balkensystem in Zeichen, wie die Oberflaeche es beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/balkensystem_analytisch.py)

## VERANTWORTUNG

Der [[opencivil.projekt.balkensystem_analytisch#BalkensystemAnalytischEintrag|BalkensystemAnalytischEintrag]]: ein ebener Rahmen wie das
2D-Balkensystem ([[opencivil.projekt.balkensystem]]), aber ohne Material,
ohne Querschnitt und ohne eine Zahl mit Einheit (Benutzer, 2026-12-17).
Gerechnet wird er in [[opencivil.analytisch]], und heraus kommen Formeln:
`qL²/8` statt `12.5 kNm`.


## VIELFACHE VON ZEICHEN

Jede Zahl hier ist ein Vielfaches eines Zeichens und eine genaue Zahl, als
Text gespeichert ([[opencivil.projekt.felder#bruchfeld|bruchfeld]]): «1/3»
bleibt ein Drittel.

\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=  \=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\==
Koordinaten eines Knotens   Vielfache von L
EI und EA eines Stabs       Vielfache von EI und EA – oder «∞»
Feder eines Lagers          Vielfache von k, die Drehfeder von k_φ
Linienlast                  Vielfache von q, am Anfang und am Ende
Einzellast, Kraft am Knoten Vielfache von F
Moment                      Vielfache von M
Lagerverschiebung           Vielfache von L, die Verdrehung in rad
Stelle auf einem Stab       Anteil seiner Laenge, 0 am Anfang, 1 am Ende
\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=  \=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\=\==

Die Stelle ist ein Anteil und kein Mass: die Mitte eines schraegen Stabs
der Laenge √2·L steht bei 1/2.


## WIE IM BALKENSYSTEM

Knoten, Linien, Lager und Lasten, Lastfaelle und Kombinationen, Diagramme –
dieselben Teile mit denselben Vorsilben ([[opencivil.projekt.staebe#netzteile|netzteile]]),
gezeichnet mit demselben Baukasten ([[opencivil.projekt.staebe#MitStabnetz|MitStabnetz]]),
dieselben Achsen und Vorzeichen: x nach rechts, z nach oben, eine Last
«senkrecht» nach unten, Momente im Gegenuhrzeigersinn. Jede Linie ist ein
Stab. Was es hier nicht gibt, weil die Loesung dann keine Polynome mehr
waeren oder weil es kein Material gibt: Linienlager und Bettung, Linienmomente
und das Eigengewicht.


## VEREINFACHEN

Allgemein bleiben die Verhaeltnisse EA·L²/EI, k·L³/EI und k_φ·L/EI offen,
ebenso F/(qL) und M/(qL²), und die Formeln tragen alle Zeichen. Gross werden
sie dann schnell. Darum laesst sich alles in EI oder EA ausdruecken
(`steifigkeit_in`) und alle Lasten in q, F oder M (`lasten_in`), mit den
Verhaeltnissen `ea`, `k`, `k_phi`, `f` und `m`. Bleibt es
allgemein, zeichnen die Bilder mit diesen Verhaeltnissen – und sagen es.

## Inhalt

### _ist_zahl

```python
def _ist_zahl(wert: Any) -> bool
```

Eine Zahl, die Python als Zahl kennt – kein Text, kein Schalter.

### AnalytischerKnotenEintrag

```python
@dataclass
class AnalytischerKnotenEintrag(Beschreibung)
```

Ein Punkt des Systems, bei `(x·L, z·L)`.

- `IM_ORT = T('Knoten')`
- `kennung: str = ''`
- `x: str = bruchfeld('0', heisst='x')`
- `z: str = bruchfeld('0', heisst='z')`

### AnalytischeStablastEintrag

```python
@dataclass
class AnalytischeStablastEintrag(Beschreibung)
```

Eine Last auf einem Stab, in einem Lastfall: eine Linienlast auf der
ganzen Linie, `wert_a`·q am Anfang und `wert_b`·q am Ende – leer:
wie am Anfang –, eine Einzellast `wert_a`·F oder ein Moment
`wert_a`·M bei `stelle`, einem Anteil der Laenge.

- `IM_ORT = T('Last')`
- `kennung: str = ''`
- `lastfall: str = ''`
- `art: Lastart = einer_von(STABLASTARTEN, Lastart.LINIENLAST)`
- `richtung: Lastrichtung = Lastrichtung.SENKRECHT`
- `wert_a: str = bruchfeld('1', heisst=T('Wert am Anfang'))`
- `wert_b: Optional[str] = bruchfeld(None, heisst=T('Wert am Ende'))`
- `stelle: str = bruchfeld('1/2', heisst=T('Stelle'), ab=0.0, bis=1.0)`
- `projiziert: bool = False` – Senkrecht und waagrecht je Laenge der Projektion statt je Laenge des Stabs.

#### AnalytischeStablastEintrag.verteilt

```python
@property
def verteilt(self) -> bool
```

### AnalytischeLinieEintrag

```python
@dataclass
class AnalytischeLinieEintrag(Beschreibung)
```

Ein Stab mit dem `ei`-fachen von EI und dem `ea`-fachen von EA –
«∞» heisst biegestarr oder dehnstarr. Ein neuer hat je 1 (Benutzer,
2026-12-17).

- `IM_ORT = T('Linie')`
- `kennung: str = ''`
- `von: str = ''`
- `bis: str = ''`
- `ei: str = bruchfeld('1', heisst='EI', unendlich=True, ueber=0.0)`
- `ea: str = bruchfeld('1', heisst='EA', unendlich=True, ueber=0.0)`
- `gelenk_anfang: bool = False`
- `gelenk_ende: bool = False`
- `lasten: List[AnalytischeStablastEintrag] = field(default_factory=list)`

### AnalytischesLagerEintrag

```python
@dataclass
class AnalytischesLagerEintrag(Beschreibung)
```

Ein Lager an einem Knoten: je Richtung frei, fest oder eine Feder mit dem
`k_x`- oder `k_z`-fachen von k, um φ dem `k_phi`-fachen von k_φ.
Fest ist unendlich steif und kommt in keiner Formel vor.

- `IM_ORT = T('Lager')`
- `kennung: str = ''`
- `knoten: str = ''`
- `x: str = einer_von(Lagerhalt, 'fest')`
- `k_x: str = bruchfeld('1', heisst='k_x', ueber=0.0)`
- `z: str = einer_von(Lagerhalt, 'fest')`
- `k_z: str = bruchfeld('1', heisst='k_z', ueber=0.0)`
- `phi: str = einer_von(Lagerhalt, 'frei')`
- `k_phi: str = bruchfeld('1', heisst='k_φ', ueber=0.0)`

### AnalytischeKnotenlastEintrag

```python
@dataclass
class AnalytischeKnotenlastEintrag(Beschreibung)
```

Eine Last an einem Knoten, in einem Lastfall: eine Kraft `wert`·F mit
Richtung, ein Moment `wert`·M – oder ein Lager, das sich um
`wert`·L verschiebt oder um `wert` rad dreht. Ihre Kennung zaehlt
mit denen der Stablasten (`P1`).

- `IM_ORT = T('Last')`
- `kennung: str = ''`
- `knoten: str = ''`
- `lastfall: str = ''`
- `art: Knotenlastart = Knotenlastart.KRAFT`
- `richtung: Lastrichtung = einer_von(KNOTENRICHTUNGEN, Lastrichtung.SENKRECHT)`
- `wert: str = bruchfeld('1', heisst=T('Wert'))`

### AnalytischesDiagrammEintrag

```python
@dataclass
class AnalytischesDiagrammEintrag(Beschreibung)
```

Ein Diagramm: ein Fall und was es von ihm zeigt. Gerechnet wird damit
nichts – das System rechnet jeden Fall; die Liste sagt nur, welche
Diagramme rechts stehen.

- `IM_ORT = T('Diagramm')`
- `fall: str = ''` – Die Kennung eines Lastfalls (`LF1`) oder einer Kombination (`LK1`).
- `groesse: str = einer_von(DIAGRAMMGROESSEN, 'M')`

### BalkensystemAnalytischEintrag

```python
@dataclass
class BalkensystemAnalytischEintrag(MitStabnetz, MitFaellen, BauteilEintrag)
```

Ein ebener Rahmen in Zeichen: Knoten, Stäbe, Lager, Lasten, Lastfaelle,
Kombinationen – und wie die Formeln vereinfacht werden (siehe Dateikopf).

Ohne Regeln, die das ganze Projekt aufhielten: was an einem System nicht
stimmt, steht in seinen Meldungen, und die anderen Bauteile rechnen weiter.

- `BEZEICHNUNG = T('Balkensystem analytisch')`
- `STAMM = T('System')`
- `kennung: str`
- `name: str`
- `knoten: List[AnalytischerKnotenEintrag] = field(default_factory=list)`
- `linien: List[AnalytischeLinieEintrag] = field(default_factory=list)`
- `lager: List[AnalytischesLagerEintrag] = field(default_factory=list)`
- `knotenlasten: List[AnalytischeKnotenlastEintrag] = field(default_factory=list)`
- `lastfaelle: List[LastfallEintrag] = field(default_factory=list)`
- `kombinationen: List[LastkombinationEintrag] = field(default_factory=list)`
- `diagramme: List[AnalytischesDiagrammEintrag] = field(default_factory=list)`
- `steifigkeit_in: Steifigkeitsbezug = Steifigkeitsbezug.ALLGEMEIN` – Worin die Steifigkeiten stehen: allgemein, alle in EI oder alle in EA.
- `lasten_in: Lastbezug = Lastbezug.ALLGEMEIN` – Worin die Lasten stehen: allgemein, alle in q, in F oder in M.
- `ea: str = bruchfeld('1000', heisst='EA·L²/EI', ueber=0.0)` – EA = ea·EI/L² – vereinfacht in EI oder EA; allgemein nur fuer die Bilder.
- `k: str = bruchfeld('1', heisst='k·L³/EI', ueber=0.0)` – k = k·EI/L³, wie [[opencivil.projekt.balkensystem_analytisch#BalkensystemAnalytischEintrag|ea]].
- `k_phi: str = bruchfeld('1', heisst='k_φ·L/EI', ueber=0.0)` – k_φ = k_phi·EI/L, wie [[opencivil.projekt.balkensystem_analytisch#BalkensystemAnalytischEintrag|ea]].
- `f: str = bruchfeld('1', heisst='F/(qL)', ueber=0.0)` – F = f·qL – vereinfacht in q, F oder M; allgemein nur fuer die Bilder.
- `m: str = bruchfeld('1', heisst='M/(qL²)', ueber=0.0)` – M = m·qL², wie [[opencivil.projekt.balkensystem_analytisch#BalkensystemAnalytischEintrag|f]].
- `beschreibung: str = ''` – Freier Text – geht in keine Rechnung ein.
- `ACHSEN = ('x', 'z')`
- `LAGERFELDER = ('x', 'z', 'phi')`
- `LINIENLAGER = ()` – Linienlager gibt es hier nicht: mit Bettung waere die Loesung kein Polynom.
- `LAGERARTEN = LAGERARTEN`
- `NEUE_DIAGRAMME = ('M', 'V', 'N')`
- `LAUFRICHTUNGEN = ((1.0, 0.0), (0.0, -1.0))`
- `KNOTEN = AnalytischerKnotenEintrag`
- `LINIE = AnalytischeLinieEintrag`
- `LAGER = AnalytischesLagerEintrag`
- `STABLAST = AnalytischeStablastEintrag`
- `KNOTENLAST = AnalytischeKnotenlastEintrag`
- `DIAGRAMM = AnalytischesDiagrammEintrag`
- `TEILE = netzteile(LINIE, LAGER, KNOTENLAST)`
- `STELLE_GANZ = Fraction(1)`

#### BalkensystemAnalytischEintrag.neu

```python
@classmethod
def neu(cls, kennung: str='', name: str='', *, sprache: str='de') -> 'BalkensystemAnalytischEintrag'
```

Ein frisches System: ohne Knoten, Stab und Lager, mit einem Lastfall
ohne Last – ein Eigengewicht gibt es ohne Material nicht – und den
Diagrammen [[opencivil.projekt.balkensystem_analytisch#BalkensystemAnalytischEintrag|NEUE_DIAGRAMME]] und dem verschobenen System dieses
Lastfalls.

#### BalkensystemAnalytischEintrag._zahl

```python
def _zahl(self, wert: Any) -> Fraction
```

Eine Zahl, genau: ein Text wie «1/3» gelesen
([[opencivil.algebra.text#bruch|bruch]]), ein Bruch, wie er ist, eine
Kommazahl als die Dezimalzahl, als die sie geschrieben wurde – 0.1
ist 1/10, nicht der naechste Bruch mit Zweierpotenz im Nenner.

#### BalkensystemAnalytischEintrag._gespeichert

```python
def _gespeichert(self, zahl: Any) -> str
```

Eine genaue Zahl als Text: «1/3» ([[opencivil.algebra.text#bruchtext|bruchtext]]).

#### BalkensystemAnalytischEintrag._gelesen

```python
def _gelesen(self, cls: type, roh: Dict[str, Any], liste: str, neben: Sequence[Any]) -> Any
```

Wie im Baukasten ([[opencivil.projekt.staebe#MitStabnetz._gelesen|_gelesen]])
– nur nimmt ein Feld mit genauer Zahl in Python auch eine Zahl, `2`,
`0.5` oder `Fraction(1, 3)`, und legt sie als Text ab: «2», «1/2»,
«1/3». In der Datei steht sie immer als Text.

#### BalkensystemAnalytischEintrag.knotenlast

```python
def knotenlast(self, lastfall: Any, ort: Any, wert: Any=None, **felder: Any) -> Any
```

Wie im Baukasten – nur verschiebt oder dreht sich ein Lager ohne
`wert` um [[opencivil.projekt.balkensystem_analytisch#Konstanten|VORGABE_ZWANG]], wie in der Oberflaeche.

#### BalkensystemAnalytischEintrag._kehrt_um

```python
def _kehrt_um(self, last: AnalytischeStablastEintrag) -> bool
```

Wie im Balkensystem: eine Kraft quer oder laengs kehrt mit der Faser um.

#### BalkensystemAnalytischEintrag.teilen

```python
def teilen(self, kennung: str, anteil: Any) -> AnalytischeLinieEintrag
```

Teilt eine Linie bei `anteil` ihrer Laenge, genau: «1/3» oder `Fraction(1, 3)`.


## Konstanten

- `STABLASTARTEN = (Lastart.LINIENLAST, Lastart.EINZELLAST, Lastart.MOMENT)` – Was auf einem Stab liegen kann: eine Linienlast in q – gleichmaessig, als Trapez oder Dreieck –, eine Einzellast in F und ein Moment in M. Ein Linienmoment nicht: es hat hier kein Zeichen.
- `DIAGRAMMGROESSEN = ('N', 'V', 'M', 'ux', 'uz', 'verdrehung', 'verschiebung', 'lagerkraef…` – Was ein Diagramm zeigt: je Stab N, V, M, die Verschiebungen u_x und u_z in den Achsen des Systems und die Verdrehung φ – dazu das verschobene System und die Lagerkraefte, wie im Balkensystem.
- `VORGABE_ZWANG = '1/1000'` – Womit ein Lager beginnt, das sich verschiebt oder dreht: um 0.001·L, um 0.001 rad – ein Promille (Benutzer, 2026-12-17), gekuerzt geschrieben wie jede genaue Zahl ([[opencivil.algebra.text#gekuerzt|gekuerzt]]).

## Braucht

- [[opencivil.algebra.text]]
- [[opencivil.analytisch.modell]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.faelle]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.staebe]]
- [[opencivil.stabwerk.eben]]
- [[opencivil.stabwerk.modell]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.balkensystem_analytisch]]
- [[opencivil.projekt.baukasten]]
- [[opencivil.projekt.projekt]]
- [[opencivil.web.analytischdaten]]
