---
erzeugt: 6df9d8d911d8
art: modul
tags: [modul]
---
> [!abstract] opencivil/einwirkungen/kombinationen.py
> Lastkombinationen, die sich aus den Einwirkungen selbst bilden.
> Paket [[opencivil.einwirkungen]] · [Quelltext](../../opencivil/einwirkungen/kombinationen.py)

## VERANTWORTUNG

Aus den Lastfällen eines Bauteils, von denen jeder sagt, welche Einwirkung er
ist ([[opencivil.einwirkungen.kombinationen#Einwirkungsfall|Einwirkungsfall]]), alle Kombinationen nach SIA 260:2013: die der
Tragsicherheit (4.4.3.4, Gl. (16)) und die des Gebrauchs, selten, häufig und
quasi-ständig (4.4.4.4, Gl. (20) bis (22)) – [[opencivil.einwirkungen.kombinationen#bilden|bilden]].


## WAS ZUSAMMEN WIRKT

Die ständigen Lasten immer, alle mit 1.35 oder alle mit 0.80 (Tabelle 1,
Fussnote 1). Von den veränderlichen jede Zusammenstellung, auch keine: eine,
die entlastet, fällt so weg. Darin führt jede einmal mit γ_Q, die übrigen
begleiten sie mit ψ_0 – ohne γ_Q dazu. Lastfälle derselben Einwirkung führen
oder begleiten gemeinsam ([[opencivil.einwirkungen.kombinationen#Einwirkungsfall|Einwirkungsfall.gruppe]]): Nutzlasten
derselben Kategorie wirken in jeder Auswahl, also auch feldweise; von Schnee,
Wind und Temperatur wirkt immer nur ein Lastfall (Benutzer, 2026-12-22).


## NICHT DABEI

Kippen und Abheben (Typ 1), Baugrund (Typ 3), Erdbeben, Anprall, Brand und
Verkehrslasten. Erd- und Wasserdruck gehen über eigene Beiwerte; günstig
zählen sie dann null statt 0.70 oder 0.90 und liegen auf der sicheren Seite.

## Inhalt

### Einwirkung

```python
class Einwirkung(Wahl)
```

Was ein Lastfall ist – danach richten sich seine Beiwerte.

- `OFFEN = ('offen', T('noch offen'), T('Noch nicht gewählt'))`
- `STAENDIG = ('staendig', T('ständig'), T('Eigengewicht und Auflast: wirken immer,…`
- `NUTZLAST = ('nutzlast', T('Nutzlast'), T('Personen, Möbel, Lager, Fahrzeuge – di…`
- `SCHNEE = ('schnee', T('Schnee'), T('Die ψ hängen von der Höhe über Meer ab'))`
- `WIND = ('wind', T('Wind'), T('Von mehreren Lastfällen Wind wirkt immer nur e…`
- `TEMPERATUR = ('temperatur', T('Temperatur'), T('Von mehreren Lastfällen Temperatur…`
- `EIGEN = ('eigen', T('eigene Beiwerte'), T('Eine veränderliche Last mit γ und …`

### Grenzzustand

```python
class Grenzzustand(Wahl)
```

Wofür eine Kombination gilt.

- `TRAGSICHERHEIT = ('tragsicherheit', T('Tragsicherheit'), T('Grenzzustand der Tragsiche…`
- `SELTEN = ('selten', T('selten'), T('Gebrauch (GZG), seltene Lastfälle: wo ein …`
- `HAEUFIG = ('haeufig', T('häufig'), T('Gebrauch (GZG), häufige Lastfälle: wo es …`
- `QUASISTAENDIG = ('quasi_staendig', T('quasi-ständig'), T('Gebrauch (GZG), quasi-ständ…`

#### Grenzzustand.referenz

```python
@property
def referenz(self) -> str
```

#### Grenzzustand.titel

```python
@property
def titel(self) -> str
```

Für sich allein, über einer Liste: «Gebrauch, selten».

### Einwirkungsfall

```python
@dataclass(frozen=True)
class Einwirkungsfall
```

Ein Lastfall mit seiner Einwirkung und deren Beiwerten.

- `kennung: str`
- `name: str`
- `einwirkung: Einwirkung`
- `psi: Tuple[float, float, float] = (1.0, 1.0, 1.0)` – ψ_0, ψ_1 und ψ_2 – bei einem ständigen ohne Bedeutung.
- `gamma: float = GAMMA_Q` – γ_Q, wenn er führt.
- `gruppe: str = ''` – Welche Lastfälle eine Einwirkung sind: die mit derselben Gruppe.
- `herkunft: str = ''` – Woher die ψ sind: «Wohnen», «h₀ = 600 m aus «Halle»».
- `gebaeude: str = ''` – Beim Schnee das Gebäude, das die Höhe gibt – leer, wo sie von Hand ist.

#### Einwirkungsfall.staendig

```python
@property
def staendig(self) -> bool
```

### Kombination

```python
@dataclass(frozen=True)
class Kombination
```

Eine gebildete Kombination.

- `kennung: str` – Aus dem Grenzzustand und den Kennungen ihrer Lastfälle, die führenden voran: ein Diagramm findet sie wieder, solange es diese gibt.
- `name: str`
- `art: Grenzzustand`
- `faktoren: Dict[str, float]` – Je Lastfall (Kennung) sein Beiwert; einer mit null fehlt.

### _gruppen

```python
def _gruppen(faelle: Sequence[Einwirkungsfall]) -> List[List[Einwirkungsfall]]
```

Die veränderlichen Lastfälle, je Einwirkung beisammen.

### _auswahlen

```python
def _auswahlen(faelle: Sequence[Einwirkungsfall]) -> List[Tuple[_Wirkend, ...]]
```

Je veränderliche Einwirkung, was von ihr wirken kann – nichts zuerst.

### anzahl

```python
def anzahl(faelle: Sequence[Einwirkungsfall], arten: Iterable[Grenzzustand]=tuple(Grenzzustand)) -> int
```

Wie viele Kombinationen sich höchstens bilden, ohne sie zu bilden: bei
vielen Lastfällen wären es zu viele, um sie nur zu zählen.

### _faktoren

```python
def _faktoren(art: Grenzzustand, gamma_g: float, staendige: Iterable[Einwirkungsfall], fuehrend: _Wirkend, begleitend: Iterable[Einwirkungsfall]) -> Dict[str, float]
```

Die Beiwerte einer Kombination – die eine Stelle, an der die Gleichungen (16) und (20) bis (22) stehen.

### kennung

```python
def kennung(art: Grenzzustand, gamma_g: float, fuehrend: Iterable[Any], begleitend: Iterable[Any]) -> str
```

Die Kennung einer gebildeten Kombination ([[opencivil.einwirkungen.kombinationen#Kombination|Kombination.kennung]]).

### bilden

```python
def bilden(faelle: Sequence[Einwirkungsfall], arten: Sequence[Grenzzustand]=tuple(Grenzzustand)) -> List[Kombination]
```

Alle Kombinationen der `arten`, in ihrer Folge – je zuerst die mit den
wenigsten veränderlichen Lasten, in der Folge der Lastfälle. Zwei mit denselben Beiwerten gibt es in
einer Art nur einmal, und eine ohne jede Last nie.

### _fuehrend

```python
def _fuehrend(wirkend: Tuple[_Wirkend, ...], art: Grenzzustand) -> Iterator[Tuple[_Wirkend, _Wirkend]]
```

Je Einwirkung, die führen kann, ihre Lastfälle und die begleitenden – quasi-ständig führt keine.

### Gebildet

```python
@dataclass(frozen=True)
class Gebildet
```

Was sich aus den Lastfällen eines Bauteils bildete – für Bild und Herleitung.

- `faelle: Tuple[Einwirkungsfall, ...] = ()`
- `kombinationen: Tuple[Kombination, ...] = ()`
- `grund: str = ''` – Warum sich keine bilden – leer, wo nichts fehlt.

### schreiben

```python
def schreiben(p: Protokoll, gebildet: Optional[Gebildet]) -> None
```

Wie sich die Kombinationen bildeten: die Regel, je Lastfall seine Beiwerte, dann jede Kombination.

### psi_schnee

```python
def psi_schnee(h_0: float) -> Tuple[float, float, float]
```

Die ψ des Schnees auf der Bezugshöhe `h_0` in m – unter 60 m null.


## Konstanten

- `SIA_TRAGSICHERHEIT = 'SIA 260:2013, 4.4.3.4, Gl. (16)'`
- `SIA_GAMMA = 'SIA 260:2013, Tabelle 1'`
- `SIA_PSI = 'SIA 260:2013, Tabelle 2'`
- `HOECHSTENS = 1000` – So viele Kombinationen bilden sich höchstens. Darüber sagt es eine Meldung, und es bildet sich keine – nie fällt eine still weg.
- `PSI_TEMPERATUR = (0.6, 0.5, 0.0)` – Die ψ der Temperatur, wie die des Winds (SIA 260:2013, Tabelle 2).
- `_REFERENZEN = {Grenzzustand.TRAGSICHERHEIT: SIA_TRAGSICHERHEIT, Grenzzustand.SELTEN…`
- `_Wirkend = Tuple[Einwirkungsfall, ...]` – Eine Einwirkung und welche ihrer Lastfälle wirken.
- `_GLEICHUNGEN = {Grenzzustand.TRAGSICHERHEIT: 'E_d = E\\left\\{\\gamma_G \\cdot G_k,\…` – Je Grenzzustand seine Gleichung in Zeichen.
- `PSI_WIND = tuple(wind.PSI)`

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wahl]]
- [[opencivil.einwirkungen.schnee]]
- [[opencivil.einwirkungen.wind]]

## Gebraucht von

- [[opencivil.decke.fem.herleitung]]
- [[opencivil.decke.herleitung]]
- [[opencivil.decke.werk]]
- [[opencivil.mauerwerk.herleitung]]
- [[opencivil.mauerwerk.werk]]
- [[opencivil.projekt.aufbau.aus_system]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.faelle]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]
- [[opencivil.projekt.aufbau.systemkombinationen]]
- [[opencivil.projekt.aufbau.von_stabenden]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.einwirkungen]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.projekt.staebe]]
- [[opencivil.stabwerk.herleitung]]
- [[opencivil.stabwerk.modell]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stabwerk.stellen]]
- [[opencivil.stabwerk.umhuellende]]
- [[opencivil.web.balkendaten]]
- [[opencivil.web.falldaten]]
- [[opencivil.web.zeichendaten]]
