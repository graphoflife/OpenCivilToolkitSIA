---
erzeugt: 50481747a871
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_einspannung.py
> die Nachweise am eingespannten Fuss einer Stahlstütze.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_einspannung.py)

## VERANTWORTUNG

Vier Fragen neben der Querkraft, die wie am gelenkigen Fuss in den Beton kommt
([[opencivil.verbindungen.nachweise_fuss#Fussschub|Fussschub]]), je mit einem
Erfüllungsgrad je Kombination:

- ob der Streifen unter dem gedrückten Flansch trägt;
- ob die Anker auf der anderen Seite halten: ihr Gewinde und ihre Länge im
  Beton;
- ob die Fussplatte den Zug der Anker bis zum Flansch trägt;
- ob die Kehlnähte halten, (87) und (88).


## NACH VORGABE, NICHT NACHGESCHLAGEN

Die Verteilung auf Druck und Zug ([[opencivil.verbindungen.einspannung|.einspannung]]). Die Platte ist auf der
Zugseite ein Kragarm ab dem Flansch, plastisch gerechnet; der Zug breitet sich
von jedem Anker unter 45° aus, höchstens auf die Breite des Flanschs. So hält sie
die Anker allein, und ihr Rand stützt sich nicht ab: Hebelkräfte (SIA 263:2013,
6.2.2.4) braucht es dann keine. In der Naht verteilt sich N auf den ganzen
Umfang, M geht als Kräftepaar in die Nähte der Flansche, V in die des Stegs.
Anker tragen nie V.


## WAS OFFEN BLEIBT

Eine Ankerschraube mit Kopf: was sie aus dem Beton reisst, steht weder in
SIA 262 noch in SIA 263 (6.8.2.3 verweist auf SIA 179).


## EINHEITEN

SI-Basis.

## Inhalt

### _moment_schreiben

```python
def _moment_schreiben(p: Protokoll, w: Zwischenwerte, wirkung: Einspannwirkung) -> Wert
```

Das ganze Moment unter der Platte: mit einer Knagge kommt V · z dazu.

### zug_schreiben

```python
def zug_schreiben(p: Protokoll, w: Zwischenwerte, b: Einspannung, wirkung: Einspannwirkung) -> Wert
```

Der Zug der stärker belasteten Ankerreihe.

### Einspanndruck

```python
class Einspanndruck(Verbindungsnachweis)
```

Der Druck unter dem gedrückten Flansch gegen das, was sein Streifen trägt.

- `THEMA = T('Druck unter dem Flansch')`
- `ART = 'C'`
- `FELD = 'einspanndruck'`

#### Einspanndruck.fall

```python
def fall(self, e, p, w, b, wirkung: Einspannwirkung) -> Fallausgang
```

### Ankerzug

```python
class Ankerzug(Verbindungsnachweis)
```

Der Zug je Anker gegen sein Gewinde und gegen das, was ihn im Beton hält.

- `THEMA = T('Anker auf Zug')`
- `ART = 'T'`
- `FELD = 'ankerzug'`

#### Ankerzug.fall

```python
def fall(self, e, p, w, b, wirkung: Einspannwirkung) -> Fallausgang
```

### Plattenbiegung

```python
class Plattenbiegung(Verbindungsnachweis)
```

Die Fussplatte als Kragarm zwischen Flansch und Ankern.

- `THEMA = T('Biegung der Fussplatte')`
- `ART = 'Mp'`
- `FELD = 'plattenbiegung'`

#### Plattenbiegung.fall

```python
def fall(self, e, p, w, b, wirkung: Einspannwirkung) -> Fallausgang
```

### Einspannnaht

```python
class Einspannnaht(Fussnaht)
```

Die Kehlnähte rings um die Stütze, mit dem Moment in den Flanschen, und um die Knagge.


## Konstanten

- `KEIN_ZUG = Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T('Beide Flansche drüc…` – Der Satz, wo die Anker nichts zu halten haben.
- `NACHWEISE = (Einspanndruck, Ankerzug, Plattenbiegung, Fussschub, Einspannnaht)` – Alle Nachweise am eingespannten Fuss, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.verbindungen.einspannung]]
- [[opencivil.verbindungen.mittel.anker]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_fuss]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.einspannung]]

## Formeln aus diesem Modul

- [[Druck unter einem Flansch neben Ankern]] · `Einspanndruck._druck`
- [[Druck unter einem Flansch, wenn beide drücken]] · `Einspanndruck._druck`
- [[Druckwiderstand unter einem Flansch]] · `Einspanndruck.fall`
- [[Kraft je Länge am Flansch einer eingespannten Stütze]] · `Einspannnaht._stuetze`
- [[Moment in den Nähten der Flansche]] · `Einspannnaht._stuetze`
- [[Moment in einer Fussplatte am Flansch]] · `Plattenbiegung.fall`
- [[Moment unter einer Fussplatte mit Knagge]] · `_moment_schreiben`
- [[Normalkraft je Länge einer Naht ringsum]] · `Einspannnaht._stuetze`
- [[Plastischer Biegewiderstand eines Blechs]] · `Plattenbiegung.fall`
- [[Querkraft je Länge einer Naht]] · `Einspannnaht._stuetze`
- [[Resultierende in einer Kehlnaht]] · `Einspannnaht._stuetze`
- [[Zug der Anker unter Moment und Druck]] · `zug_schreiben`
- [[Zug der Anker, wenn die ganze Platte abhebt]] · `zug_schreiben`
- [[Zug je Anker einer Reihe]] · `Ankerzug.fall`
