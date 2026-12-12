---
erzeugt: 764ee6532fb5
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/sprache/teile.py
> die Sätze einer Sprache, aus ihren Teilen.
> Paket [[opencivil.core.sprache]] · [Quelltext](../../opencivil/core/sprache/teile.py)

## VERANTWORTUNG

Die Übersetzungen einer Sprache stehen in ihrem Paket unter `saetze/`, je
Gebiet des Codes eine Datei: `projekt.py` für die Sätze aus
`opencivil/projekt/`, `seite_bs.py` für die aus `web/js/bs_*.js`
(`werkzeug/sprachquellen.py`, `gebiet`). Jede Datei hat ihr `SAETZE`;
[[opencivil.core.sprache.teile#saetze_aus|saetze_aus]] legt sie zusammen. So wächst keine Datei auf Tausende
Zeilen, und wer die Sätze einer App sucht, findet sie an einem Ort.

Ein Teil hat keinen Docstring: er erklärt nichts, und das Notizbuch zeigt
nur Module, die etwas erklären ([[opencivil.notizbuch.bibliothek]]).

Ein Satz in zwei Teilen ist ein Fehler, schon beim Laden: welche
Übersetzung gälte, hinge sonst an der Reihenfolge der Dateien.

## Inhalt

### saetze_aus

```python
def saetze_aus(paket: str) -> Dict[str, str]
```

Die `SAETZE` aller Teile unter `<paket>.saetze`, zusammengelegt.

### neu_laden

```python
def neu_laden(paket: str) -> None
```

Lädt die Teile und das Paket neu – für Werkzeuge, die eben einen Teil schrieben.


## Braucht

- [[opencivil.core.sprache.text]]

## Gebraucht von

- [[opencivil.core.sprache.en]]
- [[opencivil.core.sprache.fr]]
- [[opencivil.core.sprache.it]]
