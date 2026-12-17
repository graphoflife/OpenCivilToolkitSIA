---
erzeugt: faf6ad6fa060
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/pfahl.py
> ein Einzelpfahl, wie die Oberflaeche ihn beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/pfahl.py)

## VERANTWORTUNG

Der [[opencivil.projekt.pfahl#PfahlEintrag|PfahlEintrag]]: Art und Masse des Pfahls, sein Querschnitt, die
Schichten des Baugrunds, das Grundwasser, worauf der äussere Widerstand
beruht, wie der Kopf gehalten ist, und die Kräfte am Kopf – als
speicherbare Datenklasse. Gerechnet wird in [[opencivil.pfahl]].


## DIE VORGABEN

Gesetzt, damit sich gleich etwas rechnen lässt, aus keiner Quelle: ein
Bohrpfahl mit D = 900 mm und L = 10 m, der Kopf 1 m unter Terrain, das
Grundwasser am Terrain, auf der sicheren Seite wie beim Grundbruch; zwölf
Stäbe ⌀ 20 mit einer Wendel ⌀ 10 und 75 mm Überdeckung, dem grössten Wert
von SIA 267:2013, 9.6.3.2.6. Eine Schicht, 20 m Kies mit φ'_k = 30° und
K = 0.5, etwa K_0 = 1 − sin φ'_k (Kap. 2.7), und δ = φ'_k, wie das Buch
für raue Pfähle sagt (Kap. 12.5); undrainiert α = 0.6, sein Wert für
Bohrpfähle in weichem Ton. η_a kommt aus der Grundlage, ihr Grenzwert,
von Hand mit 0.7, dem Grenzwert einer Berechnung; η_i = 0.8 ist der
Grenzwert ohne Prüfung der Integrität, quer zur Achse η_a,tr = 0.7: der
Querwiderstand wird immer gerechnet. Der Fuss trägt mit einem eingegebenen
Spitzendruck q_b,k = 2000 kPa (Benutzer, 2026-11-27; bis dahin gerechnet).
Der Mikropfahl hat ein Rohr 114.3 × 10 mm ohne Abrostung, bis jemand eine
angibt. Der Verformungsmodul E_s,k = 30 MN/m² ist der des Beispiels im Buch
zu Cassans Federn (Kap. 12.8); der Kopf dreht sich frei, und die Bettung
quer wächst bis 2 m unter Terrain von null an.

Die Namen der Schichten müssen nicht verschieden sein, wie bei der Setzung:
die Werte tragen die Nummer der Schicht.

Seit 2026-11-27 ist das Grundwasser ein Material, eine Flüssigkeit, wie beim
Grundbruch: statt γ_w = 10 kN/m³ wählt der Pfahl das Wasser des Projekts.
Ob jede Schicht schwerer ist als es, prüft der Aufbau
([[opencivil.projekt.aufbau.pfahl]]) – nur er kennt sein Gewicht.

## Inhalt

### PfahlschichtEintrag

```python
@dataclass
class PfahlschichtEintrag(Festigkeitswerte)
```

Eine Schicht des Baugrunds, vom Terrain an nach unten – siehe
[[opencivil.pfahl.boden#Pfahlschicht|Pfahlschicht]]. Womit sie traegt, erbt sie
von [[opencivil.projekt.boden#Festigkeitswerte|Festigkeitswerte]], wie Grundbruch
und Boeschung.

- `IM_ORT = T('Schicht')`
- `VORGABEN = JE_SCHICHT`
- `name: str`
- `d: float = bereich(20.0, heisst=T('Dicke d'), einheit=M, ueber=0.0)`
- `gamma: float = bereich(20.0, heisst=T('Raumlast γ'), einheit=KN_PRO_M3, ueber=0.0)`
- `mantel: Mantel = Mantel.RECHNEN`
- `q_s: float = bereich(50.0, heisst='q_s,k', einheit=KPA, ab=0.0)`
- `K: float = bereich(0.5, heisst='K', ab=0.0)`
- `delta_faktor: float = bereich(1.0, heisst="δ/φ'_k", ab=0.0, bis=1.0)` – Höchstens eins: zwischen Pfahl und Boden reibt es nie stärker als im Boden – nach Vorgabe, nicht nachgeschlagen.
- `alpha: float = bereich(0.6, heisst='α', ab=0.0, bis=1.0)` – Höchstens eins: die Adhäsion erreicht höchstens die Scherfestigkeit – nach Vorgabe, nicht nachgeschlagen.
- `E_s: float = bereich(30.0, heisst=T('Verformungsmodul E_s,k'), einheit=MN_PRO_M2, …`

### PfahlkombinationEintrag

```python
@dataclass
class PfahlkombinationEintrag(Beschreibung)
```

Eine Einwirkung auf den Pfahlkopf: die Normalkraft in kN, Druck positiv,
die Querkraft in kN und das Moment in kNm – siehe
[[opencivil.pfahl.pfahl#Kombination|Kombination]].

- `IM_ORT = T('Kombination')`
- `name: str`
- `N_Ed: float = bereich(1000.0, heisst='Normalkraft N_Ed, Druck positiv', einheit=KN)`
- `H_Ed: float = bereich(0.0, heisst='Querkraft H_Ed', einheit=KN)`
- `M_Ed: float = bereich(0.0, heisst='Moment M_Ed', einheit=KNM)`
- `aktiv: bool = True` – Ob die Kombination gerechnet wird. Ausgeschaltet bleibt sie stehen.

### PfahlEintrag

```python
@dataclass
class PfahlEintrag(BauteilEintrag)
```

Ein Einzelpfahl in seinem Baugrund, mit seinen Einwirkungen – siehe Dateikopf.

- `BEZEICHNUNG = T('Pfahl')`
- `STAMM = T('Pfahl')`
- `VORGABEN = VORGABEN`
- `kennung: str`
- `name: str`
- `art: Pfahlart = Pfahlart.BOHRPFAHL`
- `beton: str = materialfeld('beton', wirkt=wenn('art', Pfahlart.BOHRPFAHL))` – Kennung des Betons – er wirkt nur beim Bohrpfahl.
- `stahl: str = materialfeld('betonstahl')` – Kennung des Stahls: die Längsbewehrung des Bohrpfahls, das Tragglied des Mikropfahls.
- `D: float = bereich(900.0, heisst=T('Durchmesser D'), einheit=MM, ueber=0.0)`
- `L: float = bereich(10.0, heisst=T('Länge L'), einheit=M, ueber=0.0)`
- `t_K: float = bereich(1.0, heisst=T('Tiefe des Kopfs t_K'), einheit=M, ab=0.0)`
- `t_w: float = bereich(0.0, heisst=T('Tiefe des Grundwassers t_w'), einheit=M, ab=0.…`
- `wasser: str = materialfeld('fluessigkeit')` – Kennung des Grundwassers, einer Flüssigkeit – bis 2026-11-27 die Zahl γ_w.
- `grundlage: Grundlage = Grundlage.BERECHNUNG`
- `umrechnung: Umrechnung = Umrechnung.GRUNDLAGE` – Ob η_a der Grenzwert der Grundlage ist oder [[opencivil.projekt.pfahl#PfahlEintrag|eta_a]] von Hand.
- `eta_a: float = bereich(0.7, heisst='η_a', ueber=0.0, bis=1.0)` – Von Hand höchstens der Grenzwert der Grundlage – das weist schon die Maske ab und prüft [[opencivil.projekt.pfahl#PfahlEintrag.regeln|regeln]]. Aus der Grundlage zählt er nicht.
- `R_ak: float = bereich(1000.0, heisst=T('R_a,k auf Druck'), einheit=KN, ab=0.0)`
- `R_ak_zug: float = bereich(500.0, heisst=T('R_a,k auf Zug'), einheit=KN, ab=0.0)`
- `spitze: Spitze = Spitze.EINGEBEN`
- `abscheren: Abscheren = Abscheren.OERTLICH`
- `q_b: float = bereich(2000.0, heisst='q_b,k', einheit=KPA, ab=0.0)`
- `eta_i: float = bereich(0.8, heisst='η_i', ueber=0.0, bis=ETA_I_HOECHSTENS)`
- `n: int = bereich(12, heisst=T('Zahl der Stäbe n'), ab=1)`
- `phi_l: float = bereich(20.0, heisst=T('⌀ der Stäbe'), einheit=MM, ueber=0.0)`
- `c: float = bereich(75.0, heisst=T('Überdeckung c'), einheit=MM, ab=0.0)`
- `phi_w: float = bereich(10.0, heisst=T('⌀ der Wendel'), einheit=MM, ab=0.0)`
- `s_w: float = bereich(150.0, heisst=T('Ganghöhe der Wendel s_w'), einheit=MM, ueber…`
- `tragglied: Tragglied = Tragglied.ROHR`
- `d_a: float = bereich(114.3, heisst=T('Aussendurchmesser d_a'), einheit=MM, ueber=0…`
- `t_r: float = bereich(10.0, heisst=T('Wanddicke t'), einheit=MM, ueber=0.0)`
- `dt: float = bereich(0.0, heisst=T('Abrostung Δt'), einheit=MM, ab=0.0)`
- `kopf: Kopf = Kopf.FREI`
- `t_red: float = bereich(2.0, heisst=T('Tiefe der Abminderung t_red'), einheit=M, ab=0…`
- `eta_tr: float = bereich(0.7, heisst='η_a,tr', ueber=0.0, bis=1.0)` – Höchstens der Grenzwert einer Berechnung: R_tr,k wird immer aus den Schichten gerechnet (SIA 267:2013, 9.5.2.3.2) – das prüft [[opencivil.projekt.pfahl#PfahlEintrag.regeln|regeln]].
- `beschreibung: str = ''` – Freier Text – geht in keine Rechnung ein.
- `schichten: List[PfahlschichtEintrag] = field(default_factory=list)` – Vom Terrain an nach unten.
- `kombinationen: List[PfahlkombinationEintrag] = field(default_factory=list)`

#### PfahlEintrag.neu

```python
@classmethod
def neu(cls, kennung: str='', name: str='', *, sprache: str='de') -> 'PfahlEintrag'
```

Ein frischer Pfahl, wie die Oberflaeche ihn anlegt: mit einer Schicht und einer Kombination.

#### PfahlEintrag.schichten_tragen

```python
@property
def schichten_tragen(self) -> bool
```

Ob die Festigkeit der Schichten in eine Rechnung eingeht: ohne R_a,k
aus einem Versuch immer, mit ihm nur, wenn eine Kombination den Pfahl
quer belastet – der Erdwiderstand quer kommt aus den Schichten.

#### PfahlEintrag.bohrpfahl

```python
@property
def bohrpfahl(self) -> bool
```

#### PfahlEintrag.schicht

```python
def schicht(self, name: str, **felder: Any) -> PfahlschichtEintrag
```

Eine Schicht unten anfügen – Dicke in m, Raumlast in kN/m³, Winkel in
Grad, Spannungen in kPa, den Verformungsmodul in MN/m²; `verhalten`
und `mantel` als Wort, wie in der Datei: `verhalten="undrainiert"`.

#### PfahlEintrag.kombination

```python
def kombination(self, name: str, *, N_Ed: float, H_Ed: float=0.0, M_Ed: float=0.0) -> PfahlkombinationEintrag
```

Eine Kombination anfügen – N_Ed und H_Ed in kN, Druck positiv, M_Ed in kNm.

#### PfahlEintrag.boden_unter_dem_fuss

```python
@property
def boden_unter_dem_fuss(self) -> bool
```

Ob die Schichten tiefer reichen als der Fuss – nur dann trägt ihn Boden.

#### PfahlEintrag.fallnamen

```python
def fallnamen(self) -> List[Fallnamen]
```

Die Namen der Kombinationen muessen sich unterscheiden.

#### PfahlEintrag.regeln

```python
def regeln(self, wo: str) -> Iterator[ProjektFehler]
```

Hält auf, was mehrere Felder zusammen unmöglich machen, bevor daraus
ein Widerstand wird. Wie beim Grundbruch vor dem Rechnen und nicht
beim Öffnen: eine Datei mit unmöglichen Zahlen soll sich öffnen und
korrigieren lassen. Zuletzt, was an Boden noch fehlt
([[opencivil.projekt.pfahl#PfahlEintrag._baugrund|_baugrund]]). Jede dieser Meldungen hält nur den Pfahl auf,
nicht das Projekt ([[opencivil.projekt.aufbau.kern#Aufbau.unfertig|unfertig]]).

#### PfahlEintrag._baugrund

```python
def _baugrund(self, wo: str) -> Iterator[ProjektFehler]
```

Was einem gerechneten R_a,k an Boden noch fehlt. Bis 2026-11-19 hielt
es das ganze Projekt auf, bis 2026-11-20 fragte die Baufunktion
eigens danach. Mit R_a,k aus einem Versuch fehlt nichts: dann braucht
es die Schichten nur quer.

#### PfahlEintrag._festigkeiten

```python
def _festigkeiten(self, wo: str) -> Iterator[ProjektFehler]
```

Was jede Schicht haben muss, damit ihr Widerstand eine Zahl wird.

#### PfahlEintrag._bewehrung

```python
def _bewehrung(self, wo: str) -> Iterator[ProjektFehler]
```

Die Längsstäbe müssen im Kreis Platz haben, ohne sich zu berühren.

#### PfahlEintrag._tragglied

```python
def _tragglied(self, wo: str) -> Iterator[ProjektFehler]
```

Das Tragglied muss nach der Abrostung noch Stahl haben und im Verpresskörper liegen.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.pfahl.boden]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.projekt.boden]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.fallnamen]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.namen]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.pfahl]]
- [[opencivil.projekt.baukasten]]
- [[opencivil.projekt.frueher]]
- [[opencivil.projekt.projekt]]
