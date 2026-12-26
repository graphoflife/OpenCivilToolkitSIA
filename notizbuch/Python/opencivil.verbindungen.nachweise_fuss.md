---
erzeugt: 47351c841083
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_fuss.py
> die Nachweise am Fuss einer Stahlstütze auf Beton.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_fuss.py)

## VERANTWORTUNG

Drei Fragen, je mit einem Erfüllungsgrad je Kombination, aus den Bausteinen
des Fusses ([[opencivil.verbindungen.fuss|.fuss]]):

- ob die wirksame Fläche unter der Platte den Druck trägt;
- ob V in den Beton kommt, über die Reibung oder über die Knagge – dort der
  Beton vor ihr und ihr Stahl;
- ob die Kehlnähte an Stütze und Knagge halten, (87) und (88).


## NACH VORGABE, NICHT NACHGESCHLAGEN

Reibung und Knagge zählen nie zusammen. Vor der Knagge gilt f_cd ohne
Erhöhung für örtliche Pressung, denn nach oben kann sich der Druck nicht
ausbreiten. In der Knagge tragen die Flansche das Moment und der Steg die
Querkraft – ein Zustand im Gleichgewicht, wie 5.1.1.2 ihn erlaubt –, ebenso
in ihrer Naht.


## WAS OFFEN BLEIBT

Zug im Fuss, und ein Moment, das der Druck nicht mehr aufnimmt: beides
braucht Anker. Die hat der eingespannte Stützenfuss
([[opencivil.verbindungen.nachweise_einspannung|.nachweise_einspannung]]).


## EINHEITEN

SI-Basis.

## Inhalt

### Fussdruck

```python
class Fussdruck(Verbindungsnachweis)
```

Der Druck unter der Fussplatte gegen das, was ihre wirksame Fläche trägt.

- `THEMA = T('Druck unter der Fussplatte')`
- `ART = 'N'`
- `FELD = 'fussdruck'`

#### Fussdruck.fall

```python
def fall(self, e, p, w, b, wirkung: Fusswirkung) -> Fallausgang
```

#### Fussdruck._neben_der_mitte

```python
@staticmethod
def _neben_der_mitte(p: Protokoll, w: Zwischenwerte, A: Wert, N: Wert, wirkung: Fusswirkung, s: Streifen) -> Wert
```

Die Fläche ohne den Streifen am Rand, den das Moment der Knagge entlastet.

### Fussschub

```python
class Fussschub(Verbindungsnachweis)
```

Wie V in den Beton kommt: über die Reibung oder über die Knagge.

- `THEMA = T('Querkraft am Fuss')`
- `ART = 'V'`
- `FELD = 'fussschub'`

#### Fussschub.fall

```python
def fall(self, e, p, w, b, wirkung: Fusswirkung) -> Fallausgang
```

#### Fussschub._knagge

```python
@staticmethod
def _knagge(e: Eingaben, p: Protokoll, w: Zwischenwerte, V: Wert, k: Knagge) -> List[Ausnuetzung]
```

Der Beton vor der Knagge, ihre Flansche unter V · z, ihr Steg unter V.

### Fussnaht

```python
class Fussnaht(Verbindungsnachweis)
```

Die Kehlnähte rings um die Stütze und um die Knagge.

- `THEMA = T('Kehlnähte am Fuss')`
- `ART = 'Fw'`
- `FELD = 'fussnaht'`

#### Fussnaht.fall

```python
def fall(self, e, p, w, b, wirkung: Fusswirkung) -> Fallausgang
```

#### Fussnaht._gegen

```python
def _gegen(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, kurz: str, a: str, staehle: Tuple[str, ...], orte: List[Tuple[str, Wert]]) -> List[Ausnuetzung]
```

Die Kräfte je Länge an einer Naht gegen ihren Widerstand.

#### Fussnaht._knagge

```python
def _knagge(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, fuss: Fuss, wirkung: Fusswirkung) -> List[Ausnuetzung]
```

Das Moment als Kräftepaar in den Nähten der Flansche, V in denen des Stegs.


## Konstanten

- `REFERENZ_ANKER = 'SIA 263:2013, 6.8.2.3'`
- `REFERENZ_KONTAKT = 'SIA 263:2013, 6.5.2.1'`
- `REFERENZ_QUER = 'SIA 263:2013, 6.5.2.2'`
- `REFERENZ_BIEGUNG = 'SIA 263:2013, 5.1.1.2; 5.1.3.1'`
- `QUER_AB = 0.025` – Was ein Kontaktstoss quer zur Stütze mindestens hält, bezogen auf seinen Druck (6.5.2.2).
- `NACHWEISE = (Fussdruck, Fussschub, Fussnaht)` – Alle Nachweise am Fuss, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.fuss]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.nachweise]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.nachweise_ankerplatte]]
- [[opencivil.verbindungen.nachweise_einspannung]]

## Formeln aus diesem Modul

- [[Ausmitte am Stützenfuss]] · `Fussdruck._neben_der_mitte`
- [[Biegewiderstand der Flansche eines I-Profils]] · `Fussschub._knagge`
- [[Druck vor einer Knagge]] · `Fussschub._knagge`
- [[Druckwiderstand einer Fussplatte]] · `Fussdruck.fall`
- [[Gedrückte Fläche unter einer Fussplatte]] · `Fussdruck._neben_der_mitte`
- [[Moment einer Knagge]] · `Fussschub._knagge`
- [[Moment in den Nähten der Flansche]] · `Fussnaht._knagge`
- [[Normalkraft je Länge einer Naht ringsum]] · `Fussnaht._stuetze`
- [[Querkraft an einem Kontaktstoss]] · `Fussnaht._stuetze`
- [[Querkraft je Länge einer Naht]] · `Fussnaht._knagge`
- [[Querkraft je Länge einer Naht]] · `Fussnaht._stuetze`
- [[Reibung unter einer Fussplatte]] · `Fussschub._reibung`
- [[Resultierende in einer Kehlnaht]] · `Fussnaht._stuetze`
- [[Schubwiderstand des Stegs eines I-Profils]] · `Fussschub._knagge`
- [[Streifen ohne Pressung unter einer Fussplatte]] · `Fussdruck._neben_der_mitte`
