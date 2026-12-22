---
erzeugt: 9c208af56a10
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aus_schnee_wind.py
> eine Last, die aus der App «Schnee und Wind» oder aus der Nutzung kommt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/aus_schnee_wind.py)

## VERANTWORTUNG

Woher eine Last ihren Wert hat ([[opencivil.projekt.aus_schnee_wind#AusSchneeWindEintrag|AusSchneeWindEintrag]]): von Hand –
dann gilt der Wert, der an ihr steht – oder aus einem Gebäude der App
«Schnee und Wind», mit der Wahl, welche seiner Lasten es ist, oder aus der
Nutzung der Fläche ([[opencivil.einwirkungen.nutzlast]]). An einem Stab
kommt die Einflussbreite dazu ([[opencivil.projekt.aus_schnee_wind#StabAusSchneeWindEintrag|StabAusSchneeWindEintrag]]). Den Wert
rechnet der Aufbau, [[opencivil.projekt.aufbau.aus_schnee_wind]]; was sich
wählen lässt, sagt [[opencivil.einwirkungen.lastwahl]].


## NUR GLEICHMÄSSIGE

Das Dreieck am Höhensprung und der Überhang am Dachrand kommen nicht mit: man
gibt sie von Hand ein (Benutzer, 2026-12-22).

## Inhalt

### MitHerkunft

```python
class MitHerkunft
```

Eine Last, deren Wert nicht von Hand kommen muss – woher, sagt das Feld `aus`.

#### MitHerkunft.aus_schnee_wind

```python
@property
def aus_schnee_wind(self) -> bool
```

Ob ihr Wert aus Schnee, Wind oder Nutzung kommt; sonst gilt der, der an ihr steht.

### AusSchneeWindEintrag

```python
@dataclass
class AusSchneeWindEintrag(Beschreibung)
```

Woher eine Flächenlast ihren Wert hat – auf einer Decke liegt nur, was auf das Dach wirkt.

- `quelle: Lastquelle = Lastquelle.HAND`
- `gebaeude: str = ''` – Die Kennung eines Gebäudes der App «Schnee und Wind» (`v1`).
- `lastbild: Lastbild = Lastbild.GLEICH`
- `seite: Seite = Seite.LINKS` – Mit `lastbild` nur beim Schnee.
- `phi: Windrichtung = Windrichtung.W0`
- `flaeche: Windflaeche = einer_von(DACHFLAECHEN, Windflaeche.E)`
- `druck: Druckwahl = Druckwahl.GROESST` – Mit `phi` und `flaeche` nur beim Wind.
- `nutzung: Nutzung = Nutzung.A1` – Nur bei einer Nutzlast.

### StabAusSchneeWindEintrag

```python
@dataclass
class StabAusSchneeWindEintrag(AusSchneeWindEintrag)
```

Woher eine Linienlast ihren Wert hat: Flächenlast mal Einflussbreite.

- `flaeche: Windflaeche = Windflaeche.A`
- `breite: float = bereich(5.0, heisst=T('Einflussbreite'), einheit=M, ueber=0.0)`
- `umgekehrt: bool = False` – Ob der Wind von der anderen Seite auf den Stab trifft als im Bild der App ([[opencivil.einwirkungen.lastwahl#gegen_die_flaeche|gegen_die_flaeche]]).

### RaumstabAusSchneeWindEintrag

```python
@dataclass
class RaumstabAusSchneeWindEintrag(StabAusSchneeWindEintrag)
```

Im Raum dazu, in welcher Achse des Stabs der Wind wirkt.

- `quer: Querachse = Querachse.SELBST`

### gebaeude_der

```python
def gebaeude_der(lasten: Iterable[Any]) -> List[str]
```

Die Gebäude, aus denen `lasten` ihren Wert haben – jedes einmal.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.einwirkungen.nutzlast]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]

## Gebraucht von

- [[opencivil.projekt.aufbau.aus_schnee_wind]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.staebe]]
