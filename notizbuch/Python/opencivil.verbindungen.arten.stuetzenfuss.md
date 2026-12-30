---
erzeugt: 37d266ae9520
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/arten/stuetzenfuss.py
> eine Stahlstütze auf Beton.
> Paket [[opencivil.verbindungen.arten]] · [Quelltext](../../opencivil/verbindungen/arten/stuetzenfuss.py)

## VERANTWORTUNG

Eine Fussplatte, an die Stütze geschweisst, auf einem Mörtelbett auf dem
Beton. Der Fuss trägt Druck und eine Querkraft, kein Moment. Die Querkraft
hält die Reibung oder eine Knagge: ein Stück I-Profil unter der Platte, in
einer Aussparung vergossen.


## WAS DER BETON TRÄGT

Beton und Mörtel nach [[opencivil.verbindungen.mittel.unterlage|unterlage]], k_c für
die ganze Platte als Teilfläche – mit einer kleineren wäre er grösser. Welche
Fläche drückt, sagt [[opencivil.verbindungen.fuss]].


## DIE KRÄFTE

N und V gelten an der Unterkante der Fussplatte. Eine Knagge gibt V um z_K
tiefer ab; das Moment V · z_K hält der Druck, indem er neben die Mitte rückt.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Der Reibbeiwert μ = 0.20 und alles, was [[opencivil.verbindungen.fuss|fuss]]
und [[opencivil.verbindungen.nachweise_fuss|nachweise_fuss]] so nennen.


## EINHEITEN

SI-Basis; die Masse der Profile kommen in mm.

## Inhalt

### Schubweg

```python
class Schubweg(Wahl)
```

Was die Querkraft hält.

- `REIBUNG = ('reibung', beschriftung(T('Reibung')), T('Die Platte reibt auf dem M…`
- `KNAGGE = ('knagge', beschriftung(T('Knagge')), T('Ein Stück I-Profil unter der…`

### Querrichtung

```python
class Querrichtung(Wahl)
```

In welcher Richtung die Querkraft wirkt.

- `STEG = ('steg', beschriftung(T('Längs des Stegs')), T('Die Stütze biegt sich…`
- `FLANSCH = ('flansch', beschriftung(T('Längs der Flansche')), T('Die Stütze bieg…`

### Druckweg

```python
class Druckweg(Wahl)
```

Wie der Druck in die Fussplatte geht.

- `NAHT = ('naht', beschriftung(T('Über die Naht')), T('Die Kehlnaht ringsum tr…`
- `KONTAKT = ('kontakt', beschriftung(T('Über Kontakt')), T('Das Ende der Stütze i…`

### Form

```python
@dataclass(frozen=True)
class Form
```

Die Masse des Fusses in m – die Profile in mm, wie die Tabelle sie gibt.

- `stuetze: Profil`
- `h_p: float`
- `b_p: float`
- `t: float`
- `a: float`
- `t_m: float`
- `L: float`
- `B: float`
- `H: float`
- `laengs: bool` – Ob V längs des Stegs wirkt – sonst längs der Flansche.
- `knagge: Optional[Profil] = None` – `None`, wo die Reibung V hält.
- `l_K: float = 0.0`
- `a_K: float = 0.0`
- `c: Optional[float] = None` – Der wirksame Überstand der Platte – erst die Rechnung kennt ihn; dann zeigt ihn das Bild.

#### Form.aus

```python
@classmethod
def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> 'Form'
```

