---
erzeugt: 697f1e6b15ba
art: modul
tags: [modul]
---
> [!abstract] opencivil/einwirkungen/nutzlast.py
> Nutzlasten in Gebäuden nach SIA 261:2020, Kap. 8.
> Paket [[opencivil.einwirkungen]] · [Quelltext](../../opencivil/einwirkungen/nutzlast.py)

## VERANTWORTUNG

Wie eine Fläche genutzt wird, sagt zweierlei: wie viel auf ihr liegt
([[opencivil.einwirkungen.nutzlast#Nutzung|Nutzung]], Tabelle 8) und mit welchem ψ diese Last neben anderen
zählt ([[opencivil.einwirkungen.nutzlast#Kategorie|Kategorie]], SIA 260:2013, Tabelle 2). Die Nutzung ist feiner:
Wohnraum, Balkon und Treppe haben je ihre Last, und alle drei die ψ der
Wohnflächen.


## NICHT DABEI

Lager- und Fabrikationsflächen haben keinen Tabellenwert (8.2.2), man gibt
ihn von Hand ein. Die Einzellast Q_k steht nur als Hinweis bei der Wahl:
wo sie steht, weiss nur, wer zeichnet. Die Abminderung über mehrere
Geschosse (8.3.3) fehlt; ohne sie liegt man auf der sicheren Seite.

## Inhalt

### Kategorie

```python
class Kategorie(Wahl)
```

Wofür eine Fläche genutzt wird – mit ihren Reduktionsbeiwerten ψ_0, ψ_1 und ψ_2.

- `A = ('A', T('Wohnen'), T('Kategorie A: Wohnräume, Hotelzimmer, Balkone, T…`
- `B = ('B', T('Büro'), T('Kategorie B: Büroflächen'))`
- `C = ('C', T('Versammlung'), T('Kategorie C: Schulen, Restaurants, Säle, S…`
- `D = ('D', T('Verkauf'), T('Kategorie D: Läden und Warenhäuser'))`
- `E = ('E', T('Lager', zusammenhang='nutzung'), T('Kategorie E: Lager, Bibl…`
- `F = ('F', T('Autos'), T('Kategorie F: Fahrzeuge unter 3.5 t, Parkhäuser'))`
- `G = ('G', T('Lastwagen'), T('Kategorie G: Fahrzeuge von 3.5 t bis 16 t'))`
- `H = ('H', T('Dach'), T('Kategorie H: Dächer, die nur für den Unterhalt be…`

#### Kategorie.psi

```python
@property
def psi(self) -> Tuple[float, float, float]
```

### Nutzung

```python
class Nutzung(Wahl)
```

Eine Zeile der Tabelle 8: ihre Flächenlast und die Einzellast, die man dazu prüft.

- `A1 = ('A1', T('Wohnraum'), T('A1: Zimmer, Küchen, Hotel- und Krankenzimmer…`
- `A2 = ('A2', T('Balkon'), T('A2: Balkone'))`
- `A3 = ('A3', T('Treppe'), T('A3: Treppen'))`
- `B = ('B', T('Büro'), T('B: Büroflächen'))`
- `C1 = ('C1', T('mit Tischen'), T('C1: Räume mit Tischen und Stühlen, etwa R…`
- `C2 = ('C2', T('feste Sitze'), T('C2: Säle mit fester Bestuhlung'))`
- `C3 = ('C3', T('Menschen dicht'), T('C3: freie Flächen für viele Leute, Spo…`
- `D = ('D', T('Verkauf'), T('D: Läden und Warenhäuser'))`
- `F = ('F', T('Autos'), T('F: Fahrzeuge unter 3.5 t'))`
- `G = ('G', T('Lastwagen'), T('G: Fahrzeuge von 3.5 t bis 16 t'))`
- `H = ('H', T('Dach'), T('H: Dächer, die nur für den Unterhalt betreten wer…`

#### Nutzung.q

```python
@property
def q(self) -> float
```

Die Flächenlast q_k in kN/m².

#### Nutzung.Q

```python
@property
def Q(self) -> float
```

Die Einzellast Q_k in kN.

#### Nutzung.kategorie

```python
@property
def kategorie(self) -> Kategorie
```

#### Nutzung.einzellast

```python
@property
def einzellast(self) -> str
```

Was neben der Flächenlast zu prüfen bleibt (Tabelle 8, Fussnoten 1, 3 und 4).


## Konstanten

- `SIA_WERTE = 'SIA 261:2020, Tabelle 8'`
- `SIA_LAGER = 'SIA 261:2020, 8.2.2'`
- `SIA_PSI = 'SIA 260:2013, Tabelle 2'`
- `_PSI = {Kategorie.A: (0.7, 0.5, 0.3), Kategorie.B: (0.7, 0.5, 0.3), Kategori…` – Je Kategorie ψ_0, ψ_1 und ψ_2 (SIA 260:2013, Tabelle 2).
- `_WERTE = {Nutzung.A1: (2.0, 2.0), Nutzung.A2: (3.0, 2.0), Nutzung.A3: (4.0, 2.…` – Je Nutzung q_k in kN/m² und Q_k in kN (SIA 261:2020, Tabelle 8).

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]

## Gebraucht von

- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.projekt.aus_schnee_wind]]
- [[opencivil.projekt.einwirkungen]]
- [[opencivil.web.falldaten]]
- [[opencivil.web.schneewinddaten]]
