---
erzeugt: 386acb137b86
art: modul
tags: [modul]
---
> [!abstract] opencivil/fundament/ausbildung.py
> was am Fundament gewählt ist, statt es nachzuweisen.
> Paket [[opencivil.fundament]] · [Quelltext](../../opencivil/fundament/ausbildung.py)

## VERANTWORTUNG

Nach den Kräften an der Sohle schreibt die Rechnung des Fundaments
([[opencivil.fundament.bauteil#Betonfundament.rechnen_und_schreiben|rechnen_und_schreiben]]) auf, was kein
Nachweis ist (Benutzer, 2026-12-21):

- die Steifigkeit gegenüber dem Boden, je Richtung K (Buch, Kap. 11.3).
  Unter 0.1 ist das Fundament nicht starr: die Pressung ist nicht eben, und
  die Setzung, die es bindet, rechnet schlaff – ein Hinweis;
- die Stabenden der unteren Bewehrung, je Richtung ([[opencivil.fundament.bauteil#Stabende|Stabende]]):
  so lang, dass jeder Stab f_yd verankert, auch wo er weniger trägt. Die
  Verankerung beginnt 3·d_v vom Rand der Stütze (SIA 262:2025, 5.5.3.7;
  beim Streifen sinngemäss) und braucht l_bd nach (108) mit σ_sd = f_yd.
  Fasst die gerade Länge bis vor den Rand sie nicht, ist der Stab dort
  aufgebogen, und reicht auch das nicht, oben weitergeführt; der Bogen
  zählt mit (nach Vorgabe, nicht nachgeschlagen);
- Hinweise, wo die Bewehrung eine Regel nicht einhält: der grösste Abstand
  der Stäbe (5.5.3.1) und die Bewehrung quer zur anderen (5.5.3.2).

Bis 2026-12-21 waren Steifigkeit, Verankerung, Stababstand und
Querbewehrung Nachweise. Die Hinweise sagt die Herleitung der Rechnung und
die Zusammenfassung unter den Nachweisen ([[opencivil.fundament.bauteil#Fundamentbefund|hinweise]]);
die Stabenden zeichnet der Schnitt ([[opencivil.web.fundamentdaten]]).


## EINHEITEN

SI-Basis; der Streifen je Meter.

## Inhalt

### schreiben

```python
def schreiben(f: Betonfundament, b: Fundamentbefund, e: Eingaben, p: Protokoll) -> None
```

Steifigkeit, Stabenden und Regeln der Bewehrung – in die Herleitung und in den Befund.

### _hinweis

```python
def _hinweis(b: Fundamentbefund, p: Protokoll, satz: str) -> None
```

Ein Hinweis: in der Herleitung und unter den Nachweisen.

### _steifigkeit

```python
def _steifigkeit(f: Betonfundament, b: Fundamentbefund, e: Eingaben, p: Protokoll, richtungen: Sequence[Richtung]) -> Dict[Richtung, float]
```

K je Richtung (Kap. 11.3), mit E des Betons und M_E des Bodens unter der
Sohle; beim Anzug zählt die mittlere Dicke V_F/A (nach Vorgabe, nicht
nachgeschlagen). Der Streifen nur quer: längs ist er endlos.

### _stabende

```python
def _stabende(f: Betonfundament, b: Fundamentbefund, e: Eingaben, p: Protokoll, r: Richtung) -> Stabende
```

Wie die unteren Stäbe in `r` am Rand enden – siehe Dateikopf.

### _regeln

```python
def _regeln(f: Betonfundament, b: Fundamentbefund, e: Eingaben, p: Protokoll) -> None
```

Der grösste Abstand der Stäbe je Lage (5.5.3.1) und die Bewehrung quer zur anderen (5.5.3.2).


## Konstanten

- `REFERENZ_ANKER = 'SIA 262:2025, 5.5.3.7'`

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.geometrie]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.pressung]]
- [[opencivil.nachweis.konstruktive_regeln]]
- [[opencivil.nachweis.verankerung]]
- [[opencivil.querschnitt.platte]]

## Gebraucht von

- [[opencivil.fundament.bauteil]]

## Formeln aus diesem Modul

- [[Aufgebogener Schenkel]] · `_stabende`
- [[Beginn der Verankerung]] · `_stabende`
- [[Gerade Länge der Verankerung]] · `_stabende`
- [[Grösster Stababstand]] · `_regeln`
- [[Lichter Abstand]] · `_stabende`
- [[Relative Steifigkeit]] · `_steifigkeit`
- [[Überdeckung unter der Lage]] · `_stabende`