Die Form aus den Wahlen ([[opencivil.verbindungen.arten.stuetzenfuss#Stuetzenfuss|Stuetzenfuss.WAHLEN]]) und je Feld seiner Zahl in m.

#### Form.mm

```python
def mm(self, mass: str) -> float
```

Ein Mass der Stütze in m.

#### Form.h_n

```python
@property
def h_n(self) -> float
```

Wie tief die Knagge im Beton steckt: ohne die Mörtelfuge.

#### Form.z_K

```python
@property
def z_K(self) -> float
```

Von der Unterkante der Fussplatte zur Mitte der Pressung vor der Knagge.

#### Form.aufstand

```python
def aufstand(self, c: float) -> Aufstand
```

Flansche und Steg, ringsum um `c` breiter, soweit die Platte reicht.

#### Form.zu_klein

```python
def zu_klein(self) -> Dict[str, float]
```

Je Seite der Platte, neben der für die Naht kein Platz bleibt, wie lang sie sein muss.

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

#### Form.auch_nicht_geprueft

```python
def auch_nicht_geprueft(self) -> Sequence[str]
```

Was an keinem Fuss geprüft ist, gelenkig oder eingespannt.

#### Form.zeichnung

```python
def zeichnung(self) -> List[Sicht]
```

Ansicht und Grundriss.

#### Form.raumbild

```python
def raumbild(self) -> Raumbild
```

### Stuetzenfuss

```python
class Stuetzenfuss(Verbindung)
```

Eine Stütze auf Beton – `stoffe` je Rolle: `stuetze`, `blech` und `beton`.

- `WAS = T('Stützenfuss')`
- `HILFE = HILFE`
- `VORGABEN = VORGABEN`
- `FORM = Form`
- `WAHLEN = ('stuetze', 'schub', 'richtung', 'knagge')`
- `NACHWEISE = nachweise_fuss.NACHWEISE`
- `MASSE = ('h_p', 'b_p', 't', 'a', 't_m', 'mu', 'l_K', 'a_K')`
- `KRAEFTE = (Kraftspalte(Mathe('N_{Ed}\\ [\\mathrm{kN}]'), lambda w: w.N), Krafts…`
- `stuetze: Profil`
- `knagge: Profil`
- `schub: Schubweg`
- `richtung: Querrichtung`
- `druckweg: Druckweg`

#### Stuetzenfuss.pressung

```python
def pressung(self, f: Form) -> oertliche_pressung.Teilflaeche
```

#### Stuetzenfuss.fuellen

```python
def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None
```

#### Stuetzenfuss.bausteine

```python
def bausteine(self, f: Form, teile: Dict[str, Any]) -> Fuss
```

Die Bausteine der Nachweise, aus dem, was jeder Fuss hat.

#### Stuetzenfuss._hinweise

```python
def _hinweise(self, f: Form) -> List[str]
```

Was auffällt, ohne ein Nachweis zu sein: die Dicke der Fuge und der Nähte.

#### Stuetzenfuss.form_schreiben

```python
def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None
```

Was der Beton trägt, welche Fläche drückt, und die Masse von Knagge und Nähten.

#### Stuetzenfuss.lage

```python
def lage(self, f: Form, masse: Dict[str, Any]) -> str
```

Der erste Satz der Herleitung: was wo steht, und wo die Kräfte gelten.

#### Stuetzenfuss._flansch_schreiben

```python
@staticmethod
def _flansch_schreiben(f: Form, fuss: Fuss, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> Dict[str, Wert]
```

Der Streifen unter einem Flansch. Zurück kommen seine Masse und die der Stütze.

#### Stuetzenfuss.legende

```python
def legende(self, b: Verbindungsbefund) -> List[str]
```


## Konstanten

- `REFERENZ_EINLEITUNG = 'SIA 263:2013, 6.8.1.3'`
- `VORGABEN = (Gruppe(T('Fussplatte', zusammenhang='stahl'), _platte), Gruppe(T('Mö…`
- `HILFE = {'platte': {'zeilen': [[T('Dicke'), T('eine dünne Platte biegt sich n…` – Die Hilfe je Kapitel ihrer Maske.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.vorgaben]]
- [[opencivil.core.wahl]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.oertliche_pressung]]
- [[opencivil.stahlprofile.tabelle]]
- [[opencivil.verbindungen.arten.stuetzenfuss_bild]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.fuss]]
- [[opencivil.verbindungen.hilfe]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.mittel.unterlage]]
- [[opencivil.verbindungen.nachweise_fuss]]
- [[opencivil.verbindungen.raumbild]]
- [[opencivil.verbindungen.zeichnung]]

## Gebraucht von

- [[opencivil.projekt.verbindung_fuss]]
- [[opencivil.verbindungen.arten]]
- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.stuetzenfuss_bild]]
- [[opencivil.web.verbindungsdaten]]

## Formeln aus diesem Modul

- [[Breite des Streifens unter dem Steg]] · `Stuetzenfuss._flaeche_schreiben`
- [[Druckfestigkeit vor einer Knagge]] · `Stuetzenfuss._knagge_schreiben`
- [[Hebelarm einer Knagge]] · `Stuetzenfuss._knagge_schreiben`
- [[Länge des Streifens unter dem Steg]] · `Stuetzenfuss._flaeche_schreiben`
- [[Länge des Streifens unter einem Flansch]] · `Stuetzenfuss._flansch_schreiben`
- [[Nähte am Steg eines I-Profils]] · `Stuetzenfuss._naht_schreiben`
- [[Nähte an beiden Flanschen eines I-Profils]] · `Stuetzenfuss._naht_schreiben`
- [[Tiefe des Streifens unter einem Flansch]] · `Stuetzenfuss._flansch_schreiben`
- [[Tiefe einer Knagge im Beton]] · `Stuetzenfuss._knagge_schreiben`
- [[Umfang eines I-Profils]] · `Stuetzenfuss._naht_schreiben`
- [[Wirksame Breite einer Knagge]] · `Stuetzenfuss._knagge_schreiben`
- [[Wirksame Fläche unter einer Fussplatte]] · `Stuetzenfuss._flaeche_schreiben`
- [[Wirksamer Überstand eines Blechs]] · `Stuetzenfuss._knagge_schreiben`
