---
erzeugt: 6beefe19281f
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/ueberdeckung.py
> die kleinste Überdeckung c_nom des Betonstahls.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/ueberdeckung.py)

## VERANTWORTUNG

Was die Bewehrungsüberdeckung c_nom eines Betonstahls mindestens ist: je
Expositionsklasse nach Tabelle 18 (SIA 262:2025, 5.2.2.4), und wo der Beton
gegen den Boden kommt, nach 5.2.2.5 – direkt auf den Boden 90 mm, auf
vorbereiteten Untergrund 50 mm, auf eine genügend ebene Sauberkeitsschicht
die Zahl der Tabelle.


## EINHEITEN

SI-Basis: m.

## Inhalt

### Expositionsklasse

```python
class Expositionsklasse(Wahl)
```

Die Expositionsklasse nach Tabelle 1, so weit sie Tabelle 18 unterscheidet.

- `XC1 = 'XC1'`
- `XC2 = 'XC2'`
- `XC3 = 'XC3'`
- `XC4 = 'XC4'`
- `XD1 = 'XD1'`
- `XD2A = 'XD2a'`
- `XD2B = 'XD2b'`
- `XD3 = 'XD3'`

### Untergrund

```python
class Untergrund(Wahl)
```

Worauf der Beton einer Fundation kommt (5.2.2.5).

- `SAUBERKEITSSCHICHT = ('sauberkeitsschicht', beschriftung(T('Sauberkeitsschicht')), T('Auf …`
- `VORBEREITET = ('vorbereitet', beschriftung(T('vorbereiteter Untergrund')), T('Auf v…`
- `BODEN = ('boden', beschriftung(T('direkt auf den Boden')), T('Direkt gegen da…`

### kleinste_ueberdeckung

```python
def kleinste_ueberdeckung(untergrund: Untergrund, klasse: Expositionsklasse) -> float
```

c_nom, das die Norm mindestens verlangt, auf der Seite gegen den Boden
– in m. Gegen den Boden und auf vorbereitetem Untergrund ist es ein
Mindestwert; verlangt die Tabelle 18 für die Expositionsklasse mehr,
gilt das Grössere (nach Vorgabe, nicht nachgeschlagen).

### referenz

```python
def referenz(untergrund: Untergrund) -> str
```

Wo die Zahl steht: 5.2.2.5, dazu die Tabelle.


## Konstanten

- `REFERENZ_TABELLE = 'SIA 262:2025, 5.2.2.4, Tabelle 18'`
- `REFERENZ_BODEN = 'SIA 262:2025, 5.2.2.5'`
- `AUF_DEN_BODEN = 0.09` – c_nom direkt auf den Boden und auf vorbereiteten Untergrund (5.2.2.5), in m.
- `AUF_VORBEREITETEN_UNTERGRUND = 0.05`
- `TABELLE_18 = {Expositionsklasse.XC1: 0.02, Expositionsklasse.XC2: 0.035, Expositio…` – Tabelle 18, Betonstahl: c_nom in m je Expositionsklasse.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]

## Gebraucht von

- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.projekt.fundament]]
- [[opencivil.web.katalogdaten]]
