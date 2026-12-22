---
erzeugt: 1763f5327747
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/ueberdeckung.py
> welche Überdeckung c_nom die Norm für einen Betonstahl verlangt.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/ueberdeckung.py)

## VERANTWORTUNG

Die Überdeckung ist eine Eingabe, kein Nachweis (Benutzer, 2026-12-21):
die Hilfe an ihrem Feld sagt, welche die Norm wann verlangt
([[opencivil.nachweis.ueberdeckung#Konstanten|HILFE]]). Je nach Umgebung des Betons nach Tabelle 18 (SIA
262:2025, 5.2.2.4), wo er gegen den Boden kommt nach 5.2.2.5 – direkt
auf den Boden 90 mm, auf vorbereiteten Untergrund 50 mm, auf eine genügend
ebene Sauberkeitsschicht die Zahl der Tabelle –, immer mehr als Grösstkorn
und Durchmesser der Stäbe (5.2.2.2); von allem gilt die grösste (5.2.2.1).
Ein Fundament im Boden ist meist XC2 (Tabelle 1, 2.5.2.1). Die Zahlen am
Seitenbild geprüft (2026-12-21).

Bis 2026-12-21 war die Überdeckung am Fundament ein Nachweis, mit dem
Untergrund und der Expositionsklasse als Wahl.

## Inhalt

### _tabelle

```python
def _tabelle() -> str
```

Tabelle 18 in einer Zeile: gleiche Zahlen zusammen, «XC2, XC3: 35 mm».


## Konstanten

- `REFERENZ_IMMER = 'SIA 262:2025, 5.2.2.1; 5.2.2.2'`
- `REFERENZ_TABELLE = 'SIA 262:2025, 5.2.2.4, Tabelle 18'`
- `REFERENZ_BODEN = 'SIA 262:2025, 5.2.2.5'`
- `REFERENZ_KLASSEN = 'SIA 262:2025, 2.5.2.1, Tabelle 1'`
- `AUF_DEN_BODEN = 90` – c_nom direkt auf den Boden und auf vorbereiteten Untergrund (5.2.2.5), in mm.
- `AUF_VORBEREITETEN_UNTERGRUND = 50`
- `TABELLE_18 = {'XC1': 20, 'XC2': 35, 'XC3': 35, 'XC4': 40, 'XD1': 40, 'XD2a': 40, '…` – Tabelle 18, Betonstahl: c_nom in mm je Expositionsklasse.
- `HILFE = ((T('Gegen den Boden'), T('direkt auf den Boden betoniert mindestens …` – Die Hilfe an den Feldern der Überdeckung: je Zeile ein Stichwort und was gilt.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]

## Gebraucht von

- [[opencivil.fundament.bauteil]]
- [[opencivil.stuetzmauer.bauteil]]
