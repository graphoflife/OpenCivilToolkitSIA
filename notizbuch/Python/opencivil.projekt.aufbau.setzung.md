---
erzeugt: 70e6b08f6cdb
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/setzung.py
> eine Setzungsberechnung wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/setzung.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.setzung#SetzungEintrag|SetzungEintrag]] das Fundament
und sein Nachweis, die Setzung ([[opencivil.projekt.aufbau.setzung#bauen|bauen]]).

## Inhalt

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: SetzungEintrag, aufbau: Aufbau) -> Bauteil
```

Ein Fundament und seine Setzung, sobald es eine Schicht gibt. Ohne sie
steht das Fundament allein da, wie ein Grundbruch ohne Kombination.
Jede Zahl in der Einheit ihres Feldes
([[opencivil.projekt.felder#als_groesse|als_groesse]]); je Schicht ihr Boden,
ein Material – fehlt er einer, steht das am Ort der Schicht.


## Konstanten

- `FELDER = ('setzung',)` – Das Feld ihres Nachweises ([[opencivil.projekt.aufbau#Bauteilart|felder]]).

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.setzung]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.fundament]]
