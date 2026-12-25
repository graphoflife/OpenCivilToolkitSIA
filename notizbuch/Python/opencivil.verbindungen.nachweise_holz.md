---
erzeugt: 57952a6b9ffe
art: modul
tags: [modul]
---
> [!abstract] opencivil/verbindungen/nachweise_holz.py
> die Nachweise am Holz einer Verbindung (SIA 265:2012).
> Paket [[opencivil.verbindungen]] · [Quelltext](../../opencivil/verbindungen/nachweise_holz.py)

## VERANTWORTUNG

Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, wie im
Stahlbau ([[opencivil.verbindungen.nachweise|.nachweise]]):

- die Stabdübel oder Bolzen, zusammen «Stifte»: je Stift seine Kraft gegen
  seinen Widerstand, (88);
- das Holz im Anschluss: der Restquerschnitt unter N und M, (6), (14), (21)
  und (22), seine Schubspannung, (23), und der Block, der unter Zug ausreisst;
- der Querzug: was die Stifte quer zur Faser abreissen wollen, (140).

Die Bemessungswerte der Norm gelten für die Feuchteklasse 1 ohne stossartige
Einwirkung: jeder Widerstand bekommt η = η_w · η_t.


## NACH VORGABE, NICHT NACHGESCHLAGEN

Die Norm nennt für den Block keine Formel. Er hält mit dem Grösseren aus dem
Zug hinter der hintersten Spalte und dem Abscheren seiner beiden Flanken; die
Flanken zählen mit den Werten von (26) und (27) und erst ab 150 mm Länge.
Das Moment zählt nicht mit. Beim Querzug braucht es ab a/h = 0.7 nichts:
darunter verlangt der Anhang eine Verstärkung, einen Widerstand des Holzes
ohne sie nennt die Ausgabe 2012 nicht.


## EINHEITEN

SI-Basis.

## Inhalt

### stifttrag

```python
def stifttrag(stifte: Stiftanschluss, rho_k: Callable[[str], float], k: Schraubenkraft) -> Stifttrag
```

Was der Stift `k` trägt, unter dem Winkel seiner Kraft – `rho_k` je Rolle eines Holzes.

### rohdichte

```python
def rohdichte(e: Eingaben) -> Callable[[str], float]
```

Je Rolle eines Holzes seine charakteristische Rohdichte, kg/m³.

### Holznachweis

```python
class Holznachweis(Verbindungsnachweis)
```

Ein Nachweis am Holz: er liest die Kräfte aller Stifte zusammen.

#### Holznachweis.vorweg

```python
def vorweg(self, e: Eingaben, p: Protokoll, b: Any) -> None
```

Nichts: das Holz bekommt alles, nicht den Teil eines Blechs.

#### Holznachweis.ein_teil

```python
def ein_teil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Any, teil: Any, vorweg: Any) -> Fallausgang
```

#### Holznachweis.in_allen

```python
def in_allen(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, stifte: Stiftanschluss, s: Schnittkraefte, stossartig: bool) -> Fallausgang
```

Jedes Holz für sich; es zählt, wo es am wenigsten aufgeht.

#### Holznachweis.hoelzer

```python
@staticmethod
def hoelzer(stifte: Stiftanschluss) -> Sequence[Holzanschluss]
```

Welche Hölzer er prüft.

#### Holznachweis.im_holz

```python
def im_holz(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss, s: Schnittkraefte, stossartig: bool) -> Fallausgang
```

### schlechtester

```python
def schlechtester(je_holz: Sequence[Tuple[str, Fallausgang]]) -> Fallausgang
```

Von mehreren Hölzern das, wo es am wenigsten aufgeht, mit seinem Ort im Satz.

### _rang

```python
def _rang(fall: Fallausgang) -> Tuple[int, float]
```

Zuerst, was nicht aufgeht, dann was offen bleibt, dann der kleinste Erfüllungsgrad.

### Stabduebeltrag

```python
class Stabduebeltrag(Holznachweis)
```

Jeder Stift mit seiner Kraft und dem Widerstand unter ihrem Winkel.

- `THEMA = T('Stabdübel im Holz')`
- `ART = 'Fh'`
- `FELD = 'stabduebel'`
- `MEISTE = T('Kraft des am stärksten ausgenützten Stifts')`
- `BEDINGUNG = T('Kraft gegen Widerstand eines Stifts')`

