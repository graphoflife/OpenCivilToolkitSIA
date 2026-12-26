---
erzeugt: db0b47164e01
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/traegerende.py
> das Ende eines Trägers, voll oder ausgeklinkt.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/traegerende.py)

## VERANTWORTUNG

Wo am Ende eines I-Trägers sein Steg frei ist, wie hoch er dort noch ist und
ob er am tragenden Bauteil Platz hat. Ein Nebenträger, dessen Oberkante auf
der des Hauptträgers liegt, stösst mit seinem Flansch an dessen Flansch: man
klinkt ihn aus, oben oder oben und unten. Fahnenblech, Stirnplatte und
Winkelanschluss teilen sich, was hier steht.


## WAS DIE AUSKLINKUNG ÄNDERT

Der Block, der aus dem Steg reisst, hat nicht mehr den Flansch als Rand,
sondern die Kante der Ausklinkung (SIA 263:2013, 6.2.4.3). Und an ihrem Ende
trägt nur, was übrig ist – der Steg mit einem Flansch oder der Steg allein –
die Querkraft und ihr Moment ([[opencivil.verbindungen.bausteine#Restquerschnitt|Restquerschnitt]]).


## EINHEITEN

SI-Basis, Höhen ab der Achse des Trägers; die Masse der Profile kommen in mm.

## Inhalt

### Ausklinkung

```python
class Ausklinkung(Wahl)
```

Was am Ende des Trägers wegfällt.

- `KEINE = ('keine', beschriftung(T('Nicht ausgeklinkt')), T('Der Träger behält …`
- `OBEN = ('oben', beschriftung(T('Oben ausgeklinkt')), T('Der obere Flansch fä…`
- `BEIDSEITS = ('beidseits', beschriftung(T('Oben und unten ausgeklinkt')), T('Beide…`

#### Ausklinkung.schneidet

```python
@property
def schneidet(self) -> bool
```

### Traegerende

```python
@dataclass(frozen=True)
class Traegerende
```

Ein I-Profil und was an seinem Ende wegfällt, m – `None`: dort bleibt der Flansch.

- `profil: Profil`
- `laenge: float = 0.0`
- `oben: Optional[float] = None`
- `unten: Optional[float] = None`

#### Traegerende.aus

```python
@classmethod
def aus(cls, profil: Profil, ausklinkung: Ausklinkung, zahl: Callable[[str], float]) -> 'Traegerende'
```

#### Traegerende.h

```python
@property
def h(self) -> float
```

#### Traegerende.t_w

```python
@property
def t_w(self) -> float
```

#### Traegerende.ausgeklinkt

```python
@property
def ausgeklinkt(self) -> bool
```

#### Traegerende.flansch

```python
@property
def flansch(self) -> float
```

Von der Kante des Trägers bis dahin, wo sein Steg gerade ist.

#### Traegerende.hoehe

```python
@property
def hoehe(self) -> float
```

Wie hoch der Träger an seinem Ende noch ist.

#### Traegerende._kante

```python
def _kante(self, tiefe: Optional[float]) -> float
```

Von der Achse bis zum Rand des Stegs: zur Ausklinkung oder innen an den Flansch.

#### Traegerende.pruefen

```python
def pruefen(self, oben: float, h_p: float) -> List[str]
```

Ob die Ausklinkung Flansch und Ausrundung wegnimmt, und ob ein Blech der
Höhe `h_p`, `oben` unter der Oberkante, auf den geraden Steg passt.

#### Traegerende.am_steg

```python
def am_steg(self, tragend: Profil, spalt: float, laengs: bool, kein_platz: Callable[[float, float, float], str]) -> List[str]
```

Ob der Träger, `spalt` vor dem Steg des `tragend`-en Profils, neben
dessen Flanschen Platz hat: `laengs` mit seiner Höhe – an einem
Hauptträger –, sonst mit seiner Breite, an einer Stütze. Ausgeklinkt
zählt, was übrig ist, soweit die Ausklinkung über die Flansche
hinausreicht. `kein_platz` macht den Satz aus dem Platz, was er
braucht und wie weit die Flansche vorstehen, je in mm.

#### Traegerende.rand

```python
def rand(self, bild: Schraubenbild, versatz: float) -> Optional[float]
```

Von der äussersten Schraube zur näheren Kante einer Ausklinkung, längs
des Stegs. Sein Mindestwert ist eingehalten, sobald das Blech mit
seinem Randabstand auf den Steg passt ([[opencivil.verbindungen.arten.traegerende#Traegerende.pruefen|pruefen]]).

#### Traegerende.nicht_geprueft

```python
def nicht_geprueft(self) -> List[str]
```

#### Traegerende.schreiben

```python
def schreiben(self, p: Protokoll) -> None
```

Wovon die Nachweise an einer Ausklinkung ausgehen.

#### Traegerende.steg

```python
def steg(self, bild: Schraubenbild, versatz: float, e_T: float) -> Lochblech
```

Der Steg mit den Schrauben `bild`, deren Mitte um `versatz` über der
Achse liegt, `e_T` vor seinem Ende. Der Block geht von der untersten
Schraube nach oben; ist auch unten ausgeklinkt, zählt der kürzere Weg.

#### Traegerende.rest

```python
def rest(self, spalt: float) -> Optional[Restquerschnitt]
```

Was am Ende der Ausklinkung trägt, `spalt` neben der Auflagerkraft – sonst nichts.


## Konstanten

- `REFERENZ_RADIUS = 'SIA 263/1:2013, 5.5'`
- `TOLERANZ = 1e-09` – So viel darf ein Mass daneben liegen, bevor es nicht mehr passt, m.
- `VORGABEN = (Gruppe(T('Ausklinkung'), _felder, nach=('ausklinkung',)),)` – Die Zahlen der Ausklinkung – ohne sie keine.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.gruppe]]

## Gebraucht von

- [[opencivil.projekt.verbindung]]
- [[opencivil.verbindungen.arten.auflage]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.fahnenblech_bild]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stirnplatte_bild]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.web.verbindungsdaten]]
