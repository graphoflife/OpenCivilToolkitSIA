---
erzeugt: b33dee1be773
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/aufbau/__init__.py
> aus der Beschreibung ein Rechenwerk.
> Paket [[opencivil.projekt]] · [Quelltext](../../opencivil/projekt/aufbau/__init__.py)

## VERANTWORTUNG

[[opencivil.projekt.aufbau#aufbauen|aufbauen]] macht aus einem [[opencivil.projekt.projekt#Projekt|Projekt]] Baustoffe, Querschnitte,
Nachweise, Balkensysteme und Decken und meldet sie in einem [[opencivil.core.rechenwerk#Rechenwerk|Rechenwerk]] an.
Heraus kommt ein [[opencivil.projekt.aufbau.kern#Aufbau|Aufbau]] – das Werk samt allen Nachweisobjekten und
Systemen, nach Bauteil und Art abgelegt, damit Schnittstelle,
Zwischenspeicher und Bewehrungssuche sie wiederfinden.

Die Beschreibung selbst rechnet nichts; hier wird sie zum ersten Mal
Rechnung. Darum stehen auch die Pruefungen hier, die erst beim Bauen
auffallen koennen – ein Verweis auf ein geloeschtes Material, eine Platte
ohne Bewehrung.


## DIE BAUTEILARTEN

Platte, Querschnittsanalyse, Schnee und Wind, 2D- und 3D-Balkensystem, Balkensystem analytisch,
Decke, Durchstanzen, Fachwerkmodell, Verbindung, Mauerwerk, Grundbruch, Setzung, Einzel- und Streifenfundament, Pfahl, Böschung,
Erddruck, Stützmauer und Erdbeben haben je einen Steckbrief
([[opencivil.projekt.aufbau#Bauteilart|Bauteilart]]) in [[opencivil.projekt.aufbau#Konstanten|BAUTEILE]] – Liste in der Datei, Klasse der
Eintraege, Vorsilbe der Kennungen, Namensraum, Baufunktion, die Felder ihrer
Nachweise. Wer alle Bauteile durchgeht, geht diese Liste durch, auch der
Bericht. Gebaut wird je Eintrag ein
[[opencivil.projekt.aufbau.kern#Bauteil|Bauteil]], das seine Nachweise, Ziele und Bezuege selbst fuehrt.

Was Bericht und Oberflaeche je Art brauchen, kennt der Kern nicht; es steht
in ihren Schichten, je an einer Stelle: was ueber der Nachweistabelle steht
([[opencivil.bericht.zusammenfassung#Konstanten|ANGABEN]]), was gezeichnet wird
([[opencivil.web.zeichendaten#Konstanten|ZEICHNUNGEN]]), in der Oberflaeche ihr
Eintrag in arten.js und ihre Zeile in apps.js mit Editor und Karten. Fehlt
eine neue Art dort, meldet es sich – beim Laden oder in
tests/test_bauteilarten.py; ihre Vorlage im Katalog entsteht von selbst.


## WO WAS STEHT

Hier der Steckbrief, die Liste der Arten und [[opencivil.projekt.aufbau#aufbauen|aufbauen]], das sie
durchgeht. Je Art ein Modul mit ihrer Baufunktion `bauen`
([[opencivil.projekt.aufbau.platte|platte]],
[[opencivil.projekt.aufbau.querschnittsanalyse|querschnittsanalyse]],
[[opencivil.projekt.aufbau.schnee_wind|schnee_wind]],
[[opencivil.projekt.aufbau.balkensystem|balkensystem]],
[[opencivil.projekt.aufbau.balkensystem3d|balkensystem3d]],
[[opencivil.projekt.aufbau.balkensystem_analytisch|balkensystem_analytisch]],
[[opencivil.projekt.aufbau.decke|decke]],
[[opencivil.projekt.aufbau.durchstanzen|durchstanzen]],
[[opencivil.projekt.aufbau.fachwerkmodell|fachwerkmodell]],
[[opencivil.projekt.aufbau.verbindung|verbindung]],
[[opencivil.projekt.aufbau.mauerwerk|mauerwerk]],
[[opencivil.projekt.aufbau.grundbruch|grundbruch]],
[[opencivil.projekt.aufbau.setzung|setzung]],
[[opencivil.projekt.aufbau.fundament|fundament]],
[[opencivil.projekt.aufbau.pfahl|pfahl]],
[[opencivil.projekt.aufbau.boeschung|boeschung]],
[[opencivil.projekt.aufbau.erddruck|erddruck]],
[[opencivil.projekt.aufbau.stuetzmauer|stuetzmauer]],
[[opencivil.projekt.aufbau.erdbeben|erdbeben]]); was mehr als eine braucht, im
Kern ([[opencivil.projekt.aufbau.kern|kern]]): der Aufbau, das Bauteil, die
Baustoffe, die Stahlspannungen und der Knickfall. Bis 2026-10-17 stand alles
in einer Datei von ueber tausend Zeilen.

## Module

- [[opencivil.projekt.aufbau.aus_schnee_wind]] – die Lasten eines Bauteils aus Schnee, Wind und Nutzung.
- [[opencivil.projekt.aufbau.aus_system]] – die Lastfaelle einer Querschnittsanalyse aus einem Balkensystem.
- [[opencivil.projekt.aufbau.balkensystem]] – ein Balkensystem wird Rechnung.
- [[opencivil.projekt.aufbau.balkensystem3d]] – ein 3D-Balkensystem wird Rechnung.
- [[opencivil.projekt.aufbau.balkensystem_analytisch]] – ein Balkensystem in Zeichen wird Rechnung.
- [[opencivil.projekt.aufbau.bindung]] – was Fundamente und Stützmauer teilen, die Grundbruch und Setzung binden.
- [[opencivil.projekt.aufbau.boeschung]] – eine Böschung wird Rechnung.
- [[opencivil.projekt.aufbau.decke]] – eine Decke wird Rechnung.
- [[opencivil.projekt.aufbau.durchstanzen]] – eine Durchstanzstelle wird Rechnung.
- [[opencivil.projekt.aufbau.erdbeben]] – ein Gebaeude im Erdbeben wird Rechnung.
- [[opencivil.projekt.aufbau.erddruck]] – der Erddruck auf eine Wand wird Rechnung.
- [[opencivil.projekt.aufbau.fachwerkmodell]] – ein Fachwerkmodell wird Rechnung.
- [[opencivil.projekt.aufbau.faelle]] – was Balkensystem, Decke und Wand an Faellen gleich pruefen und bilden.
- [[opencivil.projekt.aufbau.fundament]] – ein Einzel- oder Streifenfundament wird Rechnung.
- [[opencivil.projekt.aufbau.grundbruch]] – ein Fundament wird Rechnung.
- [[opencivil.projekt.aufbau.kern]] – was alle Bauteilarten beim Bauen teilen.
- [[opencivil.projekt.aufbau.mauerwerk]] – eine Mauerwerkswand wird Rechnung.
- [[opencivil.projekt.aufbau.pfahl]] – ein Pfahl wird Rechnung.
- [[opencivil.projekt.aufbau.platte]] – eine Platte wird Rechnung.
- [[opencivil.projekt.aufbau.querschnittsanalyse]] – ein gezeichneter Querschnitt wird Rechnung.
- [[opencivil.projekt.aufbau.schnee_wind]] – ein Gebäude mit Schnee und Wind wird Rechnung.
- [[opencivil.projekt.aufbau.setzung]] – eine Setzungsberechnung wird Rechnung.
- [[opencivil.projekt.aufbau.stahlknoten]] – die Verbindungen an einem Stahlknoten, schon gebaut.
- [[opencivil.projekt.aufbau.stuetzmauer]] – eine Stützmauer wird Rechnung.
- [[opencivil.projekt.aufbau.systemkombinationen]] – die Kombinationen eines Balkensystems für ein anderes Bauteil.
- [[opencivil.projekt.aufbau.verbindung]] – eine Verbindung wird Rechnung.
- [[opencivil.projekt.aufbau.vom_knoten]] – die Kombinationen eines Stützenfusses aus dem Stahlknoten über ihm.
- [[opencivil.projekt.aufbau.von_stabenden]] – die Kombinationen einer Verbindung aus einem Balkensystem.
- [[opencivil.projekt.aufbau.zeichnung]] – was die Zeichnungen in der Ebene gleich lesen.

## Inhalt

### aufbauen

```python
def aufbauen(projekt: 'Projekt', *, schnell: bool=False, vorrat: Optional[Befundquelle]=None, gescheitert: Mapping[str, ProjektFehler]=MappingProxyType({})) -> Aufbau
```

Baut aus der Beschreibung ein vollstaendiges Rechenwerk.

Wirft [[opencivil.projekt.meldung#ProjektFehler|ProjektFehler]], wenn die Form
der Beschreibung nicht stimmt oder was alle teilen – zwei Materialien
mit demselben Namen. Was nur ein Material oder ein Bauteil betrifft,
haelt nur dieses an ([[opencivil.projekt.aufbau.kern#Aufbau.unfertig|Aufbau.unfertig]]): ein Wert, den der Kern
abweist, ein Verweis auf ein Material, das es nicht mehr gibt oder das
selbst nicht rechnet, alles, was beim Bauen eines Bauteils scheitert
(Benutzer, 2026-11-19: der Rest rechnet weiter).

Mit `schnell` lassen Nachweise teure Nebenrechnungen weg, die das
Urteil nicht aendern – die Suche nach der Knickgrenzkraft und die
genaue Resistenzlinie –, und ganz stille Nachweise entstehen gar
nicht erst. Gedacht fuer das Bewehrungswerkzeug, das hundertfach
rechnet und nur wissen muss, ob es aufgeht. Fuer eine Herleitung ist
das nichts: dort soll die Zahl stehen, die auch in der Tabelle steht.

Mit `vorrat` nimmt er Befunde, die ein frueherer Aufbau gerechnet hat
([[opencivil.projekt.aufbau.kern#Aufbau|Aufbau.vorrat]]) – der Dienst merkt sie sich zwischen zwei
Anfragen. `gescheitert` sind die Bauteile, deren Rechnung in einem
frueheren Aufbau abbrach, je Kennung mit dem Grund: sie gelten wie eines,
dem etwas fehlt, und wer auf sie zeigt, hoert davon
([[opencivil.web.speicher#Lauf.ohne_gescheiterte|ohne_gescheiterte]]).

Bricht schon das Bauen ab, haelt auch das nur dieses Bauteil an
([[opencivil.projekt.meldung#abbruch|abbruch]]) – ausser im schnellen
Aufbau: die Bewehrungssuche soll einen Fehler des Programms nicht fuer
ein Nein halten.

### _worauf_sie_zeigen_zuerst

```python
def _worauf_sie_zeigen_zuerst(eintraege: Sequence[Any]) -> List[Any]
```

Die Einträge einer Liste, jeder nach denen derselben Liste, auf die er
zeigt – ein Stahlknoten nach seinen Verbindungen –, sonst in ihrer Folge.

### _raum

```python
def _raum(art: 'Bauteilart', eintrag: Any) -> str
```

Der Namensraum eines Bauteils: «querschnittsanalyse.a1».

### _gebundene_raeume

```python
def _gebundene_raeume(eintrag: Any, aufbau: Aufbau) -> List[str]
```

Die Namensraeume der Eintraege, die `eintrag` bindet, wie der Aufbau sie fand.

### _vorab_pruefen

```python
def _vorab_pruefen(eintrag: Any, wo: str, aufbau: Aufbau, sandboxen: Dict[str, Any]) -> None
```

Was ein Bauteil aufhaelt, bevor es gebaut wird: ein Material, das selbst
nicht rechnet, ein Wert, den der Kern abweist
([[opencivil.projekt.lesen#inhalt_pruefen|inhalt_pruefen]]), und der Querschnitt
einer Sandbox (`sandboxen`, je Kennung der Eintrag) in einem Bauteil, das
selbst keine ist: die Sandbox beginnt nach jedem Laden der Seite neu,
und das Bauteil rechnete dann still mit anderem. Ein Verweis auf ein
Material, das es nicht mehr gibt, meldet sich beim Bauen, mit dem, was
darauf zeigt ([[opencivil.projekt.aufbau.kern#material|material]]).

Bis 2026-11-19 hielt jedes davon das ganze Projekt an – auch einen
Verweis ins Leere erreichte die Bedienung: der Beton eines Pfahls, der
als Mikropfahl keinen braucht und darum loeschen liess.

### Bauteilart

```python
@dataclass(frozen=True)
class Bauteilart
```

Der Steckbrief einer Bauteilart: was der Kern ausserhalb ihres Eintrags
und ihrer Baufunktion von ihr wissen muss. Eine neue Art kommt in
[[opencivil.projekt.aufbau#Konstanten|BAUTEILE]] dazu – und in die Verzeichnisse von Bericht und
Oberflaeche, siehe Dateikopf.

- `name: str` – Wie sie im Aufbau, im Bericht und in der Oberflaeche heisst: `platte`.
- `liste: str` – Ihre Liste im [[opencivil.projekt.projekt#Projekt|Projekt]] und in der Datei: `querschnitte`.
- `eintrag: type` – Die Klasse ihrer Eintraege – sie liest einen Eintrag aus der Datei.
- `vorsilbe: str` – Womit ihre Kennungen beginnen: `q` fuer q1, q2 ...
- `raum: str` – Womit ihre Namensraeume beginnen: `querschnitt` fuer querschnitt.q1.
- `bereich: str` – Wie ihr Abschnitt in der Formelsammlung heisst.
- `bauen: Callable[['Bauteilart', Any, Aufbau], Bauteil]` – Aus dem Eintrag das Bauteil – Objekt und Nachweise, angemeldet im Werk. Wo es nichts zu rechnen gibt, wirft sie einen [[opencivil.projekt.meldung#ProjektFehler|ProjektFehler]] mit dem Grund: eine Querschnittsanalyse, in der noch nichts gezeichnet ist. Bis 2026-11-20 gaben drei Baufunktionen dafuer `None` zurueck.
- `danach: Optional[Callable[['Bauteilart', Any, Bauteil, Aufbau], None]] = None` – Was sie baut, wenn alle Bauteile gebaut sind – oder nichts. Die Querschnittsanalyse baut hier ihre Nachweise: ein Balkensystem liest ihre Werte, und ihre Lastfaelle koennen aus ihm kommen ([[opencivil.projekt.aufbau.querschnittsanalyse#danach|danach]]). Wirft sie einen [[opencivil.projekt.meldung#ProjektFehler|ProjektFehler]], rechnet das Bauteil nicht, wie beim Bauen.
- `felder: Tuple[str, ...] = ()` – Die Felder des [[opencivil.projekt.aufbau.kern#Aufbau|Aufbau]], in denen ihre Nachweise stehen, in der Folge ihrer Herleitung: so rechnet ein Bauteil seine Nachweise ([[opencivil.projekt.aufbau.kern#Bauteil|Bauteil.nachweise]]), so stehen sie in Herleitung und Bericht. Jedes Feld gehoert einer Art, und jeder Nachweis darin traegt `d_ausnutzung`. Wer keine eigenen Nachweise fuehrt – Balkensystem, Decke, Fachwerkmodell –, hat keine. Bis 2026-12-10 standen alle Felder in einer Liste im Aufbau, die Felder jeder neuen App hinten angehaengt; der Bericht folgte dieser Liste statt dem Baum.


## Konstanten

- `PLATTE = Bauteilart('platte', 'querschnitte', QuerschnittEintrag, 'q', 'quersc…`
- `ANALYSE = Bauteilart('querschnittsanalyse', 'querschnittsanalysen', Querschnitt…`
- `SCHNEE_WIND = Bauteilart('schnee_wind', 'schnee_wind', SchneeWindEintrag, 'v', 'sch…` – Die Kennungen v1, v2 ...: «s» tragen schon die Betonstaehle und «w» die Setzungen – v wie Verwehung. Sie führt keine Nachweise: ihre Lasten stehen als Kennzahlen unter ihr.
- `BALKENSYSTEM = Bauteilart('balkensystem', 'balkensysteme', BalkensystemEintrag, 'r',…`
- `BALKENSYSTEM3D = Bauteilart('balkensystem3d', 'balkensysteme3d', Balkensystem3dEintrag…` – Die Kennungen u1, u2 ...: «r» tragen die Rahmen in der Ebene.
- `BALKENSYSTEM_ANALYTISCH = Bauteilart('balkensystem_analytisch', 'balkensysteme_analytisch', Bal…` – Die Kennungen y1, y2 ...: «a» tragen die Analysen – y, die Unbekannte einer Gleichung. Ihr Abschnitt heisst wie ihr Titel in der Seite, eine Vorlage: die Sperrklinke der Sprachen zaehlt keinen neuen deutschen Text.
- `DECKE = Bauteilart('decke', 'decken', DeckeEintrag, 'e', 'decke', 'Decken', d…` – Die Kennungen e1, e2 ...: «d» tragen schon die Durchstanzstellen.
- `GRUNDBRUCH = Bauteilart('grundbruch', 'grundbrueche', GrundbruchEintrag, 'g', 'gru…`
- `SETZUNG = Bauteilart('setzung', 'setzungen', SetzungEintrag, 'w', 'setzung', 'S…` – Die Kennungen w1, w2 ...: «s» tragen schon die Betonstaehle.
- `DURCHSTANZEN = Bauteilart('durchstanzen', 'durchstanzstellen', DurchstanzEintrag, 'd…`
- `FACHWERKMODELL = Bauteilart('fachwerkmodell', 'fachwerkmodelle', FachwerkmodellEintrag…` – Die Kennungen f1, f2 ...: die Fluessigkeiten tragen «fl», das verwechselt sich nicht.
- `VERBINDUNG = Bauteilart('verbindung', 'verbindungen', VerbindungEintrag, 'j', 'ver…` – Die Kennungen j1, j2 ...: «v» trägt schon Schnee und Wind – j wie Joint.
- `MAUERWERK = Bauteilart('mauerwerk', 'mauerwerke', MauerwerkEintrag, 'm', 'mauerwe…` – Die Kennungen m1, m2 ...: die Mauerwerke unter den Materialien tragen «mw», das verwechselt sich nicht ([[opencivil.projekt.netz#nummer|nummer]]).
- `EINZELFUNDAMENT = Bauteilart('einzelfundament', 'einzelfundamente', EinzelfundamentEint…` – Die Kennungen i1, i2 ...: «e» tragen die Decken, «f» die Fachwerkmodelle – i aus «Einzel». Ihr Abschnitt heisst wie ihr Titel in der Seite, eine Vorlage.
- `STREIFENFUNDAMENT = Bauteilart('streifenfundament', 'streifenfundamente', Streifenfundame…` – Die Kennungen l1, l2 ...: «s» tragen die Betonstaehle – l wie Linie, die Wand darauf.
- `PFAHL = Bauteilart('pfahl', 'pfaehle', PfahlEintrag, 't', 'pfahl', 'Pfähle', …` – Die Kennungen t1, t2 ...: «p» tragen schon die Skripte.
- `BOESCHUNG = Bauteilart('boeschung', 'boeschungen', BoeschungEintrag, 'n', 'boesch…` – Die Kennungen n1, n2 ...: «b» tragen schon die Betone – n wie Neigung.
- `ERDDRUCK = Bauteilart('erddruck', 'erddruecke', ErddruckEintrag, 'k', 'erddruck'…` – Die Kennungen k1, k2 ...: «e» tragen schon die Decken und «w» die Setzungen – k wie Keil. Ihr Abschnitt heisst wie ihr Titel in der Seite, eine Vorlage. Sie führt keine Nachweise: ihre Bemessungswerte stehen als Kennzahlen unter ihr.
- `STUETZMAUER = Bauteilart('stuetzmauer', 'stuetzmauern', StuetzmauerEintrag, 'z', 's…` – Die Kennungen z1, z2 ...: «s» tragen schon die Betonstaehle – z wie Zurückhalten.
- `ERDBEBEN = Bauteilart('erdbeben', 'erdbeben', ErdbebenEintrag, 'h', 'erdbeben', …` – Die Kennungen h1, h2 ...: «e» tragen schon die Decken – h wie Haus.
- `BAUTEILE = (PLATTE, ANALYSE, SCHNEE_WIND, BALKENSYSTEM, BALKENSYSTEM3D, BALKENSY…` – Die Bauteilarten, in der Reihenfolge von Baum, Bericht und Rechnung – ein Balkensystem liest Werte der Platten und Analysen, also kommt es nach ihnen, das Erdbeben ebenso; die Nachweise einer Analyse koennen Stellen eines Balkensystems lesen, darum baut sie sie im zweiten Gang ([[opencivil.projekt.aufbau#Bauteilart|Bauteilart.danach]]). Eine Verbindung kann Stabenden eines Balkensystems lesen und kommt nach ihnen. Decke, Durchstanzen, Fachwerkmodell, Mauerwerk, Grundbruch, Setzung, Pfahl, Böschung und Erddruck lesen nichts von den anderen, Schnee und Wind auch nicht – sie stehen vor den Tragwerken, die ihre Lasten tragen. Ein Fundament und eine Stützmauer binden einen Grundbruch und Setzungen; sie stehen gleich hinter ihnen ([[opencivil.projekt.aufbau.bindung|bindung]]), nach den freien. Wer alle Bauteile durchgeht (Lesen, Kennungen, Aufbau, Zwischenspeicher, Erkennen einer Datei), geht diese Liste durch.

## Braucht

- [[opencivil.core.rechenwerk]]
- [[opencivil.core.sprache]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.balkensystem3d]]
- [[opencivil.projekt.aufbau.balkensystem_analytisch]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.aufbau.decke]]
- [[opencivil.projekt.aufbau.durchstanzen]]
- [[opencivil.projekt.aufbau.erdbeben]]
- [[opencivil.projekt.aufbau.erddruck]]
- [[opencivil.projekt.aufbau.fachwerkmodell]]
- [[opencivil.projekt.aufbau.fundament]]
- [[opencivil.projekt.aufbau.grundbruch]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.mauerwerk]]
- [[opencivil.projekt.aufbau.pfahl]]
- [[opencivil.projekt.aufbau.platte]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]
- [[opencivil.projekt.aufbau.schnee_wind]]
- [[opencivil.projekt.aufbau.setzung]]
- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.durchstanzen]]
- [[opencivil.projekt.erdbeben]]
- [[opencivil.projekt.erddruck]]
- [[opencivil.projekt.fachwerkmodell]]
- [[opencivil.projekt.fundament]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.lesen]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.projekt.platte]]
- [[opencivil.projekt.projekt]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.schnee_wind]]
- [[opencivil.projekt.setzung]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.projekt.verbindung]]

## Gebraucht von

- [[opencivil.mcp.server]]
- [[opencivil.mcp.sitzung]]
- [[opencivil.notizbuch.formelseiten]]
- [[opencivil.projekt]]
- [[opencivil.projekt.aufbau.balkensystem]]
- [[opencivil.projekt.aufbau.balkensystem3d]]
- [[opencivil.projekt.aufbau.balkensystem_analytisch]]
- [[opencivil.projekt.aufbau.bindung]]
- [[opencivil.projekt.aufbau.boeschung]]
- [[opencivil.projekt.aufbau.decke]]
- [[opencivil.projekt.aufbau.durchstanzen]]
- [[opencivil.projekt.aufbau.erdbeben]]
- [[opencivil.projekt.aufbau.erddruck]]
- [[opencivil.projekt.aufbau.fachwerkmodell]]
- [[opencivil.projekt.aufbau.fundament]]
- [[opencivil.projekt.aufbau.grundbruch]]
- [[opencivil.projekt.aufbau.kern]]
- [[opencivil.projekt.aufbau.mauerwerk]]
- [[opencivil.projekt.aufbau.pfahl]]
- [[opencivil.projekt.aufbau.platte]]
- [[opencivil.projekt.aufbau.querschnittsanalyse]]
- [[opencivil.projekt.aufbau.schnee_wind]]
- [[opencivil.projekt.aufbau.setzung]]
- [[opencivil.projekt.aufbau.stuetzmauer]]
- [[opencivil.projekt.aufbau.verbindung]]
- [[opencivil.projekt.mappe]]
- [[opencivil.projekt.projekt]]
- [[opencivil.web.systemkatalog]]
- [[opencivil.web.zeichendaten]]
