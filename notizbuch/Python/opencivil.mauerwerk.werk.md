---
erzeugt: 09382f427dfd
art: modul
tags: [modul]
---
> [!abstract] opencivil/mauerwerk/werk.py
> eine Mauerwerkswand im Rechenwerk.
> Paket [[opencivil.mauerwerk]] · [Quelltext](../../opencivil/mauerwerk/werk.py)

## VERANTWORTUNG

Was eine Wand im Rechenwerk anmeldet: ihre Vorgaben ([[opencivil.mauerwerk.werk#Konstanten|VORGABEN]]) –
in der Maske die Kacheln «Mauerwerk», «Ränder», «Gebrauch» und
«Konstruktion», in der Herleitung ein Kasten – und eine Prozedur, die ihre Zeichnung prüft
([[opencivil.mauerwerk.pruefen|pruefen]]), die Werte ihres Mauerwerks liest, an
den Mindestwerten misst und nach ihrer Wahl umrechnet
([[opencivil.mauerwerk.kennwerte|kennwerte]]), die Pfeiler bestimmt
([[opencivil.mauerwerk.modell#pfeiler|pfeiler]]), ihre Lasten je Lastfall und
Kombination auf Pfeiler und Stürze verteilt – die lotrechten nach
[[opencivil.mauerwerk.lasten|lasten]], die waagrechten nach
[[opencivil.mauerwerk.scheibe|scheibe]], die Querlasten je m² Wand, die des
Erdbebens nach [[opencivil.mauerwerk.querlast|querlast]] –, sagt, was zum Brand
zu sagen ist ([[opencivil.mauerwerk.brand#hinweise|hinweise]]), und die
Herleitung schreibt ([[opencivil.mauerwerk.herleitung|herleitung]]).


## DAS ERGEBNIS

kommt als Befund in die Lösung ([[opencivil.mauerwerk.werk#Wandbefund|Wandbefund]]); Zeichnung,
Zusammenfassung und Nachweise ([[opencivil.mauerwerk.nachweise|nachweise]]) lesen
es dort. Eine Wand, der etwas fehlt, ist ein Befund mit Meldung und keine
Ausnahme: der Rest des Projekts rechnet weiter.

## Inhalt

### Wandbefund

```python
@dataclass
class Wandbefund
```

Was die Rechnung fand: die Wand, ihr Mauerwerk, ihre Meldungen, Werte und Pfeiler.

- `wand: Wand`
- `mauerwerk: str` – Der Name ihres Mauerwerks.
- `material: Dict[str, float]` – Je Kurzname, was die Wand von ihrem Mauerwerk liest ([[opencivil.mauerwerk.kennwerte#Konstanten|.kennwerte.GELESEN]]).
- `werte: Wandwerte`
- `t: float` – Ihre Dicke, in m.
- `meldungen: List[Meldung]` – Was an der Zeichnung falsch ist oder fehlt – die der Beschreibung zuerst.
- `zum_mauerwerk: List[Meldung] = field(default_factory=list)` – Was zu Mauerwerk und Dicke zu sagen ist: Werte unter den Mindestwerten deklarierten Mauerwerks, eine unübliche Dicke – in der Maske bei ihren Feldern.
- `zum_erdbeben: List[Meldung] = field(default_factory=list)` – Was zum Erdbeben am Mauerwerk zu sagen ist ([[opencivil.mauerwerk.querlast#erdbebenhinweise|.querlast.erdbebenhinweise]]) – in der Maske bei den Querlasten, wo man es einstellt.
- `gezeichnet: bool = False` – Ob ihre Zeichnung rechnet: keine Meldung zu Umriss, Öffnungen oder Stürzen hält sie auf.
- `pfeiler: List[Pfeiler] = field(default_factory=list)` – Leer, solange sie nicht [[opencivil.mauerwerk.werk#Wandbefund|gezeichnet]] ist.
- `g_k: float = 0.0` – Ihr Eigengewicht je m² Ansicht, in N/m².
- `h_0: float = 0.0` – Die Schichthöhe, in m – für die Rissbreite.
- `e_u: Optional[float] = None` – Die Ausmitte am Fuss in m – `None`, wo er eingespannt ist.
- `querlasten: Dict[str, float] = field(default_factory=dict)` – Je Querlast, nach ihrem Namen, ihre Zahl in N/m² – die des Erdbebens nach Gl. (49).
- `faelle: Dict[str, Abtrag] = field(default_factory=dict)` – Je Lastfall, nach seinem Namen, was er Pfeilern und Stürzen gibt; leer, wo nichts rechnet.
- `kombinationen: Dict[str, Abtrag] = field(default_factory=dict)` – Dasselbe je Kombination: die Summe der Lastfälle mit ihren Beiwerten.
- `zum_gebrauch: List[Meldung] = field(default_factory=list)` – Was zum Gebrauch zu sagen ist: dass ihm noch keine Kombination gilt ([[opencivil.mauerwerk.werk#Konstanten|OHNE_GEBRAUCH]]) – nur in der Maske, in seiner Kachel: wer den Gebrauch nicht prüfen will, braucht den Hinweis sonst nirgends.
- `sorte: str = ''` – Die Sorte ihres Mauerwerks, «MB» – sie wählt die Zeile der Tabelle 10.
- `konstruktion: Dict[str, float] = field(default_factory=dict)` – Die Werte der Gruppe «Konstruktion», die gelten, nach ihrem Kurznamen, in m.
- `zum_brand: List[Meldung] = field(default_factory=list)` – Was zum Brand zu sagen ist ([[opencivil.mauerwerk.brand#hinweise|.brand.hinweise]]) – in der Maske in seiner Kachel.

#### Wandbefund.alle_meldungen

```python
@property
def alle_meldungen(self) -> List[Meldung]
```

Was zur Zeichnung zu sagen ist, dann was zu Mauerwerk und Dicke, dann zum Erdbeben.

#### Wandbefund.bereit

```python
@property
def bereit(self) -> bool
```

Ob die Wand rechnet: keine Meldung hält sie auf.

### WandProzedur

```python
class WandProzedur(Prozedur)
```

Die ganze Wand, geprüft, umgerechnet und aufgeschrieben.

#### WandProzedur.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

### Mauerwerkswand

```python
class Mauerwerkswand(Rechenobjekt)
```

Eine Wand aus Mauerwerk, fertig für das Rechenwerk.

- `WAS = T('Mauerwerk')`

#### Mauerwerkswand.baustoffe

```python
@property
def baustoffe(self) -> Sequence[Baustoff]
```

#### Mauerwerkswand.abschnitt

```python
def abschnitt(self) -> Abschnitt
```

#### Mauerwerkswand.ziele

```python
def ziele(self) -> List[str]
```

Was ein Lauf rechnen muss: die Wand.

#### Mauerwerkswand.rechnen_und_schreiben

```python
def rechnen_und_schreiben(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

Die Wand geprüft, ihre Werte umgerechnet, Pfeiler bestimmt, ihre
Lasten verteilt, Herleitung geschrieben.

#### Mauerwerkswand._abtragen

```python
def _abtragen(self, befund: Wandbefund) -> None
```

Je Lastfall und Kombination, was Pfeiler und Stürze tragen – in den Befund.


## Konstanten

- `THEMA = T('Mauerwerk')` – Unter welchem Thema ihre Herleitung in der Formelsammlung steht.
- `VORGABEN = (Gruppe(T('Mauerwerk'), lambda: (Feld('t', 't_w', MM, T('Dicke der Wa…` – Was die Wand aus ihrer Beschreibung liest ([[opencivil.core.vorgaben]]) – die Ausmitte am Fuss nur, wo er sich drehen kann, die Einbindetiefe der Decke nur, wo sie teilweise einbindet, das Überbindemass quer nur im Verband.
- `KONSTRUKTION = VORGABEN[-1]` – Die Gruppe der Regeln für das Mauern und die Decke ([[opencivil.mauerwerk.konstruktion|.konstruktion]]).
- `OHNE_GEBRAUCH = T('Noch keine Kombination des Gebrauchs – Rissbreite und Verformungen…` – Was die Kachel «Gebrauch» sagt, solange keine Kombination dem Gebrauch gilt.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wert]]
- [[opencivil.material.basis]]
- [[opencivil.mauerwerk.brand]]
- [[opencivil.mauerwerk.herleitung]]
- [[opencivil.mauerwerk.kennwerte]]
- [[opencivil.mauerwerk.lasten]]
- [[opencivil.mauerwerk.modell]]
- [[opencivil.mauerwerk.pruefen]]
- [[opencivil.mauerwerk.querlast]]
- [[opencivil.mauerwerk.scheibe]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.mauerwerk.brand]]
- [[opencivil.mauerwerk.gebrauch]]
- [[opencivil.mauerwerk.herleitung]]
- [[opencivil.mauerwerk.konstruktion]]
- [[opencivil.mauerwerk.nachweise]]
- [[opencivil.mauerwerk.querlast]]
- [[opencivil.mauerwerk.schub]]
- [[opencivil.mauerwerk.uebersicht]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.mauerwerk]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.web.mauerwerkdaten]]