#### Stabduebeltrag.in_allen

```python
def in_allen(self, e, p, w, stifte, s, stossartig) -> Fallausgang
```

Ein Stift geht durch alle Hölzer: sie zählen zusammen.

#### Stabduebeltrag.widerstand

```python
@staticmethod
def widerstand(e: Eingaben, p: Protokoll, w: Zwischenwerte, trag: Any, eta: Wert, werte: Sequence[Wandwerte]) -> Wert
```

Was der Stift trägt, mit seiner Herleitung.

#### Stabduebeltrag.grund

```python
@staticmethod
def grund(trag: Any) -> str
```

Wie er versagt, als Satz.

#### Stabduebeltrag._winkel

```python
@staticmethod
def _winkel(e: Eingaben, p: Protokoll, w: Zwischenwerte, stifte: Stiftanschluss, k: Schraubenkraft, F_x: Wert, F_z: Wert) -> List[Wert]
```

Je Holz den Winkel der Kraft zu seiner Faser – in einem, das durchläuft, einen eigenen.

### Bolzentrag

```python
class Bolzentrag(Stabduebeltrag)
```

Dasselbe mit Bolzen: sie tragen wie Stabdübel (SIA 265:2012, 6.3.1.2).

- `THEMA = T('Bolzen im Holz')`

### HolzImAnschluss

```python
class HolzImAnschluss(Holznachweis)
```

Der Querschnitt ohne Schlitze und Löcher, und der Block, der ausreisst.

- `THEMA = T('Holz im Anschluss')`
- `ART = 'Hn'`
- `FELD = 'holz'`

#### HolzImAnschluss.hoelzer

```python
@staticmethod
def hoelzer(stifte)
```

Nur, was hier endet: ein durchlaufendes Holz hat eigene Kräfte, die niemand nennt.

#### HolzImAnschluss.im_holz

```python
def im_holz(self, e, p, w, holz, s, stossartig) -> Fallausgang
```

#### HolzImAnschluss._querschnitt

```python
@staticmethod
def _querschnitt(e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss) -> Wert
```

Was vom Querschnitt neben Schlitzen und Löchern bleibt.

#### HolzImAnschluss._loch

```python
@staticmethod
def _loch(e: Eingaben, w: Zwischenwerte, holz: Holzanschluss) -> Wert
```

Der Durchmesser eines Lochs: bei Stabdübeln ihr eigener.

#### HolzImAnschluss._normalspannung

```python
@staticmethod
def _normalspannung(e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss, s: Schnittkraefte, eta: Wert, A: Wert) -> Optional[Ausnuetzung]
```

N und M im Restquerschnitt, an der Spalte, wo sie ihn am meisten ausnützen.

#### HolzImAnschluss._ausmitte

```python
@staticmethod
def _ausmitte(p: Protokoll, w: Zwischenwerte, holz: Holzanschluss, N: Wert, f_m: Wert, eta: Wert, A: Wert) -> Tuple[Wert, Wert]
```

Die Stifte drücken an einer Seite auf das Holz, nicht in seiner Achse: das biegt es quer.

#### HolzImAnschluss._schub

```python
@staticmethod
def _schub(e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss, s: Schnittkraefte, eta: Wert, A: Wert) -> Optional[Ausnuetzung]
```

Die grösste Querkraft zwischen den Spalten: das Moment macht sie grösser als V.

#### HolzImAnschluss._block

```python
def _block(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss, s: Schnittkraefte, eta: Wert) -> Optional[Ausnuetzung]
```

Der Block zwischen den äussersten Reihen, bis zum Hirnholz – `None`: nichts hält ihn.

### Querzug

```python
class Querzug(Holznachweis)
```

Was die Stifte quer zur Faser vom Rest des Holzes abreissen wollen.

- `THEMA = T('Querzug im Holz')`
- `ART = 'Ft90'`
- `FELD = 'querzug'`

#### Querzug.im_holz

```python
def im_holz(self, e, p, w, holz, s, stossartig) -> Fallausgang
```

### queranschluss

```python
def queranschluss(p: Protokoll, w: Zwischenwerte, h: Wert, richtungen: Sequence[Tuple[float, float]], verstaerkung: Optional[Wert]) -> Fallausgang
```

