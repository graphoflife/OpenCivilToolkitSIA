---
erzeugt: cce640c25e70
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/profilstoss.py
> ein I-Profil, mit geschraubten Laschen gestossen.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/profilstoss.py)

## VERANTWORTUNG

Zwei gleiche Stücke eines I-Profils stossen stumpf aneinander. Laschen an
beiden Flanschen und beidseits des Stegs gehen über die Fuge und sind auf
beiden Seiten gleich verschraubt. Der Stoss trägt Moment, Querkraft und
Normalkraft; wie sie sich verteilen, sagt [[opencivil.verbindungen.stoss]].


## DIE KRÄFTE

N, V und M gelten in der Mitte des Stosses.


## DIE FORM

x ab der Mitte des Stosses, längs des Trägers, z ab seiner Achse nach oben. Gerechnet
wird eine Seite, die andere ist ihr Spiegelbild.


## EINHEITEN

SI-Basis; die Masse der Profile kommen in mm.

## Inhalt

### Flanschlaschen

```python
class Flanschlaschen(Wahl)
```

Wo an einem Flansch Laschen liegen.

- `AUSSEN = ('aussen', beschriftung(T('Nur aussen')), T('Je Flansch eine Lasche a…`
- `BEIDSEITS = ('beidseits', beschriftung(T('Aussen und innen')), T('Dazu innen zwei…`

### Momentweg

```python
class Momentweg(Wahl)
```

Was das Moment über den Stoss trägt.

- `ALLE = ('alle', beschriftung(T('Flansche und Steg')), T('Jeder Teil nimmt so…`
- `FLANSCHE = ('flansche', beschriftung(T('Nur die Flansche')), T('Die Laschen an d…`

### abstandsfelder

```python
def abstandsfelder(groesse: Schraubengroesse, abstaende: Abstandswahl, fuge: str='') -> List[Feld]
```

Die Abstände, mit der Fuge, wo `fuge` sie beschreibt.

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse einer Seite des Stosses in m – das Profil in mm, wie die Tabelle es gibt.

- `profil: Profil`
- `schraube: Schraube`
- `am_flansch: Schraubenbild` – Zwei Reihen, um `w` auseinander.
- `am_steg: Schraubenbild`
- `e_1: float`
- `g: float`
- `t_L: float`
- `b_L: float`
- `t_S: float`
- `t_I: float = 0.0` – Ohne Laschen innen null.
- `b_I: float = 0.0`
- `nur_flansche: bool = False` – Ob die Flansche das ganze Moment tragen.
- `kontakt: bool = False` – Ob die Stücke aufeinander stehen und der Druck durch die Fuge geht.
- `ROLLE: ClassVar[str] = 'traeger'` – Unter welchem Namen sein Stahl steht.
- `FLANSCH: ClassVar[str] = T('Flansch des Trägers')`
- `STEG: ClassVar[str] = T('Steg des Trägers')`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.profilstoss#Form|Profilstoss.WAHLEN]]) und je Feld seiner Zahl in m.

#### Form._mit_kontakt

```python
@classmethod
def _mit_kontakt(cls, wahl: SimpleNamespace) -> bool
```

Ein Träger ist kein Druckglied: seine Stücke berühren sich nicht.

#### Form.mass

```python
def mass(self, zeichen: str) -> float
```

Ein Mass des Profils, m.

#### Form.innen

```python
@property
def innen(self) -> bool
```

Ob es auch innen am Flansch Laschen hat.

#### Form.w

```python
@property
def w(self) -> float
```

#### Form.z

```python
@property
def z(self) -> float
```

Zwischen den Achsen der Flansche.

#### Form.h_w

```python
@property
def h_w(self) -> float
```

Der Steg zwischen den Flanschen.

#### Form.A

```python
@property
def A(self) -> float
```

Die Fläche des Profils, mit den Ausrundungen.

#### Form.h_S

```python
@property
def h_S(self) -> float
```

Die Höhe der Laschen am Steg.

#### Form.x_1

```python
@property
def x_1(self) -> float
```

Von der Mitte des Stosses zu den ersten Schrauben.

#### Form.L_K

```python
@property
def L_K(self) -> float
```

Die längste Strecke einer Lasche ohne Schrauben.

#### Form.laenge

```python
def laenge(self, bild: Schraubenbild) -> float
```

Die Länge der Laschen mit den Schrauben `bild` auf jeder Seite.

#### Form.rand_aussen

```python
@property
def rand_aussen(self) -> float
```

Vom Loch zum seitlichen Rand der äusseren Lasche.

#### Form.rand_flansch

```python
@property
def rand_flansch(self) -> float
```

Vom Loch zum Rand des Flanschs – und der Laschen innen, die dort bündig sind.

