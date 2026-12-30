---
erzeugt: 0056033ef738
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/einspannung.py
> eine Stahlstütze, im Beton eingespannt.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/einspannung.py)

## VERANTWORTUNG

Der Stützenfuss ([[opencivil.verbindungen.arten.stuetzenfuss|.stuetzenfuss]]) mit Ankern beidseits der Stütze: er
trägt Druck oder Zug, eine Querkraft längs des Stegs und ein Moment um die
starke Achse. Platte, Mörtel, Beton, Knagge und Reibung sind dieselben; dazu
kommen die Anker und ihre Hebelarme. Wie sich N und M auf Druck und Zug
verteilen, sagt [[opencivil.verbindungen.einspannung]].


## DIE KRÄFTE

N, V und M gelten an der Unterkante der Fussplatte. Eine Knagge gibt V um z_K
tiefer ab: V · z_K kommt zum Moment dazu, ohne Rücksicht auf die Vorzeichen.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Die Anker stehen ausserhalb des Flanschs und nicht breiter als er, mit den
Mindestabständen einer Schraube (SIA 263:2013, Tabelle 17) zum Rand der Platte,
und mit einem Durchmesser Platz neben der Naht. Die Platte trägt auf der
Zugseite höchstens auf der Breite des Flanschs.


## EINHEITEN

SI-Basis; die Masse der Profile kommen in mm.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form(stuetzenfuss.Form)
```

Der Fuss mit seinen Ankern, Masse in m.

- `anker: Optional[Ankerreihe] = None`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

#### Form.z_t

```python
@property
def z_t(self) -> float
```

#### Form.m

```python
@property
def m(self) -> float
```

#### Form.c_x

```python
@property
def c_x(self) -> float
```

#### Form.c_y

```python
@property
def c_y(self) -> float
```

#### Form.b_t

```python
@property
def b_t(self) -> float
```

Wie breit die Platte am Flansch trägt: je Anker unter 45°, höchstens der Flansch.

#### Form.zu_nah

```python
def zu_nah(self) -> Dict[str, float]
```

Je Abstand der Anker, der kleiner ist als erlaubt, sein Mindestmass.

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Eingespannt

```python
class Eingespannt(Stuetzenfuss)
```

Eine eingespannte Stütze – `stoffe` wie beim Stützenfuss, dazu `betonstahl` für gerippte Stäbe.

- `WAS = T('Eingespannter Stützenfuss')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('stuetze', 'schub', 'knagge', 'verankerung', 'groesse', 'klasse')`
- `NACHWEISE = nachweise_einspannung.NACHWEISE`
- `MASSE = ('h_p', 'b_p', 't', 'a', 'n_A', 'e_A', 'l_v', 'N_A', 'l_K')`
- `NIMMT = ('V', 'N', 'M')`
- `KRAEFTE = (Kraftspalte(Mathe('N_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.N), Krafts…`
- `richtung = Querrichtung.STEG`
- `druckweg = Druckweg.NAHT`
- `verankerung: Verankerung`
- `groesse: Schraubengroesse`
- `klasse: Festigkeitsklasse`
- `datenblatt: str`

#### Eingespannt.bausteine

```python
def bausteine(self, f: Form, teile: Dict[str, Any]) -> Einspannung
```

#### Eingespannt.lage

```python
def lage(self, f: Form, masse: Dict[str, Any]) -> str
```

#### Eingespannt._flaeche_schreiben

```python
def _flaeche_schreiben(self, f: Form, fuss: Einspannung, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Der Streifen unter einem Flansch, die Hebelarme und wie die Platte die Anker hält.

#### Eingespannt.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORGABEN = (stuetzenfuss.VORGABEN[0], Gruppe(T('Anker', zusammenhang='fuss'), _a…`
- `HILFE = {'platte': {'zeilen': [[T('Länge'), T('in der Richtung des Stegs. Je …` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.einspannung_bild]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.einspannung]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.legende]]
- [[opencivil.verbindungen.mittel.anker]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.nachweise_einspannung]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_fuss]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.einspannung_bild]]

## Formeln aus diesem Modul

- [[Auskragung einer Fussplatte bis zu den Ankern]] · `Eingespannt._flaeche_schreiben`
- [[Hebelarm der Anker]] · `Eingespannt._flaeche_schreiben`
- [[Hebelarm des Drucks unter einem Flansch]] · `Eingespannt._flaeche_schreiben`
- [[Mittragende Breite einer Fussplatte neben Ankern]] · `Eingespannt._flaeche_schreiben`