Der Querzug in einem Holz der Höhe `h`: je Richtung die Kraft, die das
Verbindungsmittel quer zur Faser bringt, und a, sein grösster Abstand vom
beanspruchten Rand – `verstaerkung` der Widerstand quer zur Faser.

### kontaktfuge

```python
def kontaktfuge(e: Eingaben, p: Protokoll, w: Zwischenwerte, N: Wert, flaeche: Tuple[float, float], rolle: str, stossartig: bool) -> Fallausgang
```

Der Druck `N` einer Stirn auf der `flaeche` b × h gegen ein Holz, quer zu dessen Faser.


## Konstanten

- `REFERENZ_NETTO = 'SIA 265:2012, 6.1.1.8'`
- `REFERENZ_EINSEITIG = 'SIA 265:2012, 6.1.1.10'`
- `REFERENZ_FLANKE = {False: 'SIA 265:2012, 4.2.6, (26)', True: 'SIA 265:2012, 4.2.6, (27)…`
- `REFERENZ_QUERZUG = 'SIA 265:2012, Anhang D.2, (140)'`
- `FLANKE = {False: 0.6, True: 0.8}` – Der Anteil von f_v,d an einer Flanke: Vollholz, Brettschichtholz.
- `FLANKE_AB = 0.15` – Eine kürzere Flanke zählt nicht, m.
- `OHNE_VERSTAERKUNG_AB = 0.7` – Ab diesem Verhältnis a/h braucht der Querzug keine Verstärkung.
- `NACHWEISE = (Stabduebeltrag, HolzImAnschluss, Querzug)` – Die Nachweise am Holz mit Stabdübeln, in der Folge ihrer Herleitung.
- `MIT_BOLZEN = (Bolzentrag, HolzImAnschluss, Querzug)` – Dieselben mit Bolzen.

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.protokoll]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]
- [[opencivil.holzbau.gleichungen]]
- [[opencivil.material.holz]]
- [[opencivil.nachweis.qa_holz_werte]]
- [[opencivil.verbindungen.bausteine]]
- [[opencivil.verbindungen.gruppe]]
- [[opencivil.verbindungen.mittel.querdruck]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.nachweise]]

## Gebraucht von

- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.holz_an_blech]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.nachweise_formteil]]
- [[opencivil.verbindungen.nachweise_nagel]]
- [[opencivil.verbindungen.nachweise_versatz]]
- [[opencivil.verbindungen.nachweise_vollgewinde]]

## Formeln aus diesem Modul

- [[Ausreissen aus Brettschichtholz, auf Abscheren]] · `HolzImAnschluss._block`
- [[Ausreissen aus dem Holz, auf Zug]] · `HolzImAnschluss._block`
- [[Ausreissen aus Vollholz, auf Abscheren]] · `HolzImAnschluss._block`
- [[Biegewiderstand einer Lasche quer]] · `HolzImAnschluss._ausmitte`
- [[Biegewiderstand eines Restquerschnitts aus Holz]] · `HolzImAnschluss._normalspannung`
- [[Druck und Biegung im Restquerschnitt aus Holz]] · `HolzImAnschluss._normalspannung`
- [[Kraft einer Schraube]] · `Stabduebeltrag.in_allen`
- [[Lage eines Queranschlusses in der Höhe]] · `queranschluss`
- [[Normalkraftwiderstand eines Restquerschnitts aus Holz]] · `HolzImAnschluss._normalspannung`
- [[Querdruckwiderstand einer Kontaktfläche]] · `kontaktfuge`
- [[Quermoment in einer Lasche]] · `HolzImAnschluss._ausmitte`
- [[Querschnitt eines genagelten Holzes]] · `HolzImAnschluss._querschnitt`
- [[Querzug an einem Queranschluss]] · `queranschluss`
- [[Restquerschnitt eines Holzes mit Schlitzblechen]] · `HolzImAnschluss._querschnitt`
- [[Schubwiderstand eines Restquerschnitts aus Holz]] · `HolzImAnschluss._schub`
- [[Winkel zwischen Kraft und Faser]] · `Stabduebeltrag._winkel`
- [[Winkel zwischen Kraft und Faser im zweiten Holz]] · `Stabduebeltrag._winkel`
