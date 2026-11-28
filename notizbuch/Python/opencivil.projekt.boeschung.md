---
erzeugt: ae7e5b2fc8fc
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/boeschung.py
> eine Böschung, wie die Oberfläche sie beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/boeschung.py)

## VERANTWORTUNG

Der [[opencivil.projekt.boeschung#BoeschungEintrag|BoeschungEintrag]]: eine Böschung im Schnitt, gezeichnet aus
Knoten – ihre Schichten, je die Linie ihrer Oberkante mit den Werten ihres
Bodens, ihr Grundwasserspiegel und die Gleitkreise von Hand, je ein
Mittelpunkt mit seinem Radius –, dazu das Verfahren, die Zahlen des
Nachweises und das Wasser. Als speicherbare Datenklasse wie die Wand aus
Mauerwerk ([[opencivil.projekt.mauerwerk]]), mit dem Baukasten, der ohne
Oberfläche zeichnet. Gerechnet wird in [[opencivil.boeschung]].


## ALLES HÄNGT AN KNOTEN

Jede Linie ist ein Zug von Knoten. Liegen zwei Punkte genau aufeinander,
teilen sie einen Knoten ([[opencivil.projekt.netz]]): wer ihn
verschiebt, verschiebt beide – etwa den Fuss der Böschung in zwei
Schichten zugleich.


## KOORDINATEN UND EINHEITEN

x nach rechts, y nach oben, in m. Raumlasten in kN/m³, Kohäsion und
Scherfestigkeit in kPa, der Reibungswinkel in Grad.


## DER BODEN JE SCHICHT

γ über dem Grundwasser, γ_g unter ihm, gesättigt – statt γ_r im Plan vom
2026-11-27: so heisst die gesättigte Raumlast im Buch (Kap. 1.4), und unter
dem Wasser zählt γ' = γ_g − γ_w. Feucht wiegt ein Boden nie mehr als
gesättigt; das Feld γ weist eine grössere Zahl ab. Die Vorgaben wie beim
Pfahl – γ = 20 kN/m³, drainiert mit φ'_k = 30° und c'_k = 0, undrainiert
mit s_u,k = 50 kPa –, γ_g = 21 kN/m³ eins darüber: nach Vorgabe, nicht
nachgeschlagen.


## DER NACHWEIS

Bishop als Vorgabe, Fellenius zum Vergleich; die Partialfaktoren des Bodens
nach SIA 267:2013, Tabelle 1, wie beim Grundbruch, und γ_R = 1.0, die untere
Grenze von Gl. (20) (Plan vom 2026-11-27). Ein Gleitkreis von Hand hat r =
10 m, bis man ihn ändert – nach Vorgabe, nicht nachgeschlagen. Das Wasser
ist eine Flüssigkeit des Projekts wie beim Grundbruch; es zählt nur, wo ein
Grundwasserspiegel gezeichnet ist.

## Inhalt

### BoeschungsknotenEintrag

```python
@dataclass
class BoeschungsknotenEintrag(Beschreibung)
```

Ein Punkt des Schnitts, in m.

- `kennung: str = ''`
- `x: float = bereich(0.0, heisst='x', einheit=M)`
- `y: float = bereich(0.0, heisst='y', einheit=M)`

### BoeschungsschichtEintrag

```python
@dataclass
class BoeschungsschichtEintrag(Beschreibung)
```

Eine Schicht: die Linie ihrer Oberkante, von Rand zu Rand, und die Werte ihres Bodens.

- `kennung: str = ''`
- `knoten: List[str] = field(default_factory=list)`
- `gamma: float = bereich(20.0, heisst='Raumlast γ', einheit=KN_PRO_M3, ueber=0.0, bis_…` – Über dem Grundwasser, feucht.
- `gamma_g: float = bereich(21.0, heisst='Raumlast gesättigt γ_g', einheit=KN_PRO_M3, ueb…` – Unter dem Grundwasser.
- `verhalten: Verhalten = Verhalten.DRAINIERT`
- `phi_k: float = bereich(30.0, heisst="Reibungswinkel φ'_k", einheit=GRAD, ab=0.0, unt…`
- `c_k: float = bereich(0.0, heisst="Kohäsion c'_k", einheit=KPA, ab=0.0, zeichen="c'…`
- `s_u: float = bereich(50.0, heisst='Scherfestigkeit s_u,k', einheit=KPA, ab=0.0, ze…`

### GrundwasserEintrag

```python
@dataclass
class GrundwasserEintrag(Beschreibung)
```

Der Grundwasserspiegel: eine Linie von Rand zu Rand.

- `kennung: str = ''`
- `knoten: List[str] = field(default_factory=list)`

### GleitkreisEintrag

```python
@dataclass
class GleitkreisEintrag(Beschreibung)
```

Ein Gleitkreis von Hand: sein Mittelpunkt, ein Knoten, und sein Radius.

- `kennung: str = ''`
- `knoten: str = ''`
- `r: float = bereich(10.0, heisst='Radius r', einheit=M, ueber=0.0, zeichen='r')`

### BoeschungEintrag

```python
@dataclass
class BoeschungEintrag(BauteilEintrag)
```

Eine Böschung im Schnitt. Ohne Regeln, die das ganze Projekt aufhielten:
was ihrer Zeichnung fehlt, steht in ihren Meldungen, und die anderen
Bauteile rechnen weiter.

- `BEZEICHNUNG = 'Böschung'`
- `STAMM = 'Böschung'`
- `ERSTE_MATERIALIEN = {'wasser': 'fluessigkeit'}`
- `kennung: str`
- `name: str`
- `knoten: List[BoeschungsknotenEintrag] = field(default_factory=list)`
- `schichten: List[BoeschungsschichtEintrag] = field(default_factory=list)`
- `grundwasser: List[GrundwasserEintrag] = field(default_factory=list)`
- `gleitkreise: List[GleitkreisEintrag] = field(default_factory=list)`
- `verfahren: Kreisverfahren = Kreisverfahren.BISHOP`
- `gamma_phi: float = bereich(1.2, heisst='Partialfaktor γ_φ', ueber=0.0)`
- `gamma_c: float = bereich(1.5, heisst='Partialfaktor γ_c', ueber=0.0)`
- `gamma_cu: float = bereich(1.5, heisst='Partialfaktor γ_cu', ueber=0.0)`
- `gamma_R: float = bereich(1.0, heisst='Widerstandsbeiwert γ_R', ab=1.0)` – Nie unter 1.0: Gl. (20) nennt 1.0 bis 1.2.
- `wasser: str = materialfeld('fluessigkeit')` – Die Kennung des Grundwassers, einer Flüssigkeit – nur mit Grundwasserspiegel gebraucht.
- `beschreibung: str = ''` – Freier Text – geht in keine Rechnung ein.

#### BoeschungEintrag.lagen

```python
def lagen(self) -> dict
```

Kennung -> `(x, y)` jedes Knotens, in m.

#### BoeschungEintrag.netz

```python
def netz(self) -> Netz
```

#### BoeschungEintrag.schicht

```python
def schicht(self, punkte: Sequence[Ort], **felder: Any) -> BoeschungsschichtEintrag
```

Eine Schicht, deren Oberkante durch diese Punkte geht – die Werte
ihres Bodens als Stichwort: `gamma` und `gamma_g` in kN/m³,
`verhalten`, `phi_k` in Grad, `c_k` und `s_u` in kPa.

#### BoeschungEintrag.grundwasserspiegel

```python
def grundwasserspiegel(self, punkte: Sequence[Ort]) -> GrundwasserEintrag
```

Der Grundwasserspiegel durch diese Punkte.

#### BoeschungEintrag.gleitkreis

```python
def gleitkreis(self, mitte: Ort, r: float) -> GleitkreisEintrag
```

Ein Gleitkreis um diesen Mittelpunkt mit dem Radius `r` in m.


## Konstanten

- `Ort = Union[str, Sequence[float]]` – Ein Ort im Baukasten: die Kennung eines Knotens oder `(x, y)` in m.
- `VORSILBEN = {'schichten': 'S', 'grundwasser': 'W', 'gleitkreise': 'G'}` – Womit die Kennungen der Teile einer Böschung beginnen.

## Braucht

- [[opencivil.boeschung.verfahren]]
- [[opencivil.core.einheiten]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.netz]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.projekt]]
- [[opencivil.web.api]]
- [[opencivil.web.boeschungsdaten]]
