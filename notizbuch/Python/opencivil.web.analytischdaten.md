---
erzeugt: f190e792c182
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/analytischdaten.py
> was die Oberflaeche von einem Balkensystem analytisch zeigt.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/analytischdaten.py)

## VERANTWORTUNG

Aus dem Befund eines analytischen Systems
([[opencivil.analytisch.werk#AnalytischerBefund|AnalytischerBefund]]) die Daten fuer die
Oberflaeche, in der Form des Balkensystems mit Zahlen
([[opencivil.web.balkendaten]]), wo sie dieselbe sein kann:

* mit jeder Rechnung eine knappe Uebersicht ([[opencivil.web.analytischdaten#uebersicht|uebersicht]]): die
  Meldungen, die Knoten ohne Drehsteifigkeit, womit gezeichnet wird, welche
  Verhaeltnisse «Vereinfachen» zeigt, und je Fall je Stab die Extremwerte –
  Formel und Stelle – und die Lagerkraefte als Formeln;
* auf Anfrage die Bilder eines Falls ([[opencivil.web.analytischdaten#verlauf|verlauf]]): je Stab seine Lage,
  Proben fuer die Form, die Marken mit Formel und Stelle und je Stueck die
  Formeln fuer das Darueberfahren; je Knoten seine Verschiebung, je Lager
  seine Kraefte, und womit die Form des Falls gezeichnet ist;
* je Linie ihre Achsen und ihre Laenge ([[opencivil.web.analytischdaten#linien|linien]]), auch ohne Rechnung;
* der Katalog der Art ([[opencivil.web.analytischdaten#katalog|katalog]]).


## FORMEL UND FORM

Was dasteht, ist eine Formel – im Bild als Klartext, «qL²/8», in der
Zusammenfassung als LaTeX ([[opencivil.analytisch.darstellung]]). Die
Form eines Bildes braucht trotzdem Zahlen: gezeichnet wird mit L = 1,
EI = 1, q = 1 und den Verhaeltnissen unter «Vereinfachen»
([[opencivil.analytisch.rechnung#zahlwert|zahlwert]]); wo sie offen sind, sagt
`form` unter dem Bild, womit gezeichnet ist. Eine Stelle ist ein
Vielfaches von L ab dem Anfang des Stabs, «L/2». Gerechnet wird hier
nichts, was in eine Rechnung eingeht: die Zahlen dienen dem Auge.

## Inhalt

### _Schrift

```python
class _Schrift
```

Die Formeln eines Systems: Klartext fuers Bild, LaTeX fuer die Zusammenfassung, Zahlen fuers Auge.

#### _Schrift.text

```python
def text(self, wert: Quotient, art: str) -> str
```

#### _Schrift.latex

```python
def latex(self, wert: Quotient, art: str) -> str
```

#### _Schrift.zahl

```python
def zahl(self, wert: Quotient, art: str) -> float
```

#### _Schrift.extremzahl

```python
def extremzahl(self, w: Extremwert, art: str) -> float
```

### uebersicht

```python
def uebersicht(befund: Optional[AnalytischerBefund]) -> Dict[str, Any]
```

Was die Oberflaeche nach jeder Rechnung von einem System weiss – ohne
die Bilder. Ohne Befund lief es nicht.

### _form

```python
def _form(befund: AnalytischerBefund, faelle: Sequence[Fall]) -> Optional[str]
```

Womit die Bilder der Faelle `faelle` gezeichnet sind, wo die Formeln es
offen lassen: «Form mit EA = 1000EI/L², F = qL» – nur, was in ihren
Ergebnissen vorkommt, und nichts, wo alles feststeht.

### _veraenderliche

```python
def _veraenderliche(fall: Fall) -> FrozenSet[str]
```

Welche Zeichen und Verhaeltnisse in den Ergebnissen eines Falls stehen – Verlaeufe, Knoten, Lager.

### _fall

```python
def _fall(befund: AnalytischerBefund, schrift: _Schrift, name: str) -> Dict[str, Any]
```

Je Stab und Groesse die Extremwerte als LaTeX, und die Lagerkraefte.

### _extreme

```python
def _extreme(x: Extreme, art: str, schrift: _Schrift) -> Dict[str, Any]
```

Die Extremwerte einer Groesse auf einem Stab – oder dass sie null ist oder die Stelle offen.

### faelle

```python
def faelle(befund: Optional[AnalytischerBefund]) -> List[str]
```

Die Namen der gerechneten Faelle, Lastfaelle zuerst – keine, wenn das System nicht rechnet.

### verlauf

```python
def verlauf(befund: AnalytischerBefund, name: str) -> Dict[str, Any]
```

Die Bilder eines Falls: je Stab Lage, Proben, Marken und Formeln, je
Knoten seine Verschiebung, je Lager seine Kraefte, und die groesste
Verschiebung im Bild – alles in Vielfachen von L, die Zahlen nur fuers
Auge (FORMEL UND FORM).

### _quer

```python
def _quer(c: float, s: float, achse: int) -> Tuple[float, float]
```

Wohin ein Verlauf von u_x (`achse` 0) oder u_z (1) quer zum Stab
positiv aufgetragen wird: zu der Seite, in die diese Achse des Systems
zeigt – eine Durchbiegung nach unten steht so auch unten. Liegt der
Stab in der Achse, zur gestrichelten Faser wie jeder andere Verlauf.

### _proben

```python
def _proben(intervalle: Sequence[Intervall], stellen: Sequence[float], schrift: _Schrift) -> List[Dict[str, Any]]
```

Die Werte laengs des Stabs fuer die Form: je Stueck beide Enden – an
einem Sprung beide Seiten –, dazwischen gleichmaessig und an jedem
Extremwert, damit die Kurve durch seinen Punkt geht.

### _als_zahlen

```python
def _als_zahlen(p: Any, art: str, schrift: _Schrift) -> List[float]
```

Die Koeffizienten eines Verlaufs als Zahlen fuers Auge – mit L = 1 gilt jede Potenz von x gleich.

### _marken

```python
def _marken(intervalle: Sequence[Intervall], x: Extreme, feld: str, schrift: _Schrift) -> List[Dict[str, Any]]
```

Was an einem Verlauf angeschrieben ist: die Werte an den Enden, wo sie
nicht null sind, und die Extremwerte dazwischen mit ihrer Stelle – an
einer Stelle, die nur genaehert ist, mit «≈». Wo die Stelle offen ist
(`unklar`), nur die Enden.

### _verschiebungsmarke

```python
def _verschiebungsmarke(extreme: Dict[str, Extreme], schrift: _Schrift) -> Optional[Dict[str, Any]]
```

Was am verschobenen Stab steht: von den Extremwerten von u_x und u_z der,
der im Bild am weitesten ausschlaegt, mit Zeichen und Stelle – keiner,
wo beide Stellen offen sind.

### _knoten

```python
def _knoten(e: Ergebnis, verschiebungen: Dict[str, Tuple[Quotient, Quotient, Optional[Quotient]]], schrift: _Schrift) -> Dict[str, Dict[str, Any]]
```

Je Knoten seine Lage, seine Verschiebung fuers Auge und als Formeln – und ob seine Drehung offen ist.

### _lager

```python
def _lager(lagerkraefte: Dict[str, Tuple[Quotient, Quotient, Quotient]], schrift: _Schrift) -> List[Dict[str, Any]]
```

Je Lager seine Kraefte fuers Bild: ein Pfeil zeigt, wohin die Kraft im
Bild wirkt – daneben ihr Betrag als Formel, mit umgekehrtem Zeichen,
wo der Pfeil umkehrt. Was genau null ist, fehlt.

### linien

```python
def linien(eintrag: BalkensystemAnalytischEintrag) -> Dict[str, Dict[str, Any]]
```

Je Linie ihre Achsen – x laengs, z zur gestrichelten Faser
([[opencivil.analytisch.verlauf#faser|faser]]) – und ihre Laenge als
Vielfaches von L, «√2·L»: fuer die Faser, die Lasten quer und das
Fenster der Linie, auch wenn das System nicht rechnet. Eine Linie, deren
Knoten fehlen, nicht zu lesen sind oder zusammenfallen, hat keine.

### katalog

```python
def katalog() -> Dict[str, Any]
```

Der Katalog des Balkensystems analytisch – dieselben Schluessel wie der
eines Balkensystems mit Zahlen, wo es sie braucht ([[opencivil.web.systemkatalog#netzkatalog|netzkatalog]]):
ohne Querschnitte und Materialien, die Lasten als Vielfache ihres
Zeichens. `genau` sagt der Seite, dass jede Zahl ein Bruch ist
([[opencivil.algebra.text#gekuerzt|gekuerzt]]); `ergebnisse`, wie die
Ergebnisse heissen und wohin eine Lagerkraft zeigt.

### _ergebnisse

```python
def _ergebnisse() -> Dict[str, Any]
```

Wie die Ergebnisse heissen – ohne Einheiten: die stehen in den Formeln.


## Konstanten

- `LAENGSTE_FORMEL = 120` – So lang darf eine Formel im Bild sein – laenger, und sie steht als «⋯» da; ganz steht sie in der Herleitung.
- `LAENGSTE_LATEX = 2000` – So lang in der Zusammenfassung, als LaTeX – wie in der Herleitung.
- `_ART = {feld: art for feld, art, _ in GROESSEN}` – Je Groesse eines Verlaufs ihre Art: kraft, moment, verschiebung, verdrehung.
- `_ZEICHEN = {'N': 'N', 'V': 'V', 'M': 'M', 'ux': 'u_x', 'uz': 'u_z', 'phi': 'φ'}` – Je Groesse ihr Zeichen im Klartext, wie es vor einem Wert steht.
- `_KNOTENWERTE = (('u_x', 'verschiebung'), ('u_z', 'verschiebung'), ('φ', 'verdrehung'…` – Die Verschiebung eines Knotens: Zeichen und Art je Wert.
- `_LAGERKRAEFTE = (('R_x', 'kraft', 'x', False), ('R_z', 'kraft', 'z', False), ('M', 'm…` – Die Lagerkraefte eines Knotens: Zeichen, Art, Achse und ob ein Moment.
- `LASTNAMEN = Lastnamen(stablast={Lastart.LINIENLAST: 'q', Lastart.EINZELLAST: 'F',…` – Wie die Lasten heissen ([[opencivil.web.systemkatalog#Lastnamen|Lastnamen]]): das Zeichen, dessen Vielfaches sie sind – eine Verschiebung eines Lagers ein Vielfaches von L, eine Verdrehung in rad.
- `_DIAGRAMME = {**DIAGRAMME, 'ux': ('u_x', T('Verschiebung u_x'), 'ux', 'ux'), 'uz':…` – Die Diagramme – wie im Balkensystem, dazu die Verschiebungen in x und z, jede zu ihrer Seite des Stabs ([[opencivil.web.analytischdaten#_quer|_quer]]).

## Braucht

- [[opencivil.algebra]]
- [[opencivil.algebra.text]]
- [[opencivil.analytisch.darstellung]]
- [[opencivil.analytisch.extremwerte]]
- [[opencivil.analytisch.modell]]
- [[opencivil.analytisch.rechnung]]
- [[opencivil.analytisch.verlauf]]
- [[opencivil.analytisch.werk]]
- [[opencivil.core.einheiten]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wahl]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.stabwerk.modell]]
- [[opencivil.stabwerk.system]]
- [[opencivil.web.balkendaten]]
- [[opencivil.web.systemkatalog]]

## Gebraucht von

- [[opencivil.web.katalogdaten]]
- [[opencivil.web.zeichendaten]]
