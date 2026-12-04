---
erzeugt: 700f1ebe19e0
art: modul
tags: [modul]
---
> [!abstract] opencivil/web/dienst.py
> Der Rechendienst, unabhaengig vom Transportweg.
> Paket [[opencivil.web]] · [Quelltext](../../opencivil/web/dienst.py)

## VERANTWORTUNG

Nimmt eine Anfrage als gewoehnliches `dict` entgegen und gibt die Antwort als
`dict` zurueck. Von HTTP weiss dieser Baustein nichts, vom Dateisystem auch
nichts, und einen Unterprozess startet er nie.


## WARUM DAS WICHTIG IST

Die Oberflaeche laeuft auf zwei Wegen – auf dem Rechner ueber
[[opencivil.web.server]] mit CPython, im Browser ueber `web/js/kern.js` mit
Pyodide. Beide Wege sind bloss duenne Huellen um genau dieses Modul. Damit ist
baulich ausgeschlossen, dass im Browser etwas *nachgebaut* wird: es gibt nur
eine einzige Rechenimplementierung, und die ist Python.

Was eine Huelle beisteuern darf, ist alles, was ihre Umgebung eigen hat – der
Server etwa die Uebersetzung des Berichts zu PDF, der Browser das Ablegen des
Projekts im Speicher des Browsers. Gerechnet wird in beiden Faellen hier.


## EIGENSTAENDIG NUTZBAR


```python
from opencivil.web.dienst import bearbeite
antwort = bearbeite("rechnen", {"projekt": {...}})
print(antwort.status, antwort.daten["werte"])
```

## Inhalt

### DienstFehler

```python
class DienstFehler(Exception)
```

Fehler mit vorgegebenem Status, etwa fuer eine unbekannte Anfrage.

### Antwort

```python
@dataclass(frozen=True)
class Antwort
```

Was der Dienst zurueckgibt: Nutzlast plus Status nach HTTP-Art.

- `daten: Dict[str, Any] = field(default_factory=dict)`
- `status: int = 200`

#### Antwort.ist_fehler

```python
@property
def ist_fehler(self) -> bool
```

### _projekt

```python
def _projekt(rumpf: Mapping[str, Any]) -> Projekt
```

Baut das Projekt aus dem Anfragerumpf.

### _aufbauen

```python
def _aufbauen(projekt: Projekt) -> Aufbau
```

