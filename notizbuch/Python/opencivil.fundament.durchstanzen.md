---
erzeugt: 0e1ebb2aa1d2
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

#### Durchstanzen.vorweg

```python
def vorweg(self, e, p, b) -> Any
```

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

### _k_e_schreiben

```python
def _k_e_schreiben(p: Protokoll, w: Zwischenwerte, k, V_d: Wert, A: Wert, q: Durchstanzpunkt) -> Wert
```

k_e aus der Ausmitte der Stützenlast (57).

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

#### DurchstanzenPlatte.vorweg

```python
def vorweg(self, e, p, b) -> Wert
```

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
- [[Beiwert k_r]] · `Durchstanzen._schreiben`
- [[Beiwert k_r]] · `DurchstanzenPlatte.ein_teil`
- [[Durchmesser des flächengleichen Kreises]] · `_k_e_schreiben`
- [[Durchstanzwiderstand]] · `Durchstanzen._schreiben`
- [[Durchstanzwiderstand der Platte]] · `DurchstanzenPlatte.ein_teil`
- [[Massgebende Querkraft beim Durchstanzen]] · `Durchstanzen._schreiben`
- [[Massgebende Rotation]] · `_psi_schreiben`
- [[Querkraft durch den Schnitt in der Platte]] · `DurchstanzenPlatte.ein_teil`
- [[Rotation des Fundaments]] · `_psi_schreiben`
