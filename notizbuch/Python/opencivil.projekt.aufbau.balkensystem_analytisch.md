---
erzeugt: b692f3740bb4
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/balkensystem_analytisch.py
> ein Balkensystem in Zeichen wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/balkensystem_analytisch.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.balkensystem_analytisch#BalkensystemAnalytischEintrag|BalkensystemAnalytischEintrag]]
das genaue Modell ([[opencivil.projekt.aufbau.balkensystem_analytisch#modell_von|modell_von]], [[opencivil.analytisch.modell]])
mit seinen Meldungen, und daraus das Bauteil im Rechenwerk ([[opencivil.projekt.aufbau.balkensystem_analytisch#bauen|bauen]]).
Jeder Text wird hier zur genauen Zahl
([[opencivil.algebra.text#bruch|bruch]]); dass er sich lesen laesst, hat
die Pruefung vor dem Bauen schon gesagt
([[opencivil.projekt.lesen#inhalt_pruefen|inhalt_pruefen]]).


## WIE IM BALKENSYSTEM

Dieselben Regeln fuer Faelle und Kennungen, eine Last ohne Lastfall und
die Beiwerte einer Kombination ([[opencivil.projekt.aufbau.faelle]]);
eine Kraft und eine Lagerverschiebung am Knoten zeigen wie dort in ihre
Richtung ([[opencivil.stabwerk.eben#Lastrichtung.systemvektor|systemvektor]]). Ein
Beiwert ist eine Kommazahl, wie im Balkensystem; genau gilt er als die
Dezimalzahl, als die er dasteht – 1.35 ist 27/20.

## Inhalt

### modell_von

```python
def modell_von(eintrag: BalkensystemAnalytischEintrag) -> Tuple[System, List[Meldung]]
```

Das genaue Modell der Beschreibung und was an ihr nicht stimmt – siehe Dateikopf.

### _lager

```python
def _lager(a: AnalytischesLagerEintrag) -> Lager
```

Ein Lager, je Richtung frei, fest oder eine Feder mit ihrem Vielfachen von k oder k_φ.

### _knotenlast

```python
def _knotenlast(p: AnalytischeKnotenlastEintrag) -> Union[Knotenlast, Lagerverschiebung]
```

Ein Moment, eine Kraft waagrecht nach rechts oder senkrecht nach unten –
oder ein Lager, das sich so dreht oder verschiebt, wie im Balkensystem
([[opencivil.projekt.aufbau.balkensystem#_knotenlast|opencivil.projekt.aufbau.balkensystem._knotenlast]]).

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: BalkensystemAnalytischEintrag, aufbau: Aufbau) -> Bauteil
```

Ein analytisches Balkensystem: sein Modell, angemeldet im Rechenwerk.
Was ihm fehlt, steht in seinen Meldungen, und der Rest des Projekts
rechnet.


## Braucht

- [[opencivil.algebra.text]]
- [[opencivil.analytisch.modell]]
- [[opencivil.analytisch.werk]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.faelle]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.stabwerk.modell]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
