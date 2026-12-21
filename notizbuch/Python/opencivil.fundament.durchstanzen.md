---
erzeugt: 97c836252882
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/durchstanzen.py
> das Durchstanzen am Einzelfundament.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/durchstanzen.py)

## VERANTWORTUNG

Je Kombination der Tragsicherheit, ohne Durchstanzbewehrung, mit dem
Rechenweg der App «Durchstanzen» ([[opencivil.durchstanzen]]); in einer
Bodenplatte dazu der Schnitt in der Platte.


## EINHEITEN

SI-Basis.

## Inhalt

### Durchstanzpunkt

```python
@dataclass(frozen=True)
class Durchstanzpunkt
```

Ein Schnitt um die Stütze, gerechnet: was wirkt und was widersteht.

- `schnitt: schnitte.Rundschnitt`
- `abzug: float`
- `V_red: float`
- `e_u: float`
- `b: float`
- `k_e: float`
- `k_r: float`
- `V_Rd: float`

#### Durchstanzpunkt.grad

```python
@property
def grad(self) -> float
```

### Durchstanzen

```python
class Durchstanzen(Fundamentnachweis)
```

Durchstanzen der Stütze durch das Einzelfundament, ohne
Durchstanzbewehrung (SIA 262:2025, 4.3.6): der geschlossene Schnitt
d_v/2 um die Stütze, beim Anzug dazu Schnitte weiter aussen. Die Pressung
innerhalb des Schnitts zählt ab (4.3.6.2.6); e_u aus den Momenten der
Stütze (57). ψ nach (60) mit r_s von der Achse bis zum Rand je Richtung
und m_sd/m_Rd = 1, wie in Stufe 1 (nach Vorgabe, nicht nachgeschlagen).

- `THEMA = T('Durchstanzen')`
- `ART = 'DS'`
- `FELD = 'durchstanzen'`
- `MIT_K_G = True`

#### Durchstanzen.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, k_g) -> Fallausgang
```

### _psi_schreiben

```python
def _psi_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund, d: Wert) -> Wert
```

ψ je Richtung nach (60), r_s von der Achse bis zum Rand der Sohle,
m_sd/m_Rd = 1, mit der statischen Höhe `d`; die grössere gilt.

### _ausmitte

```python
def _ausmitte(fall: Lastfall) -> float
```

e_u, die Ausmitte der Stützenlast aus ihren Momenten – null ohne Druck.

### _k_e_schreiben

```python
def _k_e_schreiben(p: Protokoll, w: Zwischenwerte, k, V_d: Wert, A: Wert, e_u_si: float, b_si: float, k_e_si: float) -> Wert
```

k_e aus der Ausmitte der Stützenlast (57): `e_u_si`, `b_si` und `k_e_si` gerechnet.

### _k_r_schreiben

```python
def _k_r_schreiben(p: Protokoll, w: Zwischenwerte, k_r_si: float, psi: Wert, d: Wert, k_g: Wert) -> Wert
```

k_r nach (59), gerechnet als `k_r_si`, mit seiner Zeile.

### _widerstand_schreiben

```python
def _widerstand_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, V_Rd_si: float, k_r: Wert, d_v: Wert, k_e: Wert, u: Wert, *, platte: bool) -> Wert
```

V_Rd,c nach (58), gerechnet als `V_Rd_si`, mit seiner Zeile: um die
Stütze oder in der Platte.

### DurchstanzenPlatte

```python
class DurchstanzenPlatte(Fundamentnachweis)
```

In einer Bodenplatte: der Schnitt in der Platte 0.5·d_v vor der
einspringenden Ecke, innerhalb des Umrisses der Vertiefung (SIA 262:2025,
Figur 24c). Die ganze Last steht auf der Sohle der Vertiefung; durch den
Schnitt geht, was die Pressung unter der Sohle ausserhalb von ihm trägt
(Benutzer, 2026-12-21; bis dahin die Pressung über eine eingegebene
Einzugsfläche). Umschliesst er die ganze Sohle, geht nichts durch ihn,
und es gibt keinen Nachweis. ψ wie innen, mit r_s bis zum Rand der Sohle
und d der Platte (nach Vorgabe, nicht nachgeschlagen).

- `THEMA = T('Durchstanzen der Bodenplatte')`
- `ART = 'DSP'`
- `FELD = 'durchstanzen_platte'`
- `MIT_K_G = True`

#### DurchstanzenPlatte.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, k_g) -> Optional[Fallausgang]
```


## Konstanten

- `REFERENZ_DURCHSTANZEN = 'SIA 262:2025, 4.3.6.3.1, (58)'`
- `REFERENZ_K_R = 'SIA 262:2025, 4.3.6.3.2, (59)'`
- `REFERENZ_PSI = 'SIA 262:2025, 4.3.6.4.1, (60)'`
- `REFERENZ_K_E = 'SIA 262:2025, 4.3.6.2.4, (57)'`
- `REFERENZ_ABZUG = 'SIA 262:2025, 4.3.6.2.6'`
- `REFERENZ_SCHNITT_D = 'SIA 262:2025, 4.3.6.2.2'`

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.ebene]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.durchstanzen.nachweis]]
- [[opencivil.durchstanzen.pruefung]]
- [[opencivil.durchstanzen.schnitt]]
- [[opencivil.durchstanzen.stelle]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.schnitte]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]
- [[opencivil.querschnitt.platte]]

## Gebraucht von

- [[opencivil.fundament.nachweise]]

## Formeln aus diesem Modul

- [[Abstand bis zum Rand]] · `_psi_schreiben`
- [[Ausmitte der Stützenlast]] · `_k_e_schreiben`
- [[Beiwert k_e]] · `_k_e_schreiben`
- [[Beiwert k_r]] · `_k_r_schreiben`
- [[Durchmesser des flächengleichen Kreises]] · `_k_e_schreiben`
- [[Durchstanzwiderstand]] · `_widerstand_schreiben`
- [[Durchstanzwiderstand der Platte]] · `_widerstand_schreiben`
- [[Massgebende Querkraft beim Durchstanzen]] · `Durchstanzen._schreiben`
- [[Massgebende Rotation]] · `_psi_schreiben`
- [[Querkraft durch den Schnitt in der Platte]] · `DurchstanzenPlatte.ein_teil`
- [[Rotation des Fundaments]] · `_psi_schreiben`
