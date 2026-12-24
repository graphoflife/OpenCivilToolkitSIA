---
erzeugt: 595f8607d77e
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/speicher.py
> was vom letzten Lauf noch gilt.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/speicher.py)

## VERANTWORTUNG

Behaelt je Bauteil die Loesung seines Laufs ueber Anfragen hinweg und gibt
sie zurueck, solange die Eingaben dieses Bauteils unveraendert sind. Wer eine
Zahl an Platte 2 aendert, soll nicht Platte 1 mitrechnen.


## WARUM DAS NICHT DAS RECHENWERK MACHT

Innerhalb eines Laufs ist es schon sparsam – es rechnet nur, was die Ziele
brauchen, und jeden Wert einmal. Was ihm fehlt, ist das Gedaechtnis *zwischen*
zwei Laeufen, und das kann es sich nicht selbst geben: es sieht nur einen
fertigen Graphen und weiss nicht, welche Eingabe der Benutzer angefasst hat.
Das weiss nur, wer die Beschreibung entgegennimmt.


## WORAN DIE GUELTIGKEIT HAENGT – UND WARUM SO GROB

Am **Abdruck** eines Bauteils: der JSON-Teil, aus dem es gebaut wird, plus die
Materialien, die es verwendet. Nicht feiner. Es waere verlockend, je Nachweis
zu pruefen und beim Aendern einer Einwirkung den Duktilitaetsnachweis stehen
zu lassen – aber die Nachweise tragen ihre Lastfaelle im Bauch, nicht in
ihren Bezuegen. Ein Knickfall mit geaenderter Normalkraft haette denselben
Bezugsgraphen und dieselben Ausgabekennungen wie vorher; ein feiner Abdruck
saehe keinen Unterschied und gaebe ein falsches Ergebnis heraus, ohne dass
irgendwo etwas auffiele.

Die Regel ist deshalb: **lieber zu viel verwerfen als zu wenig.** Ein Abdruck,
der eine Aenderung uebersieht, liefert falsche Zahlen. Einer, der zu oft
verwirft, kostet Zeit. Von beiden Fehlern ist nur einer hinnehmbar.


## WAS AUFBEWAHRT WIRD

