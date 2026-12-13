---
erzeugt: ded0c2187200
art: modul
tags: [modul]
---
> [!abstract] opencivil/decke/lasten.py
> die Lasten eines Lastfalls auf den Streifen.
> Paket [[opencivil.decke]] · [Quelltext](../../opencivil/decke/lasten.py)

## VERANTWORTUNG

Aus den Lasten eines Lastfalls, was jeder Streifen trägt: eine Last je
Länge längs seiner Achse, genau integriert über seine Breite. Je Stelle geht
der Anteil seiner Richtung in ihn ([[opencivil.decke.aufteilung|aufteilung]]) –
liegt die Stelle in einem Träger derselben Richtung, in diesen.


## FLÄCHEN

Alles wird zu Flächen mit gleichmässiger Last: eine Flächenlast auf ihrem
Vieleck oder ihrer Platte, das Eigengewicht auf jeder Platte
([[opencivil.decke.lasten#flaechen|flaechen]], auch für die FEM), eine Einzellast auf ihrer
Verteilfläche `lx × ly` und eine Linienlast auf einem Band von
[[opencivil.decke.lasten#Konstanten|LINIENBREITE]] – ebenso der Steg eines Trägers mit Höhe im
Eigengewicht ([[opencivil.decke.lasten#stege|stege]]). Eine Fläche wird in konvexe Stücke zerlegt,
mit den Stücken der Platten geschnitten, mit dem Band jedes Streifens und
seinen Anteilen. Ein konvexes Stück ist quer zur Achse linear breit
([[opencivil.decke.geometrie#breite|breite]]): die Last darauf ist eine
lineare Last je Länge, ohne Näherung.


## LINIENLASTEN

Eine Linienlast liegt auf einem Band von 1 mm. Wo die Linie im Innern liegt,
je zur Hälfte zu beiden Seiten – auf einer Grenze zwischen zwei Streifen
trägt also jeder die Hälfte, keiner das Doppelte. Liegt sie auf dem Rand
einer Platte, ganz auf der Seite der Platte. Ein Millimeter verschiebt
nichts, was man in den Ergebnissen sähe.


## WAS DANEBEN LIEGT

Was ausserhalb der Platten liegt, trägt nichts; die Summe steht in
[[opencivil.decke.lasten#Belastung|Belastung.daneben]], und eine Meldung nennt die Last.

## Inhalt

### kn

```python
def kn(F: float) -> str
```

Eine Kraft in N als Zahl in kN fuer eine Meldung: drei gueltige Stellen,
nie mit Exponent – «80», «0.25», «1500», nicht «1.5e+03» wie bis
2026-11-20.

### Belastung

```python
@dataclass
class Belastung
```

Je Streifen seine Lasten, in `s = p·n` seiner Richtung – und die Summen.

- `je_streifen: Dict[str, List[Teillast]] = field(default_factory=dict)`
- `summe: float = 0.0` – Alle Lasten zusammen, in N.
- `daneben: float = 0.0` – Was davon neben den Platten liegt, in N.
- `meldungen: List[Meldung] = field(default_factory=list)`

#### Belastung.hinzu

```python
def hinzu(self, name: str, last: Teillast) -> None
```

### kombiniert

```python
def kombiniert(belastungen: Dict[str, Belastung], kombination: Kombination) -> Belastung
```

Eine Kombination: jede Last ihres Lastfalls mal dessen Beiwert – alles ist linear.

### belasten

```python
def belasten(decke: Decke, zerlegung: Zerlegung, aufteilungen: Aufteilungen, lastfall: Lastfall) -> Belastung
```

Die Lasten des Lastfalls auf den Streifen.

### Flaeche

```python
class Flaeche(NamedTuple)
```

Eine Fläche mit gleichmässiger Last `q` in N/m² – `platte`: sie ist die ganze Platte dieses Namens.

- `name: str`
- `ecken: List[Punkt]`
- `q: float`
- `platte: str = ''`

### flaechen

```python
def flaechen(decke: Decke, lastfall: Lastfall, meldungen: List[Meldung]) -> List[Flaeche]
```

Die Flächen des Lastfalls mit ihrer Last in N/m² – ohne die Linienlasten.

### stege

```python
def stege(decke: Decke) -> List[Linienlast]
```

Das Gewicht der Stege im Eigengewicht: je Träger mit Höhe `h_T` eine
Linienlast `ρ·g·b·h_T` längs seiner Achse – mit der Wichte der Platte,
in der das Stück liegt; auf der Fuge zweier Platten die erste. Neben den
Platten wiegt er nichts: dort gibt es keinen Beton, dessen Wichte zählte.

### linienband

```python
def linienband(a: Punkt, b: Punkt, platten: Sequence[Sequence[Punkt]]) -> List[List[Punkt]]
```

Das Band einer Linienlast, in Stücken: wo die Linie im Innern liegt,
beidseits je halb so breit; wo eine Seite ausserhalb aller Platten
liegt, ganz auf der anderen.

### _verteilen

```python
def _verteilen(heraus: Belastung, zerlegung: Zerlegung, aufteilungen: Aufteilungen, g: int, stueck: Sequence[Punkt], q: float) -> None
```

Ein konvexes Stück mit `q` in N/m², auf einer Platte der Gruppe `g`, auf die Streifen beider Richtungen.

### _zuordnen

```python
def _zuordnen(heraus: Belastung, zerlegung: Zerlegung, streifen: Streifen, last: Streckenlast) -> None
```

In den Feldstreifen – oder, wo er in einem Träger seiner Richtung liegt, in diesen.


## Konstanten

- `LINIENBREITE = 0.001` – Wie breit das Band einer Linienlast ist, in m.
- `DANEBEN = 1e-09` – Unter diesem Anteil der Last gilt eine Last als ganz auf den Platten.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.decke.aufteilung]]
- [[opencivil.decke.durchlauftraeger]]
- [[opencivil.decke.geometrie]]
- [[opencivil.decke.modell]]
- [[opencivil.decke.streifen]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.decke.fem.belastung]]
- [[opencivil.decke.fem.rechnung]]
- [[opencivil.decke.herleitung]]
- [[opencivil.decke.rechnung]]
