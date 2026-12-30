---
erzeugt: 308668e25762
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_ankerplatte.py
> die Nachweise an einer Ankerplatte im Beton.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_ankerplatte.py)

## VERANTWORTUNG

Neben dem Blech und seiner Kehlnaht, die wie an jedem Blech geführt werden, sechs
Fragen, je mit einem Erfüllungsgrad je Kombination:

- ob der gedrückte Streifen Platz hat – dabei steht, wie viel die Bolzen ziehen;
- ob die Platte diesen Zug bis zum Blech trägt;
- ob der Schaft der Bolzen Zug und Schub zusammen trägt;
- ob der Beton den Zug hält: am Kopf und im Kegel;
- ob er den Schub hält: vor den Bolzen, hinter ihnen und an den Kanten;
- ob er beides zusammen hält.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Die Verteilung ([[opencivil.verbindungen.ankerplatte|.ankerplatte]]). Die Platte ist neben dem Blech ein Kragarm,
plastisch gerechnet; der Zug eines Bolzens breitet sich unter 45° aus. Sie trägt ihn
allein, ihr Rand stützt sich nicht ab: Hebelkräfte braucht es dann keine.


## EINHEITEN

SI-Basis.

## Inhalt

### moment_schreiben

```python
def moment_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, k: Plattenkraefte) -> Wert
```

Was V mit seinem Abstand von der Platte dreht.

### druck_schreiben

```python
def druck_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Ankerplatte, k: Plattenkraefte) -> Wert
```

Der Druck auf der einen Seite, im Gleichgewicht mit dem Zug auf der anderen.

### zug_ohne_druck_schreiben

```python
def zug_ohne_druck_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, k: Plattenkraefte) -> None
```

Der Zug der stärker gezogenen Reihe, wo beide ziehen.

### je_bolzen_schreiben

```python
def je_bolzen_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Ankerplatte, k: Plattenkraefte) -> Wert
```

Der Zug eines Bolzens; woher der seiner Reihe kommt, steht beim Druck unter der Platte.

### schub_schreiben

```python
def schub_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Ankerplatte, k: Plattenkraefte) -> Wert
```

### _AnDerPlatte

```python
class _AnDerPlatte(Verbindungsnachweis)
```

Ein Nachweis, der das Gleichgewicht braucht: geht es nicht auf, bleibt er offen.

- `ZIEHT = True` – Ob ohne Zug in den Bolzen nichts zu prüfen ist.

#### _AnDerPlatte.fall

```python
def fall(self, e, p, w, b, wirkung: Plattenkraefte) -> Fallausgang
```

#### _AnDerPlatte.an_der_platte

```python
def an_der_platte(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, befund: object, b: Ankerplatte, k: Plattenkraefte) -> Fallausgang
```

### Ankerplattendruck

```python
class Ankerplattendruck(_AnDerPlatte)
```

Der Druck unter der Platte gegen das, was auf seiner Seite Platz hat.

- `THEMA = T('Druck unter der Ankerplatte')`
- `ART = 'C'`
- `FELD = 'ankerplatte_druck'`
- `ZIEHT = False`

#### Ankerplattendruck.an_der_platte

```python
def an_der_platte(self, e, p, w, befund, b, k) -> Fallausgang
```

### Ankerplattenbiegung

```python
class Ankerplattenbiegung(_AnDerPlatte)
```

Die Platte als Kragarm zwischen dem Blech und den Bolzen.

- `THEMA = T('Biegung der Ankerplatte')`
- `ART = 'Mp'`
- `FELD = 'ankerplatte_biegung'`

#### Ankerplattenbiegung.an_der_platte

```python
def an_der_platte(self, e, p, w, befund, b, k) -> Fallausgang
```

### Bolzenstahl

```python
class Bolzenstahl(_AnDerPlatte)
```

Der Schaft des am stärksten gezogenen Bolzens, mit seinem Schub.

- `THEMA = T('Stahl der Kopfbolzen')`
- `ART = 'B'`
- `FELD = 'bolzen_stahl'`
- `ZIEHT = False`

#### Bolzenstahl.an_der_platte

```python
def an_der_platte(self, e, p, w, befund, b, k) -> Fallausgang
```

### _ImBeton

```python
class _ImBeton(_AnDerPlatte)
```

