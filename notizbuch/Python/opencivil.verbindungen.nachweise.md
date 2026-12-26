---
erzeugt: fdc964bb6d2b
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise.py
> die Nachweise einer Verbindung im Stahlbau (SIA 263:2013).
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise.py)

## VERANTWORTUNG

Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, aus den
Bausteinen ([[opencivil.verbindungen.bausteine|.bausteine]]) und dem, was in ihnen wirkt:

- Abscheren der Schrauben, (73) bis (75);
- Lochleibung in den Blechen, (76);
- Riss durch die Löcher: der Nettoquerschnitt, (39) und (82), und der Block,
  der ausreisst, (83);
- das volle Blech unter N, V und M: die Vergleichsspannung, (6);
- die Kehlnaht, (87) und (88);
- der Steg, an den das Blech geschweisst ist, auf Schub;
- was von einem ausgeklinkten Träger übrig ist, unter N, V und M.

Mehrere Bleche und Risse sind eine Frage: es zählt, was am meisten
ausgenützt ist, und nur das steht im Urteil.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Lochleibung unter schräger Kraft quadratisch, V und N an einem Riss linear
zusammengezählt, das Moment in der Lochreihe elastisch mit dem Wert von
(39), und die Schubspannung im vollen Blech gleichmässig verteilt, zusammen
mit der grössten Normalspannung. Alles auf der sicheren Seite ausser der
gleichmässigen Schubspannung: elastisch ist sie in der Mitte das 1.5-fache,
dort aber ohne Biegespannung.


## EINHEITEN

SI-Basis.

## Inhalt

### kraftstellen

```python
def kraftstellen(si: float) -> int
```

Wie viele Stellen eine Kraft je Verbindungsmittel in kN braucht: ein Nagel
trägt 0.75 kN, und mit 0.8 ginge die nächste Formel nicht mehr auf.

### momentstellen

```python
def momentstellen(si: float) -> int
```

Dasselbe für ein Moment in kNm.

### Ausnuetzung

```python
class Ausnuetzung(NamedTuple)
```

Ein Ort und was dort gegeneinander steht.

- `ort: str`
- `vergleich: Vergleich`

### massgebend

```python
def massgebend(orte: Sequence[Ausnuetzung], allein: str='') -> Fallausgang
```

Der Ort mit dem kleinsten Erfüllungsgrad, bei gleichem der erste –
`allein` sagt, wo, wenn es nur einen gibt.

### summe

```python
def summe(p: Protokoll, w: Zwischenwerte, name: str, paare: Sequence[Tuple[Wert, Wert]]) -> Optional[Vergleich]
```

Einwirkungen gegen ihre Widerstände: eine allein steht direkt dagegen,
mehrere zählen linear zusammen und stehen gegen eins. `None`: keine.

### Verbindungsnachweis

```python
class Verbindungsnachweis(Bauteilnachweis)
```

Ein Nachweis einer Verbindung: `bauteil` stellt die Bausteine, je Kombination ein Grad.

- `UNBEREIT = T('Die Masse passen nicht zusammen.')`

#### Verbindungsnachweis.vorweg

```python
def vorweg(self, e: Eingaben, p: Protokoll, b: Any) -> None
```

#### Verbindungsnachweis.ein_teil

```python
def ein_teil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Any, teil: Any, vorweg: Any) -> Fallausgang
```

#### Verbindungsnachweis.fall

```python
def fall(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Any, wirkung: Wirkung) -> Fallausgang
```

### wirkt

```python
def wirkt(s: Schnittkraefte) -> bool
```

### belastet

```python
def belastet(p: Protokoll, b: Any, wirkung: Wirkung) -> Iterator[Tuple[Schraubengruppe, Schnittkraefte]]
```

Je Schraubengruppe, in der etwas wirkt, sie und ihre Kräfte, unter ihrer Überschrift.

### Abscheren

```python
class Abscheren(Verbindungsnachweis)
```

