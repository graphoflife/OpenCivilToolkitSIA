---
erzeugt: d2c502ee72be
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/holz_an_blech.py
> ein Holz, das an Blechen hängt.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/holz_an_blech.py)

## VERANTWORTUNG

Was Schlitzblech ([[opencivil.verbindungen.arten.schlitzblech|.schlitzblech]]) und Bleche aussen
([[opencivil.verbindungen.arten.aussenbleche|.aussenbleche]]) über das Holz hinaus ([[opencivil.verbindungen.arten.holzende|.holzende]]) teilen: die
Ränder der Bleche, ihre Bausteine und welches Blech wie viel bekommt.


## EINHEITEN

SI-Basis.

## Inhalt

### randfelder

```python
def randfelder() -> List[Feld]
```

Die Ränder der Bleche.

### Blechende

```python
@dataclass(frozen=True)
class Blechende(Holzende)
```

Dazu die Bleche: ihre Dicke und ihre Ränder.

- `t: float`
- `e_x: float`
- `e_z: float`
- `BLECH: ClassVar[str] = ''` – Wie ein Blech in den Nachweisen heisst.
- `GESCHLITZT: ClassVar[bool] = False` – Ob das Holz Schlitze hat.

#### Blechende.gemeinsam

```python
@staticmethod
def gemeinsam(w: SimpleNamespace, zahl: Any) -> Dict[str, Any]
```

#### Blechende.h_p

```python
@property
def h_p(self) -> float
```

Die Höhe der Bleche.

#### Blechende.zu_klein

```python
def zu_klein(self) -> Dict[str, float]
```

Dazu die Ränder im Blech.

#### Blechende.pruefen

```python
def pruefen(self) -> List[str]
```

#### Blechende.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

#### Blechende.lochraster

```python
@property
def lochraster(self) -> Optional[float]
```

Wo die Bleche Lochbleche sind: der Abstand ihrer Löcher.

#### Blechende.eindringung

```python
@property
def eindringung(self) -> Optional[float]
```

Wie tief die Stifte von jeder Seite her im Holz stecken, wo sie nicht durchgehen.

#### Blechende.bausteine

```python
def bausteine(self, holzart: Callable[[str], Holzart]) -> Bausteine
```

#### Blechende.wirkung

```python
def wirkung(self, k: Verbindungskombination, je_blech: float) -> Wirkung
```

Dasselbe, und was davon das Blech mit dem Anteil `je_blech` bekommt:
in seinen Löchern und am Gelenk.

### HolzAnBlech

```python
class HolzAnBlech(Holzverbindung)
```

Ein Holz an Blechen – `stoffe` je Rolle: `holz` und `blech`.

- `MASSE = (*Holzverbindung.MASSE, 't')`

#### HolzAnBlech.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### HolzAnBlech.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `BLECHRAND = 1.4` – So viele Lochdurchmesser bis zum Rand des Blechs, mindestens (nach Vorgabe, wie bei den Schrauben des Stahlbaus).

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.material.holz]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_holz]]

## Gebraucht von

- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.holz_bild]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.schlitzblech]]
