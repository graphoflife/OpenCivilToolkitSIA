---
erzeugt: 1c898f2527a8
art: modul
tags: [modul]
---
> [!abstract] opencivil/stabwerk/herleitung.py
> wie ein Balkensystem seine Rechnung aufschreibt.
> Paket [[opencivil.stabwerk]] · [Quelltext](../../opencivil/stabwerk/herleitung.py)

## VERANTWORTUNG

Die Herleitung der Steifigkeitsmethode, so dass man sie von Hand
nachrechnen kann: das System in Tabellen, die Ansaetze – Steifigkeitsmatrix
eines Stabs, Drehung, Bettung, arbeitsgleiche Lasten, Gleichungssystem –,
die Matrizen mit Zahlen, solange sie klein genug sind, und je Lastfall und
Kombination die Verschiebungen der Knoten, die Kraefte an den Stabenden, die
Lagerkraefte, die Extremwerte und die Gleichgewichtsprobe.


## EBEN UND IM RAUM

Eine Herleitung fuer beide. Sie liest das System, wie der Kern es rechnet:
im Raum ([[opencivil.stabwerk.art#Art|im_raum]]). Wie seine Achsen und
Groessen heissen und was sie anders sagt, sagt die Art
([[opencivil.stabwerk.art|art]]); die Steifigkeiten mit Zeichen und
Einheit das System. Bis 2026-12-11 hatte das 3D-Balkensystem eine eigene
Herleitung neben dieser.


## WIE VIEL MIT ZAHLEN

Die Matrix jedes Stabs bis zu so vielen Teilstaeben, wie die Art sagt
([[opencivil.stabwerk.art#Saetze|staebe_mit_matrix]]), die
Gesamtmatrix bis [[opencivil.stabwerk.herleitung#Konstanten|UNBEKANNTE_MIT_MATRIX]] Unbekannte. Darueber stuende
eine Wand aus Zahlen, die niemand nachrechnet; die Tabellen gibt es immer.


## EINHEITEN

Laengen in m, Verschiebungen in mm, Drehungen in mrad, Kraefte in kN,
Momente in kNm – in den Matrizen kN und m. Die Schnittgroessen mit den
Vorzeichen der Baustatik ([[opencivil.stabwerk.verlauf|verlauf]]).

## Inhalt

### schreiben

```python
def schreiben(p: Protokoll, system: 'Stabwerksrechnung', befund: 'Systembefund') -> None
```

Die ganze Herleitung eines gerechneten Systems.

### halt_text

```python
def halt_text(halt: Halt, einheit: str, faktor: float=1000.0, bettung: bool=False) -> str
```

Wie ein Lager hält – eine Feder heisst bei einem Linienlager «Bettung».

### gelenke_text

```python
def gelenke_text(stab) -> str
```

Wo ein Stab ein Gelenk hat.

### linienlager_text

```python
def linienlager_text(*richtungen: Tuple[str, Halt]) -> str
```

Wie ein Stab aufliegt, je Richtung – `("quer", halt), ("längs", halt)`.

### vorgegeben_ansatz

```python
def vorgegeben_ansatz(p: Protokoll) -> None
```

Wie ein Lager, das sich verschiebt oder dreht, in die Rechnung eingeht.

### gelenke_und_gestrichene

```python
def gelenke_und_gestrichene(p: Protokoll, s: Saetze, e) -> None
```

Was ein Gelenk bewirkt – und welche Drehungen gestrichen sind, weil nichts sie haelt.

### teilname

```python
def teilname(e: Ergebnis, teil) -> str
```

Der Name eines Teilstabs: der seines Stabs – mit Nummer, wenn dieser geteilt ist.

### unbekannte

```python
def unbekannte(p: Protokoll, e: Ergebnis) -> None
```

### unbekannte_nennen

```python
def unbekannte_nennen(p: Protokoll, namen: Sequence[str], mit_matrix: int) -> bool
```

Die Unbekannten in Worten – ob es hoechstens `mit_matrix` sind, die Matrix also dasteht.

### kopf_eines_falls

```python
def kopf_eines_falls(p: Protokoll, befund: 'Systembefund', fall) -> None
```

Titel, Beiwerte einer Kombination, Lastvektor und Loesung.

### _vorgegeben

```python
def _vorgegeben(p: Protokoll, art: Art, fall: Fall) -> None
```

Je Knoten, dessen Lager sich in diesem Fall bewegt, um wie viel – in mm und mrad.

### _verschiebungen

```python
def _verschiebungen(p: Protokoll, art: Art, befund: 'Systembefund', fall: Fall) -> None
```

Je Knoten seine Verschiebung und Drehung. Eine Drehung um eine Achse
der Art, die eine gestrichene Achse beruehrt, ist nicht bestimmbar.

### _stabenden

```python
def _stabenden(p: Protokoll, art: Art, verlaeufe) -> None
```

Die Schnittgroessen an beiden Enden jedes Stabs – in der Ebene in einer
Zeile, im Raum je Ende eine: sechs Groessen je Ende waeren zu breit.

### _extremwerte

```python
def _extremwerte(p: Protokoll, art: Art, verlaeufe) -> None
```

Kleinster und groesster Wert je Stab und Groesse – dazu je Feld die
groesste Durchbiegung, wie der Bildschirm sie zeigt.

### _felder

```python
def _felder(p: Protokoll, art: Art, verlaeufe) -> None
```

Je Feld seine groesste Durchbiegung mit L/w ([[opencivil.stabwerk.felder|felder]]).

### _gleichgewicht

```python
def _gleichgewicht(p: Protokoll, art: Art, fall) -> None
```

Lasten und Lagerkraefte zusammen – null bis auf Rundung.

### _zahl

```python
def _zahl(x: float) -> str
```

Vier gueltige Ziffern – ab einer Million und unter einem Tausendstel mit Zehnerpotenz.

### matrix_latex

```python
def matrix_latex(zeilen: Sequence[Sequence[float]], faktor: float) -> str
```


## Konstanten

- `UNBEKANNTE_MIT_MATRIX = 12` – Bis zu so vielen Unbekannten stehen Gesamtmatrix, Lastvektor und Loesung mit Zahlen da.
- `GLEICHUNGSSYSTEM_LATEX = '\\mathbf{K} = \\sum_{\\text{Stäbe}} \\mathbf{T}^{\\mathsf{T}} \\cdot…` – Das Gleichungssystem in Zeichen.
- `VORGEGEBEN_LATEX = '\\mathbf{F} = \\mathbf{F}_L - \\mathbf{K}_{fs} \\cdot \\mathbf{u}_s …` – Ein Lager, das sich verschiebt: fest gehalten geht seine Verschiebung ueber die Steifigkeit der Staebe ein, an einer Feder mit ihrem Fusspunkt.
- `EINHEITEN = {'N': 'kN', 'V_y': 'kN', 'V_z': 'kN', 'T': 'kNm', 'M_y': 'kNm', 'M_z'…` – Je Schnittgroesse im Raum ihre Einheit – Kraefte in kN, Momente in kNm.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.stabwerk.art]]
- [[opencivil.stabwerk.felder]]
- [[opencivil.stabwerk.matrix]]
- [[opencivil.stabwerk.modell]]
- [[opencivil.stabwerk.raum]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stabwerk.stab]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.analytisch.herleitung]]
- [[opencivil.stabwerk.rechnung]]

## Formeln aus diesem Modul

- [[Arbeitsgleiche Knotenkräfte]] · `_ansaetze`
- [[Bettung eines Stabs]] · `_ansaetze`
- [[Gleichungssystem der Steifigkeitsmethode]] · `_ansaetze`
- [[Vorgegebene Verschiebungen der Lager]] · `vorgegeben_ansatz`
