---
erzeugt: 235d9a701d01
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/aus_system.py
> die Lastfaelle einer Querschnittsanalyse aus einem Balkensystem.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/aus_system.py)

## VERANTWORTUNG

Was eine Analyse aus ihrem Balkensystem nimmt
([[opencivil.projekt.aus_system#AusSystemEintrag|AusSystemEintrag]]), wird hier zu
Lastfaellen ([[opencivil.projekt.aufbau.aus_system#aus_dem_system|aus_dem_system]]): das System gerechnet, je Kombination
die massgebenden Stellen ihrer Staebe
([[opencivil.stabwerk.stellen#massgebende_stellen|massgebende_stellen]]), jede als
Lastfall der Analyse, dazu die Herleitung. Das geht erst, wenn alle
Balkensysteme gebaut sind – darum baut die Analyse ihre Nachweise im
zweiten Gang des Aufbaus ([[opencivil.projekt.aufbau#Bauteilart|danach]]).


## JE ART DER KOMBINATION (Benutzer, 2026-12-22)

Die Stellen der Tragsicherheit sind Lastfaelle der Analyse, die haeufigen
und die quasi-staendigen eigene Faelle ihrer Stahlspannungen
([[opencivil.projekt.aufbau.aus_system#AusDemSystem.eingesetzt|AusDemSystem.eingesetzt]]). Hat das System eine Art, schaetzt die
Analyse sie nicht mehr mit einem Anteil der Tragsicherheit: aus seinen
Stellen leitet sie dann nichts ab ([[opencivil.projekt.aufbau.aus_system#AusDemSystem.gibt|AusDemSystem.gibt]]), aus ihren
eigenen Lastfaellen weiter. Bis dahin war jede Kombination ein Lastfall der
Tragsicherheit. Die seltenen gehen in keinen Nachweis eines Querschnitts.


## KEIN KREIS

Das System liest die Werte der Analyse – Flaeche und Traegheitsmomente,
auch wenn seine Staebe genau diese Analyse als Querschnitt haben –, die
Nachweise der Analyse lesen die Stellen des Systems. Die Werte haengen an
der Zeichnung, nicht an den Lastfaellen: erst rechnet das System mit den
Werten, dann laufen die Nachweise.


## OHNE STELLEN

Gibt es das System nicht mehr, rechnet es nicht, hat es keine Kombination
oder keinen der Staebe, sagt es ein grauer Satz an der Analyse
([[opencivil.projekt.aufbau.aus_system#AusDemSystem|AusDemSystem.ohne]]) – sie rechnet mit ihren eigenen Lastfaellen
weiter. Ein unfertiger Zustand ist kein Fehler (Benutzer, 2026-11-19).
Ebenso ein gewaehlter Stab, der im System keiner mehr ist
([[opencivil.projekt.aufbau.aus_system#AusDemSystem|AusDemSystem.fehlen]]): wer auf eine geloeschte Kennung zeigt, sagt
es am Ort (Benutzer, 2026-11-19).

## Inhalt

### AusDemSystem

```python
@dataclass
class AusDemSystem
```

Was eine Analyse aus ihrem Balkensystem nahm – oder warum nichts.

- `system: str` – Sein Name – wie ihn die Liste der Balkensysteme zeigt; leer, wenn es das System nicht mehr gibt.
- `wahl: Stabwahl`
- `staebe: List[str] = field(default_factory=list)` – Die Kennungen der Linien, die zaehlen, in der Folge des Systems.
- `fehlen: List[str] = field(default_factory=list)` – Gewaehlte Linien, die im System kein Stab mehr sind – geloescht oder ohne Querschnitt.
- `kandidaten: List[Tuple[str, str]] = field(default_factory=list)` – Was sich im System waehlen laesst: je Stab seine Kennung und der Name seines Querschnitts.
- `stellen: Dict[Grenzzustand, List[Tuple[str, Stelle]]] = field(default_factory=dict)` – Je Art, die das System hat und die Analyse nachweist, ihre Stellen, jede mit ihrem Namen als Lastfall – eindeutig in der Analyse. Leer unter einer Art, deren Kombinationen auf die Staebe nichts bringen.
- `ungenutzt: List[Grenzzustand] = field(default_factory=list)` – Die Arten, die das System hat und die in keinen Nachweis der Analyse gehen.
- `ohne: str = ''` – Warum es keine Stelle der Tragsicherheit gibt, ein Satz – leer, wenn es welche gibt.

#### AusDemSystem.hinweise

```python
@property
def hinweise(self) -> List[str]
```

Was grau an der Analyse steht, je ein Satz: warum kein Lastfall kommt, was fehlt.

#### AusDemSystem.gibt

```python
def gibt(self, art: Grenzzustand) -> bool
```

Ob das System Kombinationen dieser Art hat – dann schaetzt die Analyse sie nicht.

#### AusDemSystem.eingesetzt

```python
def eingesetzt(self, eintrag: QuerschnittsanalyseEintrag) -> QuerschnittsanalyseEintrag
```

Die Analyse mit den Stellen neben ihren eigenen Faellen: die der
Tragsicherheit als Lastfaelle, die des Gebrauchs in der Liste ihrer
Stahlspannung.

#### AusDemSystem.sammlung

```python
def sammlung(self, eintrag: QuerschnittsanalyseEintrag) -> Sammlung
```

Alle Faelle, die aus dem System kommen, auch die geschaetzten: gezeigt wird der massgebende.

#### AusDemSystem.lastfaelle

```python
def lastfaelle(self, art: Grenzzustand) -> List[QALastfallEintrag]
```

Die Stellen einer Art als Lastfaelle der Analyse, in kN und kNm.

#### AusDemSystem.herleitung

```python
def herleitung(self, id: str, schwerpunkt: Tuple[str, str], **angaben: Any) -> Stellenherleitung
```

Ihre Herleitung, als Prozedur ohne Ausgabe
([[opencivil.stabwerk.stellen#Stellenherleitung|Stellenherleitung]]) – `schwerpunkt`
die Wert-IDs von `y_S` und `z_S` der Analyse.

### _rechnet_nicht

```python
def _rechnet_nicht(name: str) -> str
```

Der graue Satz, wenn das Balkensystem `name` nicht rechnet.

### aus_dem_system

```python
def aus_dem_system(eintrag: QuerschnittsanalyseEintrag, aufbau: Aufbau, arten: Sequence[Grenzzustand]) -> Optional[AusDemSystem]
```

Was die Analyse `eintrag` aus ihrem Balkensystem nimmt – `None`
ohne System. `arten`: welche Kombinationen sie nachweist. Siehe
Dateikopf.

### _staebe

```python
def _staebe(eintrag: QuerschnittsanalyseEintrag, system: Any) -> Tuple[List[str], List[str]]
```

Die Staebe, die zaehlen, in der Folge des Systems – und gewaehlte, die
es dort nicht mehr gibt oder die keinen Querschnitt haben, in der Folge
der Wahl.

### _benannt

```python
def _benannt(stellen: List[Stelle], vergeben: List[str]) -> List[Tuple[str, Stelle]]
```

Je Stelle ihr Name als Lastfall. Die Nachweise fuehren einen Lastfall
unter der Kennung seines Namens ([[opencivil.core.wert#kennung_aus|kennung_aus]]);
gaebe es die schon, bekommt er eine Nummer dazu.


## Konstanten

- `_WAHL = {Stabwahl.MIT_QUERSCHNITT: T('die Stäbe mit dieser Querschnittsanalys…` – Wie die Herleitung die Wahl der Staebe nennt.

## Braucht

- [[opencivil.core.nachweis]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aus_system]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.qa_lastfaelle]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.staebe]]
- [[opencivil.stabwerk.stellen]]

## Gebraucht von

- [[opencivil.projekt.aufbau.querschnittsanalyse]]
- [[opencivil.web.zeichendaten]]
