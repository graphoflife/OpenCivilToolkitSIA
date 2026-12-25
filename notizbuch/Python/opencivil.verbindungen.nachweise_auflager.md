---
erzeugt: 14af52db0c16
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_auflager.py
> die Nachweise am Auflager eines Stahlträgers auf Beton.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_auflager.py)

## VERANTWORTUNG

Drei Fragen, je mit einem Erfüllungsgrad je Kombination, aus den Bausteinen
des Auflagers ([[opencivil.verbindungen.auflager|.auflager]]):

- ob Mörtel und Beton unter der Lagerplatte die Auflagerkraft tragen;
- ob der Steg des Trägers sie einleitet, ohne zu fliessen und ohne
  auszuweichen (SIA 263:2013, 4.6.2 und 4.6.3);
- ob die Reibung eine Kraft längs des Trägers hält.


## WAS OFFEN BLEIBT

Ein Träger, der abhebt: das braucht Anker im Beton.


## EINHEITEN

SI-Basis.

## Inhalt

### Auflagerdruck

```python
class Auflagerdruck(Verbindungsnachweis)
```

Die Auflagerkraft gegen das, was Mörtel und Beton unter der Platte tragen.

- `THEMA = T('Druck unter der Lagerplatte')`
- `ART = 'N'`
- `FELD = 'auflagerdruck'`

#### Auflagerdruck.fall

```python
def fall(self, e, p, w, b, wirkung: Auflagerkraefte) -> Fallausgang
```

### Stegeinleitung

```python
class Stegeinleitung(Verbindungsnachweis)
```

Die Auflagerkraft gegen das, was der Steg ohne Rippen einleitet.

- `THEMA = T('Steg über dem Auflager')`
- `ART = 'Fcw'`
- `FELD = 'stegeinleitung'`

#### Stegeinleitung.fall

```python
def fall(self, e, p, w, b, wirkung: Auflagerkraefte) -> Fallausgang
```

### Auflagerreibung

```python
class Auflagerreibung(Verbindungsnachweis)
```

Eine Kraft längs des Trägers gegen die Reibung unter der Lagerplatte.

- `THEMA = T('Kraft längs des Trägers')`
- `ART = 'V'`
- `FELD = 'auflagerreibung'`

#### Auflagerreibung.fall

```python
def fall(self, e, p, w, b, wirkung: Auflagerkraefte) -> Fallausgang
```


## Konstanten

- `NACHWEISE = (Auflagerdruck, Stegeinleitung, Auflagerreibung)`

## Braucht

- [[opencivil.core.nachweis]]
- [[opencivil.core.sprache]]
- [[opencivil.verbindungen.auflager]]
- [[opencivil.verbindungen.nachweise]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.stahlauflager]]

## Formeln aus diesem Modul

- [[Druckwiderstand unter einer Lagerplatte]] · `Auflagerdruck.fall`
- [[Reibung unter einer Lagerplatte]] · `Auflagerreibung.fall`
