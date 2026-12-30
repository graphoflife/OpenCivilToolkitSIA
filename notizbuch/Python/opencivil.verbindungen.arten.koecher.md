---
erzeugt: b5c83e3b2747
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/koecher.py
> eine Stütze aus Beton, eingespannt in einem Köcher.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/koecher.py)

## VERANTWORTUNG

Eine vorgefertigte Stütze steckt in einem Becher aus Beton und ist darin
vergossen. Er steht auf der Fundamentplatte. Das Gleichgewicht darin steht in
[[opencivil.verbindungen.koecher|koecher]], die Nachweise in
[[opencivil.verbindungen.nachweise_koecher|nachweise_koecher]].


## DIE KRÄFTE

N, V und M gelten am oberen Rand des Köchers. V und M drehen im gleichen Sinn,
ohne Rücksicht auf ihre Vorzeichen. N ist als Druck negativ.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Der Verguss trägt wie eine Mörtelfuge 0.6 · f_cd. Die Normalkraft geht ganz
durch den Fuss der Stütze, auch bei rauer Schalung.


## EINHEITEN

SI-Basis; die Vorgaben in mm.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form
```

Der Köcher und seine Masse in m.

- `koecher: Koecher`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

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

Schnitt und Grundriss.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Koecherfuss

```python
class Koecherfuss(Verbindung)
```

Eine Stütze in einem Köcher – `stoffe` je Rolle: `beton` und `betonstahl`.

- `WAS = T('Köcher')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('schalung',)`
- `NACHWEISE = NACHWEISE`
- `MASSE = ('h', 'b', 't', 'd_w', 't_m', 'n_o', 'D_r')`
- `NIMMT = ('V', 'N', 'M')`
- `KRAEFTE = (Kraftspalte(Mathe('V_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.V), Krafts…`
- `schalung: Schalung`

#### Koecherfuss.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Koecherfuss.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Koecherfuss.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORGABEN = (Gruppe(T('Stütze im Köcher'), _stuetze), Gruppe(T('Köcher und Vergus…`
- `HILFE = {'stuetze': {'zeilen': [[T('Stütze'), T('vorgefertigt, rechteckig. Di…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.koecher_bild]]
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.koecher]]
- [[opencivil.verbindungen.mittel.unterlage]]
- [[opencivil.verbindungen.nachweise_koecher]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.stabwerk]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_beton]]
- [[opencivil.verbindungen.arten]]
