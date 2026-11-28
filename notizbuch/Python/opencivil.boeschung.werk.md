---
erzeugt: 7ad436c377b2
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
([[opencivil.boeschung.verfahren|verfahren]]) und die Herleitung der Böschung
schreibt ([[opencivil.boeschung.herleitung|herleitung]]). Den Nachweis je Kreis
führt [[opencivil.boeschung.nachweis|nachweis]].


## DAS ERGEBNIS

kommt als Befund in die Lösung ([[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund]]); Zeichnung,
Zusammenfassung und Nachweis lesen es dort. Eine Böschung, der etwas fehlt,
ist ein Befund mit Meldung und keine Ausnahme: der Rest des Projekts
rechnet weiter. Ein Kreis, der keinen Gleitkörper schneidet, hält nur sich
selbst auf: seine Meldung steht bei den Kreisen ([[opencivil.boeschung.werk#Boeschungsbefund|Boeschungsbefund.zu_kreisen]]).


## NOCH OHNE SUCHE

Das Raster der Mittelpunkte, die Suche nach dem ungünstigsten Gleitkörper,
Polygone, Wand, Anker, rasche Absenkung und Erdbeben kommen in den nächsten
Schritten (Plan vom 2026-11-27, Schritt 15 c–g).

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
- `zu_kreisen: List[Meldung] = field(default_factory=list)` – Je Kreis, der keinen Gleitkörper schneidet, warum – rot, aber nur an ihm.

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

#### Boeschungsobjekt._kreis

```python
@staticmethod
def _kreis(befund: Boeschungsbefund, kreis: Gleitkreis) -> Kreisergebnis
```

Ein Gleitkreis von Hand, gerechnet – siehe [[opencivil.boeschung.werk#Kreisergebnis|Kreisergebnis]].


## Konstanten

- `THEMA = 'Böschung'` – Unter welchem Thema ihre Herleitung in der Formelsammlung steht.

## Braucht

- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.lamellen]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.pruefen]]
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
