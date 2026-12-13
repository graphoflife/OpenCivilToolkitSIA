---
erzeugt: ada639d28753
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/kennzahlen.py
> was eine Platte aufnimmt, ohne Einwirkung.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/kennzahlen.py)

## VERANTWORTUNG

Die Kennzahlen der Platte in x, gerechnet immer – ob es Lastfaelle gibt oder
nicht (Benutzer, 2026-10-16). Die Zusammenfassung zeigt sie unter jeder
Platte:

* aus der Handrechnung mit Bemessungswerten: `M_Rd+` und `M_Rd-` bei
  `N_Ed = 0`, `N_Rd+` und `N_Rd-` bei `M_Ed = 0`, dazu `x/d` bei
  `N_Ed = 0` je gezogene Seite;
* der Querkraftwiderstand bei `N_Ed = 0`. Ohne Buegel `V_Rd,max`, das
  Kleinere beider Seiten bei `M_Ed = 0`, und `V_Rd,min`, das Kleinere
  bei `M_Ed = M_Rd`. Mit Buegeln der Widerstand bei der guenstigsten
  Neigung, `V_Rd(alpha_opt)` – auch er das Kleinere beider Seiten.

x/d je Seite, das Kleinere beider Seiten auch mit Buegeln und die
Handrechnung mit Bemessungswerten hat der Benutzer am 2026-10-16 bestaetigt.

