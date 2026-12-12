---
erzeugt: a57678db6beb
art: modul
tags: [modul]
---
> [!abstract] opencivil/notizbuch/lexikonseite.py
> die Seite «Lexikon» des Notizbuchs.
> Paket [[opencivil.notizbuch]] · [Quelltext](../../opencivil/notizbuch/lexikonseite.py)

## VERANTWORTUNG

Zeigt die Fachbegriffe ([[opencivil.core.sprache.lexikon]]) zum
Durchlesen: je Begriff eine Zeile, in jeder Sprache mit Artikel, Einzahl und
Mehrzahl, so wie ein Satz sie setzt – «la dalle · les dalles». Was unsicher
ist, trägt ein «?» und steht darunter mit seinem Grund; jede Quelle steht
einmal, mit den Begriffen, die aus ihr kommen. Ändert man ein Wort in der
Tafel seiner Sprache, schreibt `python3 -m opencivil.web.bruecke` die
Seite neu.

## Inhalt

### _zelle

```python
def _zelle(schluessel: str, sprache: str) -> str
```

Ein Begriff in einer Sprache: «la dalle · les dalles», mit «?», wo unsicher.

### rumpf

```python
def rumpf() -> str
```

Der Text der Seite.

### seite

```python
def seite() -> Seite
```

Die Seite «Lexikon».


## Konstanten

- `PFAD = 'Lexikon.md'`
- `_FORMEN = {'de': ('der', 'pl'), 'en': ('sg', 'pl'), 'fr': ('le', 'les'), 'it': …` – Je Sprache die Formen einer Zelle: mit bestimmtem Artikel, wo sie einen hat.
- `_ARTIKEL_MEHRZAHL = {'de': 'die '}` – Die Mehrzahl mit Artikel, wo der Artikel nicht in der Form steckt.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.lexikon]]
- [[opencivil.notizbuch.namen]]
- [[opencivil.notizbuch.tresor]]

## Gebraucht von

- [[opencivil.notizbuch.erzeugen]]
