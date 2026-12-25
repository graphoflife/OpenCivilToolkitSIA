---
erzeugt: d7760a9749b7
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_holzfuss.py
> die Nachweise für ein Holz auf Beton (SIA 265:2012, SIA 262:2025).
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_holzfuss.py)

## VERANTWORTUNG

Drei Fragen, je mit einem Erfüllungsgrad je Kombination, aus den Bausteinen
eines Holzfusses ([[opencivil.verbindungen.holzfuss|.holzfuss]]):

- ob das Holz den Druck trägt: längs der Faser an seiner Stirn, quer dazu als
  Schwelle;
- ob Mörtel und Beton ihn tragen;
- was V hält und was abhebt: die Reibung oder ein Produkt.

Die Bemessungswerte des Holzes gelten für die Feuchteklasse 1 ohne stossartige
Einwirkung: sie bekommen η = η_w · η_t, die übrigen nicht.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Querkraft und Zug am selben Produkt zählen zusammen, jede mit dem Teil, den sie
braucht. Das ist nie zu günstig; manches Datenblatt lässt mehr zu.


## WAS OFFEN BLEIBT

Eine Kraft, die abhebt, wo nur die Reibung hält.


## EINHEITEN

SI-Basis.

## Inhalt

### Holzfussnachweis

```python
class Holzfussnachweis(Verbindungsnachweis)
```

Ein Nachweis am Fuss: er liest seine Kräfte und ob sie stossartig sind.

#### Holzfussnachweis.ein_teil

```python
def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang
```

#### Holzfussnachweis.am_fuss

```python
def am_fuss(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, fuss: Holzfuss, k: Fusskraefte, stossartig: bool) -> Fallausgang
```

### Holzpressung

```python
class Holzpressung(Holzfussnachweis)
```

Der Druck gegen das, was das Holz dort trägt.

- `THEMA = T('Druck im Holz')`
- `ART = 'Fc'`
- `FELD = 'holzpressung'`

#### Holzpressung.am_fuss

```python
def am_fuss(self, e, p, w, fuss, k, stossartig) -> Fallausgang
```

### Betonpressung

```python
class Betonpressung(Holzfussnachweis)
```

Der Druck gegen das, was Mörtel und Beton tragen.

- `THEMA = T('Druck auf Mörtel und Beton')`
- `ART = 'N'`
- `FELD = 'betonpressung'`

#### Betonpressung.am_fuss

```python
def am_fuss(self, e, p, w, fuss, k, stossartig) -> Fallausgang
```

### Verankerung

```python
class Verankerung(Holzfussnachweis)
```

Was V hält und was abhebt.

- `THEMA = T('Querkraft und Abheben am Holz')`
- `ART = 'V'`
- `FELD = 'holzverankerung'`

#### Verankerung.am_fuss

```python
def am_fuss(self, e, p, w, fuss, k, stossartig) -> Fallausgang
```


## Konstanten

- `NACHWEISE = (Holzpressung, Betonpressung, Verankerung)`

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.nachweis.qa_holz_werte]]
- [[opencivil.verbindungen.holzfuss]]
- [[opencivil.verbindungen.mittel.querdruck]]
- [[opencivil.verbindungen.nachweise]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.holz_beton]]

## Formeln aus diesem Modul

- [[Druckwiderstand eines Holzes auf Beton]] · `Holzpressung.am_fuss`
- [[Druckwiderstand unter einem Holz auf Beton]] · `Betonpressung.am_fuss`
- [[Querkraft und Zug an einem Produkt]] · `Verankerung._produkt`
- [[Reibung unter einem Holz auf Beton]] · `Verankerung._reibung`
