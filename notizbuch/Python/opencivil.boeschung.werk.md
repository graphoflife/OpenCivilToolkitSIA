---
erzeugt: 2017407c9561
art: modul
tags: [modul]
---
> [!abstract] opencivil/boeschung/werk.py
> eine Böschung im Rechenwerk.
> Paket [[opencivil.boeschung]] · [Quelltext](../../opencivil/boeschung/werk.py)

## VERANTWORTUNG

Was eine Böschung im Rechenwerk anmeldet: die Zahlen ihres Nachweises
([[opencivil.boeschung.verfahren#Konstanten|VORGABEN]]), mit Grundwasser die
Raumlast ihres Wassers, und eine Prozedur, die ihre Zeichnung prüft
([[opencivil.boeschung.pruefen|pruefen]]), jeden Gleitkreis von Hand in Lamellen
schneidet ([[opencivil.boeschung.lamellen|lamellen]]), seine Sicherheit rechnet
([[opencivil.boeschung.verfahren|verfahren]]), in jedem Suchraster den
ungünstigsten Kreis sucht ([[opencivil.boeschung.suche|suche]]) und die
Herleitung der Böschung schreibt ([[opencivil.boeschung.herleitung|herleitung]]).
Den Nachweis je Kreis und Raster führt [[opencivil.boeschung.nachweis|nachweis]].


## DAS ERGEBNIS

kommt als Befund in die Lösung ([[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund]]); Zeichnung,
Zusammenfassung und Nachweis lesen es dort. Eine Böschung, der etwas fehlt,
ist ein Befund mit Meldung und keine Ausnahme: der Rest des Projekts
rechnet weiter. Ein Kreis, der keinen Gleitkörper schneidet, und ein
Raster, in dem keiner zählt, halten nur sich selbst auf: ihre Meldungen
stehen bei ihnen ([[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund.zu_kreisen]]).


## DIE SUCHE

Was sie findet, rechnet die Prozedur danach wie einen Kreis von Hand, mit
allen Lamellen und beiden Verfahren ([[opencivil.boeschung.werk#Suchergebnis|Suchergebnis]]). Ein
ausgeschlossener Kreis wird nur geschnitten: sein Gleitkörper begrenzt die
Suche ([[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund.ausgeschlossen]]).


## NOCH OHNE

Polygone, Wand, Anker, rasche Absenkung und Erdbeben kommen in den nächsten
Schritten (Plan vom 2026-11-27, Schritt 15 d–g).

## Inhalt

### Kreisergebnis

```python
@dataclass
class Kreisergebnis
```

Was ein Gleitkreis ergab: sein Gleitkörper und wie sicher er ist – oder,
warum er keinen schneidet ([[opencivil.boeschung.werk#Kreisergebnis|grund]]).

- `kreis: Gleitkreis`
- `koerper: Optional[Gleitkoerper] = None`
- `grund: str = ''` – Warum er keinen Gleitkörper schneidet, als Satzteil – leer, wo er einen hat.
- `bemessung: Optional[Sicherheit] = None` – Nach dem gewählten Verfahren, mit den Bemessungswerten der Festigkeit: F(X_d).
- `vergleich: Optional[Sicherheit] = None` – Nach dem anderen Verfahren, ebenso – zum Vergleich.
- `charakteristisch: Optional[Sicherheit] = None` – Nach dem gewählten Verfahren, mit den charakteristischen Werten – zur Auskunft.

#### Kreisergebnis.zaehlt

```python
@property
def zaehlt(self) -> bool
```

Ob er einen Gleitkörper hat, der ein Urteil gibt.

### Suchergebnis

```python
@dataclass
class Suchergebnis
```

Was ein Suchraster ergab: die Suche ([[opencivil.boeschung.suche#Rasterergebnis|Rasterergebnis]])
und der Kreis, den sie fand, gerechnet wie einer von Hand – oder, warum
keiner zählt ([[opencivil.boeschung.werk#Suchergebnis|grund]]).

- `suche: Rasterergebnis`
- `kreis: Optional[Kreisergebnis] = None`
- `grund: str = ''` – Warum im Raster kein Kreis zählt, als Satz – leer, wo einer zählt.
- `ausschluss: Optional[Gleitkreis] = None` – Der Gleitkreis, der den gefundenen ausschlösse ([[opencivil.boeschung.suche#ausschliessend|ausschliessend]]).
- `schnittrand: bool = False` – Ob der gefundene Gleitkörper bis an den Rand des Schnitts reicht.

#### Suchergebnis.raster

```python
@property
def raster(self) -> Suchraster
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

Was die Rechnung fand: die Böschung, ihre Meldungen und ihre Gleitkreise.

- `boeschung: Boeschung`
- `meldungen: List[Meldung]` – Was an der Zeichnung und am Boden falsch ist oder fehlt – die der Beschreibung zuerst.
- `gezeichnet: bool = False` – Ob sich ihre Linien lesen lassen: keine Meldung zur Zeichnung hält sie auf.
- `verfahren: Kreisverfahren = Kreisverfahren.BISHOP`
- `faktoren: Teilfaktoren = CHARAKTERISTISCH` – Die Partialfaktoren des Bodens, mit denen der Nachweis rechnet.
- `gamma_R: float = 1.0`
- `gamma_w: float = 0.0` – Die Raumlast des Wassers in kN/m³ – null ohne Grundwasserspiegel.
- `kreise: List[Kreisergebnis] = field(default_factory=list)` – Je Gleitkreis von Hand sein Ergebnis – leer, solange die Böschung nicht rechnet.
- `raster: List[Suchergebnis] = field(default_factory=list)` – Je Suchraster, was die Suche fand – leer, solange die Böschung nicht rechnet.
- `ausgeschlossen: List[Kreisergebnis] = field(default_factory=list)` – Je ausgeschlossener Kreis sein Gleitkörper, ohne Sicherheit.
- `zu_kreisen: List[Meldung] = field(default_factory=list)` – Je Kreis, der keinen Gleitkörper schneidet, und je Raster, in dem keiner zählt, warum – rot, aber nur an ihm; grau, wo der ungünstigste Kreis eines Rasters an dessen Rand liegt.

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

Das Ergebnis des Kreises oder Rasters `name`.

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

- `WAS = 'Böschung'`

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

Die Böschung geprüft, ihre Gleitkreise gerechnet, die Herleitung
geschrieben. Stimmt schon ihre Beschreibung nicht – ein Verweis ins
Leere, eine doppelte Kennung –, sagt sie nur das: eine halb gebaute
Zeichnung zu prüfen, führte in die Irre, etwa mit «noch keine
Schicht», wo eine gezeichnet ist.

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

#### Boeschungsobjekt._raster

```python
@classmethod
def _raster(cls, befund: Boeschungsbefund, raster: Suchraster, aussen: Sequence[Gleitkoerper]) -> Suchergebnis
```

Ein Suchraster: die Suche und der Kreis, den sie fand, ganz gerechnet
– ohne Suche, wo es kein Viereck ist.

### _ohne_kreis

```python
def _ohne_kreis(suche: Rasterergebnis) -> str
```

Warum im Raster kein Kreis zählt, als Satz – je Grund, wie viele.

### _zu_kreisen

```python
def _zu_kreisen(befund: Boeschungsbefund) -> List[Meldung]
```

Die Meldungen an den Kreisen und Rastern – siehe [[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund.zu_kreisen]].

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

- `THEMA = 'Böschung'` – Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
- `Fall = Union[Kreisergebnis, Suchergebnis]` – Ein Fall des Nachweises: ein Gleitkreis von Hand oder ein Suchraster.

## Braucht

- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.pruefen]]
- [[opencivil.boeschung.suche]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.wert]]
- [[opencivil.geotechnik.wasser]]
- [[opencivil.material.basis]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.web.boeschungsdaten]]
