---
erzeugt: 0c67d528f237
art: modul
tags: [modul]
---
> [!abstract] opencivil/mauerwerk/modell.py
> eine Mauerwerkswand in der Ansicht, in SI.
> Paket [[opencivil.mauerwerk]] · [Quelltext](../../opencivil/mauerwerk/modell.py)

## VERANTWORTUNG

Was eine Wand rechnet: ihr Umriss in der Ansicht, ihre Öffnungen mit
Stürzen, wie sie über die Dicke gemauert ist und ob die Stossfugen
vollfugig vermauert sind, und wie ihre Ränder gehalten sind. Dazu die eine
Regel, wo die Pfeiler stehen ([[opencivil.mauerwerk.modell#pfeiler|pfeiler]]). Ihre Dicke ist eine
Vorgabe der Rechnung ([[opencivil.mauerwerk.werk#Konstanten|VORGABEN]]).


## KOORDINATEN UND EINHEITEN

In der Ansicht x nach rechts, y nach oben, in m – wie im Zeichenfenster.
Die Norm nennt die Richtungen anders (SIA 266:2015, Figur 1): ihr x steht
senkrecht zu den Lagerfugen, also lotrecht, ihr y längs der Wand, ihr z
quer zu ihr. Die Herleitung spricht mit den Zeichen der Norm: N_x, f_xd.


## RECHTECKE

Eine Wand und eine Öffnung sind Rechtecke mit waagrechten und senkrechten
Seiten ([[opencivil.mauerwerk.modell#rechteck|rechteck]]) – gezeichnet als Umriss aus vier Ecken, wie die
Werkzeuge «Wand» und «Öffnung» sie setzen. Eine schräge Wandkrone, etwa die eines
Giebels, rechnet das Werkzeug noch nicht.


## DIE PFEILER

Zwischen zwei Öffnungen und zwischen einer Öffnung und dem Ende der Wand
steht ein Pfeiler, so breit wie der Abstand ([[opencivil.mauerwerk.modell#pfeiler|pfeiler]]). Öffnungen,
die sich in der Breite überdecken – ein Fenster über einer Türe –, bilden
zusammen eine Lücke. Wo keine Öffnung ist, ist die ganze Wand ein Pfeiler.


## DIE LASTEN

Je Lastfall ([[opencivil.mauerwerk.modell#Lastfall|Lastfall]]): waagrechte Linienlasten und Punktlasten in
der Ansicht, nach unten positiv, mit ihrer Ausmitte quer zur Wand –
positiv zur Seite, von der aus man die Ansicht sieht. Eine Punktlast kann
auch waagrecht in der Ebene der Wand schieben, nach rechts positiv. Dazu
Querlasten ([[opencivil.mauerwerk.modell#Querlast|Querlast]]), gleichmässig über die ganze Wand: von Hand
oder aus dem Erdbeben. Jede Kombination hat ihre Art
([[opencivil.mauerwerk.modell#Kombinationsart|Kombinationsart]]): die der Tragsicherheit gehen in Normalkraft,
Teilflächen, Schub, Querlast und Erdbeben, die des Gebrauchs, quasi-ständig,
in Rissbreite und Verformungen ([[opencivil.mauerwerk.gebrauch|gebrauch]]). Wie
die lotrechten Lasten zu den Pfeilern kommen, sagt
[[opencivil.mauerwerk.lasten|lasten]], wie die waagrechten
[[opencivil.mauerwerk.scheibe|scheibe]], was die Querlasten bewirken
[[opencivil.mauerwerk.querlast|querlast]].


## KONSTRUKTION UND BRAND

Wo die Wand steht und wie eine Decke auf ihr liegt ([[opencivil.mauerwerk.modell#Deckenauflager|Deckenauflager]]),
welchen Feuerwiderstand sie braucht, ob sie einen Raum abschliesst und ob sie
verputzt ist. Ob sie tragend ist und ob sie Schub trägt, wählt man nicht: es
folgt aus ihren Lasten ([[opencivil.mauerwerk.modell#Wand.tragend|Wand.tragend]], [[opencivil.mauerwerk.modell#Wand.schubwand|Wand.schubwand]]).
Geprüft wird in [[opencivil.mauerwerk.konstruktion|konstruktion]] und
[[opencivil.mauerwerk.brand|brand]].

## Inhalt

### Mauerung

```python
class Mauerung(Wahl)
```

Wie die Wand über ihre Dicke gemauert ist – die Begriffe nach SIA 266:2015, 1.1.

- `EINSTEIN = 'einstein'`
- `VERBAND = 'verband'`

#### Mauerung.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Mauerung.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Stossfugen

```python
class Stossfugen(Wahl)
```

Wie die Stossfugen vermauert sind – die Begriffe nach SIA 266:2015, 1.1.

- `NICHT_VOLLFUGIG = 'nicht_vollfugig'`
- `VOLLFUGIG = 'vollfugig'`

#### Stossfugen.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Stossfugen.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Halterung

```python
class Halterung(Wahl)
```

Wie Kopf oder Fuss der Wand gehalten sind.

- `GELENKIG = 'gelenkig'`
- `EINGESPANNT = 'eingespannt'`

#### Halterung.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Halterung.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Seitenrand

```python
class Seitenrand(Wahl)
```

Wie ein senkrechter Rand der Wand gehalten ist – links oder rechts.

- `FREI = 'frei'`
- `GEHALTEN = 'gehalten'`

#### Seitenrand.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Seitenrand.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Sturzart

```python
class Sturzart(Wahl)
```

Was über einer Öffnung trägt.

- `BETON = 'beton'`
- `VORFABRIZIERT = 'vorfabriziert'`

#### Sturzart.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Sturzart.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Querlastart

```python
class Querlastart(Wahl)
```

Woher eine Querlast kommt.

- `VON_HAND = 'von_hand'`
- `ERDBEBEN = 'erdbeben'`

#### Querlastart.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Querlastart.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Verhaltensbeiwert

```python
class Verhaltensbeiwert(Wahl)
```

Mit welchem Verhaltensbeiwert q das Gebäude im Erdbeben rechnet – SIA 266:2015, 4.7.1.5.

- `Q_15 = '1.5'`
- `Q_20 = '2.0'`
- `Q_25 = '2.5'`

#### Verhaltensbeiwert.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Verhaltensbeiwert.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Kombinationsart

```python
class Kombinationsart(Wahl)
```

Wofür eine Kombination der Wand gilt: die Tragsicherheit, mit den
Bemessungswerten, oder den Gebrauch, quasi-ständig (SIA 266:2015,
4.4.1.1 und 4.4.2.1; SIA 260:2013, 4.4.4.4, Gl. (22)).

- `TRAGSICHERHEIT = 'tragsicherheit'`
- `GEBRAUCH = 'gebrauch'`

#### Kombinationsart.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Kombinationsart.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Anforderung

```python
class Anforderung(Wahl)
```

Wie streng der Gebrauch der Wand begrenzt ist – die beiden Spalten der
Tabelle 8 (SIA 266:2015, 4.2.2.2), mit ihren Richtwerten.

- `NORMAL = 'normal'`
- `HOCH = 'hoch'`

#### Anforderung.r

```python
@property
def r(self) -> float
```

Die grösste rechnerische Rissbreite, in m.

#### Anforderung.v

```python
@property
def v(self) -> float
```

Die grösste Stockwerksverschiebung, als Anteil der Höhe der Wand h_w.

#### Anforderung.epsilon

```python
@property
def epsilon(self) -> float
```

Die grösste Randzugdehnung, ohne Einheit.

#### Anforderung.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Anforderung.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Deckenauflager

```python
class Deckenauflager(Wahl)
```

Wo die Wand steht und wie eine Decke auf ihr liegt – geregelt nur für
Aussenwände (SIA 266:2015, 5.1.3.4).

- `INNEN = 'innen'`
- `GANZ = 'ganz'`
- `TEILWEISE = 'teilweise'`

#### Deckenauflager.aussen

```python
@property
def aussen(self) -> bool
```

#### Deckenauflager.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Deckenauflager.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Feuerwiderstand

```python
class Feuerwiderstand(Wahl)
```

Wie lange die Wand einem Brand widerstehen muss – die Spalten der Tabelle 10.

- `KEINER = 'keiner'`
- `MIN_30 = '30'`
- `MIN_60 = '60'`
- `MIN_90 = '90'`
- `MIN_120 = '120'`
- `MIN_180 = '180'`
- `MIN_240 = '240'`

#### Feuerwiderstand.minuten

```python
@property
def minuten(self) -> Optional[int]
```

Die Dauer in Minuten – `None` ohne Anforderung.

#### Feuerwiderstand.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Feuerwiderstand.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Raumabschluss

```python
class Raumabschluss(Wahl)
```

Ob die Wand im Brand einen Raum abschliesst (SIA 266:2015, 4.6.1.3).

- `NEIN = 'nein'`
- `JA = 'ja'`

#### Raumabschluss.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Raumabschluss.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Verputz

```python
class Verputz(Wahl)
```

Ob die Wand verputzt ist – für den Feuerwiderstand (SIA 266:2015, 4.6.2.4).

- `OHNE = 'ohne'`
- `BEIDSEITIG = 'beidseitig'`

#### Verputz.beschriftung

```python
@property
def beschriftung(self) -> str
```

#### Verputz.erklaerung

```python
@property
def erklaerung(self) -> str
```

### Rechteck

```python
@dataclass(frozen=True)
class Rechteck
```

Ein Rechteck mit waagrechten und senkrechten Seiten, in m.

- `x0: float`
- `y0: float`
- `x1: float`
- `y1: float`

#### Rechteck.breite

```python
@property
def breite(self) -> float
```

#### Rechteck.hoehe

```python
@property
def hoehe(self) -> float
```

#### Rechteck.enthaelt

```python
def enthaelt(self, r: 'Rechteck') -> bool
```

Ob `r` ganz darin liegt – auf dem Rand zählt.

#### Rechteck.ueberlappt

```python
def ueberlappt(self, r: 'Rechteck') -> bool
```

Ob beide Fläche gemeinsam haben – berühren sie sich nur am Rand, nicht.

### rechteck

```python
def rechteck(ecken: Sequence[Punkt]) -> Optional[Rechteck]
```

Das Rechteck mit diesen vier Ecken, wenn sie eines mit waagrechten und
senkrechten Seiten bilden – sonst `None`.

### Umriss

```python
@dataclass(frozen=True)
class Umriss
```

Ein gezeichneter Umriss: sein Name und seine Ecken in m.

- `name: str`
- `ecken: Tuple[Punkt, ...]`

#### Umriss.rechteck

```python
@property
def rechteck(self) -> Optional[Rechteck]
```

### Oeffnung

```python
@dataclass(frozen=True)
class Oeffnung(Umriss)
```

Eine Türe oder ein Fenster, mit dem Sturz darüber – `h_St` und `a` in m.

- `sturz: Sturzart = Sturzart.BETON`
- `h_St: float = 0.2` – Wie hoch der Sturz ist.
- `a: float = 0.15` – Wie weit er auf jeder Seite aufliegt.

#### Oeffnung.sturzflaeche

```python
def sturzflaeche(self) -> Optional[Rechteck]
```

Der Sturz in der Ansicht – `None`, wenn die Öffnung kein Rechteck ist.

### Pfeiler

```python
@dataclass(frozen=True)
class Pfeiler
```

Ein Pfeiler zwischen Öffnungen oder am Ende der Wand, in m.

- `name: str`
- `x0: float`
- `x1: float`
- `y0: float`
- `y1: float`
- `links: Tuple[str, ...]` – Die Öffnungen gleich links – leer am linken Ende der Wand.
- `rechts: Tuple[str, ...]` – Die Öffnungen gleich rechts – leer am rechten Ende.

#### Pfeiler.b

```python
@property
def b(self) -> float
```

Die Pfeilerbreite.

### Wandlast

```python
@dataclass(frozen=True)
class Wandlast
```

Eine lotrechte Last, nach unten positiv: `Q` in N, gleichmässig von
`x0` bis `x1` in der Höhe `y` – eine Punktlast mit `x0 = x1`.
`e` ist ihre Ausmitte in m (Dateikopf). `name` nennt sie in einer
Meldung.

- `name: str`
- `x0: float`
- `x1: float`
- `y: float`
- `Q: float`
- `e: float = 0.0`
- `H: float = 0.0` – Was eine Punktlast waagrecht in der Ebene der Wand schiebt, in N, nach rechts positiv.

### Erdbebenquer

```python
@dataclass(frozen=True)
class Erdbebenquer
```

Was die Ersatzkraft des Erdbebens quer zur Wand braucht – `z_a` und `h` in m.

- `zone: Erdbebenzone = Erdbebenzone.Z1B`
- `baugrund: Baugrundklasse = Baugrundklasse.C`
- `bauwerksklasse: Bauwerksklasse = Bauwerksklasse.I`
- `q: Verhaltensbeiwert = Verhaltensbeiwert.Q_15` – Mit welchem q das Gebäude rechnet – nicht die Wand: sie rechnet mit q_a.
- `z_a: float = 1.5` – Wie hoch die Wand über dem Fundament des Gebäudes steht, bis zu ihrer Mitte.
- `h: float = 3.0` – Wie hoch das Gebäude über seinem Fundament ist.

### Querlast

```python
@dataclass(frozen=True)
class Querlast
```

Eine Last quer zur Wand, gleichmässig über ihre ganze Ansicht: von Hand
`p` in N/m², positiv zur Seite, von der aus man die Ansicht sieht –
oder aus dem Erdbeben (`erdbeben`), in beiden Richtungen. `name`
nennt sie in einer Meldung.

- `name: str`
- `p: float = 0.0`
- `erdbeben: Optional[Erdbebenquer] = None`

#### Querlast.wirkt

```python
@property
def wirkt(self) -> bool
```

### Lastfall

```python
@dataclass(frozen=True)
class Lastfall
```

Ein Lastfall der Wand: seine Lasten und Querlasten, und ob er ihr Eigengewicht bekommt.

- `name: str`
- `lasten: Tuple[Wandlast, ...] = ()`
- `eigengewicht: bool = False`
- `querlasten: Tuple[Querlast, ...] = ()`

### Kombination

```python
@dataclass(frozen=True)
class Kombination
```

Je Lastfall, nach seinem Namen, ein Beiwert. Was nicht dasteht, zählt null.

- `name: str`
- `faktoren: Mapping[str, float] = field(default_factory=dict)`
- `art: Kombinationsart = Kombinationsart.TRAGSICHERHEIT`

### Wand

```python
@dataclass(frozen=True)
class Wand
```

Die ganze Wand – jede Liste in der Folge der Beschreibung.

- `umrisse: Tuple[Umriss, ...] = ()`
- `oeffnungen: Tuple[Oeffnung, ...] = ()`
- `mauerung: Mauerung = Mauerung.EINSTEIN`
- `stossfugen: Stossfugen = Stossfugen.NICHT_VOLLFUGIG`
- `kopf: Halterung = Halterung.GELENKIG`
- `fuss: Halterung = Halterung.GELENKIG`
- `links: Seitenrand = Seitenrand.FREI`
- `rechts: Seitenrand = Seitenrand.FREI`
- `anforderung: Anforderung = Anforderung.NORMAL`
- `decke: Deckenauflager = Deckenauflager.INNEN`
- `feuerwiderstand: Feuerwiderstand = Feuerwiderstand.KEINER`
- `raumabschluss: Raumabschluss = Raumabschluss.NEIN`
- `verputz: Verputz = Verputz.OHNE`
- `lastfaelle: Tuple[Lastfall, ...] = ()`
- `kombinationen: Tuple[Kombination, ...] = ()`

#### Wand.verband

```python
@property
def verband(self) -> bool
```

#### Wand.tragend

```python
@property
def tragend(self) -> bool
```

Ob die Wand ausser ihrem Eigengewicht Lasten trägt: eine lotrechte oder
waagrechte Last in einem ihrer Lastfälle – nach Vorgabe, nicht
nachgeschlagen. Eine Querlast allein macht sie nicht tragend.

#### Wand.schubwand

```python
@property
def schubwand(self) -> bool
```

Ob eine Last die Wand in einem ihrer Lastfälle in ihrer Ebene schiebt.

#### Wand.vollfugig

```python
@property
def vollfugig(self) -> bool
```

#### Wand.flaeche

```python
@property
def flaeche(self) -> Optional[Rechteck]
```

Die Wand als Rechteck: `None` ohne genau einen rechteckigen Umriss.

#### Wand.namen

```python
def namen(self, art: Kombinationsart=Kombinationsart.TRAGSICHERHEIT) -> List[str]
```

Die Namen der Kombinationen dieser Art.

#### Wand.mit

```python
def mit(self, hat: Callable[[Lastfall], bool], art: Kombinationsart=Kombinationsart.TRAGSICHERHEIT) -> List[str]
```

Die Namen der Kombinationen der Art `art`, in denen ein Lastfall
zählt, für den `hat` gilt.

#### Wand.schiebende

```python
def schiebende(self, art: Kombinationsart=Kombinationsart.TRAGSICHERHEIT) -> List[str]
```

Die Namen der Kombinationen, in denen eine Last die Wand waagrecht schiebt, mit H.

#### Wand.quer_belastete

```python
def quer_belastete(self) -> List[str]
```

Die Namen der Kombinationen, in denen eine Querlast wirkt.

#### Wand.im_erdbeben

```python
def im_erdbeben(self, q: Verhaltensbeiwert) -> List[str]
```

Die Namen der Kombinationen mit einem Erdbeben, in dem das Gebäude mit `q` rechnet.

### pfeiler

```python
def pfeiler(wand: Rechteck, oeffnungen: Sequence[Oeffnung]) -> List[Pfeiler]
```

Die Pfeiler der Wand, von links nach rechts – P1, P2 … (Dateikopf).
Gezählt werden nur Öffnungen, die Rechtecke sind.

### koepfe

```python
def koepfe(flaeche: Rechteck, oeffnungen: Sequence[Oeffnung], alle: Sequence[Pfeiler]) -> Dict[str, float]
```

Je Pfeiler die Höhe seines Kopfs, in m: der obere Rand der höchsten
Öffnung neben ihm – ohne eine die Krone der Wand. Darüber ist die Wand
starr ([[opencivil.mauerwerk.scheibe|scheibe]]), und was darüber liegt, kommt
am Kopf in den Pfeiler ([[opencivil.mauerwerk.lasten|lasten]]).


## Konstanten

- `TOLERANZ = 1e-06` – Unter dieser Länge in m sind zwei Koordinaten gleich.

## Braucht

- [[opencivil.core.wahl]]
- [[opencivil.decke.geometrie]]
- [[opencivil.erdbeben.ersatzkraft]]

## Gebraucht von

- [[opencivil.mauerwerk.brand]]
- [[opencivil.mauerwerk.gebrauch]]
- [[opencivil.mauerwerk.herleitung]]
- [[opencivil.mauerwerk.lasten]]
- [[opencivil.mauerwerk.nachweise]]
- [[opencivil.mauerwerk.produkte]]
- [[opencivil.mauerwerk.pruefen]]
- [[opencivil.mauerwerk.querlast]]
- [[opencivil.mauerwerk.scheibe]]
- [[opencivil.mauerwerk.schub]]
- [[opencivil.mauerwerk.uebersicht]]
- [[opencivil.mauerwerk.werk]]
- [[opencivil.projekt.aufbau.mauerwerk]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.web.mauerwerkdaten]]
