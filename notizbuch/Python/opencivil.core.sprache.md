---
erzeugt: 170b9882eaf4
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/sprache.py
> wie das Werkzeug Woerter in einen Satz setzt.
> Paket [[opencivil.core]] · [Quelltext](../../opencivil/core/sprache.py)

## VERANTWORTUNG

«A, B und C», «Beton, Baustahl oder Holz»: die eine Stelle, an der eine
Aufzaehlung zum Satzteil wird. Bis 2026-11-27 stand dieselbe Zeile an fuenf
Stellen, zweimal als eigene Hilfe. Dazu ein Satzteil am Satzanfang.

## Inhalt

### aufgezaehlt

```python
def aufgezaehlt(teile: Sequence[str], wort: str='und') -> str
```

«A», «A und B», «A, B und C» – mit `wort` «oder»: «A, B oder C».

### satzanfang

```python
def satzanfang(text: str) -> str
```

Der Satzteil mit grossem Anfang: «an der Stufe von …» – «An der Stufe
von …». Ein Formelzeichen am Anfang bleibt, wie es ist ([[opencivil.core.sprache#ist_zeichen|ist_zeichen]]):
aus η_a wuerde sonst Η_a, aus h ein H – ein anderes Zeichen. Bis
2026-12-11 wurde jedes gross, und am Feld stand «Η_a = 0.8 liegt über 0.7».

### ist_zeichen

```python
def ist_zeichen(wort: str) -> bool
```

Ob `wort` ein Formelzeichen ist, kein Wort: ein einzelner Buchstabe
(h, b), eines mit Index (f_ck, α_min) oder eines mit einem griechischen
Buchstaben (γ, Δt).


## Gebraucht von

- [[opencivil.durchstanzen.kennzahl]]
- [[opencivil.durchstanzen.mit_bewehrung]]
- [[opencivil.durchstanzen.nachweis]]
- [[opencivil.material.arten]]
- [[opencivil.mauerwerk.herleitung]]
- [[opencivil.mauerwerk.pruefen]]
- [[opencivil.mauerwerk.querlast]]
- [[opencivil.mcp.server]]
- [[opencivil.nachweis.qa_verbund_werte]]
- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.freigaben]]
- [[opencivil.projekt.aufbau.aus_system]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.frueher]]
- [[opencivil.querschnitt.bauweise]]
- [[opencivil.stabwerk.stellen]]
- [[opencivil.verbund.blechdecke]]
- [[opencivil.web.anfrage]]
- [[opencivil.web.dienst]]
- [[opencivil.web.zeichendaten]]
