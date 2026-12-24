---
erzeugt: b045c68bf1bc
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_druck.py
> die Nachweise, wo Holz auf Holz drückt (SIA 265:2012).
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_druck.py)

## VERANTWORTUNG

Zwei Fragen, je mit einem Erfüllungsgrad je Kombination, aus den Bausteinen
eines Druckstosses ([[opencivil.verbindungen.druckstoss|.druckstoss]]):

- ob jedes der Hölzer den Druck trägt: quer zur Faser nach (11) oder nach dem
  Anhang C, an der Stirn einer Stütze mit dem 0.8-Fachen von f_c,0,d;
- ob ein ausgeklinkter Träger am Auflager die Querkraft trägt, (57) und
  Tabelle 12, und ob die Verstärkung hält, (141).

Die Bemessungswerte der Norm gelten für die Feuchteklasse 1 ohne stossartige
Einwirkung: jeder Widerstand bekommt η = η_w · η_t.


## WAS OFFEN BLEIBT

Eine Kraft, die abhebt; eine Ausklinkung ausserhalb der Grenzen der Tabelle 12;
eine auf der Seite des Auflagers in Laubholz ohne Verstärkung, für das die
Tabelle keine Zahl nennt.


## EINHEITEN

SI-Basis.

## Inhalt

### Druckstossnachweis

```python
class Druckstossnachweis(Verbindungsnachweis)
```

Ein Nachweis in der Fuge: er liest ihre Kraft und ob sie stossartig ist.

#### Druckstossnachweis.ein_teil

```python
def ein_teil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Any, teil: Any, vorweg: Any) -> Fallausgang
```

#### Druckstossnachweis.unter_druck

```python
def unter_druck(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, stoss: Druckstoss, F: float, stossartig: bool) -> Fallausgang
```

#### Druckstossnachweis.sorte

```python
def sorte(self, rolle: str) -> Any
```

### Querdruck

```python
class Querdruck(Druckstossnachweis)
```

Der Druck in der Fuge gegen das, was jedes der Hölzer dort trägt.

- `THEMA = T('Druck zwischen den Hölzern')`
- `ART = 'Fc90'`
- `FELD = 'querdruck'`

#### Querdruck.unter_druck

```python
def unter_druck(self, e, p, w, stoss, F, stossartig) -> Fallausgang
```

### Kerbschub

```python
class Kerbschub(Druckstossnachweis)
```

Der ausgeklinkte Träger am Auflager: sein Rest unter Querkraft und seine Verstärkung.

- `THEMA = T('Querkraft an der Ausklinkung')`
- `ART = 'Fv90'`
- `FELD = 'kerbschub'`

#### Kerbschub.unter_druck

```python
def unter_druck(self, e, p, w, stoss, F, stossartig) -> Fallausgang
```


## Konstanten

- `NACHWEISE = (Querdruck, Kerbschub)` – Alle Nachweise eines Druckstosses, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.material.holz]]
- [[opencivil.nachweis.qa_holz_werte]]
- [[opencivil.verbindungen.druckstoss]]
- [[opencivil.verbindungen.mittel.kerbe]]
- [[opencivil.verbindungen.mittel.querdruck]]
- [[opencivil.verbindungen.nachweise]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.schwelle]]
- [[opencivil.verbindungen.nachweise_versatz]]

## Formeln aus diesem Modul

- [[Abstand der Auflagerkraft zur Ausklinkung]] · `Kerbschub._k_red`
- [[Druckwiderstand einer Stirn auf Holz]] · `Querdruck._stirn`
- [[Minderung an einer Ausklinkung]] · `Kerbschub._k_red`
- [[Querdruckwiderstand einer Kontaktfläche]] · `Querdruck._tabelle`
- [[Querdruckwiderstand nach Anhang C]] · `Querdruck._anhang`
- [[Querzug an einer Ausklinkung]] · `Kerbschub._verstaerkung`
- [[Resthöhe an einer Ausklinkung]] · `Kerbschub.unter_druck`
- [[Schubwiderstand an einer Ausklinkung]] · `Kerbschub._schub`
- [[Wirksame Länge unter Querdruck]] · `Querdruck._anhang`
