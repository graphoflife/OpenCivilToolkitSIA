---
erzeugt: 9d54b6c6c228
art: modul
tags: [modul]
---
> [!abstract] opencivil/nachweis/bauteilnachweis.py
> ein Nachweis an einem Bauteil, das seine Rechnung selbst führt.
> Paket [[opencivil.nachweis]] · [Quelltext](../../opencivil/nachweis/bauteilnachweis.py)

## VERANTWORTUNG

Fundament, Stützmauer und Verbindung rechnen in einer Prozedur
(`bauteil.rechnung`) und legen dort einen Befund ab; ihre Nachweise lesen
ihn. Was sie dabei gemeinsam haben, steht hier: Kennung, Erfüllungsgrad,
Eingänge – alle Vorgaben, die Kennwerte und der Befund –, Titel und
Abschnitt. Mit einem Grad ([[opencivil.nachweis.bauteilnachweis#Einzelnachweis|Einzelnachweis]]) oder einem je Teil
([[opencivil.nachweis.bauteilnachweis#Bauteilnachweis|Bauteilnachweis]]). Bis 2026-12-22 stand der eine bei der Stützmauer,
der andere beim Fundament.

## Inhalt

### Einzelnachweis

```python
class Einzelnachweis(Nachweis)
```

Ein Nachweis mit einem Grad.

- `FELD: str`
- `REFERENZ = ''`

#### Einzelnachweis.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

#### Einzelnachweis.ergebnis

```python
def ergebnis(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Any) -> Fallausgang
```

### Bauteilnachweis

```python
class Bauteilnachweis(Teilnachweis)
```

Ein Nachweis mit einem Grad je Teil – je Kombination, je Richtung, je Lage.

- `FELD: str = ''`
- `UNBEREIT: str = ''` – Der Satz, wo der Befund nicht bereit ist und darum kein Teil rechnet.

#### Bauteilnachweis.pruefe

```python
def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

#### Bauteilnachweis.vorweg

```python
def vorweg(self, e: Eingaben, p: Protokoll, b: Any) -> Any
```

Was vor den Teilen für alle gilt.

#### Bauteilnachweis.frage_des_teils

```python
def frage_des_teils(self, teil: Any) -> str
```

Eine Frage: die Zusammenfassung zeigt nur den Teil, der entscheidet. Gerechnet wird jeder.

#### Bauteilnachweis.ein_teil

```python
def ein_teil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Any, teil: Any, vorweg: Any) -> Optional[Fallausgang]
```

Ein Teil, mit seiner Herleitung. `None`: in diesem Befund stellt sich
seine Frage nicht – die obere Bewehrung, wo die Fuge nicht klafft –,
und die Zusammenfassung zeigt keine Zeile; die Herleitung sagt warum.


## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]

## Gebraucht von

- [[opencivil.fundament.gemeinsam]]
- [[opencivil.stuetzmauer.baugrund]]
- [[opencivil.stuetzmauer.unbewehrt]]
- [[opencivil.verbindungen.nachweise]]
