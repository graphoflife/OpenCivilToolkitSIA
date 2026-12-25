---
erzeugt: 32b0261a2d6a
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_stabwerk.py
> die Nachweise einer kurzen Konsole aus Beton (SIA 262:2025).
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_stabwerk.py)

## VERANTWORTUNG

Vier Fragen, je mit einem Erfüllungsgrad je Kombination, aus dem Stabwerk
([[opencivil.verbindungen.stabwerk|.stabwerk]]):

- ob der Beton unter der Lagerplatte die Last trägt;
- ob die schräge Strebe sie weiterträgt, dort, wo sie am schmalsten ist: unter
  der Last. Am unteren Knoten ist sie so breit gewählt, dass sie gerade reicht;
- ob das Zugband sie oben hält;
- ob seine Stäbe auf beiden Seiten lang genug sind, (108) und 5.2.5.8.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Verankert wird die Kraft, die wirkt, ab dem inneren Rand der Lagerplatte und ab
dem Anschnitt. Die Stäbe liegen oben: mässiger Verbund.


## WAS OFFEN BLEIBT

Eine Last, die abhebt oder nur längs wirkt, und eine Strebe flacher als 45°.


## EINHEITEN

SI-Basis.

## Inhalt

### gleichgewicht_schreiben

```python
def gleichgewicht_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, s: Stabwerk, k: Stabkraefte) -> Dict[str, Wert]
```

Vom Knoten unten bis zum Hebelarm. Zurück kommen f_c, a und z, dazu F und H.

### Lagerdruck

```python
class Lagerdruck(Verbindungsnachweis)
```

Die Last gegen das, was der Beton unter der Lagerplatte trägt.

- `THEMA = T('Druck an der Lagerplatte')`
- `ART = 'N'`
- `FELD = 'lagerdruck'`

#### Lagerdruck.fall

```python
def fall(self, e, p, w, b, wirkung: Stabkraefte) -> Fallausgang
```

### _ImStabwerk

```python
class _ImStabwerk(Verbindungsnachweis)
```

Ein Nachweis, der die Kräfte im Stabwerk braucht.

#### _ImStabwerk.fall

```python
def fall(self, e, p, w, b, wirkung: Stabkraefte) -> Fallausgang
```

#### _ImStabwerk.vorab

```python
def vorab(self, p: Protokoll, w: Zwischenwerte, e: Eingaben, s: Stabwerk, k: Stabkraefte) -> Dict[str, Wert]
```

#### _ImStabwerk.im_stabwerk

```python
def im_stabwerk(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, s: Stabwerk, k: Stabkraefte, werte: Dict[str, Wert]) -> Fallausgang
```

### Strebe

```python
class Strebe(_ImStabwerk)
```

Der Druck in der Strebe gegen das, was sie unter der Last trägt.

- `THEMA = T('Schräge Strebe')`
- `ART = 'D'`
- `FELD = 'strebe'`

#### Strebe.im_stabwerk

```python
def im_stabwerk(self, e, p, w, s, k, werte) -> Fallausgang
```

### Zugbandzug

```python
class Zugbandzug(_ImStabwerk)
```

Der Zug oben gegen das, was die Stäbe halten.

- `THEMA = T('Zugband')`
- `ART = 'T'`
- `FELD = 'zugband'`

#### Zugbandzug.im_stabwerk

```python
def im_stabwerk(self, e, p, w, s, k, werte) -> Fallausgang
```

### Zugbandlaenge

```python
class Zugbandlaenge(_ImStabwerk)
```

Ob die Stäbe des Zugbands auf beiden Seiten lang genug sind.

- `THEMA = T('Verankerung des Zugbands')`
- `ART = 'l'`
- `FELD = 'zugbandlaenge'`
- `ORTE = (T('in der Konsole'), T('in der Stütze'))`

#### Zugbandlaenge.innen

```python
def innen(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, s: Stabwerk) -> Wert
```

Wie lang die Stäbe im tragenden Bauteil sind.

#### Zugbandlaenge.vorab

```python
def vorab(self, p, w, e, s, k) -> Dict[str, Wert]
```

Die Kraft hat schon das Zugband hergeleitet.

#### Zugbandlaenge.im_stabwerk

```python
def im_stabwerk(self, e, p, w, s, k, werte) -> Fallausgang
```


## Konstanten

- `NACHWEISE = (Lagerdruck, Strebe, Zugbandzug, Zugbandlaenge)` – Die Nachweise, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.verankerung]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.stabwerk]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.nachweise_ausklinkung]]

## Formeln aus diesem Modul

- [[Breite der Strebe an der Lagerplatte]] · `Strebe.im_stabwerk`
- [[Breite des unteren Knotens einer Konsole]] · `gleichgewicht_schreiben`
- [[Dicke der Strebe an der Lagerplatte]] · `Strebe.im_stabwerk`
- [[Druck in der Strebe eines Stabwerks]] · `Strebe.im_stabwerk`
- [[Druckfestigkeit an der Lagerplatte eines Stabwerks]] · `Lagerdruck.fall`
- [[Druckfestigkeit einer Strebe]] · `gleichgewicht_schreiben`
- [[Druckwiderstand an der Lagerplatte eines Stabwerks]] · `Lagerdruck.fall`
- [[Druckwiderstand der Strebe eines Stabwerks]] · `Strebe.im_stabwerk`
- [[Hebelarm an einem ausgeklinkten Auflager]] · `gleichgewicht_schreiben`
- [[Hebelarm der inneren Kräfte eines Stabwerks]] · `gleichgewicht_schreiben`
- [[Hebelarm der Last auf einer Konsole]] · `gleichgewicht_schreiben`
- [[Höhe des Druckknotens eines Stabwerks]] · `gleichgewicht_schreiben`
- [[Länge des Zugbands hinter der Lagerplatte]] · `Zugbandlaenge.im_stabwerk`
- [[Lichter Abstand der Stäbe eines Zugbands]] · `Zugbandlaenge.im_stabwerk`
- [[Stahlquerschnitt eines Zugbands]] · `Zugbandzug.im_stabwerk`
- [[Stahlspannung in einem Zugband]] · `Zugbandlaenge.im_stabwerk`
- [[Winkel der Strebe eines Stabwerks]] · `Strebe.im_stabwerk`
- [[Zug im Zugband eines Stabwerks]] · `Zugbandzug.im_stabwerk`
- [[Zugwiderstand eines Zugbands]] · `Zugbandzug.im_stabwerk`
