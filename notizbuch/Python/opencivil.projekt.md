---
erzeugt: 769952c352fe
art: modul
tags: [modul]
---
> [!abstract] opencivil/projekt/__init__.py
> Serialisierbare Beschreibung eines ganzen Projekts.
> Paket [[opencivil]] · [Quelltext](../../opencivil/projekt/__init__.py)

## VERANTWORTUNG

Eine Oberflaeche braucht Materialien und Querschnitte als Daten: etwas, das sich
als JSON speichern, im Browser bearbeiten und wieder zu einem [[opencivil.core.rechenwerk#Rechenwerk|Rechenwerk]]
zusammenbauen laesst. Genau das ist ein [[opencivil.projekt.projekt#Projekt|Projekt]] – eine reine
Beschreibung ohne Rechenlogik.


## AUFTEILUNG

Frueher eine Datei mit knapp zweitausend Zeilen und drei Aufgaben. Jetzt je
Aufgabe ein Modul:

```
meldung.py     was nicht stimmt, und wo: der Fehler und wie ein Ort heisst
felder.py      was an einem Feld steht: Typ, Wahl, Bereich, Vorgabe
feldkatalog.py die Felder fuer Masken, Zugang und Datenfassung
lesen.py       wie eine Datei gelesen und jedes Feld geprueft wird --
               ein Leser fuer alle Eintraege
eintraege.py   die Teile: Material, Lagen, Buegel, Lastfaelle
platte.py      eine Platte mit ihren vier Lagen und allen Schaltern
querschnittsanalyse.py
               ein gezeichneter Querschnitt: Polygone, Bewehrung,
               Schubwaende, Lastfaelle
schnee_wind.py ein Gebäude an seinem Ort: Meereshöhe, Dach und
               Höhensprung, für seine Lasten aus Schnee
balkensystem.py
               ein ebener Rahmen: Knoten, Linien als Staebe und
               Linienlager, Lager, Lasten, Lastfaelle, Kombinationen
durchstanzen.py
               eine Stütze oder Wand in einer Platte: Platte,
               Biegebewehrung, gestützte Fläche, Einwirkung, Aussparungen
fachwerkmodell.py
               eine Scheibe aus Umrissen und Löchern, mit Lagern und
               Punktlasten, für ihr Fachwerkmodell
mauerwerk.py   eine Wand aus Mauerwerk in der Ansicht: Umriss, Türen und
               Fenster mit Stürzen, Dicke, Ränder
grundbruch.py  ein Flachfundament: Boden, Masse, Gelaende, Grundwasser
               und Einwirkungen fuer Grundbruch und Gleiten
setzung.py     ein Flachfundament auf geschichtetem Baugrund: Pressungen
               aus Wieder- und Erstbelastung, Schichten mit M_E-Werten
pfahl.py       ein Einzelpfahl: Art, Masse, Querschnitt, Schichten,
               Grundwasser, Grundlage des äusseren Widerstands, Kombinationen
boeschung.py   eine Böschung im Schnitt: Schichten als Linien ihrer
               Oberkante mit ihrem Boden, Grundwasserspiegel
erddruck.py    eine Wand mit dem Boden dahinter: Höhe und Neigung,
               Gelände mit Auflast, Schichten mit ihrem Boden,
               Grundwasser, Art des Erddrucks und Beiwerte
stuetzmauer.py eine Winkelstützmauer: Form, Gelände mit Auflast, Schichten
               mit ihrem Boden, Grundwasser, Last am Kopf und Beiwerte
verbindung.py  eine Verbindung: ihre Art mit deren Massen, die Profile
               oder das Holz, Schrauben oder Stabdübel, der Fuss auf
               Beton, Kombinationen
erdbeben.py    ein Gebaeude im Erdbeben: Standort, Verhaltensbeiwerte,
               Geschosse, jedes mit seinem Kern aus einer
               Querschnittsanalyse
netz.py        Knoten mit Kennungen, fuer beide Zeichnungen
skript.py      ein Python-Skript der App «Python»: gespeichert, nicht
               gerechnet
projekt.py     das Ganze: Zugriff, Rechnen ohne Oberflaeche, Pruefung,
               Speichern, das Beispiel
mappe.py       mehrere Projekte in einer Datei, jedes mit eigenem Namen
aufbau/        aus der Beschreibung ein Rechenwerk: der Kern und je
               Bauteilart ein Modul
```

Die Abhaengigkeit laeuft in eine Richtung: meldung, felder \<- lesen \<-
eintraege \<- platte \<- aufbau \<- projekt \<- mappe. Wer von aussen kommt,
importiert aus dem Paket, nicht aus den Modulen: ``from opencivil.projekt
import Projekt``.


## NORMSORTE ODER EIGENES MATERIAL

Ein Material ist entweder eine Normsorte nach SIA oder ein eigenes. Die
Normsorte traegt die Sortenbezeichnung und bleibt, wie sie ist: steht 'C30/37'
auf einem Bauteil, sind die Kennwerte die der Norm. Wer abweichen will, legt
ein eigenes Material an ([[opencivil.projekt.projekt#Projekt|Projekt.eigener_beton]],
[[opencivil.projekt.projekt#Projekt|Projekt.eigener_stahl]]), mit einer Sorte als Vorlage; es heisst BE1,
BE2 ... oder S1 ... So kann keine abgeaenderte Festigkeit unter dem
Deckmantel einer Normbezeichnung im Bericht landen.


## EINHEITEN IN DER BESCHREIBUNG

Alle Zahlen stehen in der Anzeige-Einheit des jeweiligen Kennwerts (mm, N/mm^2,
kNm, ...) – also so, wie der Benutzer sie eintippt. Die Umrechnung in SI
geschieht erst beim Aufbau, ueber die [[opencivil.core.einheiten#Groesse|Groesse]].

## Module

- [[opencivil.projekt.artteil]] – was die Masse jeder Art einer Verbindung gemeinsam haben.
- [[opencivil.projekt.aufbau]] – aus der Beschreibung ein Rechenwerk.
- [[opencivil.projekt.aus_schnee_wind]] – eine Last, die aus der App «Schnee und Wind» oder aus der Nutzung kommt.
- [[opencivil.projekt.aus_system]] – was ein Bauteil aus einem Balkensystem nimmt.
- [[opencivil.projekt.balkensystem]] – ein 2D-Balkensystem, wie die Oberflaeche es beschreibt.
- [[opencivil.projekt.balkensystem3d]] – ein 3D-Balkensystem, wie die Oberflaeche es beschreibt.
- [[opencivil.projekt.balkensystem_analytisch]] – ein Balkensystem in Zeichen, wie die Oberflaeche es beschreibt.
- [[opencivil.projekt.baukasten]] – Projekte in Python bauen, ohne Oberflaeche.
- [[opencivil.projekt.beispiele]] – die Prüfprojekte: das Beispiel und «Jeder Nachweis».
- [[opencivil.projekt.beispiele_analysen]] – die gezeichneten Querschnitte des Pruefprojekts.
- [[opencivil.projekt.beispiele_boeschung]] – die Böschungen des Prüfprojekts.
- [[opencivil.projekt.beispiele_einfach]] – was nur die Sandbox lädt.
- [[opencivil.projekt.beispiele_fundament]] – die Fundamente des Prüfprojekts.
- [[opencivil.projekt.beispiele_mauerwerk]] – die Wände des Prüfprojekts.
- [[opencivil.projekt.beispiele_stuetzmauer]] – die Stützmauern des Prüfprojekts.
- [[opencivil.projekt.beispiele_verbindung]] – die Verbindungen des Prüfprojekts.
- [[opencivil.projekt.beispiele_verbund]] – die Querschnitte im Verbund des Pruefprojekts.
- [[opencivil.projekt.beispielsammlung]] – Beispiele zum Laden in die Sandbox.
- [[opencivil.projekt.blechdecken]] – eine Blechverbunddecke, wie die Oberflaeche sie beschreibt.
- [[opencivil.projekt.boden]] – welcher Boden traegt und wie, wie die Oberflaeche es beschreibt.
- [[opencivil.projekt.boeschung]] – eine Böschung, wie die Oberfläche sie beschreibt.
- [[opencivil.projekt.datei]] – eine Projektdatei auf der Platte.
- [[opencivil.projekt.datenfassung]] – in welcher Form eine Datei gespeichert ist, und wie eine aeltere in die heutige kommt.
- [[opencivil.projekt.decke]] – eine Stahlbetondecke, wie die Oberflaeche sie beschreibt.
- [[opencivil.projekt.durchstanzen]] – ein Durchstanznachweis, wie die Oberflaeche ihn beschreibt.
- [[opencivil.projekt.eintraege]] – die Teile einer Projektbeschreibung.
- [[opencivil.projekt.einwirkungen]] – Lastfälle mit ihrer Einwirkung, und Kombinationen, die sich daraus bilden.
- [[opencivil.projekt.erdbeben]] – ein Gebaeude im Erdbeben, wie die Oberflaeche es beschreibt.
- [[opencivil.projekt.erddruck]] – der Erddruck auf eine Wand, wie die Oberfläche ihn beschreibt.
- [[opencivil.projekt.fachwerkmodell]] – ein Fachwerkmodell, wie die Oberfläche es beschreibt.
- [[opencivil.projekt.faelle]] – Lastfaelle und Kombinationen eines Bauteils.
- [[opencivil.projekt.fallnamen]] – Die Namen der Faelle eines Bauteils – je Liste verschieden, auch als Kennung.
- [[opencivil.projekt.felder]] – was an einem Feld einer Beschreibung steht.
- [[opencivil.projekt.feldkatalog]] – die Felder, wie Masken, Zugang und Datenfassung sie sehen.
- [[opencivil.projekt.fundament]] – Einzel- und Streifenfundamente, wie die Oberflaeche sie beschreibt.
- [[opencivil.projekt.grundbruch]] – ein Grundbruchnachweis, wie die Oberflaeche ihn beschreibt.
- [[opencivil.projekt.lesen]] – was in einer Projektdatei stehen darf, und wie es gelesen wird.
- [[opencivil.projekt.mappe]] – mehrere Projekte in einer Datei.
- [[opencivil.projekt.materialfelder]] – die Felder, die auf ein Material des Projekts zeigen.
- [[opencivil.projekt.mauerwerk]] – eine Mauerwerkswand, wie die Oberfläche sie beschreibt.
- [[opencivil.projekt.meldung]] – was an einer Beschreibung nicht stimmt, und wo.
- [[opencivil.projekt.namen]] – wie ein neuer Eintrag und eine Kopie heissen.
- [[opencivil.projekt.netz]] – Knoten mit Kennungen, und wie neue dazukommen.
- [[opencivil.projekt.pfahl]] – ein Einzelpfahl, wie die Oberflaeche ihn beschreibt.
- [[opencivil.projekt.platte]] – eine Platte, wie die Oberflaeche sie beschreibt.
- [[opencivil.projekt.profile]] – ein Stahlprofil, wie die Oberflaeche es beschreibt.
- [[opencivil.projekt.projekt]] – das Projekt als Ganzes.
- [[opencivil.projekt.qa_elemente]] – die Elemente einer Querschnittsanalyse, wie der Kern sie sieht.
- [[opencivil.projekt.qa_lastfaelle]] – die Lastfaelle einer Querschnittsanalyse und die Spalten ihrer Maske.
- [[opencivil.projekt.querschnittsanalyse]] – ein gezeichneter Querschnitt, wie die Oberflaeche ihn beschreibt.
- [[opencivil.projekt.schnee_wind]] – ein Gebäude für Schnee und Wind, wie die Oberfläche es beschreibt.
- [[opencivil.projekt.schubfluss]] – Schnitte und Lastfaelle des Schubflusses, wie beschrieben.
- [[opencivil.projekt.setzung]] – eine Setzungsberechnung, wie die Oberflaeche sie beschreibt.
- [[opencivil.projekt.skript]] – ein Python-Skript der App «Python», wie es
- [[opencivil.projekt.spannglieder]] – ein Spannglied, wie die Oberflaeche es beschreibt.
- [[opencivil.projekt.stabilitaet]] – ein Fall von Knicken und Kippen, wie die Oberflaeche ihn beschreibt.
- [[opencivil.projekt.staebe]] – der Baukasten eines Stabwerks, eben und im Raum.
- [[opencivil.projekt.stuetzmauer]] – eine Stützmauer, wie die Oberfläche sie beschreibt.
- [[opencivil.projekt.uebergang_boden]] – der Uebergang 3 → 4: der Boden wird ein Material.
- [[opencivil.projekt.verbindung]] – Verbindungen, wie die Oberflaeche sie beschreibt.
- [[opencivil.projekt.verbindung_beton]] – Beton an Beton, wie die Oberfläche ihn beschreibt.
- [[opencivil.projekt.verbindung_frei]] – ein selbst zusammengesetzter Stahlknoten, wie die Oberfläche ihn beschreibt.
- [[opencivil.projekt.verbindung_fuss]] – der Fuss einer Stahlstütze und ein Stahlträger auf Beton, wie die Oberfläche ihn beschreibt.
- [[opencivil.projekt.verbindung_holz]] – die Verbindungen im Holz, wie die Oberfläche sie beschreibt.
- [[opencivil.projekt.verbindung_holz_beton]] – ein Holz auf Beton, wie die Oberfläche es beschreibt.
- [[opencivil.projekt.verbindung_stahl]] – biegesteife Stahlverbindungen, wie die Oberfläche sie beschreibt.

## Braucht

- [[opencivil.projekt.aufbau]]
- [[opencivil.projekt.balkensystem]]
- [[opencivil.projekt.balkensystem3d]]
- [[opencivil.projekt.balkensystem_analytisch]]
- [[opencivil.projekt.boeschung]]
- [[opencivil.projekt.decke]]
- [[opencivil.projekt.durchstanzen]]
- [[opencivil.projekt.eintraege]]
- [[opencivil.projekt.einwirkungen]]
- [[opencivil.projekt.erdbeben]]
- [[opencivil.projekt.erddruck]]
- [[opencivil.projekt.fachwerkmodell]]
- [[opencivil.projekt.faelle]]
- [[opencivil.projekt.grundbruch]]
- [[opencivil.projekt.mappe]]
- [[opencivil.projekt.mauerwerk]]
- [[opencivil.projekt.meldung]]
- [[opencivil.projekt.pfahl]]
- [[opencivil.projekt.platte]]
- [[opencivil.projekt.projekt]]
- [[opencivil.projekt.qa_elemente]]
- [[opencivil.projekt.querschnittsanalyse]]
- [[opencivil.projekt.schnee_wind]]
- [[opencivil.projekt.setzung]]
- [[opencivil.projekt.skript]]
- [[opencivil.projekt.stuetzmauer]]
- [[opencivil.projekt.verbindung]]

## Gebraucht von

- [[opencivil]]
- [[opencivil.bericht.formelsammlung]]
- [[opencivil.bericht.gliederung]]
- [[opencivil.bericht.konsole]]
- [[opencivil.bericht.latex_dokument]]
- [[opencivil.bericht.markdown]]
- [[opencivil.bericht.projektstand]]
- [[opencivil.bericht.zusammenfassung]]
- [[opencivil.ergebnis]]
- [[opencivil.mcp.ausgabe]]
- [[opencivil.mcp.sitzung]]
- [[opencivil.mcp.werkzeuge]]
- [[opencivil.spannungsanalyse.analysen]]
- [[opencivil.web.anfrage]]
- [[opencivil.web.boeschungsdaten]]
- [[opencivil.web.deckendaten]]
- [[opencivil.web.diagrammdaten]]
- [[opencivil.web.dienst]]
- [[opencivil.web.durchstanzdaten]]
- [[opencivil.web.erdbebendaten]]
- [[opencivil.web.erddruckdaten]]
- [[opencivil.web.fachwerkdaten]]
- [[opencivil.web.fundamentdaten]]
- [[opencivil.web.grundbruchdaten]]
- [[opencivil.web.loesungsdaten]]
- [[opencivil.web.mauerwerkdaten]]
- [[opencivil.web.pfahldaten]]
- [[opencivil.web.schneewinddaten]]
- [[opencivil.web.setzungsdaten]]
- [[opencivil.web.speicher]]
- [[opencivil.web.stuetzmauerdaten]]
- [[opencivil.web.verbindungsdaten]]
- [[opencivil.web.werkstoffkurven]]
- [[opencivil.web.zeichendaten]]
