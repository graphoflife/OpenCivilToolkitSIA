---
erzeugt: b37425ac6a77
art: modul
tags: [modul]
---
> [!abstract] opencivil/einwirkungen/herleitung.py
> wie ein Gebäude seine Schneelast aufschreibt.
> Paket [[opencivil.einwirkungen]] · [Quelltext](../../opencivil/einwirkungen/herleitung.py)

## VERANTWORTUNG

Die Herleitung zu [[opencivil.einwirkungen.schnee#rechne|rechne]], in dieser
Folge: was angenommen ist; Bezugshöhe und Schneelast auf dem Gelände; je
Dachseite der Dachformbeiwert und die Last; die Lastmodelle; das Dreieck am
Höhensprung; der Überhang am Dachrand; die Reduktionsbeiwerte ψ; zuletzt,
was die Rechnung nicht enthält.


## EINHEITEN

Wie im Kern: Längen und Höhen in m, Winkel in Grad, Lasten in kN/m².

## Inhalt

### zeichen

```python
def zeichen(stamm: str, befund: Schneebefund, i: int) -> str
```

Das Zeichen einer Grösse der Dachseite `i`: mit der Nummer nur, wo es zwei gibt.

### schreiben

```python
def schreiben(p: Protokoll, befund: Schneebefund, basis: str, lasten: Mapping[str, Wert], eingaben: Mapping[str, Wert]) -> None
```

Die ganze Herleitung. `lasten` sind die Kennzahlen nach Kurzname,
`eingaben` die Zahlen des Gebäudes, wie das Rechenwerk sie liefert.

### _gelaende

```python
def _gelaende(p: Protokoll, befund: Schneebefund, w: Zwischenwerte, lasten: Mapping[str, Wert], eingaben: Mapping[str, Wert]) -> None
```

h_0 aus Meereshöhe und Zuschlag, daraus s_k.

### _dach

```python
def _dach(p: Protokoll, befund: Schneebefund, w: Zwischenwerte, lasten: Mapping[str, Wert], eingaben: Mapping[str, Wert]) -> None
```

Je Seite μ_1 und q_k, danach die Lastmodelle.

### lastbilder

```python
def lastbilder(befund: Schneebefund) -> List[tuple]
```

Je Lastbild sein Name und die Last je Dachseite, in kN/m² (5.3.1).

### _sprung

```python
def _sprung(p: Protokoll, befund: Schneebefund, lasten: Mapping[str, Wert], eingaben: Mapping[str, Wert]) -> None
```

Das Dreieck neben dem höheren Bau.

### _ueberhang

```python
def _ueberhang(p: Protokoll, befund: Schneebefund, w: Zwischenwerte, lasten: Mapping[str, Wert]) -> None
```

Der Schnee, der über den Rand auskragender Dachteile hängt.

### _psi

```python
def _psi(p: Protokoll, befund: Schneebefund, w: Zwischenwerte, lasten: Mapping[str, Wert]) -> None
```

ψ_0 bis ψ_2, je aus der Bezugshöhe.


## Konstanten

- `ANNAHME_LAST = T('Die Schneelast wirkt lotrecht und gilt je m² Grundriss, nicht je m…`
- `ANNAHME_KARTE = T('Der Zuschlag zur Meereshöhe ist in der Karte abgelesen ({stelle});…`
- `PSI_NAMEN = (T('Reduktionsbeiwert, selten'), T('Reduktionsbeiwert, häufig'), T('R…` – Wie ψ_0, ψ_1 und ψ_2 heissen und wofür sie gelten, in dieser Folge.
- `PSI_WOFUER = (T('Für den Schnee als Begleiteinwirkung und den seltenen Wert'), T('…`

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.einwirkungen.schnee]]

## Gebraucht von

- [[opencivil.einwirkungen.werk]]
- [[opencivil.web.schneewinddaten]]

## Formeln aus diesem Modul

- [[Bezugshöhe der Schneelast]] · `_gelaende`
- [[Dachformbeiwert grosser flacher Dächer]] · `_dach`
- [[Dachformbeiwert nach der Neigung]] · `_dach`
- [[Länge des Dreiecks am Höhensprung]] · `_sprung`
- [[Reduktionsbeiwerte des Schnees]] · `_psi`
- [[Schneehöhe auf dem Dach]] · `_ueberhang`
- [[Schneelast am Höhensprung]] · `_sprung`
- [[Schneelast auf dem Dach]] · `_dach`
- [[Schneelast auf dem Gelände]] · `_gelaende`
- [[Schneeüberhang am Dachrand]] · `_ueberhang`