Der Aufbau einer Anfrage, mit dem Gedaechtnis fuer die Befunde beim Bauen ([[opencivil.web.dienst#Konstanten|BEFUNDE]]).

### katalog

```python
def katalog(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Normsorten, Kennwertvorlagen und Einheiten – alles, was fest steht.

### beispiel

```python
def beispiel(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Die Mappe, mit der eine leere Oberflaeche startet: das Beispielprojekt
mit den Sandboxen, mit der Datenfassung von heute.

### pruefen

```python
def pruefen(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Prueft ein Projekt, wie es in einer Mappe von heute steht, und gibt es
aufgeraeumt zurueck ([[opencivil.projekt.mappe#projekt_aus_datei|projekt_aus_datei]]).

### mappe_oeffnen

```python
def mappe_oeffnen(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Eine Mappe, wie die Oberflaeche sie zeigt – die Projekte, die sie im
Browser ablegt, speichert und oeffnet: geprueft, aufgeraeumt und in jedem
Projekt mit allen Sandboxen. Mit `frisch` beginnt jede Sandbox neu, wie
beim Laden der Seite; sonst stehen sie da, wie gespeichert (Benutzer,
2026-11-20). Eine Datei einer aelteren Datenfassung kommt in der Form
von heute zurueck, und `angepasst` sagt, was dabei angepasst ist
([[opencivil.projekt.mappe#Mappe.oeffnen|oeffnen]]).

### sandbox_zuruecksetzen

```python
def sandbox_zuruecksetzen(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

↺ an der Sandbox einer App: `{projekt, liste}` hinein, die frische
Sandbox hinaus – mit ihrer Kennung, an ihrem Platz
([[opencivil.projekt.projekt#Projekt.sandbox_zuruecksetzen|sandbox_zuruecksetzen]]).

### sandboxbeispiele

```python
def sandboxbeispiele(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Die Beispiele der Sandbox einer App: `{liste}` hinein, je Beispiel
Titel, Beschreibung und die Apps, deren Sandbox es mit fuellt, hinaus
([[opencivil.projekt.beispielsammlung#angebot|angebot]]).

### sandboxbeispiel_laden

```python
def sandboxbeispiel_laden(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Ein Beispiel in die Sandbox: `{projekt, liste, titel}` hinein; je App
ihre neue Sandbox, die Materialien, die das Projekt dafuer neu bekam, und
die vergebenen Nummern hinaus ([[opencivil.projekt.beispielsammlung#laden|laden]]).

### rechnen

```python
def rechnen(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Rechnet ein Projekt durch.

Ohne `ziele` wird alles gerechnet, was die Nachweise brauchen. Mit
`ziele` genau diese – dann loest das Rechenwerk rueckwaerts auf und
meldet, welche Eingabe fehlt; `kurzform` sind dann ihre Formeln in
zwei, drei Zeilen ([[opencivil.core.kurzform]]).

### _stromabwaerts

```python
def _stromabwaerts(projekt: Projekt, aufbau, beschreibung: Mapping[str, Any]) -> Loesung
```

Alles rechnen – aber nur, was sich geaendert hat.

Zuerst die Baustoffe: sie stehen am Anfang jeder Herleitung und jede
Platte braucht sie. Dann Platte fuer Platte, jede in einem eigenen Lauf,
der die schon bekannten Werte mitbekommt und sie darum weder erneut
rechnet noch erneut herleitet. Eine Platte, deren Abdruck seit dem letzten
Mal derselbe ist, wird gar nicht erst angefasst; ihr Beitrag kommt
fertig aus dem Speicher.

Die Reihenfolge ist dieselbe wie vorher – erst die Baustoffe, dann die
Bauteile in der Reihenfolge der Beschreibung –, und daran haengt der
Aufbau des Protokolls. Ein Zwischenspeicher, der die Reihenfolge
verschoebe, aenderte den Bericht, und das waere keine Beschleunigung mehr,
sondern eine andere Ausgabe.

### _analysen

```python
def _analysen(projekt: Projekt, beschreibung: Mapping[str, Any], aufbau, loesung: Loesung) -> Dict[str, list]
```

Die Zeichendaten der Spannung-Dehnung-Analysen, je Bauteil – aus dem
Speicher, solange sein Abdruck derselbe ist wie bei seiner Loesung: eine
Analyse liest nur den Eintrag ihres Bauteils, die Materialien und die
Werte, die daraus folgen. Gerechnet werden nur die uebrigen, in einem
Lauf. Bis 2026-10-18 rechnete jede Rechnung alle Analysen neu, auch die
unveraenderter Bauteile – am Pruefprojekt «jeder Nachweis» zwei Drittel
jeder Rechnung.

### _abdruck

```python
def _abdruck(projekt: Projekt, beschreibung: Mapping[str, Any], aufbau, kennung: str) -> str
```

Der Fingerabdruck eines Bauteils ([[opencivil.web.speicher#abdruck_von|abdruck_von]]).
Einem Bauteil, dem noch etwas fehlt, sagt der Fehler, was ([[opencivil.projekt.aufbau.kern#Aufbau.bauteil|Aufbau.bauteil]]).

### _bauteil_rechnen

```python
def _bauteil_rechnen(projekt: Projekt, aufbau, kennung: str) -> Loesung
```

Ein Bauteil gerechnet: aus einem Zwischenspeicher, wenn er es zu genau
dieser Beschreibung noch hat – nach einer Rechnung oder einer Anfrage
hier –, sonst dieses eine, ohne Herleitung: wer hier fragt, will Werte
und Bilder, und die Zeichnung fragt nach jeder Eingabe. In
[[opencivil.web.dienst#Konstanten|SPEICHER]] kommt es nicht: daraus setzt die Rechnung das Protokoll
zusammen, und dem fehlte dann die Herleitung.

### bericht

```python
def bericht(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Baut den Bericht als LaTeX-Dokument und als Markdown, beide als
Zeichenkette.

Geschrieben wird hier nichts. Der Browser macht daraus einen Download, der
Server legt es zusaetzlich in `ausgabe/` ab und versucht die Uebersetzung
zu PDF – das `.tex` ist auf beiden Wegen dasselbe.

Mit `nur`, der Kennung eines Bauteils, steht nur dieses darin, mit den
Materialien ([[opencivil.projekt.projekt#Projekt.nur|nur]]) – auch eine
Sandbox: wer nach ihr fragt, meint sie. So holt der MCP-Zugang die
Herleitung eines Eintrags.

### dateiname

```python
def dateiname(name: str) -> str
```

Macht aus einem Projektnamen einen brauchbaren Dateinamen.

### bewehrung_suchen

```python
def bewehrung_suchen(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Sucht zu einer Platte die kleinste Bewehrung und gibt sie zurueck – mit
«Plattendicke optimieren» auch die duennste Platte dazu.

Gerechnet, nicht gesetzt: zurueck kommt das gefundene Projekt, und ob die
Oberflaeche es uebernimmt, entscheidet sie. So bleibt der Knopf ein
einzelner Schritt, den man sieht und rueckgaengig machen kann – und
nicht eine Bewehrung, die sich bei jeder Eingabe im Hintergrund aendert.

Wie gesucht wird, steht an der Platte und nur dort. Frueher liess sich
jede Einstellung mit dem Rumpf uebersteuern, per ``rumpf.get(...) or
eintrag...` -- und das `or`` las eine Null als «nicht angegeben»: ein
Mindestdurchmesser 0, also «kein Minimum», wurde still zur Vorgabe der
Platte. Zwei Quellen fuer dieselbe Zahl, und die Oberflaeche benutzte die
zweite ohnehin nie.

### verweise

```python
def verweise(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Wer auf einen Eintrag zeigt: `{projekt, kennung}` hinein, die Bauteile
mit Kennung und Name hinaus ([[opencivil.projekt.projekt#Projekt.verweise|verweise]]).
Die Oberflaeche fragt, bevor sie ein Material oder Bauteil loescht –
eine eigene Liste dort kannte den Buegelstahl nicht.

### fallname

```python
def fallname(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Ob ein Fall so heissen darf: `{projekt, kennung, pfad, index, name}`
hinein – das Bauteil, die Liste darin (`knickfaelle`,
`verformung.faelle`), der Fall und der neue Name –, `{grund}` hinaus,
leer, wenn er darf. Das Namensfeld fragt, bevor es einen Namen
uebernimmt; die Regel ist dieselbe wie vor dem Rechnen
([[opencivil.projekt.fallnamen|fallnamen]]).

### eintrag_pruefen

```python
def eintrag_pruefen(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Was sich an einem Bauteil widerspräche, wenn ein Feld es so änderte:
`{projekt, eintrag}` hinein – das Projekt, wie es ist, und das
Bauteil mit der neuen Zahl –, `{grund}` hinaus, leer, wenn nichts
Neues. Was nur fehlt, zählt nicht, nur ein Widerspruch (`falsch`), und
nur einer, den die Änderung bringt: stand derselbe schon vorher da, sagt
ihn die Meldung am Ort. Ein Feld, das fragt (`fragt` in
[[opencivil.projekt.lesen#feldangaben|feldangaben]]), nimmt seine Zahl erst
danach; die Regel ist dieselbe wie vor dem Rechnen
([[opencivil.projekt.lesen#inhalt_pruefen|inhalt_pruefen]]), wie beim Namen eines
Falls ([[opencivil.web.dienst#fallname|fallname]]).

### _widerspruch

```python
def _widerspruch(eintrag: Any, wo: str) -> str
```

Womit sich `eintrag` widerspricht – leer, wenn nichts, auch wenn ihm nur etwas fehlt.

### geometrie

```python
def geometrie(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Was das Zeichenfenster einer Querschnittsanalyse zeigt – ohne Nachweise.

Stablagen und tatsaechliche Teilungen, Schwerpunkt, Zellen der
Schubwaende und jede Meldung zur Zeichnung, am Element, das sie betrifft.
Schnell genug fuer jede Aenderung: gerechnet wird nur Geometrie.

### analysediagramme

```python
def analysediagramme(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Die Diagramme einer Querschnittsanalyse – erst, wenn jemand sie sehen will.

Die M_y-M_z-Kurven brauchen je Lastfall siebzig Bruchzustaende, die kein
Nachweis braucht. Mit jeder Rechnung mitgeliefert, machten sie jede
Eingabe langsamer, auch bei geschlossenem Reiter. Darum eine eigene
Anfrage, wie die M-V-Kurven.

Die Nachweise selbst rechnen nicht noch einmal, wenn der Zwischenspeicher
sie zu genau dieser Beschreibung noch hat – nach einer Rechnung ist das
der Fall. Sonst wird das eine Bauteil gerechnet. Die Diagramme selbst
kommen aus [[opencivil.web.dienst#Konstanten|DIAGRAMME]], solange Abdruck und Schnitt dieselben sind.

### _balkensystem

```python
def _balkensystem(projekt: Projekt, rumpf: Mapping[str, Any]) -> MitStaeben
```

Ein Balkensystem, eben oder im Raum – beide bedienen dieselben Anfragen.

### balkensystem_verlauf

```python
def balkensystem_verlauf(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Die Bilder eines Balkensystems in einem Fall: je Stab die
Schnittgroessen und die Verschiebung, je Knoten seine Verschiebung. Eine eigene Anfrage wie die
Diagramme der Querschnittsanalyse – gross, und nur gebraucht, wenn
jemand hinsieht. Gerechnet wird aus dem Zwischenspeicher, wenn er das
System zu dieser Beschreibung noch hat.

Ein System, das sich nicht rechnen laesst, ist keine falsche Anfrage:
dann ist `verlauf` leer, und die Uebersicht sagt warum. Ohne `fall`
kommen nur die Zeichendaten des Systems ([[opencivil.web.zeichendaten]])
– was das Zeichenfenster nach jeder Aenderung braucht: Meldungen, Knoten
ohne Drehsteifigkeit, was sich bewegt, die Achsen der Linien.

### decke_zeichnung

```python
def decke_zeichnung(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Was das Zeichenfenster einer Decke unter ihre Teile legt – die Streifen,
wie die Last auf die Richtungen geht, die Meldungen
([[opencivil.web.deckendaten#uebersicht|deckendaten.uebersicht]]). Eine eigene Anfrage wie die Uebersicht
des Balkensystems: gebraucht nach jeder Aenderung, ohne auf die Rechnung
des ganzen Projekts zu warten. Gerechnet wird die eine Decke, aus dem
Zwischenspeicher, wenn er sie zu dieser Beschreibung noch hat.

### fachwerk_zeichnung

```python
def fachwerk_zeichnung(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Was das Zeichenfenster eines Fachwerkmodells unter seine Teile legt –
seine Meldungen ([[opencivil.web.fachwerkdaten#uebersicht|fachwerkdaten.uebersicht]]). Wie bei der Decke
eine eigene Anfrage, gebraucht nach jeder Aenderung; gerechnet wird das
eine Modell, aus dem Zwischenspeicher, wenn er es zu dieser
Beschreibung noch hat.

### fachwerk_suchen

```python
def fachwerk_suchen(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Eine Runde der Suche nach einem Fachwerk ([[opencivil.web.fachwerkdaten#suchen|fachwerkdaten.suchen]]):
der Zustand der letzten Runde hinein, der naechste, das Fachwerk und der
Stand heraus – gleich fuer Server und Pyodide. Die Seite fragt Runde um
Runde an, bis die Suche fertig ist oder jemand anhaelt; sie rechnet
dabei nichts. Ohne `zustand` beginnt die Suche von vorn, ebenso, wenn
er zu einem anderen Stand des Modells gehoert. Mit `abschliessen`
liest das Verfahren SIMP sein Fachwerk aus der Form, wie sie ist.

### _fachwerkmodell

```python
def _fachwerkmodell(projekt: Projekt, rumpf: Mapping[str, Any]) -> FachwerkmodellEintrag
```

Das Fachwerkmodell, das `kennung` nennt – sonst ist die Anfrage falsch.

### mauerwerk_zeichnung

```python
def mauerwerk_zeichnung(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Was das Zeichenfenster einer Wand aus Mauerwerk unter ihre Teile legt –
Meldungen, Pfeiler, Stuerze ([[opencivil.web.mauerwerkdaten#uebersicht|mauerwerkdaten.uebersicht]]). Wie beim
Fachwerkmodell eine eigene Anfrage nach jeder Aenderung.

### boeschung_zeichnung

```python
def boeschung_zeichnung(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Was das Zeichenfenster einer Boeschung unter und ueber ihre Linien legt –
Meldungen, die Flaechen der Schichten und die Gleitkreise mit ihrem F
([[opencivil.web.boeschungsdaten#uebersicht|boeschungsdaten.uebersicht]]). Wie bei der Wand aus Mauerwerk eine
eigene Anfrage nach jeder Aenderung.

### _zeichnung_was_fehlt

```python
def _zeichnung_was_fehlt(rumpf: Mapping[str, Any], klasse: type, kein: str, daten: Any) -> Dict[str, Any]
```

Die Zeichnung eines Bauteils der Art `klasse` – `kein` sagt, was die
Anfrage sonst nennt – nach `daten`, seinem Modul mit `zeichnung` und
`uebersicht`. Fehlt dem Bauteil noch etwas, das es gar nicht rechnen
laesst – ein Material –, steht das allein in seinen Meldungen: grau,
rot, wo es sich widerspricht, etwa ein Beton als Wasser. Bis 2026-12-03
kam die Zeichnung einer Boeschung ohne Wasser gar nicht.

### decke_ergebnis

```python
def decke_ergebnis(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Die Bilder einer Decke in einem Fall: Momente und Querkraefte in Zellen,
ihre groessten Werte, die Kraefte der Lager und die Verlaeufe laengs der
Schnitte ([[opencivil.web.deckendaten#ergebnis|deckendaten.ergebnis]]).
Eine eigene Anfrage wie der Verlauf des Balkensystems – gross, und nur
gebraucht, wenn jemand hinsieht.

Eine Decke, die sich nicht rechnen laesst, ist keine falsche Anfrage:
dann ist `ergebnis` leer, und die Uebersicht sagt warum.

### balkensystem_bearbeiten

```python
def balkensystem_bearbeiten(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Teilt eine Linie oder kehrt Linien um – im Kern, weil dabei Lastwerte
entstehen: der Wert einer Trapezlast am Schnitt, gespiegelte Stellen.
Zurueck kommt das ganze System und die Kennung einer neuen Linie; die
Oberflaeche uebernimmt es in einem Schritt, den man rueckgaengig machen
kann.

`teilen`: `linie` und die Stelle – `stelle` in m ab dem Anfang,
ein `anteil` der Laenge (0.5: in der Mitte) oder ein `punkt` mit
einer Koordinate je Achse – [x, z] in der Ebene, [x, y, z] im Raum –,
der auf die Linie gelotet wird.
`umkehren`: `linien`, eine oder mehrere.

### _vorlagenwahl

```python
def _vorlagenwahl(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Was die Oberflaeche zu einer Vorlage eingestellt hat: die Masse – auch
Ueberdeckung, Lagen und Buegel – und die zwei Schalter.

### vorlage

```python
def vorlage(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Die Teile einer Vorlage zu den eingestellten Massen – fuer die Skizze,
waehrend man tippt. Passen die Masse nicht zueinander, steht der Grund in
`fehler` und es gibt keine Teile: das ist keine falsche Anfrage, nur
eine unfertige Eingabe. Beim Stahlprofil das Profil ([[opencivil.web.dienst#_profilskizze|_profilskizze]]),
bei der Blechverbunddecke die Decke ([[opencivil.web.dienst#_deckenskizze|_deckenskizze]]).

### _profilskizze

```python
def _profilskizze(wahl: Mapping[str, Any]) -> Dict[str, Any]
```

Die Skizze eines Stahlprofils, gedreht und gespiegelt, mit seinen zwei
Massen von aussen – und ob Drehen und Spiegeln es aendern: sonst zeigt
das Fenster die Schalter dafuer nicht. Eingesetzt wird es von der
Oberflaeche, wie jedes Element eines Werkzeugs: es ist ein Eintrag an
einem Knoten.

### _deckenskizze

```python
def _deckenskizze(wahl: Mapping[str, Any]) -> Dict[str, Any]
```

Die Skizze einer Blechverbunddecke zu den eingestellten Massen: die ganze
Decke in `teile`, eine Rippe mit ihren Massen in `rippe`
([[opencivil.querschnitt.profilblech#skizze|skizze]]). Passen die Masse
nicht zueinander, sagt `fehler` es mit den Worten der Felder. Eingesetzt
wird sie von der Oberflaeche, wie ein Profil: sie ist ein Eintrag an
einem Knoten.

### vorlage_einsetzen

```python
def vorlage_einsetzen(rumpf: Mapping[str, Any]) -> Dict[str, Any]
```

Setzt eine Vorlage in eine Querschnittsanalyse ein, mit dem Baukasten
des Kerns ([[opencivil.projekt.querschnittsanalyse#QuerschnittsanalyseEintrag.vorlage_einsetzen|QuerschnittsanalyseEintrag.vorlage_einsetzen]]). Zurueck
kommen ihre Elementlisten und die Kennungen der neuen Elemente – die
Oberflaeche uebernimmt sie in einem Schritt, den man rueckgaengig machen
kann.

### bearbeite

```python
def bearbeite(name: str, rumpf: Mapping[str, Any] | None=None) -> Antwort
```

Fuehrt eine Anfrage aus. Wirft nicht – Fehler kommen als Antwort zurueck.

Dass auch der Fehlerfall eine gewoehnliche Antwort ist, haelt die beiden
Huellen duenn: keine muss sich ueberlegen, welche Ausnahme welchen Status
verdient. Ein [[opencivil.projekt.lesen#ProjektFehler|ProjektFehler]] – ein unbekanntes Bauteil, ein
falscher Eintrag – wird hier zur 400; die Anfragen fangen ihn darum
nicht selbst (bis 2026-11-10 taten es vier, mit derselben Folge).

### bearbeite_json

```python
def bearbeite_json(name: str, rumpf_json: str='{}') -> str
```

Dasselbe wie [[opencivil.web.dienst#bearbeite|bearbeite]], aber mit JSON hinein und heraus.

Der Weg fuer den Browser. Dass hier dieselbe Wandlung nach JSON laeuft wie
im Server, ist kein Zufall: so trifft die Oberflaeche auf beiden Wegen
genau dieselben Daten, bis aufs Zeichen.

Zurueck kommt ein Umschlag `{"status": …, "daten": …}`; der Status
entspricht dem, was der Server ueber HTTP melden wuerde.


## Konstanten

- `SPEICHER = speicher.Ergebnisspeicher()` – Das Gedaechtnis zwischen zwei Anfragen – siehe [[opencivil.web.speicher]]. Im Modul und damit im Prozess: beim Server die laufende Sitzung, im Browser der offene Reiter.
- `ANALYSEN = speicher.Ergebnisspeicher()` – Dasselbe fuer die Zeichendaten der Spannung-Dehnung-Analysen, je Bauteil unter demselben Abdruck wie seine Loesung ([[opencivil.web.dienst#_analysen|_analysen]]).
- `OHNE_HERLEITUNG = speicher.Ergebnisspeicher(plaetze=4)` – Und fuer die Loesung eines Bauteils ohne Herleitung ([[opencivil.web.dienst#_bauteil_rechnen|_bauteil_rechnen]]): Zeichnung und Bilder fragen nach einer Aenderung nacheinander nach demselben Bauteil, oft bevor das ganze Projekt gerechnet ist. Wenige Plaetze – gefragt wird nach dem, das gerade offen ist.
- `DIAGRAMME = speicher.Ergebnisspeicher()` – Und fuer die Diagramme einer Querschnittsanalyse, unter ihrem Abdruck und dem Schnitt ([[opencivil.web.dienst#analysediagramme|analysediagramme]]). Die Oberflaeche fragt nach jeder Aenderung am Projekt neu, gleich wo; ob sich fuer diese Analyse etwas geaendert hat, entscheidet erst der Abdruck hier.
- `BEFUNDE = speicher.Ergebnisspeicher()` – Und fuer den Befund eines Balkensystems, den eine Querschnittsanalyse schon beim Bauen liest, unter dem Abdruck des Systems ([[opencivil.web.dienst#_aufbauen|_aufbauen]]).
- `BLECHMASSE = ('h', 'rippen', 'h_p', 'b_s', 'b_o', 'b_u', 'A_p')` – Was die Skizze einer Blechverbunddecke von ihrer Wahl liest: ihre Masse.
- `ANFRAGEN = {'katalog': katalog, 'beispiel': beispiel, 'pruefen': pruefen, 'mappe…` – Name der Anfrage -> Funktion. Diese Namen sind der ganze Vertrag zwischen Oberflaeche und Kern; beide Huellen reichen sie unveraendert durch.

## Braucht

- [[opencivil.bericht.latex_dokument]]
- [[opencivil.bericht.markdown]]
- [[opencivil.bewehrungssuche]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt]]
- [[opencivil.projekt.beispielsammlung]]
- [[opencivil.projekt.blechdecken]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.mappe]]
- [[opencivil.projekt.staebe]]
- [[opencivil.querschnitt.profilblech]]
- [[opencivil.querschnitt.vorlagen]]
- [[opencivil.querschnitt.widerstandsflaeche]]
- [[opencivil.stabwerk.system]]
- [[opencivil.stahlprofile.lage]]
- [[opencivil.web.api]]
- [[opencivil.web.balkendaten]]
- [[opencivil.web.boeschungsdaten]]
- [[opencivil.web.deckendaten]]
- [[opencivil.web.diagrammdaten]]
- [[opencivil.web.fachwerkdaten]]
- [[opencivil.web.mauerwerkdaten]]
- [[opencivil.web.speicher]]
- [[opencivil.web.umschlag]]
- [[opencivil.web.zeichendaten]]
- [[opencivil.web.zeichengeometrie]]

## Gebraucht von

- [[opencivil.mcp.sitzung]]
- [[opencivil.programm.aktualisieren]]
- [[opencivil.programm.arbeitsstand]]
- [[opencivil.programm.einrichtung]]
- [[opencivil.programm.starter]]
- [[opencivil.web.server]]
