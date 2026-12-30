---
erzeugt: 71fd9c0c9492
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/rohr.py
> ein geschlitztes Rohr an einem Knotenblech.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/rohr.py)

## VERANTWORTUNG

Eine Strebe aus einem Rechteck- oder Rundrohr, an ihrem Ende in der Mitte
geschlitzt, über ein Knotenblech geschoben und mit vier Kehlnähten längs daran
geschweisst. Der Anschluss trägt eine Normalkraft, keine Querkraft und kein Moment.


## DIE FORM

Die Achsen und das Blech beschreibt [[opencivil.verbindungen.arten.blechform|.blechform]]. Das Rohr beginnt im
Abstand g von der Naht; von dort an liegen die vier Nähte, l_S lang, bis zum Ende
des Blechs. Der Schlitz ist s_R breit; hinter dem Blech bleibt er ein Stück offen,
die Stirn des Blechs ist nicht angeschweisst.


## DAS BLECH (nach Vorgabe, nicht nachgeschlagen)

Die Kraft geht am Ende des Blechs hinein und breitet sich bis zum Anfang des
Rohrs unter 30° aus ([[opencivil.verbindungen.arten.blechform|.blechform]]). Dort trägt der Streifen, der so entsteht.


## EINHEITEN

SI-Basis; die Masse der Rohre kommen in mm.

## Inhalt

### Rohrseite

```python
class Rohrseite(Wahl)
```

Welche Seite eines Rechteckrohrs in der Ebene des Blechs liegt.

- `LANG = ('lang', beschriftung(T('Die längere', zusammenhang='seite')), T('Die…`
- `KURZ = ('kurz', beschriftung(T('Die kürzere', zusammenhang='seite')), T('Die…`

### Form

```python
@dataclass(frozen=True)
class Form(Blechform)
```

Die Masse des Anschlusses in m – siehe Dateikopf.

- `rohr: Profil`
- `lang: bool`
- `l_S: float`
- `s_R: float`
- `a_R: float`
- `t: float`
- `b_K: float`
- `alpha: float`
- `g: float`
- `l_K: float`
- `e_N: float`
- `a: float`

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.rohr#Rohranschluss|Rohranschluss.WAHLEN]]) und je Feld seiner Zahl in SI.

#### Form.rund

```python
@property
def rund(self) -> bool
```

#### Form.H

```python
@property
def H(self) -> float
```

Die Breite des Rohrs in der Ebene des Blechs: so weit liegen die Nähte auseinander.

#### Form.B

```python
@property
def B(self) -> float
```

Seine Breite quer dazu.

#### Form.t_R

```python
@property
def t_R(self) -> float
```

#### Form.ende

```python
@property
def ende(self) -> float
```

#### Form.b_eff

```python
@property
def b_eff(self) -> float
```

Wie breit der Streifen am Anfang des Rohrs ist – siehe Dateikopf.

#### Form.schlitz

```python
@property
def schlitz(self) -> Rohrschlitz
```

#### Form.pruefen

```python
def pruefen(self) -> List[str]
```

Was nicht zusammenpasst, je ein Satz.

#### Form.nicht_geprueft

```python
def nicht_geprueft(self) -> Sequence[str]
```

Was diese Verbindung nicht prüft, je ein Satz.

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Ansicht und Schnitt.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

#### Form.bausteine

```python
def bausteine(self) -> Bausteine
```

#### Form.wirkung

```python
def wirkung(self, k: Verbindungskombination) -> Wirkung
```

Was N in den Nähten am Rohr, im Streifen und an der Naht am Gurt bewirkt.

### Rohranschluss

```python
class Rohranschluss(Verbindung)
```

Ein geschlitztes Rohr an einem Knotenblech – `stoffe` je Rolle: `stab`, `blech`, `tragend`.

- `WAS = T('Rohr an Knotenblech')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `AM_KNOTEN = True`
- `WAHLEN = ('rohr', 'seite')`
- `NACHWEISE = (*am_rohr.NACHWEISE, pruefungen.Blechspannung, Blechknicken, pruefung…`
- `MASSE = ('l_S', 'a_R', 't', 'a', 'l_K', 'alpha')`
- `KRAEFTE = (Kraftspalte(Mathe('N_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.schrauben[…`
- `NIMMT = ('N',)`
- `rohr: Profil`
- `seite: Rohrseite`

#### Rohranschluss.bezuege

```python
def bezuege(self) -> List[Eingabebezug]
```

Dazu der Elastizitätsmodul des Blechs, weil es knicken kann.

#### Rohranschluss.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Rohranschluss.am_knoten

```python
def am_knoten(self, b: Verbindungsbefund) -> Optional[Knotenanschluss]
```

#### Rohranschluss.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Das Rohr, wie breit das Blech trägt, und was an der Naht ankommt.

#### Rohranschluss.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `VORSTAND = 0.005` – Wie weit das Blech neben Rohr und Naht mindestens vorsteht, m (nach Vorgabe, nicht nachgeschlagen).
- `VORGABEN = (Gruppe(T('Schlitz und Nähte'), _schlitz), Gruppe(T('Knotenblech und …` – Die Zahlen des Anschlusses.
- `HILFE = {'rohr': {'zeilen': [[T('Reihe'), T('Rechteckrohre warm- oder kaltgef…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten.blechform]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.rohr_bild]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_knotenblech]]
- [[opencivil.verbindungen.nachweise_rohr]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.rohrschlitz]]
- [[opencivil.verbindungen.stuetzenknoten]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_stahl]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.rohr_bild]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Mittragende Breite eines Knotenblechs an einem Rohr]] · `Rohranschluss.form_schreiben`
