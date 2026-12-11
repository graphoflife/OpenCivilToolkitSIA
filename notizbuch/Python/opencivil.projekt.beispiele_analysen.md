---
erzeugt: 1aebbd06ff47
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/beispiele_analysen.py
> die gezeichneten Querschnitte des Pruefprojekts.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/beispiele_analysen.py)

## VERANTWORTUNG

Fuenf Querschnittsanalysen, die «Jeder Nachweis»
([[opencivil.projekt.beispiele#jeder_nachweis|opencivil.projekt.beispiele.jeder_nachweis]]) einmal laut fuehrt:
ein Kastentraeger und eine Stuetze aus Stahlbeton, ein Traeger mit
Spanngliedern, ein Stahltraeger und ein Holztraeger. Sie zeigen auf die
Materialien des Pruefprojekts: `b1` C30/37, `s1` B500B, `sp1` Y1860,
`st1` S355 und `h1` GL24h. Die Querschnitte im Verbund stehen in
[[opencivil.projekt.beispiele_verbund]]. Bis 2026-12-11 standen diese
fuenf in [[opencivil.projekt.beispiele]], die damit fast tausend Zeilen
hatte.

## Inhalt

### charakteristisch

```python
def charakteristisch(eintrag) -> dict
```

Charakteristische Werte fuer jedes Material, auf das der Eintrag zeigt.

### kastentraeger

```python
def kastentraeger(kennung: str) -> QuerschnittsanalyseEintrag
```

Ein Kastentraeger mit Aussparung, Bewehrung in allen drei Arten, vier
Schubwaenden als Zelle, Torsion, schiefer Biegung und Laengszugkraft,
gerechnet mit dem Spannungsblock, dazu jeder Gebrauchsnachweis bei
erhoehter Anforderung.

### stuetze

```python
def stuetze(kennung: str) -> QuerschnittsanalyseEintrag
```

Eine Stuetze, einachsig, mit charakteristischen Werten, normaler
Anforderung und Knicken.

### spannbeton

```python
def spannbeton(kennung: str) -> QuerschnittsanalyseEintrag
```

Ein Träger 400 × 800 mm mit Betonstahl oben und unten und drei
Spanngliedern aus Y1860, je eines in jedem Gesetz: vier Litzen mit
Vordehnung und Verbund, die Faktoren der Spannungen nach Vorgabe; eines
ohne Verbund mit eingegebener Fläche, 280 mm² wie zwei Litzen ⌀15.3, und
eigenen Faktoren; zwei schlaff mit Restfestigkeit. Die
Duktilität sieht unten und links Spannstahl in der Zugzone, nach rechts
nur Betonstahl, und dort geht x/d über die Grenze; sprödes Versagen und
Zwängung messen am Rissmoment mit Vorspannung, die Stahlspannung gilt
dem Betonstahl, und die Linie beginnt bei der Krümmung, die die
Vorspannung allein weckt. Am Auflager trägt das erste Glied, um 5°
geneigt, die Querkraft mit; das zweite, um -4° geneigt und neben dem
Schwerpunkt, wirkt ihr entgegen und dreht den Kasten der Schubwände; das
schlaffe zählt seine Neigung nicht.

### stahltraeger

```python
def stahltraeger(kennung: str) -> QuerschnittsanalyseEintrag
```

Ein IPE 600 aus S355, zweiachsig, jede Klasse einmal (SIA 263:2013):
im Feld plastisch, schief, mit einer Querkraft über der Hälfte von V_Rd,
die dem Steg nimmt, und mit Torsion, die nur ein Hinweis ist; mit mehr
Druck nach (54), mit noch mehr am wirksamen Querschnitt nach (60), und
reiner Druck nach (55).

Dazu Knicken und Kippen, wieder jede Klasse: im Feld nach (50) und (51),
mit Kippen unter einem dreieckigen Moment; mit Druck in Klasse 3; am
wirksamen Querschnitt nach (62) und (63); reiner Druck nach 5.3.8; und
seitlich gehalten nur (50).

### holztraeger

```python
def holztraeger(kennung: str) -> QuerschnittsanalyseEintrag
```

Ein Rechteck 160 × 400 mm aus GL24h in Feuchteklasse 2, zweiachsig, jede
Gleichung von SIA 265:2012, 4.2 einmal: Zug mit Biegung nach (21) und
Querkraft in beiden Richtungen mit Torsion nach (25); Druck mit Biegung
nach (22) und Querkraft allein nach (23); stossartig Biegung allein nach
(14) und Torsion allein nach (24); Zug allein nach (6), Druck allein
nach (10). Unter 600 mm Hoehe mit k_h.

Dazu ein Stab: Druck und Biegung mit Knicken und Kippen nach (37), Druck
allein nach (29), stossartig Biegung allein nach (38), mit k_m \< 1.


## Braucht

- [[opencivil.material.holz]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.querschnitt.gesetzwahl]]

## Gebraucht von

- [[opencivil.projekt.beispiele]]
