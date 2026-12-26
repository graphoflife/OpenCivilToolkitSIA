---
erzeugt: 0234fdba9b64
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/systemkombinationen.py
> die Kombinationen eines Balkensystems für ein anderes Bauteil.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/systemkombinationen.py)

## VERANTWORTUNG

Was eine Querschnittsanalyse ([[opencivil.projekt.aufbau.aus_system|.aus_system]]) und eine Verbindung
([[opencivil.projekt.aufbau.von_stabenden|.von_stabenden]]) gleich tun, wenn sie Schnittgrössen eines
Balkensystems nehmen: das System finden und rechnen ([[opencivil.projekt.aufbau.systemkombinationen#gewaehltes|gewaehltes]],
[[opencivil.projekt.aufbau.systemkombinationen#kombinationen|kombinationen]]), sagen, warum nichts kommt, und jeder Stelle als Fall
einen Namen geben, den es noch nicht gibt ([[opencivil.projekt.aufbau.systemkombinationen#benannt|benannt]]).


## OHNE SYSTEM KEIN FEHLER

Gibt es das System nicht mehr, rechnet es nicht oder hat es keine
Kombination, ist das ein grauer Satz am Ort, kein Fehler des Projekts
(Benutzer, 2026-11-19).

## Inhalt

### Systemwahl

```python
class Systemwahl(NamedTuple)
```

Das gewählte Balkensystem – ohne `teil` sagt `ohne`, warum nichts von ihm kommt.

- `name: str` – Wie ihn die Liste der Balkensysteme zeigt; leer, wenn es das System nicht mehr gibt.
- `teil: Optional[Bauteil] = None`
- `ohne: str = ''`

### gewaehltes

```python
def gewaehltes(aufbau: Aufbau, kennung: str) -> Systemwahl
```

Das Balkensystem mit der `kennung`, gebaut – oder warum nicht.

### _rechnet_nicht

```python
def _rechnet_nicht(name: str) -> str
```

Der graue Satz, wenn das Balkensystem `name` nicht rechnet.

### kombinationen

```python
def kombinationen(aufbau: Aufbau, teil: Bauteil) -> Tuple[Dict[Grenzzustand, List[Tuple[str, Any]]], str]
```

Je Art die Kombinationen des Systems, `(Name, je Stab sein Verlauf)` –
ohne eine dazu der Satz, warum.

### ohne_tragsicherheit

```python
def ohne_tragsicherheit(name: str) -> str
```

Der graue Satz, wenn das Balkensystem `name` nur Kombinationen des Gebrauchs hat.

### kein_stab_mehr

```python
def kein_stab_mehr(staebe: Sequence[str]) -> str
```

Der graue Satz zu gewählten Linien, die gelöscht sind oder keinen Querschnitt mehr haben.

### benannt

```python
def benannt(stellen: Sequence[_S], vergeben: Iterable[str]) -> List[Tuple[str, _S]]
```

Je Stelle ihr Name als Fall. Die Nachweise führen einen Fall
unter der Kennung seines Namens ([[opencivil.core.wert#kennung_aus|kennung_aus]]);
gäbe es die schon, bekommt er eine Nummer dazu.


## Konstanten

- `_S = TypeVar('_S')`

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.projekt.aufbau.kern]]

## Gebraucht von

- [[opencivil.projekt.aufbau.aus_system]]
- [[opencivil.projekt.aufbau.vom_knoten]]
- [[opencivil.projekt.aufbau.von_stabenden]]
