---
erzeugt: b78e1f4e2b5c
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/sproedes_versagen.py
> Mindestbewehrung gegen sprödes Versagen.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/sproedes_versagen.py)

## VERANTWORTUNG

Prueft je Bewehrungslage, ob der Biegewiderstand das Rissmoment uebertrifft:

```python
M_Rd(N_Ed = 0)  >=  M_Riss
```


## WARUM DIESE FORM

Ein zu schwach bewehrter Querschnitt reisst und versagt im selben Augenblick.
Die Frage ist also nicht, welche Spannung im Stahl entsteht, sondern schlicht,
ob der bewehrte Querschnitt mehr traegt als der unbewehrte im Augenblick des
Risses. Genau das ist `M_Rd >= M_Riss`.

Frueher stand hier `M_s,adm = sigma_s,adm * A_s * z`. Das war ein anderer
Nachweis – naemlich der gegen eine **Zwaengung auf Biegung**, und der steht
jetzt in [[opencivil.nachweis.mindestbewehrung]]. Bei normaler Anforderung
war er ausserdem *weniger* streng als `M_Rd`: `f_yk/f_yd = 1.15` wiegt den
kleineren Hebelarm des gerissenen Querschnitts mehr als auf.

`M_Rd(N_Ed = 0)` kommt aus der Resistenzlinie der Tragsicherheit und ist
dort hergeleitet; hier wird es nur noch gegenuebergestellt. Es ist immer der
Bemessungswert: rechnet die Tragsicherheit mit charakteristischen Werten,
kommt er aus der
[[opencivil.nachweis.biegung_normalkraft#Bemessungslinie|Bemessungslinie]]. Bis
2026-12-22 stand hier dann `M_Rk`, und es genuegten rund 13 % weniger
Bewehrung. Das Rissmoment gehoert dem **ungerissenen** Bruttoquerschnitt:

```
k_t      = 1 / (1 + 0.5 * h/3)            h in Metern
f_ct,eff = k_t * f_ctm
M_Riss   = f_ct,eff * h^2 * b / 6
```

Der Teiler 3 gilt fuer Platten und Rechtecke unter Biegung; unter Zug zaehlt
die kleinste Abmessung des gezogenen Teils, bei der Platte die ganze Dicke
(SIA 262:2025, 4.4.1.3, (100)). Die Bedingung selbst steht in 4.3.1.2.

## Inhalt

### Lagenergebnis

```python
@dataclass
class Lagenergebnis(Fallausgang)
```

Was der Nachweis fuer eine Lage gefunden hat: M_Rd gegen M_Riss.

- `lage: Bewehrungslage`
- `M_Rd: float = 0.0` – Biegewiderstand bei N_Ed = 0 auf der Seite dieser Lage, in Nm (Betrag).

### SproedesVersagen

```python
class SproedesVersagen(Lagennachweis)
```

Mindestbewehrung gegen sprödes Versagen ([[opencivil.nachweis.lagennachweis#Lagennachweis|Lagennachweis]]).

Ein Nachweis je Platte, ein Urteil je Lage der Tragrichtung. In der
Zusammenfassung steht die ungünstigere der beiden – geht die auf, geht
auch die andere auf.

`M_Rd(N=0)` kommt als Eingang aus dem M-N-Nachweis oder seiner
Bemessungslinie (`linie`). Als Eingang und nicht
als mitgegebene Zahl, damit die Abhängigkeit im Graphen steht und die
Rückverfolgung sie zeigt.

- `THEMA = T('Sprödes Versagen')`
- `ART = 'SV'`
- `KUERZEL = 'SV'`
- `BENENNUNG = T('sprödes Versagen')`
- `REFERENZ = 'SIA 262:2025, 4.3.1.2'`

#### SproedesVersagen.ansatz

```python
def ansatz(self, e: Eingaben, p: Protokoll) -> Tuple[RissmomentRechteck, Wert]
```

Das Rissmoment des Rechtecks – und seine Herleitung.

#### SproedesVersagen.eine_lage

```python
def eine_lage(self, e: Eingaben, lage: Bewehrungslage, ansatz: Tuple[RissmomentRechteck, Wert]) -> Lagenergebnis
```

#### SproedesVersagen._m_rd

```python
def _m_rd(self, erg: Lagenergebnis) -> Wert
```

Der Biegewiderstand der Lage – der Widerstand in Tabelle und Herleitung.

#### SproedesVersagen.protokoll_lage

```python
def protokoll_lage(self, p: Protokoll, e: Eingaben, erg: Lagenergebnis, ansatz: Tuple[RissmomentRechteck, Wert]) -> None
```


## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.latex]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.lagennachweis]]
- [[opencivil.nachweis.rissgroessen]]
- [[opencivil.querschnitt.platte]]

## Gebraucht von

- [[opencivil.nachweis.richtungsnachweise]]
- [[opencivil.projekt.aufbau.platte]]
