---
erzeugt: d6daedfa1b63
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/boden.py
> welcher Boden traegt und wie, wie die Oberflaeche es beschreibt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/boden.py)

## VERANTWORTUNG

Der Boden eines Eintrags oder einer Schicht als Felder ([[opencivil.projekt.boden#Bodenwahl|Bodenwahl]]):
der Boden selbst, ein Material des Projekts ([[opencivil.material.boden]]),
und das Verhalten, mit dem er traegt – geerbt vom Boden unter einem
Fundament, von der Schicht eines Pfahls und vom Boden einer Boeschung. Die
Schicht einer Setzung waehlt nur den Boden: sie traegt nicht, sie
drueckt sich zusammen. Dazu «+ Schicht» der Setzung, des Pfahls und des
Erddrucks ([[opencivil.projekt.boden#MitSchichten|MitSchichten]]).

Bis 2026-12-11 standen die Zahlen der Festigkeit dreimal da, mit drei
Beschriftungen; bis 2026-12-18 hier einmal, als Felder jedes Eintrags –
seither traegt sie der Boden, und hier bleibt die Wahl.

## Inhalt

### Bodenwahl

```python
@dataclass(kw_only=True)
class Bodenwahl(Beschreibung)
```

Der Boden und womit er traegt ([[opencivil.geotechnik.verhalten#Verhalten|Verhalten]]):
drainiert mit φ'_k und c'_k, undrainiert mit s_u,k – die Zahlen stehen
am Boden. Was einem Boden fehlt, damit er so traegt, sagt
[[opencivil.geotechnik.verhalten#fehlende_festigkeit|fehlende_festigkeit]]. Nur mit
Namen anzugeben: sonst kaemen die Felder denen der Erben in die Quere.

- `boden: str = materialfeld('boden')` – Die Kennung des Bodens, eines Materials – bis 2026-12-18 standen hier seine Zahlen.
- `verhalten: Verhalten = Verhalten.DRAINIERT`

### MitSchichten

```python
class MitSchichten
```

Ein Eintrag mit Schichten, die je einen Boden waehlen – Setzung, Pfahl
und Erddruck: `schichten` ist ihre Liste, [[opencivil.projekt.boden#MitSchichten|SCHICHT]] die Klasse
einer Schicht.

- `SCHICHT: ClassVar[type]`
- `schichten: List[Any]`

#### MitSchichten.neu

```python
@classmethod
def neu(cls, kennung: str='', name: str='', *, sprache: str='de') -> Any
```

Ein frischer Eintrag, wie die Oberflaeche ihn anlegt: mit einer Schicht.

#### MitSchichten.schicht

```python
def schicht(self, name: str, **felder: Any) -> Any
```

Eine Schicht unten anfügen – den Boden als Kennung eines Materials,
`boden="bo1"`, die übrigen Felder wie [[opencivil.projekt.boden#MitSchichten|SCHICHT]], ein Wort wie
in der Datei: `verhalten="undrainiert"`.

#### MitSchichten.schicht_anlegen

```python
def schicht_anlegen(self, materialien: Iterable[Any]=(), sprache: str='de') -> Any
```

«+ Schicht»: unten angefuegt, mit dem ersten freien Namen in
`sprache` – «Schicht 2» – und dem ersten Boden aus `materialien`
([[opencivil.projekt.eintraege#Beschreibung.frisch|frisch]]). Bis
2026-12-18 legte die Seite sie selbst an, aus der Vorlage des
Katalogs: ohne Boden.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.geotechnik.verhalten]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.projekt.namen]]

## Gebraucht von

- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.erddruck]]
- [[opencivil.projekt.fundament]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.projekt.setzung]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.web.dienst]]
