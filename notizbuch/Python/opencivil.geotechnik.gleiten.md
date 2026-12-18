---
erzeugt: 8f538752bd9b
art: modul
tags: [modul]
---
> [!abstract] opencivil/geotechnik/gleiten.py
> das Gleiten eines Flachfundaments in seiner Sohle.
> Paket [[opencivil.geotechnik]] · [Quelltext](../../opencivil/geotechnik/gleiten.py)

## VERANTWORTUNG

Der Nachweis [[opencivil.geotechnik.gleiten#Gleiten|Gleiten]]: je Einwirkungskombination der
Gleitwiderstand in der Sohle nach SIA 267:2013, 8.5.2.2 – drainiert
T_Rd = N_Ed · tan delta_d / gamma_R, Gl. (31), mit
delta_k = min(k_delta · phi_k; 35°) nach 8.4.1.1 und
tan delta_d = tan delta_k / gamma_phi; undrainiert T_Rd = A' · s_u,d / gamma_R,
Gl. (32), mit der Fläche A', auf der die Last mittig steht: b · L, am
Streifen b je Meter, ausmittig b' · L'
([[opencivil.geotechnik.fundament#Fundamentnachweis.wirksame_sohle|wirksame_sohle]]).
Das Fundament und seine Bemessungswerte stehen in
[[opencivil.geotechnik.fundament|fundament]]. Mit phi'_k auch beim örtlichen
Abscheren: es betrifft den Grundbruch, nicht die Fuge.


## EINHEITEN

Alles in SI-Basis; die Winkel als Groessen in Grad.

## Inhalt

### Gleiten

```python
class Gleiten(Fundamentnachweis)
```

Der Gleitwiderstand in der Sohle je Kombination nach SIA 267:2013,
8.5.2.2 – drainiert aus der Reibung, undrainiert aus der Scherfestigkeit
–, ohne Erdwiderstand, wie im Buch für eine geneigte Sohle.

- `THEMA = T('Gleiten')`
- `ART = 'GL'`
- `FELD = 'gleiten'`
- `BODEN = {Verhalten.DRAINIERT: ('phi_k', 'gamma_phi', 'delta_faktor', 'c_eff')…`
- `MASSE = ('b', 'L', 'gamma_R')`

#### Gleiten.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

#### Gleiten._sohlreibung

```python
def _sohlreibung(self, e: Eingaben, p: Protokoll) -> Wert
```

delta_k nach SIA 267:2013, 8.4.1.1, und daraus der Bemessungswert delta_d.

#### Gleiten._undrainiert

```python
def _undrainiert(self, e: Eingaben, p: Protokoll, zw: Zwischenwerte, sohle: Sohle) -> Wert
```

Die Scherfestigkeit auf der Fläche A', durch γ_R geteilt, wie (32) es schreibt.

#### Gleiten._drainiert

```python
def _drainiert(self, e: Eingaben, p: Protokoll, zw: Zwischenwerte, N: Wert, delta: Wert) -> Wert
```

Die Reibung unter N, durch γ_R geteilt, wie (31) es schreibt.


## Konstanten

- `SOHLREIBUNG_GRENZE = 35.0` – Wie gross der Sohlreibungswinkel delta_k höchstens ist, in Grad – SIA 267:2013, 8.4.1.1.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.verhalten]]

## Gebraucht von

- [[opencivil.projekt.aufbau.grundbruch]]

## Formeln aus diesem Modul

- [[Bemessungswert des Sohlreibungswinkels]] · `Gleiten._sohlreibung`
- [[Reibungswinkel der Sohlfuge]] · `Gleiten._sohlreibung`