Die am stärksten belastete Schraube auf Abscheren.

- `THEMA = T('Abscheren der Schrauben')`
- `ART = 'Fv'`
- `FELD = 'abscheren'`

#### Abscheren.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```

#### Abscheren._gruppe

```python
@staticmethod
def _gruppe(e: Eingaben, p: Protokoll, w: Zwischenwerte, gruppe: Schraubengruppe, s: Schnittkraefte) -> Vergleich
```

Die am stärksten belastete Schraube einer Gruppe.

### _geteilt

```python
def _geteilt(p: Protokoll, w: Zwischenwerte, F: Wert, m: int, symbol: str, titel: str) -> Wert
```

Ein `m`-tel einer Kraft: in jeder von `m` Scherfugen oder jedem von `m` gleichen Blechen.

### _je_blech

```python
def _je_blech(p: Protokoll, w: Zwischenwerte, F: Wert, blech: Lochblech) -> Wert
```

Was ein Blech von der Kraft `F` bekommt, wo mehrere gleiche liegen.

### schraubenkraft_schreiben

```python
def schraubenkraft_schreiben(p: Protokoll, w: Zwischenwerte, bild: Schraubenbild, s: Schnittkraefte, k: Optional[Schraubenkraft]=None, referenz: str=REFERENZ_GLEICHGEWICHT, quer: bool=False) -> Tuple[Wert, Wert]
```

