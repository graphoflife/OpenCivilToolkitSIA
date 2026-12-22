---
erzeugt: 894b51872790
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/bauteil.py
> eine Verbindung im Rechenwerk.
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/bauteil.py)

## VERANTWORTUNG

Was jede Verbindung gleich macht, welche Art sie auch ist: sie meldet ihre
Zahlen an und die Kennwerte ihrer Stähle, je Stahl unter seiner Rolle
(`f_y_blech`), und rechnet in einer Prozedur ihren Befund
([[opencivil.verbindungen.bauteil#Verbindungsbefund|Verbindungsbefund]]): die Form, die Bausteine der Nachweise
([[opencivil.verbindungen.bausteine|.bausteine]]) und je Kombination, was in Schrauben und Naht wirkt. Eine
Art ([[opencivil.verbindungen.arten|.arten]]) erbt und sagt, wie ihre Form daraus wird.


## EINHEITEN

Die Vorgaben in den Einheiten ihrer Felder, sonst SI-Basis.

## Inhalt

### Verbindungskombination

```python
@dataclass(frozen=True)
class Verbindungskombination
```

Was eine Verbindung überträgt, als Bemessungswerte: V und N, N als Zug positiv.

- `name: str`
- `V: Groesse`
- `N: Groesse`

#### Verbindungskombination.kennung

```python
@property
def kennung(self) -> str
```

### Verbindungsbefund

```python
@dataclass
class Verbindungsbefund
```

Was die Prozedur einer Verbindung findet – ohne `bausteine`, wo die Masse nicht passen.

- `form: Any`
- `meldungen: List[str] = field(default_factory=list)` – Warum sie nicht rechnet.
- `hinweise: List[str] = field(default_factory=list)`
- `bausteine: Optional[Bausteine] = None`
- `wirkungen: Dict[str, Wirkung] = field(default_factory=dict)` – Je Kennung einer Kombination, was sie bewirkt.
- `biegt_den_steg: bool = False` – Ob das Gelenk so liegt, dass die Naht ein Moment in den Steg bringen muss.

#### Verbindungsbefund.bereit

```python
@property
def bereit(self) -> bool
```

### Verbindung

```python
class Verbindung(Rechenobjekt)
```

Eine Verbindung, fertig für das Rechenwerk. `staehle` je Rolle ihr
Stahl, `vorgaben` je Feld der Vorgaben seine Zahl, wie sie eingegeben
ist; `wahlen` die Wahlen, nach denen sich die Vorgaben richten, je unter
ihrem Namen.

- `WAS = T('Verbindung', zusammenhang='stahlbau')`
- `VORGABEN: ClassVar[Tuple[Gruppe, ...]] = ()`

#### Verbindung.baustoffe

```python
@property
def baustoffe(self) -> Sequence[Baustoff]
```

#### Verbindung.abschnitt

```python
@property
def abschnitt(self) -> Abschnitt
```

#### Verbindung.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Was die Rechnung und die Nachweise lesen: alle Vorgaben und je Rolle die Kennwerte.

#### Verbindung.rechnen_und_schreiben

```python
def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Verbindungsbefund
```

#### Verbindung.nachweise

```python
def nachweise(self) -> List[Verbindungsnachweis]
```

Die Nachweise dieser Art, in der Folge ihrer Herleitung.


## Konstanten

- `THEMA = T('Verbindungen', zusammenhang='stahlbau')` – Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
- `KENNWERTE = ('f_y', 'tau_y', 'f_u', 'f_yd', 'gamma_M1', 'gamma_M2')` – Was die Nachweise je Stahl lesen.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wert]]
- [[opencivil.material.basis]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.nachweise]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.uebersicht]]
- [[opencivil.web.verbindungsdaten]]