#### Form.w_mindestens

```python
def w_mindestens(self) -> float
```

Wie weit die Reihen am Flansch auseinander stehen müssen, damit die Muttern neben dem Steg liegen.

#### Form.zu_klein

```python
def zu_klein(self) -> Dict[str, float]
```

Je Abstand unter seinem Mindestwert (Tabelle 17) diesen Mindestwert, m.

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Form._laschen_innen

```python
def _laschen_innen(self) -> List[str]
```

Ob die Laschen innen zwischen Ausrundung und Rand passen und um die Schrauben genug breit sind.

#### Form._laschen_am_steg

```python
def _laschen_am_steg(self) -> List[str]
```

Ob die Laschen am Steg und ihre Muttern zwischen den Flanschen Platz haben.

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

Was diese Verbindung nicht prüft, je ein Satz.

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Ansicht, Blick von oben und Schnitt.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

#### Form.stoss

```python
def stoss(self) -> Stoss
```

Seine Bausteine – welcher Teil von M und N durch den Steg geht, ohne die Ausrundungen.

#### Form._bleche_am_flansch

```python
def _bleche_am_flansch(self) -> Tuple[Lochblech, ...]
```

Die Laschen und der Flansch, durch die dieselben Schrauben gehen.

#### Form._quer

```python
def _quer(self, linie: Linie) -> Tuple[Riss, ...]
```

Der Riss durch beide Löcher unter der Kraft quer zum Steg, die nur ein Kontaktstoss bringt.

### Traegerstoss

```python
class Traegerstoss(Verbindung)
```

Ein Träger, mit Laschen gestossen – `stoffe` je Rolle: `traeger` und `blech`.

- `WAS = T('Trägerstoss')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('traeger', 'groesse', 'klasse', 'fuge', 'abstaende', 'laschen', 'mom…`
- `NACHWEISE = pruefungen.NACHWEISE`
- `MASSE = ('t_L', 'b_L', 't_I', 'b_I', 't_S', 'w', 'p_1', 'p_z', 'e_1', 'g')`
- `NIMMT = ('V', 'N', 'M')`
- `KRAEFTE = (Kraftspalte(Mathe('V_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.V), Krafts…`
- `traeger: Profil`
- `groesse: Schraubengroesse`
- `klasse: Festigkeitsklasse`
- `fuge: Scherfuge`
- `abstaende: Abstandswahl`
- `laschen: Flanschlaschen`
- `momentweg: Momentweg`

#### Traegerstoss.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Dazu der Elastizitätsmodul der Laschen: unter Druck können sie knicken.

#### Traegerstoss.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Traegerstoss.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Die Laschen, und welcher Teil von M und N durch den Steg geht.

#### Traegerstoss.zum_druck

```python
@staticmethod
def zum_druck(f: Form) -> Sequence[str]
```

Welchen Weg der Druck nimmt, je ein Satz.

#### Traegerstoss.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```

### hinweise

```python
def hinweise(f: Form, e: Eingaben) -> List[str]
```

Was auffällt, ohne ein Nachweis zu sein.


## Konstanten

- `MUTTERHOEHE = 1.1` – Wie weit eine Mutter mit Scheibe und dem Ende der Schraube vorsteht, als Teil des Durchmessers.
- `UNGLEICH_AB = 1.25` – So verschieden dürfen die Flächen der Laschen aussen und innen sein, bis ein Hinweis steht (nach Vorgabe).
- `SCHRAUBEN = Gruppe(T('Schrauben im Stoss'), _schrauben)` – Die Zahlen eines Stosses, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
- `LASCHEN = (Gruppe(T('Laschen am Flansch'), _am_flansch, nach=('laschen',)), Gru…`
- `VORGABEN = (SCHRAUBEN, Gruppe(T('Abstände der Schrauben'), _abstaende, nach=('gr…`
- `HILFE = {'bauteile': {'zeilen': [[T('Träger'), T('ein I-Profil, auf beiden Se…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten.auflage]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.profilstoss_bild]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.nachweise_stoss]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.stoss]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_stahl]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.profilstoss_bild]]
- [[opencivil.verbindungen.arten.stuetzenstoss]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Anteil des Stegs am Moment]] · `Traegerstoss.form_schreiben`
- [[Anteil des Stegs an der Normalkraft]] · `Traegerstoss.form_schreiben`
- [[Hebelarm der Flansche]] · `Traegerstoss.form_schreiben`
- [[Hebelarm der Schrauben am Steg eines Stosses]] · `Traegerstoss.form_schreiben`
- [[Höhe der Laschen am Steg]] · `Traegerstoss.form_schreiben`
- [[Länge der Laschen eines Stosses]] · `Traegerstoss.form_schreiben`
