---
erzeugt: 17dbb199cbc5
art: modul
tags: [modul]
---
> [!abstract] opencivil/stahlprofile/winkel.py
> die Winkelprofile, für die Verbindungen.
> Paket [[opencivil.stahlprofile]] · [Quelltext](../../opencivil/stahlprofile/winkel.py)

## VERANTWORTUNG

Welche Winkel es gibt, je mit ihren Massen, ihrer Fläche und dem Abstand
ihres Schwerpunkts ([[opencivil.stahlprofile.winkel#Winkelprofil|Winkelprofil]]), gesucht nach dem Namen
([[opencivil.stahlprofile.winkel#winkel|winkel]]). Ein Winkel heisst wie die Rohre nach seinen Massen:
«L 80 x 80 x 8», der längere Schenkel zuerst.


## NICHT IN DER PROFILTABELLE

Balkensystem und Querschnittsanalyse ([[opencivil.stahlprofile.tabelle]])
kennen keine Winkel. Ihre Achsen stehen längs der Schenkel, ein Winkel knickt
aber um seine schräge, schwächere Achse: L 80 x 80 x 8 hat dort 30 statt
72 cm⁴. Ohne sie rechnete das Knicken zu günstig.


## QUELLE

Die Masse stehen in [[opencivil.stahlprofile.zeilen#Konstanten|opencivil.stahlprofile.zeilen.WINKEL]]. A und der
Schwerpunkt sind gerechnet, die Rundungen mit dem Zwickel der anderen Profile
([[opencivil.stahlprofile.formen#Konstanten|ZWICKEL]]); das trifft die Werte der
Quelle auf ihre drei Stellen.

## Inhalt

### Winkelprofil

```python
@dataclass(frozen=True)
class Winkelprofil
```

Ein Winkel, seine Masse in mm: `h` der längere Schenkel, `b` der andere.

- `name: str`
- `h: float`
- `b: float`
- `t: float`
- `r_1: float` – Die Ausrundung zwischen den Schenkeln.
- `r_2: float` – Die Rundung innen an den Spitzen.

#### Winkelprofil.gleichschenklig

```python
@property
def gleichschenklig(self) -> bool
```

#### Winkelprofil.A

```python
@property
def A(self) -> float
```

Die Fläche in mm².

#### Winkelprofil.schwerpunkt

```python
def schwerpunkt(self, lang: bool=True) -> float
```

Vom Rücken bis zum Schwerpunkt, längs des längeren oder des anderen Schenkels gemessen, mm.

#### Winkelprofil.umriss

```python
def umriss(self) -> List[Punkt]
```

Der Rücken unten links bei null, der längere Schenkel nach oben.

### winkel

```python
def winkel(name: str) -> Winkelprofil
```

Der Winkel dieses Namens – einen anderen sagt ein `KeyError`, als Satz.


## Konstanten

- `WINKEL = {w.name: w for w in _tabelle()}` – Alle Winkel nach ihrem Namen, die gleichschenkligen zuerst.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.stahlprofile.formen]]
- [[opencivil.stahlprofile.zeilen]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.web.verbindungsdaten]]
