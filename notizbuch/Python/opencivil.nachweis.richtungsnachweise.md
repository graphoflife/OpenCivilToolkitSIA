---
erzeugt: a91d705f3ae7
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/richtungsnachweise.py
> Duktilitaet und sproedes Versagen des gezeichneten Querschnitts.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/richtungsnachweise.py)

## VERANTWORTUNG

Zwei Nachweise, die wie bei der Platte dem Querschnitt gehoeren und keinem
Lastfall: Duktilitaet (`x/d`) und sproedes Versagen (`M_Rd >= M_Riss`).
Wo die Platte je Lage fragt, fragt der gezeichnete Querschnitt je Richtung:
Zug unten, oben, links, rechts – einachsig nur unten und oben. In der
Zusammenfassung steht die unguenstigere ([[opencivil.nachweis.richtungsnachweise#Richtungsnachweis|Richtungsnachweis]]).

Gerechnet wird bei reiner Biegung, `N = 0`, mit dem Bruchzustand aus
[[opencivil.querschnitt.interaktion]] – immer mit Bemessungswerten, wie
bei der Platte; bis 2026-12-22 mit den Werten, die Biegung und Normalkraft
waehlen, charakteristisch also mit `M_Rk`. Eine Richtung ohne Bewehrung auf
ihrer gezogenen Seite des Schwerpunkts hat keinen solchen Nachweis – dort
steht ein Satz und kein Urteil, wie bei einer unbewehrten Lage der Platte.


## ANNAHMEN

Das Rissmoment gehoert dem ungerissenen Bruttoquerschnitt: unter reiner
Biegung das Moment, bei dem `f_ct,eff` zum ersten Mal irgendwo erreicht
wird – mit `I_yz`, einachsig mit waagrechter Nulllinie. Es steht mit den
uebrigen Rissgroessen an einer Stelle ([[opencivil.nachweis.rissgroessen]]);
die Zwaengung auf Biegung ([[opencivil.nachweis.qa_gebrauch]]) haelt
dasselbe Rissmoment gegen ihre Bewehrung.

## Inhalt

### grade_je_seite

```python
def grade_je_seite(basis: str, symbol: str, beschreibung: str, referenz: str, analyse: Querschnittsanalyse) -> Dict[str, WertDef]
```

Je Zugseite der Analyse ein Erfuellungsgrad – Kennung, Zeichen und Text
nach einem Muster fuer alle Nachweise des gezeichneten Querschnitts, die
je Seite urteilen: `alpha_{eff,<symbol>,<Seite>}`.

### Richtungsnachweis

```python
class Richtungsnachweis(Teilnachweis)
```

Ein Nachweis des gezeichneten Querschnitts mit einem Urteil je Zugseite:
die Seiten sind Teile derselben Frage. Je Seite ein Titel; wo auf ihrer
gezogenen Seite des Schwerpunkts kein Stab liegt, steht ein Satz und kein
Urteil ([[opencivil.nachweis.richtungsnachweise#Richtungsnachweis.je_seite|je_seite]]). Bis 2026-11-21 schrieben Duktilitaet,
sproedes Versagen und Zwaengung auf Biegung das je selbst.

- `TEILE_EINER_FRAGE = True`
- `analyse: Querschnittsanalyse`

#### Richtungsnachweis.je_seite

```python
def je_seite(self, p: Protokoll, eine_seite: Callable[[Zugseite], Optional[Fallausgang]]) -> Ausfuehrung
```

Je Zugseite der Analyse ihr Titel und ihr Nachweis; `eine_seite`
gibt `None`, wo die gezogene Seite keine Bewehrung hat.

#### Richtungsnachweis.teilname

```python
def teilname(self, seite: Zugseite) -> str
```

### DuktilitaetQA

```python
class DuktilitaetQA(Richtungsnachweis)
```

`x/d <= k * 435 N/mm^2 / f_yd` bei reiner Biegung, je Richtung.

- `THEMA = T('Duktilität je Richtung')`
- `LANGNAME = T('Duktilität')`
- `ART = 'x/d'`

#### DuktilitaetQA.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll)
```

### SproedesVersagenQA

```python
class SproedesVersagenQA(Richtungsnachweis)
```

`M_Rd(N = 0) >= M_Riss` je Richtung.

- `THEMA = T('Sprödes Versagen je Richtung')`
- `LANGNAME = T('Sprödes Versagen')`
- `ART = T('Riss')`

#### SproedesVersagenQA.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll)
```


## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.material.basis]]
- [[opencivil.nachweis.duktilitaet]]
- [[opencivil.nachweis.rissgroessen]]
- [[opencivil.nachweis.sproedes_versagen]]
- [[opencivil.querschnitt.analyse]]
- [[opencivil.querschnitt.zugseite]]

## Gebraucht von

- [[opencivil.nachweis.qa_gebrauch]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]

## Formeln aus diesem Modul

- [[Bedingung gegen sprödes Versagen]] · `SproedesVersagenQA.pruefe`
- [[Bezogene Druckzonenhöhe bei reiner Biegung]] · `DuktilitaetQA.pruefe`
