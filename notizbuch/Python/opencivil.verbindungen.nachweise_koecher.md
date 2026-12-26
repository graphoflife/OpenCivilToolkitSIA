---
erzeugt: 8b59d20b24ee
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_koecher.py
> die Nachweise eines Köchers (SIA 262:2025).
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_koecher.py)

## VERANTWORTUNG

Je mit einem Erfüllungsgrad je Kombination, aus den Kräften in [[opencivil.verbindungen.koecher|.koecher]]:

- ob die Stütze tief genug steckt;
- ob der Verguss den Druck unter ihrem Fuss und den oben an der Wand trägt;
- ob die liegenden Ringe die Kraft oben, und bei glatter Schalung die unten, halten;
- ob die Querwand, gegen die sie drückt, sich nicht durchbiegt;
- ob die Strebe in den zwei Längswänden trägt;
- ob die senkrechten Stäbe sie unten halten.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Die Kräfte und die Tiefe, siehe dort. Die Querwand ist ein Balken zwischen den
Längswänden; der Druck der Stütze breitet sich im Verguss unter 45° aus. Von den
Ringen zählt der Schenkel aussen, auf der Höhe t/3.


## WAS OFFEN BLEIBT

Eine Stütze, die nach oben zieht.


## EINHEITEN

SI-Basis.

## Inhalt

### kraft_oben_schreiben

```python
def kraft_oben_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, k: Koecher, s: Koecherkraefte) -> Wert
```

H_o, aus M und V.

### verguss_schreiben

```python
def verguss_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, k: Koecher) -> Wert
```

### staebe_schreiben

```python
def staebe_schreiben(p: Protokoll, w: Zwischenwerte, n: Wert, D: Wert, je: int, titel: str) -> Wert
```

Der Querschnitt von `n` Stäben, oder Ringen zu je zwei Schenkeln.

### _ImKoecher

```python
class _ImKoecher(Verbindungsnachweis)
```

Ein Nachweis, der von der oberen Kraft lebt.

#### _ImKoecher.fall

```python
def fall(self, e, p, w, b, wirkung: Koecherkraefte) -> Fallausgang
```

#### _ImKoecher.im_koecher

```python
def im_koecher(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Koecher, s: Koecherkraefte) -> Fallausgang
```

### Einbindetiefe

```python
class Einbindetiefe(Verbindungsnachweis)
```

Wie tief die Stütze steckt, gegen das, was sie braucht.

- `THEMA = T('Tiefe der Stütze im Köcher')`
- `ART = 't'`
- `FELD = 'koechertiefe'`

#### Einbindetiefe.fall

```python
def fall(self, e, p, w, b, wirkung: Koecherkraefte) -> Fallausgang
```

### Fussdruck

```python
class Fussdruck(Verbindungsnachweis)
```

Die Normalkraft unter dem Fuss der Stütze.

- `THEMA = T('Druck unter dem Fuss der Stütze')`
- `ART = 'Nk'`
- `FELD = 'koecherfuss'`

#### Fussdruck.fall

```python
def fall(self, e, p, w, b, wirkung: Koecherkraefte) -> Fallausgang
```

### Wanddruck

```python
class Wanddruck(_ImKoecher)
```

Der Druck der Stütze gegen den Verguss, oben am Köcher.

- `THEMA = T('Druck der Stütze gegen den Köcher')`
- `ART = 'Ho'`
- `FELD = 'koecherwand'`

#### Wanddruck.im_koecher

```python
def im_koecher(self, e, p, w, k, s) -> Fallausgang
```

### _Ringe

```python
class _Ringe(_ImKoecher)
```

Liegende Ringe, jeder mit einem Schenkel in jeder Längswand.

#### _Ringe.halten

```python
def halten(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Koecher, H: Wert, n: str) -> Fallausgang
```

### RingeOben

```python
class RingeOben(_Ringe)
```

Die Ringe im oberen Drittel.

- `THEMA = T('Ringe oben im Köcher')`
- `ART = 'Ro'`
- `FELD = 'koecherringe'`

#### RingeOben.im_koecher

```python
def im_koecher(self, e, p, w, k, s) -> Fallausgang
```

### RingeUnten

```python
class RingeUnten(_Ringe)
```

