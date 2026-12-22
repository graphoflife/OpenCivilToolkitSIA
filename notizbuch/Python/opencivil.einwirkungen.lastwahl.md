---
erzeugt: 69f8a2d903fa
art: modul
tags: [modul]
---
> [!abstract] opencivil/einwirkungen/lastwahl.py
> eine Last aus Schnee und Wind, wie ein Bauteil sie wählt.
> Paket [[opencivil.einwirkungen]] · [Quelltext](../../opencivil/einwirkungen/lastwahl.py)

## VERANTWORTUNG

Welche Last eines Gebäudes ein Stab oder eine Platte nimmt: beim Schnee das
Lastbild und die Dachseite, beim Wind die Richtung, die Fläche und ob den
grössten oder den kleinsten Druck. [[opencivil.einwirkungen.lastwahl#schneelast|schneelast]] und [[opencivil.einwirkungen.lastwahl#windlast|windlast]]
geben dazu die Flächenlast in kN/m² – charakteristisch, wie die App sie
zeigt – oder einen Satz, warum es sie nicht gibt.


## VORZEICHEN

Schnee wirkt nach unten, je m² Grundriss. Wind ist aussen weniger innen,
positiv gegen die Fläche; wohin das am Bauteil zeigt, sagt
[[opencivil.einwirkungen.lastwahl#gegen_die_flaeche|gegen_die_flaeche]].

## Inhalt

### Lastquelle

```python
class Lastquelle(Wahl)
```

Woher der Wert einer Last kommt.

- `HAND = ('hand', T('von Hand'), T('Den Wert selbst eingeben'))`
- `SCHNEE = ('schnee', T('Schnee'), T('Die Schneelast eines Gebäudes aus der App …`
- `WIND = ('wind', T('Wind'), T('Der Winddruck eines Gebäudes aus der App «Schn…`

### Lastbild

```python
class Lastbild(Wahl)
```

Das Lastbild des Schnees (SIA 261:2020, 5.3.1).

- `GLEICH = ('gleich', T('gleichmässig'), T('Lastmodell 1: Der Schnee liegt übera…`
- `LINKS = ('links', T('links verweht'), T('Lastmodell 2: links liegt nur die Hä…`
- `RECHTS = ('rechts', T('rechts verweht'), T('Lastmodell 2: rechts liegt nur die…`

### Seite

```python
class Seite(Wahl)
```

Die Dachseite, vom Bild der App «Schnee und Wind» her gesehen.

- `LINKS = ('links', T('Dach links'))`
- `RECHTS = ('rechts', T('Dach rechts'))`

### Windrichtung

```python
class Windrichtung(Wahl)
```

Woher der Wind kommt; eine Tabelle des Anhangs C hat nicht jede.

- `W0 = ('0', '0°', richtung(0.0))`
- `W15 = ('15', '15°', richtung(15.0))`
- `W45 = ('45', '45°', richtung(45.0))`
- `W90 = ('90', '90°', richtung(90.0))`
- `W135 = ('135', '135°', richtung(135.0))`
- `W165 = ('165', '165°', richtung(165.0))`
- `W180 = ('180', '180°', richtung(180.0))`

### Windflaeche

```python
class Windflaeche(Wahl)
```

Die grossen Flächen eines Gebäudes, wie der Anhang C sie nennt.

- `A = ('A', FLAECHEN['A'])`
- `B = ('B', FLAECHEN['B'])`
- `C = ('C', FLAECHEN['C'])`
- `D = ('D', FLAECHEN['D'])`
- `E = ('E', FLAECHEN['E'])`
- `F = ('F', FLAECHEN['F'])`
- `G = ('G', FLAECHEN['G'])`
- `H = ('H', FLAECHEN['H'])`

### Querachse

```python
class Querachse(Wahl)
```

In welcher Achse eines Stabs im Raum der Wind wirkt.

- `SELBST = ('selbst', T('von selbst'), T('Die Achse des Stabs, die am ehesten in…`
- `Y = ('y', T('in y des Stabs'))`
- `Z = ('z', T('in z des Stabs'))`

### Druckwahl

```python
class Druckwahl(Wahl)
```

Welcher Druck zählt, wo es zwei gibt – innen kann der Wind drücken oder ziehen.

- `GROESST = ('groesst', T('grösster Druck'), T('Aussen weniger innen: der grösser…`
- `KLEINST = ('kleinst', T('grösster Sog'), T('Aussen weniger innen: der kleinere …`

### Flaechenlast

```python
@dataclass(frozen=True)
class Flaechenlast
```

Eine Last aus Schnee oder Wind.

- `q: float` – In kN/m².
- `name: str` – Welche sie ist: «Schnee, links verweht: Dach links».

### schneelast

```python
def schneelast(gebaeude: str, befund: Schneebefund, bild: Lastbild, seite: Seite) -> Union[Flaechenlast, str]
```

Die Schneelast einer Dachseite – oder ein Satz, warum es sie nicht gibt.

### windlast

```python
def windlast(gebaeude: str, befund: Optional[Windbefund], phi: Windrichtung, flaeche: Windflaeche, druck: Druckwahl) -> Union[Flaechenlast, str]
```

Der Winddruck auf eine Fläche, aussen weniger innen – oder ein Satz, warum es ihn nicht gibt.

### gegen_die_flaeche

```python
def gegen_die_flaeche(flaeche: Windflaeche, quer: Mapping[str, Vektor], im_raum: bool) -> Tuple[str, float]
```

In welcher der Achsen `quer` eines Stabs – je Name ihr Vektor im
System – ein Druck gegen `flaeche` wirkt und mit welchem Vorzeichen:
+1, wo sie ins Gebäude zeigt, sonst −1. Auf das Dach drückt er nach unten.

Steht der Stab so, dass keine Achse ins Gebäude zeigt – ein Riegel mit
dem Druck auf eine Wand, ein Gebäude, das im System anders steht als im
Bild –, zeigt er nach unten, sonst nach rechts, sonst nach hinten: so
hängt nichts davon ab, wie herum der Stab gezeichnet ist.

### GenommeneLast

```python
@dataclass(frozen=True)
class GenommeneLast
```

Eine Last eines Bauteils, die aus Schnee oder Wind kommt – für Bild und Herleitung.

- `kennung: str` – Die Last oder, wo sie auf einer ganzen Platte liegt, die Platte.
- `lastfall: str` – Die Kennung ihres Lastfalls: auf einer Platte liegt je Lastfall eine.
- `gebaeude: str`
- `flaechenlast: Flaechenlast`
- `breite: Optional[float] = None` – Die Einflussbreite in m – nur an einem Stab.
- `vorzeichen: float = 1.0`
- `richtung: Optional[Wahl] = None` – Wohin sie am Stab zeigt, wenn ihr Wert positiv ist – in der Ebene oder im Raum.
- `projiziert: bool = False` – Je m Grundriss statt je m Stab: der Schnee.

#### GenommeneLast.last

```python
@property
def last(self) -> float
```

In kN/m² – an einem Stab in kN/m: Druck ist positiv, wie herum er auch läuft.

#### GenommeneLast.wert

```python
@property
def wert(self) -> float
```

Dasselbe, positiv in ihrer [[opencivil.einwirkungen.windherleitung#richtung|richtung]]: so rechnet das Bauteil damit.

#### GenommeneLast.name

```python
@property
def name(self) -> str
```

### schreiben

```python
def schreiben(p: Protokoll, lasten: Sequence[GenommeneLast]) -> None
```

Die Lasten aus Schnee und Wind: woher sie kommen und wie viel davon ankommt.


## Konstanten

- `DACHFLAECHEN = (Windflaeche.E, Windflaeche.F, Windflaeche.G, Windflaeche.H)` – Die Flächen des Dachs: nur auf ihnen liegt eine Decke.
- `_IN_DER_EBENE = {Windflaeche.A: (1.0, 0.0, 0.0), Windflaeche.B: (-1.0, 0.0, 0.0), Win…` – Wohin ein Druck gegen eine Wand zeigt, wenn das Tragwerk steht wie das Bild der App: x nach rechts, im Raum y nach hinten. In der Ebene steht der Giebel hinten links und der vorn rechts, wie im Längsschnitt.
- `_IM_RAUM = {**_IN_DER_EBENE, Windflaeche.C: (0.0, -1.0, 0.0), Windflaeche.D: (0.…`
- `_SCHIEF = 1e-09` – Ab welchem Anteil eine Achse in eine Richtung zeigt – darunter steht sie quer dazu.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.einwirkungen.schnee]]
- [[opencivil.einwirkungen.wind]]
- [[opencivil.einwirkungen.windherleitung]]
- [[opencivil.stabwerk.raum]]

## Gebraucht von

- [[opencivil.decke.fem.herleitung]]
- [[opencivil.decke.herleitung]]
- [[opencivil.decke.werk]]
- [[opencivil.projekt.aufbau.aus_schnee_wind]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aus_schnee_wind]]
- [[opencivil.stabwerk.herleitung]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.web.schneewinddaten]]
