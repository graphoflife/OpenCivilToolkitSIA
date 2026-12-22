---
erzeugt: acb35f650872
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/aus_schnee_wind.py
> die Lasten eines Bauteils aus Schnee, Wind und Nutzung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/aus_schnee_wind.py)

## VERANTWORTUNG

Was eine Last aus einem Gebäude der App «Schnee und Wind» nimmt
([[opencivil.projekt.aus_schnee_wind#AusSchneeWindEintrag|AusSchneeWindEintrag]]), wird
hier zu einer Flächenlast ([[opencivil.projekt.aufbau.aus_schnee_wind#Gebaeudelasten.nehmen|Gebaeudelasten.nehmen]]). Die Gebäude sind
vor den Balkensystemen und Decken gebaut (:data:`~opencivil.projekt.aufbau.
BAUTEILE`), und ihre Befunde stehen fest, bevor das Rechenwerk läuft
([[opencivil.einwirkungen.werk#Lastgebaeude.vorab|vorab]]).


## OHNE LAST

Ist noch kein Gebäude gewählt, gibt es das gewählte nicht mehr, rechnet es
nicht oder hat es die gewählte Last nicht, sagt es eine graue Meldung an der
Last, und das Bauteil rechnet nicht: ohne die Last wären seine Ergebnisse zu
klein.

## Inhalt

### Vektorpunkt

```python
class Vektorpunkt(NamedTuple)
```

Ein Punkt im System, wie die Achsen eines Stabs ihn nehmen – in der Ebene mit y = 0.

- `x: float = 0.0`
- `y: float = 0.0`
- `z: float = 0.0`

### Gebaeudelasten

```python
class Gebaeudelasten
```

Löst die Lasten eines Bauteils auf und merkt sich, was es nahm und was fehlt.

#### Gebaeudelasten.von

```python
@classmethod
def von(cls, aufbau: Aufbau) -> 'Gebaeudelasten'
```

Aus den Gebäuden, die `aufbau` schon gebaut hat.

#### Gebaeudelasten.am_stab

```python
def am_stab(self, system: Any, linie: Any, last: Any) -> Optional[GenommeneLast]
```

Die Last `last` auf der Linie `linie` eines Balkensystems: Schnee
und Nutzlast lotrecht je m Grundriss, Wind quer zum Stab
([[opencivil.einwirkungen.lastwahl#gegen_die_flaeche|gegen_die_flaeche]]).

#### Gebaeudelasten.nehmen

```python
def nehmen(self, aus: AusSchneeWindEintrag, kennung: str, lastfall: str, **stab: Any) -> Optional[GenommeneLast]
```

Die Last `kennung` – `None`, wo es sie nicht gibt; dann steht in
[[opencivil.projekt.aufbau.aus_schnee_wind#Gebaeudelasten|meldungen]], warum. `stab`: Einflussbreite, Vorzeichen und
Richtung einer Linienlast.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.einwirkungen.werk]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aus_schnee_wind]]
- [[opencivil.projekt.meldung]]
- [[opencivil.stabwerk.art]]
- [[opencivil.stabwerk.raum]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.balkensystem3d]]
- [[opencivil.projekt.aufbau.decke]]
