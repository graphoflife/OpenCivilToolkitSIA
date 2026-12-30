---
erzeugt: 0b61c0457f7c
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/rahmenknoten.py
> ein Träger, biegesteif an den Flansch einer Stütze geschweisst.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/rahmenknoten.py)

## VERANTWORTUNG

Beide Flansche und der Steg des Trägers sind stumpf an den Flansch einer
Stütze geschweisst. Der Anschluss trägt Moment, Querkraft und Normalkraft.
Dazu, wo es sie braucht: Rippen in der Stütze auf der Höhe der Flansche, und
Bleche auf ihrem Steg. Wie sich die Kräfte verteilen, sagt
[[opencivil.verbindungen.knoten]].


## DIE KRÄFTE

N, V und M gelten an der Fläche der Stütze, nicht in ihrer Achse.


## DIE STÜTZE

Sie läuft durch, oder sie endet über dem Träger (Rahmenecke): dort trägt ihr
Steg am oberen Flansch weniger.


## DIE FORM

x ab der Fläche der Stütze zum Träger hin, z ab der Achse des Trägers nach oben.


## EINHEITEN

SI-Basis; die Masse der Profile kommen in mm.

## Inhalt

### Stuetzenende

```python
class Stuetzenende(Wahl)
```

Ob die Stütze über dem Träger weitergeht.

- `DURCH = ('durch', beschriftung(T('Stütze läuft durch')), T('Die Stütze geht ü…`
- `ENDET = ('endet', beschriftung(T('Stütze endet')), T('Eine Rahmenecke: die St…`

### Nahtart

```python
class Nahtart(Wahl)
```

Wie die Flansche des Trägers angeschweisst sind.

- `KEHLNAHT = ('kehlnaht', beschriftung(T('Kehlnähte')), T('Aussen und innen am Fla…`
- `VOLL = ('voll', beschriftung(T('Durchgeschweisst')), T('So stark wie der Fla…`

### Rippenwahl

```python
class Rippenwahl(Wahl)
```

Ob die Stütze auf der Höhe der Trägerflansche Rippen hat.

- `KEINE = ('keine', beschriftung(T('Ohne Rippen')), T('Der Steg der Stütze nimm…`
- `BEIDE = ('beide', beschriftung(T('Mit Rippen')), T('Beidseits des Stegs, auf …`

### Verstaerkung

```python
class Verstaerkung(Wahl)
```

Womit das Schubfeld verstärkt ist.

- `KEINE = ('keine', beschriftung(T('Ohne Stegblech')), T('Der Steg der Stütze t…`
- `EIN_BLECH = ('ein_blech', beschriftung(T('Ein Stegblech')), T('Ein Blech auf eine…`
- `ZWEI_BLECHE = ('zwei_bleche', beschriftung(T('Zwei Stegbleche')), T('Je ein Blech a…`

#### Verstaerkung.anzahl

```python
@property
def anzahl(self) -> int
```

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse des Knotens in m – die Profile in mm, wie die Tabelle sie gibt.

- `traeger: Profil`
- `stuetze: Profil`
- `a: float`
- `a_f: Optional[float]` – Ohne, wo die Flansche durchgeschweisst sind.
- `c_o: Optional[float]` – Ohne, wo die Stütze durchläuft.
- `eta_S: float`
- `t_R: float = 0.0`
- `b_R: float = 0.0`
- `a_R: float = 0.0`
- `n_S: int = 0`
- `t_S: float = 0.0`
- `b_S: float = 0.0`
- `a_S: float = 0.0`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.rahmenknoten#Rahmenknoten|Rahmenknoten.WAHLEN]]) und je Feld seiner Zahl in m.

#### Form.am_traeger

```python
def am_traeger(self, zeichen: str) -> float
```

Ein Mass des Trägers, m.

#### Form.an_stuetze

```python
def an_stuetze(self, zeichen: str) -> float
```

Eines der Stütze, m.

#### Form.z

```python
@property
def z(self) -> float
```

Zwischen den Achsen der Flansche des Trägers.

#### Form.mit_rippen

```python
@property
def mit_rippen(self) -> bool
```

#### Form.platz_im_steg

```python
@property
def platz_im_steg(self) -> float
```

Zwischen den Ausrundungen der Stütze.

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

Was diese Verbindung nicht prüft, je ein Satz.

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Ansicht und waagrechter Schnitt.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Rahmenknoten

```python
class Rahmenknoten(Verbindung)
```

Ein geschweisster Rahmenknoten – `stoffe`: `traeger`, `tragend` und, für Rippen und Bleche, `blech`.

