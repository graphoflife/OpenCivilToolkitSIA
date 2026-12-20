---
erzeugt: 4bd1b9ab2aba
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/verankerung.py
> die Verankerungslänge eines Betonstahls (SIA 262:2025, 5.2.5).
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/verankerung.py)

## VERANTWORTUNG

Wie lang ein Stab sein muss, damit er seine Kraft an den Beton abgibt:
die rechnerische Überdeckung c_d (5.2.5.3, (105)), die Verankerungslänge
der Näherungsstufe 2 (5.2.5.6, (108)) – die Richtwerte der Tabelle 19 sind
in der Fassung 2025 gestrichen – und die Minderung um 15·Ø mit Endhaken
oder unter Querdruck (5.2.5.8), nie unter 10·Ø. Dazu die Wahl, wie ein
Stab endet ([[opencivil.nachweis.verankerung#Endausbildung|Endausbildung]]).

Was ein Stab an Länge hat, sagt der Nachweis, der ihn verankert; hier
steht nur, was er braucht.


## EINHEITEN

SI-Basis: m, Pa. Gleichung (108) ist empirisch: Ø und c_d gehen in mm
ein, σ_sd und f_ck in N/mm².

## Inhalt

### Endausbildung

```python
class Endausbildung(Wahl)
```

Wie die Stäbe am Rand enden.

- `GERADE = ('gerade', beschriftung(T('gerade')), T('Der Stab endet gerade: er br…`
- `HAKEN = ('haken', beschriftung(T('mit Endhaken')), T('Ein Endhaken von mindes…`
- `AUFGEBOGEN = ('aufgebogen', beschriftung(T('aufgebogen')), T('Der Stab ist am Rand…`

### rechnerische_ueberdeckung

```python
def rechnerische_ueberdeckung(*, c_s: float, c_x: float, c_y: float, durchmesser: float) -> float
```

`c_d = min(0.5·c_s; c_x; c_y; 3.75·Ø)` (105) – c_s der lichte Abstand der Stäbe.

### verankerungslaenge

```python
def verankerungslaenge(*, durchmesser: float, sigma_sd: float, f_ck: float, c_d: float, k_cp: float=K_CP_GUT) -> float
```

`l_bd` nach (108), mindestens 10·Ø – in m. `sigma_sd` und `f_ck`
in Pa, `durchmesser` und `c_d` in m; die Gleichung rechnet in mm und
N/mm².

### gemindert

```python
def gemindert(l_bd: float, durchmesser: float) -> float
```

Mit Endhaken oder unter Querdruck: `max(l_bd − 15·Ø; 10·Ø)` (5.2.5.8).

### schreiben

```python
def schreiben(p: Protokoll, w: Zwischenwerte, *, durchmesser: Wert, sigma_sd: Wert, f_ck: Wert, c_s: Wert, c_x: Wert, c_y: Wert, haken: bool, k_cp: float=K_CP_GUT) -> Wert
```

c_d (105), l_bd (108) und mit `haken` die Minderung (5.2.5.8), je mit
ihrer Zeile. Zurück kommt die nötige Länge.


## Konstanten

- `REFERENZ_C_D = 'SIA 262:2025, 5.2.5.3, (105)'`
- `REFERENZ = 'SIA 262:2025, 5.2.5.6, (108)'`
- `REFERENZ_HAKEN = 'SIA 262:2025, 5.2.5.8'`
- `BEZUG_SPANNUNG = 435000000.0` – Die Spannung, auf die sich (108) bezieht, in Pa.
- `MINDESTENS = 10.0` – So viele Durchmesser braucht ein Stab mindestens (108; 5.2.5.8).
- `HAKEN = 15.0` – Um so viele Durchmesser darf die Länge mit Endhaken oder unter Querdruck kürzer sein (5.2.5.8).
- `DECKEL = 3.75` – c_d ist höchstens so viele Durchmesser (105).
- `K_CP_GUT = 1.0` – k_cp bei guten Verbundbedingungen (5.2.5.6): Stäbe nahe der unteren Begrenzung (5.2.5.3).

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.projekt.fundament]]
- [[opencivil.web.katalogdaten]]

## Formeln aus diesem Modul

- [[Rechnerische Überdeckung für die Verankerung]] · `schreiben`
- [[Verankerungslänge mit Endhaken]] · `schreiben`
- [[Verankerungslänge nach Näherungsstufe 2]] · `schreiben`
