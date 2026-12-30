---
erzeugt: 0a515279a8c7
art: modul
tags: [modul]
---
> [!abstract] opencivil/einwirkungen/wind.py
> die Windlast nach SIA 261:2020, Kap. 6.
> Paket [[opencivil.einwirkungen]] · [Quelltext](../../opencivil/einwirkungen/wind.py)

## VERANTWORTUNG

Aus dem Ort ([[opencivil.einwirkungen.wind#Windort|Windort]]) und dem Gebäude der Staudruck q_p am höchsten
Punkt; mit den Beiwerten einer Tabelle des Anhangs C
([[opencivil.einwirkungen.windbeiwerte|.windbeiwerte]]) daraus je Windrichtung der Druck auf jede Fläche,
aussen und innen, und die Kräfte auf das ganze Gebäude ([[opencivil.einwirkungen.wind#rechne|rechne]]).


## QUELLE

SIA 261:2020, am Seitenbild gelesen (S. 29 bis 33): Gl. (11) bis (15),
Tabelle 4; q_p gilt über die ganze Höhe (6.2.2.3); c_red nach 6.3.2 und
6.3.3, c_d nach 6.3.5. Figur 9 gibt c_red nur als Kurven: [[opencivil.einwirkungen.wind#Konstanten|KURVEN]]
ist im Bild ausgemessen, auf etwa 0.003 genau, dazwischen gilt die Gerade
– über β im Logarithmus. Die ψ aus SIA 260:2013, Tabelle 2.


## VORZEICHEN

Druck drückt auf die Fläche und ist positiv, Sog zieht und ist negativ
(6.2.2.5); innen ebenso, gegen die Innenseite. Aussen weniger innen ist,
was auf die Wand wirkt. Q_1 wirkt quer zum First nach rechts, Q_2 längs
nach vorn, Q_3 nach unten.


## EINHEITEN

Längen in m, Winkel in Grad, Drücke in kN/m², Kräfte in kN.

## Inhalt

### Windrechnen

```python
class Windrechnen(Wahl)
```

Ob zum Gebäude auch die Windlast gerechnet wird.

- `MIT = ('mit', T('mit', zusammenhang='wind'), T('Staudruck, Drücke je Fläche…`
- `OHNE = ('ohne', T('ohne', zusammenhang='wind'), T('Nur die Schneelast'))`

### Staudruck

```python
class Staudruck(Wahl)
```

Der Referenzwert q_p0 aus der Karte des Anhangs E, in kN/m².

- `Q09 = ('0.9', '0.9')`
- `Q11 = ('1.1', '1.1')`
- `Q13 = ('1.3', '1.3')`
- `EIGEN = ('eigen', T('anderer', zusammenhang='staudruck'), T('Selbst eingeben …`

### Gelaende

```python
class Gelaende(Wahl)
```

Die Geländekategorie: wie rauh der Boden rundherum ist (Tabelle 4).

- `SEE = ('II', 'II', T('Am Ufer eines Sees'))`
- `EBENE = ('IIa', 'IIa', T('In einer grossen Ebene'))`
- `LAND = ('III', 'III', T('In Ortschaften und im freien Feld'))`
- `STADT = ('IV', 'IV', T('Mitten in einem grossen Stadtgebiet'))`

#### Gelaende.z_g

```python
@property
def z_g(self) -> float
```

Die Gradientenhöhe in m.

#### Gelaende.alpha_r

```python
@property
def alpha_r(self) -> float
```

Der Exponent der Bodenrauigkeit.

#### Gelaende.z_min

```python
@property
def z_min(self) -> float
```

Darunter bleibt der Staudruck gleich, in m.

### Undichtheit

```python
class Undichtheit(Wahl)
```

Wo Luft in das Gebäude drückt oder aus ihm zieht – danach richtet sich der Innendruck.

- `GLEICH = ('glm', T('überall gleich'), T('Keine Wand ist deutlich undichter als…`
- `LINKS = ('A', T('links'), T('Tore oder Öffnungen vor allem in der Wand links'…`
- `RECHTS = ('B', T('rechts'), T('Tore oder Öffnungen vor allem in der Wand recht…`
- `HINTEN = ('C', T('hinten'), T('Tore oder Öffnungen vor allem im Giebel hinten'…`
- `VORN = ('D', T('vorn'), T('Tore oder Öffnungen vor allem im Giebel vorn'))`

### _form

```python
def _form(nummer: int) -> Tuple[str, str, str]
```

Die Stellung einer Tabelle: ihre Nummer, dazu im Titel, für welche Form sie gilt.

### Beiwertwahl

```python
class Beiwertwahl(Wahl)
```

Aus welcher Tabelle des Anhangs C die Beiwerte kommen.

- `NAECHSTE = ('naechste', T('die nächste'), T('Die Tabelle, deren Form dem Gebäude…`
- `T31 = _form(31)`
- `T32 = _form(32)`
- `T33 = _form(33)`
- `T34 = _form(34)`
- `T35 = _form(35)`
- `T36 = _form(36)`
- `T37 = _form(37)`
- `T38 = _form(38)`
- `T39 = _form(39)`
- `T40 = _form(40)`
- `T41 = _form(41)`

### Windort

```python
@dataclass(frozen=True)
class Windort
```

Was der Wind am Standort findet.

- `q_p0: float` – Der Referenzwert des Staudrucks, in kN/m².
- `gelaende: Gelaende = Gelaende.LAND`

### Windbild

```python
@dataclass(frozen=True)
class Windbild
```

Der Wind aus einer Richtung.

- `beiwerte: Beiwerte`
- `q_e: Dict[str, Paar]` – Aussendruck je Fläche und Randstreifen, in kN/m².
- `q_i: Paar` – Innendruck, je nachdem, wo das Gebäude undicht ist.
- `c_red: float` – Für Q_1 und Q_2; Q_3 wirkt auf das Dach, dort ist er 1.0.
- `Q: Tuple[float, float, float]` – Q_1, Q_2 und Q_3, in kN.

#### Windbild.phi

```python
@property
def phi(self) -> float
```

#### Windbild.netto

```python
def netto(self, flaeche: str) -> Paar
```

Aussen weniger innen: der grösste und der kleinste Druck auf eine Fläche.

### Windbefund

```python
@dataclass(frozen=True)
class Windbefund
```

Was die Rechnung fand – ohne Bilder, wo eine Meldung sie anhält.

- `ort: Windort`
- `dach: Dach`
- `h: float`
- `c_d: float`
- `undichtheit: Undichtheit`
- `meldungen: Tuple[Meldung, ...] = ()`
- `c_h: float = 0.0`
- `q_p: float = 0.0`
- `tabelle: Optional[Tabelle] = None` – Wie sie zum Gebäude steht, siehe [[opencivil.einwirkungen.windbeiwerte#Tabelle.fuer|fuer]].
- `bilder: Tuple[Windbild, ...] = ()`

#### Windbefund.gerechnet

```python
@property
def gerechnet(self) -> bool
```

#### Windbefund.A_ref

```python
@property
def A_ref(self) -> Tuple[float, float, float]
```

Die Bezugsflächen von Q_1, Q_2 und Q_3, in m².

#### Windbefund.groesste

```python
def groesste(self, i: int) -> Windbild
```

Bei welchem Wind die Kraft Q_i, `i` ab null, am grössten ist.

### profil

```python
def profil(gelaende: Gelaende, z: float) -> Tuple[Gelaende, float]
```

Welches Profil in der Höhe `z` gilt und für welche Höhe man es liest.

### c_h

```python
def c_h(gelaende: Gelaende, z: float) -> float
```

Der Profilbeiwert in der Höhe `z` (Gl. (12)).

### _zwischen

```python
def _zwischen(punkte: Tuple[Tuple[float, float], ...], x: float) -> float
```

Geradlinig zwischen den Punkten, ausserhalb der Wert am Ende.

### c_red

```python
def c_red(h: float, breite: float) -> float
```

Der Reduktionsfaktor eines Gebäudes, das quer zum Wind `breite` lang ist (Figur 9).

### c_red_bei

```python
def c_red_bei(phi: float, dach: Dach, h: float) -> float
```

Längs einer Achse zählt die Wand, die der Wind trifft; von 15° an der
ungünstigere Wert der beiden (6.3.3).

### bezugsflaechen

```python
def bezugsflaechen(dach: Dach, h: float) -> Tuple[float, float, float]
```

b · h, der Giebel und der Grundriss; am Giebel fehlt, was neben dem Dach frei ist.

### neigungen

```python
def neigungen(dach: Dach) -> Tuple[float, float]
```

Wie steil das Dach links steigt und rechts fällt, wie bei [[opencivil.einwirkungen.windbeiwerte#Tabelle|Tabelle]].

### rechne

```python
def rechne(ort: Windort, dach: Dach, h: float, c_d: float=1.0, undichtheit: Undichtheit=Undichtheit.GLEICH, wahl: Beiwertwahl=Beiwertwahl.NAECHSTE) -> Windbefund
```

Drücke und Kräfte je Windrichtung – oder, warum es keine gibt.

### c_d_ist_eins

```python
def c_d_ist_eins(dach: Dach, h: float) -> bool
```

Ob 6.3.5 für ein Gebäude mit Wänden oder Rahmen c_d = 1.0 gibt, in beiden Richtungen.

### _hinweise

```python
def _hinweise(dach: Dach, h: float, c_d: float, tabelle: Tabelle) -> List[Meldung]
```

Wo die Tabelle nicht gut passt, und wo c_d nicht 1.0 sein darf.


## Konstanten

- `SIA_STAUDRUCK = f'{SIA}, 6.2.1.1, Gl. (11)'`
- `SIA_PROFIL = f'{SIA}, 6.2.1.2, Gl. (12), Tabelle 4'`
- `SIA_WINDKARTE = 'SIA 261:2020, Anhang E'`
- `SIA_DRUCK = f'{SIA}, 6.2.2.1, Gl. (13)'`
- `SIA_HOEHE = f'{SIA}, 6.2.2.3'`
- `SIA_KRAFT = f'{SIA}, 6.2.3.2, Gl. (15)'`
- `SIA_EXZENTRISCH = f'{SIA}, 6.2.3.4'`
- `SIA_C_RED = f'{SIA}, 6.3.3, Figur 9'`
- `SIA_C_D = f'{SIA}, 6.3.5'`
- `SIA_ANHANG_C = 'SIA 261:2020, Anhang C'`
- `PSI = (0.6, 0.5, 0.0)` – ψ_0, ψ_1 und ψ_2 des Winds (SIA 260:2013, Tabelle 2).
- `STADT_BIS = 30.0` – Ab dieser Höhe gilt in der Kategorie IV das Profil der Kategorie III, in m.
- `KURVEN = {0.1: ((5.5, 0.966), (7.5, 0.958), (10.7, 0.945), (15.7, 0.93), (20.7…` – c_red aus Figur 9: je β = b/h oder d/h die Punkte (h in m, c_red).
- `_PROFIL = {Gelaende.SEE: (300.0, 0.16, 5.0), Gelaende.EBENE: (380.0, 0.19, 5.0)…`

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wahl]]
- [[opencivil.einwirkungen.schnee]]
- [[opencivil.einwirkungen.windbeiwerte]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.einwirkungen.hilfe]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.einwirkungen.werk]]
- [[opencivil.einwirkungen.windherleitung]]
- [[opencivil.projekt.schnee_wind]]
- [[opencivil.web.schneewinddaten]]
