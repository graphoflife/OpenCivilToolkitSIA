---
erzeugt: 8a0da491194c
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

Was eine Huelle beisteuern darf, ist alles, was ihre Umgebung eigen hat – das
Programm auf dem eigenen Rechner etwa den Arbeitsstand auf der Platte und das
Holen einer Fassung ([[opencivil.programm]]), der Browser das Ablegen des
Projekts im Speicher des Browsers. Gerechnet wird in beiden Faellen hier.


## GEDAECHTNIS

Was vom letzten Mal noch gilt, merkt sich [[opencivil.web.speicher]]; eine
Anfrage, die ein Projekt rechnet, geht ueber seinen
[[opencivil.web.speicher#Lauf|Lauf]]. Hier steht nur, was die Anfragen
annehmen und zurueckgeben. Nach JSON wandelt eine Antwort der Umschlag
([[opencivil.web.umschlag]]), und nur er: auch was nicht endlich ist, wird
erst dort `null`.


## SPRACHE

Jede Antwort kommt in der Sprache, die der Aufruf nennt – jeder Satz darin
erst am Ausgang uebersetzt ([[opencivil.web.dienst#bearbeite|bearbeite]]), auch der eines Fehlers. Eine
Anfrage nimmt die Sprache selbst nur, wo sie etwas setzt, das sich danach
nicht mehr uebersetzen laesst: Markdown und LaTeX ([[opencivil.web.dienst#rechnen|rechnen]],
[[opencivil.web.dienst#bericht|bericht]]).


## EIGENSTAENDIG NUTZBAR


```python
from opencivil.web.dienst import bearbeite
antwort = bearbeite("rechnen", {"projekt": {...}})
print(antwort.status, antwort.daten["werte"])
```

## Inhalt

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

### anfrage

```python
def anfrage(funktion) -> Anfrage
```

Macht `funktion` zu einer Anfrage des Dienstes, unter ihrem Namen: ihre
Parameter sind die Felder des Rumpfs ([[opencivil.web.anfrage#Anfrage|Anfrage]]).

### katalog

```python
@anfrage
def katalog(sprache: Sprache='de') -> Dict[str, Any]
```

Normsorten, Kennwertvorlagen und Einheiten – alles, was fest steht.

### beispiel

```python
@anfrage
def beispiel(sprache: Sprache='de') -> Dict[str, Any]
```

Die Mappe, mit der eine leere Oberflaeche startet: das Beispielprojekt
mit den Sandboxen, mit der Datenfassung von heute.

### mappe_oeffnen

```python
@anfrage
def mappe_oeffnen(mappe: Any, frisch: bool=False, sprache: Sprache='de') -> Dict[str, Any]
```

Eine Mappe, wie die Oberflaeche sie zeigt – die Projekte, die sie im
Browser ablegt, speichert und oeffnet: geprueft, aufgeraeumt und in jedem
Projekt mit allen Sandboxen. Mit `frisch` beginnt jede Sandbox neu, wie
beim Laden der Seite; sonst stehen sie da, wie gespeichert (Benutzer,
2026-11-20). Eine Datei einer aelteren Datenfassung kommt in der Form
von heute zurueck, und `angepasst` sagt, was dabei angepasst ist
([[opencivil.projekt.mappe#Mappe.oeffnen|oeffnen]]).

### eintrag_anlegen

```python
@anfrage
def eintrag_anlegen(projekt: Projekt, liste: str, sprache: Sprache='de') -> Dict[str, Any]
```

«+» einer App ([[opencivil.projekt.projekt#Projekt.eintrag_anlegen|eintrag_anlegen]]).

### material_anlegen

```python
@anfrage
def material_anlegen(projekt: Projekt, art: str, sorte: str, eigen: bool=False) -> Dict[str, Any]
```

«+» eines Materials: eine Normsorte oder, mit `eigen`, ein eigenes nach ihr.

### eintrag_kopieren

```python
@anfrage
def eintrag_kopieren(projekt: Projekt, kennung: str, sprache: Sprache='de') -> Dict[str, Any]
```

⧉ an einem Eintrag oder Material
([[opencivil.projekt.projekt#Projekt.eintrag_kopieren|eintrag_kopieren]]).

### eintrag_loeschen

```python
@anfrage
def eintrag_loeschen(projekt: Projekt, kennung: str) -> Dict[str, Any]
```

× an einem Eintrag oder Material – nicht, solange ein Bauteil auf ihn
zeigt: dann sagt der Fehler, welche
([[opencivil.projekt.projekt#Projekt.eintrag_loeschen|eintrag_loeschen]]).

### sandbox_zuruecksetzen

```python
@anfrage
def sandbox_zuruecksetzen(projekt: Projekt, liste: str, sprache: Sprache='de') -> Dict[str, Any]
```

↺ an der Sandbox einer App: frisch, mit ihrer Kennung, an ihrem Platz
([[opencivil.projekt.projekt#Projekt.sandbox_zuruecksetzen|sandbox_zuruecksetzen]]).

### lastfall_anlegen

```python
@anfrage
def lastfall_anlegen(projekt: Projekt, kennung: str, sprache: Sprache='de') -> Dict[str, Any]
```

«+ Lastfall» am Bauteil `kennung`, der Balken, Decke oder Wand
([[opencivil.projekt.faelle#MitFaellen.lastfall_anlegen|lastfall_anlegen]]).

### kombination_anlegen

```python
@anfrage
def kombination_anlegen(projekt: Projekt, kennung: str, sprache: Sprache='de') -> Dict[str, Any]
```

«+ Kombination» am Bauteil `kennung`
([[opencivil.projekt.faelle#MitFaellen.kombination_anlegen|kombination_anlegen]]) –
auch an einem Fundament, das keine Lastfaelle hat, nur Kombinationen
([[opencivil.projekt.fundament#Fundamenteintrag.kombination_anlegen|kombination_anlegen]]).

### kombination_uebernehmen

```python
@anfrage
def kombination_uebernehmen(projekt: Projekt, kennung: str, name: str, art: str, faktoren: dict, sprache: Sprache='de') -> Dict[str, Any]
```

⧉ an einer Kombination, die sich am Bauteil `kennung` selbst bildete:
wie die Zeichendaten sie geben, wird sie eine von Hand
([[opencivil.projekt.faelle#MitFaellen.kombination_uebernehmen|kombination_uebernehmen]]).

### fall_loeschen

```python
@anfrage
def fall_loeschen(projekt: Projekt, kennung: str, fall: str) -> Dict[str, Any]
```

× am Lastfall oder an der Kombination `fall` des Bauteils `kennung`
– einen Lastfall nicht, solange eine Last zu ihm gehoert
([[opencivil.projekt.faelle#MitFaellen.fall_loeschen|fall_loeschen]]).

### schicht_anlegen

```python
@anfrage
def schicht_anlegen(projekt: Projekt, kennung: str, sprache: Sprache='de') -> Dict[str, Any]
```

«+ Schicht» am Bauteil `kennung`, der Setzung, dem Pfahl oder dem
Erddruck: unten angefuegt, mit dem ersten Boden des Projekts
([[opencivil.projekt.boden#MitSchichten.schicht_anlegen|schicht_anlegen]]). Bis
2026-12-18 legte die Seite sie selbst an, ohne Boden.

### _mit_faellen

```python
def _mit_faellen(projekt: Projekt, kennung: str) -> MitFaellen
```

Ein Bauteil mit Lastfaellen und Kombinationen – ein Balkensystem, eine Decke, eine Wand.

### _danach

```python
def _danach(projekt: Projekt, kennung: str) -> Dict[str, Any]
```

Das Projekt nach einer Tat – ganz, mit den Zaehlern seiner Kennungen –
und welcher Eintrag danach gewaehlt ist, leer: keiner. Bekam ein
Fundament eine Kombination, bekommt ihre Setzung hier ihre Kennung
([[opencivil.projekt.projekt#Projekt.gebundene_vergeben|gebundene_vergeben]]).

### sandboxbeispiele

```python
@anfrage
def sandboxbeispiele(liste: str) -> Dict[str, Any]
```

Die Beispiele der Sandbox einer App: `{liste}` hinein, je Beispiel
Schluessel, Titel, Beschreibung und die Apps, deren Sandbox es mit fuellt, hinaus
([[opencivil.projekt.beispielsammlung#angebot|angebot]]).

### sandboxbeispiel_laden

```python
@anfrage
def sandboxbeispiel_laden(projekt: Projekt, liste: str, beispiel: str, sprache: Sprache='de') -> Dict[str, Any]
```

Das Beispiel mit dem Schluessel `beispiel` in die Sandbox
([[opencivil.projekt.beispielsammlung#laden|laden]]): das Projekt danach
wie bei «+» ([[opencivil.web.dienst#_danach|_danach]]), dazu die Listen, deren Sandbox es
fuellte, und die Namen der Materialien, die das Projekt dafuer neu
bekam. Bis 2026-12-11 kamen Sandboxen, Materialien und Zaehler einzeln,
und die Seite setzte sie ein.

### rechnen

```python
@anfrage
def rechnen(projekt: Projekt, ziele: Sequence[str]=(), sprache: Sprache='de') -> Dict[str, Any]
```

Rechnet ein Projekt durch.

Ohne `ziele` wird alles gerechnet, was die Nachweise brauchen. Mit
`ziele` genau diese – dann loest das Rechenwerk rueckwaerts auf und
meldet, welche Eingabe fehlt; `kurzform` sind dann ihre Formeln in
zwei, drei Zeilen ([[opencivil.core.kurzform]]).

### bericht

```python
@anfrage
def bericht(projekt: Projekt, nur: str='', sprache: Sprache='de') -> Dict[str, Any]
```

Baut den Bericht als LaTeX-Dokument und als Markdown, beide als
Zeichenkette.

Geschrieben wird hier nichts: wohin der Bericht kommt, sagt, wer fragt –
der Zugang fuer Claude ([[opencivil.mcp.werkzeuge#bericht|opencivil.mcp.werkzeuge.bericht]]).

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
@anfrage
def bewehrung_suchen(projekt: Projekt, kennung: str) -> Dict[str, Any]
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

### eintrag_pruefen

```python
@anfrage
def eintrag_pruefen(liste: str, alt: dict, neu: dict) -> Dict[str, Any]
```

Was an einem Eintrag falsch wuerde, wenn ein Feld ihn so aenderte:
`{liste, alt, neu}` hinein – die Liste des Projekts, in der er steht
(`querschnitte`, `materialien` …), der Eintrag, wie er ist, und wie
er wuerde –, `{grund}` hinaus, leer, wenn nichts Neues. Ein Feld
fragt so, bevor es eine Zahl nimmt, ebenso das Namensfeld eines Falls;
die Regeln sind dieselben wie vor dem Rechnen
([[opencivil.projekt.lesen#widersprueche|widersprueche]]).

Was nur fehlt, zaehlt nicht, nur ein Widerspruch (`falsch`), und nur
einer mehr als vorher: eine Zahl, die einen schon falschen Eintrag nicht
falscher macht, nimmt das Feld – sonst kaeme man aus einem Widerspruch
nicht Schritt fuer Schritt heraus, denn sein Satz nennt oft die Zahl, die
sich gerade aendert. Ein neuer Name eines Falls sagt, wo der andere steht
([[opencivil.projekt.fallnamen#Fallnamen.grund|grund]], Benutzer,
2026-11-19).

Das Projekt braucht es nicht: jede dieser Regeln liest nur den Eintrag.
Bis 2026-12-11 las die Anfrage das ganze Projekt, im Pruefprojekt 27 ms
je Feld, sah hinter einem Widerspruch, der schon dastand, keinen neuen,
und fand kein Material; der Name eines Falls hatte eine eigene Anfrage.

### genaue_zahl

```python
@anfrage
def genaue_zahl(text: str, unendlich: bool=False) -> Dict[str, Any]
```

Eine getippte genaue Zahl, wie sie abgelegt wird
([[opencivil.algebra.text#gekuerzt|gekuerzt]]): `{text}` – «0.25» kommt
als «1/4» zurueck –, oder `{grund}`, warum sie keine ist. Das Feld
einer genauen Zahl fragt so, bevor es sie nimmt; ob sie in ihren Bereich
passt, fragt es danach wie jedes Feld ([[opencivil.web.dienst#eintrag_pruefen|eintrag_pruefen]]).

### _eintragsklasse

```python
def _eintragsklasse(liste: str) -> type
```

Die Klasse der Eintraege in der Liste `liste` des Projekts – sonst die Anfrage falsch.

### _neue_fallnamen

```python
def _neue_fallnamen(vorher: Any, nachher: Any) -> Iterator[str]
```

Warum ein Fall, dessen Name neu ist, so nicht heissen darf – je Liste der Faelle.

### _falsch

```python
def _falsch(eintrag: Any, wo: str) -> List[str]
```

Womit sich `eintrag` widerspricht, je Grund ein Satz – ohne, was ihm nur fehlt.

### geometrie

```python
@anfrage
def geometrie(projekt: Projekt, kennung: str) -> Dict[str, Any]
```

Was das Zeichenfenster einer Querschnittsanalyse zeigt – ohne Nachweise.

Stablagen und tatsaechliche Teilungen, Schwerpunkt, Zellen der
Schubwaende und jede Meldung zur Zeichnung, am Element, das sie betrifft.
Schnell genug fuer jede Aenderung: gerechnet wird nur Geometrie.

### analysediagramme

```python
@anfrage
def analysediagramme(projekt: Projekt, kennung: str, schnitt: Optional[dict]=None) -> Dict[str, Any]
```

Die Diagramme einer Querschnittsanalyse – erst, wenn jemand sie sehen will.

Die M_y-M_z-Kurven brauchen je Lastfall siebzig Bruchzustaende, die kein
Nachweis braucht. Mit jeder Rechnung mitgeliefert, machten sie jede
Eingabe langsamer, auch bei geschlossenem Reiter. Darum eine eigene
Anfrage, wie die M-V-Kurven.

Die Nachweise selbst rechnen nicht noch einmal, wenn der Zwischenspeicher
sie zu genau dieser Beschreibung noch hat – nach einer Rechnung ist das
der Fall. Sonst wird das eine Bauteil gerechnet. Die Diagramme selbst
merkt er sich, solange Abdruck und Schnitt dieselben sind
([[opencivil.web.speicher#Lauf.diagramme|diagramme]]).

### zeichnung

```python
@anfrage
def zeichnung(projekt: Projekt, kennung: str, fall: str='') -> Dict[str, Any]
```

Was ein Zeichenfenster nach jeder Aenderung unter seine Teile legt: die
Zeichendaten des Bauteils `kennung`, wie sie auch die Rechnung bringt
([[opencivil.web.zeichendaten]]) – ohne auf die Rechnung des ganzen
Projekts zu warten. Gerechnet wird das eine Bauteil, aus dem
Zwischenspeicher, wenn er es zu dieser Beschreibung noch hat.

Fehlt ihm etwas, ohne das es gar nicht gebaut wird – ein Material –,
ist das keine falsche Anfrage: dann ist die Zeichnung leer, und ihre
Meldung sagt es, grau, rot, wo es sich widerspricht
([[opencivil.web.zeichendaten#unfertig|unfertig]]). Bis 2026-12-10 hatte
jedes Zeichenfenster seine eigene Anfrage; die der Decke, des
Fachwerkmodells und des Balkensystems antworteten dann mit einem
Fehler, und er stand rot.

Mit `fall` kommen die Bilder in diesem Fall dazu, `im_fall` – gross,
und nur gebraucht, wenn jemand hinsieht: die Verlaeufe eines
Balkensystems, Schnittkraefte und Lager einer Decke. Rechnet das Bauteil
nicht, gibt es keine. Einen Fall, den es nicht gibt, weist die Anfrage
ab, ebenso einen Fall bei einem Bauteil, das gar nicht gebaut ist: das
Bild sagt dann, warum.

### umhuellende

```python
@anfrage
def umhuellende(projekt: Projekt, kennung: str, umfang: Umfang, groessen: Sequence[str]=(), auswahl: Sequence[str]=()) -> Dict[str, Any]
```

Der kleinste und der groesste Verlauf der `groessen` eines
Balkensystems ueber mehrere Kombinationen, `huelle`: die eines
Grenzzustands oder die mit den Namen `auswahl`
([[opencivil.web.balkendaten#umhuellung|umhuellung]]) – `None`, wo das
System nicht rechnet. Fuer ein Bild, erst wenn jemand hinsieht.

### _balkensystem

```python
def _balkensystem(projekt: Projekt, kennung: str) -> MitStabnetz
```

Ein Balkensystem, eben, im Raum oder analytisch – alle bedienen dieselben
Anfragen.

### fachwerk_suchen

```python
@anfrage
def fachwerk_suchen(projekt: Projekt, kennung: str, zustand: Optional[dict]=None, abschliessen: bool=False) -> Dict[str, Any]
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
def _fachwerkmodell(projekt: Projekt, kennung: str) -> FachwerkmodellEintrag
```

Das Fachwerkmodell, das `kennung` nennt – sonst ist die Anfrage falsch.

### balkensystem_bearbeiten

```python
@anfrage
def balkensystem_bearbeiten(projekt: Projekt, kennung: str, aktion: str, linie: str='', stelle: Optional[float]=None, anteil: Optional[GenaueZahl]=None, punkt: Optional[Sequence[GenaueZahl]]=None, linien: Sequence[str]=()) -> Dict[str, Any]
```

Teilt eine Linie oder kehrt Linien um – im Kern, weil dabei Lastwerte
entstehen: der Wert einer Trapezlast am Schnitt, gespiegelte Stellen.
Zurueck kommt das ganze System und die Kennung einer neuen Linie; die
Oberflaeche uebernimmt es in einem Schritt, den man rueckgaengig machen
kann.

`teilen`: `linie` und die Stelle – `stelle` in m ab dem Anfang,
ein `anteil` der Laenge (0.5: in der Mitte) oder ein `punkt` mit
einer Koordinate je Achse – [x, z] in der Ebene, [x, y, z] im Raum –,
der auf die Linie gelotet wird. Im Balkensystem analytisch sind Anteil
und Punkt genaue Zahlen, gern als Text: «1/3»; eine Stelle in m hat es
nicht.
`umkehren`: `linien`, eine oder mehrere.

### _vorlagenwahl

```python
def _vorlagenwahl(wahl: Mapping[str, Any]) -> Dict[str, Any]
```

Was die Oberflaeche zu einer Vorlage eingestellt hat: die Masse – auch
Ueberdeckung, Lagen und Buegel – und die zwei Schalter.

### vorlage

```python
@anfrage
def vorlage(wahl: dict) -> Dict[str, Any]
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
@anfrage
def vorlage_einsetzen(projekt: Projekt, kennung: str, wahl: dict, ursprung: Sequence[float]=(0.0, 0.0), material: str='', stahl: str='') -> Dict[str, Any]
```

Setzt eine Vorlage in eine Querschnittsanalyse ein, mit dem Baukasten
des Kerns ([[opencivil.projekt.querschnittsanalyse#QuerschnittsanalyseEintrag.vorlage_einsetzen|QuerschnittsanalyseEintrag.vorlage_einsetzen]]). Zurueck
kommen ihre Elementlisten und die Kennungen der neuen Elemente – die
Oberflaeche uebernimmt sie in einem Schritt, den man rueckgaengig machen
kann.

### bearbeite

```python
def bearbeite(name: str, rumpf: Mapping[str, Any] | None=None, sprache: str='de') -> Antwort
```

Fuehrt eine Anfrage aus. Wirft nicht – Fehler kommen als Antwort zurueck.

Dass auch der Fehlerfall eine gewoehnliche Antwort ist, haelt die beiden
Huellen duenn: keine muss sich ueberlegen, welche Ausnahme welchen Status
verdient. Ein [[opencivil.projekt.meldung#ProjektFehler|ProjektFehler]] – ein unbekanntes Bauteil, ein
falscher Eintrag – wird hier zur 400; die Anfragen fangen ihn darum
nicht selbst (bis 2026-11-10 taten es vier, mit derselben Folge).

Die Antwort kommt in `sprache`, jeder Satz darin uebersetzt
([[opencivil.core.sprache.text#auf|auf]]), auch der eines Fehlers. Eine
Sprache, die das Werkzeug nicht kennt, ist eine falsche Anfrage.

### bearbeite_json

```python
def bearbeite_json(name: str, rumpf_json: str='{}', sprache: str='de') -> str
```

Dasselbe wie [[opencivil.web.dienst#bearbeite|bearbeite]], aber mit JSON hinein und heraus.

Der Weg fuer den Browser. Dass hier dieselbe Wandlung nach JSON laeuft wie
im Server, ist kein Zufall: so trifft die Oberflaeche auf beiden Wegen
genau dieselben Daten, bis aufs Zeichen.

Zurueck kommt ein Umschlag `{"status": …, "daten": …}`; der Status
entspricht dem, was der Server ueber HTTP melden wuerde.


## Konstanten

- `ANFRAGEN = {}` – Name der Anfrage -> Anfrage. Diese Namen sind der ganze Vertrag zwischen Oberflaeche und Kern; beide Huellen reichen sie unveraendert durch.
- `BLECHMASSE = ('h', 'rippen', 'h_p', 'b_s', 'b_o', 'b_u', 'A_p')` – Was die Skizze einer Blechverbunddecke von ihrer Wahl liest: ihre Masse.

## Braucht

- [[opencivil.algebra.text]]
- [[opencivil.bericht.latex_dokument]]
- [[opencivil.bericht.markdown]]
- [[opencivil.bewehrungssuche]]
- [[opencivil.core.berechnung]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt]]
- [[opencivil.projekt.beispielsammlung]]
- [[opencivil.projekt.blechdecken]]
- [[opencivil.projekt.boden]]
- [[opencivil.projekt.faelle]]
- [[opencivil.projekt.felder]]
- [[opencivil.projekt.fundament]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.staebe]]
- [[opencivil.querschnitt.profilblech]]
- [[opencivil.querschnitt.vorlagen]]
- [[opencivil.querschnitt.widerstandsflaeche]]
- [[opencivil.stabwerk.umhuellende]]
- [[opencivil.stahlprofile.lage]]
- [[opencivil.web.anfrage]]
- [[opencivil.web.balkendaten]]
- [[opencivil.web.fachwerkdaten]]
- [[opencivil.web.katalogdaten]]
- [[opencivil.web.loesungsdaten]]
- [[opencivil.web.speicher]]
- [[opencivil.web.umschlag]]
- [[opencivil.web.zeichendaten]]
- [[opencivil.web.zeichengeometrie]]

## Gebraucht von

- [[opencivil.mcp.sitzung]]
- [[opencivil.programm.arbeitsstand]]
- [[opencivil.programm.einstellungen]]
- [[opencivil.programm.starter]]
- [[opencivil.web.server]]
