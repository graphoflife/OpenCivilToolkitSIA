---
erzeugt: fcdf3df1e633
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/grundbruch.py
> ein Fundament wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/grundbruch.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.grundbruch#GrundbruchEintrag|GrundbruchEintrag]] das
Fundament und seine Nachweise, Grundbruch, Gleiten und Kippen ([[opencivil.projekt.aufbau.grundbruch#bauen|bauen]])
– in zwei Schritten, damit der Grundbruch, den ein Fundament der App bindet,
dieselben gehen kann, ohne das Kippen ([[opencivil.projekt.aufbau.fundament|fundament]]).

## Inhalt

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: GrundbruchEintrag, aufbau: Aufbau) -> Bauteil
```

Ein Fundament und seine drei Nachweise – Grundbruch, Gleiten und
Kippen –, sobald eine Kombination eingeschaltet ist. Ohne sie steht das
Fundament allein da, wie eine Platte ohne Einwirkung.

### fundament_bauen

```python
def fundament_bauen(art: 'Bauteilart', eintrag: GrundbruchEintrag, aufbau: Aufbau, **dazu: Any) -> Tuple[Bauteil, List[Kombination]]
```

Das Fundament als Bauteil, im Werk angemeldet, und seine eingeschalteten
Kombinationen – ohne Nachweise: die meldet [[opencivil.projekt.aufbau.grundbruch#nachweise_eintragen|nachweise_eintragen]]
an, beim Grundbruch, den ein Fundament der App bindet, ohne das Kippen
([[opencivil.projekt.aufbau.fundament|fundament]]). `dazu` geht an das
[[opencivil.geotechnik.fundament#Fundament|Fundament]]. M_L nur am
Rechteck: der Streifen hat keine Länge.

Jede Zahl in der Einheit ihres Feldes ([[opencivil.projekt.felder#als_groesse|als_groesse]])
– bis 2026-10-18 stand sie hier ein zweites Mal –, die Lasten am
Streifen je Meter ([[opencivil.projekt.grundbruch#GrundbruchEintrag.last|last]]).
Der Boden muss mit seinem Verhalten tragen
([[opencivil.projekt.aufbau.kern#tragender_boden|tragender_boden]]);
das Wasser nur, wo es wirkt: drainiert, nicht undrainiert (am Feld
`wasser`) – und dort muss der Boden gesaettigt schwerer sein als es.

### nachweise_eintragen

```python
def nachweise_eintragen(teil: Bauteil, kombinationen: Sequence[Kombination], aufbau: Aufbau, felder: Sequence[str]) -> None
```

Die Nachweise in `felder`, je mit allen `kombinationen`.


## Konstanten

- `FELDER = ('grundbruch', 'gleiten', 'kippen')` – Die Felder ihrer Nachweise, in der Folge der Herleitung ([[opencivil.projekt.aufbau#Bauteilart|felder]]).
- `_NACHWEISE = {'grundbruch': Grundbruch, 'gleiten': Gleiten, 'kippen': Kippen}` – Je Feld sein Nachweis.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.gleiten]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.geotechnik.kippen]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.meldung]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.fundament]]
