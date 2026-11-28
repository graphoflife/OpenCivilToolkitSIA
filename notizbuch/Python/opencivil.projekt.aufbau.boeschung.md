---
erzeugt: b4ac49aee729
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/boeschung.py
> eine Böschung wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/boeschung.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.boeschung#BoeschungEintrag|BoeschungEintrag]] die
Böschung des Modells ([[opencivil.projekt.aufbau.boeschung#boeschung_von|boeschung_von]]), das Bauteil im Rechenwerk und
sein Nachweis des Geländebruchs, je Gleitkreis von Hand und je Suchraster
([[opencivil.projekt.aufbau.boeschung#bauen|bauen]]).
Was ihrer Zeichnung fehlt – ein Knoten, auf den eine Linie zeigt, eine
Kennung, die zwei Teile tragen –, steht in ihren Meldungen, und der Rest
des Projekts rechnet.

## Inhalt

### boeschung_von

```python
def boeschung_von(eintrag: BoeschungEintrag) -> Tuple[Boeschung, List[Meldung]]
```

Die Böschung der Beschreibung: Orte in m, der Boden je Schicht. Eine
Linie oder ein Kreis, die auf einen Knoten zeigen, den es nicht gibt,
fehlen in der Böschung; die Meldung sagt es.

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: BoeschungEintrag, aufbau: Aufbau) -> Bauteil
```

Eine Böschung, angemeldet im Rechenwerk, und ihr Geländebruch je
Gleitkreis von Hand und je Suchraster – ohne beides kein Nachweis, und
die Zusammenfassung sagt es. Das Wasser nur mit Grundwasserspiegel.


## Konstanten

- `OHNE_KREIS = 'noch kein Gleitkreis und kein Suchraster – einen Kreis mit dem Werkz…` – Warum die Böschung noch keinen Nachweis führt, solange weder Gleitkreis noch Suchraster gezeichnet ist.
- `NUR_AUSSCHLUESSE = 'jeder Gleitkreis schliesst aus, und es gibt kein Suchraster – einen …` – Ebenso, wenn jeder Gleitkreis ausschliesst.

## Braucht

- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.verfahren]]
- [[opencivil.boeschung.werk]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.faelle]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.lesen]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
