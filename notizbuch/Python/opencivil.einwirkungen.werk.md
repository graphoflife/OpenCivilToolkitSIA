---
erzeugt: af89f433dd0d
art: modul
tags: [modul]
---
> [!abstract] opencivil/einwirkungen/werk.py
> ein Gebäude mit seinen Lasten im Rechenwerk.
> Paket [[opencivil.einwirkungen]] · [Quelltext](../../opencivil/einwirkungen/werk.py)

## VERANTWORTUNG

Was ein Gebäude im Rechenwerk anmeldet: seine Zahlen ([[opencivil.einwirkungen.werk#Konstanten|VORGABEN]]) –
in der Maske die Kacheln «Ort», «Gebäude», «Dach», «Höhensprung» und «Wind»,
in der Herleitung je ein Kasten – und die beiden Prozeduren, die daraus
Schnee ([[opencivil.einwirkungen.schnee#rechne|rechne]]) und Wind
([[opencivil.einwirkungen.wind#rechne|rechne]]) rechnen und aufschreiben
([[opencivil.einwirkungen.herleitung|herleitung]], [[opencivil.einwirkungen.windherleitung|windherleitung]]).


## DAS ERGEBNIS

Je ein Befund ([[opencivil.einwirkungen.schnee#Schneebefund|Schneebefund]],
[[opencivil.einwirkungen.wind#Windbefund|Windbefund]]) kommt in die Lösung; die
Zeichnung liest ihn dort. Unter dem Gebäude stehen seine Lasten als
Kennzahlen, charakteristisch, dazu die Reduktionsbeiwerte ψ des Schnees –
einen Nachweis führt die App nicht.


## ERST PRÜFEN, DANN RECHNEN

Wie beim Erddruck steht schon beim Bauen fest, ob das Gebäude rechnet und
welche Kennzahlen es gibt ([[opencivil.einwirkungen.werk#Lastgebaeude.vorab|Lastgebaeude.vorab]]): den Überhang am
Dachrand gibt es nur über 800 m, das Dreieck nur am Höhensprung, den Wind
nur, wo er gewählt ist.

## Inhalt

### _dach

```python
def _dach(dachform: Dachform) -> Tuple[Feld, ...]
```

Die Neigungen nach der Form und, wie viel Wärme durch das Dach geht.

### _gebaeude

```python
def _gebaeude(wind: Windrechnen) -> Tuple[Feld, ...]
```

Der Grundriss; wie hoch es ist, zählt nur für den Wind.

### Schneerechnung

```python
class Schneerechnung(Kennzahlprozedur)
```

Die Schneelast gerechnet und aufgeschrieben. Ihre Kennzahlen stehen
unter derselben Kennung in der Herleitung; welche es gibt, sagt der
`befund`, den das Bauen schon gerechnet hat ([[opencivil.einwirkungen.werk#Lastgebaeude.vorab|Lastgebaeude.vorab]]).

#### Schneerechnung.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

### Windrechnung

```python
class Windrechnung(Kennzahlprozedur)
```

Die Windlast gerechnet und aufgeschrieben, mit dem Staudruck und den Kräften als Kennzahlen.

#### Windrechnung.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

### Lastgebaeude

```python
class Lastgebaeude(Rechenobjekt)
```

Ein Gebäude an seinem Ort, fertig für das Rechenwerk.

- `WAS = T('Gebäude')`

#### Lastgebaeude.abschnitt

```python
def abschnitt(self) -> Abschnitt
```

#### Lastgebaeude.vorab

```python
def vorab(self, werk: Rechenwerk) -> List[Meldung]
```

Was Schnee und Wind zu sagen haben, mit den Zahlen des Rechenwerks
gerechnet, aber ohne Herleitung. Danach steht fest, was rechnet
([[opencivil.einwirkungen.werk#Lastgebaeude|rechnungen]]). Erst wenn das Gebäude im Werk steht
([[opencivil.einwirkungen.werk#Lastgebaeude|ins_rechenwerk]]).

#### Lastgebaeude.schnee_aus

```python
def schnee_aus(self, g: Callable[[str], Groesse]) -> Schneebefund
```

Die Schneelast aus den Zahlen `g(kurzname)`, wie das Rechenwerk sie liefert.

#### Lastgebaeude.wind_aus

```python
def wind_aus(self, g: Callable[[str], Groesse]) -> Windbefund
```

Die Windlast aus den Zahlen `g(kurzname)`, wie das Rechenwerk sie liefert.

### befunde_von

```python
def befunde_von(loesung: Any, gebaeude: Lastgebaeude) -> Tuple[Optional[Schneebefund], Optional[Windbefund]]
```

Schnee und Wind eines Gebäudes in einer Lösung – None, was dort nicht gerechnet ist.


## Konstanten

- `THEMA = T('Schnee und Wind')` – Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
- `NEIGUNGEN = {Dachform.FLACH: (), Dachform.SATTEL: (_neigung('alpha_1', '\\alpha_1…` – Je Form des Dachs die Felder seiner Neigung, von links nach rechts.
- `VORGABEN = (Gruppe(T('Ort'), lambda: (Feld('H_M', 'H_M', M, T('Meereshöhe des St…` – Die Zahlen eines Gebäudes, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung ([[opencivil.core.vorgaben]]) – je nur, was nach den Wahlen gilt.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.einwirkungen.herleitung]]
- [[opencivil.einwirkungen.schnee]]
- [[opencivil.einwirkungen.wind]]
- [[opencivil.einwirkungen.windherleitung]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.projekt.aufbau.aus_schnee_wind]]
- [[opencivil.projekt.aufbau.schnee_wind]]
- [[opencivil.projekt.schnee_wind]]
- [[opencivil.web.schneewinddaten]]
