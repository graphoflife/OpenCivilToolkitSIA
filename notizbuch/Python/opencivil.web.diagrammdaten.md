---
erzeugt: 8d979af3f192
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/diagrammdaten.py
> was die Oberflaeche zeichnet, als JSON.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/diagrammdaten.py)

## VERANTWORTUNG

Die Punktfolgen der Diagramme: M-N-Interaktionslinien samt Knickpunkten,
Querkraft ueber Moment und ueber Neigung, die Bilder der Spannung-Dehnung-
Analyse. Die Werkstoffgesetze stehen seit 2026-11-26 fuer sich
([[opencivil.web.werkstoffkurven]]). Aus `web/api.py` herausgeloest, das
damit nur noch Katalog, Mitschrift, Loesung und Zusammenfassung abbildete; seit
2026-12-11 stehen die in [[opencivil.web.katalogdaten]] und
[[opencivil.web.loesungsdaten]].

Wie dort wird hier nichts nachgerechnet, was der Kern schon weiss: die Kurven
kommen aus denselben Funktionen wie die Nachweise, hier werden sie in kN,
kNm und mm umgesetzt. Die Diagramme bringen ihre Grössen mit ([[opencivil.web.diagrammdaten#Konstanten|MN]],
[[opencivil.web.diagrammdaten#Konstanten|MV]], [[opencivil.web.diagrammdaten#Konstanten|NEIGUNG]], [[opencivil.web.diagrammdaten#Konstanten|INTERAKTION]]): Achsentitel und Zahlen
setzt das Bild aus ihnen zusammen, statt die Einheiten selbst zu schreiben.
Jeder Fall trägt seinen Stand ([[opencivil.core.nachweis#Stand|Stand]]);
Farbe und Wort dazu nimmt das Bild von ihm – bis 2026-12-11 setzte es sie
aus `erfuellt` selbst zusammen, und was sich nicht führen liess, stand rot.

## Inhalt

### linien

```python
def linien(aufbau: Aufbau, loesung: Loesung) -> dict
```

Je gerechneter M-N-Nachweis seine Linien, dazu die Bemessungs- und
Knickpunkte – und die Kennung seines Bauteils, damit niemand sie aus
dem Schluessel lesen muss.

### querkraftkurven

```python
def querkraftkurven(aufbau: Aufbau, loesung: Loesung) -> dict
```

Der Querkraftwiderstand ueber dem Moment – eine Kurve je Tragrichtung.

Eine je Platte ohne Buegel, auch ohne Querkraft: dann rechnet der
Nachweis still, nur fuer dieses Bild. Die Waagrechte ist vorzeichenbehaftet: rechts das positive
Moment (Zug unten), links das negative (Zug oben). Beide Aeste im selben
Bild, weil sie dieselbe Platte beschreiben.

Einen Ast gibt es nur, wo auf der gezogenen Seite Bewehrung liegt. Fehlt
sie, gibt es kein `d` – und ohne `d` keinen Widerstand.

`v_Rd` haengt ueber `m_Rd(N_Ed)` von der Normalkraft ab. Welche gilt,
waehlt der Benutzer unter dem Diagramm, und sie steht an der Platte
(`querkraftkurve_normalkraft`). Ohne Angabe gilt die des ersten Falls
dieser Richtung – dann liegen dessen Punkte auf der Kurve –, ohne Fall
null; was gilt, sagt `hinweis` unter dem Feld.

Die Einheiten stehen in [[opencivil.web.diagrammdaten#Konstanten|MV]].

### neigungskurven

```python
def neigungskurven(aufbau: Aufbau, loesung: Loesung) -> dict
```

Der Querkraftwiderstand ueber der Neigung der Druckdiagonalen.

Nur wo Buegel liegen – sonst haengt der Widerstand am Moment und das
andere Diagramm gilt.

**Ein Bild je statischer Hoehe und Neigungsbereich.** Beides haengt am
einzelnen Fall: `d` am Vorzeichen des Moments, der Bereich am Vorzeichen
der Normalkraft. Faelle, die darin uebereinstimmen, liegen auf derselben
Kurve und kommen ins selbe Bild; die anderen bekommen ihr eigenes.

Gezeichnet wird ueber den ganzen Achsenbereich, auch ausserhalb der beiden
Grenzen – dort blass. Die Oberflaeche entscheidet das an `gewaehlt`,
gerechnet wird beides hier.

### _bild_dict

```python
def _bild_dict(bild) -> dict
```

Ein Querschnittsbild in Zeichengroessen: mm, Promille, N/mm², kN.

### spannungsanalysen

```python
def spannungsanalysen(aufbau: Aufbau, loesung: Loesung, *, nur: Optional[Collection[str]]=None) -> dict
```

Die Auswertungen am Querschnitt, je Platte und je gezeichnetem Querschnitt
– fertig zum Zeichnen; mit `nur` die dieser Bauteile.

Gerechnet wird in [[opencivil.spannungsanalyse.analysen]]; hier wird
nur in Zeichengroessen abgebildet.

### liniengroessen

```python
def liniengroessen(art) -> Optional[dict]
```

Was die Linie einer Frage zeigt – Kraft, Festgehaltenes, Verformung –,
wie es in ihren Daten steht; `None` fuer die beiden Bilder. Fuer den
Katalog: die Maske nennt damit, wie weit eine Linie laeuft.

### _linie_dict

```python
def _linie_dict(linie) -> dict
```

Eine Linie in Zeichengroessen: die Kraft in kNm bzw. kN, die Verformung
als Kruemmung in 1/m bzw. als Dehnung in Promille – und unter
`groessen` Zeichen und Einheit dazu ([[opencivil.web.diagrammdaten#Konstanten|_LINIENGROESSEN]]).

### _modul_dict

```python
def _modul_dict(modul) -> dict
```

Der aequivalente E-Modul in Zeichengroessen: die laufende Kraft in kNm
bzw. kN, der Modul in N/mm², dazu der Modul, an dem er sich misst
(`bezug`: beim Stahlbeton E_cm, sonst der des Materials) – und sein
Vielfaches davon, wo er angeschrieben wird: je Punkt daneben, an den
Ecken mit ihm (`{"wert", "vielfaches"}`). Gerechnet ist alles im Kern
([[opencivil.spannungsanalyse.modul#Modullinie|Modullinie]]); bis 2026-10-18 teilte
die Oberflaeche selbst durch E_cm.

### _knickpunkte

```python
def _knickpunkte(aufbau, nachweis, loesung) -> list
```

Die Knicknachweise als Punktepaare fuer das M-N-Diagramm.

Zu jedem Fall zwei Punkte auf derselben Hoehe N_Ed: das Moment 1. Ordnung
und das am verformten System. Die Strecke dazwischen ist der Zuwachs aus
Schiefstellung und Verformung – im Diagramm sieht man sofort, ob er den
Punkt ueber die Linie schiebt.

Nur in x-Richtung, denn nur dort gibt es einen Knicknachweis.

### _knicken

```python
def _knicken(aufbau, nachweis)
```

Der Knicknachweis zu diesem M-N-Nachweis – nur in x, nur wenn es ihn gibt.

### _linienzug

```python
def _linienzug(linie) -> Optional[dict]
```

Eine Resistenzlinie zum Zeichnen. `ecken`: ob ihre Punkte Eckpunkte mit
Namen sind – beim Polygon der Handrechnung –, oder Stuetzstellen eines
Randes, die man nicht einzeln markiert.

### linie

```python
def linie(nachweis, loesung: Loesung, aufbau=None) -> dict
```

Die M-N-Interaktionslinien zum Zeichnen – in den Grössen von [[opencivil.web.diagrammdaten#Konstanten|MN]].

Die massgebende Linie, gegen die nachgewiesen wird, und daneben die zum
Vergleich: die Parabel neben der Handrechnung, sonst die Handrechnung.
So sieht man, was die gewaehlte Rechenart gegenueber der anderen kostet
oder bringt.

### analyse

```python
def analyse(aufbau: Aufbau, loesung: Loesung, kennung: str, schnitt: Tuple[str, float]=('M_z', 0.0)) -> dict
```

Die Diagramme einer Querschnittsanalyse – in mm, kN und kNm.

Das Interaktionsdiagramm: die Flaeche aller Bruchzustaende, geschnitten
bei `schnitt` – der festen Groesse (N, M_y oder M_z) und ihrem Wert in
kN bzw. kNm. Welche beiden anderen auf welcher Achse stehen, waehlt die
Oberflaeche; die Punkte tragen alle drei. Es ist das einzige
Interaktionsdiagramm der Analyse: je Lastfall stehen darin seine
Einwirkung und der Widerstand seines Nachweises, ebenfalls mit allen
drei Groessen.

Je Lastfall ausserdem der Bruchzustand im Schnitt (Nulllinie, Druckzone,
die Dehnung jedes Stabs) und der Schubfluss in den Waenden – oder je ein
Satz, warum es das Bild nicht gibt. Was die
Nachweise schon wissen, kommt aus ihren Befunden in `loesung`; neu
gerechnet wird nur die Flaeche, nach der kein Nachweis fragt – an
demselben Querschnitt.

Die Einwirkung steht so da, wie nachgewiesen: mit der Laengszugkraft aus
Querkraft und Torsion, wo sie zugeschaltet ist.

Von den Stellen eines Balkensystems stehen nur die da, die in einem der
beiden Nachweise massgebend sind, wie in deren Herleitung; `weitere`
zaehlt die uebrigen.

Ein Querschnitt ohne Interaktionsdiagramm – aus Holz oder Stahl – hat
weder die Flaeche noch Lastfaelle; `ohne_diagramm` sagt in einem Satz,
warum ([[opencivil.projekt.aufbau.querschnittsanalyse#ohne_diagramm|ohne_diagramm]]).
Beim Stahlbeton ist er leer.

### _als_kn

```python
def _als_kn(punkte) -> List[dict]
```

Punkte `(N, M_y, M_z)` in N und Nm – fuer die Oberflaeche in [[opencivil.web.diagrammdaten#Konstanten|INTERAKTION]].

### _faecherpaar

```python
def _faecherpaar(q, psi: float)
```

Der Faecher bei ψ und der gegenueber – zusammen eine geschlossene Linie.

### _interaktion

```python
def _interaktion(q, einachsig: bool, fest: str, wert: float) -> dict
```

Das Interaktionsdiagramm der Analyse: die Flaeche der Bruchzustaende,
geschnitten bei `fest = wert`, in der Einheit dieser Groesse
([[opencivil.web.diagrammdaten#Konstanten|INTERAKTION]]).

Einachsig gibt es nur die Linie um y: die Nulllinie bleibt waagrecht,
und das M_z, das ein unsymmetrischer Querschnitt dabei weckt, zaehlt
nicht – dieselben Faecher wie im Nachweis.

### zeichnung

```python
def zeichnung(bauteil) -> dict
```

Was im Schnitt zu sehen ist, in mm – die Stäbe der Linien schon
aufgeloest. Je Polygon die Art seines Baustoffs (`material`, ohne eine
Aussparung) und dessen Name, je Stab und Linie Name und Stahl: daraus
das Bild «Querschnitt» seine Farben und seine Legende. Auch die Kerne
eines Gebäudes im Erdbeben zeichnen sich daraus, im Grundriss
([[opencivil.web.erdbebendaten]]).

### _bruch

```python
def _bruch(q, bauteil, punkt) -> dict
```

Der Bruchzustand im Schnitt, in mm und ‰: die Nulllinie und je Polygon
seine gedrückte Fläche, wie sie der Kern sieht (`q.bruchbild`), dazu
die Dehnung jedes Stabs und Spannglieds – beim Glied die des Betons an
seiner Stelle.

### _ohne_schub

```python
def _ohne_schub(analyse, schub: Optional[Schubbefund], fall) -> str
```

Warum ein Lastfall kein Bild des Schubflusses hat, als Satz – leer, wo
er eines hat, und wo der Schnitt weder eine Schubwand noch Querkraft
oder Torsion kennt: dort ist Schub kein Thema, und die Karte fehlt. Bis
2026-11-19 fehlte sie immer ohne ein Wort.

### _schubfluss

```python
def _schubfluss(schub: Schubbefund, fall) -> Optional[dict]
```

Je Schubwand, wie der Nachweis sie sieht – an ihren Knoten geteilt
([[opencivil.querschnitt.schubwaende#einzeln|einzeln]]) –, ihre Achse und
Dicke in mm, ihr Fluss mit Vorzeichen entlang der Achse in kN/m und ihre
ganze Kraft gegen ihren Widerstand in kN, bei der Neigung, die der
Nachweis gewaehlt hat. Ohne Verteilung (keine Wand, keine Last) nichts;
warum, sagt [[opencivil.web.diagrammdaten#_ohne_schub|_ohne_schub]]. `V_p` ist, was geneigte Spannglieder
von `V_z` tragen, in kN – ohne sie `None`.


## Konstanten

- `MN = {'M': Anzeigegroesse('M', KNM), 'N': Anzeigegroesse('N', KN, vorzeich…` – Das M-N-Diagramm: jeder Punkt in Moment und Normalkraft – der Linien, der Fälle und des Knickens.
- `MV = {'M': Anzeigegroesse('M_Ed', KNM, 'M_{Ed}'), 'v': Anzeigegroesse('v_R…` – Querkraft über Moment: das Moment, der Widerstand und die Einwirkung je Meter, die Normalkraft, für die die Kurve gilt.
- `NEIGUNG = {'alpha': Anzeigegroesse('α', GRAD, '\\alpha', 0), 'V': Anzeigegroess…` – Querkraft über Neigung: die Neigung steht schon in ganzen Grad (die Suche geht gradweise), Widerstand und Einwirkung je Meter, die statische Höhe.
- `INTERAKTION = {'N': Anzeigegroesse('N', KN, vorzeichen=T('Zug positiv'), schritt=50…` – Das Interaktionsdiagramm der Querschnittsanalyse: die Flaeche aller Bruchzustaende im Raum, je Groesse, bei der sie geschnitten werden kann ([[opencivil.querschnitt.widerstandsflaeche#Konstanten|GROESSEN]]) – dazu, wie weit das Feld springt, in dem ihr fester Wert steht. Die Seite bekommt sie mit dem Katalog: sie fragt nach dem Schnitt, bevor das erste Bild kommt. Bis 2026-12-11 schrieb sie Achsentitel, Einheit und Schritt selbst.
- `NEIGUNG_VON = 25` – Wie weit die Neigungskurve mindestens reicht, in Grad. Die beiden Grenzen des Benutzers liegen normalerweise darin; gehen sie darueber hinaus, waechst die Achse mit – ein abgeschnittener Ast waere schlimmer als eine breite Achse.
- `NEIGUNG_BIS = 45`
- `_LINIENGROESSEN = {spannungsanalyse.Analyseart.MOMENT_KRUEMMUNG: (Anzeigegroesse('M', K…` – Was eine Linie zeigt, je Art ihrer Linie: die laufende Kraft, die festgehaltene und die Verformung. Massstab und Beschriftung an einer Stelle – bis 2026-10-18 skalierte der Kern hier, und spannungsbild.js schrieb Zeichen und Einheiten ein zweites Mal daneben (LINIEN, MODULE).
- `_MODUL = Anzeigegroesse('E_eq', N_PRO_MM2, 'E_{eq}', 0)` – Der aequivalente Modul, ueber der laufenden Kraft.
- `_RANDDEHNUNG = Anzeigegroesse('ε', PROMILLE, '\\varepsilon', 2)` – Die Randdehnungen beim Bruch.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.core.wert]]
- [[opencivil.nachweis.resistenzlinie]]
- [[opencivil.nachweis.schubwandnachweis]]
- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]
- [[opencivil.querschnitt.geometrie]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.widerstandsflaeche]]
- [[opencivil.spannungsanalyse]]
- [[opencivil.web.anzeige]]

## Gebraucht von

- [[opencivil.web.erdbebendaten]]
- [[opencivil.web.katalogdaten]]
- [[opencivil.web.loesungsdaten]]
- [[opencivil.web.qakatalog]]
- [[opencivil.web.speicher]]
