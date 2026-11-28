---
erzeugt: 6a6ae8b92d2b
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/boeschung.py
> eine Böschung wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/boeschung.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.boeschung#BoeschungEintrag|BoeschungEintrag]] die
Böschung des Modells ([[opencivil.projekt.aufbau.boeschung#boeschung_von|boeschung_von]]) und das Bauteil im Rechenwerk
([[opencivil.projekt.aufbau.boeschung#bauen|bauen]]). Was ihrer Zeichnung fehlt – ein Knoten, auf den eine
Linie zeigt, eine Kennung, die zwei Teile tragen –, steht in ihren
Meldungen, und der Rest des Projekts rechnet.

## Inhalt

### boeschung_von

```python
def boeschung_von(eintrag: BoeschungEintrag) -> Tuple[Boeschung, List[Meldung]]
```

Die Böschung der Beschreibung: Orte in m, der Boden je Schicht. Eine
Linie, die auf einen Knoten zeigt, den es nicht gibt, fehlt in der
Böschung; die Meldung sagt es.

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: BoeschungEintrag, aufbau: Aufbau) -> Bauteil
```

Eine Böschung: ihre Zeichnung, angemeldet im Rechenwerk – noch ohne Nachweis.


## Konstanten

- `OHNE_NACHWEIS = 'die Gleitkreise rechnet das Werkzeug noch nicht'` – Warum die Böschung noch keinen Nachweis führt – bis die Gleitkreise kommen (Plan vom 2026-11-27, Schritt 15 b).

## Braucht

- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.werk]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.faelle]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.lesen]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
