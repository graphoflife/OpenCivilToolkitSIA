---
erzeugt: c7a6558c89b5
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/laschenstoss.py
> zwei Hölzer, mit Laschen aus Holz gestossen.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/laschenstoss.py)

## VERANTWORTUNG

Ein Stab, in der Länge gestossen: beide Enden liegen zwischen zwei gleichen
Laschen aus Holz, Bolzen gehen durch alle drei. Der Stoss ist um seine Mitte
gleich, darum genügt eine Seite. Was er mit den Blechen teilt, steht in
[[opencivil.verbindungen.arten.holzende|.holzende]].


## DIE KRÄFTE

V, N und M gelten in der Mitte des Stosses. Jede Lasche bekommt die Hälfte.
Ihr Hirnholz liegt auf der anderen Seite der Bolzen: von dort aus gesehen
zeigt V in die andere Richtung. Drücken die Stäbe in der Mitte aufeinander,
zählt das nicht: alles geht über die Bolzen.


## DIE LASCHEN

Sie sind so hoch wie der Stab und liegen mit ihm bündig. Die Bolzen drücken an
der Fuge auf sie, nicht in ihrer Achse; das biegt sie quer (SIA 265:2012,
6.1.1.10), mit der halben Dicke als Hebelarm – der Hebelarm ist nach Vorgabe,
nicht nachgeschlagen.


## EINHEITEN

SI-Basis.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form(Holzende)
```

Die Masse einer Seite des Stosses in m.

- `lagen: Laschenlagen`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.laschenstoss#Laschenstoss|Laschenstoss.WAHLEN]]) und je Feld seiner Zahl in SI.

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

#### Form.bausteine

```python
def bausteine(self, holzart: Callable[[str], Holzart]) -> Bausteine
```

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Ansicht und Schnitt der einen Seite.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Laschenstoss

```python
class Laschenstoss(MitBolzen)
```

Ein Stab zwischen zwei Laschen – `stoffe` je Rolle: `holz` und, für die Laschen, `holz_2`.

- `WAS = T('Laschenstoss')`
- `HILFE = HILFE`
- `VORGABEN = (*VORGABEN_BOLZEN, *VORGABEN_ANSCHLUSS)`
- `FORM = Form`
- `MASSE = (*MitBolzen.MASSE, 't_L')`
- `NACHWEISE = am_holz.MIT_BOLZEN`
- `HEBELARM = T('Hebelarm von der Mitte des Stosses zu den Bolzen')`
- `STEIFIGKEIT = T('Einer Seite, mit der Holzfeuchte – der ganze Stoss ist halb so ste…`

#### Laschenstoss.lagen_schreiben

```python
def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Laschenstoss.annahme

```python
def annahme(self) -> str
```

#### Laschenstoss.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORGABEN_ANSCHLUSS = (Gruppe(T('Stab'), _stab, nach=('lage', 'verstaerkung')), Gruppe(T('L…` – Die Zahlen des Stabs und der Laschen.
- `HILFE = {'holz': {'zeilen': [[T('Mitte des Stosses'), T('dort gelten V, N und…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.material.holz]]
- [[opencivil.verbindungen.arten.holz_bild]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.mit_bolzen]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.mittel.holz_an_holz]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.holz_bild]]
- [[opencivil.verbindungen.arten.nagelstoss]]
