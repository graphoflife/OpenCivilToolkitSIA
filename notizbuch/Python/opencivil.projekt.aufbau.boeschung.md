---
erzeugt: 74669d03f95b
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/boeschung.py
> eine Böschung wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/boeschung.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.boeschung#BoeschungEintrag|BoeschungEintrag]] die
Böschung des Modells ([[opencivil.projekt.aufbau.boeschung#boeschung_von|boeschung_von]]) – eine Last von x zu x,
links nach rechts, eine Wand vom oberen Knoten, ihrem Kopf, zum unteren –
oder, als unendlich lange Böschung, ihr Hang ([[opencivil.projekt.aufbau.boeschung#hang_von|hang_von]]) – je
Schicht und im Hang die Zahlen ihres Bodens, eines Materials
([[opencivil.projekt.aufbau.boeschung#boden_von|boden_von]]) –, das Bauteil im Rechenwerk, mit Erdbeben samt dem, was dafür gewählt ist, und
sein Nachweis des Geländebruchs, je Gleitkreis und Gleitpolygon von Hand,
je Suchraster und je Polygonsuche eines Rasters – der Hang hat einen
einzigen Fall ([[opencivil.projekt.aufbau.boeschung#bauen|bauen]]).
Was ihrer Zeichnung fehlt – ein Knoten, auf den eine Linie zeigt, eine
Kennung, die zwei Teile tragen –, steht in ihren Meldungen, und der Rest
des Projekts rechnet.

## Inhalt

### boden_von

```python
def boden_von(wahl: Bodenwahl, aufbau: Aufbau, wo: str) -> Boden
```

Der Boden einer Schicht oder eines Hangs: die Zahlen des gewählten
Materials, mit seinen Überschreibungen, und das Verhalten der Wahl. Fehlt
der Boden oder ist das Material keiner, hält das die Böschung an, mit
der Meldung am Ort `wo`.

### hang_von

```python
def hang_von(h: HangEintrag, aufbau: Aufbau, wo: str) -> Hang
```

Der Hang der Beschreibung: sein Grundwasserspiegel nur mit hangparallelem Wasser.

### boeschung_von

```python
def boeschung_von(eintrag: BoeschungEintrag, aufbau: Aufbau) -> Tuple[Boeschung, List[Meldung]]
```

Die Böschung der Beschreibung: Orte in m, der Boden je Schicht. Eine
Linie, ein Kreis oder ein Polygon, die auf einen Knoten zeigen, den es
nicht gibt, fehlen in der Böschung; die Meldung sagt es.

### faelle_von

```python
def faelle_von(boeschung: Union[Boeschung, Hang]) -> List[str]
```

Die Fälle des Geländebruchs: je Gleitkreis und Gleitpolygon von Hand, je
Suchraster und gleich dahinter je seine Polygonsuche – der Hang hat
einen einzigen.

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: BoeschungEintrag, aufbau: Aufbau) -> Bauteil
```

Eine Böschung, angemeldet im Rechenwerk, und ihr Geländebruch
([[opencivil.projekt.aufbau.boeschung#faelle_von|faelle_von]]) – ohne einen Fall kein Nachweis, und die
Zusammenfassung sagt es. Als unendlich lange Böschung rechnet ihr Hang,
und was gezeichnet ist, wartet ungeprüft. Das Wasser nur, wo sie es
braucht, was für das Erdbeben gewählt ist, nur mit Erdbeben.


## Konstanten

- `FELDER = (Gelaendebruch.FELD,)` – Das Feld ihres Nachweises ([[opencivil.projekt.aufbau#Bauteilart|felder]]).
- `OHNE_KREIS = 'noch kein Gleitkreis, kein Gleitpolygon und kein Suchraster – einen …` – Warum die Böschung noch keinen Nachweis führt, solange weder Gleitfläche noch Suchraster gezeichnet ist.
- `NUR_AUSSCHLUESSE = 'jeder Gleitkreis schliesst aus, und es gibt weder Gleitpolygon noch …` – Ebenso, wenn jeder Gleitkreis ausschliesst.
- `_EINHEITEN = (('gamma', KN_PRO_M3), ('gamma_g', KN_PRO_M3), ('phi_k', GRAD), ('c_k…` – Die Zahlen eines Bodens im Modell, je in ihrer Einheit – siehe [[opencivil.boeschung.modell#Boden|Boden]].

## Braucht

- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.modell]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.werk]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.zeichnung]]
- [[opencivil.projekt.boden]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
