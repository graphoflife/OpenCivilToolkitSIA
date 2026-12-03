---
erzeugt: 86b43d83ccaf
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/grundbruch.py
> ein Grundbruchnachweis, wie die Oberflaeche ihn beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/grundbruch.py)

## VERANTWORTUNG

Der [[opencivil.projekt.grundbruch#GrundbruchEintrag|GrundbruchEintrag]]: Boden, Fundament, Gelaende und Grundwasser
als Zahlen, dazu die Einwirkungskombinationen – als speicherbare
Datenklasse. Gerechnet wird in [[opencivil.geotechnik.fundament]] und den
Nachweisen [[opencivil.geotechnik.grundbruch|grundbruch]] und
[[opencivil.geotechnik.gleiten|gleiten]].

Die Vorgaben der Felder hat der Benutzer genannt (2026-10-16): phi_k = 30°,
gamma_phi = 1.2, c = 0, gamma_c = 1.5, gamma = 21 und gamma_w = 10 kN/m³,
b = L = 1 m, t = t_1 = 0, N_Ed = 1000 kN, T_Ed = 200 kN, alpha = beta = 0.
delta_k/phi_k = 1 ist dazugekommen, damit sich T_Rd rechnen laesst: SIA
267:2013, 8.4.1.1, nennt 1 fuer eine raue Sohle mit dem Bruch im Boden und
1/2 bis 2/3 fuer eine glatte mit dem Bruch in der Fuge; das Buch etwa 2/3
bis 1 (Kap. 9.2.18).

Am 2026-11-19 der Schalter drainiert/undrainiert, wie beim Pfahl (Benutzer):
undrainiert mit s_u = 50 kPa, der Vorgabe des Pfahls, und gamma_cu = 1.5
nach SIA 267:2013, 5.3.2.2, Tabelle 1.

Seit 2026-11-27 ist das Wasser ein Material, eine Fluessigkeit
([[opencivil.material.fluessigkeit]]): statt gamma_w = 10 kN/m³ waehlt der
Grundbruch das Wasser des Projekts. Ob der Boden schwerer ist als es, prueft
der Aufbau ([[opencivil.projekt.aufbau.grundbruch]]) – nur er kennt das
Gewicht des Wassers.

## Inhalt

### GrundbruchkombinationEintrag

```python
@dataclass
class GrundbruchkombinationEintrag(Beschreibung)
```

Eine Einwirkung auf das Fundament: N normal zur Sohle, T in ihrer Richtung, in kN.

- `IM_ORT = 'Kombination'`
- `name: str`
- `N_Ed: float = bereich(1000.0, heisst='Druckkraft N_Ed', einheit=KN, ueber=0.0)`
- `T_Ed: float = bereich(200.0, heisst='T_Ed, in Richtung von Bild 9.2.15,', einheit=K…`
- `aktiv: bool = True` – Ob die Kombination gerechnet wird. Ausgeschaltet bleibt sie stehen.

### GrundbruchEintrag

```python
@dataclass
class GrundbruchEintrag(BauteilEintrag)
```

Ein Flachfundament auf seinem Baugrund, mit seinen Einwirkungen.

- `BEZEICHNUNG = 'Grundbruch'`
- `STAMM = 'Fundament'`
- `ERSTE_MATERIALIEN = {'wasser': 'fluessigkeit'}`
- `kennung: str`
- `name: str`
- `verhalten: Verhalten = Verhalten.DRAINIERT` – Womit der Boden trägt: drainiert mit phi_k und c_k, undrainiert mit s_u – derselbe Schalter wie beim Pfahl (Benutzer, 2026-11-19). Bis dahin hiess phi = 0 undrainiert, und c galt dann als s_u.
- `phi_k: float = bereich(30.0, heisst='φ_k', einheit=GRAD, ab=0.0, unter=90.0)` – Reibungswinkel, charakteristisch, in Grad – drainiert.
- `gamma_phi: float = bereich(1.2, heisst='Partialfaktor γ_φ', ueber=0.0)` – Partialfaktor des Reibungswinkels – SIA 267:2013, 5.3.2.2.
- `c_k: float = bereich(0.0, heisst='Kohäsion c', einheit=KPA, ab=0.0)` – Kohäsion, charakteristisch, in kPa – drainiert, und nur, wo sie dauerhaft wirkt (SIA 267:2013, 8.5.1.6).
- `gamma_c: float = bereich(1.5, heisst='Partialfaktor γ_c', ueber=0.0)` – Partialfaktor der Kohäsion.
- `s_u: float = bereich(50.0, heisst='s_u,k', einheit=KPA, ab=0.0)` – Undrainierte Scherfestigkeit, charakteristisch, in kPa – undrainiert.
- `gamma_cu: float = bereich(1.5, heisst='Partialfaktor γ_cu', ueber=0.0)` – Partialfaktor der undrainierten Scherfestigkeit – SIA 267:2013, 5.3.2.2, Tabelle 1. Bis 2026-11-19 galt dafür gamma_c, mit demselben Wert.
- `gamma: float = bereich(21.0, heisst='Raumlast γ', einheit=KN_PRO_M3, ueber=0.0)` – Raumlast des Bodens in kN/m³, über und unter dem Wasser dieselbe: unter ihm zählt gamma - gamma_w. Das Buch nimmt dort die gesättigte Raumlast (Kap. 1.4); mit der feuchten wird gamma' etwas kleiner, auf der sicheren Seite.
- `wasser: str = materialfeld('fluessigkeit')` – Die Kennung des Grundwassers, einer Fluessigkeit – nur drainiert, fuer gamma': undrainiert gelten totale Spannungen, das Wasser wirkt dort nicht. Bis 2026-11-27 stand hier die Zahl gamma_w = 10 kN/m³.
- `q_Ed: float = bereich(0.0, heisst='Auflast q_Ed', einheit=KPA, ab=0.0)` – Auflast neben dem Fundament in kPa. Sie zählt nur, wenn sie dauernd und auf beiden Seiten mindestens über L_Gl liegt (Kap. 9.2.5); sie wirkt günstig.
- `b: float = bereich(1.0, heisst='Breite b', einheit=M, ueber=0.0)` – Breite des Fundaments in m – die kürzere Seite.
- `L: float = bereich(1.0, heisst='Länge L', einheit=M, ueber=0.0)` – Länge des Fundaments in m.
- `t1: float = bereich(0.0, heisst='Tiefe t_1', einheit=M, ab=0.0)` – Tiefe des höchsten möglichen Grundwasserspiegels unter Terrain, in m.
- `t: float = bereich(0.0, heisst='Tiefe t', einheit=M, ab=0.0)` – Tiefe der Fundamentsohle unter Terrain, in m.
- `alpha: float = bereich(0.0, heisst='α', einheit=GRAD, ab=0.0, unter=90.0)` – Neigung der Sohle in Grad, positiv gegen T ansteigend (Bild 9.2.15).
- `beta: float = bereich(0.0, heisst='β', einheit=GRAD, ab=0.0, unter=90.0)` – Neigung des Geländes in Grad, positiv vom Fundament weg abfallend.
- `delta_faktor: float = bereich(1.0, heisst='δ_k/φ_k', ueber=0.0)` – Sohlreibungswinkel im Verhältnis zum Reibungswinkel, delta_k/phi_k (SIA 267:2013, 8.4.1.1).
- `gamma_R: float = bereich(1.2, heisst='Widerstandsbeiwert γ_R', ab=1.0)` – Teilt den Grundbruch- und den Gleitwiderstand – SIA 267:2013, 8.5.2.1, (29), (30): in der Regel 1.0 bis 1.2, 1.0 nur bei bewährten, zuverlässigen Verfahren. Vorgabe 1.2, auf der sicheren Seite (Benutzer, 2026-12-03); bis dahin galt fest 1.0.
- `beschreibung: str = ''` – Freier Text – geht in keine Rechnung ein.
- `kombinationen: List[GrundbruchkombinationEintrag] = field(default_factory=list)`

#### GrundbruchEintrag.neu

```python
@classmethod
def neu(cls, kennung: str, name: str) -> 'GrundbruchEintrag'
```

Ein frischer Grundbruch, wie die Oberflaeche ihn anlegt: mit einer Kombination.

#### GrundbruchEintrag.kombination

```python
def kombination(self, name: str, *, N_Ed: float, T_Ed: float=0.0) -> GrundbruchkombinationEintrag
```

Eine Kombination anfügen – N normal zur Sohle, T in ihrer Richtung, in kN.

#### GrundbruchEintrag.materialien

```python
def materialien(self) -> List[str]
```

Das Wasser nur drainiert: undrainiert wirkt es nicht, wie der Beton nur am Bohrpfahl.

#### GrundbruchEintrag.drainiert

```python
@property
def drainiert(self) -> bool
```

#### GrundbruchEintrag.fallnamen

```python
def fallnamen(self) -> List[Fallnamen]
```

Die Namen der Kombinationen muessen sich unterscheiden.

#### GrundbruchEintrag.regeln

```python
def regeln(self, wo: str) -> None
```

Haelt unmoegliche Zahlen und Namen auf, bevor daraus ein Widerstand
wird – was mehrere Felder zusammen betrifft; wo jede Zahl fuer sich
liegt, steht an ihrem Feld. Vor dem Rechnen und nicht beim Oeffnen:
eine abgelegte Datei mit b = 0 oder zwei gleich benannten
Kombinationen soll sich oeffnen und korrigieren lassen.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.fallnamen]]
- [[opencivil.projekt.lesen]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.grundbruch]]
- [[opencivil.projekt.projekt]]
- [[opencivil.web.api]]