Die Anteile längs N und längs V in der Schraube `k`, ohne Angabe in der
am stärksten belasteten, als Beträge. `quer`: siehe
[[opencivil.verbindungen.bausteine#Schraubengruppe|quer]].

### Lochleibung

```python
class Lochleibung(Verbindungsnachweis)
```

Der Druck der Schrauben auf die Lochwand, je Blech.

- `THEMA = T('Lochleibung')`
- `ART = 'Fb'`
- `FELD = 'lochleibung'`

#### Lochleibung.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```

#### Lochleibung._gruppe

```python
def _gruppe(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, gruppe: Schraubengruppe, s: Schnittkraefte) -> List[Ausnuetzung]
```

Je Blech einer Gruppe seine Lochwand.

### Lochriss

```python
class Lochriss(Verbindungsnachweis)
```

Das Blech reisst durch die Löcher: der Nettoquerschnitt oder ein Block.

- `THEMA = T('Riss durch die Löcher')`
- `ART = 'net'`
- `FELD = 'lochriss'`

#### Lochriss.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```

#### Lochriss._gruppe

```python
def _gruppe(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, gruppe: Schraubengruppe, s: Schnittkraefte) -> List[Ausnuetzung]
```

Je Blech einer Gruppe, wie es an ihren Löchern reisst.

#### Lochriss._schwaechster

```python
def _schwaechster(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, s: Schraube, blech: Lochblech, quer: bool) -> Wert
```

Der kleinste Widerstand der Risse in einer Richtung.

#### Lochriss.riss

```python
@staticmethod
def riss(e: Eingaben, p: Protokoll, w: Zwischenwerte, s: Schraube, blech: Lochblech, r: Riss) -> Wert
```

Der Widerstand entlang eines Risses, mit seinen Flächen.

#### Lochriss._lochreihe

```python
@staticmethod
def _lochreihe(e: Eingaben, p: Protokoll, w: Zwischenwerte, gruppe: Schraubengruppe, blech: Lochblech, N: Wert, s: Schnittkraefte) -> List[Ausnuetzung]
```

Zug und das Moment der Schrauben in der äussersten Lochreihe, elastisch
im Nettoquerschnitt – von mehreren gleichen Blechen in allen zusammen.

### vergleichsspannung

```python
def vergleichsspannung(p: Protokoll, w: Zwischenwerte, sigma: Wert, tau: Wert, f_yd: Wert, kurz: str='') -> Vergleich
```

Normal- und Schubspannung zusammen, gegen die Streckgrenze – `kurz` hält mehrere Stellen auseinander.

### Blechspannung

```python
class Blechspannung(Verbindungsnachweis)
```

Das volle Blech unter N, V und M: die Vergleichsspannung.

- `THEMA = T('Spannung im Blech')`
- `ART = 'sig'`
- `FELD = 'blech'`

#### Blechspannung.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```

#### Blechspannung._schnitt

```python
@staticmethod
def _schnitt(e: Eingaben, p: Protokoll, w: Zwischenwerte, schnitt: Blechschnitt, s: Schnittkraefte) -> Vergleich
```

Die Vergleichsspannung in einem Schnitt.

### Kehlnaht

```python
class Kehlnaht(Verbindungsnachweis)
```

Zwei Kehlnähte unter N, V und M: die Kraft je Länge am äussersten Punkt.

- `THEMA = T('Kehlnaht')`
- `ART = 'Fw'`
- `FELD = 'kehlnaht'`

#### Kehlnaht.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```

### Stegschub

```python
class Stegschub(Verbindungsnachweis)
```

Der Steg, auf den das Blech geschweisst ist: V fliesst beidseits des
Blechs in ihn. Zug oder ein Moment biegen ihn quer zu seiner Ebene; dafür
gibt die SIA 263 keine Formel.

- `THEMA = T('Steg am Blech')`
- `ART = 'Vw'`
- `FELD = 'steg'`

#### Stegschub.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```

### Ausklinkung

```python
class Ausklinkung(Verbindungsnachweis)
```

Der Rest eines ausgeklinkten Trägers am Ende der Ausklinkung: V mit dem
Moment aus dem Weg dorthin, N mit dem aus dem Versatz seines Schwerpunkts.
Elastisch, die grösste Normalspannung mit der mittleren Schubspannung im
Steg – das eine am Rand, das andere in der Mitte: auf der sicheren Seite.

- `THEMA = T('Träger an der Ausklinkung')`
- `ART = 'A'`
- `FELD = 'ausklinkung'`

#### Ausklinkung.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```

### Stirnkraft

```python
class Stirnkraft(Verbindungsnachweis)
```

Eine Normalkraft quer zu einer Stirnplatte oder zu den Schenkeln von
Winkeln am tragenden Bauteil. Zug biegt sie, und die Schrauben bekommen
Hebelkräfte dazu; an einem Steg biegt auch Druck ihn
quer. Beides verlangt die SIA 263 zu erfassen, gibt aber keine Formel.
Druck auf den Flansch einer Stütze geht durch Kontakt in deren Steg.

- `THEMA = T('Normalkraft am tragenden Bauteil')`
- `ART = 'Ft'`
- `FELD = 'stirnkraft'`

#### Stirnkraft.fall

```python
def fall(self, e, p, w, b, wirkung) -> Fallausgang
```


## Konstanten

- `REFERENZ_GLEICHGEWICHT = 'SIA 263:2013, 6.6.3.1'`
- `REFERENZ_FLIESSEN = 'SIA 263:2013, 5.1.2.1, (38)'`
- `REFERENZ_NETTOZUG = 'SIA 263:2013, 5.1.2.1, (39)'`
- `REFERENZ_NETTOSCHUB = 'SIA 263:2013, 6.2.4.3, (82)'`
- `REFERENZ_BLOCK = 'SIA 263:2013, 6.2.4.3, (83)'`
- `REFERENZ_VERGLEICH = 'SIA 263:2013, 4.3.5.4, (6)'`
- `REFERENZ_SCHUB = 'SIA 263:2013, 5.1.4.1'`
- `NICHTS = 1e-06` – Unter dieser Kraft oder diesem Moment wirkt nichts, N und Nm.
- `OHNE = Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)`
- `NACHWEISE = (Abscheren, Lochleibung, Lochriss, Blechspannung, Kehlnaht, Stegschub…` – Die Nachweise eines Fahnenblechs, in der Folge ihrer Herleitung.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.bauteilnachweis]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.mittel.schraube]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.auflage]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.nachweise_ankerplatte]]
- [[opencivil.verbindungen.nachweise_auflager]]
- [[opencivil.verbindungen.nachweise_ausklinkung]]
- [[opencivil.verbindungen.nachweise_druck]]
- [[opencivil.verbindungen.nachweise_einleitung]]
- [[opencivil.verbindungen.nachweise_einspannung]]
- [[opencivil.verbindungen.nachweise_formteil]]
- [[opencivil.verbindungen.nachweise_frei]]
- [[opencivil.verbindungen.nachweise_fuge]]
- [[opencivil.verbindungen.nachweise_fuss]]
- [[opencivil.verbindungen.nachweise_holz]]
- [[opencivil.verbindungen.nachweise_holzfuss]]
- [[opencivil.verbindungen.nachweise_knoten]]
- [[opencivil.verbindungen.nachweise_knotenblech]]
- [[opencivil.verbindungen.nachweise_koecher]]
- [[opencivil.verbindungen.nachweise_nagel]]
- [[opencivil.verbindungen.nachweise_rohr]]
- [[opencivil.verbindungen.nachweise_stabwerk]]
- [[opencivil.verbindungen.nachweise_stahlknoten]]
- [[opencivil.verbindungen.nachweise_stoss]]
- [[opencivil.verbindungen.nachweise_versatz]]
- [[opencivil.verbindungen.nachweise_vollgewinde]]

