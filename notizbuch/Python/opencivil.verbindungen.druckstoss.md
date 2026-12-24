---
erzeugt: fa5c3eebb128
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/druckstoss.py
> woraus ein Druckstoss zweier Hölzer für seine Nachweise besteht.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/druckstoss.py)

## VERANTWORTUNG

Die Flächen, an denen zwei Hölzer aufeinander drücken ([[opencivil.verbindungen.mittel.querdruck|.mittel.querdruck]]),
wie sie gerechnet werden, und die Ausklinkung eines Trägers darüber
([[opencivil.verbindungen.mittel.kerbe|.mittel.kerbe]]). Davon lesen die Nachweise ([[opencivil.verbindungen.nachweise_druck|.nachweise_druck]]).


## EINHEITEN

SI-Basis.

## Inhalt

### Druckstoss

```python
@dataclass(frozen=True)
class Druckstoss
```

Zwei Hölzer, die aufeinander drücken.

- `flaechen: Tuple[Union[Druckflaeche, Stirnflaeche], ...]`
- `anhang_c: bool`
- `groesser: bool` – Ob sich das Holz stärker eindrücken darf.
- `abheben: str` – Was gilt, wenn die Kraft abhebt statt drückt, ein Satz.
- `kerbe: Optional[Kerbe] = None`

### Druckwirkung

```python
class Druckwirkung(NamedTuple)
```

Was eine Kombination bewirkt: die Kraft in der Fuge, Druck positiv, N.

- `F: float`


## Braucht

- [[opencivil.verbindungen.mittel.kerbe]]
- [[opencivil.verbindungen.mittel.querdruck]]

## Gebraucht von

- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.nachweise_druck]]
