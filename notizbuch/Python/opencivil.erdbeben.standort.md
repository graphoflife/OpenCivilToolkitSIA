---
erzeugt: 25747b2590a0
art: modul
tags: [modul]
---
> [!abstract] opencivil/erdbeben/standort.py
> der Standort im Erdbeben nach SIA 261:2020, 16.2 und 16.3.
> Paket [[opencivil.erdbeben]] · [Quelltext](../../opencivil/erdbeben/standort.py)

## VERANTWORTUNG

Zone, Baugrundklasse und Bauwerksklasse: die drei Wahlen, ihre Zahlen aus
der Norm und wie sie in eine Herleitung gehen ([[opencivil.erdbeben.standort#Standort.schreiben|Standort.schreiben]])
– einmal fuer alle, die mit dem Erdbeben rechnen: das Gebaeude nach dem
Ersatzkraftverfahren ([[opencivil.erdbeben.ersatzkraft|.ersatzkraft]]), die Boeschung
([[opencivil.boeschung.erdbeben]]) und die Querlast einer Wand aus
Mauerwerk ([[opencivil.mauerwerk.querlast]]). Boeschung und Wand
brauchen davon dasselbe Produkt gamma_f * a_gd * S
([[opencivil.erdbeben.standort#Standort.beschleunigung|Standort.beschleunigung]]), das Gebaeude dazu die Eckperioden des
Spektrums ([[opencivil.erdbeben.standort#Baugrundklasse.werte|Baugrundklasse.werte]]).

Bis 2026-12-11 standen die Wahlen im Ersatzkraftverfahren, und jede der
drei Rechnungen schrieb a_gd, S und gamma_f selbst ins Protokoll – die
Wand mit eigenen Verweisen und ohne die Wahl im Titel.


## QUELLE

SIA 261:2020, 16.2.1.2 (a_gd je Zone), 16.2.2 mit Tabelle 24 (die
Baugrundklassen, S und die Eckperioden) und 16.3 mit Tabelle 25 (die
Bauwerksklassen und ihr gamma_f fuer die Tragsicherheit).

## Inhalt

### Erdbebenzone

```python
class Erdbebenzone(Wahl)
```

Die Zone des Standorts (16.2.1) – sie gibt die Bodenbeschleunigung a_gd.

- `Z1A = 'Z1a'`
- `Z1B = 'Z1b'`
- `Z2 = 'Z2'`
- `Z3A = 'Z3a'`
- `Z3B = 'Z3b'`

#### Erdbebenzone.a_gd

```python
@property
def a_gd(self) -> float
```

Der Bemessungswert der Bodenbeschleunigung in m/s² (16.2.1.2).

#### Erdbebenzone.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Spektrumwerte

```python
@dataclass(frozen=True)
class Spektrumwerte
```

Was eine Baugrundklasse dem Spektrum gibt (Tabelle 24): S, und T_B, T_C, T_D in s.

- `S: float`
- `T_B: float`
- `T_C: float`
- `T_D: float`

### Baugrundklasse

```python
class Baugrundklasse(Wahl)
```

Die Klasse des Baugrunds (16.2.2, Tabelle 24). Klasse F gibt es hier
nicht: dort braucht es eine spektrale Standortstudie (16.2.2.2).

- `A = ('A', None, T('Fels, darüber höchstens 5 m Lockergestein'))`
- `B = ('B', None, T('sehr dichter Kies oder Sand, sehr steifer Ton – einige…`
- `C = ('C', None, T('dichter bis mitteldichter Kies oder Sand, steifer Ton …`
- `D = ('D', None, T('lockere bis mitteldichte oder weiche bis steife Ablage…`
- `E = ('E', None, T('5 bis 20 m Lockergestein wie C oder D über steiferem G…`

#### Baugrundklasse.werte

```python
@property
def werte(self) -> Spektrumwerte
```

### Bauwerksklasse

```python
class Bauwerksklasse(Wahl)
```

Die Bauwerksklasse (16.3, Tabelle 25) – sie gibt den Bedeutungsbeiwert gamma_f.

- `I = ('I', None, T('Wohn-, Büro- und Gewerbebauten, Industrie, Parkhäuser …`
- `II = ('II', None, T('grössere Gebäude, viele Personen, Schulen, Spitäler o…`
- `III = ('III', None, T('lebenswichtige Infrastruktur: Akutspitäler, Feuerweh…`

#### Bauwerksklasse.gamma_f

```python
@property
def gamma_f(self) -> float
```

Der Bedeutungsbeiwert fuer die Tragsicherheit.

### Standort

```python
@dataclass(frozen=True)
class Standort
```

Was am Standort eines Bauwerks im Erdbeben gewaehlt ist – die Zahlen geben die Wahlen.

- `zone: Erdbebenzone`
- `baugrund: Baugrundklasse`
- `bauwerksklasse: Bauwerksklasse`

#### Standort.beschleunigung

```python
@property
def beschleunigung(self) -> float
```

gamma_f * a_gd * S in m/s² – der Teil der Ersatzkraft, den der Standort gibt.

#### Standort.schreiben

```python
def schreiben(self, p: Protokoll, zw: Zwischenwerte, vorsilbe: str='') -> Dict[str, Wert]
```

a_gd, S und gamma_f als Werte ins Protokoll, je mit der Wahl, die sie
gibt, und ihrer Stelle in der Norm – fuer die Formel, die sie
braucht, unter `a_gd`, `S` und `gamma_f`. `vorsilbe` haelt
ihre Namen auseinander, wo eine Rechnung mehr als einen Standort
schreibt, etwa je Querlast einer Wand.


## Konstanten

- `SIA = 'SIA 261:2020'`
- `ZIFFER_ZONE = f'{SIA}, 16.2.1.2'`
- `ZIFFER_BAUGRUND = f'{SIA}, 16.2.2, Tabelle 24'`
- `ZIFFER_BWK = f'{SIA}, 16.3, Tabelle 25'`
- `_A_GD = {Erdbebenzone.Z1A: 0.6, Erdbebenzone.Z1B: 0.8, Erdbebenzone.Z2: 1.0, …`
- `_SPEKTRUM = {Baugrundklasse.A: Spektrumwerte(1.0, 0.07, 0.25, 2.0), Baugrundklass…`

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.boeschung.erdbeben]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.mauerwerk.modell]]
- [[opencivil.mauerwerk.querlast]]
- [[opencivil.projekt.erdbeben]]
- [[opencivil.web.erdbebendaten]]
