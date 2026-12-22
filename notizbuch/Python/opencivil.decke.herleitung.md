---
erzeugt: 3de69d3d036b
art: modul
tags: [modul]
---
> [!abstract] opencivil/decke/herleitung.py
> wie eine Decke ihre Rechnung aufschreibt.
> Paket [[opencivil.decke]] · [Quelltext](../../opencivil/decke/herleitung.py)

## VERANTWORTUNG

Die Herleitung der Streifenmethode, so dass man sie von Hand nachvollziehen
kann: die Decke in Tabellen – Platten, Linienlager, Stützen, Träger,
Lasten je Lastfall und die Kombinationen –, die Streifen je Richtung, in
welcher Reihenfolge die Durchlaufträger rechnen, wie die Last auf die Richtungen
geht, je Fall die Last und was die Lager davon tragen, und die Meldungen.
Dann die Ansätze – trägt eine Platte schief zu x und y, mit einem Hinweis
zur Fliessbedingung – und je Lastfall und Kombination: jeder Durchlaufträger mit Last,
Lagerkräften und Momenten, was jedes Lager trägt, die grössten
Schnittkräfte der Platte, die Biegewiderstände, die sie verlangt, und die
Lastverteilelemente.


## DIESELBEN ZAHLEN WIE IM BILD

