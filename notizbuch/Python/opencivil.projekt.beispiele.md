---
erzeugt: 849f0eb969ac
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/beispiele.py
> die Prüfprojekte: das Beispiel und «Jeder Nachweis».
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/beispiele.py)

## VERANTWORTUNG

Das Beispiel, mit dem die Oberflaeche startet ([[opencivil.projekt.beispiele#beispiel|beispiel]]), und das
Pruefprojekt, das jeden Nachweis einmal laut fuehrt ([[opencivil.projekt.beispiele#jeder_nachweis|jeder_nachweis]]).
Beide sind ueber die Fassade des Projekts gebaut, wie ein Benutzer es in
Python taete; aus ihnen stammen der Schnappschuss des Berichts und die
Formelsammlung – und die meisten Beispiele der Sandbox
([[opencivil.projekt.beispielsammlung|beispielsammlung]]), dort ohne die gesuchten
Fachwerke ([[opencivil.projekt.beispiele#pruefprojekt|pruefprojekt]]). [[opencivil.projekt.projekt#Projekt|Projekt.beispiel <opencivil.projekt.projekt.Projekt.beispiel>]]
und [[opencivil.projekt.projekt#Projekt|Projekt.jeder_nachweis <opencivil.projekt.projekt.Projekt.jeder_nachweis>]]
fuehren hierher. Bis 2026-11-10 standen sie in der Klasse des Projekts, die
damit fast neunhundert Zeilen hatte.

## Inhalt

### beispiel

```python
def beispiel() -> Projekt
```

Ein lauffähiges Beispiel, damit die Oberfläche nicht leer startet.

Gebaut über dieselben Methoden, die man ohne Oberfläche benutzt. So
steht die Fassade an einer Stelle vorgeführt – und der
Schnappschuss-Test prüft sie mit: baute sie etwas anderes als die
Einträge von Hand, die hier vorher standen, änderte sich der Bericht.

### _hallenbinder

```python
def _hallenbinder(p: Projekt, halle: SchneeWindEintrag) -> None
```

Ein Binder der Halle, alle 5 m einer: Schnee und Wind kommen von ihr,
als Flächenlast mal Einflussbreite, dazu die Nutzlast des Dachs. Jeder
Lastfall sagt, welche Einwirkung er ist, und die Kombinationen bilden
sich selbst. Der First liegt, wo sich die beiden Dachneigungen treffen,
11 m von links.

### _stahlrahmen

```python
def _stahlrahmen(p: Projekt) -> None
```

Ein Träger von 6 m zwischen zwei Stützen, an beiden Enden gelenkig, und
sein Anschluss: ein Fahnenblech, das V und N von beiden Trägerenden
nimmt, je Kombination, die sich selbst bildet.

### jeder_nachweis

```python
def jeder_nachweis() -> Projekt
```

Jeder Nachweis einmal laut – und die Fälle, die das Beispiel nie zeigt:
das [[opencivil.projekt.beispiele#pruefprojekt|pruefprojekt]] mit den Fachwerken der Wandscheiben, wie
«Fachwerk suchen» sie findet.

Zusammen mit [[opencivil.projekt.beispiele#beispiel|beispiel]] führt es jeden Nachweis einmal laut; ein
Test wacht darüber. Aus den beiden stammen der Schnappschuss des
Berichts und die Formelsammlung der Oberfläche – darum steht es hier
und nicht bei den Tests.

### pruefprojekt

```python
def pruefprojekt() -> Projekt
```

«Jeder Nachweis einmal», die Fachwerke der Wandscheiben noch nicht
gesucht. Daraus lädt die Sandbox die meisten ihrer Beispiele: die Suche
dauert mit SIMP Sekunden, und dort soll man ihr zusehen.

Erhöhte Anforderung mit allen Schaltern und begrenzter rissaktiver
Dicke, häufige und quasi-ständige Lastfälle abgeleitet und eigene, Bügel
mit Stabzahl in y, ein Knickfall, die Verformung im Feld und am
Kragarm; eine zweite Platte mit x aussen und b = 500 mm, die im Feld
nicht aufgeht, auch nicht in der Durchbiegung, und deren Stahl unter
Dauerlast fliesst, dazu Querkraft ohne Bügel – einmal über m_Rd,
einmal darunter, mit Einlage; eine dritte ohne x-Bewehrung; eine vierte mit
Querkraft ohne Einlage, einer Einwirkung, die am kürzesten Abstand
gemessen wird, und ⌀40 in y unter der x-Bewehrung – die fliesst bei
x = h/2 nicht. Gebaut über die Fassade, wie ein Benutzer es in Python
täte.

### _decken

```python
def _decken(p: Projekt) -> None
```

Drei Decken. Die des Kolloquiums 4 (Stahlbeton II): eine Platte auf
einer Wand und drei Stützen, Träger in zwei Stufen, fest
30 % in x, und als einziger Lastfall q_d = 18.6 kN/m² auf der ganzen
Platte, das Eigengewicht darin. Und eine, die jede Wahl einmal braucht:
zwei Platten verschiedener Dicke in einem L, automatisch aufgeteilt, mit
einer Zone, einer eingespannten Wand, einem Rand an einer Symmetrieachse
und einer Stütze mit Stützenbereich von Hand – daneben eine schiefe
Platte, deren Streifen ihren Rändern folgen. Sie hat die Lastfälle und
Kombinationen einer frischen Decke und jede Art Last: auf einer ganzen
Platte, gezeichnet, längs einer Linie und an einem Punkt. Die erste
zeigt m_x, m_y, die Lager und M und V des Trägers T4, der auf den drei
anderen liegt; die zweite jedes Bild der Streifenmethode einmal. Die
dritte ist die erste nach der FEM, T4 als Unterzug 300 mm unter der
Platte, mit einem Schnitt quer durch die Felder: sie zeigt jedes Bild
der Platte einmal, auch die Durchbiegung, das längs des Schnitts und M
und V von T4.

### _fachwerkmodell

```python
def _fachwerkmodell(p: Projekt) -> None
```

Eine Wandscheibe 6 × 3 m mit einer Türe, links fest, rechts auf einem
Rollenlager, oben zwei Lasten – eine schräg. Gesucht im Raster von 1 m;
dieselbe Wand noch einmal mit «Zug nur waagrecht und senkrecht», im
Raster von 0.5 m, und ein drittes Mal nach dem Verfahren SIMP, im Netz
von 0.2 m. Ihre Fachwerke sucht erst [[opencivil.projekt.beispiele#jeder_nachweis|jeder_nachweis]].

### _fachwerk_der_wandscheibe

```python
@lru_cache(maxsize=None)
def _fachwerk_der_wandscheibe(art: str) -> GefundenesFachwerk
```

Je Lauf einmal gesucht – mit SIMP drei Sekunden, und das Beispiel entsteht oft.

### _wandscheibe

```python
def _wandscheibe(f: FachwerkmodellEintrag, art: str='gs') -> None
```

Die Wand – `art` sagt, wie sie gesucht wird: `gs` mit der Ground
Structure, `zug` ebenso mit «Zug nur waagrecht und senkrecht», `simp`
nach dem Verfahren SIMP.

### _durchstanzstellen

```python
def _durchstanzstellen(p: Projekt) -> None
```

Jede Lage der gestützten Fläche, jede Form der Stütze, jede
Näherungsstufe und beide Wege zu k_e: eine Innenstütze mit Flächenlast;
eine Rundstütze am Rand, k_e aus der Exzentrizität; eine Eckstütze, die
ohne Durchstanzbewehrung aufgeht, mit den Randstreifen bis zum zweiten
Rand (Figur 25); eine Randstütze in Stufe 3, deren r_s senkrecht zum Rand
auf 2/3 · b_sr steigt; eine lange Ovalstütze in einer Bodenplatte, mit
Momenten von Hand und einer Aussparung neben der Ecke; ein Wandende und
eine Wandecke, an denen Stufe 2 wie Stufe 1 rechnet und für die es noch
keinen Vorschlag gibt. Innen-, Rand- und Ovalstütze brauchen
Durchstanzbewehrung; eine zweite Innenstütze trägt so viel, dass es einen
Stahlpilz braucht.

### _boeden

```python
def _boeden(p: Projekt) -> Dict[str, str]
```

Die Böden von Grundbruch, Setzung und Pfahl, je Name die Kennung. Was
ein Boden nicht nennt, hat er vom Lockergestein; gesättigt wiegt er
1 kN/m³ mehr. Auffüllung und Seeton wählen der Damm und ein Pfahl
gemeinsam. Die Namen kommen in der Sprache der Seite.

### _grundbrueche

```python
def _grundbrueche(p: Projekt, boden: Dict[str, str]) -> None
```

Jede Lage des Grundwassers und beide Arten des Bodens: drainiert mit
Kohäsion, geneigter Sohle, geneigtem Gelände, Auflast und dem
Wasser im Gleitkörper, dazu eine Last, so schräg, dass die Klammer
eines Lastneigungsfaktors unter null fällt; das Wasser über der Sohle
– im Lockergestein – und auf ihrer Höhe, dort ein langer Streifen;
undrainiert flach und tief eingebunden, einmal so schräg belastet,
dass es keinen Widerstand gibt. Seit 2026-12-18 ein Streifen, je
Meter, örtlich abgeschert, mit einem Moment wie im Beispiel 17.14 des
Buches und einem so grossen, dass er kippt; dazu ein Rechteck,
ausmittig in beiden Richtungen, einmal so weit längs, dass L' kürzer
wird als b'.

### _setzungen

```python
def _setzungen(p: Projekt, boden: Dict[str, str]) -> None
```

Das Beispiel der Tabelle 8.4 des Kapitels – ein Bauwerk 15 × 8 m, starr,
auf Kiessand über Ton; der Kiessand setzt sich dort nicht, hier fast
nicht –, das mit 20 mm nicht aufgeht; dazu ein schlaffer Damm mit
Wiederbelastung, eine Berechnung ohne Schicht und, seit 2026-12-18, ein
starrer Streifen.

### _pfaehle

```python
def _pfaehle(p: Projekt, boden: Dict[str, str]) -> None
```

Jede Spielart des Pfahls. Ein Bohrpfahl im Kies, das Grundwasser teilt
eine Schicht, die oberste trägt nicht; sein Fuss schert örtlich ab, in
der Moräne liegt K über K_0, und er wird auch gezogen, quer mit einem
Moment am frei drehbaren Kopf. Ein Bohrpfahl im Ton, undrainiert an
Mantel und Fuss, der auf Druck nicht aufgeht, der Kopf eingespannt –
sein Moment zählt dann nicht. Ein Mikropfahl mit Rohr aus einem
statischen Versuch, ohne Schichten und darum ohne Steifigkeit, mit
Abrostung und η_i über dem Regelwert; einer mit Vollstab aus Erfahrung,
die Mantelreibung aus dem geotechnischen Bericht, der Spitzendruck
eingegeben, quer leicht belastet – und schon das trägt er nicht: ein
gezogener Stab hält quer wenig, und am Terrain drückt er den Kies
stärker, als dieser hält.

### _erddruecke

```python
def _erddruecke(p: Projekt, boden: Dict[str, str]) -> None
```

Was die Wände des Beispiels nie zeigen. Eine Stützmauer, um 10° geneigt,
hinter ihr Gelände, das um 20° ansteigt, mit Auflast, auf Hangschutt
über Moräne: der Keil knickt an der Grenze, wo die Kohäsion den Erddruck
unter null drückte, gilt er ohne sie, und ein Hinweis nennt für so
steiles Gelände den erhöhten aktiven Erddruck. Eine glatte Wand im
Kies, erhöht aktiv, das Gelände fallend, mit Grundwasser. Eine Wand im
Seeton, undrainiert, oben mit dem kleinsten Erddruck von 5 kN/m². Der
Erdwiderstand mit Wasser und Kohäsion, ohne die veränderliche Auflast
in der Bemessung. Und eine Wand ohne Schicht, die sagt, was fehlt.

### _lastgebaeude

```python
def _lastgebaeude(p: Projekt) -> None
```

Was die Halle des Beispiels nie zeigt. Ein grosses Flachdach in den
Bergen, dem Wind ausgesetzt, neben einem höheren Bau: der höhere
Beiwert, das Dreieck und der Überhang am Dachrand. Ein steiles
Pultdach mit Schneefang, geschützt und tief gelegen, wo der kleinste
Wert gilt; das Dreieck reicht über das Dach hinaus. Eine Hütte über
2000 m: dort gilt die Norm nicht, und sie sagt es. Im Wind steht das
Flachdach am See, mit Toren links, das Pultdach in der Stadt, mit einem
Staudruck von Hand; ein Turm dort ist so schlank, dass keine Tabelle gut
passt und c_d nicht ohne Weiteres 1.0 ist.

### _gebaeude

```python
def _gebaeude(p: Projekt) -> None
```

Was das Wohnhaus des Beispiels nie zeigt. Ein Lager mit T_1 von Hand und
ohne Kern – die Kraefte je Geschoss bleiben ohne Verteilung –, in
Zone Z3b auf Baugrund E, Bauwerksklasse III: in x liegt T_1 unter T_B
(31), in y zwischen T_C und T_D (33) und ueber 4 T_C, (39) geht dort
nicht auf. Sein Grundriss ist nicht regelmaessig und das Dach schwerer
als das Erdgeschoss: das Verfahren gilt nicht. Ein schlanker Turm auf
einem Kern aus einer Winkelwand, deren y und z keine Hauptachsen sind,
oben duenner als unten – in y schwingt er langsamer als T_D (34) –,
duktil bemessen mit q = 3.0: dafuer steht der graue Satz zu den Waenden.
Und ein Gebaeude, dessen Dach noch keinen Kern hat: es rechnet nicht.

### _tragwand

```python
def _tragwand(kennung: str, name: str, ecken: list, beton: str) -> QuerschnittsanalyseEintrag
```

Ein Kern fuer das Erdbeben: ein Polygon aus Beton, ohne Bewehrung und ohne Lastfall.

### _wand

```python
def _wand(a: QuerschnittsanalyseEintrag, y1: float, z1: float, y2: float, z2: float, *, beton: str, stahl: str) -> None
```

Eine Wand eines Kerns: ein Rechteck von (y1, z1) bis (y2, z2) in mm, an
beiden langen Seiten Staebe ⌀ 12 alle 150 mm, die Achsen 50 mm vom Rand.

### _erstes

```python
def _erstes(p: Projekt, art: str) -> str
```

Die Kennung des ersten Materials dieser Art im Projekt – kurz, weil oft gebraucht.

### _alles_einmal

```python
def _alles_einmal(p: Projekt, decke: QuerschnittEintrag, analyse: QuerschnittsanalyseEintrag) -> None
```

Jede Vorlage, Kennwerte von Hand, Platte und Analyse als Querschnitt,
beide mit E_eq; jede Form der Stahlprofile um beide Achsen – ohne Stab,
ausser dem HEB –, das Rundrohr ohne Achse, das Doppel-T ohne Stab; ein
Beton und ein Baustahl des Projekts und ein eigenes Material, ein
weicherer Beton; ein Stab mit dem Material gemäss Querschnitt; Gelenke
und ein Knoten, dessen Drehung keine Steifigkeit hat; Federn am Lager,
Bettung, feste Linienlager mit und ohne Stab; jede Lastart, auch
projiziert; Lager, die sich verschieben und drehen – an einer Feder
deren Fusspunkt, am festen Lager die Verschiebung selbst.

### _beweglich

```python
def _beweglich(p: Projekt) -> None
```

Ein Träger auf zwei Rollen: nichts hält ihn waagrecht – eine Meldung statt einer Zahl.

### _analytisch

```python
def _analytisch(p: Projekt) -> None
```

Zwei Balkensysteme analytisch. Ein Rahmen, der vieles einmal braucht –
ein dehnstarrer Riegel, eine doppelt so steife Stütze mit Gelenk, ein
Federlager und eine Drehfeder, eine Gleich-, eine Dreieckslast, eine
Einzellast, ein Moment, ein Lager, das sich senkt, und eine
Kombination –, vereinfacht in EI und q. Dazu ein einfacher Balken mit
q und F, allgemein: dort haengt die Stelle des groessten Moments davon
ab, wie F zu qL steht, und steht nicht da.

### _raumrahmen

```python
def _raumrahmen(p: Projekt, decke: QuerschnittEintrag, analyse: QuerschnittsanalyseEintrag) -> None
```

Ein Rahmen im Raum, der alles einmal braucht: Stützen aus Beton, Stahl
und Holz, je mit anderem Lager – eingespannt, gelenkig mit Drehfeder,
verschieblich und in y gehalten –, Riegel in x und y, einer gedreht und
einer mit Gelenk, ein geneigter Kragarm, ein gebetteter Fundamentbalken;
Querschnitte nach Vorlage, als Profil – dazu ein Rundrohr ohne Stab,
mit I_z wie I_y –, von Hand, aus einer Platte mit E_eq und aus einer
Querschnittsanalyse, deren I_T sie dafür rechnet – beide mit dem
Material gemäss Querschnitt –, ein eigenes Material mit G; Lasten in
jeder Richtung, Torsion, projiziert, an Knoten. Die Analyse nimmt die
massgebenden Stellen ihres Stabs als Lastfälle zurück, mit M_z, V_y und T.


## Konstanten

- `WANDSCHEIBEN = (('Wandscheibe mit Türe', 'gs'), ('Wandscheibe, Zug waagrecht und sen…` – Die drei Wandscheiben des Fachwerkmodells, je mit ihrem Namen und wie sie gesucht wird ([[opencivil.projekt.beispiele#_wandscheibe|_wandscheibe]]).

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.decke.feld]]
- [[opencivil.decke.schnitt]]
- [[opencivil.fachwerkmodell.verfahren]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.beispiele_analysen]]
- [[opencivil.projekt.beispiele_boeschung]]
- [[opencivil.projekt.beispiele_fundament]]
- [[opencivil.projekt.beispiele_mauerwerk]]
- [[opencivil.projekt.beispiele_stuetzmauer]]
- [[opencivil.projekt.beispiele_verbindung]]
- [[opencivil.projekt.beispiele_verbund]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.fachwerkmodell]]
- [[opencivil.projekt.materialfelder]]
- [[opencivil.projekt.platte]]
- [[opencivil.projekt.projekt]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.schnee_wind]]
- [[opencivil.projekt.skript]]
- [[opencivil.projekt.staebe]]
- [[opencivil.querschnitt.geometrie]]
- [[opencivil.querschnitt.gesetzwahl]]
- [[opencivil.stabwerk.umhuellende]]

## Gebraucht von

- [[opencivil.projekt.beispielsammlung]]
- [[opencivil.projekt.projekt]]
