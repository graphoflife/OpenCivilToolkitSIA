---
erzeugt: 9d9d9b7778f2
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
def trotzdem(eintrag: VerbindungEintrag, form: Any=None) -> Dict[str, Any]
```

Das Bild dessen, was schon gebaut ist, sonst aus den eingegebenen Zahlen – keines, wo ein Profil nicht geht.

### situation

```python
def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]
```

Was die Zeichnung einer Verbindung braucht.

### _von_aussen

```python
def _von_aussen(teil: Any) -> Dict[str, Any]
```

Was die Kachel «Aus dem Balkensystem» oder «Aus dem Stahlknoten» zeigt – leer ohne
beides: zu welcher Wahl es gehört (nach einer anderen gilt es nicht mehr), die grauen
Sätze, wie viele Kombinationen gerechnet sind, und die äussersten in kN und kNm.

### _legende

```python
def _legende(verbindung: Any, befund: Verbindungsbefund) -> List[list]
```

Was unter dem Bild steht, je Art – ohne Rechnung nichts.

### _am_meisten

```python
def _am_meisten(verbindung: Any, befund: Verbindungsbefund, wirkt: Callable[[Any], Schnittkraefte]) -> Optional[Dict[str, Any]]
```

In welcher Kombination eine Schraube oder ein Stabdübel am meisten bekommt, und wie viel.

### katalog

```python
def katalog() -> Dict[str, Any]
```

Die Wahlen einer Verbindung – je ein Schalter –, zuerst ihre Paarungen,
je mit ihren Arten, dann je Art die eigenen; die Reihen mit I-Profilen und
die Hilfe.


## Konstanten

- `_LEGENDEN = {Fahnenblech: _an_schrauben, Stirnplatte: _an_der_platte, Winkelansch…` – Je Art, was unter ihrem Bild steht.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.projekt]]
- [[opencivil.projekt.artteil]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.projekt.verbindung_frei]]
- [[opencivil.stahlprofile.formen]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.stahlprofile.winkel]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.arten.auflage]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.arten.betonierfuge]]
- [[opencivil.verbindungen.arten.bewehrungsanschluss]]
- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.koecher]]
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.nagelstoss]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.arten.schwelle]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.arten.versatz]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.frei.fugen]]
- [[opencivil.verbindungen.frei.teile]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.holzfuss]]
- [[opencivil.verbindungen.koecher]]
- [[opencivil.verbindungen.mittel.anker]]
- [[opencivil.verbindungen.mittel.formteil]]
- [[opencivil.verbindungen.mittel.kopfbolzen]]
- [[opencivil.verbindungen.mittel.nagel]]
- [[opencivil.verbindungen.mittel.querdruck]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.mittel.vollgewinde]]
- [[opencivil.verbindungen.stuetzenknoten]]
- [[opencivil.web.anzeige]]

## Gebraucht von

- [[opencivil.web.katalogdaten]]
- [[opencivil.web.zeichendaten]]
