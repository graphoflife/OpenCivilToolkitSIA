---
erzeugt: 27aaafaef435
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/schnee_wind.py
> ein Gebäude mit Schnee und Wind wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/schnee_wind.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.schnee_wind#SchneeWindEintrag|SchneeWindEintrag]] das
Gebäude im Rechenwerk mit seinen Lasten als Kennzahlen ([[opencivil.projekt.aufbau.schnee_wind#bauen|bauen]]). Ob
die Norm für seinen Ort gilt und seine Höhe zum Dach passt, prüft der Kern
([[opencivil.einwirkungen.werk#Lastgebaeude.vorab|vorab]]), mit den Zahlen
des Projekts schon beim Bauen; hält ihn etwas an, bleibt das Gebäude unfertig,
und der Rest rechnet weiter – wie beim Erddruck
([[opencivil.projekt.aufbau.erddruck]]).

## Inhalt

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: SchneeWindEintrag, aufbau: Aufbau) -> Bauteil
```

Ein Gebäude und seine Lasten, als Kennzahlen angemeldet – wenn es rechnet.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.einwirkungen.werk]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.schnee_wind]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
