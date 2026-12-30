---
erzeugt: 2a924da3a6c0
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/konsole.py
> eine kurze Konsole aus Beton an einer Stütze.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/konsole.py)

## VERANTWORTUNG

Eine Last auf einer Lagerplatte, nahe an der Stütze: sie geht in einer schrägen
Strebe nach unten in die Stütze, und oben hält sie ein Zugband aus liegenden
Stäben. Gerechnet wird mit einem Stabwerk ([[opencivil.verbindungen.stabwerk|stabwerk]]),
die Nachweise stehen in [[opencivil.verbindungen.nachweise_stabwerk|nachweise_stabwerk]].


## DIE KRÄFTE

V ist die Last auf der Konsole, nach unten positiv. N wirkt an ihrer Oberfläche
waagrecht und zählt in beiden Richtungen als Zug von der Stütze weg.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Das Stabwerk selbst, siehe dort. Liegende Bügel halten die Strebe zusammen; ihre
Menge ist nicht geprüft.


## EINHEITEN

SI-Basis; die Vorgaben in mm.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse in m.

- `l_K: float`
- `h: float`
- `h_v: float`
- `b: float`
- `h_S: float`
- `a_c: float`
- `l_P: float`
- `b_P: float`
- `zugband: Zugband`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

#### Form.d

```python
@property
def d(self) -> float
```

Von der Achse des Zugbands bis unten.

#### Form.l_aussen

```python
@property
def l_aussen(self) -> float
```

Vom inneren Rand der Lagerplatte bis zum Ende der Stäbe vorn.

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Form.hinweise

```python
def hinweise(self) -> List[str]
```

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Ansicht und Grundriss.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Konsole

```python
class Konsole(Verbindung)
```

Eine Konsole an einer Stütze – `stoffe` je Rolle: `beton` und `betonstahl`.

- `WAS = T('Konsole')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('ende',)`
- `NACHWEISE = NACHWEISE`
- `MASSE = ('l_K', 'h', 'b', 'a_c', 'n', 'D')`
- `KRAEFTE = (Kraftspalte(Mathe('F_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.F), Krafts…`
- `ende: Stabende`

#### Konsole.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Konsole.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Konsole.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `REFERENZ_ABSTAND = 'SIA 262:2025, 5.2.3.2'`
- `LICHT_AB = 0.02` – So viel lichten Abstand haben zwei Stäbe mindestens, auch wenn sie dünner sind (5.2.3.2).
- `VORGABEN = (Gruppe(T('Konsole'), _konsole), Gruppe(T('Last und Lagerplatte'), _l…`
- `HILFE = {'konsole': {'zeilen': [[T('Kurz'), T('eine Konsole ist kurz, wo die …` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.konsole_bild]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.nachweise_stabwerk]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.stabwerk]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_beton]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.arten.koecher]]
- [[opencivil.verbindungen.arten.konsole_bild]]

## Formeln aus diesem Modul

- [[Statische Höhe einer Konsole]] · `Konsole.form_schreiben`
