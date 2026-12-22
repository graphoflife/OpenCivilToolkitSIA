---
erzeugt: 5f916db0b592
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/faelle.py
> was Balkensystem, Decke und Wand an Faellen gleich pruefen und bilden.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/faelle.py)

## VERANTWORTUNG

Die Regeln der Lastfaelle und Kombinationen eines Bauteils, an einer
Stelle: verschiedene Namen, hoechstens ein Lastfall mit dem Eigengewicht,
je Teil eine Kennung, eine Last ohne Lastfall bleibt weg, und die Beiwerte
einer Kombination nach den Namen ihrer Lastfaelle. Was nicht stimmt, steht
in den Meldungen des Bauteils – ein Fehler haelt das Bauteil auf, der Rest
des Projekts rechnet weiter (bis 2026-10-15 hielten gleiche Fallnamen das
ganze Projekt auf).

Hier bilden sich auch die automatischen Kombinationen
([[opencivil.projekt.aufbau.faelle#faelle_von|faelle_von]]): nach den Kombinationen von Hand, die zuerst stehen.
Wo sie sich nicht bilden koennen, sagt es ein Hinweis, und die von Hand
rechnen weiter.

## Inhalt

### doppelte_kennungen

```python
def doppelte_kennungen(*listen: Tuple[str, Sequence[Any]]) -> List[Meldung]
```

Je Kennung, die mehrere Teile tragen, ein Fehler: an ihr haengen Lasten
und Verweise. Bis 2026-10-16 fiel eine Last bei zwei gleichen
Lastfall-Kennungen still in beide.

Die Listen `(was, teile)` eines Bauteils teilen sich ihre Kennungen –
das Zeichenfenster waehlt und markiert nach der Kennung allein –, darum
zaehlt auch eine Kennung in zwei Listen: «Mehrere Teile (Punktlasten und
Linienlasten)». Bis 2026-12-11 je Liste, in Decke und Wand dazu die
Lasten zusammen. Die Folge: nach der Liste, in der eine Kennung zuerst
steht, darin nach der Kennung.

### faelle_pruefen

```python
def faelle_pruefen(lastfaelle: Sequence[LastfallEintrag], kombinationen: Sequence[LastkombinationEintrag]) -> List[Meldung]
```

Die Faelle werden an ihrem Namen erkannt, zwei gleiche waeren nicht zu
unterscheiden – auch nicht ein Lastfall und eine Kombination. Das
Eigengewicht gehoert in einen Lastfall, nicht in zwei. Und je Fall eine
Kennung ([[opencivil.projekt.aufbau.faelle#doppelte_kennungen|doppelte_kennungen]]) – ein Diagramm nennt seinen Fall
nach ihr, ob Lastfall oder Kombination; bis 2026-12-11 prueften das
Balkensystem, Decke und Wand je selbst.

### ohne_lastfall

```python
def ohne_lastfall(kennung: str) -> Meldung
```

Der Hinweis zu einer Last, deren Lastfall es nicht gibt: sie bleibt weg, der Rest rechnet.

### beiwerte

```python
def beiwerte(kombinationen: Sequence[LastkombinationEintrag], lastfaelle: Sequence[LastfallEintrag]) -> Tuple[List[Tuple[str, Dict[str, float]]], List[Meldung]]
```

Je Kombination ihr Name und ihre Beiwerte nach dem Namen des Lastfalls.
Ein Beiwert fuer einen Lastfall, den es nicht gibt, zaehlt nicht; ein
Hinweis sagt es.

### Faelle

```python
@dataclass(frozen=True)
class Faelle
```

Die Kombinationen eines Bauteils, wie es damit rechnet.

- `kombinationen: List[LastkombinationEintrag]` – Die von Hand, dann die gebildeten – diese als Eintraege, die nirgends gespeichert sind.
- `faktoren: List[Tuple[str, Dict[str, float]]]` – Dieselben: je ihr Name und ihre Beiwerte nach dem Namen des Lastfalls.
- `meldungen: List[Meldung]`
- `gebildet: Optional[Gebildet] = None` – Was sich bildete – `None`, wo alle von Hand sind.

### faelle_von

```python
def faelle_von(eintrag: MitEinwirkungen, gebaeude: Mapping[str, Any]) -> Faelle
```

Die Faelle eines Bauteils, geprueft, und seine Kombinationen. Auf
welcher Hoehe der Schnee liegt, sagen die Gebaeude der App «Schnee und
Wind», `gebaeude` nach ihrer Kennung.

### _gebildet

```python
def _gebildet(eintrag: MitEinwirkungen, gebaeude: Mapping[str, Any]) -> Gebildet
```

Die Kombinationen aus den Einwirkungen – oder warum es keine gibt: eine
Last in einem Lastfall, der noch nicht sagt, was er ist, fehlte sonst in
allen. Ein leerer solcher Lastfall fehlt niemandem.

### _hoehen

```python
def _hoehen(eintrag: MitEinwirkungen, lasten: Sequence[Any], gebaeude: Mapping[str, Any]) -> Dict[str, Tuple[str, float]]
```

Je Lastfall, in dem Schnee aus Gebaeuden liegt, der Name und die
Bezugshoehe des hoechstgelegenen: je hoeher, desto groesser sind die ψ.

### _am_falschen_ort

```python
def _am_falschen_ort(eintrag: MitEinwirkungen) -> List[Meldung]
```

Ein Hinweis zu jeder Last, deren Quelle nicht zu ihrem Lastfall passt:
Schnee in einem Lastfall Wind zaehlte mit dessen ψ, die Nutzlast eines
Ladens in einem der Kategorie Wohnen mit zu kleinen.


## Konstanten

- `_EINWIRKUNG_DER_QUELLE = {Lastquelle.SCHNEE: Einwirkung.SCHNEE, Lastquelle.WIND: Einwirkung.WI…` – Welche Einwirkung ein Lastfall ist, dessen Last von dort kommt.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.projekt.einwirkungen]]
- [[opencivil.projekt.faelle]]
- [[opencivil.stabwerk.system]]

## Gebraucht von

- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.balkensystem_analytisch]]
- [[opencivil.projekt.aufbau.decke]]
- [[opencivil.projekt.aufbau.mauerwerk]]
- [[opencivil.projekt.aufbau.zeichnung]]
