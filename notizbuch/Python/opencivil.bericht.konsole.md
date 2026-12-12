---
erzeugt: 9e5b1767af71
art: modul
tags: [modul]
---
> [!abstract] opencivil/bericht/konsole.py
> Ausgabe einer Loesung auf der Konsole.
> Paket [[opencivil.bericht]] · [Quelltext](../../opencivil/bericht/konsole.py)

## VERANTWORTUNG

Macht das Backend fuer sich allein bedienbar. Die LaTeX-Formeln des Berichts
werden roh ausgegeben – nicht gesetzt, sondern als Quelltext, damit man sie
lesen, pruefen und direkt weiterverwenden kann. Nur die Zusammenfassung
schreibt sie als lesbaren Text ([[opencivil.bericht.konsole#zusammenfassung|zusammenfassung]]).

Der Bericht ist reine Darstellung: was darin steht und in welcher Folge,
legt [[opencivil.bericht.gliederung#bericht|opencivil.bericht.gliederung.bericht]] fest – fuer die Konsole
wie fuer das LaTeX-Dokument. Hier wird es nur als Text gesetzt.


## EIGENSTAENDIG NUTZBAR


```python
from opencivil.bericht.konsole import drucke
drucke(loesung, titel="Materialkennwerte C30/37")
```

## Inhalt

### _umbrechen

```python
def _umbrechen(text: str, einzug: int=0) -> List[str]
```

Bricht Fliesstext auf die Terminalbreite um.

### protokoll_zeilen

```python
def protokoll_zeilen(protokoll: Protokoll, sprache: str='de') -> List[str]
```

Wandelt eine Mitschrift in Konsolenzeilen um.

### _zelle

```python
def _zelle(zelle: Zelle) -> str
```

Text wie er ist; eine Formel als Quelltext, wie ueberall auf der Konsole.

### _tabelle_zeilen

```python
def _tabelle_zeilen(block: TabellenBlock, einzug: int, als_text: Callable[[Zelle], str]=_zelle) -> List[str]
```

Setzt die Tabelle als Text – Spaltenbreiten nach dem laengsten Eintrag,
jede Zelle, wie `als_text` sie schreibt.

Zahlen rechts, Text links, wenn die Tabelle es sagt (`ausrichtung` wie
in LaTeX, `l`, `c` oder `r` je Spalte). Ohne Angabe alles rechts.
Frueher galt immer rechts, auch wo die Tabelle `l` verlangte – im
LaTeX-Dokument stand sie richtig, auf der Konsole nicht.

### zusammenfassung

```python
def zusammenfassung(zusammenfassung: 'Zusammenfassung', sprache: str='de') -> str
```

Je Bauteil seine Karten – die Zusammenfassung der Oberflaeche, fuer die
Konsole: je Karte ihr Titel, darunter ihre Gleichungen und Tabellen und
ihre Saetze, mit der Marke wie im Bericht.

Welche Karten dastehen, entscheidet
[[opencivil.bericht.zusammenfassung#karten|opencivil.bericht.zusammenfassung.karten]]; hier wird nur gesetzt.
Anders als im Bericht stehen die Formeln als lesbarer Text da: eine
Zusammenfassung liest man auf einen Blick, auch in der App «Python». Bis
2026-12-11 baute die Konsole ihre eigene Tabelle der Nachweise, mit einer
Spalte fuer das Urteil, und liess alles andere weg.

### _karte

```python
def _karte(karte: 'Karte', sprache: str) -> List[str]
```

Eine Karte: ihr Titel, eingerueckt darunter ihre Bloecke ohne Titel und ihre Saetze.

### _klar

```python
def _klar(latex: str) -> str
```

Eine Formel als lesbarer Text ([[opencivil.core.klartext#klartext|klartext]]), sonst roh.

### _klarzelle

```python
def _klarzelle(zelle: Zelle) -> str
```

Eine Zelle der Zusammenfassung: Text, wie er ist, eine Formel lesbar und in einer Zeile.

### als_text

```python
def als_text(loesung: Loesung, titel: str='Berechnung', *, aufbau: Optional['Aufbau']=None, sprache: str='de') -> str
```

Der ganze Bericht als Text – mit `aufbau` die Nachweise je Platte.

### drucke

```python
def drucke(loesung: Loesung, titel: str='Berechnung', datei: Optional[TextIO]=None, *, aufbau: Optional['Aufbau']=None, sprache: str='de') -> None
```

Schreibt den Bericht auf die Konsole (oder einen anderen Datenstrom).


## Konstanten

- `_BREITE = min(shutil.get_terminal_size((100, 24)).columns, 100)`
- `_MARKE = {HinweisArt.INFO: 'i', HinweisArt.WARNUNG: '!', HinweisArt.ANNAHME: '…`
- `TAFEL = {TitelBlock: _titel, TextBlock: _text, GleichungBlock: _gleichung, Ta…` – Je Blockart, wie die Konsole sie setzt – jede als Zeilen.

## Braucht

- [[opencivil.bericht.gliederung]]
- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.core.klartext]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt]]

## Gebraucht von

- [[opencivil.ergebnis]]
