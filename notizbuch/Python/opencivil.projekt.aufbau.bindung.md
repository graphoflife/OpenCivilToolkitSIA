---
erzeugt: dc5177138640
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/bindung.py
> was Fundamente und Stützmauer teilen, die Grundbruch und Setzung binden.
> Paket [[opencivil.projekt.aufbau]] · [Quelltext](../../opencivil/projekt/aufbau/bindung.py)

## VERANTWORTUNG

Ein Fundament und eine Stützmauer geben ihre Kräfte an der Sohle an einen
Grundbruch und an Setzungen weiter: Einträge jener Apps, die sie binden
([[opencivil.projekt.aufbau.fundament|fundament]],
[[opencivil.projekt.aufbau.stuetzmauer|stuetzmauer]]). Hier steht, was dabei für
beide gilt: der Boden unter der Sohle ([[opencivil.projekt.aufbau.bindung#Baugrund|Baugrund]]), wie ein
gebundener Eintrag gebaut und angemeldet wird ([[opencivil.projekt.aufbau.bindung#binden|binden]]), seine
Herkunft vor der Herleitung ([[opencivil.projekt.aufbau.bindung#Bindung|Bindung]]), der Grundbruch ohne sein
Kippen ([[opencivil.projekt.aufbau.bindung#grundbruch_bauen|grundbruch_bauen]]) und die Setzung aus der mittleren Pressung
([[opencivil.projekt.aufbau.bindung#wiederbelastung|wiederbelastung]], [[opencivil.projekt.aufbau.bindung#setzung_bauen|setzung_bauen]]). Bis 2026-12-22 stand das
beim Fundament.

## Inhalt

### Baugrund

```python
@dataclass
class Baugrund
```

Die Schichten unter einem Bauteil als Zahlen ([[opencivil.geotechnik.profil#Profil|Profil]]),
je mit ihrem Boden, und das Grundwasser – dazu, wo die Sohle liegt.

- `schichten: List[Tuple[SchichtEintrag, Baustoff]]`
- `wasser: Baustoff`
- `profil: Profil`
- `t: float` – Die Tiefe der Sohle unter Terrain, in m.

#### Baugrund.unter_der_sohle

```python
@property
def unter_der_sohle(self) -> int
```

Die Schicht unter der Sohle – an einer Grenze die untere ([[opencivil.geotechnik.profil#Profil.schicht_bei|Profil.schicht_bei]]).

#### Baugrund.boden

```python
@property
def boden(self) -> Baustoff
```

Der Boden unter der Sohle: er traegt.

#### Baugrund.boden_kennung

```python
@property
def boden_kennung(self) -> str
```

Seine Kennung im Projekt.

#### Baugrund.sigma_v

```python
@property
def sigma_v(self) -> float
```

Die wirksame Spannung in der Tiefe der Sohle vor dem Aushub, in N/m².

#### Baugrund.ab_der_sohle

```python
def ab_der_sohle(self) -> List[SchichtEintrag]
```

Die Schichten unter der Sohle, die erste von ihr an – fuer die Setzung.

#### Baugrund.naechste_schicht

```python
def naechste_schicht(self) -> Optional[Tuple[float, str]]
```

Wo unter der Sohle ein anderer Boden beginnt – die Tiefe unter der
Sohle in m und sein Name –, `None`, wo keiner kommt: fuer den
Hinweis des Grundbruchs, wenn der Gleitkoerper hineinreicht.

#### Baugrund.anderer_boden_darueber

```python
def anderer_boden_darueber(self) -> Optional[Baustoff]
```

Ein anderer Boden als der unter der Sohle, der darueber liegt – oder keiner.

### baugrund

```python
def baugrund(schichten: Sequence[Tuple[Any, Baustoff]], wasser: Baustoff, *, t: float, t1: float, aufbau: Aufbau) -> Baugrund
```

Der Baugrund aus den Schichten ab dem Terrain, je mit ihrem Boden; `t` und `t1` in m.

### binden

```python
def binden(art: 'Bauteilart', eintrag: Any, teil: Bauteil, seine: 'Bauteilart', gebunden: Any, bauen: Callable[[], Bauteil], aufbau: Aufbau) -> None
```

Den Eintrag `gebunden` der Art `seine` bauen, wie in seiner App, und
unter [[opencivil.projekt.aufbau.kern#Aufbau|Aufbau.gebunden]] anmelden. Seine Nachweise zeigt die Tabelle
des Bauteils `teil` mit; was an ihm scheitert, haelt nur ihn an.

### herkunft

```python
def herkunft(teil: Bauteil, aufbau: Aufbau, eintrag: Any, saetze: Sequence[str], *, hinweise: Sequence[str]=(), annahmen: Sequence[str]=()) -> None
```

Die Herkunft vor den Nachweisen des gebundenen Eintrags ([[opencivil.projekt.aufbau.kern#Bauteil|Bauteil.vorab]]).

### Bindung

```python
class Bindung(Prozedur)
```

Woher ein gebundener Eintrag kommt – von welchem Bauteil, wie seine
Zahlen daraus folgen und, beim Grundbruch, warum das Kippen fehlt. Sie
rechnet nichts: die Zahlen stehen fest, bevor er gebaut wird. Vorbild ist
[[opencivil.stabwerk.stellen#Stellenherleitung|Stellenherleitung]].

#### Bindung.rechne

```python
def rechne(self, e: Eingaben, p: Protokoll) -> Ausfuehrung
```

### grundbruch_bauen

```python
def grundbruch_bauen(art: 'Bauteilart', gb: GrundbruchEintrag, eintrag: Any, grund: Baugrund, aufbau: Aufbau, *, fragen: Mapping[str, str], saetze: Sequence[str], kippsatz: str, kippen: Sequence, ohne: str) -> Bauteil
```

Wie in der App Grundbruch, ohne das Kippen: Grundbruch und Gleiten, davor
die Herkunft ([[opencivil.projekt.aufbau.bindung#Bindung|Bindung]]). Das Kippen des Bauteils zeigt die
Tabelle mit, am Ort, wo es sonst stuende. `fragen` sagt je Kombination,
welche Frage sie beantwortet: von mehreren zur selben zeigt die
Zusammenfassung die ungünstigere. `ohne` steht da, wo es keine
Kombination gibt.

### wiederbelastung

```python
def wiederbelastung(sigma: float, grund: Baugrund) -> Tuple[float, float]
```

Die mittlere Pressung in ihre Teile, in N/m²: bis zur Spannung vor dem
Aushub q_W – sie belastet den Boden wieder –, der Rest q_E.

### setzung_bauen

```python
def setzung_bauen(art: 'Bauteilart', s: SetzungEintrag, eintrag: Any, aufbau: Aufbau, saetze: Sequence[str], nicht_starr: str) -> Bauteil
```

Wie in der App Setzung, davor die Herkunft; `nicht_starr` der Hinweis, wo sie schlaff rechnet.


## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.geotechnik.profil]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.material.basis]]
- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.aufbau.grundbruch]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.setzung]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.setzung]]

## Gebraucht von

- [[opencivil.projekt.aufbau.fundament]]
- [[opencivil.projekt.aufbau.stuetzmauer]]