Und die im unteren, wo die Schalung glatt ist.

- `THEMA = T('Ringe unten im Köcher')`
- `ART = 'Ru'`
- `FELD = 'koecherringe_unten'`

#### RingeUnten.im_koecher

```python
def im_koecher(self, e, p, w, k, s) -> Fallausgang
```

### Querwand

```python
class Querwand(_ImKoecher)
```

Die Wand, gegen die die Stütze drückt, als Balken zwischen den Längswänden.

- `THEMA = T('Biegung der Querwand')`
- `ART = 'Mw'`
- `FELD = 'koecherquerwand'`

#### Querwand.im_koecher

```python
def im_koecher(self, e, p, w, k, s) -> Fallausgang
```

### neigung_schreiben

```python
def neigung_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, k: Koecher) -> Wert
```

tan α der Strebe in den Längswänden.

### Laengswand

```python
class Laengswand(_ImKoecher)
```

Die schräge Strebe in den zwei Längswänden.

- `THEMA = T('Strebe in den Längswänden')`
- `ART = 'Dk'`
- `FELD = 'koecherstrebe'`

#### Laengswand.im_koecher

```python
def im_koecher(self, e, p, w, k, s) -> Fallausgang
```

### Senkrecht

```python
class Senkrecht(_ImKoecher)
```

Die senkrechten Stäbe auf der gezogenen Seite des Köchers.

- `THEMA = T('Senkrechte Stäbe des Köchers')`
- `ART = 'Zv'`
- `FELD = 'koecherstaebe'`

#### Senkrecht.im_koecher

```python
def im_koecher(self, e, p, w, k, s) -> Fallausgang
```


## Konstanten

- `NACHWEISE = (Einbindetiefe, Fussdruck, Wanddruck, RingeOben, RingeUnten, Querwand…` – Seine Nachweise, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.koecher]]
- [[opencivil.verbindungen.mittel.unterlage]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.stabwerk]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.koecher]]

## Formeln aus diesem Modul

- [[Äussere Breite eines Köchers]] · `Querwand.im_koecher`
- [[Äussere Länge eines Köchers]] · `neigung_schreiben`
- [[Beiwert der Tiefe einer Stütze im Köcher]] · `Einbindetiefe.fall`
- [[Bezogene Ausmitte einer Stütze im Köcher]] · `Einbindetiefe.fall`
- [[Biegewiderstand der Querwand eines Köchers]] · `Querwand.im_koecher`
- [[Druck in der Strebe eines Köchers]] · `Laengswand.im_koecher`
- [[Druckfestigkeit einer Strebe]] · `Laengswand.im_koecher`
- [[Druckfestigkeit eines Vergusses]] · `verguss_schreiben`
- [[Druckwiderstand der Strebe eines Köchers]] · `Laengswand.im_koecher`
- [[Druckwiderstand des Vergusses oben im Köcher]] · `Wanddruck.im_koecher`
- [[Druckwiderstand unter dem Fuss einer Stütze im Köcher]] · `Fussdruck.fall`
- [[Druckzone der Querwand eines Köchers]] · `Querwand.im_koecher`
- [[Mindesttiefe einer Stütze im Köcher]] · `Einbindetiefe.fall`
- [[Moment in der Querwand eines Köchers]] · `Querwand.im_koecher`
- [[Neigung der Strebe in einem Köcher]] · `neigung_schreiben`
- [[Obere Kraft in einem Köcher]] · `kraft_oben_schreiben`
- [[Senkrechter Zug in einem Köcher]] · `Senkrecht.im_koecher`
- [[Stahlquerschnitt der Ringe eines Köchers]] · `staebe_schreiben`
- [[Stahlquerschnitt eines Zugbands]] · `staebe_schreiben`
- [[Statische Höhe der Querwand eines Köchers]] · `Querwand.im_koecher`
- [[Untere Kraft in einem Köcher]] · `RingeUnten.im_koecher`
- [[Winkel der Strebe in einem Köcher]] · `Laengswand.im_koecher`
- [[Zugwiderstand der Ringe eines Köchers]] · `_Ringe.halten`
- [[Zugwiderstand der senkrechten Stäbe eines Köchers]] · `Senkrecht.im_koecher`
