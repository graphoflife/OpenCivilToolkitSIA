---
erzeugt: c72dc481c9f1
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/werk.py
> eine Böschung im Rechenwerk.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/werk.py)

## VERANTWORTUNG

Was eine Böschung im Rechenwerk anmeldet: die Zahlen ihres Nachweises und,
mit Erdbeben, die des Erdbebens ([[opencivil.boeschung.werk#Konstanten|VORGABEN]]), mit Grundwasser die
Raumlast ihres Wassers, und eine Prozedur, die ihre Zeichnung prüft
([[opencivil.boeschung.pruefen|pruefen]]), jeden Gleitkreis und jedes
Gleitpolygon von Hand in Lamellen schneidet
([[opencivil.boeschung.lamellen|lamellen]]), seine Sicherheit rechnet, mit den
Lasten in jedem Lastfall, auch im Erdbeben, und dem, was Wände und Anker
halten ([[opencivil.boeschung.rechner|rechner]]), in jedem Suchraster den
ungünstigsten Kreis sucht ([[opencivil.boeschung.suche|suche]]) und von ihm
aus ein ungünstigeres Gleitpolygon ([[opencivil.boeschung.polygonsuche|polygonsuche]])
und die Herleitung der Böschung schreibt ([[opencivil.boeschung.herleitung|herleitung]]).
Den Nachweis je Kreis, Polygon und Raster führt [[opencivil.boeschung.nachweis|nachweis]].


## DIE UNENDLICH LANGE BÖSCHUNG

Statt einer gezeichneten Böschung kann es ein Hang sein
([[opencivil.boeschung.unendlich#Hang|Hang]]): dieselben Zahlen des
Nachweises, ohne γ_Q und ψ_2 – er hat keine Lasten –, dasselbe Wasser und
Erdbeben, aber statt Kreisen und Polygonen eine Lamelle
([[opencivil.boeschung.unendlich|unendlich]]), und sein Befund ist ein
[[opencivil.boeschung.unendlich#Hangbefund|Hangbefund]].


## DAS ERGEBNIS

kommt als Befund in die Lösung ([[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund]]); Zeichnung,
Zusammenfassung und Nachweis lesen es dort. Eine Böschung, der etwas fehlt,
ist ein Befund mit Meldung und keine Ausnahme: der Rest des Projekts
rechnet weiter. Ein Kreis oder Polygon, das keinen Gleitkörper schneidet,
ein Raster, in dem keiner zählt, und eine Last, eine Wand oder ein Anker,
aus denen sich nichts rechnen lässt, halten nur sich selbst auf: ihre
Meldungen stehen bei ihnen ([[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund.zu_teilen]]).


## DIE SUCHE

Was sie findet, rechnet die Prozedur danach wie einen Kreis von Hand, mit
allen Lamellen und beiden Verfahren ([[opencivil.boeschung.werk#Suchergebnis|Suchergebnis]]); das
Gleitpolygon, das sie von dort aus findet, wie eines von Hand, nach Janbu
([[opencivil.boeschung.werk#Polygonsuchergebnis|Polygonsuchergebnis]]). Ein ausgeschlossener Kreis wird nur
geschnitten: sein Gleitkörper begrenzt die Suche
([[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund.ausgeschlossen]]).


## DAS ERDBEBEN

Was gewählt ist – Zone, Baugrund, Bauwerksklasse und q_a –, kommt mit der
Böschung; q_h und ψ_2 sind Zahlen des Nachweises. Daraus die Ersatzkraft
([[opencivil.boeschung.erdbeben#Ersatzkraft|Ersatzkraft]]), mit der der Rechner
die Lastfälle des Erdbebens rechnet, und ihre Herleitung.

## Inhalt

### Gleitergebnis

```python
@dataclass(kw_only=True)
class Gleitergebnis
```

Was eine Gleitfläche ergab: ihr Gleitkörper und wie sicher er ist –
oder, warum sie keinen schneidet ([[opencivil.boeschung.werk#Gleitergebnis|grund]]).

- `koerper: Optional[Gleitkoerper] = None`
- `grund: str = ''` – Warum sie keinen Gleitkörper schneidet, als Satzteil – leer, wo sie einen hat.
- `bemessung: Optional[Sicherheit] = None` – Nach dem Verfahren, mit den Bemessungswerten der Festigkeit, im ungünstigeren Lastfall: F(X_d).
- `lastfaelle: Tuple[Sicherheit, ...] = ()` – Ebenso je Lastfall: mit den veränderlichen Lasten – und, wo es welche gibt, ohne sie.
- `halt: Tuple[Haltekraft, ...] = ()` – Was jede Wand und jeder Anker ihm entgegenhält.
- `charakteristisch: Optional[Sicherheit] = None` – Nach dem Verfahren, mit den charakteristischen Werten der Festigkeit und der Lasten – zur Auskunft.
- `vergleich: Optional[Sicherheit] = None` – Beim Kreis nach dem anderen Verfahren, mit den Bemessungswerten – zum Vergleich; ein Polygon rechnet nur nach Janbu.

#### Gleitergebnis.flaeche

```python
@property
def flaeche(self) -> Gleitflaeche
```

Die Gleitfläche: der Kreis oder der Polygonzug.

#### Gleitergebnis.name

```python
@property
def name(self) -> str
```

#### Gleitergebnis.zaehlt

```python
@property
def zaehlt(self) -> bool
```

Ob sie einen Gleitkörper hat, der ein Urteil gibt.

### Kreisergebnis

```python
@dataclass
class Kreisergebnis(Gleitergebnis)
```

Was ein Gleitkreis ergab – nach dem gewählten Verfahren und zum Vergleich nach dem anderen.

- `kreis: Gleitkreis`

#### Kreisergebnis.flaeche

```python
@property
def flaeche(self) -> Gleitkreis
```

#### Kreisergebnis.wer

```python
@property
def wer(self) -> str
```

Wie ein Satz über ihn beginnt: «Der Gleitkreis G1».

### Polygonergebnis

```python
@dataclass
class Polygonergebnis(Gleitergebnis)
```

Was ein Gleitpolygon ergab – nach Janbu.

- `polygon: Linie`

#### Polygonergebnis.flaeche

```python
@property
def flaeche(self) -> Linie
```

#### Polygonergebnis.wer

```python
@property
def wer(self) -> str
```

Wie ein Satz über es beginnt: «Das Gleitpolygon P1».

### Polygonsuchergebnis

```python
@dataclass
class Polygonsuchergebnis
```

Was die Polygonsuche eines Suchrasters ergab: die Suche
([[opencivil.boeschung.polygonsuche#Polygonsuche|Polygonsuche]]) und das
Gleitpolygon, das sie fand, gerechnet wie eines von Hand – oder, warum
keines zählt ([[opencivil.boeschung.werk#Polygonsuchergebnis|grund]]).

- `raster: Suchraster`
- `suche: Optional[Polygonsuche] = None`
- `kreis: Optional[Kreisergebnis] = None` – Der Kreis, den das Raster fand und von dem die Suche ausging.
- `polygon: Optional[Polygonergebnis] = None`
- `grund: str = ''` – Warum keines zählt, als Satz – leer, wo eines zählt.

#### Polygonsuchergebnis.name

```python
@property
def name(self) -> str
```

#### Polygonsuchergebnis.zaehlt

```python
@property
def zaehlt(self) -> bool
```

Ob die Suche ein Gleitpolygon fand, das ein Urteil gibt.

### Suchergebnis

```python
@dataclass
class Suchergebnis
```

Was ein Suchraster ergab: die Suche ([[opencivil.boeschung.suche#Rasterergebnis|Rasterergebnis]])
und der Kreis, den sie fand, gerechnet wie einer von Hand – oder, warum
keiner zählt ([[opencivil.boeschung.werk#Suchergebnis|grund]]) –, dazu das Gleitpolygon, das sie von ihm
aus fand.

- `suche: Rasterergebnis`
- `kreis: Optional[Kreisergebnis] = None`
- `grund: str = ''` – Warum im Raster kein Kreis zählt, als Satz – leer, wo einer zählt.
- `ausschluss: Optional[Gleitkreis] = None` – Der Gleitkreis, der den gefundenen ausschlösse ([[opencivil.boeschung.suche#ausschliessend|ausschliessend]]).
- `schnittrand: bool = False` – Ob der gefundene Gleitkörper bis an den Rand des Schnitts reicht.
- `polygon: Optional[Polygonsuchergebnis] = None` – Was die Polygonsuche ergab – None, wo das Raster keine verlangt.

#### Suchergebnis.raster

```python
@property
def raster(self) -> Suchraster
```

#### Suchergebnis.name

```python
@property
def name(self) -> str
```

#### Suchergebnis.zaehlt

```python
@property
def zaehlt(self) -> bool
```

Ob die Suche einen Gleitkörper fand, der ein Urteil gibt.

### Boeschungsbefund

```python
@dataclass
class Boeschungsbefund
```

Was die Rechnung fand: die Böschung, ihre Meldungen, ihre Gleitkreise und Gleitpolygone.

- `boeschung: Boeschung`
- `meldungen: List[Meldung]` – Was an der Zeichnung und am Boden falsch ist oder fehlt – die der Beschreibung zuerst.
- `gezeichnet: bool = False` – Ob sich ihre Linien lesen lassen: keine Meldung zur Zeichnung hält sie auf.
- `verfahren: Lamellenverfahren = Lamellenverfahren.BISHOP` – Wie die Gleitkreise gerechnet werden – die Gleitpolygone nach Janbu.
- `faktoren: Teilfaktoren = CHARAKTERISTISCH` – Die Partialfaktoren des Bodens und γ_Q der veränderlichen Lasten, mit denen der Nachweis rechnet.
- `ersatzkraft: Optional[Ersatzkraft] = None` – Die Ersatzkraft des Erdbebens – None ohne Erdbeben.
- `gamma_R: float = 1.0`
- `gamma_w: float = 0.0` – Die Raumlast des Wassers in kN/m³ – null ohne Grundwasserspiegel.
- `kreise: List[Kreisergebnis] = field(default_factory=list)` – Je Gleitkreis von Hand sein Ergebnis – leer, solange die Böschung nicht rechnet.
- `polygone: List[Polygonergebnis] = field(default_factory=list)` – Je Gleitpolygon von Hand sein Ergebnis – ebenso.
- `raster: List[Suchergebnis] = field(default_factory=list)` – Je Suchraster, was die Suche fand – leer, solange die Böschung nicht rechnet.
- `ausgeschlossen: List[Kreisergebnis] = field(default_factory=list)` – Je ausgeschlossener Kreis sein Gleitkörper, ohne Sicherheit.
- `zu_teilen: List[Meldung] = field(default_factory=list)` – Je Last, Wand und Anker, aus denen sich nichts rechnen lässt, je Kreis oder Polygon, das keinen Gleitkörper schneidet, und je Raster, in dem keiner zählt, warum – rot, aber nur an ihm; grau, wo der ungünstigste Kreis eines Rasters an dessen Rand liegt.
- `rechner: Optional[Rechner] = None` – Womit jeder Gleitkörper gerechnet wird – None, solange die Böschung nicht rechnet.

#### Boeschungsbefund.bereit

```python
@property
def bereit(self) -> bool
```

Ob die Böschung rechnet: keine Meldung hält sie auf.

#### Boeschungsbefund.kreis

```python
def kreis(self, name: str) -> Kreisergebnis
```

Das Ergebnis des Kreises `name`.

#### Boeschungsbefund.fall

```python
def fall(self, name: str) -> Fall
```

Das Ergebnis des Kreises, Polygons oder Rasters `name`, oder der Polygonsuche eines Rasters.

### BoeschungsProzedur

```python
class BoeschungsProzedur(Prozedur)
```

Die ganze Böschung, geprüft, gerechnet und aufgeschrieben.

#### BoeschungsProzedur.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

### Boeschungsobjekt

```python
class Boeschungsobjekt(Rechenobjekt)
```

Eine Böschung, fertig für das Rechenwerk.

- `WAS = T('Böschung')`

#### Boeschungsobjekt.baustoffe

```python
@property
def baustoffe(self) -> Sequence[Baustoff]
```

#### Boeschungsobjekt.abschnitt

```python
def abschnitt(self) -> Abschnitt
```

#### Boeschungsobjekt.ziele

```python
def ziele(self) -> List[str]
```

Was ein Lauf rechnen muss: die Böschung.

#### Boeschungsobjekt.rechnen_und_schreiben

```python
def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

Die Böschung geprüft und gerechnet, die Herleitung geschrieben – die
gezeichnete ([[opencivil.boeschung.werk#Boeschungsobjekt._gezeichnet|_gezeichnet]]) oder der Hang, die unendlich lange.
γ_Q und ψ_2 hat nur die gezeichnete: der Hang hat keine Lasten.

#### Boeschungsobjekt._gezeichnet

```python
def _gezeichnet(self, faktoren: Teilfaktoren, ersatzkraft: Optional[Ersatzkraft], gamma_R: float, gamma_w: float) -> Boeschungsbefund
```

Die gezeichnete Böschung geprüft, ihre Gleitkreise und Gleitpolygone
gerechnet, ihre Suchraster abgesucht. Stimmt schon ihre Beschreibung
nicht – ein Verweis ins Leere, eine doppelte Kennung –, sagt sie nur
das: eine halb gebaute Zeichnung zu prüfen, führte in die Irre, etwa
mit «noch keine Schicht», wo eine gezeichnet ist.

#### Boeschungsobjekt._schnitt

```python
@staticmethod
def _schnitt(befund: Boeschungsbefund, kreis: Gleitkreis) -> Kreisergebnis
```

Ein Kreis, nur in Lamellen geschnitten – ohne Sicherheit.

#### Boeschungsobjekt._kreis

```python
@classmethod
def _kreis(cls, befund: Boeschungsbefund, kreis: Gleitkreis) -> Kreisergebnis
```

Ein Gleitkreis, gerechnet – siehe [[opencivil.boeschung.werk#Kreisergebnis|Kreisergebnis]].

#### Boeschungsobjekt._polygon

```python
@staticmethod
def _polygon(befund: Boeschungsbefund, zug: Linie) -> Polygonergebnis
```

Ein Gleitpolygon, gerechnet nach Janbu – siehe [[opencivil.boeschung.werk#Polygonergebnis|Polygonergebnis]].

#### Boeschungsobjekt._raster

```python
@classmethod
def _raster(cls, befund: Boeschungsbefund, raster: Suchraster, aussen: Sequence[Gleitkoerper]) -> Suchergebnis
```

Ein Suchraster: die Suche und der Kreis, den sie fand, ganz gerechnet
– ohne Suche, wo es kein Viereck ist –, dazu, wo verlangt, die
Polygonsuche von ihm aus.

#### Boeschungsobjekt._kreissuche

```python
@classmethod
def _kreissuche(cls, befund: Boeschungsbefund, raster: Suchraster, aussen: Sequence[Gleitkoerper]) -> Suchergebnis
```

Die Suche eines Rasters und der Kreis, den sie fand.

#### Boeschungsobjekt._polygonsuche

```python
@classmethod
def _polygonsuche(cls, befund: Boeschungsbefund, s: Suchergebnis, aussen: Sequence[Gleitkoerper]) -> Polygonsuchergebnis
```

Vom Kreis aus, den das Raster fand, das ungünstigste Gleitpolygon – siehe [[opencivil.boeschung.werk#Polygonsuchergebnis|Polygonsuchergebnis]].

### _rechnen

```python
def _rechnen(befund: Boeschungsbefund, erg: Gleitergebnis, verfahren: Lamellenverfahren) -> None
```

Wie sicher der Gleitkörper von `erg` ist: was Wände und Anker ihm
entgegenhalten, je Lastfall, der ungünstigere und mit
charakteristischen Werten.

### _ohne_kreis

```python
def _ohne_kreis(suche: Rasterergebnis) -> str
```

Warum im Raster kein Kreis zählt, als Satz – je Grund, wie viele.

### _an_flaechen

```python
def _an_flaechen(befund: Boeschungsbefund) -> List[Meldung]
```

Die Meldungen an den Kreisen, Polygonen und Rastern – siehe [[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund.zu_teilen]].

### angehalten

```python
def angehalten(raster: str, n: int, was: str) -> str
```

Der Hinweis, wo eine Suche des Rasters `raster` beim Höchstwert
anhielt, nach `n` Gleitflächen – `was` sagt welchen: «Kreisen»,
«Polygonzügen». Der Höchstwert ist nach Vorgabe, nicht nachgeschlagen.

### schnittrand

```python
def schnittrand(s: Suchergebnis) -> str
```

Der Hinweis, wo der gefundene Gleitkörper eines Rasters bis an den Rand des Schnitts reicht.

### am_rand

```python
def am_rand(suche: Rasterergebnis) -> str
```

Der Hinweis, wo der ungünstigste Kreis eines Rasters an dessen Rand liegt.


## Konstanten

- `THEMA = T('Böschung')` – Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
- `VORGABEN = NACHWEIS + ERDBEBEN` – Die Zahlen einer Böschung, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung: der Nachweis und, mit Erdbeben, das Erdbeben.
- `Fall = Union[Kreisergebnis, Polygonergebnis, Suchergebnis, Polygonsuchergebn…` – Ein Fall des Nachweises: ein Gleitkreis oder Gleitpolygon von Hand, ein Suchraster, seine Polygonsuche – oder der Hang, die unendlich lange Böschung.

## Braucht

- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.halt]]
- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.polygonsuche]]
- [[opencivil.boeschung.pruefen]]
- [[opencivil.boeschung.rechner]]
- [[opencivil.boeschung.suche]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.geotechnik.wasser]]
- [[opencivil.material.basis]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.web.boeschungsdaten]]
