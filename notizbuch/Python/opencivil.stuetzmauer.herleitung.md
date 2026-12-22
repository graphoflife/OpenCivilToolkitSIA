---
erzeugt: 9410acf1cd5f
art: modul
tags: [modul]
---
> [!abstract] opencivil/stuetzmauer/herleitung.py
> wie eine Stützmauer ihre Rechnung aufschreibt.
> Paket [[opencivil.stuetzmauer]] · [Quelltext](../../opencivil/stuetzmauer/herleitung.py)

## VERANTWORTUNG

Die Herleitung zu [[opencivil.stuetzmauer.kraefte#rechne|rechne]], in dieser Folge: was angenommen
ist, Form und Breite der Sohle; die Gewichte mit ihrer Lage; der Erddruck
auf die gedachte Ebene, für die Standsicherheit und für Beton und Gebrauch,
geschrieben von [[opencivil.erddruck.herleitung]]; das Wasser; je
Sohlfall, was mit welchem Beiwert an der Sohle wirkt, und die Pressung; was
in Wand und Fussplatte wirkt, bei der Schwergewichtsmauer in ihren Fugen –
die Schnitte schreiben die Nachweise ([[opencivil.stuetzmauer.beton|.beton]], [[opencivil.stuetzmauer.unbewehrt|.unbewehrt]]) –;
zuletzt die Steifigkeit der Fussplatte und was die Rechnung nicht enthält.


## EINHEITEN

Der Befund in m und kN, die Werte der Herleitung in SI, je Meter Mauer.

## Inhalt

### breite_schreiben

```python
def breite_schreiben(p: Protokoll, w: Zwischenwerte, e: 'Eingaben', b: Befund) -> Wert
```

Die Breite der Sohle: `l_V + d_u + l_H`, ohne Fussplatte `a_V + d_o + a_H`.

### summe_schreiben

```python
def summe_schreiben(p: Protokoll, w: Zwischenwerte, s: Sohle) -> Tuple[Wert, Wert]
```

N, T und M eines Sohlfalls an der Sohle – zurück kommen N und M.

### schreiben

```python
def schreiben(f: 'Stuetzmauer', b: Befund, e: 'Eingaben', p: Protokoll) -> None
```

Die ganze Herleitung der Prozedur.

### hinweise

```python
def hinweise(b: Befund) -> List[str]
```

Was zu bedenken bleibt: unter den Nachweisen und am Ende der Herleitung.

### _gewichte

```python
def _gewichte(p: Protokoll, w: Zwischenwerte, e: 'Eingaben', b: Befund, B: Wert) -> None
```

Der Beton als Formeln, dazu die Tabelle aller Körper mit ihrer Lage.

### _gewicht_winkel

```python
def _gewicht_winkel(p: Protokoll, w: Zwischenwerte, e: 'Eingaben', gamma: Wert, G: Dict[str, Koerper], B: Wert) -> None
```

Wand und Fussplatte aus Stahlbeton.

### _erddruck

```python
def _erddruck(f: 'Stuetzmauer', p: Protokoll, b: Befund) -> None
```

Der Erddruck auf die Mauer oder die gedachte Ebene, je Art, und der Erdwiderstand davor.

### _sohlen

```python
def _sohlen(f: 'Stuetzmauer', p: Protokoll, b: Befund, B: Wert) -> None
```

Die Einwirkungen einmal je Erddruck, dann je Sohlfall Beiwerte, Summe und Pressung.

### postentabelle

```python
def postentabelle(s: Sohle) -> Tuple[List[Zelle], List[Sequence[Zelle]]]
```

Je Einwirkung N, T und M, charakteristisch, und der Beiwert, mit dem sie zählt.

### _beton

```python
def _beton(p: Protokoll, b: Befund) -> None
```

Was in Wand und Fussplatte wirkt; die Schnitte schreiben die Nachweise.

### _plattenfaelle

```python
def _plattenfaelle(b: Befund) -> Tuple[List[Zelle], List[Sequence[Zelle]]]
```

Je Fall der Fussplatte N und M an der Sohle und die Pressung vorn und hinten.

### _fugen

```python
def _fugen(p: Protokoll, b: Befund) -> None
```

Was in den Fugen der Schwergewichtsmauer wirkt; die massgebende schreiben die Nachweise.

### _steifigkeit

```python
def _steifigkeit(p: Protokoll, w: Zwischenwerte, e: 'Eingaben', b: Befund, B: Wert) -> None
```

Die Fussplatte gegenüber dem Boden (Kap. 11.3): danach rechnet die Setzung.


## Konstanten

- `REFERENZ_ERHOEHT = 'SIA 267:2013, 12.4.3.2, 12.4.3.3'`
- `REFERENZ_ZUSCHLAG = 'SIA 267:2013, 12.4.2.1'`
- `REFERENZ_VERDICHTEN = 'SIA 267:2013, 12.4.3.6'`
- `REFERENZ_REIBUNG = 'SIA 267:2013, 12.4.2.2'`
- `REFERENZ_MASSIV = 'SIA 262:2025, 5.5.1.1'`
- `REFERENZ_DILATATION = 'SIA 262:2025, 5.4.1'`
- `_SOHLFALL = {Sohlfall.SUP: T('Für Grundbruch und Gleiten: das Gewicht ungünstig, …` – Was ein Sohlfall ist, je ein Satz.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.erddruck.herleitung]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.pressung]]
- [[opencivil.nachweis.groessen]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.fugen]]
- [[opencivil.stuetzmauer.geometrie]]
- [[opencivil.stuetzmauer.kraefte]]
- [[opencivil.stuetzmauer.schnitte]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.stuetzmauer.baugrund]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.hilfe]]
- [[opencivil.stuetzmauer.unbewehrt]]

## Formeln aus diesem Modul

- [[Breite der Sohle einer Schwergewichtsmauer]] · `breite_schreiben`
- [[Breite der Sohle einer Winkelstützmauer]] · `breite_schreiben`
- [[Gewicht der Fussplatte einer Stützmauer]] · `_gewicht_winkel`
- [[Gewicht der Wand einer Stützmauer]] · `_gewicht_winkel`
- [[Gewicht einer Schwergewichtsmauer]] · `_gewichte`
- [[Kräfte an der Sohle einer Stützmauer]] · `_sohlen`
- [[Raumlast des Stahlbetons einer Stützmauer]] · `_gewicht_winkel`
- [[Raumlast des unbewehrten Betons einer Stützmauer]] · `_gewichte`
