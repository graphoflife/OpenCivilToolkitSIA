---
erzeugt: 0ac78a511d27
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/beispiele_verbindung.py
> die Verbindungen des Prüfprojekts.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/beispiele_verbindung.py)

## VERANTWORTUNG

Die Verbindungen, die «Jeder Nachweis»
([[opencivil.projekt.beispiele#jeder_nachweis|opencivil.projekt.beispiele.jeder_nachweis]]) einmal laut führt, und
aus denen die Sandbox ihre Beispiele lädt – in einer eigenen Datei wie die
Stützmauern ([[opencivil.projekt.beispiele_stuetzmauer]]).

## Inhalt

### verbindungen

```python
def verbindungen(p: Projekt) -> None
```

Was die Verbindung des Beispiels nie zeigt.

Ein Nebenträger am Steg eines Hauptträgers, zwei Lochreihen
nebeneinander, eigene Abstände, das Gelenk an der Naht. Ein Träger mit
Zug, das Blech über der Mitte. Ein Träger am Steg einer Stütze unter
Druck: das Knicken des Blechs ist nicht geprüft, und mit dem Gelenk in den
Schrauben auch die Biegung im Steg der Stütze nicht. Ein
Anschluss mit zu wenigen und zu dünnen Schrauben. Und einer, dessen
Schrauben zu nah am Rand stehen. Danach die Stirnplatten
([[opencivil.projekt.beispiele_verbindung#_stirnplatten|_stirnplatten]]), ausgeklinkte Träger
([[opencivil.projekt.beispiele_verbindung#_ausgeklinkte|_ausgeklinkte]]), Winkelanschlüsse ([[opencivil.projekt.beispiele_verbindung#_winkelanschluesse|_winkelanschluesse]]), die
Stäbe an Knotenblechen ([[opencivil.projekt.beispiele_verbindung#_knotenbleche|_knotenbleche]]), die Schlitzbleche
([[opencivil.projekt.beispiele_verbindung#_schlitzbleche|_schlitzbleche]]), die Bleche aussen ([[opencivil.projekt.beispiele_verbindung#_aussenbleche|_aussenbleche]]), die
Laschenstösse ([[opencivil.projekt.beispiele_verbindung#_laschenstoesse|_laschenstoesse]]), die gekreuzten Hölzer
([[opencivil.projekt.beispiele_verbindung#_gekreuzte|_gekreuzte]]), die Druckstösse ([[opencivil.projekt.beispiele_verbindung#_druckstoesse|_druckstoesse]]), die Versätze
([[opencivil.projekt.beispiele_verbindung#_versaetze|_versaetze]]), die schrägen Schrauben ([[opencivil.projekt.beispiele_verbindung#_vollgewinde|_vollgewinde]]), die
genagelten Lochbleche ([[opencivil.projekt.beispiele_verbindung#_lochbleche|_lochbleche]]), die Stützenfüsse
([[opencivil.projekt.beispiele_verbindung#_stuetzenfuesse|_stuetzenfuesse]]), die eingespannten ([[opencivil.projekt.beispiele_verbindung#_einspannungen|_einspannungen]]), die
Träger auf Beton ([[opencivil.projekt.beispiele_verbindung#_stahlauflager|_stahlauflager]]), die Konsolen ([[opencivil.projekt.beispiele_verbindung#_konsolen|_konsolen]]), die
ausgeklinkten Auflager ([[opencivil.projekt.beispiele_verbindung#_betonauflager|_betonauflager]]), die Ankerplatten ([[opencivil.projekt.beispiele_verbindung#_ankerplatten|_ankerplatten]]), die
Köcher ([[opencivil.projekt.beispiele_verbindung#_koecher|_koecher]]), die Stahlknoten ([[opencivil.projekt.beispiele_verbindung#_stahlknoten|_stahlknoten]]), die geschlitzten Rohre
([[opencivil.projekt.beispiele_verbindung#_rohre|_rohre]]), der Fuss unter einem Stahlknoten ([[opencivil.projekt.beispiele_verbindung#_fuss_mit_streben|_fuss_mit_streben]]) und die
freien Knoten ([[opencivil.projekt.beispiele_verbindung#_freie_knoten|_freie_knoten]]).

### _stirnplatten

```python
def _stirnplatten(p: Projekt) -> None
```

Ein Nebenträger am Steg eines Hauptträgers, die Platte über der Mitte und
dick, mit Druck, der den Steg quer biegt: das bleibt offen. Einer mit
Druck und mit Zug am Flansch: nur der Zug bleibt offen. Einer mit zu
dünner Platte und zu wenigen Schrauben. Und einer, dessen Schrauben so
nah am Steg stehen, dass die Muttern keinen Platz haben.

### _ausgeklinkte

```python
def _ausgeklinkte(p: Projekt) -> None
```

Nebenträger, oben bündig mit dem Hauptträger: oben ausgeklinkt an einem
Fahnenblech, beidseits an einer Stirnplatte, weil beide Träger gleich
hoch sind. Und einer, dessen Ausklinkung nicht bis vor die Flansche des
Hauptträgers reicht.

### _winkelanschluesse

```python
def _winkelanschluesse(p: Projekt) -> None
```

Ein ausgeklinkter Nebenträger an zwei Winkeln, dazu mit Zug; einer an
einem einzelnen Winkel, zu schwach; und Winkel, deren Muttern auf der
Ausrundung sässen.

### _knotenbleche

```python
def _knotenbleche(p: Projekt) -> None
```

Zwei Winkel beidseits des Blechs, die Naht neben der Systemlinie. Ein
ungleichschenkliger mit dem kürzeren Schenkel am Blech unter Druck, die
Kraft auf den Schrauben: das Knicken des Blechs bleibt offen. Ein
Flachstahl mit dicken Blechen zwischen dünnen Schrauben. Ein Winkel mit
zu wenigen Schrauben, und einer, der an die Naht stösst.

### _rahmenknoten

```python
def _rahmenknoten(p: Projekt) -> None
```

Eine Rahmenecke, die Stütze 20 mm über dem Träger zu Ende, mit Rippen und
einem Stegblech, die Flansche durchgeschweisst. Ein hoher Träger, unter dem der Steg der
Stütze ausweicht, einmal mit so viel Normalkraft, dass für das Moment nichts
bleibt. Einer mit zwei Stegblechen und dünnen Rippen, mit Zug unten. Und
einer, dessen Rippen zu breit sind.

### _schlitzbleche

```python
def _schlitzbleche(p: Projekt) -> None
```

Ein Balken, dessen Stabdübel über fast die ganze Höhe reichen: kein
Querzug. Einer, wo sie nur unten sitzen – der Querzug bleibt offen –,
und derselbe mit einer Verstärkung. Drei Bleche mit eigener Teilung in
feuchtem Holz, mit N, V und M, einmal stossartig. Zwei Bleche, zwischen
denen das Holz so dünn ist, dass die Norm keine Formel gibt. Ein Zugstab
mit zu wenigen Stabdübeln, und einer, wo sie zu nah am Hirnholz stehen.

### _aussenbleche

```python
def _aussenbleche(p: Projekt) -> None
```

Ein Balken zwischen zwei Blechen, drei Bolzen übereinander: kein Querzug.
Einer in feuchtem Holz, die Bolzen nur oben, mit einer Verstärkung. Und
ein Stab, der für seine Bolzen zu schmal ist: das Holz reisst vorher aus.

### _laschenstoesse

```python
def _laschenstoesse(p: Projekt, fichte: str) -> None
```

Ein gestossener Balken mit drei Bolzen übereinander, die Laschen aus einem
anderen Holz. Ein hoher Stoss, dessen Bolzen nur unten sitzen, mit
Verstärkung. Und zu dünne Laschen: die Bolzen ziehen sie krumm.

### _gekreuzte

```python
def _gekreuzte(p: Projekt, fichte: str) -> None
```

Eine Strebe unter Druck, neben einem Träger, unter 45°. Eine Zange mit
einem einzelnen Bolzen als Gelenk, verstärkt. Und ein Stab, der an einem
hohen Riegel zieht: ohne Verstärkung bleibt der Querzug offen.

### _druckstoesse

```python
def _druckstoesse(p: Projekt, fichte: str) -> None
```

Eine Stütze am Ende ihrer Schwelle, überlastet, und mit Zug, der offen
bleibt. Dieselbe mit dem Anhang C, wo sich das Holz eindrücken darf. Ein
Träger auf einer schmalen Stütze, oben ausgeklinkt. Einer mit Verstärkung
nach dem Anhang C, stossartig. Und eine Ausklinkung, die zu tief ist.

### _versaetze

```python
def _versaetze(p: Projekt, fichte: str) -> None
```

Ein doppelter Versatz im Freien, der auch Anprall und Zug bekommt: der Zug
bleibt offen. Einer mit zu kurzem Vorholz. Und einer, der tiefer
eingeschnitten ist als erlaubt.

### _vollgewinde

```python
def _vollgewinde(p: Projekt, fichte: str) -> None
```

Gekreuzte Schrauben nur nach der Norm, auch mit Zug: Reissen und Knicken
bleiben offen. Schrauben, die alle ziehen, unter einer Last, die auch
abhebt. Kurze in einem hohen Träger, der verstärkt ist und reisst, wo er es
nicht ist. Und zu flache, die zu nah am Hirnholz halten.

### _lochbleche

```python
def _lochbleche(p: Projekt, eiche: str) -> None
```

Ein Balken zwischen Lochblechen, deren Nägel fast bis zum Rand reichen.
Derselbe in Eiche: ohne Vorbohrung geht es nicht, vorgebohrt schon. Und
kurze Nägel in einem dünnen Blech unter Zug, schräg belastet.

### _nagelstoesse

```python
def _nagelstoesse(p: Projekt, fichte: str, eiche: str) -> None
```

Ein gestossener Balken, dessen Nägel fast über die ganze Höhe reichen. Ein
Zugstab aus Eiche, vorgebohrt, mit Rillennägeln in feuchtem Holz. Laschen,
die dünner sind als 9 Durchmesser: die Nägel tragen weniger. Und eine
unter der Mindestdicke: so geht es nicht.

### _balkenschuhe

```python
def _balkenschuhe(p: Projekt, fichte: str) -> None
```

Ein Schuh unter einer Last, die einmal abhebt und einmal auch zieht. Ein
niedriger, dessen Nägel tief sitzen: der Hauptträger reisst auf, bis er
verstärkt ist. Einer ohne Datenblatt. Und ein Nebenträger, der unter den
Hauptträger reicht.

### _winkelverbinder

```python
def _winkelverbinder(p: Projekt, fichte: str, eiche: str) -> None
```

Zwei Winkel, die Abheben und Schub zugleich halten. Einer allein, ohne
Verstärkung. Zwei, die längs nichts halten. Und Nägel, die unten aus dem
Holz schauen.

### _stuetzenfuesse

```python
def _stuetzenfuesse(p: Projekt) -> None
```

Eine Knagge längs des Stegs, und mit dem kleinsten Druck bräuchte es
Anker. Eine Stütze, die über Kontakt trägt, die Knagge längs der
Flansche, auf einem schmalen Sockel, die Fuge zu dick. Eine zu dünne
Platte ohne genug Reibung. Zug im Fuss, der offen bleibt. Und eine
Platte, die für ihr Profil zu klein ist.

### _einspannungen

```python
def _einspannungen(p: Projekt) -> None
```

Eine Einspannung mit Knagge und Ankern nach Datenblatt, in jedem Zustand:
beide Flansche drücken, einer drückt, die ganze Platte hebt ab. Eine mit
Ankerschrauben, deren Halt im Beton offen bleibt. Eine mit zu dünner Platte
und zu kurzen Stäben, die weit neben der Bewehrung liegen. Und eine, deren
Anker am Flansch keinen Platz haben.

### _holz_auf_beton

```python
def _holz_auf_beton(p: Projekt, fichte: str) -> None
```

Eine Holzstütze durch Reibung, die ein Wind abhebt: der Zug bleibt offen.
Eine schwere auf dünner Platte und schwachem Mörtel: zu schwach. Eine, deren
Platte zu klein ist. Eine Schwelle durch Reibung; und eine mit Ankern, die
auch Zug halten.

### _stahlauflager

```python
def _stahlauflager(p: Projekt) -> None
```

Ein HEB 300, den der Wind anhebt und längs schiebt. Ein hoher Träger auf
einer kleinen Platte am Rand: weder Mörtel noch Steg genügen, und die Fuge
ist zu dick. Und eine Platte, die hinten über die Wand vorsteht.

### _fugen

```python
def _fugen(p: Projekt) -> None
```

Eine raue Betonierfuge mit Stäben, unter Druck und unter Zug. Eine ohne
Stäbe: der Druck hilft, Zug öffnet sie. Eine Wand, deren Fuge in jedem
Zustand ist: ganz gedrückt, zum Teil, offen. Eine mit den Stäben in der
Mitte und zu kurzen Längen. Und eine, in der sie keinen Platz haben.

### _traegerstoesse

```python
def _traegerstoesse(p: Projekt) -> None
```

Ein HEB 300 mit Laschen aussen und innen: unter dem vollen Moment reissen die am Steg,
unter reiner Normalkraft hält er. Ein IPE 500, dessen Flansche das ganze Moment
tragen und an den Löchern reissen. Und einer, dessen Laschen nicht zwischen
die Ausrundungen passen.

### _stuetzenstoesse

```python
def _stuetzenstoesse(p: Projekt) -> None
```

Eine Stütze, deren Druck ganz durch die Laschen soll, und eine, die in der Fuge zu viel Druck hat.

### _konsolen

```python
def _konsolen(p: Projekt) -> None
```

Eine hohe Konsole mit geraden Stäben, die der Wind anhebt und an der er allein
zieht. Eine, an der alles zu schwach ist und die Last weit vorn steht. Eine so
niedrige, dass die Strebe kein Gleichgewicht findet. Und eine, deren Last vor ihr steht.

### _betonauflager

```python
def _betonauflager(p: Projekt) -> None
```

Ein hoher Träger, den der Wind auch anhebt; seine geraden Stäbe reichen unten nicht. Einer, an dem alles
zu schwach ist. Eine Nase, die für ihre Strebe zu lang ist. Und eine, deren Zugband schon in den Bügeln endet.

### _ankerplatten

```python
def _ankerplatten(p: Projekt) -> None
```

Eine grosse mit drei Bolzen nebeneinander, unter allem, was vorkommt. Eine in einer schmalen
Stütze, wo die Kanten zu nahe sind. Eine mit Köpfen dicht am Rand. Eine, unter der der
Druck keinen Platz hat. Und eine, deren Bolzen durch die Wand reichen.

### _koecher

```python
def _koecher(p: Projekt) -> None
```

Einer mit rauer Schalung, unter allem, was vorkommt, auch einer Stütze, die nach oben
zieht. Einer, in dem die Stütze zu wenig tief steckt und die Wände zu schwach sind. Und
einer, in dessen Wänden die Stäbe keinen Platz haben.

### _stahlknoten

```python
def _stahlknoten(p: Projekt) -> None
```

Eine Stütze, die weitergeht: links und rechts derselbe biegesteife Träger, vorn und
hinten derselbe an einer Stirnplatte, mit denselben Schrauben, und darunter vorn eine
Strebe. Eine, die am Knoten endet, mit einem Träger und einer Strebe. Eine zu dünne. Einer, in dem
sich zwei überdecken, und einer, dem ein Anschluss fehlt.

### _rohre

```python
def _rohre(p: Projekt) -> None
```

Ein Rundrohr mit langen Nähten: am Schlitz trägt es voll; mit kürzeren nicht mehr. Ein Rechteckrohr
mit der kürzeren Seite am Blech. Eines unter Druck: auf 140 mm freiem Blech kann es knicken. Eines mit zu
kurzen Nähten, das auch am Schlitz keinen Nachweis hat. Eines, das der Naht des Blechs zu nah kommt.

### _fuss_mit_streben

```python
def _fuss_mit_streben(p: Projekt) -> None
```

Ein Fuss unter zwei Streben, dazu eine Kombination von Hand. Zieht und drückt derselbe Wind, hebt er in
der anderen Kombination ab. Ein gelenkiger Fuss, dem ein Moment bleibt. Einer mit einer anderen Stütze als
der Knoten, einer, in dessen Platte das Blech der Strebe reicht, und einer, dessen Knoten nicht rechnet.

### _freie_knoten

```python
def _freie_knoten(p: Projekt) -> None
```

Der Knoten, mit dem man anfängt: ein schräger Träger an seinem Blech, unter Druck offen, weil eine einzelne
Reihe Schrauben kein Moment um sich trägt. Eine Fahne an einem Rechteckrohr und eine am Steg, mit Kräften
in allen Richtungen und mit dem Gelenk an der Naht. Eine Lasche, längs aufgeschweisst, und ein Blech auf dem
Flansch, mit acht Schrauben. Ein Blech, das gegen den Steg eines Trägers drückt. Eine Fahne, durch die
die Kraft von Rand zu Rand geht, die Schrauben neben der Mitte.
Ein rundum geschweisster Träger. Zwei Wege: offen. Einer, dem eine Fuge fehlt, und einer mit Schrauben zu
nah am Rand.


## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.projekt.projekt]]
- [[opencivil.projekt.verbindung]]
- [[opencivil.projekt.verbindung_frei]]

## Gebraucht von

- [[opencivil.projekt.beispiele]]
