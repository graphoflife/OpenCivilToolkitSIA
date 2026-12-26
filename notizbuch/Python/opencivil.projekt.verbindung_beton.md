---
erzeugt: c279d5ed3600
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/verbindung_beton.py
> Beton an Beton, wie die Oberfläche ihn beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/verbindung_beton.py)

## VERANTWORTUNG

Die Masse einer Betonierfuge und eines Bewehrungsanschlusses als speicherbare
Datenklassen ([[opencivil.projekt.artteil#Artteil|Artteil]]): was beide haben
([[opencivil.projekt.verbindung_beton#Fugenteil|Fugenteil]]), und je was nur einer hat. Dazu die einer Konsole, eines
ausgeklinkten Auflagers und eines Köchers. Die Vorgaben nennt
[[opencivil.projekt.verbindung]].

## Inhalt

### Fugenteil

```python
@dataclass
class Fugenteil(Artteil)
```

Ein Streifen einer Fuge mit Stäben ⌀12 alle 150 mm an beiden Seiten.

- `b: float = bereich(1000.0, heisst=T('Streifen b'), einheit=MM, ueber=0.0)`
- `d: float = bereich(250.0, heisst=T('Dicke d'), einheit=MM, ueber=0.0)`
- `flaeche: Fugenflaeche = Fugenflaeche.GLATT`
- `lage: Stablage = Stablage.BEIDSEITS`
- `D: float = bereich(12.0, heisst=T('Durchmesser ⌀'), einheit=MM, ab=6.0, bis=40.0)`
- `s: float = bereich(150.0, heisst=T('Teilung s'), einheit=MM, ueber=0.0)`
- `c: float = bereich(35.0, heisst=T('Überdeckung c'), einheit=MM, ueber=0.0)` – Nur bei Stäben an beiden Seiten gebraucht.
- `l_u: float = bereich(450.0, heisst=T('Länge l_u'), einheit=MM, ueber=0.0)`
- `l_o: float = bereich(450.0, heisst=T('Länge l_o'), einheit=MM, ueber=0.0)`
- `ende: Stabende = Stabende.GERADE`

#### Fugenteil.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### Fugenteil.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

### BetonierfugeEintrag

```python
@dataclass
class BetonierfugeEintrag(Fugenteil)
```

Eine Fuge unter Schub – auch ohne Stäbe.

- `VORGABEN = unter_schub.VORGABEN`
- `bewehrt: bool = True`

#### BetonierfugeEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

### BewehrungsanschlussEintrag

```python
@dataclass
class BewehrungsanschlussEintrag(Fugenteil)
```

Eine Wand auf ihrem Fundament: unten mit Haken, oben gestossen.

- `VORGABEN = mit_moment.VORGABEN`
- `l_u: float = bereich(300.0, heisst=T('Länge l_u'), einheit=MM, ueber=0.0)`
- `l_o: float = bereich(650.0, heisst=T('Länge l_o'), einheit=MM, ueber=0.0)`
- `ende: Stabende = Stabende.HAKEN`
- `H: float = bereich(500.0, heisst=T('Höhe H'), einheit=MM, ueber=0.0)`
- `plastisch: bool = True` – Ob der Stahl an der Fuge fliessen könnte: dann hält der Stoss 1.2 · f_yd.

#### BewehrungsanschlussEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

### KonsoleEintrag

```python
@dataclass
class KonsoleEintrag(Artteil)
```

Eine Konsole an einer Stütze 300 × 400 mm, das Zugband 4 ⌀14 mit Haken.

- `VORGABEN = konsole.VORGABEN`
- `l_K: float = bereich(300.0, heisst=T('Auskragung l_K'), einheit=MM, ueber=0.0)`
- `h: float = bereich(400.0, heisst=T('Höhe h'), einheit=MM, ueber=0.0)`
- `h_v: float = bereich(250.0, heisst=T('Höhe vorn h_v'), einheit=MM, ueber=0.0)`
- `b: float = bereich(300.0, heisst=T('Breite b'), einheit=MM, ueber=0.0)`
- `h_S: float = bereich(400.0, heisst=T('Dicke der Stütze h_S'), einheit=MM, ueber=0.…`
- `a_c: float = bereich(150.0, heisst=T('Abstand der Last a_c'), einheit=MM, ueber=0.…`
- `l_P: float = bereich(150.0, heisst=T('Länge l_P'), einheit=MM, ueber=0.0)`
- `b_P: float = bereich(200.0, heisst=T('Breite b_P'), einheit=MM, ueber=0.0)`
- `n: int = bereich(4, heisst=T('Anzahl Stäbe'), einheit=EINHEITSLOS, ab=2, bis=2…`
- `D: float = bereich(14.0, heisst=T('Durchmesser ⌀'), einheit=MM, ab=6.0, bis=40.0)`
- `c: float = bereich(35.0, heisst=T('Überdeckung c'), einheit=MM, ueber=0.0)`
- `l_S: float = bereich(350.0, heisst=T('Länge in der Stütze l_S'), einheit=MM, ueber…`
- `ende: Stabende = Stabende.HAKEN`

#### KonsoleEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### KonsoleEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

### BetonauflagerEintrag

```python
@dataclass
class BetonauflagerEintrag(Artteil)
```

Ein Träger 300 × 650 mm mit einer Nase von 350 mm, dahinter vier Bügel ⌀10.

- `VORGABEN = betonauflager.VORGABEN`
- `h_T: float = bereich(650.0, heisst=T('Höhe des Trägers h_T'), einheit=MM, ueber=0.…`
- `b: float = bereich(300.0, heisst=T('Breite b'), einheit=MM, ueber=0.0)`
- `h: float = bereich(350.0, heisst=T('Höhe der Nase h'), einheit=MM, ueber=0.0)`
- `l_K: float = bereich(260.0, heisst=T('Länge der Nase l_N'), einheit=MM, ueber=0.0)`
- `a_c: float = bereich(100.0, heisst=T('Abstand des Lagers a_c'), einheit=MM, ueber=…`
- `l_P: float = bereich(100.0, heisst=T('Länge l_P'), einheit=MM, ueber=0.0)`
- `b_P: float = bereich(200.0, heisst=T('Breite b_P'), einheit=MM, ueber=0.0)`
- `n: int = bereich(4, heisst=T('Anzahl Stäbe'), einheit=EINHEITSLOS, ab=2, bis=2…`
- `D: float = bereich(14.0, heisst=T('Durchmesser ⌀'), einheit=MM, ab=6.0, bis=40.0)`
- `c: float = bereich(35.0, heisst=T('Überdeckung c'), einheit=MM, ueber=0.0)`
- `l_S: float = bereich(650.0, heisst=T('Länge im Träger l_S'), einheit=MM, ueber=0.0)`
- `ende: Stabende = Stabende.HAKEN` – Vorn in der Nase; im Träger sind die Stäbe gerade.
- `n_h: int = bereich(4, heisst=T('Anzahl Bügel'), einheit=EINHEITSLOS, ab=1, bis=2…`
- `D_h: float = bereich(10.0, heisst=T('Durchmesser ⌀_h'), einheit=MM, ab=6.0, bis=40…`
- `e_1: float = bereich(40.0, heisst=T('Erster Bügel e_1'), einheit=MM, ueber=0.0)`
- `s_h: float = bereich(50.0, heisst=T('Abstand der Bügel s_h'), einheit=MM, ueber=0.…`
- `n_u: int = bereich(3, heisst=T('Anzahl Stäbe unten'), einheit=EINHEITSLOS, ab=2,…`
- `D_u: float = bereich(16.0, heisst=T('Durchmesser ⌀_u'), einheit=MM, ab=6.0, bis=40…`
- `ende_unten: Stabende = Stabende.HAKEN`

#### BetonauflagerEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### BetonauflagerEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```

### KoecherEintrag

```python
@dataclass
class KoecherEintrag(Artteil)
```

Eine Stütze 400 × 400 mm, 950 mm tief in einem Köcher mit glatten Flächen.

- `VORGABEN = koecher.VORGABEN`
- `h: float = bereich(400.0, heisst=T('Höhe der Stütze h'), einheit=MM, ueber=0.0)`
- `b: float = bereich(400.0, heisst=T('Breite b'), einheit=MM, ueber=0.0)`
- `schalung: Schalung = Schalung.GLATT`
- `t: float = bereich(950.0, heisst=T('Tiefe t'), einheit=MM, ueber=0.0)`
- `d_w: float = bereich(250.0, heisst=T('Wanddicke d_w'), einheit=MM, ueber=0.0)`
- `t_m: float = bereich(75.0, heisst=T('Verguss t_m'), einheit=MM, ueber=0.0)`
- `f_ckm: float = bereich(30.0, heisst=T('Festigkeit des Vergusses f_ck,m'), einheit=N_…`
- `n_o: int = bereich(4, heisst=T('Ringe oben n_o'), einheit=EINHEITSLOS, ab=1, bis…`
- `n_u: int = bereich(4, heisst=T('Ringe unten n_u'), einheit=EINHEITSLOS, ab=1, bi…` – Nur bei glatter Schalung gebraucht.
- `D_r: float = bereich(14.0, heisst=T('Durchmesser ⌀_r'), einheit=MM, ab=6.0, bis=40…`
- `c: float = bereich(35.0, heisst=T('Überdeckung c'), einheit=MM, ueber=0.0)`
- `n_v: int = bereich(6, heisst=T('Senkrechte Stäbe n_v'), einheit=EINHEITSLOS, ab=…`
- `D_v: float = bereich(14.0, heisst=T('Durchmesser ⌀_v'), einheit=MM, ab=6.0, bis=40…`

#### KoecherEintrag.traeger_der_vorgaben

```python
def traeger_der_vorgaben(self) -> Tuple[Beschreibung, ...]
```

#### KoecherEintrag.wahlen

```python
def wahlen(self, eintrag: 'VerbindungEintrag') -> Dict[str, Any]
```


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt.artteil]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.arten.betonierfuge]]
- [[opencivil.verbindungen.arten.bewehrungsanschluss]]
- [[opencivil.verbindungen.arten.koecher]]
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.koecher]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
