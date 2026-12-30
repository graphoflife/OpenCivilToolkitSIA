---
erzeugt: 5c8ae59401e6
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/schlitzblech.py
> ein Holz an Schlitzblechen mit Stabdübeln.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/schlitzblech.py)

## VERANTWORTUNG

Das Ende eines Holzes mit einem bis vier Blechen in Schlitzen und
Stabdübeln, die durch alles gehen: wie die Bleche das Holz teilen, und was
nur dafür gilt. Alles andere, auch wo die Kräfte gelten, steht in
[[opencivil.verbindungen.arten.holz_an_blech|.holz_an_blech]] und [[opencivil.verbindungen.arten.holzende|.holzende]].


## DIE TEILUNG

Zwei Seitenhölzer t_1 und zwischen den Blechen Mittelhölzer t_2. Als Regel
ist t_2 = 2 · t_1: so bekommt jedes Blech gleich viel Holz, und die Norm gibt
für beide Fugen eine Formel. Die Schlitze gehen über die ganze Höhe.


## EINHEITEN

SI-Basis.

## Inhalt

### Blechzahl

```python
class Blechzahl(Wahl)
```

Wie viele Bleche im Holz stecken.

- `EINS = ('1', '1', T('Ein Blech in der Mitte: das Übliche bis etwa 160 mm Hol…`
- `ZWEI = ('2', '2', T('Zwei Bleche: vier Scherfugen je Stabdübel'))`
- `DREI = ('3', '3', T('Drei Bleche: sechs Scherfugen je Stabdübel'))`
- `VIER = ('4', '4', T('Vier Bleche: acht Scherfugen je Stabdübel'))`

#### Blechzahl.anzahl

```python
@property
def anzahl(self) -> int
```

### Teilung

```python
class Teilung(Wahl)
```

Wo die Schlitze in der Breite liegen.

- `REGEL = ('regel', beschriftung(T('Gleichmässig')), T('Das Holz zwischen den B…`
- `EIGENE = ('eigene', beschriftung(T('Eigene Teilung')), T('Mit der Dicke t_1 de…`

### Form

```python
@dataclass(frozen=True)
class Form(Blechende)
```

Die Masse des Anschlusses in m.

- `lagen: Holzlagen`
- `s: float`
- `BLECH = T('Schlitzblech')`
- `GESCHLITZT = True`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.schlitzblech#Schlitzblech|Schlitzblech.WAHLEN]]) und je Feld
seiner Zahl in SI – aus dem Rechenwerk oder dem Eintrag.

#### Form.blech_x

```python
@property
def blech_x(self) -> List[float]
```

Die Mitte jedes Blechs in der Breite des Holzes, ab seiner Mitte.

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Ansicht und Schnitt.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Schlitzblech

```python
class Schlitzblech(HolzAnBlech)
```

Ein Holz an Schlitzblechen.

- `WAS = T('Schlitzblech')`
- `HILFE = HILFE`
- `VORGABEN = (*VORGABEN_STABDUEBEL, *VORGABEN_ANSCHLUSS)`
- `FORM = Form`
- `WAHLEN = (*HolzAnBlech.WAHLEN, 'bleche', 'teilung')`
- `NACHWEISE = (*am_holz.NACHWEISE, am_blech.Lochleibung, am_blech.Lochriss, am_blec…`
- `bleche: Blechzahl`
- `teilung: Teilung`

#### Schlitzblech.lagen_schreiben

```python
def lagen_schreiben(self, f: Form, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Schlitzblech.annahme

```python
def annahme(self) -> str
```


## Konstanten

- `REFERENZ_LOCH = 'SIA 265:2012, 8.5.4'`
- `VORGABEN_STABDUEBEL = (Gruppe(T('Stabdübel'), _duebel), Gruppe(T('Abstände der Stabdübel'),…` – Die Zahlen der Stabdübel, je Gruppe eine Kachel der Maske und ein Kasten der Herleitung.
- `VORGABEN_ANSCHLUSS = (Gruppe(T('Holz'), holzfelder, nach=('lage', 'verstaerkung')), Gruppe…` – Die Zahlen des Holzes und der Bleche.
- `HILFE = {'holz': hilfe.HOLZENDE, 'stabduebel': {'zeilen': [[T('Üblich'), T('⌀…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.holz_bild]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_holz]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.holz_bild]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Mittelholz zwischen Schlitzblechen]] · `Schlitzblech.lagen_schreiben`
- [[Seitenholz neben Schlitzblechen]] · `Schlitzblech.lagen_schreiben`
