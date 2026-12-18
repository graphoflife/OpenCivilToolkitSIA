---
erzeugt: 792a4f2eb892
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/erddruck.py
> der Erddruck auf eine Wand, wie die Oberfläche ihn beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/erddruck.py)

## VERANTWORTUNG

Der [[opencivil.projekt.erddruck#ErddruckEintrag|ErddruckEintrag]]: die Wand mit Höhe und Neigung, das Gelände
dahinter mit seiner Neigung und der Auflast, ständig und veränderlich, die
Schichten von oben nach unten ([[opencivil.projekt.erddruck#ErddruckschichtEintrag|ErddruckschichtEintrag]], je mit
Dicke, Boden und Verhalten), das Grundwasser – eine Flüssigkeit des
Projekts und die Tiefe ihres Spiegels –, die Art des Erddrucks mit μ, die
Wandreibung, die Zugzone und die Beiwerte der Bemessung. Als speicherbare
Datenklasse. Gerechnet wird in [[opencivil.erddruck]].


## DIE VORGABEN

Die Zahlen der Beiwerte und μ kommen aus dem Kern
([[opencivil.erddruck.wand]]): γ_G,Q = 1.35 und γ_W = 1.20 nach SIA
260:2013, Tabelle 1, Typ 2, γ_M = 1.4 nach SIA 267:2013, Gl. (13), (14),
μ = 0.5 nach Vorgabe, nicht nachgeschlagen. Eine neue Wand ist 3 m hoch,
lotrecht, hinter ihr waagrechtes Gelände ohne Auflast und ohne Grundwasser
und eine Schicht von 3 m im ersten Boden des Projekts – gesetzt, damit
sich gleich etwas rechnen lässt, aus keiner Quelle; ein Spiegel liegt
zuerst 1.5 m tief. Gerechnet wird zuerst der aktive Erddruck an einer
rauen Wand, die Zugzone mit mindestens 5 kN/m².

## Inhalt

### ErddruckschichtEintrag

```python
@dataclass
class ErddruckschichtEintrag(Bodenwahl)
```

Eine Schicht hinter der Wand, vom Kopf an nach unten: ihre Dicke, ihr
Boden und womit er trägt – geerbt von
[[opencivil.projekt.boden#Bodenwahl|Bodenwahl]], wie beim Pfahl.

- `IM_ORT = T('Schicht')`
- `VORGABEN = JE_SCHICHT`
- `name: str`
- `d: float = bereich(3.0, heisst=T('Dicke d'), einheit=M, ueber=0.0)` – Dicke der Schicht in m.

### ErddruckEintrag

```python
@dataclass
class ErddruckEintrag(MitSchichten, BauteilEintrag)
```

Eine Wand mit dem Boden dahinter – siehe Dateikopf.

- `BEZEICHNUNG = T('Erddruck')`
- `STAMM = T('Wand')`
- `VORGABEN = VORGABEN`
- `SCHICHT = ErddruckschichtEintrag`
- `kennung: str`
- `name: str`
- `H: float = bereich(3.0, heisst=T('Höhe der Wand H'), einheit=M, ueber=0.0)` – Lotrecht vom Kopf bis zum Fuss, in m.
- `alpha: float = bereich(0.0, heisst=T('Neigung der Wand α'), einheit=GRAD, ueber=-90.…` – Gegen die Lotrechte, in Grad – positiv, wo der Kopf über den Boden hängt.
- `beta: float = bereich(0.0, heisst=T('Neigung des Geländes β'), einheit=GRAD, ueber=…` – In Grad – positiv, wo das Gelände von der Wand weg steigt.
- `q_G: float = bereich(0.0, heisst=T('Ständige Auflast q_G'), einheit=KN_PRO_M2, ab=…`
- `q_Q: float = bereich(0.0, heisst=T('Veränderliche Auflast q_Q'), einheit=KN_PRO_M2…`
- `grundwasser: Grundwasser = Grundwasser.OHNE`
- `t_w: float = bereich(1.5, heisst=T('Tiefe des Grundwassers t_w'), einheit=M, ab=0.…` – Ab dem Kopf der Wand, in m – nur mit Grundwasser gebraucht.
- `wasser: str = materialfeld('fluessigkeit', wirkt=wenn('grundwasser', Grundwasser.MI…` – Die Kennung des Grundwassers, einer Flüssigkeit – nur mit Grundwasser.
- `art: Erddruckart = Erddruckart.AKTIV`
- `mu: float = bereich(MU, heisst=T('Anteil des Ruhedrucks μ'), ab=0.0, bis=1.0)` – Nur erhöht aktiv: e = e_a + μ · (e_0 − e_a).
- `wandreibung: Wandreibung = Wandreibung.RAU`
- `zugzone: Zugzone = Zugzone.MINDESTDRUCK`
- `gamma_GQ: float = bereich(GAMMA_ERDDRUCK, heisst=T('Lastbeiwert γ_G,Q'), ueber=0.0)`
- `gamma_W: float = bereich(GAMMA_WASSER, heisst=T('Lastbeiwert γ_W'), ueber=0.0)`
- `gamma_M: float = bereich(regeln.GAMMA_M, heisst=T('Widerstandsbeiwert γ_M'), ueber=0.0)`
- `beschreibung: str = ''` – Freier Text – geht in keine Rechnung ein.
- `schichten: List[ErddruckschichtEintrag] = field(default_factory=list)` – Vom Kopf der Wand an nach unten; die unterste reicht mindestens bis zu ihrem Fuss.

#### ErddruckEintrag.neu

```python
@classmethod
def neu(cls, kennung: str='', name: str='', *, sprache: str='de') -> 'ErddruckEintrag'
```

Eine frische Wand, wie die Oberfläche sie anlegt: mit einer Schicht, so tief wie sie.

#### ErddruckEintrag.schicht

```python
def schicht(self, name: str, **felder: Any) -> ErddruckschichtEintrag
```

Eine Schicht unten anfügen – den Boden als Kennung eines Materials,
`boden="bo1"`, die Dicke in m, `verhalten` als Wort, wie in der
Datei: `verhalten="undrainiert"`.

#### ErddruckEintrag.regeln

```python
def regeln(self, wo: str) -> Iterator[ProjektFehler]
```

Was Wand und Gelände zusammen unmöglich machen: schliessen sie keinen
Keil ein, gibt es keinen Erddruck. Die Regel steht im Kern
([[opencivil.geotechnik.erddruck#grenze_wand|grenze_wand]]); hier weist sie
schon das Feld ab.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.erddruck.wand]]
- [[opencivil.erddruck.werk]]
- [[opencivil.geotechnik.erddruck]]
- [[opencivil.projekt.boden]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.namen]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.erddruck]]
- [[opencivil.projekt.baukasten]]
- [[opencivil.projekt.projekt]]