Die grössten Schnittkräfte und Biegewiderstände kommen von den Proben des
Falls ([[opencivil.decke.feld#proben|proben]]), wie in den Bildern.


## GLEICHE DURCHLAUFTRÄGER IN EINER ZEILE

Tragen nebeneinander liegende Durchlaufträger dasselbe – im Kolloquium 4 achtzehn
Feldstreifen in x –, stehen sie in einer Zeile, «x1 … x18». Was sie
unterscheidet, ist nur ihr Ort quer; `s` misst längs.


## EINHEITEN

Längen in m, Dicken und Stützen in mm, Winkel in Grad gegen x, E in N/mm²,
Gewichte und Flächenlasten in kN/m², Linienlasten in kN/m, Kräfte in kN.
Die Durchlaufträger je Meter ihrer Breite: Lasten und Lagerkräfte in kN/m, Momente
in kNm/m, wie die Schnittkräfte der Platte.

## Inhalt

### von_selbst

```python
def von_selbst(platten: Sequence[str]) -> str
```

### schief

```python
def schief(platten: Sequence[str]) -> str
```

### schreiben

```python
def schreiben(p: Protokoll, system: 'Deckensystem', befund: 'Deckenbefund') -> None
```

Die ganze Herleitung einer Decke – nichts davon geht in den Befund ein, also still gar keine.

### als_ort

```python
def als_ort(punkt: geo.Punkt) -> str
```

### linienlager

```python
def linienlager(p: Protokoll, decke: Decke) -> None
```

Die Linienlager, wie sie gezeichnet sind – in beiden Verfahren gleich.

### _lager

```python
def _lager(p: Protokoll, decke: Decke, e: Optional[Ergebnis]) -> None
```

Stützen mit ihren Bereichen, Träger mit ihrer Stufe und die Bänder.

### lasten

```python
def lasten(p: Protokoll, decke: Decke) -> None
```

Die Lasten je Lastfall, wie sie beschrieben sind, und die Beiwerte der
Kombinationen – im Eigengewicht auch die Stege der Träger mit Höhe.

### _last

```python
def _last(last: Last) -> list
```

Name, Ort und Wert einer Last für die Tabelle.

### _stufe

```python
def _stufe(u: Traeger) -> str
```

Die Stufe eines Trägers – ein Band sagt stattdessen, wo es liegt.

### faelle

```python
def faelle(p: Protokoll, e, getragen: str=GETRAGEN) -> None
```

Je Lastfall und Kombination die Last und was die Lager tragen – die
Probe –, und die Meldungen der Fälle. `getragen` sagt, was die Lager
tragen: alles ausser dem, was neben den Platten liegt, und dem, was das
Verfahren nicht trägt.

### _ansaetze

```python
def _ansaetze(p: Protokoll, e: Ergebnis) -> None
```

Wie aus den Durchlaufträgern die Platte wird – je einmal, was die Decke braucht.

### _fall

```python
def _fall(p: Protokoll, e: Ergebnis, f: Fallergebnis, zellen: Sequence[Sequence[geo.Punkt]]) -> None
```

Ein Lastfall oder eine Kombination: Durchlaufträger, Lager, Platte,
Biegewiderstände, Lastverteilelemente.

### _durchlauftraeger

```python
def _durchlauftraeger(p: Protokoll, e: Ergebnis, f: Fallergebnis) -> None
```

Jeder Durchlaufträger, je Meter seiner Breite – gleiche Feldstreifen nebeneinander in einer Zeile.

### _reihe

```python
def _reihe(z: Zerlegung) -> List[Tuple[Streifen, int, Durchlauftraeger]]
```

Die Durchlaufträger in der Reihe der Zerlegung, je mit der Nummer ihres Stücks
im Streifen – nur je Richtung der Feldstreifen erst alle ersten Stücke,
dann alle zweiten: so steht x1.2 neben x2.2 statt hinter x1.1.

### _mit_stelle

```python
def _mit_stelle(m: float, s: float) -> Tuple[str, str]
```

Ein Moment in kNm/m und wo es liegt – ausser es steht als null da.

### zahl

```python
def zahl(text: str)
```

Eine Zahl als Formel, damit ihr Minus eines ist; der Strich bleibt Text.

### lagerkraefte

```python
def lagerkraefte(p: Protokoll, e, f, wie: str) -> None
```

Was jedes Lager trägt; längs eines Linienlagers die Spitze und,
eingespannt, die des Moments – `wie` sagt, wie die Kraft längs eines
Linienlagers verteilt ist.

### schnittkraefte

```python
def schnittkraefte(p: Protokoll, proben: Sequence[feld.Probe], groessen=SCHNITTKRAEFTE, wo: str=T('Gesucht am Schwerpunkt jeder Zelle der Bilder und an den Stellen, an denen ein Durchlaufträger springt oder Querkraft oder Last null werden.')) -> None
```

Die grössten und kleinsten Schnittkräfte der Platte, mit Ort – `wo` sagt, wo gesucht ist.

### widerstaende

```python
def widerstaende(p: Protokoll, proben: Sequence[feld.Probe], titel: str=T('Erforderliche Biegewiderstände, ohne Lastverteilelemente')) -> None
```

Die grössten erforderlichen Biegewiderstände, mit Ort.

### ort_von

```python
def ort_von(stelle: geo.Punkt, wert: float) -> str
```

Wo ein Wert liegt, in der Einheit des Berichts – ausser er steht als null da: das ist er an vielen Orten.

### _lastverteilelemente

```python
def _lastverteilelemente(p: Protokoll, e: Ergebnis, f: Fallergebnis) -> None
```

Je Stütze und Einzellast, was ihr Bereich zusätzlich braucht.


## Konstanten

- `ANNAHME = T('Streifenmethode (Stahlbeton II, 7.2 Platten, Folien 27 bis 39): je…` – Was die Streifenmethode annimmt.
- `AUTOMATISCH = T('Automatisch, nach Folie 31 verallgemeinert: je Zelle zweier Feldst…` – Die automatische Aufteilung in Worten – die Regel steht in [[opencivil.decke.aufteilung|aufteilung]].
- `BAENDER = T('Die Bänder legt die Rechnung selbst, weil sie automatisch aufteilt…` – Wo die Rechnung Bänder legt – die Regel steht in [[opencivil.decke.baender|baender]].
- `MITTE = '\\alpha_{\\mathrm{kurz}} = \\min\\left(1;\\ \\frac{1}{2} + \\frac{1}…` – Der Anteil in die kürzere Spannweite fern der Lager ([[opencivil.decke.aufteilung#in_der_mitte|in_der_mitte]]).
- `STREIFEN_IN_XY = '\\begin{aligned} & m = \\frac{M}{b} \\qquad m_x = m \\cdot \\cos^2\\…` – Vom Streifen zur Platte – die Transformation der Folie 14, rückwärts gelesen ([[opencivil.decke.feld|feld]]).
- `FLAECHENLAGER = 'p_{\\mathrm{Lager}} = \\frac{R}{l}'` – Ein Flächenlager drückt gleichmässig über seine Breite (Folie 33).
- `FLIESSBEDINGUNG = "\\begin{aligned} & m_{xu} \\ge m_x + |m_{xy}| \\qquad m_{yu} \\ge m_…` – Die linearisierte Fliessbedingung, `k = k' = 1` ([[opencivil.decke.feld#widerstaende|widerstaende]]).
- `LASTVERTEILELEMENT = "\\begin{aligned} & m'_{xu} \\ge \\frac{Q}{8} \\cdot \\frac{l_x}{l_y}…` – Was ein Lastverteilelement zusätzlich braucht ([[opencivil.decke.feld#Lastverteilelement|Lastverteilelement]]).
- `SCHNITTKRAEFTE = (('m_x', 'm_x', 'kNm/m', 0.001), ('m_y', 'm_y', 'kNm/m', 0.001), ('m_…` – Die Schnittkräfte der Platte im Bericht: je Grösse ihr Zeichen, ihre Einheit und ihr Faktor aus SI.
- `LAENGS = T('Längs eines Linienlagers gibt jeder Durchlaufträger seine Kraft gl…` – Wie die Kraft längs eines Linienlagers verteilt ist, in der Streifenmethode.
- `EINGESPANNT = T('Ebenso m_max, das Moment, das ein eingespanntes Lager hält, mit de…` – Was ein eingespanntes Linienlager im Bericht über sein Moment sagt – in beiden Verfahren.
- `WIDERSTAENDE = (('m_xu', 'm_{xu}', T('unten, in x')), ('m_yu', 'm_{yu}', T('unten, i…` – Die Biegewiderstände: Grösse aus [[opencivil.decke.feld#Konstanten|WIDERSTANDSGROESSEN]], Zeichen, Bedeutung.
- `JA = {True: T('ja'), False: T('nein')}` – Ja und nein in den Tabellen.
- `GETRAGEN = T('Die Lager tragen die ganze Last ausser dem, was neben den Platten …` – Was die Lager tragen, in der Streifenmethode.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.decke.aufteilung]]
- [[opencivil.decke.baender]]
- [[opencivil.decke.feld]]
- [[opencivil.decke.geometrie]]
- [[opencivil.decke.lasten]]
- [[opencivil.decke.modell]]
- [[opencivil.decke.rechnung]]
- [[opencivil.decke.streifen]]
- [[opencivil.decke.werk]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.stabwerk.verlauf]]

## Gebraucht von

- [[opencivil.decke.fem.herleitung]]
- [[opencivil.decke.werk]]
- [[opencivil.fachwerkmodell.herleitung]]
- [[opencivil.fachwerkmodell.pruefen]]
- [[opencivil.fachwerkmodell.werk]]

## Formeln aus diesem Modul

- [[Lastverteilelement]] · `_ansaetze`
- [[Linearisierte Fliessbedingung]] · `_ansaetze`
- [[Pressung eines Flächenlagers]] · `_ansaetze`
- [[Schnittkräfte eines Streifens in x und y]] · `_ansaetze`
