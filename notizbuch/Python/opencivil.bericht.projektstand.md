---
erzeugt: e95d89db5f0f
art: modul
tags: [modul]
---
> [!abstract] opencivil/bericht/projektstand.py
> wie es um jeden Eintrag und ums Projekt steht.
> Paket [[opencivil.bericht]] · [Quelltext](../../opencivil/bericht/projektstand.py)

## VERANTWORTUNG

Eine Antwort je Eintrag – erfuellt, nicht erfuellt, nicht gefuehrt, kein
Nachweis ([[opencivil.core.nachweis#Stand|Stand]]) – mit ihrem Satz und dem
massgebenden Nachweis, und daraus eine fuers ganze Projekt. Die Seite zeigt sie
in der Kopfzeile, an jedem Eintrag links und in der Uebersicht, der Zugang fuer
Claude im Kopf seiner Antwort.

Bis 2026-12-21 zaehlte die Kopfzeile in JavaScript und der Zugang in Python,
jeder mit eigenen Worten und eigener Rangfolge; den Stand *je Eintrag* bildete
niemand. Oben stand «ein Nachweis nicht erfüllt», und welcher Eintrag es war,
fand nur, wer jeden oeffnete.

## Inhalt

### Eintragsstand

```python
@dataclass(frozen=True)
class Eintragsstand
```

Wie es um einen Eintrag steht.

- `kennung: str`
- `name: str`
- `app: str` – Wie seine App ihn nennt: «Stahlbeton-Platte».
- `urteile: Tuple[NachweisUrteil, ...] = ()` – Seine gefuehrten Urteile, mit denen, die er mit zeigt: beim Fundament Grundbruch, Gleiten und Setzung seiner gebundenen Eintraege.
- `rechnet: bool = True`
- `grund: str = ''` – Warum er nicht rechnet, oder warum er keinen Nachweis fuehrt – leer, wo nichts fehlt.
- `falsch: bool = False` – Rechnet er nicht: ob etwas zu aendern ist und nicht nur zu ergaenzen.
- `zaehlt: bool = True` – Ob er in der Uebersicht und im Stand des Projekts steht: nicht die Sandboxen, wie im Bericht, und nicht, was ein Fundament bindet – dessen Nachweise zaehlen dort mit.

#### Eintragsstand.massgebend

```python
@property
def massgebend(self) -> Optional[NachweisUrteil]
```

#### Eintragsstand.stand

```python
@property
def stand(self) -> Stand
```

Der schwerste Stand seiner Nachweise. Rechnet er nicht, steht er wie
ein Nachweis, der nicht aufgeht, wo etwas falsch ist, und wie einer,
der sich nicht fuehren liess, wo nur etwas fehlt (Benutzer, 2026-12-03).

#### Eintragsstand.satz

```python
@property
def satz(self) -> str
```

«1 von 4 Nachweisen nicht erfüllt» oder «rechnet nicht».

### Projektstand

```python
@dataclass(frozen=True)
class Projektstand
```

Jeder Eintrag mit seinem Stand, in der Folge von Baum und Bericht, und das Ganze.

- `eintraege: Tuple[Eintragsstand, ...]`
- `fehlende: int = 0` – Wie viele Werte dem Rechenwerk fehlen.

#### Projektstand.gezaehlt

```python
@property
def gezaehlt(self) -> List[Eintragsstand]
```

#### Projektstand.stand

```python
@property
def stand(self) -> Stand
```

#### Projektstand.satz

```python
@property
def satz(self) -> str
```

«1 von 12 Nachweisen nicht erfüllt · 2 Einträge sind unvollständig».

### _Halt

```python
class _Halt(NamedTuple)
```

Warum eine Rechnung anhielt, wie [[opencivil.projekt.aufbau.kern#Unfertiges|Unfertiges]].

- `grund: str`
- `falsch: bool`

### _angehalten

```python
def _angehalten(teil: 'Bauteil', loesung: Loesung) -> Optional[_Halt]
```

Die Meldung, die die Rechnung eines Tragwerks anhielt – ein bewegliches
System, ein Stab ohne Querschnitt –, die falsche vor der, der nur etwas
fehlt. Bis 2026-12-21 stand ein solches System als «kein Nachweis» da.

### projektstand

```python
def projektstand(projekt: 'Projekt', aufbau: 'Aufbau', loesung: Loesung) -> Projektstand
```

Der Stand jedes Bauteils von `projekt`, hinter einem Fundament seine
gebundenen Eintraege – und der Materialien, die nicht rechnen: ein anderes
hat keinen.


## Braucht

- [[opencivil.core.nachweis]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau.kern]]

## Gebraucht von

- [[opencivil.web.loesungsdaten]]
