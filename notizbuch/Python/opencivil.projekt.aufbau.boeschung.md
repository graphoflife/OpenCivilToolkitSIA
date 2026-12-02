---
erzeugt: 6054aa36fa47
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/boeschung.py
> eine Böschung wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/boeschung.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.boeschung#BoeschungEintrag|BoeschungEintrag]] die
Böschung des Modells ([[opencivil.projekt.aufbau.boeschung#boeschung_von|boeschung_von]]) – eine Last von x zu x,
links nach rechts, eine Wand vom oberen Knoten, ihrem Kopf, zum unteren –,
das Bauteil im Rechenwerk, mit Erdbeben samt dem, was dafür gewählt ist, und
sein Nachweis des Geländebruchs, je Gleitkreis und Gleitpolygon von Hand,
je Suchraster und je Polygonsuche eines Rasters ([[opencivil.projekt.aufbau.boeschung#bauen|bauen]]).
Was ihrer Zeichnung fehlt – ein Knoten, auf den eine Linie zeigt, eine
Kennung, die zwei Teile tragen –, steht in ihren Meldungen, und der Rest
des Projekts rechnet.

## Inhalt

### boeschung_von

```python
def boeschung_von(eintrag: BoeschungEintrag) -> Tuple[Boeschung, List[Meldung]]
```

Die Böschung der Beschreibung: Orte in m, der Boden je Schicht. Eine
Linie, ein Kreis oder ein Polygon, die auf einen Knoten zeigen, den es
nicht gibt, fehlen in der Böschung; die Meldung sagt es.

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: BoeschungEintrag, aufbau: Aufbau) -> Bauteil
```

Eine Böschung, angemeldet im Rechenwerk, und ihr Geländebruch je
Gleitkreis und Gleitpolygon von Hand, je Suchraster und gleich dahinter
je seine Polygonsuche – ohne all das kein Nachweis, und die
Zusammenfassung sagt es. Das Wasser nur mit Grundwasserspiegel, was
für das Erdbeben gewählt ist, nur mit Erdbeben.


## Konstanten

- `OHNE_KREIS = 'noch kein Gleitkreis, kein Gleitpolygon und kein Suchraster – einen …` – Warum die Böschung noch keinen Nachweis führt, solange weder Gleitfläche noch Suchraster gezeichnet ist.
- `NUR_AUSSCHLUESSE = 'jeder Gleitkreis schliesst aus, und es gibt weder Gleitpolygon noch …` – Ebenso, wenn jeder Gleitkreis ausschliesst.

## Braucht

- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.werk]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.faelle]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.lesen]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
