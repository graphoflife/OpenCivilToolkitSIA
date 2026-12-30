---
erzeugt: fccf8a0d18e2
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/ankerplatte.py
> ein Blech an einer Ankerplatte im Beton.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/ankerplatte.py)

## VERANTWORTUNG

Eine Stahlplatte, bündig in eine Wand, eine Stütze oder eine Deckenstirn
einbetoniert und mit Kopfbolzen gehalten; daran ist ein stehendes Blech
geschweisst, an dem ein Träger oder eine Strebe hängt. Wie sich die Kräfte
verteilen, sagt [[opencivil.verbindungen.ankerplatte]], was Bolzen und Beton
tragen, [[opencivil.verbindungen.mittel.kopfbolzen|kopfbolzen]].


## DIE KRÄFTE

V wirkt längs der Platte, nach unten positiv, im Abstand e vor ihr, etwa in den
Schrauben am Blech. N wirkt auf der Höhe ihrer Mitte, Zug positiv.


## DIE KOPFBOLZEN

Ihre Masse und Festigkeiten gibt man ein, wie sie im Datenblatt stehen; Vorgabe für
f_u und f_y sind die Mindestwerte aus SIA 263:2013, Tabelle 3. Der Schaft ist 16 bis
25 mm dick und mindestens viermal so lang: nur dafür nennt SIA 264 einen Widerstand.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Der Achsabstand der Bolzen ab 5 · d längs V und 4 · d quer dazu steht in SIA 264,
7.1.2; was sonst gilt, sagen die genannten Module.


## EINHEITEN

SI-Basis; die Vorgaben in mm.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse in m.

- `h_B: float`
- `t_B: float`
- `e: float`
- `a: float`
- `h_P: float`
- `b_P: float`
- `t_P: float`
- `bolzen: Bolzenbild`
- `rand: Betonrand`
- `zustand: Betonzustand`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

#### Form.seitlich

```python
@property
def seitlich(self) -> List[float]
```

Wie weit die Bolzen einer Reihe neben der Mitte sitzen, von links nach rechts.

#### Form.neben_dem_blech

```python
@property
def neben_dem_blech(self) -> List[float]
```

Die Hebelarme der Bolzen auf einer Seite des Blechs, der kleinste zuerst.

#### Form.b_t

```python
@property
def b_t(self) -> float
```

Unter 45° von den nächsten Bolzen zum Blech, höchstens bis zu seinem Ende.

#### Form.bausteine

```python
def bausteine(self, f_yd: float, f_cd: float) -> Bauteile
```

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Form.hinweise

```python
def hinweise(self) -> List[str]
```

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Der Schnitt durch das Blech und die Ansicht von vorn.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Ankerplatte

```python
class Ankerplatte(Verbindung)
```

Eine Ankerplatte im Beton – `stoffe` je Rolle: `blech` und `beton`.

- `WAS = T('Ankerplatte')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('zustand',)`
- `NACHWEISE = NACHWEISE`
- `MASSE = ('h_P', 'b_P', 't_P', 'n', 'd_B', 'h_D', 'e')`
- `KRAEFTE = (Kraftspalte(Mathe('M_{Ed}\\ [\\mathrm{kNm}]'), lambda w: w.M, 2), Kr…`
- `zustand: Betonzustand`

#### Ankerplatte.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Dazu der Elastizitätsmodul des Betons: er geht in den Schub der Bolzen ein.

#### Ankerplatte.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Ankerplatte.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Ankerplatte.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `REFERENZ_ABSTAND = 'SIA 264:2014, 7.1.2'`
- `VORGABEN = (Gruppe(T('Blech und Naht'), _blech), Gruppe(T('Ankerplatte'), _platt…`
- `HILFE = {'blech': {'zeilen': [[T('Blech'), T('steht senkrecht auf der Platte,…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.ankerplatte]]
- [[opencivil.verbindungen.arten.ankerplatte_bild]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.fuss]]
- [[opencivil.verbindungen.mittel.kopfbolzen]]
- [[opencivil.verbindungen.nachweise_ankerplatte]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]
- [[opencivil.verbund.duebel]]

## Gebraucht von

- [[opencivil.projekt.verbindung_fuss]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.ankerplatte_bild]]

## Formeln aus diesem Modul

- [[Breite des gedrückten Streifens an einer Ankerplatte]] · `Ankerplatte.form_schreiben`
- [[Ende des Drucks an einer Ankerplatte]] · `Ankerplatte.form_schreiben`
- [[Mittragende Breite einer Ankerplatte]] · `Ankerplatte.form_schreiben`
- [[Wirksamer Überstand eines Blechs]] · `Ankerplatte.form_schreiben`
