---
erzeugt: b6166c5c2a11
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/stahlknoten.py
> die Verbindungen an einem Stahlknoten, schon gebaut.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/stahlknoten.py)

## VERANTWORTUNG

Ein Knoten ([[opencivil.projekt.verbindung_stahl#StahlknotenEintrag|StahlknotenEintrag]])
zeigt auf Verbindungen des Projekts. Sie sind gebaut, wenn er an die Reihe kommt
([[opencivil.projekt.aufbau#aufbauen|aufbauen]]); hier wird aus jeder ein
[[opencivil.verbindungen.arten.stahlknoten#Glied|Glied]] mit ihren Kräften
([[opencivil.projekt.aufbau.stahlknoten#knotenteile|knotenteile]]).


## WELCHE KOMBINATIONEN ZUSAMMENGEHÖREN

Die mit demselben Namen. Kommt eine aus einem Balkensystem, zählt der Name, den
sie dort hat: «GZT 3, L2 am Anfang» und «GZT 3, L5 am Ende» sind beide «GZT 3».
Sitzt eine Verbindung an mehreren Stabenden, ist nicht zu sagen, welches am Knoten
liegt: das bleibt offen, mit seinem Grund.


## WAS FEHLT UND WAS FALSCH IST

Fehlt eine Verbindung oder in ihr eine Kombination, zeigt der Knoten, was er
kennt, und weist nichts nach. Passt eine nicht an diese Stütze – ein anderes
Profil, ein anderer Stahl, ein Hauptträger –, ist es rot.

## Inhalt

### Knotenteile

```python
class Knotenteile(NamedTuple)
```

Was ein Knoten von seinen Verbindungen nimmt.

- `glieder: Tuple[Glied, ...]`
- `kombinationen: Sequence[Verbindungskombination] = ()`
- `hinweise: Sequence[str] = ()`
- `sammlung: Optional[Sammlung] = None`
- `offen: str = ''` – Was noch fehlt, ein Satzteil – dann ist `kombinationen` leer.

### _Platz

```python
class _Platz(NamedTuple)
```

Eine gebaute Verbindung und wo sie am Knoten sitzt.

- `eintrag: KnotenplatzEintrag`
- `name: str`
- `form: Any`
- `anschluss: Knotenanschluss`
- `kraefte: Dict[str, List[Verbindungskombination]]` – Je Kennung ihre Kombinationen – mehrere, wo sie an mehreren Stabenden sitzt.
- `aus_system: frozenset` – Welche dieser Kennungen aus einem Balkensystem kommen.

#### _Platz.glied

```python
def glied(self, paare: Sequence[Paar]=()) -> Glied
```

### knotenteile

```python
def knotenteile(eintrag: VerbindungEintrag, aufbau: Aufbau, von: Optional[VonStabenden], wo: str) -> Knotenteile
```

Die Glieder des Knotens `eintrag` und seine Kombinationen – siehe Dateikopf.

### _platz

```python
def _platz(eintrag: VerbindungEintrag, aufbau: Aufbau, p: KnotenplatzEintrag, teil: Bauteil, wo: str) -> _Platz
```

Eine Verbindung an ihrem Platz – rot, wo sie nicht an diese Stütze passt.

### _fehlt

```python
def _fehlt(aufbau: Aufbau, kennung: str, nummer: int) -> str
```

Warum ein Anschluss des Knotens noch keine gebaute Verbindung hat.

### _nichts_darueber

```python
def _nichts_darueber(eintrag: VerbindungEintrag, wo: str) -> None
```

Rot, wo die Stütze endet und doch etwas von oben kommt: weggelassen fiele es still weg.

### _unklar

```python
def _unklar(p: _Platz, schluessel: str, name: str) -> str
```

Warum ein Anschluss zu einer Kombination des Knotens keine Kräfte nennt – leer, wo er es tut.

### _uebrige

```python
def _uebrige(plaetze: Sequence[_Platz], gerechnet: set) -> List[str]
```

Je Anschluss ein Satz, der Kombinationen hat, die der Knoten nicht kennt.


## Konstanten

- `Paar = Tuple[str, Verbindungskombination]` – Eine Kombination und die Kennung, unter der sie sich mit denen der Anschlüsse trifft.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.von_stabenden]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.projekt.verbindung_stahl]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.stuetzenknoten]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
