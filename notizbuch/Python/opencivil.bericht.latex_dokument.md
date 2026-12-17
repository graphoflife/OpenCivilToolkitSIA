---
erzeugt: 0828489f66b5
art: modul
tags: [modul]
---
> [!abstract] opencivil/bericht/latex_dokument.py
> Ausgabe einer Loesung als LaTeX-Dokument.
> Paket [[opencivil.bericht]] · [Quelltext](../../opencivil/bericht/latex_dokument.py)

## VERANTWORTUNG

Schreibt aus einer [[opencivil.core.rechenwerk#Loesung|Loesung]] ein vollstaendiges, fuer sich uebersetzbares
`.tex`-Dokument und uebersetzt es zu PDF, sofern eine TeX-Maschine vorhanden
ist. Ist keine da, bleibt es beim `.tex` – das laesst sich unveraendert in
Overleaf einfuegen.

Wie der Konsolenbericht rechnet auch dieser Baustein nichts: was im Bericht
steht, legt [[opencivil.bericht.gliederung#bericht|opencivil.bericht.gliederung.bericht]] fest, hier wird es
nur gesetzt.


## EIGENSTAENDIG NUTZBAR


```python
from opencivil.bericht.latex_dokument import schreibe
ergebnis = schreibe(loesung, "ausgabe/decke.tex", titel="Decke über EG")
print(ergebnis.pdf_pfad or ergebnis.meldung)
```

## Inhalt

### praeambel

```python
def praeambel(sprache: str) -> str
```

Die Präambel in `sprache`: nur die Zeile für babel ändert sich ([[opencivil.bericht.latex_dokument#Konstanten|BABEL]]).

### Ausgabeergebnis

```python
@dataclass
class Ausgabeergebnis
```

Was beim Schreiben (und allenfalls Uebersetzen) herauskam.

- `tex_pfad: Path`
- `pdf_pfad: Optional[Path] = None`
- `maschine: str = ''`
- `meldung: str = ''`

#### Ausgabeergebnis.hat_pdf

```python
@property
def hat_pdf(self) -> bool
```

#### Ausgabeergebnis.satz

```python
@property
def satz(self) -> str
```

Was herauskam, als Satz – am Ausgang in der Sprache der Seite.

### _stufe

```python
def _stufe(nummer: int) -> str
```

Die Gliederungsstufe; tiefer als die letzte geht es nicht.

### als_tex

```python
def als_tex(loesung: Loesung, titel: str=BERECHNUNG, untertitel: str='', *, aufbau: Optional['Aufbau']=None, sprache: str='de') -> str
```

Baut das vollstaendige LaTeX-Dokument – mit `aufbau` die Nachweise je Platte.

### finde_tex_maschine

```python
def finde_tex_maschine() -> Optional[tuple[str, Sequence[str]]]
```

Sucht eine verfuegbare TeX-Maschine. None, wenn keine da ist.

### uebersetze

```python
def uebersetze(tex_pfad: str | Path) -> Ausgabeergebnis
```

Uebersetzt ein vorhandenes `.tex` zu PDF, sofern eine Maschine da ist.

Fehlt jede TeX-Maschine, ist das kein Fehler: das `.tex` steht dann
trotzdem bereit und die Meldung sagt, was fehlt.

Eigener Schritt, weil das Bauen des Dokuments ueberall laeuft, das
Uebersetzen aber einen Unterprozess braucht – und den gibt es im Browser
nicht. Dort endet der Weg beim `.tex`.

### schreibe

```python
def schreibe(loesung: Loesung, pfad: str | Path, *, titel: str=BERECHNUNG, untertitel: str='', pdf: bool=True, aufbau: Optional['Aufbau']=None, sprache: str='de') -> Ausgabeergebnis
```

Schreibt das `.tex` und uebersetzt es, wenn moeglich, zu PDF.


## Konstanten

- `TEX_MASCHINEN = (('tectonic', ('tectonic', '--keep-logs', '--outdir')), ('latexmk', (…` – Uebersetzer in der Reihenfolge, in der sie versucht werden.
- `PRAEAMBEL = '\\documentclass[11pt,a4paper]{article}\n\\usepackage[utf8]{inputenc}…`
- `BABEL = {'de': '\\usepackage[ngerman]{babel}', 'en': '\\usepackage[shorthands…` – Die Zeile für babel je Sprache. Ausser auf Deutsch ohne Kurzbefehle: die französischen machten «:» und «;» zu Befehlen, auch in einer Formel. Den schmalen Abstand vor «:» setzt die französische Übersetzung selbst, babel setzt darum keinen. Die Prüfsprache ist Deutsch.
- `_STUFEN = ('section', 'subsection', 'subsubsection', 'paragraph')`
- `TAFEL = {TitelBlock: _titel, TextBlock: _text, GleichungBlock: _gleichung, Ta…` – Je Blockart, wie das LaTeX-Dokument sie setzt – jede als Zeilen.

## Braucht

- [[opencivil.bericht.gliederung]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt]]

## Gebraucht von

- [[opencivil.ergebnis]]
- [[opencivil.web.dienst]]
