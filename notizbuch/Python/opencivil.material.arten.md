---
erzeugt: c2f048616820
art: modul
tags: [modul]
---
> [!abstract] opencivil/material/arten.py
> die Materialarten des Projekts, je eine Zeile.
> Paket [[opencivil.material]] · [Quelltext](../../opencivil/material/arten.py)

## VERANTWORTUNG

Was Projekt, Aufbau und Oberflaeche ueber eine Materialart wissen muessen:
ihre Sorten und Kennwerte, wie ein Material entsteht, womit seine Kennung
und der Name eines eigenen beginnen, worauf die Kennwerte stehen, welcher
Kennwert welche Rolle spielt ([[opencivil.material.arten#Rollen|Rollen]]) – daraus, ob sie einen
Wertesatz hat – und wie ein Satz sie nennt, mit ihrem Begriff aus dem
Lexikon ([[opencivil.material.arten#Materialart.begriff|Materialart.begriff]]). Die Oberflaeche liest dasselbe aus
dem Katalog (`materialarten`).

Bis 2026-11-15 stand das an sieben Stellen je von Hand, als Zuordnung von
«beton» und «betonstahl» – der Baustahl haette an jeder dazukommen muessen,
und eine vergessene fiele erst beim Anlegen auf.

## Inhalt

### Rollen

```python
@dataclass(frozen=True)
class Rollen
```

Welcher Kennwert einer Materialart welche Rolle spielt – die eine Stelle
dafuer. Ein Stab nimmt daraus Modul, Schubmodul und Dichte
([[opencivil.stabwerk.rechnung]]), der Verbund Modul und Beiwert, das
Gesetz des Querschnitts Modul und Festigkeit, diese im Wertesatz
([[opencivil.querschnitt.werkstoffe]]). Leer, wo keine Rechnung die
Rolle fragt; einen Beiwert hat, wer eine Festigkeit hat. Bis 2026-12-11
stand das je von Hand in sieben Tabellen: im Stabwerk, im Verbund, in der
rissfreien Analyse, am Wertesatz, in der Rechenwahl und in den Linien der
Seite.

- `modul: str = ''` – Der Elastizitaetsmodul: ein Stab rechnet ungerissen, beim Beton also mit dem Mittelwert `E_cm` (SIA 262:2025, 4.1.4.1.3), beim Holz mit dem Mittelwert in Faserrichtung (SIA 265:2012, 2.1.5).
- `schubmodul: str = ''` – Der Schubmodul – fuer die Torsion eines Stabs im Raum.
- `dichte: str = ''` – Woraus das Eigengewicht eines Stabs wird: beim Beton die Dichte des Stahlbetons (Benutzer, 2026-10-23), beim Holz die aus der mittleren Raumlast nach SIA 261.
- `festigkeit: Tuple[str, ...] = ()` – Wo das Plateau des Gesetzes liegt: der Bemessungswert und der charakteristische – zwischen beiden waehlt der Wertesatz ([[opencivil.querschnitt.gesetzwahl#Werkstoffsatz|Werkstoffsatz]]). Ohne hat die Art keinen Satz ([[opencivil.material.arten#Materialart.mit_satz|Materialart.mit_satz]]).
- `druckfestigkeit: Tuple[str, ...] = ()` – Dasselbe auf Druck, wo es eigens steht: beim Betonstahl.
- `beiwert: str = ''` – Der Widerstandsbeiwert zwischen den beiden Werten der Festigkeit.

### Materialart

```python
@dataclass(frozen=True)
class Materialart
```

- `art: Baustoffart`
- `sorten: Mapping[str, Sorte]`
- `vorlagen: Tuple[KennwertVorlage, ...]`
- `anlegen: Tuple[str, ...]` – Die Sorten in der Folge, in der das Fenster «Neues Material» sie anbietet.
- `kennung: str` – Womit die Kennung beginnt: b1, s1, st1, sp1, h1, pb1, fl1, mw1, bo1.
- `eigene: str` – Womit der Name eines eigenen Materials beginnt: BE1, S1, ST1 (Benutzer, 2026-10-16), SP1 beim Spannstahl, H1 beim Holz, PB1 beim Profilblechstahl, FL1 bei einer Fluessigkeit, MW1 beim Mauerwerk, BO1 bei einem Boden.
- `grundlage: str` – Worauf die Kennwerte einer Normsorte stehen – so steht es in der Oberflaeche.
- `grundlagen: Mapping[str, str] = field(default_factory=dict)` – Je Sorte, deren Kennwerte anderswo stehen, worauf – beim Betonstahl der «Stahl II» aus SIA 269/2:2011 ([[opencivil.material.betonstahl#Konstanten|STAHL_II]]).
- `erzeugnisse: Mapping[str, Tuple[Erzeugnis, ...]] = field(default_factory=dict)` – Je Sorte, in welchen Erzeugnissen es sie gibt – beim Spannstahl Draehte, Litzen und Staebe nach Tabelle 7; die anderen Arten haben keine Liste.
- `erzeugnisquelle: str = ''` – Wo die Erzeugnisse stehen.
- `namen: Mapping[str, str] = field(default_factory=dict)` – Je Sorte, deren Name ein Wort ist, wie sie heisst – als Satz, in jeder Sprache seiner ([[opencivil.material.arten#Materialart.sortenname|sortenname]]). Eine Sorte wie C30/37 heisst ueberall gleich und steht nicht hier.
- `rollen: Rollen = Rollen()` – Welcher Kennwert welche Rolle spielt.
- `aus_norm: bool = True` – Ob die festen Sorten dieser Art in einer Norm stehen: dann heissen sie in der Oberflaeche «Normsorte nach SIA», mit der Marke «SIA». Das Wasser steht in keiner ([[opencivil.material.fluessigkeit]]), das Lockergestein auch nicht ([[opencivil.material.boden]]) – sie bleiben, wie sie sind, sind aber keine Normsorten.

#### Materialart.bauen

```python
def bauen(self, sorte: str, **angaben: Any) -> Baustoff
```

Ein Material dieser Art aus ihrer Tabelle und ihren Vorlagen – wie
[[opencivil.material.basis#erzeuge|erzeuge]]. Bis 2026-12-11 stand hier
je Art ihr eigener Erzeuger.

#### Materialart.begriff

```python
@property
def begriff(self) -> Begriff
```

Wie die Art heisst, aus dem Lexikon: in jeder Sprache mit ihrem
Geschlecht, auf Deutsch «der Beton», «die Flüssigkeit», «das Holz».
Bis 2026-11-26 stand «Neuer» und «einen» fest im Text, bis 2026-11-27
kannte die Art nur maennlich und saechlich, bis 2026-12-12 trug sie
ihr Geschlecht selbst.

#### Materialart.titel

```python
@property
def titel(self) -> str
```

«Beton», in jeder Sprache mit grossem Anfang: «Béton».

#### Materialart.mit_satz

```python
@property
def mit_satz(self) -> bool
```

Ob ein Material dieser Art mit Bemessungswerten oder charakteristischen
rechnen kann – ob die Rechenwahl ihm einen Wertesatz gibt
([[opencivil.querschnitt.gesetzwahl#Werkstoffsatz|Werkstoffsatz]]): wenn seine
Festigkeit beide hat ([[opencivil.material.arten#Rollen|Rollen.festigkeit]]). Das Holz hat keinen
Satz: SIA 265:2012 nennt nur Bemessungswerte. Eine Fluessigkeit traegt
nichts. Bis 2026-11-27 nahmen zwei Stellen je von Hand das Holz aus,
bis 2026-12-11 stand es als eigener Schalter neben den Rollen.

#### Materialart.zeichen

```python
def zeichen(self, kurzname: str) -> str
```

Das Formelzeichen eines Kennwerts, wie seine Vorlage es nennt: `f_{yd}`.

#### Materialart.sortenname

```python
def sortenname(self, sorte: str) -> str
```

Wie die Sorte `sorte` heisst: «Wasser», auf Französisch «Eau» – sonst ihr Schluessel.

#### Materialart.grundlage_von

```python
def grundlage_von(self, sorte: str) -> str
```

Worauf die Kennwerte der Normsorte `sorte` stehen – ihre eigene oder die der Art.

#### Materialart.neu

```python
@property
def neu(self) -> T
```

«Neuer Beton», «Neue Flüssigkeit», «Neues Holz».

#### Materialart.eigen

```python
@property
def eigen(self) -> T
```

«Eigener Beton», «Eigene Flüssigkeit», «Eigenes Holz».

#### Materialart.einen

```python
@property
def einen(self) -> T
```

Im Akkusativ: «einen Beton», «eine Flüssigkeit», «ein Holz».

#### Materialart.keinen

```python
@property
def keinen(self) -> T
```

Im Akkusativ: «keinen Beton», «keine Flüssigkeit», «kein Holz».

#### Materialart.kein

```python
@property
def kein(self) -> T
```

Im Nominativ: «kein Beton», «keine Flüssigkeit», «kein Holz».

### rollen

```python
def rollen(art: Baustoffart) -> Rollen
```

Welcher Kennwert einer Art welche Rolle spielt ([[opencivil.material.arten#Rollen|Rollen]]).

### keines

```python
def keines(arten: Sequence[str]) -> T
```

Was fehlt oder nicht passt, im Nominativ: «keine Flüssigkeit», «kein Beton,
Baustahl oder Holz». Haben die Arten verschiedene Geschlechter, steht vor
jeder ihr eigenes Wort: «kein Beton oder keine Flüssigkeit»
([[opencivil.core.sprache.lexikon#Begriffe|Begriffe]]). Die Oberflaeche
bekommt den Satz fertig, an jedem Feld, das ein Material nimmt
(`keines` in [[opencivil.projekt.feldkatalog#feldangaben|feldangaben]]); bis
2026-12-11 setzte sie ihn nach derselben Regel selbst zusammen.


## Konstanten

- `MATERIALARTEN = {a.art.value: a for a in (Materialart(Baustoffart.BETON, BETONSORTEN,…`
- `JE_ART = {a.art: a for a in MATERIALARTEN.values()}` – Dieselben Zeilen nach ihrer Art – fuer wen einen Baustoff hat statt des Namens seiner Art.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.material.basis]]
- [[opencivil.material.baustahl]]
- [[opencivil.material.beton]]
- [[opencivil.material.betonstahl]]
- [[opencivil.material.boden]]
- [[opencivil.material.fluessigkeit]]
- [[opencivil.material.holz]]
- [[opencivil.material.mauerwerk]]
- [[opencivil.material.profilblech]]
- [[opencivil.material.spannstahl]]

## Gebraucht von

- [[opencivil.mcp.ausgabe]]
- [[opencivil.mcp.werkzeuge]]
- [[opencivil.nachweis.qa_verbund_stuetze]]
- [[opencivil.nachweis.qa_verbund_werte]]
- [[opencivil.notizbuch.formelseiten]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.baukasten]]
- [[opencivil.projekt.beispielsammlung]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.feldkatalog]]
- [[opencivil.projekt.projekt]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.querschnitt.vorlagen]]
- [[opencivil.querschnitt.werkstoffe]]
- [[opencivil.spannungsanalyse.rissfrei]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.web.katalogdaten]]