- `WAS = T('Rahmenknoten')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `AM_KNOTEN = True`
- `WAHLEN = ('traeger', 'tragend', 'stuetzenende', 'flanschnaht', 'rippen', 'vers…`
- `NACHWEISE = pruefungen.NACHWEISE`
- `MASSE = ('a_f', 'a', 't_R', 'b_R', 't_S', 'b_S')`
- `NIMMT = ('V', 'N', 'M')`
- `KRAEFTE = (Kraftspalte(Mathe('V_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.V), Krafts…`
- `traeger: Profil`
- `tragend: Profil`
- `stuetzenende: Stuetzenende`
- `flanschnaht: Nahtart`
- `rippen: Rippenwahl`
- `verstaerkung: Verstaerkung`

#### Rahmenknoten.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Dazu der Elastizitätsmodul der Stütze: ihr Steg kann ausweichen.

#### Rahmenknoten.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Rahmenknoten.stelle

```python
def stelle(self, f: Form, e: Eingaben, kurz: str, am_ende: bool, frei: float, vom_ende: float) -> Stelle
```

Ein Flansch des Trägers an der Stütze, die `frei` neben ihm noch
weitergeht und `vom_ende` ab seiner Achse aufhört.

#### Rahmenknoten.knoten

```python
def knoten(self, f: Form, e: Eingaben) -> Knoten
```

#### Rahmenknoten.am_knoten

```python
def am_knoten(self, b: Verbindungsbefund) -> Optional[Knotenanschluss]
```

Sein Moment geht als Kräftepaar durch die Flansche: dazwischen liegt das Schubfeld.

#### Rahmenknoten.nachweise

```python
def nachweise(self) -> List[pruefungen.Verbindungsnachweis]
```

Ohne die Nähte von Teilen, die es nicht gibt, und die, die keinen Nachweis brauchen.

#### Rahmenknoten.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Der Hebelarm, was jeder Flansch und der Steg übertragen, und das Schubfeld.

#### Rahmenknoten._stelle_schreiben

```python
def _stelle_schreiben(self, f: Form, s: Stelle, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Was ein Flansch des Trägers an der Stütze überträgt, auf Zug und auf Druck.

#### Rahmenknoten._druck_schreiben

```python
def _druck_schreiben(self, f: Form, s: Stelle, mit: Callable[[str], str], e: Eingaben, p: Protokoll, w: Zwischenwerte) -> Any
```

Wann der Steg der Stütze unter Druck ausweicht, oder wann die Rippen knicken.

#### Rahmenknoten.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```

### _aufgerundet

```python
def _aufgerundet(si: float) -> float
```

Ein kleinstes Mass in mm, auf die Zehntel aufgerundet: das gezeigte genügt dann.

### _flaeche

```python
def _flaeche(profil: Profil) -> float
```

Die Fläche eines I-Profils mit seinen Ausrundungen, mm².


## Konstanten

- `SCHLANK_BIS = 40.0` – Wie schlank ein Stegblech höchstens ist: so beult es unter Schub in keiner Sorte (SIA 263:2013, 5.1.4.2, (42): √(4E/f_y) ist für S460 noch 42.7).
- `BEIDES_AB = 0.5` – Ab welcher Ausnützung von Schubfeld und Steg zugleich ein Hinweis steht (nach Vorgabe).
- `VORGABEN = (Gruppe(T('Nähte am Träger'), _naehte, nach=('flanschnaht',)), Gruppe…` – Die Zahlen des Knotens, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
- `HILFE = {'bauteile': {'zeilen': [[T('Träger'), T('was angeschlossen wird, ein…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.stahlbau.klasse]]
- [[opencivil.stahlbau.schub]]
- [[opencivil.stahlprofile.lage]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten.rahmenknoten_bild]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.knoten]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.mittel.krafteinleitung]]
- [[opencivil.verbindungen.nachweise_knoten]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.stuetzenknoten]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.aufbau.stahlknoten]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.projekt.verbindung_stahl]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.rahmenknoten_bild]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Anteil des Stegs am Moment eines Rahmenknotens]] · `Rahmenknoten.form_schreiben`
- [[Beitrag von Stegblechen zum Schubfeld]] · `Rahmenknoten._schubfeld_schreiben`
- [[Bezogene Schlankheit eines Rippenpaars]] · `Rahmenknoten._druck_schreiben`
- [[Fläche eines Rippenpaars mit Steg]] · `Rahmenknoten._druck_schreiben`
- [[Flanschkraft auf Druck]] · `Rahmenknoten._stelle_schreiben`
- [[Flanschkraft auf Zug]] · `Rahmenknoten._stelle_schreiben`
- [[Hebelarm eines Rahmenknotens]] · `Rahmenknoten.form_schreiben`
- [[Knicken eines Rippenpaars]] · `Rahmenknoten._druck_schreiben`
- [[Knicklänge einer Rippe]] · `Rahmenknoten._druck_schreiben`
- [[Krafteinleitung im Flansch eines Trägers]] · `Rahmenknoten._stelle_schreiben`
- [[Krafteinleitung mit Rippen]] · `Rahmenknoten._stelle_schreiben`
- [[Krafteinleitung ohne Rippen]] · `Rahmenknoten._stelle_schreiben`
- [[Mittragende Breite am Ende eines Stegs]] · `Rahmenknoten._stelle_schreiben`
- [[Mittragende Breite eines Flanschs]] · `Rahmenknoten._stelle_schreiben`
- [[Mittragende Breite eines Flanschs an Rippen]] · `Rahmenknoten._stelle_schreiben`
- [[Mittragende Breite unter einem Flansch]] · `Rahmenknoten._stelle_schreiben`
- [[Schubfeld mit Stegblechen]] · `Rahmenknoten._schubfeld_schreiben`
- [[Schubwiderstand eines Schubfelds]] · `Rahmenknoten._schubfeld_schreiben`
- [[Trägheitsradius eines Rippenpaars mit Steg]] · `Rahmenknoten._druck_schreiben`
