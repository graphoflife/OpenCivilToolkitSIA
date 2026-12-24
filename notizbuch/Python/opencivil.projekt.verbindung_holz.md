---
erzeugt: 11a8c6f3488d
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/verbindung_holz.py
> die Verbindungen im Holz, wie die Oberfläche sie beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/verbindung_holz.py)

## VERANTWORTUNG

Je Art einer Verbindung im Holz die Masse als speicherbare Datenklasse
([[opencivil.projekt.artteil#Artteil|Artteil]]), ihre Stabdübel oder Bolzen in
einem eigenen Teil darin. Die Vorgaben nennt [[opencivil.projekt.verbindung]].

## Inhalt

### StabduebelbildEintrag

```python
@dataclass
class StabduebelbildEintrag(Beschreibung)
```

Die Stabdübel eines Anschlusses: welche, wie viele und wie sie stehen.

- `VORGABEN = im_holz.VORGABEN_STABDUEBEL`
- `groesse: Stabduebelgroesse = Stabduebelgroesse.D12`
- `f_uk: float = bereich(360.0, heisst=T('Zugfestigkeit f_uk'), einheit=N_PRO_MM2, ueb…`
- `reihen: int = bereich(3, heisst=T('Reihen übereinander'), ab=1, bis=20)`
- `spalten: int = bereich(4, heisst=T('Stabdübel hintereinander'), ab=1, bis=20)`
- `abstaende: Abstandswahl = Abstandswahl.REGEL`
- `a_1: float = bereich(85.0, heisst=T('Abstand a_1'), einheit=MM, ueber=0.0)`
- `a_2: float = bereich(50.0, heisst=T('Abstand a_2'), einheit=MM, ueber=0.0)`
- `a_3: float = bereich(85.0, heisst=T('Abstand a_3'), einheit=MM, ueber=0.0)`

### BolzenbildEintrag

```python
@dataclass
class BolzenbildEintrag(Beschreibung)
```

Die Bolzen eines Anschlusses: welche, wie viele und wie sie stehen.

- `VORGABEN = mit_bolzen.VORGABEN_BOLZEN`
- `groesse: Bolzengroesse = Bolzengroesse.M16`
- `klasse: Festigkeitsklasse = Festigkeitsklasse.K4_6`
- `reihen: int = bereich(2, heisst=T('Reihen übereinander'), ab=1, bis=20)`
- `spalten: int = bereich(3, heisst=T('Bolzen hintereinander'), ab=1, bis=20)`
- `abstaende: Abstandswahl = Abstandswahl.REGEL`
- `a_1: float = bereich(115.0, heisst=T('Abstand a_1'), einheit=MM, ueber=0.0)`
- `a_2: float = bereich(65.0, heisst=T('Abstand a_2'), einheit=MM, ueber=0.0)`
- `a_3: float = bereich(115.0, heisst=T('Abstand a_3'), einheit=MM, ueber=0.0)`

### Holzteil

```python
class Holzteil(Artteil)
```

Was die Masse eines Holzes mit Stiften gemeinsam haben, womit auch immer es verbunden ist.

#### Holzteil.stifte

```python
@property
def stifte(self) -> Any
```

Ihre Stabdübel oder Bolzen.

#### Holzteil.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### Holzteil.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

Dazu, welche Ränder die Kombinationen beanspruchen: ohne eine zählen alle als beansprucht.

### SchlitzblechEintrag

```python
@dataclass
class SchlitzblechEintrag(Holzteil)
```

Die Masse eines Holzes an Schlitzblechen, mit seinen Stabdübeln.

- `VORGABEN = im_holz.VORGABEN_ANSCHLUSS`
- `b: float = bereich(160.0, heisst=T('Breite b'), einheit=MM, ueber=0.0)`
- `h: float = bereich(240.0, heisst=T('Höhe h'), einheit=MM, ueber=0.0)`
- `feuchteklasse: Feuchteklasse = Feuchteklasse.EINS`
- `u: float = bereich(20.0, heisst=T('Abstand u'), einheit=MM, ab=0.0)` – Vom Gelenk bis zum Hirnholz.
- `bleche: im_holz.Blechzahl = im_holz.Blechzahl.EINS`
- `t: float = bereich(8.0, heisst=T('Dicke t'), einheit=MM, ueber=0.0, bis=30.0)`
- `s: float = bereich(10.0, heisst=T('Schlitz s'), einheit=MM, ueber=0.0)`
- `teilung: im_holz.Teilung = im_holz.Teilung.REGEL`
- `t_1: float = bereich(40.0, heisst=T('Seitenholz t_1'), einheit=MM, ueber=0.0)` – Nur mit eigener Teilung gebraucht, ab zwei Blechen.
- `e_x: float = bereich(40.0, heisst=T('Randabstand e_x'), einheit=MM, ueber=0.0)`
- `e_z: float = bereich(40.0, heisst=T('Randabstand e_z'), einheit=MM, ueber=0.0)`
- `lage: Stiftlage = Stiftlage.MITTE`
- `a_o: float = bereich(60.0, heisst=T('Abstand a_o'), einheit=MM, ueber=0.0)` – Von der Oberkante des Holzes zur obersten Reihe – nur mit eigener Lage gebraucht.
- `verstaerkung: Verstaerkung = Verstaerkung.KEINE`
- `R_90: float = bereich(10.0, heisst=T('Widerstand R_90'), einheit=KN, ueber=0.0)`
- `datenblatt: str = ''` – Woher der Widerstand der Verstärkung kommt, etwa Produkt und Datenblatt.
- `stabduebel: StabduebelbildEintrag = teil(StabduebelbildEintrag, heisst=T('Stabdübel'))`

#### SchlitzblechEintrag.stifte

```python
@property
def stifte(self) -> StabduebelbildEintrag
```

#### SchlitzblechEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

### AussenblecheEintrag

```python
@dataclass
class AussenblecheEintrag(Holzteil)
```

Die Masse eines Holzes zwischen zwei Blechen, mit seinen Bolzen.

- `VORGABEN = aussen.VORGABEN_ANSCHLUSS`
- `b: float = bereich(120.0, heisst=T('Breite b'), einheit=MM, ueber=0.0)`
- `h: float = bereich(200.0, heisst=T('Höhe h'), einheit=MM, ueber=0.0)`
- `feuchteklasse: Feuchteklasse = Feuchteklasse.EINS`
- `u: float = bereich(20.0, heisst=T('Abstand u'), einheit=MM, ab=0.0)` – Vom Gelenk bis zum Hirnholz.
- `t: float = bereich(8.0, heisst=T('Dicke t'), einheit=MM, ueber=0.0, bis=30.0)`
- `e_x: float = bereich(40.0, heisst=T('Randabstand e_x'), einheit=MM, ueber=0.0)`
- `e_z: float = bereich(40.0, heisst=T('Randabstand e_z'), einheit=MM, ueber=0.0)`
- `lage: Stiftlage = Stiftlage.MITTE`
- `a_o: float = bereich(65.0, heisst=T('Abstand a_o'), einheit=MM, ueber=0.0)` – Von der Oberkante des Holzes zur obersten Reihe – nur mit eigener Lage gebraucht.
- `verstaerkung: Verstaerkung = Verstaerkung.KEINE`
- `R_90: float = bereich(10.0, heisst=T('Widerstand R_90'), einheit=KN, ueber=0.0)`
- `datenblatt: str = ''` – Woher der Widerstand der Verstärkung kommt, etwa Produkt und Datenblatt.
- `bolzen: BolzenbildEintrag = teil(BolzenbildEintrag, heisst=T('Bolzen'))`

#### AussenblecheEintrag.stifte

```python
@property
def stifte(self) -> BolzenbildEintrag
```

#### AussenblecheEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

### LaschenstossEintrag

```python
@dataclass
class LaschenstossEintrag(Holzteil)
```

Die Masse eines Stosses mit zwei Laschen aus Holz, mit den Bolzen einer Seite.

- `VORGABEN = stoss.VORGABEN_ANSCHLUSS`
- `b: float = bereich(120.0, heisst=T('Breite b'), einheit=MM, ueber=0.0)`
- `h: float = bereich(200.0, heisst=T('Höhe h'), einheit=MM, ueber=0.0)`
- `feuchteklasse: Feuchteklasse = Feuchteklasse.EINS`
- `u: float = bereich(0.0, heisst=T('Abstand u'), einheit=MM, ab=0.0)` – Von der Mitte des Stosses bis zum Hirnholz.
- `t_L: float = bereich(60.0, heisst=T('Dicke t_L'), einheit=MM, ueber=0.0)`
- `lage: Stiftlage = Stiftlage.MITTE`
- `a_o: float = bereich(65.0, heisst=T('Abstand a_o'), einheit=MM, ueber=0.0)` – Von der Oberkante des Holzes zur obersten Reihe – nur mit eigener Lage gebraucht.
- `verstaerkung: Verstaerkung = Verstaerkung.KEINE`
- `R_90: float = bereich(10.0, heisst=T('Widerstand R_90'), einheit=KN, ueber=0.0)` – In jedem der Hölzer.
- `datenblatt: str = ''` – Woher der Widerstand der Verstärkung kommt, etwa Produkt und Datenblatt.
- `bolzen: BolzenbildEintrag = teil(BolzenbildEintrag, heisst=T('Bolzen'))`

#### LaschenstossEintrag.stifte

```python
@property
def stifte(self) -> BolzenbildEintrag
```

#### LaschenstossEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.material.holz]]
- [[opencivil.projekt.artteil]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.mit_bolzen]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.mittel.stabduebel]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
