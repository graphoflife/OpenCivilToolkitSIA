---
erzeugt: e34ea5fc877e
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/decke.py
> eine Decke wird Rechnung.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/decke.py)

## VERANTWORTUNG

Aus einem [[opencivil.projekt.decke#DeckeEintrag|DeckeEintrag]] das Modell der
Streifenmethode in SI ([[opencivil.projekt.aufbau.decke#modell_von|modell_von]]) und das Bauteil im Rechenwerk
([[opencivil.projekt.aufbau.decke#bauen|bauen]]). Hart scheitert nur ein Verweis auf einen Beton, den es im
Projekt nicht gibt – wie im Balkensystem. Was der Decke selbst fehlt –
ein Knoten, eine Platte ohne Beton, ein Lastfall –, steht in ihren
Meldungen, und der Rest des Projekts rechnet. Die Regeln der Lastfaelle
teilt sie mit dem Balkensystem ([[opencivil.projekt.aufbau.faelle]]).

## Inhalt

### modell_von

```python
def modell_von(eintrag: DeckeEintrag, gebaeude: Optional[Gebaeudelasten]=None, faelle: Optional[Faelle]=None) -> Tuple[Decke, List[Meldung]]
```

Die Decke der Beschreibung in SI – E und Gewicht der Platten null, die
kommen beim Rechnen von ihrem Beton. Ein Teil, das auf einen Knoten
zeigt, den es nicht gibt, fehlt im Modell; die Meldung sagt es – auch
bei einem Schnitt, der sonst in keine Rechnung eingeht. Eine
Last heisst im Modell nach ihrer Kennung, eine auf der ganzen Platte
nach dieser; eine Last, deren Lastfall es nicht gibt, und ein Beiwert
dafuer bleiben mit einem Hinweis weg.

### _betone

```python
def _betone(eintrag: DeckeEintrag, aufbau: Aufbau) -> Tuple[Dict[str, Baustoff], List[Meldung]]
```

Je Platte ihr Beton – und eine Meldung an jeder Platte, deren Wahl nicht
stimmt, nach derselben Regel wie bei jedem Bauteil ([[opencivil.projekt.aufbau.kern#materialgrund|materialgrund]]).
Bis 2026-11-19 hielt ein geloeschter Beton die ganze Decke an, ohne zu
sagen, an welcher Platte – und das Zeichenfenster zeigte nichts mehr.

### bauen

```python
def bauen(art: 'Bauteilart', eintrag: DeckeEintrag, aufbau: Aufbau) -> Bauteil
```

Eine Decke: ihr Modell, ihre Betone, angemeldet im Rechenwerk.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.decke.modell]]
- [[opencivil.decke.werk]]
- [[opencivil.material.basis]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.aus_schnee_wind]]
- [[opencivil.projekt.aufbau.faelle]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.zeichnung]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.projekt.aufbau]]