## Formeln aus diesem Modul

- [[Ausnützung, linear zusammengezählt]] · `summe`
- [[Ausreissen eines Blocks]] · `Lochriss.riss`
- [[Biegung im Nettoquerschnitt]] · `Lochriss._lochreihe`
- [[Bruttofläche einer Scherlinie]] · `Lochriss.riss`
- [[Fläche an der Ausklinkung]] · `Ausklinkung.fall`
- [[Fläche eines Stegs]] · `Ausklinkung.fall`
- [[Kraft einer Schraube]] · `Abscheren._gruppe`
- [[Kraft, auf mehrere gleiche Teile verteilt]] · `_geteilt`
- [[Lochleibung unter schräger Kraft]] · `Lochleibung._schraeg`
- [[Moment an der Ausklinkung]] · `Ausklinkung.fall`
- [[Naht unter N und M, je Länge]] · `Kehlnaht.fall`
- [[Naht unter V, je Länge]] · `Kehlnaht.fall`
- [[Nettofläche einer Risslinie]] · `Lochriss.riss`
- [[Normalspannung an der Ausklinkung]] · `Ausklinkung.fall`
- [[Normalspannung im Rechteck]] · `Blechspannung._schnitt`
- [[Resultierende in einer Kehlnaht]] · `Kehlnaht.fall`
- [[Schraubenkraft, elastisch verteilt]] · `schraubenkraft_schreiben`
- [[Schub im Nettoquerschnitt]] · `Lochriss.riss`
- [[Schub im Steg am Blech]] · `Stegschub.fall`
- [[Schubspannung im Rechteck]] · `Ausklinkung.fall`
- [[Schubspannung im Rechteck]] · `Blechspannung._schnitt`
- [[Schwerpunkt an der Ausklinkung]] · `Ausklinkung.fall`
- [[Trägheitsmoment an der Ausklinkung]] · `Ausklinkung.fall`
- [[Vergleichsspannung im Blech]] · `vergleichsspannung`
- [[Widerstandsmoment an der Ausklinkung]] · `Ausklinkung.fall`
- [[Widerstandsmoment eines Stegs]] · `Ausklinkung.fall`
- [[Wirksame Dicke eines Lochblechs]] · `Blechspannung._schnitt`
- [[Zug im Nettoquerschnitt]] · `Lochriss._lochreihe`
- [[Zug im Nettoquerschnitt]] · `Lochriss.riss`
- [[Zug im vollen Querschnitt]] · `Lochriss.riss`