Die Vergroesserungsfaktoren omega_w und omega_w' rechnet
[[opencivil.nachweis.verformung#Vergroesserungsfaktor|Vergroesserungsfaktor]]; die
Zusammenfassung stellt sie dazu.


## WAS FEHLT, FEHLT

Jede Kennzahl steht mit ihrer Beschriftung hier ([[opencivil.nachweis.kennzahlen#Plattenkennzahlen|Plattenkennzahlen.kennzahlen]]),
und nur, was die Platte hat: ein x/d gibt es nur fuer eine Seite mit
Zugbewehrung. Bis 2026-10-18 stand fuer die andere 0, und ein Widerstand, den
die Linie nicht traf, ebenfalls – so hatte eine Platte nur mit oberer
Bewehrung den Druckwiderstand 0 statt -5000 kN.


## NICHTS ZWEIMAL

Rechnet die Tragsicherheit von Hand mit Bemessungswerten – die Vorgabe –,
lesen die Kennzahlen deren Linie aus ihrem Befund und leiten nichts ein
zweites Mal her; sonst rechnen sie eine eigene, mit Herleitung – das
entscheidet, wie beim Knicken, die
[[opencivil.nachweis.biegung_normalkraft#Linienquelle|Linienquelle]]. Die
Querkraft rechnet ihr Nachweis: er liest die
Eingaenge ([[opencivil.nachweis.querkraft#Querkraft|bezuege_ohne_faelle]]),
loest sie ([[opencivil.nachweis.querkraft_ohne_buegel#QuerkraftOhneBuegel.kurvenbeiwerte|kurvenbeiwerte]],
[[opencivil.nachweis.querkraft_buegel#QuerkraftMitBuegeln.buegelwerte|buegelwerte]])
und rechnet je Zugseite
([[opencivil.nachweis.querkraft_ohne_buegel#Kurvenbeiwerte.widerstand|widerstand]],
[[opencivil.nachweis.querkraft_buegel#Buegelwerte.suche|suche]]) – fuer seine
Faelle wie fuer die Kennzahlen. Geschrieben wird mit den Funktionen seiner
Herleitung: [[opencivil.nachweis.querkraft_ohne_buegel#beiwert_k_g|beiwert_k_g]],
[[opencivil.nachweis.querkraft#protokoll_hoehen|protokoll_hoehen]],
[[opencivil.nachweis.querkraft_ohne_buegel#protokoll_ohne_buegel|protokoll_ohne_buegel]] und
[[opencivil.nachweis.querkraft_buegel#protokoll_mit_buegeln|protokoll_mit_buegeln]]. Bis
2026-10-18 standen ihre Zeilen hier ein zweites Mal, bis 2026-11-20 ihre
Rechnung: Beiwerte, Stahl und Eingaenge eigens zusammengestellt, fuer die
Hoehen ein `Kurvenbeiwerte` voller Nullen. Eine neue Buegelgroesse nur im
Nachweis haette den Widerstand unter der Platte still abweichen lassen.


## WAS DIE GRENZEN BEDEUTEN

Ohne Buegel ist bei `M_Ed = 0` die Dehnung null und `k_d = 1`; bei
`M_Ed = M_Rd` ist sie `f_yd/E_s`, gleich wie gross `M_Rd` ist
(SIA 262:2025, 4.3.3.2.2, Gl. (38)). Dazwischen liegt jeder Widerstand ohne
Normalkraft, solange die Bewehrung elastisch bleibt. Sind plastische
Verformungen nicht auszuschliessen, gilt `1.5 * f_yd/E_s` (Gl. (41)), und
der Widerstand liegt unter `V_Rd,min`.

## Inhalt

### Plattenkennzahlen

```python
class Plattenkennzahlen(Kennzahlprozedur)
```

Die Kennzahlen einer Platte in x – siehe Dateikopf.

- `THEMA = T('Kennzahlen')`

#### Plattenkennzahlen.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Dict[str, Groesse]
```

#### Plattenkennzahlen._handrechnung

```python
def _handrechnung(self, e: Eingaben, p: Protokoll, werte: Zwischenwerte, ergebnis: Dict[str, Groesse]) -> Dict[Zugseite, float]
```

M_Rd und x/d bei N = 0, N_Rd bei M = 0 – aus der Linie der Handrechnung.

#### Plattenkennzahlen._auf_der_linie

```python
def _auf_der_linie(self, p: Protokoll, linie, ergebnis: Dict[str, Groesse], achse: geo.Achse, positiv: bool, kurz: str, titel: str) -> float
```

Ein Widerstand auf der Linie, die Gegengroesse null – hergeleitet, wie
die Linie ihn findet: als Eckpunkt oder zwischen zweien.

Getroffen wird sie immer: sie umschliesst den Querschnitt ohne
Dehnung, N = M = 0, oder geht durch ihn, und jede Gerade durch ihn
trifft sie (bei einseitiger Bewehrung als Eckpunkt,
[[opencivil.nachweis.linie#kante|kante]]).

#### Plattenkennzahlen._hoehen

```python
def _hoehen(self, e: Eingaben, werte: Zwischenwerte, p: Protokoll, seite: Zugseite, d: float, d_v: Optional[float]=None) -> Tuple[Wert, Optional[Wert]]
```

`d` der gezogenen Seite und, ohne Buegel, `d_v` – hergeleitet wie im Querkraftnachweis.

#### Plattenkennzahlen._mit_buegeln

```python
def _mit_buegeln(self, e: Eingaben, p: Protokoll, werte: Zwischenwerte, ergebnis: Dict[str, Groesse], _momente: Dict[Zugseite, float]) -> None
```

Mit Buegeln haengt der Widerstand nicht am Moment, nur an der gezogenen Seite.

#### Plattenkennzahlen._kleinstes

```python
def _kleinstes(self, p: Protokoll, ergebnis: Dict[str, Groesse], kurz: str, teile: List[Wert], titel: str) -> None
```

Das Kleinere der Seiten mit Zugbewehrung – bei nur einer sie selbst.
Eine hat die Platte immer: ohne x-Bewehrung gibt es keine Kennzahlen.


## Konstanten

- `WAHL = Rechenwahl()` – Womit die Kennzahlen rechnen: die Handrechnung mit Bemessungswerten.
- `HAND = T('Handrechnung mit Bemessungswerten')` – Woher die Eckwerte stammen – ihre Erklaerung unter der Platte.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.material.betonstahl]]
- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.linie]]
- [[opencivil.nachweis.querkraft]]
- [[opencivil.nachweis.querkraft_buegel]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.zugseite]]

## Gebraucht von

- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.platte]]

## Formeln aus diesem Modul

- [[Bezogene Druckzonenhöhe]] · `Plattenkennzahlen._handrechnung`
- [[Fliessdehnung]] · `Plattenkennzahlen._ohne_buegel`
- [[Kleinerer Widerstand beider Seiten]] · `Plattenkennzahlen._kleinstes`
- [[Querkraftwiderstand ohne Bügel bei M_Ed = 0]] · `Plattenkennzahlen._ohne_buegel`
