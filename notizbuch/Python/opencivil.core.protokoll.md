---
erzeugt: 0775798acc36
art: modul
tags: [modul]
---
> [!abstract] opencivil/core/protokoll.py
> Mitschrift einer Berechnung.
> Paket [[opencivil.core]] · [Quelltext](../../opencivil/core/protokoll.py)

## VERANTWORTUNG

Eine Berechnung schreibt waehrend des Rechnens in ein Protokoll. Rechenschritt
und seine Darstellung entstehen dadurch am selben Ort und koennen nicht
auseinanderlaufen – man kann nicht das eine rechnen und das andere aufschreiben.

Genau das braucht eine Prozedur: eine Iteration soll nicht nur ihr Resultat
liefern, sondern auch ihren Ablauf zeigen – Startwerte, Zwischenschritte in
einer Tabelle, Abbruchkriterium. Ein Leser muss die Rechnung von Hand
nachvollziehen koennen.

Das Protokoll ist reine Datenstruktur. Ob daraus Konsolentext, ein LaTeX-
Dokument oder HTML wird, entscheidet erst der Bericht – jede Darstellung mit
einer Tafel, die fuer jede Blockart sagt, wie sie gesetzt wird (siehe
[[opencivil.core.protokoll#darstellen|darstellen]]).


## STILLES PROTOKOLL

In heissen Schleifen (z.B. beim punktweisen Aufbau einer M-N-Interaktionslinie
mit hunderten Dehnungsebenen) will man nichts mitschreiben. Dafuer gibt es
[[opencivil.core.protokoll#StillesProtokoll|StillesProtokoll]] – dieselbe Schnittstelle, verwirft aber alles.

## Inhalt

### HinweisArt

```python
class HinweisArt(str, Enum)
```

- `INFO = 'info'`
- `WARNUNG = 'warnung'`
- `ANNAHME = 'annahme'`

#### HinweisArt.beschriftung

```python
@property
def beschriftung(self) -> T
```

### Kurz

```python
class Kurz(str, Enum)
```

Was eine Formel in der Kurzform eines Nachweises ist – der Fassung in
zwei, drei Zeilen, die das Auge in der Zusammenfassung oben zeigt
([[opencivil.core.kurzform]]). Eine Formel ohne Angabe ist dort ein
Symbol mit seiner Zahl.

- `EINSETZEN = 'einsetzen'` – Geht in die Formel ein, die ihren Wert braucht – solange diese schmal genug bleibt; sonst steht sie als eigene Zeile davor.
- `ZEILE = 'zeile'` – Steht als eigene Zeile vor der Formel, die ihren Wert braucht.

### Block

```python
@dataclass
class Block
```

Basis aller Protokollbausteine.

- `fall = ''` – Der Fall, zu dem er gehoert ([[opencivil.core.protokoll#Protokoll.fall|Protokoll.fall]]) – leer, was fuer alle Faelle gilt.

#### Block.deutsch

```python
@property
def deutsch(self) -> 'Block'
```

Der Block, wie der Kern ihn schrieb – übersetzt ([[opencivil.core.protokoll#uebersetzt|uebersetzt]])
der deutsche, aus dem er kam. Was aus einem Text eine Kennung macht,
nimmt ihn: der Name einer Formelseite bleibt deutsch, wie die
Formelsammlung ([[opencivil.bericht.formelsammlung#formelname|opencivil.bericht.formelsammlung.formelname]]).

### Abschnitt

```python
@dataclass(frozen=True)
class Abschnitt
```

Ueberschrift eines Bauteils oder Baustoffs samt seinem Namensraum.

Beides gehoert zusammen: der Titel ist fuer den Leser, der Namensraum fuer
die Oberflaeche, die danach filtert.

- `titel: str`
- `raum: str`
- `thema: str = ''` – Unter welchem Thema die Formeln des Abschnitts in der Formelsammlung stehen, sofern die Berechnung keines mitbringt – «Beton», «Querschnitt».

### TitelBlock

```python
@dataclass
class TitelBlock(Block)
```

- `text: str`
- `ebene: int = 2`
- `raum: str = ''` – Namensraum des Abschnitts, den dieser Titel eroeffnet – leer, wenn er keinen eroeffnet. Die Oberflaeche grenzt die Herleitung damit auf den gewaehlten Bestandteil ein. Ueber den Anzeigetext ginge das auch, aber ein Vergleich ueber Beschriftungen ist immer eine Falle: er bricht, sobald jemand den Text aendert, und er bricht stumm.

#### TitelBlock.abschnitt

```python
@property
def abschnitt(self) -> bool
```

### TextBlock

```python
@dataclass
class TextBlock(Block)
```

Fliesstext zwischen den Formeln.

- `text: str`
- `erklaerung: bool = False` – Ob der Text erklaert, statt ein Ergebnis zu nennen – das 'Warum'. Erklaerungen stehen nicht in der Herleitung (siehe [[opencivil.core.protokoll#darstellen|darstellen]]), sondern in der Formelsammlung unter den Formeln ihres Themas. Die Herleitung zeigt Formeln, Zahlen und Stichworte.
- `thema: str = ''` – Thema der Berechnung, die den Block schrieb – vom Rechenwerk gestempelt.

### GleichungBlock

```python
@dataclass
class GleichungBlock(Block)
```

Eine gesetzte Formel.

- `latex: str`
- `titel: str = ''`
- `referenz: str = ''`
- `wert_id: str = ''` – ID des erzeugten Wertes, falls die Gleichung einen Wert liefert.
- `gruppe: str = ''` – Name eines Kastens, in dem mehrere Angaben zusammenstehen sollen. Vier Zeilen der Form `h = 300 mm` untereinander sind kein Nachweis, sondern eine Liste. Zusammengelegt liest sie sich besser – aber nur fuer die Darstellung: jede Angabe bleibt ihr eigener Block mit eigener `wert_id`. Das ist der Punkt. Wer die vier zu *einem* Block verschmelzen wollte, verloere die Rueckverfolgung: wird nur `h` gebraucht, laeuft auch nur dessen Vorgabe, und im Kasten steht dann eben nur `h`. Ein verschmolzener Block wuesste nichts davon und zeigte alle vier.
- `formelzeile: Optional[tex.Formelzeile] = None` – Strukturierte Fassung, sofern vorhanden – erlaubt spaeteren Umbruch.
- `ansatz: bool = False` – Ob die Gleichung rein symbolisch ist – ein Ansatz ohne Zahlen, etwa das Werkstoffgesetz oder die Formel, nach der gleich gerechnet wird. Die Formelsammlung nimmt sie so, wie sie dasteht.
- `thema: str = ''` – Thema der Berechnung, die den Block schrieb – vom Rechenwerk gestempelt.
- `name: str = field(default='', compare=False)` – Name der Formel im Notizbuch – nie Fall, Sorte, Lage oder Richtung. Leer heisst: ihr Titel ohne Zahlenangabe (siehe [[opencivil.bericht.formelsammlung#formelname|opencivil.bericht.formelsammlung.formelname]]). Gesetzt wird er, wo der Titel je nach Fall wechselt oder fuer sich nichts sagt («Ansatz»).
- `codestelle: str = field(default='', compare=False)` – Wo im Code die Gleichung geschrieben wird, als `modul:Funktion` – das Notizbuch verlinkt damit Formel und Modul. Selbst ermittelt (siehe [[opencivil.core.protokoll#codestelle_aus|codestelle_aus]]), nur die allgemeine Formel gibt sie mit.
- `kurz: Optional[Kurz] = None` – Was die Formel in der Kurzform des Nachweises ist ([[opencivil.core.protokoll#Kurz|Kurz]]).

### TabellenBlock

```python
@dataclass
class TabellenBlock(Block)
```

Tabelle, typischerweise ein Iterationsprotokoll.

Jede Zelle ist Text (`str`) oder [[opencivil.core.protokoll#TabellenBlock|latex.Mathe]] – die
Darstellung entscheidet, wie sie beides setzt.

- `kopf: Sequence[tex.Zelle]`
- `zeilen: Sequence[Sequence[tex.Zelle]]`
- `titel: str = ''`
- `ausrichtung: Optional[str] = None`

#### TabellenBlock.als_latex

```python
def als_latex(self) -> str
```

### HinweisBlock

```python
@dataclass
class HinweisBlock(Block)
```

- `text: str`
- `art: HinweisArt = HinweisArt.INFO`
- `beschriftung: str = ''` – Was vor dem Text steht, ohne Angabe nach der Art: «Hinweis», «Warnung», «Annahme». Ein Feld wie der Text, damit es mit ihm in die Sprache der Darstellung kommt ([[opencivil.core.protokoll#uebersetzt|uebersetzt]]); bis 2026-12-12 holte jede Darstellung es selbst bei der Art. Nicht «titel»: wer den Satz eines Blocks sucht, nimmt den Titel und sonst den Text.

### Protokoll

```python
class Protokoll
```

Sammelt die Bloecke einer Berechnung in der Reihenfolge ihres Entstehens.

Beispiel:

```python
p.titel("Bemessungswert der Betondruckfestigkeit")
p.formel(f_cd, r"\frac{@eta_fc \cdot @f_ck}{@gamma_c}",
         {"eta_fc": eta, "f_ck": fck, "gamma_c": gamma})
p.hinweis("Massgebend ist der abgeminderte Wert.")
```

- `still = False` – Ob niemand mitliest ([[opencivil.core.protokoll#StillesProtokoll|StillesProtokoll]]).

#### Protokoll.anfuegen

```python
def anfuegen(self, *bloecke: Block) -> None
```

Fertige Bloecke uebernehmen – etwa die Tabelle einer Zusammenfassung.

#### Protokoll.titel

```python
def titel(self, text: str, ebene: int=2, raum: str='') -> None
```

#### Protokoll.text

```python
def text(self, text: str) -> None
```

Ein Ergebnis in Worten – knapp, es steht in der Herleitung.

#### Protokoll.erklaerung

```python
def erklaerung(self, text: str) -> None
```

Das Warum – steht in der Formelsammlung, nicht in der Herleitung.

#### Protokoll.gleichung

```python
def gleichung(self, latex: str, titel: str='', referenz: str='') -> None
```

Setzt beliebiges, bereits fertiges LaTeX.

#### Protokoll.ansatz

```python
def ansatz(self, latex: str, titel: str='', referenz: str='', *, name: str='') -> None
```

Eine Gleichung ohne Zahlen – sie kommt auch in die Formelsammlung.

#### Protokoll.formel

```python
def formel(self, ergebnis: Wert, vorlage: str, eingaben: Mapping[str, Wert], titel: str='', referenz: Optional[str]=None, *, empirisch: Optional[Mapping[str, Einheit]]=None, nachsatz: str='', name: str='', codestelle: str='', kurz: Optional[Kurz]=None) -> None
```

Der Regelfall: `Symbol = analytische Formel = Formel mit Zahlen = Resultat`.

Von Hand geschrieben wird nur `vorlage` (die analytische Form mit
`@name`-Platzhaltern). Die Fassung mit Zahlen und Einheiten entsteht
automatisch aus `eingaben`. Zwischenergebnisse, die keine Werte des
Rechenwerks sind, legt [[opencivil.core.protokoll#Zwischenwerte|Zwischenwerte]] an.

`empirisch` nennt die Eingaben einer dimensionell inhomogenen
Normformel mit der Einheit, in der sie als blanke Zahl eingehen
([[opencivil.core.protokoll#Protokoll|latex.einsetzen_numerisch]]). `nachsatz` steht hinter dem
Resultat, etwa ein Vergleich ([[opencivil.core.protokoll#Protokoll|latex.vergleich]]).

`name` und `codestelle` sind fuer das Notizbuch (siehe
[[opencivil.core.protokoll#GleichungBlock|GleichungBlock]]); die Codestelle ermittelt sich selbst.
`kurz` sagt, was die Formel in der Kurzform des Nachweises ist.

#### Protokoll.wert

```python
def wert(self, ergebnis: Wert, titel: str='', referenz: Optional[str]=None, gruppe: str='', *, name: str='', codestelle: str='') -> None
```

Schlichte Form `Symbol = Wert` – fuer Eingaben und Vorgaben.

#### Protokoll.tabelle

```python
def tabelle(self, kopf: Sequence[tex.Zelle], zeilen: Iterable[Sequence[tex.Zelle]], titel: str='', ausrichtung: Optional[str]=None) -> None
```

#### Protokoll.hinweis

```python
def hinweis(self, text: str) -> None
```

#### Protokoll.warnung

```python
def warnung(self, text: str) -> None
```

#### Protokoll.annahme

```python
def annahme(self, text: str) -> None
```

Haelt eine getroffene Annahme fest.

Dafuer gedacht, dass empirische Normformeln ihre Einheiten-Konvention
offenlegen (siehe `einheiten.empirisch`).

#### Protokoll.fall

```python
@contextmanager
def fall(self, name: str) -> Iterator[None]
```

Was darin geschrieben wird, gehoert zum Fall `name` – so kann ein
Nachweis mit vielen Faellen danach nur den massgebenden stehen
lassen ([[opencivil.core.nachweis#Sammlung|Sammlung]]).

#### Protokoll.herkunft_stempeln

```python
def herkunft_stempeln(self, thema: str, ab: int=0) -> None
```

Das Thema auf die Bloecke ab `ab`.

Das Rechenwerk ruft das nach jeder Berechnung fuer das, was sie
geschrieben hat. Die Formelsammlung ordnet danach; die Berechnung
selbst muss nichts davon wissen. (Den Raum braucht es nicht: er
steht am Titel des Abschnitts.)

#### Protokoll.ist_leer

```python
@property
def ist_leer(self) -> bool
```

#### Protokoll.alle_bloecke

```python
def alle_bloecke(self) -> List[Block]
```

Alle Bloecke – als Liste.

Als Liste und nicht als Generator: der Name verspricht eine Sammlung,
und wer eine Sammlung zweimal durchlaeuft, erwartet zweimal dasselbe.
Ein Generator gab beim zweiten Mal nichts zurueck, lautlos – eine
Pruefung, die danach «nicht gefunden» meldete, obwohl es dastand.
Die Blockzahl ist die eines Berichts; sie in eine Liste zu legen
kostet nichts.

#### Protokoll.nach_abschnitten

```python
def nach_abschnitten(self, vorn: Sequence[str]=()) -> List[Block]
```

Dieselben Bloecke, aber je Abschnitt an einem Stueck.

Gerechnet wird in Abhaengigkeitsreihenfolge, und die springt zwischen
den Bauteilen hin und her: der Querkraftnachweis einer Platte braucht
ihren Momentenwiderstand, kommt also erst, wenn *alle* M-N-Nachweise
durch sind. Im Protokoll stand die Ueberschrift einer Platte darum
zweimal, mit der anderen Platte dazwischen.

Wer liest, erwartet alles zu einem Bauteil beieinander. Die Reihenfolge
der Abschnitte bleibt die ihres ersten Auftretens, innerhalb eines
Abschnitts bleibt die Rechenreihenfolge unangetastet – verschoben wird
also nur, was ohnehin nur der Darstellung dient.

Eroeffnet wird ein Abschnitt von einem Titel mit Namensraum; alles
davor (und jeder Titel ohne Namensraum) gehoert zum laufenden.

`vorn` nennt Abschnitte, die vor allen anderen stehen, in dieser
Folge – im Bericht die Baustoffe, vor dem ersten Bauteil wie in einer
Berechnung von Hand (Benutzer, 2026-12-03). Bis dahin stand ein
Baustoff dort, wo eine Rechnung ihn zum ersten Mal brauchte.

#### Protokoll.gleichungen

```python
def gleichungen(self) -> List[GleichungBlock]
```

### codestelle_aus

```python
def codestelle_aus(modul: str, qualname: str) -> str
```

`modul:Klasse.methode` – so nennt das Notizbuch eine Stelle im Code.

Ohne das, was nur in einer Funktion lebt (`<locals>`, `<lambda>`):
gemeint ist die Funktion, in der es steht. Eine Lambda auf Modulebene
heisst schlicht wie ihr Modul.

### _codestelle

```python
def _codestelle() -> str
```

Die Codestelle dessen, der gerade ins Protokoll schreibt: der erste
Aufrufer ausserhalb dieses Moduls.

Gefragt wird den Aufrufstapel und nicht die Berechnung, die laeuft: viele
Formeln schreibt eine Hilfsfunktion in einem anderen Modul, und die
Spannung-Dehnung-Analyse laeuft ganz ohne Rechenwerk. Das stille Protokoll
fragt gar nicht – es schreibt ja nichts.

### StillesProtokoll

```python
class StillesProtokoll(Protokoll)
```

Verwirft alles. Fuer Laeufe, deren Herleitung niemand liest.

Die Schnittstelle bleibt identisch, damit derselbe Rechencode einmal
protokollierend und einmal still laufen kann – ohne Verzweigung im Code
und ohne dass die beiden Pfade auseinanderlaufen koennen.

Gebaut wird gar nichts, nicht erst gebaut und dann verworfen: eine Formel
setzt ihre Vorlage zweimal ein und misst ihre Breite, und die
Bewehrungssuche rechnet hundertfach, ohne je eine Zeile zu zeigen.

Eine Herleitung, die erst nach der Rechnung für sich sucht, was sie
zeigt – die der Decke ihre grössten Werte –, fragt nach [[opencivil.core.protokoll#StillesProtokoll|still]]
und lässt es: in die Rechnung geht davon nichts ein.

- `still = True`

#### StillesProtokoll.titel

```python
def titel(self, *_, **__) -> None
```

#### StillesProtokoll.text

```python
def text(self, *_, **__) -> None
```

#### StillesProtokoll.erklaerung

```python
def erklaerung(self, *_, **__) -> None
```

#### StillesProtokoll.gleichung

```python
def gleichung(self, *_, **__) -> None
```

#### StillesProtokoll.ansatz

```python
def ansatz(self, *_, **__) -> None
```

#### StillesProtokoll.formel

```python
def formel(self, *_, **__) -> None
```

#### StillesProtokoll.wert

```python
def wert(self, *_, **__) -> None
```

#### StillesProtokoll.tabelle

```python
def tabelle(self, *_, **__) -> None
```

#### StillesProtokoll.ist_leer

```python
@property
def ist_leer(self) -> bool
```

### Zwischenwerte

```python
class Zwischenwerte
```

Benannte Zwischenwerte fuer [[opencivil.core.protokoll#Protokoll.formel|Protokoll.formel]].

Eine Vorlage wird zweimal eingesetzt, mit Symbolen und mit Zahlen samt
Einheit. Dafuer braucht jede Groesse ein Symbol, eine Einheit und eine
Stellenzahl – auch ein Zwischenergebnis, das kein Wert des Rechenwerks
ist. Hier entstehen solche Werte, mit festen Gewohnheiten je Groessenart:
Laengen in mm auf eine Stelle, Flaechen in mm² und Spannungen in N/mm²
ganz, Kraefte in kN und Momente in kNm auf eine Stelle, Dehnungen in
Promille auf zwei, Kruemmungen in 1/m auf fuenf; wo eine Groesse mehr verlangt (die Zugfestigkeit des
Betons auf zwei Stellen), sagt es `stellen`. Jede Stelle, die das von
Hand tat, rechnete dafuer selbst um und schrieb die Einheit selbst dazu.

Die Kennung ist `{basis}.{name}`: eindeutig in der Mitschrift, aber nie
im Rechenwerk angemeldet – diese Werte zeigen eine Rechnung, sie gehen in
keine ein.

#### Zwischenwerte.wert

```python
def wert(self, name: str, symbol: str, groesse: Groesse, stellen: int=1, beschreibung: str='') -> Wert
```

Ein Zwischenwert in der Einheit, in der `groesse` angezeigt wird.

#### Zwischenwerte.laenge

```python
def laenge(self, name: str, symbol: str, si: float, beschreibung: str='', *, stellen: int=1) -> Wert
```

#### Zwischenwerte.flaeche

```python
def flaeche(self, name: str, symbol: str, si: float, beschreibung: str='', *, stellen: int=0) -> Wert
```

#### Zwischenwerte.spannung

```python
def spannung(self, name: str, symbol: str, si: float, beschreibung: str='', *, stellen: int=0) -> Wert
```

#### Zwischenwerte.kraft

```python
def kraft(self, name: str, symbol: str, si: float, beschreibung: str='', *, stellen: int=1) -> Wert
```

#### Zwischenwerte.moment

```python
def moment(self, name: str, symbol: str, si: float, beschreibung: str='', *, stellen: int=1) -> Wert
```

#### Zwischenwerte.dehnung

```python
def dehnung(self, name: str, symbol: str, si: float, beschreibung: str='', *, stellen: int=2) -> Wert
```

#### Zwischenwerte.kruemmung

```python
def kruemmung(self, name: str, symbol: str, si: float, beschreibung: str='', *, stellen: int=5) -> Wert
```

#### Zwischenwerte.zahl

```python
def zahl(self, name: str, symbol: str, zahl: float, beschreibung: str='', *, stellen: int=3) -> Wert
```

### darstellen

```python
def darstellen(protokoll: Protokoll, tafel: Tafel[Aus], sprache: str='de') -> List[Aus]
```

Setzt jeden Block eines Protokolls mit der Funktion seiner Art, in
`sprache` ([[opencivil.core.protokoll#gesetzt|gesetzt]]).

Ein Durchlauf fuer alle Darstellungen. Vorher unterschied jede die
Blockarten mit einer eigenen `if/elif`-Kette, und die der Oberflaeche
liess eine unbekannte Art stillschweigend weg. Jetzt wirft eine Blockart
ohne Eintrag: eine neue fehlt nicht still in der Darstellung, die sie
noch nicht kennt.

Gesucht wird die genaue Art, nicht eine Oberklasse – auch eine
abgeleitete Blockart braucht ihren eigenen Eintrag.

Erklaerungen ([[opencivil.core.protokoll#TextBlock|TextBlock.erklaerung]]) laesst jede Darstellung weg:
sie stehen in der Formelsammlung. Hier, an der einen Stelle, durch die
Oberflaeche und alle Berichte gehen.

### gesetzt

```python
def gesetzt(block: Block, tafel: Tafel[Aus], sprache: str='de') -> Aus
```

Ein Block, gesetzt mit der Funktion seiner Art – jeder Satz darin zuerst
in `sprache` ([[opencivil.core.protokoll#uebersetzt|uebersetzt]]): die Darstellung maskiert, was
dasteht, nicht das Deutsche darunter.

### uebersetzt

```python
def uebersetzt(block: Block, sprache: str) -> Block
```

Der Block mit jedem Satz seiner Felder in `sprache`, als gewöhnlicher
Text ([[opencivil.core.sprache.text#auf|auf]]); auf Deutsch der Block selbst.
Jedes Feld, nicht eine Liste davon: ein neues Feld mit einem Satz kommt
so von selbst übersetzt an. Der deutsche bleibt erreichbar
([[opencivil.core.protokoll#Block.deutsch|Block.deutsch]]).


## Konstanten

- `_BESCHRIFTUNGEN = {HinweisArt.INFO: T('Hinweis'), HinweisArt.WARNUNG: T('Warnung'), Hin…` – Was vor einem Hinweis steht, je Art – einmal gebaut: jeder Hinweis fragt danach.
- `Tafel = Mapping[Type[Block], Callable[[Any], Aus]]` – Wie eine Darstellung die Bloecke setzt: je Blockart eine Funktion, die den Block bekommt. Bis 2026-10-25 bekam sie auch seine Tiefe – die Zahl der eingeschachtelten Mitschriften, in denen er stand; die schrieb da keine Rechnung mehr.

## Braucht

- [[opencivil.core.einheiten]]
- [[opencivil.core.latex]]
- [[opencivil.core.sprache]]
- [[opencivil.core.sprache.normstelle]]
- [[opencivil.core.wert]]

## Gebraucht von

- [[opencivil.analytisch.herleitung]]
- [[opencivil.analytisch.werk]]
- [[opencivil.bericht.formelsammlung]]
- [[opencivil.bericht.gliederung]]
- [[opencivil.bericht.konsole]]
- [[opencivil.bericht.latex_dokument]]
- [[opencivil.bericht.markdown]]
- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.boeschung.erdbeben]]
- [[opencivil.boeschung.herleitung]]
- [[opencivil.boeschung.nachweis]]
- [[opencivil.boeschung.unendlich]]
- [[opencivil.boeschung.werk]]
- [[opencivil.core.berechnung]]
- [[opencivil.core.kurzform]]
- [[opencivil.core.nachweis]]
- [[opencivil.core.rechenobjekt]]
- [[opencivil.core.rechenwerk]]
- [[opencivil.core.vorgaben]]
- [[opencivil.decke.fem.herleitung]]
- [[opencivil.decke.herleitung]]
- [[opencivil.decke.werk]]
- [[opencivil.durchstanzen.herleitung]]
- [[opencivil.durchstanzen.kennwerte]]
- [[opencivil.durchstanzen.kennzahl]]
- [[opencivil.durchstanzen.mit_bewehrung]]
- [[opencivil.durchstanzen.nachweis]]
- [[opencivil.durchstanzen.rotation]]
- [[opencivil.durchstanzen.stelle]]
- [[opencivil.durchstanzen.stufen]]
- [[opencivil.durchstanzen.stufenleisten]]
- [[opencivil.durchstanzen.weg]]
- [[opencivil.einwirkungen.herleitung]]
- [[opencivil.einwirkungen.kombinationen]]
- [[opencivil.einwirkungen.lastwahl]]
- [[opencivil.einwirkungen.werk]]
- [[opencivil.einwirkungen.windherleitung]]
- [[opencivil.erdbeben.ersatzkraft]]
- [[opencivil.erdbeben.kern]]
- [[opencivil.erdbeben.standort]]
- [[opencivil.erddruck.herleitung]]
- [[opencivil.erddruck.werk]]
- [[opencivil.fachwerkmodell.herleitung]]
- [[opencivil.fachwerkmodell.werk]]
- [[opencivil.fundament.ausbildung]]
- [[opencivil.fundament.baugrund]]
- [[opencivil.fundament.bauteil]]
- [[opencivil.fundament.biegung]]
- [[opencivil.fundament.durchstanzen]]
- [[opencivil.fundament.gemeinsam]]
- [[opencivil.fundament.herleitung]]
- [[opencivil.fundament.konstruktiv]]
- [[opencivil.fundament.uebersicht]]
- [[opencivil.geotechnik.ausmitte]]
- [[opencivil.geotechnik.boden]]
- [[opencivil.geotechnik.fundament]]
- [[opencivil.geotechnik.gleiten]]
- [[opencivil.geotechnik.grundbruch]]
- [[opencivil.geotechnik.kippen]]
- [[opencivil.geotechnik.setzung]]
- [[opencivil.geotechnik.tragfaehigkeit]]
- [[opencivil.geotechnik.wasser]]
- [[opencivil.material.basis]]
- [[opencivil.mauerwerk.brand]]
- [[opencivil.mauerwerk.gebrauch]]
- [[opencivil.mauerwerk.herleitung]]
- [[opencivil.mauerwerk.konstruktion]]
- [[opencivil.mauerwerk.nachweise]]
- [[opencivil.mauerwerk.querlast]]
- [[opencivil.mauerwerk.schub]]
- [[opencivil.mauerwerk.uebersicht]]
- [[opencivil.mauerwerk.werk]]
- [[opencivil.nachweis.bauteilnachweis]]
- [[opencivil.nachweis.biegung_normalkraft]]
- [[opencivil.nachweis.duktilitaet]]
- [[opencivil.nachweis.fehlende_bewehrung]]
- [[opencivil.nachweis.gebrauchsebene]]
- [[opencivil.nachweis.groessen]]
- [[opencivil.nachweis.handrechnung]]
- [[opencivil.nachweis.kennzahlen]]
- [[opencivil.nachweis.knicken]]
- [[opencivil.nachweis.konstruktive_regeln]]
- [[opencivil.nachweis.lagennachweis]]
- [[opencivil.nachweis.lastfallnachweis]]
- [[opencivil.nachweis.mindestbewehrung]]
- [[opencivil.nachweis.oertliche_pressung]]
- [[opencivil.nachweis.qa_blechverbund]]
- [[opencivil.nachweis.qa_gebrauch]]
- [[opencivil.nachweis.qa_holz]]
- [[opencivil.nachweis.qa_holz_kennzahlen]]
- [[opencivil.nachweis.qa_holz_stabilitaet]]
- [[opencivil.nachweis.qa_holz_werte]]
- [[opencivil.nachweis.qa_kennzahlen]]
- [[opencivil.nachweis.qa_knicken]]
- [[opencivil.nachweis.qa_schubfluss]]
- [[opencivil.nachweis.qa_stahl]]
- [[opencivil.nachweis.qa_stahl_kennzahlen]]
- [[opencivil.nachweis.qa_stahl_stabilitaet]]
- [[opencivil.nachweis.qa_stahl_werte]]
- [[opencivil.nachweis.qa_verbund]]
- [[opencivil.nachweis.qa_verbund_kennzahlen]]
- [[opencivil.nachweis.qa_verbund_stuetze]]
- [[opencivil.nachweis.qa_verbund_werte]]
- [[opencivil.nachweis.querkraft]]
- [[opencivil.nachweis.querkraft_buegel]]
- [[opencivil.nachweis.querkraft_ohne_buegel]]
- [[opencivil.nachweis.querschnittsloeser]]
- [[opencivil.nachweis.rechenwahl]]
- [[opencivil.nachweis.resistenzlinie]]
- [[opencivil.nachweis.richtungsnachweise]]
- [[opencivil.nachweis.rissgroessen]]
- [[opencivil.nachweis.risskraftnachweis]]
- [[opencivil.nachweis.schiefe_biegung]]
- [[opencivil.nachweis.schubwandnachweis]]
- [[opencivil.nachweis.spannungsbegrenzung]]
- [[opencivil.nachweis.spannungsgrenzen]]
- [[opencivil.nachweis.sproedes_versagen]]
- [[opencivil.nachweis.sproedes_versagen_zug]]
- [[opencivil.nachweis.stabgrenzen]]
- [[opencivil.nachweis.verankerung]]
- [[opencivil.nachweis.verformung]]
- [[opencivil.notizbuch.formelseiten]]
- [[opencivil.pfahl.achse]]
- [[opencivil.pfahl.aussen]]
- [[opencivil.pfahl.innen]]
- [[opencivil.pfahl.innen_quer]]
- [[opencivil.pfahl.pfahl]]
- [[opencivil.pfahl.quer]]
- [[opencivil.pfahl.steifigkeit]]
- [[opencivil.pfahl.uebersicht]]
- [[opencivil.projekt.aufbau.bindung]]
- [[opencivil.querschnitt.analyse]]
- [[opencivil.querschnitt.lagenaufbau]]
- [[opencivil.querschnitt.platte]]
- [[opencivil.querschnitt.spannglieder]]
- [[opencivil.querschnitt.werkstoffe]]
- [[opencivil.querschnitt.werkstoffgesetz]]
- [[opencivil.spannungsanalyse.analysen]]
- [[opencivil.spannungsanalyse.herleitung]]
- [[opencivil.spannungsanalyse.linie]]
- [[opencivil.spannungsanalyse.modul]]
- [[opencivil.spannungsanalyse.platte]]
- [[opencivil.spannungsanalyse.riss]]
- [[opencivil.spannungsanalyse.rissfrei]]
- [[opencivil.spannungsanalyse.schnitt]]
- [[opencivil.stabwerk.art]]
- [[opencivil.stabwerk.herleitung]]
- [[opencivil.stabwerk.rechnung]]
- [[opencivil.stabwerk.stabende]]
- [[opencivil.stabwerk.stabquerschnitt]]
- [[opencivil.stabwerk.stellen]]
- [[opencivil.stuetzmauer.baugrund]]
- [[opencivil.stuetzmauer.bauteil]]
- [[opencivil.stuetzmauer.beton]]
- [[opencivil.stuetzmauer.herleitung]]
- [[opencivil.stuetzmauer.uebersicht]]
- [[opencivil.stuetzmauer.unbewehrt]]
- [[opencivil.verbindungen.arten.ankerplatte]]
- [[opencivil.verbindungen.arten.aussenbleche]]
- [[opencivil.verbindungen.arten.balkenschuh]]
- [[opencivil.verbindungen.arten.betonauflager]]
- [[opencivil.verbindungen.arten.bewehrungsanschluss]]
- [[opencivil.verbindungen.arten.druck]]
- [[opencivil.verbindungen.arten.einspannung]]
- [[opencivil.verbindungen.arten.fahnenblech]]
- [[opencivil.verbindungen.arten.freierknoten]]
- [[opencivil.verbindungen.arten.fuge]]
- [[opencivil.verbindungen.arten.gekreuzt]]
- [[opencivil.verbindungen.arten.genagelt]]
- [[opencivil.verbindungen.arten.holzauflager]]
- [[opencivil.verbindungen.arten.holzende]]
- [[opencivil.verbindungen.arten.holzstuetze]]
- [[opencivil.verbindungen.arten.knotenblech]]
- [[opencivil.verbindungen.arten.koecher]]
- [[opencivil.verbindungen.arten.konsole]]
- [[opencivil.verbindungen.arten.laschenstoss]]
- [[opencivil.verbindungen.arten.lochblech]]
- [[opencivil.verbindungen.arten.mit_bolzen]]
- [[opencivil.verbindungen.arten.nagelstoss]]
- [[opencivil.verbindungen.arten.profilstoss]]
- [[opencivil.verbindungen.arten.rahmenknoten]]
- [[opencivil.verbindungen.arten.rohr]]
- [[opencivil.verbindungen.arten.schlitzblech]]
- [[opencivil.verbindungen.arten.schwelle]]
- [[opencivil.verbindungen.arten.schwellebeton]]
- [[opencivil.verbindungen.arten.stahlauflager]]
- [[opencivil.verbindungen.arten.stahlknoten]]
- [[opencivil.verbindungen.arten.stirnplatte]]
- [[opencivil.verbindungen.arten.stuetzenfuss]]
- [[opencivil.verbindungen.arten.traegerende]]
- [[opencivil.verbindungen.arten.versatz]]
- [[opencivil.verbindungen.arten.vollgewinde]]
- [[opencivil.verbindungen.arten.winkelanschluss]]
- [[opencivil.verbindungen.arten.winkelverbinder]]
- [[opencivil.verbindungen.bauteil]]
- [[opencivil.verbindungen.fusskraefte]]
- [[opencivil.verbindungen.mittel.anker]]
- [[opencivil.verbindungen.mittel.blechknicken]]
- [[opencivil.verbindungen.mittel.holz_an_holz]]
- [[opencivil.verbindungen.mittel.kehlnaht]]
- [[opencivil.verbindungen.mittel.kopfbolzen]]
- [[opencivil.verbindungen.mittel.krafteinleitung]]
- [[opencivil.verbindungen.mittel.nagel]]
- [[opencivil.verbindungen.mittel.schraube]]
- [[opencivil.verbindungen.mittel.stabduebel]]
- [[opencivil.verbindungen.mittel.unterlage]]
- [[opencivil.verbindungen.nachweise]]
- [[opencivil.verbindungen.nachweise_ankerplatte]]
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
- [[opencivil.verbindungen.nachweise_koecher]]
- [[opencivil.verbindungen.nachweise_nagel]]
- [[opencivil.verbindungen.nachweise_rohr]]
- [[opencivil.verbindungen.nachweise_stabwerk]]
- [[opencivil.verbindungen.nachweise_stahlknoten]]
- [[opencivil.verbindungen.nachweise_stoss]]
- [[opencivil.verbindungen.nachweise_versatz]]
- [[opencivil.verbindungen.nachweise_vollgewinde]]
- [[opencivil.verbindungen.uebersicht]]
- [[opencivil.web.loesungsdaten]]
- [[opencivil.web.zeichengeometrie]]
