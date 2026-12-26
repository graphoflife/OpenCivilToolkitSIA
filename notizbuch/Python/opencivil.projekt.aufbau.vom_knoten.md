---
erzeugt: 7eb07acd25f4
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/vom_knoten.py
> die Kombinationen eines Stützenfusses aus dem Stahlknoten über ihm.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/vom_knoten.py)

## VERANTWORTUNG

Sitzen gleich über der Fussplatte Streben oder Träger, fasst ein Stahlknoten sie
zusammen ([[opencivil.projekt.aufbau.stahlknoten|.stahlknoten]]): was unter seinem untersten Anschluss in der Stütze
bleibt, geht in den Fuss. Hier wird je Kombination des Knotens eine des Fusses
daraus ([[opencivil.projekt.aufbau.vom_knoten#vom_knoten|vom_knoten]]), neben denen von Hand. Der Knoten ist schon gebaut:
der Eintrag des Fusses zeigt auf ihn ([[opencivil.projekt.artteil#Artteil.bezuege|bezuege]]).


## DER WEG NACH UNTEN

Zwischen dem untersten Anschluss und der Platte wirkt nichts: N und V bleiben, das
Moment ändert sich mit V mal der Höhe. Gerechnet wird an der Unterkante der Platte,
dort gelten die Kräfte eines Fusses ([[opencivil.verbindungen.arten.stuetzenfuss]]).


## WAS ER NICHT TRÄGT

Bleibt etwas, das der Fuss nicht aufnimmt – ein Moment am gelenkigen, eine
Querkraft quer zu seiner Richtung –, rechnet er nicht, rot, mit der Grösse, wie bei
einem Stabende ([[opencivil.projekt.aufbau.von_stabenden|.von_stabenden]]).

## Inhalt

### VomKnoten

```python
class VomKnoten(VonStabenden)
```

Was ein Fuss aus dem Stahlknoten `system` nahm – oder warum nichts.

- `quelle = 'vom_knoten'`

#### VomKnoten.sammlung

```python
def sammlung(self) -> Sammlung
```

#### VomKnoten.herleitung

```python
def herleitung(self, id: str, **angaben: Any) -> Fusskraefteherleitung
```

### vom_knoten

```python
def vom_knoten(eintrag: VerbindungEintrag, aufbau: Aufbau, wo: str) -> Optional[VomKnoten]
```

Was der Fuss `eintrag` aus seinem Stahlknoten nimmt – `None` ohne Knoten.

### _rechnet_nicht

```python
def _rechnet_nicht(name: str) -> str
```

Der graue Satz, wenn der Stahlknoten `name` noch keine Kombination rechnet.

### _dieselbe_stuetze

```python
def _dieselbe_stuetze(eintrag: VerbindungEintrag, teil: Bauteil, wo: str) -> None
```

Rot, wo der Knoten mit einer anderen Stütze rechnet als der Fuss.

### _darunter

```python
def _darunter(form: Any, oberkante: float, dicke: float, wo: str) -> None
```

Rot, wo ein Anschluss des Knotens unter die Oberkante der Fussplatte reicht.

### _alles_getragen

```python
def _alles_getragen(kraefte: List[Any], nimmt: tuple, wo: str) -> None
```

Wirft rot, wo am Fuss etwas bleibt, das er nicht aufnimmt – das Grösste.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.systemkombinationen]]
- [[opencivil.projekt.aufbau.von_stabenden]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.fusskraefte]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
