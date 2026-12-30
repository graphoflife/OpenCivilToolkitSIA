---
erzeugt: 1dbd6b6bac43
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/betonierfuge.py
> eine Betonierfuge unter Schub, mit oder ohne Stäbe.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/betonierfuge.py)

## VERANTWORTUNG

Die Fuge aus [[opencivil.verbindungen.arten.fuge|.fuge]], die V überträgt und dazu Druck oder Zug: Haftung,
Reibung und die Stäbe, die sie zusammenhalten, auf beiden Seiten für sich
verankert. Ein Moment braucht einen Bewehrungsanschluss
([[opencivil.verbindungen.arten.bewehrungsanschluss|.bewehrungsanschluss]]).


## EINHEITEN

SI-Basis.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form(fuge.Form)
```

Die Fuge, ihre Stäbe auf beiden Seiten verankert.

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

### Betonierfuge

```python
class Betonierfuge(fuge.Betonverbindung)
```

Eine Fuge unter V und N.

- `WAS = T('Betonierfuge')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `MASSE = ('b', 'd', 'D', 's', 'l_u', 'l_o')`
- `NIMMT = ('V', 'N')`
- `KRAEFTE = (Kraftspalte(Mathe('N_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.N), Krafts…`


## Konstanten

- `VORGABEN = (Gruppe(T('Fuge'), fuge.masse_der_fuge), Gruppe(T('Stäbe durch die Fu…`
- `HILFE = {'fuge': {'zeilen': hilfe.FUGE}, 'staebe': {'zeilen': [*hilfe.FUGENST…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.latex]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.fuge]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.hilfe]]

## Gebraucht von

- [[opencivil.projekt.verbindung_beton]]
- [[opencivil.verbindungen.arten]]
