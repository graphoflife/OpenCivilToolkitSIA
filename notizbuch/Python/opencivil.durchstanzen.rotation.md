---
erzeugt: 805df9280c64
art: modul
tags: [modul]
---
> [!abstract] opencivil/durchstanzen/rotation.py
> die Plattenrotation an der Stütze, SIA 262:2025, 4.3.6.4.
> Paket [[opencivil.durchstanzen]] · [Quelltext](../../opencivil/durchstanzen/rotation.py)

## VERANTWORTUNG

ψ je Richtung und die massgebende (4.3.6.4.1), mit allem, was dazu gehört
– r_s, die Breite der Stützstreifen und die Momente in ihnen, m_sd und
m_Rd –, je mit seiner Herleitung. Nachweis und Kennzahl
([[opencivil.durchstanzen.nachweis#Stuetzenrechnung|Stuetzenrechnung]]) rechnen sie bei
der Stützenkraft, die sie gerade prüfen. Bis 2026-12-11 stand das mitten in
der Stützenrechnung.


## DIE PLATTENROTATION (4.3.6.4.2)

In Näherungsstufe 1 ist `m_sd/m_Rd = 1`; in Stufe 2 kommen die Momente im
Stützstreifen aus den Gleichungen (62) bis (65), in Stufe 3 gibt sie der
Benutzer an, und in (60) steht 1.2 statt 1.5 als erster Faktor; an Rand- und
Eckstützen gilt dann r_s ≥ 2/3 · b_sr (4.3.6.4.8). `r_s = 0.22 · l` in den
Stufen 1 und 2 (4.3.6.4.4). Massgebend ist die grössere Rotation der beiden
Richtungen. Für Wandende und Wandecke nennt 4.3.6.4.7 keine Momente; dort
rechnet Stufe 2 wie Stufe 1, und die Herleitung sagt es.


## DIE BREITE DER STÜTZSTREIFEN (4.3.6.4.6, Figur 25)

`b_s = 1.5 · √(r_sx · r_sy) ≤ l_min`. Ein Streifen senkrecht zum Rand einer
Randstütze und die Randstreifen einer Eckstütze sind auf `b_sr` begrenzt:
die Breite, die zwei Linien unter 45° von den inneren Ecken der Stütze am
Plattenrand einschliessen, `b_sr = b_x + 2 · (b_y + a_y)` für den Streifen
in y, entsprechend in x. An der Randstütze ist der Streifen
`min[b_s; b_sr]` breit. An der Eckstütze schneidet ihn quer der zweite
Rand ab: die halbe Breite `min[b_s; b_sr]/2` innen, zum zweiten Rand hin
nur bis zu ihm, `b_x/2 + a_x` für den Streifen in y, höchstens ebenso viel.
Bis 2026-11-14 lag er an der Ecke symmetrisch um die Achse, bis zu 50 %
breiter, als Figur 25 ihn zeigt.

DIE KRAFT IN m_sd (Benutzer, 2026-11-26):
Die Gleichungen (62) bis (65) rechnen mit der ganzen Auflagerkraft `V_d`,
ohne die Last innerhalb des Nachweisschnitts abzuziehen. Die Norm sagt nicht
ausdruecklich, welches V_d dort gilt; der Abzug nach 4.3.6.2.6 ist erlaubt,
nicht verlangt. Das Skript «Stahlbeton II, 7.4 Platten» (Kaufmann, FS 2026,
Folie 28) verknuepft m_sd mit der Stuetzenreaktion: die Momente im
Stuetzstreifen entstehen aus der ganzen Stuetzenkraft. Das liegt auf der
sicheren Seite. Den Abzug behaelt die Querkraft im Nachweis, in (66) und
(67) und am aeusseren Schnitt. Bis 2026-11-25 kam m_sd aus V_d,red – bei
einer Bodenplatte mit 150 kN/m² Bodenpressung bis 7 % zu viel Widerstand,
bei einer Decke unter 1 %.

## Inhalt

### Rotation

```python
@dataclass(frozen=True)
class Rotation
```

Die Plattenrotation in einer Richtung: r_s, m_sd/m_Rd und ψ.

- `richtung: Richtung`
- `r_s: float`
- `m_sd: Optional[float]`
- `m_Rd: Optional[float]`
- `psi: float`

### plattenrotation

```python
def plattenrotation(stelle: Durchstanzstelle, e: Eingaben, p: Protokoll, w: Zwischenwerte, g: Stuetzenschnitt, V_d: Wert) -> Tuple[Tuple[Rotation, ...], Wert]
```

ψ je Richtung und die massgebende, die grössere (4.3.6.4.1) – bei der
Stützenkraft `V_d`, mit `d` und den Lagen, die `g` für ψ nennt
([[opencivil.durchstanzen.nachweis#Stuetzenschnitt.rotation|rotation]]).

### _m_Rd

```python
def _m_Rd(s: Durchstanzstelle, e: Eingaben, p: Protokoll, w: Zwischenwerte, r: Richtung, d_r: Wert) -> Wert
```

Der Biegewiderstand je Meter im Stützstreifen, aus dem
Kräftegleichgewicht (Spannungsblock).

### _m_sd

```python
def _m_sd(s: Durchstanzstelle, e: Eingaben, p: Protokoll, w: Zwischenwerte, r_s: Dict[Richtung, Wert], e_u: Tuple[float, float], masse: Dict[str, float], V_d: Wert) -> Dict[Richtung, Optional[Wert]]
```

Die mittleren Momente im Stützstreifen in Näherungsstufe 2 (4.3.6.4.7),
aus der ganzen Auflagerkraft `V_d` – siehe Dateikopf.

### _b_sr

```python
def _b_sr(p: Protokoll, w: Zwischenwerte, r: Richtung, rand: Randbreite) -> Wert
```

b_sr des Streifens in `r`: zwischen den Linien unter 45° (Figur 25) – siehe Kopf.

### _breite_am_rand

```python
def _breite_am_rand(p: Protokoll, w: Zwischenwerte, r: Richtung, b_s: Wert, rand: Randbreite) -> Wert
```

Die Breite eines Streifens, den der Plattenrand begrenzt: höchstens
b_sr, an der Ecke vom zweiten Rand abgeschnitten – siehe Dateikopf.

### _r_s_am_rand

```python
def _r_s_am_rand(e: Eingaben, p: Protokoll, w: Zwischenwerte, r: Richtung, rand: Randbreite) -> Wert
```

In Stufe 3 an Rand- und Eckstützen: r_s mindestens 2/3 · b_sr (4.3.6.4.8).


## Konstanten

- `R_S = 0.22` – `r_s = R_S · l` in den Näherungsstufen 1 und 2 (SIA 262:2025, 4.3.6.4.4).

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.durchstanzen.flaeche]]
- [[opencivil.durchstanzen.nachweis]]
- [[opencivil.durchstanzen.stelle]]
- [[opencivil.durchstanzen.stufen]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.werkstoffgesetz]]

## Gebraucht von

- [[opencivil.durchstanzen.nachweis]]
- [[opencivil.fundament.durchstanzen]]

## Formeln aus diesem Modul

- [[Abstand zum Momentennullpunkt]] · `plattenrotation`
- [[Abstand zum Momentennullpunkt am Plattenrand]] · `_r_s_am_rand`
- [[Biegebewehrung im Stützstreifen je Meter]] · `_m_Rd`
- [[Biegewiderstand im Stützstreifen]] · `_m_Rd`
- [[Breite des Randstreifens an der Eckstütze]] · `_breite_am_rand`
- [[Breite des Stützstreifens]] · `_m_sd`
- [[Breite des Stützstreifens am Plattenrand]] · `_b_sr`
- [[Breite des Stützstreifens senkrecht zum Rand]] · `_breite_am_rand`
- [[Druckzonenhöhe im Stützstreifen]] · `_m_Rd`
- [[Massgebende Plattenrotation – die grössere]] · `plattenrotation`
- [[Mittleres Moment im Stützstreifen]] · `_m_sd`
- [[Plattenrotation]] · `plattenrotation`
