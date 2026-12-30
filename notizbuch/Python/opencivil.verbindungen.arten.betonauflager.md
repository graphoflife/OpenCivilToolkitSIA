---
erzeugt: 0f69540ab8a3
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/betonauflager.py
> das ausgeklinkte Ende eines Trägers aus Beton.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/betonauflager.py)

## VERANTWORTUNG

Der Träger liegt nicht mit seiner ganzen Höhe auf, sondern mit einer Nase oben am
Ende. In ihr trägt eine schräge Strebe die Auflagerkraft nach oben, ein Zugband
unten in der Nase hält sie; gleich hinter der Ausklinkung hängen Bügel die Kraft
auf, und unten im Träger ziehen seine Stäbe. Gerechnet wird mit einem Stabwerk
([[opencivil.verbindungen.stabwerk#Ausklinkung|Ausklinkung]]), die Nachweise stehen in
[[opencivil.verbindungen.nachweise_ausklinkung|nachweise_ausklinkung]].


## DIE KRÄFTE

V ist die Auflagerkraft, positiv, wenn der Träger aufliegt. N wirkt waagrecht am
Lager und zählt in beiden Richtungen als Zug an der Nase.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Das Stabwerk selbst, siehe dort. Schräge Stäbe in der Ecke der Ausklinkung zählen
nicht mit.


## EINHEITEN

SI-Basis; die Vorgaben in mm.

## Inhalt

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse in m; `h` und `l_K` sind die der Nase, wie an einer Konsole.

- `h_T: float`
- `b: float`
- `h: float`
- `l_K: float`
- `a_c: float`
- `l_P: float`
- `b_P: float`
- `zugband: Zugband`
- `aufhaengung: Aufhaengung`
- `unten: Zugband`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

#### Form.d

```python
@property
def d(self) -> float
```

Von der Achse des Zugbands bis zur Oberfläche.

#### Form.stabwerk

```python
def stabwerk(self, f_cd: float) -> Ausklinkung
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

Ansicht und Schnitt.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Betonauflager

```python
class Betonauflager(Verbindung)
```

Ein ausgeklinktes Trägerende – `stoffe` je Rolle: `beton` und `betonstahl`.

- `WAS = T('Ausgeklinktes Auflager')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('ende', 'ende_unten')`
- `NACHWEISE = NACHWEISE`
- `MASSE = ('h_T', 'h', 'b', 'a_c', 'n', 'D', 'n_h', 'D_h')`
- `KRAEFTE = (Kraftspalte(Mathe('F_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.F), Krafts…`
- `ende: Stabende`
- `ende_unten: Stabende`

#### Betonauflager.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Betonauflager.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

#### Betonauflager.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORGABEN = (Gruppe(T('Träger und Nase'), _traeger), Gruppe(T('Lager und Lagerpla…`
- `HILFE = {'traeger': {'zeilen': [[T('Nase'), T('was am Ende über der Ausklinku…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.verbindungen.arten.betonauflager_bild]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.fuge]]
- [[opencivil.verbindungen.nachweise_ausklinkung]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.stabwerk]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_beton]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.betonauflager_bild]]

## Formeln aus diesem Modul

- [[Mitte einer Aufhängung]] · `Betonauflager.form_schreiben`
- [[Statische Höhe einer Konsole]] · `Betonauflager.form_schreiben`
