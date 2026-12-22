---
erzeugt: 28206e68cc5e
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/stuetzmauer.py
> eine Stützmauer wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/stuetzmauer.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.stuetzmauer#StuetzmauerEintrag|StuetzmauerEintrag]] die
Mauer des Kerns ([[opencivil.stuetzmauer]]) mit Kippen, Kern und je
nach Bauart den Nachweisen im Stahlbeton oder im unbewehrten Beton
([[opencivil.projekt.aufbau.stuetzmauer#bauen|bauen]]) und die Einträge, die sie bindet: ein Grundbruch mit Gleiten
und eine Setzung, gebaut mit dem Code ihrer Apps, wie beim Fundament
([[opencivil.projekt.aufbau.bindung|bindung]]).


## DER BAUGRUND

Die Schichten zählen ab der Oberkante der Mauer. Grundbruch und Setzung
sehen sie ab dem Gelände vorn, die Sohle t darunter: dort ist die seitliche
Auflast kleiner und die Spannung vor dem Aushub auch – beides die sichere
Seite. Der Boden unter der Sohle trägt. Mit Grundwasser gilt sein Spiegel
vorn; ohne steht er auf der Höhe der Sohle, die Drainage hält ihn dort.


## DIE KRÄFTE AN DER SOHLE

Der Grundbruch bekommt zwei Kombinationen, das Gewicht ungünstig und
günstig ([[opencivil.stuetzmauer.kraefte#Konstanten|TRAGSICHERHEIT]]); sie
beantworten eine Frage, massgebend ist die ungünstigere. Die Setzung nimmt
den Gebrauch mit allen Lasten.

## Inhalt

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: StuetzmauerEintrag, aufbau: Aufbau) -> Bauteil
```

Die Mauer des Kerns und ihre Nachweise, dahinter die Einträge, die sie
bindet. Was sie anhält – ein Boden ohne seine Festigkeit, ein Gelände
steiler als er –, sagt der Kern, grau, wo etwas fehlt, sonst rot.

### ab_dem_gelaende_vorn

```python
def ab_dem_gelaende_vorn(schichten: Sequence[Tuple[ErddruckschichtEintrag, Baustoff]], tiefe: float) -> List[Tuple[ErddruckschichtEintrag, Baustoff]]
```

Die Schichten ohne ihre obersten `tiefe` m: was unter dem Gelände vorn liegt.

### _spiegel

```python
def _spiegel(eintrag: StuetzmauerEintrag) -> float
```

Der Grundwasserspiegel für Grundbruch und Setzung, unter dem Gelände vorn – siehe Dateikopf.

### _gebundene_bauen

```python
def _gebundene_bauen(art: 'Bauteilart', eintrag: StuetzmauerEintrag, teil: Bauteil, befund: Befund, grund: Baugrund, aufbau: Aufbau) -> None
```

Der Grundbruch und die Setzung, je unter der Kennung, die die Mauer vergeben hat.

### _grundbruch

```python
def _grundbruch(eintrag: StuetzmauerEintrag, befund: Befund, grund: Baugrund) -> GrundbruchEintrag
```

Der Grundbruch eines Streifens so breit wie die Sohle – siehe Dateikopf.


## Konstanten

- `IM_BETON = {Bauart.WINKEL: stahlbeton, Bauart.GEWICHT: unbewehrt}` – Wo die Nachweise in der Mauer selbst stehen, je Bauart.
- `FELDER = tuple((f'stuetzmauer_{k.FELD}' for modul in (sohle, *IM_BETON.values(…` – Die Felder ihrer Nachweise, in der Folge der Herleitung.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.erddruck.werk]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.pressung]]
- [[opencivil.geotechnik.fundamentform]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.material.basis]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.bindung]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.setzung]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.stuetzmauer.baugrund]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.beton]]
- [[opencivil.stuetzmauer.geometrie]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.kraefte]]
- [[opencivil.stuetzmauer.unbewehrt]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
