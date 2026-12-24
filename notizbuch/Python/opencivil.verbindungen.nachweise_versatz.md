---
erzeugt: 429404611cad
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_versatz.py
> die Nachweise eines Versatzes (SIA 265:2012, 6.9.2).
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_versatz.py)

## VERANTWORTUNG

Zwei Fragen, je mit einem Erfüllungsgrad je Kombination, aus der Geometrie von
[[opencivil.verbindungen.mittel.versatz|.mittel.versatz]]:

- ob das Holz den Druck trägt, an der Stirn des Einschnitts (115) und unter der
  ganzen Strebe (116);
- ob der Gurt hält: sein Vorholz auf Abscheren (114) und sein Rest neben dem
  Einschnitt auf den Zug, den die Strebe in ihn bringt.

Die Norm gibt Mindestmasse an; hier stehen dieselben Gleichungen nach der Kraft
aufgelöst.


## EINHEITEN

SI-Basis.

## Inhalt

### Versatzdruck

```python
class Versatzdruck(Druckstossnachweis)
```

Der Druck der Strebe gegen das, was die Hölzer unter ihrem Winkel zur Faser tragen.

- `THEMA = T('Druck am Versatz')`
- `ART = 'Fca'`
- `FELD = 'versatzdruck'`

#### Versatzdruck.unter_druck

```python
def unter_druck(self, e, p, w, stoss, F, stossartig) -> Fallausgang
```

### Versatzgurt

```python
class Versatzgurt(Druckstossnachweis)
```

Der Gurt am Einschnitt: sein Vorholz und sein Restquerschnitt.

- `THEMA = T('Gurt am Versatz')`
- `ART = 'Fva'`
- `FELD = 'versatzgurt'`

#### Versatzgurt.unter_druck

```python
def unter_druck(self, e, p, w, stoss, F, stossartig) -> Fallausgang
```

#### Versatzgurt._rest

```python
@staticmethod
def _rest(e: Eingaben, p: Protokoll, w: Zwischenwerte, v: Versatz, kraft: Wert, eta: Wert) -> Vergleich
```

Der Zug im Gurt greift in seiner Achse an, der Rest liegt tiefer: das biegt ihn.


## Konstanten

- `NACHWEISE = (Versatzdruck, Versatzgurt)` – Alle Nachweise eines Versatzes, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.holzbau.gleichungen]]
- [[opencivil.material.holz]]
- [[opencivil.nachweis.qa_holz_werte]]
- [[opencivil.verbindungen.mittel.versatz]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_druck]]
- [[opencivil.verbindungen.nachweise_holz]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.versatz]]

## Formeln aus diesem Modul

- [[Biegewiderstand eines Restquerschnitts aus Holz]] · `Versatzgurt._rest`
- [[Druckfestigkeit eines schiefen Stosses aus Holz]] · `Versatzdruck._schief`
- [[Moment im Rest eines Gurts]] · `Versatzgurt._rest`
- [[Resthöhe unter einem Versatz]] · `Versatzgurt._rest`
- [[Scherlänge vor einem doppelten Versatz]] · `Versatzgurt._vorholz`
- [[Scherlänge vor einem einfachen Versatz]] · `Versatzgurt._vorholz`
- [[Tiefe eines doppelten Versatzes]] · `Versatzdruck._tiefe`
- [[Widerstand der Stirn eines Versatzes]] · `Versatzdruck.unter_druck`
- [[Widerstand des Vorholzes eines Versatzes]] · `Versatzgurt._vorholz`
- [[Widerstand unter der Strebe eines Versatzes]] · `Versatzdruck.unter_druck`
- [[Widerstandsmoment im Rest eines Gurts]] · `Versatzgurt._rest`
- [[Winkel an der Stirn eines doppelten Versatzes]] · `Versatzdruck.unter_druck`
- [[Winkel an der Stirn eines einfachen Versatzes]] · `Versatzdruck.unter_druck`
- [[Zug im Gurt eines Versatzes]] · `Versatzgurt._rest`
- [[Zugwiderstand im Rest eines Gurts]] · `Versatzgurt._rest`