Was mehrere Nachweise im Beton brauchen: je Art zu versagen Einwirkung und Widerstand.

#### _ImBeton.am_rand

```python
@staticmethod
def am_rand(b: Ankerplatte) -> bool
```

Ob die Köpfe den Beton zur Seite sprengen können.

#### _ImBeton.zug

```python
def zug(self, e, p, w, befund, b: Ankerplatte, k: Plattenkraefte) -> List[Ausnuetzung]
```

Am Kopf und im Kegel.

#### _ImBeton.schub

```python
def schub(self, e, p, w, befund, b: Ankerplatte, k: Plattenkraefte) -> List[Ausnuetzung]
```

Vor den Bolzen, hinter ihnen und an den Kanten.

### Betonzug

```python
class Betonzug(_ImBeton)
```

Der Beton, den die gezogenen Bolzen halten müssen.

- `THEMA = T('Beton auf Zug')`
- `ART = 'Nc'`
- `FELD = 'beton_zug'`

#### Betonzug.an_der_platte

```python
def an_der_platte(self, e, p, w, befund, b, k) -> Fallausgang
```

### Betonschub

```python
class Betonschub(_ImBeton)
```

Der Beton, gegen den die Bolzen V drücken.

- `THEMA = T('Beton auf Schub')`
- `ART = 'Vc'`
- `FELD = 'beton_schub'`
- `ZIEHT = False`

#### Betonschub.an_der_platte

```python
def an_der_platte(self, e, p, w, befund, b, k) -> Fallausgang
```

### BetonBeides

```python
class BetonBeides(_ImBeton)
```

Zug und Schub zusammen im Beton.

- `THEMA = T('Beton auf Zug und Schub')`
- `ART = 'NV'`
- `FELD = 'beton_beides'`

#### BetonBeides.an_der_platte

```python
def an_der_platte(self, e, p, w, befund, b, k) -> Fallausgang
```


## Konstanten

- `HOCHZAHL = 1.5` – Mit welcher Hochzahl Zug und Schub im Beton zusammen zählen.
- `SEITLICH_BIS = 0.5` – Bis zu welchem Teil von h_ef ein Rand so nahe ist, dass der Kopf den Beton zur Seite sprengt.
- `EIGENE = (Ankerplattendruck, Ankerplattenbiegung, Bolzenstahl, Betonzug, Beton…` – Was nur eine Ankerplatte nachweist.
- `NACHWEISE = (Blechspannung, Kehlnaht, *EIGENE)` – Ihre Nachweise, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.ankerplatte]]
- [[opencivil.verbindungen.mittel.kopfbolzen]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_fuss]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.ankerplatte]]

## Formeln aus diesem Modul

- [[Ausnützung des Betons an einer Ankerplatte]] · `BetonBeides.an_der_platte`
- [[Druck unter einer Ankerplatte]] · `druck_schreiben`
- [[Druckwiderstand unter einer Ankerplatte]] · `Ankerplattendruck.an_der_platte`
- [[Grösster Hebelarm an einer Ankerplatte]] · `druck_schreiben`
- [[Höhe des gedrückten Streifens an einer Ankerplatte]] · `druck_schreiben`
- [[Moment an einer Ankerplatte]] · `moment_schreiben`
- [[Moment in einer Ankerplatte am Blech]] · `Ankerplattenbiegung.an_der_platte`
- [[Plastischer Biegewiderstand eines Blechs]] · `Ankerplattenbiegung.an_der_platte`
- [[Platz für den Druck unter einer Ankerplatte]] · `Ankerplattendruck.an_der_platte`
- [[Platz für den Druck unter einer Ankerplatte ohne Zug]] · `Ankerplattendruck.an_der_platte`
- [[Schub je Kopfbolzen]] · `schub_schreiben`
- [[Zug der Kopfbolzen neben Druck]] · `Ankerplattendruck.an_der_platte`
- [[Zug der Kopfbolzen, wenn beide Reihen ziehen]] · `zug_ohne_druck_schreiben`
- [[Zug je Kopfbolzen einer Reihe]] · `je_bolzen_schreiben`
- [[Zug und Schub im Beton an einer Ankerplatte]] · `BetonBeides.an_der_platte`
- [[Zug und Schub im Schaft eines Kopfbolzens]] · `Bolzenstahl.an_der_platte`
