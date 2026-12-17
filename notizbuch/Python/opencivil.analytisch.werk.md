---
erzeugt: 54af48c7a1c7
art: modul
tags: [modul]
---
> [!abstract] opencivil/analytisch/werk.py
> das Balkensystem analytisch im Rechenwerk.
> Paket [[opencivil.analytisch]] · [Quelltext](../../opencivil/analytisch/werk.py)

## VERANTWORTUNG

Was ein analytisches System im Rechenwerk anmeldet: eine Prozedur, die es
genau rechnet ([[opencivil.analytisch.rechnung#rechnen|rechnen]]) und ihre
Herleitung schreibt ([[opencivil.analytisch.herleitung|herleitung]]). Werte mit
Einheit gibt es keine, also auch keine Definitionen; die Prozedur ist Ziel
unter ihrer ID.


## DAS ERGEBNIS

kommt als Befund in die Loesung ([[opencivil.analytisch.werk#AnalytischerBefund|AnalytischerBefund]]); die Bilder
und die Uebersicht lesen es dort ([[opencivil.web.analytischdaten]]).
Die Extremwerte eines Falls rechnet er einmal, wenn jemand sie braucht –
die Herleitung und die Bilder brauchen dieselben. Ein bewegliches System
ist ein Ergebnis mit Meldung und keine Ausnahme: der Rest des Projekts
rechnet weiter.

## Inhalt

### AnalytischerBefund

```python
@dataclass
class AnalytischerBefund
```

Was die Rechnung fand: das System, wie es gerechnet wurde, und sein Ergebnis.

- `system: System`
- `ergebnis: Ergebnis`
- `_extreme: Dict[str, Dict[str, Dict[str, Extreme]]] = field(default_factory=dict, repr=False)`

#### AnalytischerBefund.extreme

```python
def extreme(self, fall: str) -> Dict[str, Dict[str, Extreme]]
```

Je Stab und Groesse die Extremwerte eines Falls – einmal gerechnet.

### AnalytischeProzedur

```python
class AnalytischeProzedur(Prozedur)
```

Das ganze System, genau gerechnet und aufgeschrieben.

- `THEMA = THEMA`

#### AnalytischeProzedur.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

### AnalytischesSystem

```python
class AnalytischesSystem(Rechenobjekt)
```

Ein analytisches Balkensystem, fertig fuer das Rechenwerk.

- `WAS = T('Balkensystem analytisch')`

#### AnalytischesSystem.abschnitt

```python
def abschnitt(self) -> Abschnitt
```

#### AnalytischesSystem.ziele

```python
def ziele(self) -> List[str]
```

Was ein Lauf rechnen muss: das System.

#### AnalytischesSystem.rechnen_und_schreiben

```python
def rechnen_und_schreiben(self, p: Protokoll) -> Ausfuehrung
```

Das System gerechnet und die Herleitung geschrieben. Haelt eine
Meldung der Beschreibung die Rechnung auf, bleibt es bei ihr.


## Konstanten

- `THEMA = T('Balkensystem analytisch')` – Wo die Formeln in der Formelsammlung stehen.

## Braucht

- [[opencivil.analytisch.extremwerte]]
- [[opencivil.analytisch.herleitung]]
- [[opencivil.analytisch.modell]]
- [[opencivil.analytisch.rechnung]]
- [[opencivil.core.berechnung]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.projekt.aufbau.balkensystem_analytisch]]
- [[opencivil.web.analytischdaten]]
