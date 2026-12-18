---
erzeugt: 5901d52c73f6
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/nachweise.py
> die Nachweise eines Fundaments aus Stahlbeton.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/nachweise.py)

## VERANTWORTUNG

Je Frage ein Nachweis mit einem Erfüllungsgrad je Teil – je Kombination,
je Richtung oder beides –, alle aus dem Befund der Prozedur
([[opencivil.fundament.bauteil#Fundamentbefund|Fundamentbefund]]). [[opencivil.fundament.nachweise#nachweise|nachweise]] gibt die, die für ein
Fundament gelten.

Am Baugrund (Ausmitte an der Sohle, [[opencivil.geotechnik.ausmitte]]):

- Kippen, je Kombination der Tragsicherheit, mit γ_G,inf nach Typ 1;
- Kern, je Kombination des Gebrauchs: die Fuge klafft nicht;
- Steifigkeit, je Richtung: nur ein steifes Fundament drückt eben.

Im Beton (SIA 262:2025), je Kombination der Tragsicherheit:

- Biegung je Richtung ([[opencivil.fundament.schnitte|.schnitte]]), dazu die obere Bewehrung, wo die
  Fuge klafft: sie trägt das Gewicht über dem abgehobenen Teil, mit
  γ_G,sup und gleichmässig verteilt (nach Vorgabe, nicht nachgeschlagen);
- Querkraft ohne Bügel je Richtung;
- Durchstanzen am Einzelfundament, ohne Durchstanzbewehrung, in einer
  Bodenplatte dazu der Schnitt in der Platte; am Streifen in einer
  Bodenplatte die Querkraft der Platte;
- örtliche Pressung unter der Stütze oder Wand.

Und je Richtung oder Lage, ohne Last: Druckzonenhöhe, sprödes Versagen,
Mindestbewehrung gegen Risse, Stababstand, Querbewehrung, Überdeckung und
Verankerung am Rand.

Die Nachweise stehen je Gebiet in [[opencivil.fundament.baugrund|.baugrund]], [[opencivil.fundament.biegung|.biegung]],
[[opencivil.fundament.querkraft|.querkraft]], [[opencivil.fundament.durchstanzen|.durchstanzen]] und [[opencivil.fundament.konstruktiv|.konstruktiv]], was sie
teilen in [[opencivil.fundament.gemeinsam|.gemeinsam]].


## EINHEITEN

SI-Basis; der Streifen je Meter.

## Inhalt

### klassen

```python
def klassen(streifen: bool) -> Tuple[type, ...]
```

Die Nachweise, die ein Einzelfundament oder ein Streifen führen kann, in
der Folge von [[opencivil.fundament.nachweise#Konstanten|KLASSEN]]: das Durchstanzen nur das Einzelfundament,
die Querkraft der Bodenplatte nur der Streifen – [[opencivil.fundament.nachweise#nachweise|nachweise]] gibt
nie einen anderen.

### nachweise

```python
def nachweise(f: Betonfundament) -> List[Fundamentnachweis]
```

Die Nachweise eines Fundaments – ohne die, für die es keinen Teil gibt.


## Konstanten

- `KLASSEN = (Kippen, Kern, Steifigkeit, Biegung, ObereBewehrung, Querkraft, Durch…` – Die Nachweise in der Folge ihrer Herleitung – [[opencivil.fundament.nachweise#nachweise|nachweise]] gibt die, die für ein Fundament gelten, in dieser Folge.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.fundament.baugrund]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.biegung]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.fundament.querkraft]]
- [[opencivil.querschnitt.platte]]

## Gebraucht von

- [[opencivil.projekt.aufbau.fundament]]
