---
erzeugt: 53e7466ca256
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_knotenblech.py
> ein Knotenblech unter Druck.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_knotenblech.py)

## VERANTWORTUNG

Zwischen seiner Naht und dem Anfang des Stabs steht ein Knotenblech frei. Unter
Druck knickt dort der Streifen, auf den sich die Kraft ausbreitet (`b_eff`).


## NACH VORGABE, NICHT NACHGESCHLAGEN

Die SIA 263 nennt für ein Knotenblech keine Knicklänge. Hier ist es das
1.2-Fache des freien Stücks in der Achse des Stabs: das Blech hängt nur an einem
Rand, und das Ende des Stabs kann quer ausweichen. Den Beiwert und den Streifen
gibt der Vergleich mit Versuchen bei Dowswell, «Effective Length Factors for
Gusset Plate Buckling», Engineering Journal 43 (2006), S. 91–102: für ein Blech
an einem Rand trägt er im Mittel das 2.4-Fache des Gerechneten.

Der Vergleich gilt nur für mittige Stäbe. Liegt der Stab auf einer Seite des
Blechs, biegt er es quer: dann bleibt der Nachweis offen.


## EINHEITEN

SI-Basis.

## Inhalt

### Blechknicken

```python
class Blechknicken(Verbindungsnachweis)
```

Der Streifen des Blechs zwischen Naht und Stab, wenn der Stab drückt.

- `THEMA = T('Knicken des Knotenblechs')`
- `ART = 'Kn'`
- `FELD = 'blechknicken'`

#### Blechknicken.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```


## Konstanten

- `KNICKBEIWERT = 1.2` – Die Knicklänge als Vielfaches des freien Stücks – siehe Dateikopf.

## Braucht

- [[opencivil.core.nachweis]]
- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.mittel.blechknicken]]
- [[opencivil.verbindungen.nachweise]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.nachweise_frei]]

## Formeln aus diesem Modul

- [[Druckspannung in einem Knotenblech]] · `Blechknicken.fall`
- [[Knicklänge eines Knotenblechs]] · `Blechknicken.fall`