Die ganze [[opencivil.core.rechenwerk#Loesung|Loesung]] des Bauteils: Werte,
Herleitung, Urteile und die Befunde – Interaktionslinien, Fallergebnisse,
das Ergebnis eines Balkensystems. Die Bilder lesen dort, nicht an den
Rechenobjekten; die eines frischen Aufbaus taugen darum so gut wie die von
damals.

Daneben, in einem zweiten Speicher derselben Art, die Zeichendaten seiner
Spannung-Dehnung-Analysen, unter demselben Abdruck ohne die Lastfaelle: sie
lesen nur seinen Eintrag, die Materialien und die Werte, die daraus folgen. Bis 2026-10-18
rechnete jede Rechnung alle Analysen neu, auch die unveraenderter Bauteile –
am Pruefprojekt «jeder Nachweis» zwei Drittel jeder Rechnung.


## DIE BEFUNDE BEIM BAUEN

Eine Querschnittsanalyse, die ihre Lastfaelle aus einem Balkensystem nimmt,
liest dessen Befund schon beim Bauen
([[opencivil.projekt.aufbau.kern#Aufbau.befund_im_aufbau|befund_im_aufbau]]), vor jeder
Loesung – bis 2026-12-03 rechnete ihn darum jede Anfrage vor. Jetzt gibt
ihn ein Speicher derselben Art, unter dem Abdruck des Systems wie seine
Loesung ([[opencivil.web.speicher#Lauf.befund|Lauf.befund]]).


## DER LAUF

Eine Anfrage an ein Projekt geht ueber einen [[opencivil.web.speicher#Lauf|Lauf]]: er baut das
Projekt, bildet seine Beschreibung einmal und nimmt aus den Speichern, was
noch gilt. Bis 2026-12-11 stand das im Dienst ([[opencivil.web.dienst]]),
in fuenf Funktionen, denen jede Anfrage Projekt, Aufbau und Beschreibung
einzeln reichte, und zwei davon bildeten die Beschreibung noch einmal.


## JE PROJEKT

Ein Platz gehoert einem Bauteil eines Projekts, nach dem Namen des Projekts
und der Kennung – in einer Mappe heisst jedes Projekt anders
([[opencivil.projekt.mappe#Mappe|Mappe]]). Nur nach der Kennung verwechselte
der Speicher nie etwas, das verhindert der Abdruck; aber zwei Projekte haben
oft dieselben Kennungen, jedes zaehlt von `q1` an, und jeder Wechsel
zwischen ihnen haette die Plaetze des anderen ueberschrieben und alles neu
gerechnet.

## Inhalt

### abdruck

```python
def abdruck(projekt_dict: Mapping[str, Any], kennung: str, bezuege: Sequence[str]=(), ohne: Collection[str]=()) -> str
```

Der Fingerabdruck eines Bauteils: woran sich entscheidet, ob es noch gilt.

Enthalten ist sein ganzer Eintrag und *alle* Materialien. Nicht nur die
verwendeten: welches Material eine Lage benutzt, steht in derselben
Beschreibung, und ein Vergleich, der erst herausfinden muss, welche
Kennung wohin zeigt, waere genau die Stelle, an der man eines vergisst.
Materialien sind ein paar Zeilen JSON; sie mitzuzaehlen kostet nichts.

Dazu die Eintraege der Bauteile, deren Werte es liest (`bezuege`,
[[opencivil.projekt.aufbau.kern#Bauteil|bezuege]]): ein Balkensystem
rechnet mit der Dicke einer Platte, also gilt es nicht mehr, wenn sie
sich aendert.

`ohne` nennt Felder des Eintrags, die nicht zaehlen – nur fuer eine
Rechnung, die sie nachweislich nicht liest
([[opencivil.spannungsanalyse.analysen#Konstanten|LIEST_NICHT]]).

### abdruck_von

```python
def abdruck_von(projekt: 'Projekt', beschreibung: Mapping[str, Any], kennung: str, ohne: Collection[str]=()) -> str
```

Der [[opencivil.web.speicher#abdruck|abdruck]] des Bauteils `kennung` – mit den Bauteilen, deren
Werte es liest, auch ueber mehrere Stufen
([[opencivil.projekt.projekt#Projekt.bezuege_von|bezuege_von]]).
`beschreibung` ist `projekt.als_dict()`, einmal gebildet. Ein
gebundener Eintrag steht in keiner Liste: er gilt, solange sein
Fundament gilt, aus dem er entsteht.

### Ergebnisspeicher

```python
class Ergebnisspeicher(Generic[Gemerkt])
```

Das Gedaechtnis zwischen zwei Anfragen.

Ein Eintrag je Bauteil, geschluesselt nach Projekt und Kennung und nur
gueltig, solange der Abdruck stimmt. Was darin liegt, sagt, wer ihn anlegt: die
Loesung eines Laufs, der die Baustoffe mitgebracht bekam – sie enthaelt
nur, was das Bauteil selbst gerechnet hat –, oder die Zeichendaten
seiner Analysen. Der Speicher liegt im Modul und damit im Prozess: beim
Server ist das die laufende Sitzung, im Browser der offene Reiter. Eine
Ablage auf der Platte waere ein zweiter Ort fuer dieselbe Wahrheit.

#### Ergebnisspeicher.hole

```python
def hole(self, projekt: str, kennung: str, stempel: str) -> Optional[Gemerkt]
```

#### Ergebnisspeicher.hole_oder_rechne

```python
def hole_oder_rechne(self, projekt: str, kennung: str, stempel: str, rechnen: Callable[[], Gemerkt]) -> Gemerkt
```

Was [[opencivil.web.speicher#Ergebnisspeicher.hole|hole]] gibt – sonst `rechnen()`, und das gemerkt ([[opencivil.web.speicher#Ergebnisspeicher.merken|merken]]).

#### Ergebnisspeicher.merken

```python
def merken(self, projekt: str, kennung: str, stempel: str, teil: Gemerkt) -> None
```

#### Ergebnisspeicher.aufraeumen

```python
def aufraeumen(self, projekt: str, kennungen: Iterable[str]) -> None
```

Stellt den Speicher auf die Bauteile `kennungen` des Projekts ein:
die Eintraege geloeschter wirft er weg – die anderer Projekte
bleiben –, und er macht Platz fuer alle, nie fuer weniger, als er
bei seiner Geburt hatte. Wer ihn je Rechnung fuer alle Bauteile
fuellt, ruft das vorher; sonst verdraengte eines das andere.

#### Ergebnisspeicher.leeren

```python
def leeren(self) -> None
```

#### Ergebnisspeicher.belegt

```python
@property
def belegt(self) -> int
```

### Lauf

```python
class Lauf
```

Eine Anfrage an ein Projekt: sein Aufbau, und was davon vom letzten Mal
noch gilt. Die Beschreibung des Projekts, aus der jeder Abdruck liest,
bildet er einmal und erst, wenn einer fragt – ein Aufbau aendert sie
nicht, das zeigten am 2026-12-11 alle Beispiele.

#### Lauf.ohne_gescheiterte

```python
def ohne_gescheiterte(self, rechnen: Callable[[], Loesung]) -> Loesung
```

`rechnen()` – und wo die Rechnung eines Bauteils abbricht, noch
einmal ohne dieses. Es haelt mit seinem Grund an wie eines, dem etwas
fehlt ([[opencivil.projekt.meldung#abbruch|abbruch]]), und der Rest
rechnet weiter: was schon gerechnet ist, liegt im Speicher. Bis
2026-12-21 fiel das ganze Projekt aus, mit einer Meldung aus dem Code.
Ein gebundener Eintrag haelt sein Fundament an, aus dem er entsteht.

#### Lauf.beschreibung

```python
@property
def beschreibung(self) -> Dict[str, Any]
```

`projekt.als_dict()`, einmal gebildet.

#### Lauf.abdruck

```python
def abdruck(self, kennung: str, ohne: Collection[str]=()) -> str
```

Der Fingerabdruck des Bauteils `kennung` ([[opencivil.web.speicher#abdruck_von|abdruck_von]]).
Einem Bauteil, dem noch etwas fehlt, sagt der Fehler, was
([[opencivil.projekt.aufbau.kern#Aufbau.bauteil|bauteil]]).

#### Lauf.alles

```python
def alles(self) -> Loesung
```

Das ganze Projekt gerechnet – aber nur, was sich geaendert hat.

Zuerst die Baustoffe: sie stehen am Anfang jeder Herleitung, und
jedes Bauteil braucht sie. Dann Bauteil fuer Bauteil, jedes in einem
eigenen Lauf des Rechenwerks, der die schon bekannten Werte
mitbekommt und sie darum weder erneut rechnet noch erneut herleitet.
Ein Bauteil, dessen Abdruck seit dem letzten Mal derselbe ist, wird
gar nicht erst angefasst; sein Beitrag kommt fertig aus
[[opencivil.web.speicher#Konstanten|LOESUNGEN]]. Ohne einen Nachweis wenigstens alle
Materialkennwerte.

Die Reihenfolge ist dieselbe wie ohne Speicher – erst die Baustoffe,
dann die Bauteile in der Reihenfolge der Beschreibung –, und daran
haengt der Aufbau des Protokolls. Ein Zwischenspeicher, der die
Reihenfolge verschoebe, aenderte den Bericht, und das waere keine
Beschleunigung mehr, sondern eine andere Ausgabe.

#### Lauf.analysen

```python
def analysen(self, loesung: Loesung) -> Dict[str, list]
```

Die Zeichendaten der Spannung-Dehnung-Analysen zu `loesung`, je
Bauteil – aus [[opencivil.web.speicher#Konstanten|ANALYSEN]], solange sein Abdruck ohne die
Einwirkungen seiner Nachweise derselbe ist: eine Analyse liest nur den
Eintrag ihres Bauteils, die Materialien und die Werte, die daraus
folgen, und keinen Lastfall
([[opencivil.spannungsanalyse.analysen#Konstanten|LIEST_NICHT]]). Gerechnet
werden nur die uebrigen, in einem Lauf. Bis 2026-10-18 rechnete jede
Rechnung alle Analysen neu, auch die unveraenderter Bauteile – am
Pruefprojekt «jeder Nachweis» zwei Drittel jeder Rechnung.

#### Lauf.loesung_von

```python
def loesung_von(self, kennung: str) -> Loesung
```

Das eine Bauteil gerechnet: aus einem Speicher, wenn er es zu genau
dieser Beschreibung noch hat – nach einer Rechnung oder einer
Anfrage hier –, sonst dieses eine, ohne Herleitung: wer hier fragt,
will Werte und Bilder, und die Zeichnung fragt nach jeder Eingabe.
In [[opencivil.web.speicher#Konstanten|LOESUNGEN]] kommt es nicht: daraus setzt die Rechnung das
Protokoll zusammen, und dem fehlte dann die Herleitung.

#### Lauf.diagramme

```python
def diagramme(self, kennung: str, schnitt: Tuple[str, float]) -> Dict[str, Any]
```

Die Diagramme der Querschnittsanalyse `kennung`, geschnitten, wo
`schnitt` sagt: welche Groesse fest ist und ihr Wert
([[opencivil.web.diagrammdaten#analyse|analyse]]) – aus
[[opencivil.web.speicher#Konstanten|DIAGRAMME]], solange Abdruck und Schnitt dieselben sind.

#### Lauf.befund

```python
def befund(self, kennung: str, rechnen: Callable[[], Any]) -> Any
```

Der Befund, den der Aufbau schon beim Bauen liest
([[opencivil.projekt.aufbau.kern#Aufbau|vorrat]]): aus
[[opencivil.web.speicher#Konstanten|BEFUNDE]], solange der Abdruck des Bauteils derselbe ist, sonst
gerechnet und dort gemerkt. Beim ersten stellt er den Speicher auf
das Projekt ein ([[opencivil.web.speicher#Ergebnisspeicher.aufraeumen|Ergebnisspeicher.aufraeumen]]); die meisten
Projekte fragen nach keinem. Gefragt wird, bevor der Aufbau fertig
ist – darum ohne [[opencivil.web.speicher#Lauf.abdruck|abdruck]], der ihn liest. Bis 2026-12-11 tat
das eine eigene Klasse, mit einer eigenen Beschreibung des Projekts.


## Konstanten

- `Gemerkt = TypeVar('Gemerkt')` – Was ein Speicher je Bauteil aufbewahrt – eine Loesung oder Zeichendaten.
- `PLAETZE = 128` – Wie viele Bauteile ein Speicher wenigstens aufbewahrt – und hoechstens, bis [[opencivil.web.speicher#Ergebnisspeicher.aufraeumen|Ergebnisspeicher.aufraeumen]] ihn auf die Bauteile eines Projekts einstellt: dann haben alle Platz. Bis 2026-12-03 blieb es bei dieser Zahl, und ein Projekt mit mehr Bauteilen verdraengte bei jeder Rechnung eines das naechste und traf nie: «Jeder Nachweis einmal», 63 Bauteile mit Nachweisen, rechnete warm 12.6 s statt 0.4 s (Benutzer: «So viele wie Bauteile»). Eine Grenze bleibt, gegen ein Gedaechtnis, das nie kleiner wird: was ein verlassenes Projekt zuruecklaesst. Zwei Projekte in der Groesse des Beispiels haben nebeneinander Platz, sonst rechnete jeder Wechsel alles neu: mit der Schwergewichtsmauer waren es 38, und die 32 Plaetze von vorher reichten nicht mehr (2026-12-22), mit dem Versatz 66 und die 64 nicht (2026-12-24). Je Beispiel sind es rund 15 MB.
- `LOESUNGEN = Ergebnisspeicher()` – Die Loesung je Bauteil, mit Herleitung: daraus setzt die Rechnung des ganzen Projekts ihr Protokoll zusammen ([[opencivil.web.speicher#Lauf.alles|Lauf.alles]]).
- `ANALYSEN = Ergebnisspeicher()` – Die Zeichendaten der Spannung-Dehnung-Analysen eines Bauteils, unter seinem Abdruck ohne die Lastfaelle ([[opencivil.web.speicher#Lauf.analysen|Lauf.analysen]]).
- `OHNE_HERLEITUNG = Ergebnisspeicher(plaetze=4)` – Die Loesung eines Bauteils ohne Herleitung ([[opencivil.web.speicher#Lauf.loesung_von|Lauf.loesung_von]]): Zeichnung und Bilder fragen nach einer Aenderung nacheinander nach demselben Bauteil, oft bevor das ganze Projekt gerechnet ist. Wenige Plaetze – gefragt wird nach dem, das gerade offen ist.
- `DIAGRAMME = Ergebnisspeicher()` – Die Diagramme einer Querschnittsanalyse, unter ihrem Abdruck und dem Schnitt ([[opencivil.web.speicher#Lauf.diagramme|Lauf.diagramme]]). Die Oberflaeche fragt nach jeder Aenderung am Projekt neu, gleich wo; ob sich fuer diese Analyse etwas geaendert hat, entscheidet erst der Abdruck.
- `BEFUNDE = Ergebnisspeicher()` – Der Befund eines Balkensystems, den eine Querschnittsanalyse schon beim Bauen liest, unter dem Abdruck des Systems ([[opencivil.web.speicher#Lauf.befund|Lauf.befund]]).

## Braucht

- [[opencivil.core.berechnung]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.projekt]]
- [[opencivil.projekt.meldung]]
- [[opencivil.spannungsanalyse.analysen]]
- [[opencivil.web.diagrammdaten]]

## Gebraucht von

- [[opencivil.web.dienst]]
