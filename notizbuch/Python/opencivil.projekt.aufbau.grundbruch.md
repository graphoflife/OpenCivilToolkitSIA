---
erzeugt: 48ea69df3593
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/grundbruch.py
> ein Fundament wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/grundbruch.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.grundbruch#GrundbruchEintrag|GrundbruchEintrag]] das
Fundament und seine beiden Nachweise, Grundbruch und Gleiten ([[opencivil.projekt.aufbau.grundbruch#bauen|bauen]]).

## Inhalt

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: GrundbruchEintrag, aufbau: Aufbau) -> Bauteil
```

Ein Fundament und seine beiden Nachweise – Grundbruch und Gleiten –,
sobald eine Kombination eingeschaltet ist. Ohne sie steht das Fundament
allein da, wie eine Platte ohne Einwirkung.

Jede Zahl in der Einheit ihres Feldes ([[opencivil.projekt.felder#als_groesse|als_groesse]])
– bis 2026-10-18 stand sie hier ein zweites Mal. Der Boden muss mit
seinem Verhalten tragen ([[opencivil.projekt.aufbau.kern#tragender_boden|tragender_boden]]);
das Wasser nur, wo es wirkt: drainiert, nicht undrainiert (am Feld
`wasser`) – und dort muss der Boden gesaettigt schwerer sein als es.


## Konstanten

- `FELDER = ('grundbruch', 'gleiten')` – Die Felder ihrer Nachweise, in der Folge der Herleitung ([[opencivil.projekt.aufbau#Bauteilart|felder]]).

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.gleiten]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.meldung]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
