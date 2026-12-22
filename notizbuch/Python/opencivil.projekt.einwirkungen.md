---
erzeugt: 5452319b4846
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/einwirkungen.py
> Lastfälle mit ihrer Einwirkung, und Kombinationen, die sich daraus bilden.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/einwirkungen.py)

## VERANTWORTUNG

Was die beiden Balkensysteme, die Decke und die Wand an ihren Fällen mehr
haben als das Balkensystem analytisch ([[opencivil.projekt.faelle]]): ein
Lastfall sagt, welche Einwirkung er ist ([[opencivil.projekt.einwirkungen#EinwirkungsfallEintrag|EinwirkungsfallEintrag]]),
eine Kombination, wofür sie gilt ([[opencivil.projekt.einwirkungen#ArtkombinationEintrag|ArtkombinationEintrag]]), und der
Schalter `automatisch`, ob sich dazu alle Kombinationen nach SIA 260 selbst
bilden ([[opencivil.einwirkungen.kombinationen]]). Die von Hand bleiben
daneben und zählen gleich (Benutzer, 2026-12-22). Gebildet werden sie beim
Bauen ([[opencivil.projekt.aufbau.faelle]]); gespeichert sind sie nie.

## Inhalt

### EinwirkungsfallEintrag

```python
@dataclass
class EinwirkungsfallEintrag(LastfallEintrag)
```

Ein Lastfall und welche Einwirkung er ist. Das Eigengewicht ist ständig, was hier auch steht.

- `einwirkung: Einwirkung = Einwirkung.OFFEN`
- `kategorie: Kategorie = Kategorie.A` – Nur bei einer Nutzlast.
- `h_0: float = bereich(500.0, heisst=T('Bezugshöhe h₀'), einheit=M, ueber=0.0)` – Nur beim Schnee, und nur, solange keine seiner Lasten aus einem Gebäude der App «Schnee und Wind» kommt: sonst gilt dessen Höhe.
- `gamma: float = bereich(GAMMA_Q, heisst='γ_Q', ab=0.0)`
- `psi_0: float = bereich(0.7, heisst='ψ_0', ab=0.0, bis=1.0)`
- `psi_1: float = bereich(0.7, heisst='ψ_1', ab=0.0, bis=1.0)`
- `psi_2: float = bereich(0.7, heisst='ψ_2', ab=0.0, bis=1.0)` – Nur bei eigenen Beiwerten. Vorgegeben sind die ψ von Erd- und Wasserdruck (SIA 260:2013, Tabelle 2).

#### EinwirkungsfallEintrag.wirkt

```python
@property
def wirkt(self) -> Einwirkung
```

Welche Einwirkung er ist.

### ArtkombinationEintrag

```python
@dataclass
class ArtkombinationEintrag(LastkombinationEintrag)
```

Eine Kombination von Hand, und wofür sie gilt.

- `art: Grenzzustand = Grenzzustand.TRAGSICHERHEIT`

### MitEinwirkungen

```python
class MitEinwirkungen(MitFaellen)
```

Der Baukasten dazu – für ein Bauteil mit dem Schalter `automatisch`.

- `LASTFALL = EinwirkungsfallEintrag`
- `KOMBINATION = ArtkombinationEintrag`
- `AUTOMATISCH: Mapping[Grenzzustand, Wahl] = {a: a for a in Grenzzustand}` – Welche Kombinationen sich bilden, und welche `art` sie an diesem Bauteil haben.
- `automatisch: bool`
- `lastfaelle: List[EinwirkungsfallEintrag]`

#### MitEinwirkungen.automatische_faelle

```python
def automatische_faelle(self, sprache: str='de') -> Dict[Grenzzustand, str]
```

Die Fälle eines Bauteils, wie der Benutzer es angelegt bekommt:
Eigengewicht, Auflast und Nutzlast, und die Kombinationen bilden sich
selbst (Benutzer, 2026-12-22). Zurück kommt je Grenzzustand die
Kennung der Kombination mit der Nutzlast, ungünstig – für seine
ersten Diagramme.

#### MitEinwirkungen.einwirkungsfaelle

```python
def einwirkungsfaelle(self, hoehen: Mapping[str, tuple]) -> List[Einwirkungsfall]
```

Die Lastfälle mit ihren Beiwerten – ohne die, deren Einwirkung noch
offen ist. `hoehen`: je Lastfall Schnee, dessen Lasten aus einem
Gebäude kommen, dessen Name und Bezugshöhe in m.

### _fall

```python
def _fall(lf: EinwirkungsfallEintrag, hoehe: Any) -> Einwirkungsfall
```

Ein Lastfall mit den Beiwerten seiner Einwirkung.


## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.einwirkungen.nutzlast]]
- [[opencivil.projekt.faelle]]
- [[opencivil.projekt.felder]]

## Gebraucht von

- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau.faelle]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.web.zeichendaten]]
