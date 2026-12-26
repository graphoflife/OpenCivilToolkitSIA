---
erzeugt: 76b6711e2f7c
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/datenfassung.py
> in welcher Form eine Datei gespeichert ist, und wie eine aeltere in die heutige kommt.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/datenfassung.py)

## VERANTWORTUNG

Eine gespeicherte Mappe traegt die Nummer ihrer Form, ihre Datenfassung:
`{"datenfassung": 1, "projekte": [...]}`. Aendert sich, wie gespeichert
wird – ein Feld kommt dazu oder heisst anders, eine Zahl wird eine Wahl
–, steigt die Nummer, und ein Uebergang bringt eine Datei der vorigen Form
in die neue ([[opencivil.projekt.datenfassung#Konstanten|UEBERGAENGE]]). [[opencivil.projekt.datenfassung#hochbringen|hochbringen]] nimmt eine Datei so
Schritt fuer Schritt bis heute. Jeder Schritt sagt in Saetzen, was er
angepasst hat, und deutet keine Zahl um. Eine Datei aus einer neueren
Fassung des Werkzeugs geht nicht auf ([[opencivil.projekt.datenfassung#datenfassung_von|datenfassung_von]]).

Seit 2026-12-04: das Werkzeug ist kein Prototyp mehr, bei dem alte
Speicherstaende nicht weiter gehen muessen (Benutzer, 2026-12-04; die Regel
galt seit 2026-10-11). Was davor gespeichert ist, traegt keine Nummer –
Datenfassung 0 –, und seit der Datenfassung 2 geht es nicht mehr auf
(Benutzer, 2026-12-17; [[opencivil.projekt.datenfassung#ohne_nummer|ohne_nummer]]).


## EINE NEUE FORM, SCHRITT FUER SCHRITT

1. `tests/test_datenfassungen.py` vergleicht die Form von heute
   ([[opencivil.projekt.feldkatalog#dateiform|dateiform]]) mit der eingefrorenen
   ihrer Datenfassung und haelt an, wo sie abweicht.
2. Noch mit dem Code von vorher: `werkzeug/werteabdruck.py --schreiben`.
3. Ein Uebergang kommt ans Ende von [[opencivil.projekt.datenfassung#Konstanten|UEBERGAENGE]]; ihre Zahl ist die
   Nummer ([[opencivil.projekt.datenfassung#Konstanten|DATENFASSUNG]]). Er arbeitet auf der rohen Datei und nimmt
   nichts vom Modell von heute – sonst schriebe er spaeter eine neuere
   Form unter seiner Nummer.
4. `werkzeug/werteabdruck.py --vergleichen`: die Zahlen der Dateien im
   Archiv bleiben.
5. `python3 -m tests.test_datenfassungen --uebernehmen` friert die neue
   Form ein, legt die Beispiele in ihr ins Archiv und haelt fest, wie die
   alten Dateien des Archivs nun aufgehen.

Auch eine andere Bedeutung bei gleicher Form zaehlt, etwa eine Zahl in
einer anderen Einheit: die Form kennt nur die Einheit, die ein Feld nennt.


## NUR DER LETZTE UEBERGANG DARF MIT DEM CODE VON HEUTE LESEN

Ein Uebergang, der mit dem Modell von heute liest, schreibt, was es
schreibt: mit einer neueren Datenfassung deren Form unter seiner Nummer.
Ein Test haelt darum an, sobald einer so liest
([[opencivil.projekt.datenfassung#Uebergang|Uebergang.mit_heutigem_code]]) und nicht der letzte ist. So las bis
2026-12-17 der Uebergang 0 → 1, der Leser, wie er bis 2026-12-04 alte
Dateien oeffnete (`frueher.py`). Vor der Datenfassung 2 entschied der
Benutzer, dass Dateien ohne Nummer nicht mehr aufgehen, statt ihn fuer die
Form von damals neu zu schreiben (Benutzer, 2026-12-17).

## Inhalt

### Uebergang

```python
@dataclass(frozen=True)
class Uebergang
```

Der Schritt von einer Datenfassung zur naechsten.

- `schritt: Callable[[Any], Tuple[Any, List[str]]]` – Nimmt eine Datei der vorigen Datenfassung, roh, und gibt sie in der neuen Form zurueck, mit Saetzen fuer den Benutzer, was er angepasst hat. Die Nummer setzt [[opencivil.projekt.datenfassung#hochbringen|hochbringen]].
- `verbleib: Verbleib = ()` – Wohin ein Wert der alten Datei geht, wo nicht an dieselbe Stelle: je ein Muster fuer seinen Pfad (`projekte[0].querschnitte[1].h`) und was an dessen Stelle tritt – `None`, wo der Schritt ihn umrechnet oder weglaesst; seine Saetze sagen es dann. Darueber wacht `tests/test_datenfassungen.py`: jeder andere Wert steht danach noch da, und eine Zaehlung der Kennungen (`vergeben`) steigt hoechstens – eine Kennung wird nie wieder vergeben.
- `mit_heutigem_code: bool = False` – Ob er mit dem Modell von heute liest – dann darf er nur der letzte sein (Dateikopf).

#### Uebergang.wohin

```python
def wohin(self, pfad: str) -> Optional[str]
```

Wo der Wert an `pfad` nach dem Schritt steht – `None`, wo er nicht bleibt.

### ohne_nummer

```python
def ohne_nummer(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang 0 → 1: eine Datei ohne Datenfassung geht nicht auf, und
die Meldung sagt, wie doch (Benutzer, 2026-12-17). Ohne Nummer ist sie
vor dem 2026-12-04 gespeichert – auch ein einzelnes Projekt, wie bis
2026-11-20 – oder keine Datei des Werkzeugs. Was kein JSON-Objekt ist,
laesst er durch: das sagt dann das Lesen.

### lager_die_sich_bewegen

```python
def lager_die_sich_bewegen(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang 1 → 2 (2026-12-17): eine Last an einem Knoten eines
Balkensystems kann auch ein Lager sein, das sich verschiebt oder dreht
([[opencivil.projekt.balkensystem#Knotenlastart|Knotenlastart]]). Was es gab,
bleibt, wie es ist.

### balkensysteme_analytisch

```python
def balkensysteme_analytisch(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang 2 → 3 (2026-12-17): ein Projekt hat eine neue Liste, die
Balkensysteme analytisch
([[opencivil.projekt.balkensystem_analytisch#BalkensystemAnalytischEintrag|BalkensystemAnalytischEintrag]]).
Einer alten Datei fehlt sie, und sie ist dann leer; was es gab, bleibt,
wie es ist.

### streifen_und_momente

```python
def streifen_und_momente(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang 4 → 5 (2026-12-18): Grundbruch und Setzung kennen den
Streifen (`form`), der Grundbruch das oertliche Abscheren
(`abscheren`) und je Kombination die Momente `M_b` und `M_L`, aus
denen er b' und L' und das Kippen rechnet. Eine alte Datei bekommt, was
rechnet wie bisher – das Rechteck, das allgemeine Abscheren und Momente
0 –, ausdruecklich, damit eine spaetere Vorgabe nichts daran aendert.
Fuer alle Grundbrueche der Datei ein Satz: b und L gelten, wie sie
dastehen, auch wo dort b' und L' von Hand stehen, wie es die Hilfe bis
dahin riet.

### _grundbruch_mit_momenten

```python
def _grundbruch_mit_momenten(eintrag: Mapping[str, Any], namen: List[str]) -> Dict[str, Any]
```

Ein Grundbruch als Rechteck, allgemein abgeschert, jede Kombination ohne Moment.

### erddruecke

```python
def erddruecke(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zur App Erddruck (2026-12-18): ein Projekt hat eine neue
Liste, die Waende mit ihrem Erddruck
([[opencivil.projekt.erddruck#ErddruckEintrag|ErddruckEintrag]]). Einer alten
Datei fehlt sie, und sie ist dann leer; was es gab, bleibt, wie es ist.

### fundamente

```python
def fundamente(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den Fundamenten (2026-12-18): ein Projekt hat zwei neue
Listen, die Einzel- und die Streifenfundamente
([[opencivil.projekt.fundament]]). Einer alten Datei fehlen sie, und
sie sind dann leer; was es gab, bleibt, wie es ist. Die Eintraege, die
ein Fundament bindet, stehen in keiner Datei: sie entstehen beim Rechnen.

### fundamente_gewaehlt

```python
def fundamente_gewaehlt(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang 7 → 8 (2026-12-21): am Fundament ist gewaehlt, was ein
Nachweis war (Benutzer, 2026-12-21). Wie die Staebe enden, waehlt die
Rechnung; Untergrund und Expositionsklasse fragten nach der Ueberdeckung,
die nun eine Eingabe ist; durch die Bodenplatte geht die Pressung unter
der Sohle statt der ueber eine Einzugsflaeche oder -breite. Diese
Felder fallen weg. Dazu eine Bedeutung: in einer Bodenplatte liegt im
Gebaeude kein Boden ueber dem Fundament – am Streifen mit der Platte
auf einer Seite zaehlt die Auflast nur noch ausserhalb der Wand, sonst
nicht mehr. Je Gruppe ein Satz mit den Namen.

### _fundament_gewaehlt

```python
def _fundament_gewaehlt(liste: str, eintrag: Mapping[str, Any], weg: List[str], platte: List[str], ohne_auflast: List[str], aussen: List[str]) -> Dict[str, Any]
```

Ein Fundament der Liste `liste` ohne die Felder, die wegfallen – und in welche Saetze es gehoert.

### schnee_und_wind

```python
def schnee_und_wind(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zur App Schnee und Wind (2026-12-22): ein Projekt hat eine
neue Liste, die Gebaeude mit ihren Lasten
([[opencivil.projekt.schnee_wind#SchneeWindEintrag|SchneeWindEintrag]]). Einer alten
Datei fehlt sie, und sie ist dann leer; was es gab, bleibt, wie es ist.

### gebaeude_im_wind

```python
def gebaeude_im_wind(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum Wind in der App Schnee und Wind (2026-12-22): ein
Gebaeude hat neu eine Hoehe, einen Staudruck, ein Gelaende und die Wahl
seiner Beiwerte. Eine alte Datei kennt seine Hoehe nicht – darum bleibt
dort der Wind weg, bis ihn jemand einschaltet, und der Schnee steht da
wie vorher.

### lasten_mit_herkunft

```python
def lasten_mit_herkunft(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den Lasten aus Schnee und Wind (2026-12-22): eine
Linienlast eines Balkensystems und eine Flaechenlast einer Decke sagen
neu, woher ihr Wert kommt. Einer alten fehlt das Feld, und ohne es gilt
ihre Zahl, von Hand, wie vorher.

### stuetzmauern

```python
def stuetzmauern(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zur App Stützmauer (2026-12-22): ein Projekt hat eine neue
Liste, die Stützmauern mit ihrem Boden
([[opencivil.projekt.stuetzmauer#StuetzmauerEintrag|StuetzmauerEintrag]]). Einer alten
Datei fehlt sie, und sie ist dann leer; was es gab, bleibt, wie es ist.

### bewehrte_stuetzmauern

```python
def bewehrte_stuetzmauern(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zur Bewehrung der Stuetzmauer (2026-12-22): eine Mauer hat
neu einen Betonstahl, ihre Bewehrung und das Groesstkorn, und der Beton
wird nachgewiesen. Einer alten fehlen sie: sie bekommt den ersten
Betonstahl ihres Projekts und die Vorgaben, und ein Satz sagt es. Am Baugrund rechnet sie wie vorher.

### bauart_der_stuetzmauern

```python
def bauart_der_stuetzmauern(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zur Schwergewichtsmauer (2026-12-22): eine Mauer hat neu
eine Bauart, die Ausladungen der Schwergewichtsmauer und die Rauheit
ihrer Fugen. Jede alte ist eine Winkelstuetzmauer und rechnet wie vorher;
zu sagen gibt es nichts.

### art_der_kombinationen

```python
def art_der_kombinationen(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den Kombinationen, die sich selbst bilden (2026-12-22):
ein Lastfall sagt neu, welche Einwirkung er ist, und ein Bauteil, ob sich
seine Kombinationen selbst bilden. Einer alten Datei fehlt beides: dort
bleiben alle von Hand, und sie rechnet wie vorher. Eine Kombination eines
Balkensystems oder einer Decke sagt neu, wofuer sie gilt; das folgt aus
ihren Beiwerten – hoechstens 1.0 und einer davon genau 1.0 heisst
Gebrauch, seltene Lastfaelle –, und ein Satz sagt es. Hat ein Bauteil
nur solche, bleiben sie Tragsicherheit: seine Lasten sind dann oft schon
Bemessungswerte, und als Gebrauch fielen sie aus den Nachweisen der
Querschnittsanalyse ([[opencivil.projekt.datenfassung#stellen_nach_art|stellen_nach_art]]).

### eigene_umhuellende

```python
def eigene_umhuellende(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den Umhuellenden (2026-12-22): ein Diagramm eines
Balkensystems nennt neu die Kombinationen einer Umhuellenden aus eigener
Wahl. Einer alten Datei fehlt die Wahl, und keines ihrer Diagramme zeigt
eine Umhuellende.

### stellen_nach_art

```python
def stellen_nach_art(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den Stellen je Art der Kombination (2026-12-22): eine
Querschnittsanalyse nimmt aus ihrem Balkensystem als Lastfaelle nur noch
die Kombinationen der Tragsicherheit; bis dahin war jede einer. An der
Form aendert sich nichts. Ein Satz nennt die Analysen, deren System
Kombinationen des Gebrauchs hat.

### verbindungen

```python
def verbindungen(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zur App Verbindungen (2026-12-22): ein Projekt hat eine
neue Liste ([[opencivil.projekt.verbindung#VerbindungEintrag|VerbindungEintrag]]).
Einer alten Datei fehlt sie, und sie ist dann leer; was es gab, bleibt,
wie es ist.

### verbindungen_nach_art

```python
def verbindungen_nach_art(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum Schlitzblech (2026-12-23): eine Verbindung hat eine
zweite Art, mit ihrem Holz und einem eigenen Teil fuer ihre Masse, eine
Kombination dazu ein Moment und ob sie stossartig ist. Einer alten Datei
fehlen sie: ihre Verbindungen bleiben Fahnenbleche ohne Moment.

### verbindungen_auf_beton

```python
def verbindungen_auf_beton(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum Stuetzenfuss (2026-12-23): eine Verbindung hat eine
dritte Art, mit dem Stahl der Stuetze, dem Beton und einem eigenen Teil
fuer ihre Masse. Einer alten Datei fehlen sie: ihre Verbindungen bleiben,
was sie sind.

### verbindungen_vom_stabende

```python
def verbindungen_vom_stabende(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den Kraeften vom Stabende (2026-12-23): eine Verbindung
kann Kombinationen aus einem Balkensystem nehmen. Einer alten Datei fehlt
die Wahl: ihre Verbindungen haben kein System und rechnen wie bisher.

### staebe_an_knotenblechen

```python
def staebe_an_knotenblechen(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum Stab an einem Knotenblech (2026-12-23): eine Verbindung
hat eine vierte Art, mit dem Stahl des Stabs und einem eigenen Teil fuer
ihre Masse. Einer alten Datei fehlen sie: ihre Verbindungen bleiben, was
sie sind.

### kurze_stirnplatten

```python
def kurze_stirnplatten(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zur kurzen Stirnplatte (2026-12-23): eine Verbindung hat
eine fuenfte Art, mit einem eigenen Teil fuer ihre Masse. Einer alten Datei
fehlt er: ihre Verbindungen bleiben, was sie sind.

### ausgeklinkte_traeger

```python
def ausgeklinkte_traeger(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum ausgeklinkten Traeger (2026-12-23): Fahnenblech und
Stirnplatte haben einen Teil fuer das Ende des Traegers. Einer alten
Datei fehlt er: ihre Traeger sind nicht ausgeklinkt, wie bisher.

### winkelanschluesse

```python
def winkelanschluesse(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum Winkelanschluss (2026-12-23): eine Verbindung hat einen
Teil fuer ihn mehr. Einer alten Datei fehlt er, und gebraucht wird er
erst, wenn man diese Art waehlt.

### bleche_aussen

```python
def bleche_aussen(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den Blechen aussen am Holz (2026-12-24): eine Verbindung
hat einen Teil fuer sie mehr, der einer alten Datei fehlt wie dem
Winkelanschluss der seine.

### laschenstoesse

```python
def laschenstoesse(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum Laschenstoss (2026-12-24): eine Verbindung hat einen
Teil fuer ihn und ein zweites Holz mehr. Einer alten Datei fehlen beide,
und gebraucht werden sie erst, wenn man diese Art waehlt.

### gekreuzte_hoelzer

```python
def gekreuzte_hoelzer(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den gekreuzten Hoelzern (2026-12-24): eine Verbindung hat
einen Teil fuer sie mehr, der einer alten Datei fehlt.

### druckstoesse

```python
def druckstoesse(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu Stuetze auf Schwelle und Traegerauflager (2026-12-24):
eine Verbindung hat fuer beide einen Teil mehr. Einer alten Datei fehlen
sie, und gebraucht werden sie erst, wenn man eine der Arten waehlt.

### versaetze

```python
def versaetze(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum Versatz (2026-12-24): eine Verbindung hat einen Teil fuer
ihn mehr, der einer alten Datei fehlt.

### einspannung

```python
def einspannung(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum eingespannten Stuetzenfuss (2026-12-24): eine Verbindung
hat einen Teil fuer ihn mehr und den Betonstahl der Anker, die einer alten
Datei fehlen.

### betonfugen

```python
def betonfugen(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu Betonierfuge und Bewehrungsanschluss (2026-12-25): eine
Verbindung hat einen Teil fuer jede mehr und den Beton ueber der Fuge, die
einer alten Datei fehlen.

### holz_auf_beton

```python
def holz_auf_beton(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu Holzstuetze und Schwelle auf Beton (2026-12-25): eine
Verbindung hat einen Teil fuer jede mehr, die einer alten Datei fehlen.

### rahmenknoten

```python
def rahmenknoten(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum geschweissten Rahmenknoten (2026-12-25): eine Verbindung
hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### traegerstoss

```python
def traegerstoss(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum Traegerstoss mit Laschen (2026-12-25): eine Verbindung
hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### stuetzenstoss

```python
def stuetzenstoss(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum Stuetzenstoss (2026-12-25): eine Verbindung hat einen Teil
fuer eine Art mehr, der einer alten Datei fehlt.

### vollgewindeschrauben

```python
def vollgewindeschrauben(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den schraegen Vollgewindeschrauben (2026-12-25): eine
Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### lochbleche

```python
def lochbleche(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den genagelten Lochblechen (2026-12-25): eine
Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### genagelte_laschen

```python
def genagelte_laschen(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den genagelten Laschen (2026-12-25): eine Verbindung hat
einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### balkenschuhe

```python
def balkenschuhe(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den Balkenschuhen (2026-12-25): eine Verbindung hat einen
Teil fuer eine Art mehr, der einer alten Datei fehlt.

### winkelverbinder

```python
def winkelverbinder(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den Winkelverbindern (2026-12-25): eine Verbindung hat
einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### stahlauflager

```python
def stahlauflager(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den Traegern auf Beton (2026-12-25): eine Verbindung hat
einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### konsole

```python
def konsole(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zu den Konsolen aus Beton (2026-12-25): eine Verbindung hat
einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### betonauflager

```python
def betonauflager(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum ausgeklinkten Auflager aus Beton (2026-12-25): eine
Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### ankerplatte

```python
def ankerplatte(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zur Ankerplatte mit Kopfbolzen (2026-12-25): eine
Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### koecher

```python
def koecher(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum Koecher fuer eine vorgefertigte Stuetze (2026-12-25):
eine Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### stahlknoten

```python
def stahlknoten(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum Stahlknoten, der mehrere Verbindungen zusammenfasst (2026-12-25):
eine Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### rohranschluss

```python
def rohranschluss(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum geschlitzten Rohr an einem Knotenblech (2026-12-25):
eine Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### fuss_unter_dem_knoten

```python
def fuss_unter_dem_knoten(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum Stuetzenfuss, der seine Kraefte von einem Stahlknoten nimmt
(2026-12-26): er hat einen Teil mehr, der einer alten Datei fehlt.

### freierknoten

```python
def freierknoten(roh: Any) -> Tuple[Any, List[str]]
```

Der Uebergang zum Stahlknoten, den man selbst zusammensetzt (2026-12-26):
eine Verbindung hat einen Teil fuer eine Art mehr, der einer alten Datei fehlt.

### angegebene_datenfassung

```python
def angegebene_datenfassung(roh: Any) -> int
```

Die Datenfassung, die eine Datei angibt, 0, wo keine dasteht – auch eine
neuere, als diese Fassung liest. Eine, die es nicht gibt, sagt ein
[[opencivil.projekt.meldung#ProjektFehler|ProjektFehler]].

### datenfassung_von

```python
def datenfassung_von(roh: Any) -> int
```

Die Datenfassung einer Datei, 0, wo keine dasteht. Eine aus einer
neueren Fassung des Werkzeugs geht nicht auf: die Meldung sagt es.

### hochbringen

```python
def hochbringen(roh: Any) -> Tuple[Any, List[str]]
```

`roh` in der Form von heute, dazu die Saetze der Uebergaenge, die es
brauchte – keine, wo die Datei schon so dasteht. Was keine Mappe ist,
kommt, wie es ist: das sagt dann das Lesen. Scheitert ein Uebergang an
einer Datei, die so nie geschrieben wurde, sagt es ein
[[opencivil.projekt.meldung#ProjektFehler|ProjektFehler]] statt einer Ausnahme von Python.


## Konstanten

- `Verbleib = Tuple[Tuple[str, Optional[str]], ...]` – Wohin ein Wert geht: je ein Muster fuer seinen Pfad und was an dessen Stelle tritt, `None`, wo er nicht bleibt ([[opencivil.projekt.datenfassung#Uebergang|Uebergang.verbleib]]).
- `_FUNDAMENT_WEG = ('endausbildung', 'untergrund', 'expositionsklasse', 'A_E', 'b_E')` – Was ein Fundament seit dem 2026-12-21 nicht mehr speichert.
- `_FUNDAMENTE = {'einzelfundamente': T('Einzelfundament'), 'streifenfundamente': T('S…` – Die Woerter der Fundamente im Satz: «Einzelfundament 'F1'».
- `FUNDAMENT_VERBLEIB = (('\\.(einzel|streifen)fundamente\\[\\d+\\]\\.(' + '|'.join(_FUNDAMEN…` – Wohin die Felder gehen, die ein Fundament seit Datenfassung 8 nicht mehr hat: nirgends.
- `_BEWEHRUNG_DER_MAUER = {'c_W': 40.0, 'c_o': 40.0, 'c_u': 50.0, 'phi_wh': 18.0, 's_wh': 150.0…` – Womit eine Stuetzmauer von vor ihrer Bewehrung bewehrt ist: die Vorgaben vom 2026-12-22.
- `_BAUART_DER_MAUER = {'bauart': 'winkel', 'a_V': 1.8, 'a_H': 0.6, 'fuge': 'glatt'}` – Was eine Mauer von vor der Schwergewichtsmauer bekommt: ihre Bauart und deren Vorgaben.
- `_MIT_ART = {'balkensysteme': T('Balkensystem'), 'balkensysteme3d': T('3D-Balkens…` – Je Liste eines Projekts, deren Kombinationen neu sagen, wofuer sie gelten, wie ein Eintrag heisst.
- `UEBERGAENGE = (Uebergang(ohne_nummer), Uebergang(lager_die_sich_bewegen), Uebergang…` – Die Uebergaenge, der erste von Datenfassung 0 nach 1.
- `DATENFASSUNG = len(UEBERGAENGE)` – Die Datenfassung von heute – so viele Uebergaenge gibt es.
- `_UNERWARTET = (ArithmeticError, AttributeError, LookupError, TypeError, ValueError)` – Was ein Uebergang an einer Datei wirft, die so nie geschrieben wurde – von Hand veraendert etwa, mit einer Liste, wo ein Text steht.

## Braucht

- [[opencivil.core.sprache]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.uebergang_boden]]

## Gebraucht von

- [[opencivil.projekt.datei]]
- [[opencivil.projekt.mappe]]
- [[opencivil.web.bruecke]]
