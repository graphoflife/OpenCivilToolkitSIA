---
erzeugt: 4ddd9a95709f
art: modul
tags: [modul]
---
> [!abstract] opencivil/mauerwerk/uebersicht.py
> was die Zusammenfassung einer Wand über ihren Nachweisen zeigt.
> Paket [[opencivil.mauerwerk]] · [Quelltext](../../opencivil/mauerwerk/uebersicht.py)

## VERANTWORTUNG

Die Angaben zur Wand – ihr Mauerwerk, wie es gemauert ist, ihre Dicke
([[opencivil.mauerwerk.uebersicht#angaben|angaben]]) – und die Tabelle ihrer Werte: je Wert der des
Mauerwerks und der, mit dem die Wand rechnet, im Verband mit seinem Faktor
([[opencivil.mauerwerk.uebersicht#wertetabelle|wertetabelle]]). Unter den Nachweisen ihre Produkte, eine
Stückliste mit den Sätzen darunter ([[opencivil.mauerwerk.uebersicht#produkttabelle|produkttabelle]]). Alles aus dem
Befund der Wand ([[opencivil.mauerwerk.werk#Wandbefund|Wandbefund]]). Bis
2026-11-28 stellte die Oberfläche die Tabelle der Bemessungswerte selbst
zusammen; seit die Wand Nachweise führt, steht sie wie bei jedem Bauteil
über deren Tabelle, auch im Bericht.

## Inhalt

### angaben

```python
def angaben(befund: Wandbefund) -> GleichungBlock
```

Was über der Tabelle steht: Mauerwerk, wie gemauert – im Verband mit
seinem Faktor, den μ_d nicht trägt –, Stossfugen und Dicke.

### wertetabelle

```python
def wertetabelle(wand: Mauerwerkswand, befund: Wandbefund) -> TabellenBlock
```

Die Werte des Mauerwerks und der Wand, mit Beschreibung und Zeichen des
Mauerwerks – vollfugig f_yd aus dessen f_yd,v –, dieselben wie in der
Herleitung: rechnet die Wand im Gebrauch, auch die kennzeichnenden Moduln
und φ, im Verband die Moduln mal dem Faktor. Bis 2026-12-03 fehlten sie
hier.

### produkttabelle

```python
def produkttabelle(befund: Wandbefund) -> Tuple[Optional[TabellenBlock], List[Meldung]]
```

Die Produkte der Wand als Tabelle – Produkt, wo, Masse, Menge, Gewicht
und Quelle ([[opencivil.mauerwerk.produkte#stueckliste|stueckliste]]) – und
darunter, was zu ihnen zu sagen ist, zuletzt die Quellen ausgeschrieben.
Solange die Wand nicht gezeichnet ist, nichts.

### _kilogramm

```python
def _kilogramm(gewicht: Optional[float]) -> str
```

Das Gewicht einer Zeile: ab 10 kg ganz, darunter auf ein Zehntel – «–» ohne Angabe.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.mauerwerk.kennwerte]]
- [[opencivil.mauerwerk.modell]]
- [[opencivil.mauerwerk.produkte]]
- [[opencivil.mauerwerk.werk]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.bericht.zusammenfassung]]
