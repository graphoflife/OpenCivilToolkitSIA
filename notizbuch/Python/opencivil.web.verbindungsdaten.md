---
erzeugt: 455149033930
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/verbindungsdaten.py
> was die Oberfläche von einer Verbindung zeichnet.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/verbindungsdaten.py)

## VERANTWORTUNG

Die Sichten ihres Bilds ([[opencivil.verbindungen.zeichnung]]), in mm, und
die Legende darunter. Rechnet sie nicht – ein Abstand ist zu klein, ein Stahl
fehlt –, kommt das Bild aus den eingegebenen Zahlen ([[opencivil.web.verbindungsdaten#trotzdem|trotzdem]]): so
sieht man, welcher Abstand es ist.

Gerechnet wird hier nichts, was nicht der Kern schon weiss.

## Inhalt

### leer

```python
def leer(meldungen: List[Dict[str, Any]]) -> Dict[str, Any]
```

Eine Verbindung, die nicht rechnet: nur die Meldungen, warum.

### trotzdem

```python
def trotzdem(eintrag: VerbindungEintrag) -> Dict[str, Any]
```

Das Bild aus den eingegebenen Zahlen – keines, wo ein Profil nicht geht.

### situation

```python
def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Was die Zeichnung einer Verbindung braucht.

### _legende

```python
def _legende(verbindung: Any, befund: Verbindungsbefund) -> List[list]
```

Der Hebelarm, und in welcher Kombination eine Schraube oder ein Stabdübel am meisten bekommt.

### katalog

```python
def katalog() -> Dict[str, Any]
```

Die Wahlen einer Verbindung – je ein Schalter –, zuerst ihre Paarungen,
je mit ihren Arten, dann je Art die eigenen; die Reihen mit I-Profilen und
die Hilfe.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.projekt]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.stahlprofile.formen]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.web.anzeige]]

## Gebraucht von

- [[opencivil.web.katalogdaten]]
- [[opencivil.web.zeichendaten]]
