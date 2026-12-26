---
erzeugt: 745bafe5edb2
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/von_stabenden.py
> die Kombinationen einer Verbindung aus einem Balkensystem.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/von_stabenden.py)

## VERANTWORTUNG

Was eine Verbindung von den Stabenden eines Balkensystems nimmt
([[opencivil.projekt.aus_system#VonStabendenEintrag|VonStabendenEintrag]]), wird hier zu
Kombinationen ([[opencivil.projekt.aufbau.von_stabenden#von_stabenden|von_stabenden]]): je Kombination der Tragsicherheit die
Kräfte an jedem gewählten Ende ([[opencivil.stabwerk.stabende]]), neben
denen von Hand. Die Balkensysteme sind schon gebaut, wenn eine Verbindung an
die Reihe kommt ([[opencivil.projekt.aufbau#Konstanten|BAUTEILE]]).


## WELCHE QUERKRAFT

Eine Verbindung nimmt eine Querkraft: längs des Stegs oder, beim
Stützenfuss wählbar, längs der Flansche. Im Raum liegt der Steg eines Profils
in z, in der Ebene, wo es sich um seine starke Achse biegt. Ist es in der
Ebene kein Profil mit zwei verschiedenen Achsen, zählt seine einzige
Querkraft, wie auch immer die Verbindung steht.


## WAS SIE NICHT TRÄGT

Wirkt am Ende etwas, das die Verbindung nicht aufnimmt – ein Moment an einem
Gelenk, eine Querkraft quer zum Steg, eine Torsion –, rechnet sie nicht,
rot, mit der Grösse und dem Ort. Weggelassen gäbe es ein Urteil, das nicht
stimmt (Plan vom 2026-12-22).

## Inhalt

### VonStabenden

```python
@dataclass
class VonStabenden
```

Was eine Verbindung aus ihrem Balkensystem nahm – oder warum nichts.

- `quelle: ClassVar[str] = 'aus_system'` – Unter welchem Namen die Seite es liest.
- `system: str` – Sein Name; leer, wenn es das System nicht mehr gibt.
- `nimmt: Tuple[str, ...]` – Ob die Verbindung ein Moment nimmt.
- `kraefte: List[Tuple[str, Endkraefte]] = field(default_factory=list)` – Je Kombination und Ende die Kräfte, mit ihrem Namen – eindeutig in der Verbindung.
- `ohne: str = ''` – Warum keine Kombination kommt, ein Satz – leer, wenn eine kommt.
- `hinweise: List[str] = field(default_factory=list)` – Was dazu grau dasteht, je ein Satz: warum keine kommt, welcher Stab fehlt, ein anderes Profil.

#### VonStabenden.eingesetzt

```python
def eingesetzt(self, eintrag: VerbindungEintrag) -> VerbindungEintrag
```

Die Verbindung mit diesen Kombinationen neben ihren eigenen.

#### VonStabenden.sammlung

```python
def sammlung(self) -> Sammlung
```

Alle, die aus dem System kommen: jeder Nachweis zeigt nur die massgebende.

#### VonStabenden.aeusserste

```python
def aeusserste(self) -> List[Tuple[str, Endkraefte]]
```

#### VonStabenden.verborgen

```python
def verborgen(self) -> frozenset
```

Die Namen der Kombinationen, die keine der äussersten sind.

#### VonStabenden.herleitung

```python
def herleitung(self, id: str, **angaben: Any) -> Stabendenherleitung
```

### sammlung_aus

```python
def sammlung_aus(namen: FrozenSet[str]) -> Sammlung
```

Die Kombinationen `namen` kommen aus einem Balkensystem: gezeigt wird die massgebende.

### von_stabenden

```python
def von_stabenden(eintrag: VerbindungEintrag, aufbau: Aufbau, wo: str) -> Optional[VonStabenden]
```

Was die Verbindung `eintrag` aus ihrem Balkensystem nimmt – `None` ohne System.

### _querkraft

```python
def _querkraft(eintrag: VerbindungEintrag, querschnitt: Any) -> str
```

Welche Querkraft eines Stabs mit diesem Querschnitt die Verbindung nimmt – siehe Dateikopf.

### querkraft_der

```python
def querkraft_der(eintrag: VerbindungEintrag) -> str
```

Welche Querkraft die Verbindung nimmt, wo z in ihrem Steg liegt.

### _alles_getragen

```python
def _alles_getragen(kraefte: List[Endkraefte], nimmt: Sequence[str], wo: str) -> None
```

Wirft rot, wo an einem Ende etwas wirkt, das die Verbindung nicht aufnimmt – das Grösste.

### _andere_profile

```python
def _andere_profile(eintrag: VerbindungEintrag, staebe: dict) -> List[str]
```

Je Stab ein Satz, der im System ein anderes Stahlprofil hat als hier.


## Konstanten

- `EINHEIT = {'V_y': 'kN', 'V_z': 'kN', 'T': 'kNm', 'M_y': 'kNm', 'M_z': 'kNm'}` – Wie eine Schnittgrösse in der Meldung heisst: ihr Zeichen und ihre Einheit.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.sprache]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.systemkombinationen]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.staebe]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.stabwerk.stabende]]
- [[opencivil.verbindungen.arten]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stahlknoten]]
- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.projekt.aufbau.vom_knoten]]
