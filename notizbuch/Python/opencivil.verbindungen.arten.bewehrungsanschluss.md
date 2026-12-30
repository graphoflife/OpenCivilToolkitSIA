---
erzeugt: d67e7d1250cd
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/bewehrungsanschluss.py
> eine Wand auf ihrem Fundament, mit Anschlussbewehrung.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/bewehrungsanschluss.py)

## VERANTWORTUNG

Die Fuge aus [[opencivil.verbindungen.arten.fuge|.fuge]] mit Stäben, die im älteren Beton verankert sind und
im neueren mit dessen Bewehrung übergreifen: sie trägt auch ein Moment. Für
jede Wand, Decke oder Stütze, die später an einen Beton anschliesst.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Die Bewehrung über der Fuge hat denselben Durchmesser und dieselbe Teilung und
liegt an den Stäben an.


## EINHEITEN

SI-Basis.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form(fuge.Form)
```

Die Fuge, ihre Stäbe oben gestossen.

- `H: float = 0.0`

#### Form.eigene

```python
@classmethod
def eigene(cls, w: SimpleNamespace, zahl: Callable[[str], float]) -> Dict[str, Any]
```

#### Form.teilung_ab

```python
def teilung_ab(self, s: Staebe) -> float
```

Neben jedem Stab liegt der, mit dem er übergreift.

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

### Bewehrungsanschluss

```python
class Bewehrungsanschluss(fuge.Betonverbindung)
```

Eine Fuge unter V, N und M.

- `WAS = T('Bewehrungsanschluss')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `MASSE = ('b', 'd', 'H', 'D', 's', 'l_u', 'l_o')`
- `NIMMT = ('V', 'N', 'M')`
- `KRAEFTE = (Kraftspalte(Mathe('N_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.N), Krafts…`
- `gestossen = True`
- `plastisch: bool`

#### Bewehrungsanschluss.form_schreiben

```python
def form_schreiben(self, b, e, p: Protokoll, w: Zwischenwerte) -> None
```


## Konstanten

- `VORGABEN = (Gruppe(T('Fuge'), _fuge), Gruppe(T('Stäbe durch die Fuge'), fuge.mas…`
- `HILFE = {'fuge': {'zeilen': hilfe.FUGE}, 'staebe': {'zeilen': [*hilfe.FUGENST…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.fuge]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.mittel.anker]]

## Gebraucht von

- [[opencivil.projekt.verbindung_beton]]
- [[opencivil.verbindungen.arten]]
