"""
opencivil/verbindungen/arten -- je Art einer Verbindung ein Modul.

Eine Art sagt, welche Zahlen sie hat (``VORGABEN``), wie aus ihnen ihre Form
wird, welche Bausteine die Nachweise bekommen und was in ihnen wirkt, dazu ihre
Legende und ihre Hilfe. Eingetragen ist sie mit einer Zeile in
:class:`Verbindungsart`, mit ihrer Klasse und ihrer Paarung.

Gewählt wird in zwei Schritten: was verbunden wird (:class:`Paarung`), und
wie. Gespeichert ist nur die Art; sie kennt ihre Paarung.
"""

from __future__ import annotations

from typing import List, Type

from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl
from opencivil.verbindungen.arten.ankerplatte import Ankerplatte
from opencivil.verbindungen.arten.aussenbleche import Aussenbleche
from opencivil.verbindungen.arten.balkenschuh import Balkenschuh
from opencivil.verbindungen.arten.betonauflager import Betonauflager
from opencivil.verbindungen.arten.betonierfuge import Betonierfuge
from opencivil.verbindungen.arten.bewehrungsanschluss import Bewehrungsanschluss
from opencivil.verbindungen.arten.einspannung import Eingespannt
from opencivil.verbindungen.arten.fahnenblech import Fahnenblech
from opencivil.verbindungen.arten.freierknoten import FreierKnoten
from opencivil.verbindungen.arten.gekreuzt import Gekreuzt
from opencivil.verbindungen.arten.holzauflager import Holzauflager
from opencivil.verbindungen.arten.holzstuetze import Holzstuetze
from opencivil.verbindungen.arten.knotenblech import Knotenblech
from opencivil.verbindungen.arten.koecher import Koecherfuss
from opencivil.verbindungen.arten.konsole import Konsole
from opencivil.verbindungen.arten.laschenstoss import Laschenstoss
from opencivil.verbindungen.arten.lochblech import Genagelt
from opencivil.verbindungen.arten.nagelstoss import Nagelstoss
from opencivil.verbindungen.arten.profilstoss import Traegerstoss
from opencivil.verbindungen.arten.rahmenknoten import Rahmenknoten
from opencivil.verbindungen.arten.rohr import Rohranschluss
from opencivil.verbindungen.arten.schlitzblech import Schlitzblech
from opencivil.verbindungen.arten.schwelle import Schwelle
from opencivil.verbindungen.arten.schwellebeton import SchwelleAufBeton
from opencivil.verbindungen.arten.stahlauflager import Stahlauflager
from opencivil.verbindungen.arten.stahlknoten import Stahlknoten
from opencivil.verbindungen.arten.stirnplatte import Stirnplatte
from opencivil.verbindungen.arten.stuetzenfuss import Stuetzenfuss
from opencivil.verbindungen.arten.stuetzenstoss import Stuetzenstoss
from opencivil.verbindungen.arten.versatz import Strebenversatz
from opencivil.verbindungen.arten.vollgewinde import Vollgewindeanschluss
from opencivil.verbindungen.arten.winkelverbinder import Winkelverbinder
from opencivil.verbindungen.arten.winkelanschluss import Winkelanschluss
from opencivil.verbindungen.bauteil import Verbindung


class Paarung(Wahl):
    """Was verbunden wird -- jede hat mindestens eine Art."""

    STAHL_STAHL = ("stahl_stahl", T("Stahl–Stahl"), T("Zwei Stahlprofile"))
    STAHL_HOLZ = ("stahl_holz", T("Stahl–Holz"), T("Ein Holz an Blechen aus Stahl"))
    HOLZ_HOLZ = ("holz_holz", T("Holz–Holz"), T("Zwei Hölzer, ohne Bleche dazwischen"))
    STAHL_BETON = ("stahl_beton", T("Stahl–Beton"), T("Ein Bauteil aus Stahl auf oder an Beton"))
    HOLZ_BETON = ("holz_beton", T("Holz–Beton"), T("Ein Holz, das auf Beton steht oder liegt"))
    BETON_BETON = ("beton_beton", T("Beton–Beton"), T("Beton an Beton: Fugen, Anschlüsse, Konsolen und Auflager"))

    @property
    def arten(self) -> "List[Verbindungsart]":
        return [a for a in Verbindungsart if a.paarung is self]


class Verbindungsart(Wahl):
    """Womit verbunden wird -- dahinter ihre Klasse im Rechenwerk und ihre Paarung."""

    def __init__(self, wert: str, beschriftung: str, erklaerung: str, klasse: Type[Verbindung],
                 paarung: Paarung) -> None:
        self.klasse, self.paarung = klasse, paarung

    FAHNENBLECH = ("fahnenblech", beschriftung(T("Fahnenblech")),
                   T("Gelenkig: ein Blech an Stütze oder Hauptträger geschweisst, der Steg des "
                     "Trägers daran geschraubt"),
                   Fahnenblech, Paarung.STAHL_STAHL)
    STIRNPLATTE = ("stirnplatte", beschriftung(T("Kurze Stirnplatte")),
                   T("Gelenkig: eine Platte am Ende des Trägers, nur an seinen Steg geschweisst "
                     "und an Stütze oder Hauptträger geschraubt"),
                   Stirnplatte, Paarung.STAHL_STAHL)
    WINKELANSCHLUSS = ("winkelanschluss", beschriftung(T("Winkelanschluss")),
                       T("Gelenkig: ein oder zwei Winkel, an den Steg des Trägers und an Stütze "
                         "oder Hauptträger geschraubt, ohne Naht"),
                       Winkelanschluss, Paarung.STAHL_STAHL)
    KNOTENBLECH = ("knotenblech", beschriftung(T("Stab an Knotenblech")),
                   T("Ein Winkel oder Flachstahl eines Verbands, mit einer Reihe Schrauben an "
                     "einem angeschweissten Blech: für Zug und Druck"),
                   Knotenblech, Paarung.STAHL_STAHL)
    ROHRANSCHLUSS = ("rohranschluss", beschriftung(T("Rohr an Knotenblech")),
                     T("Eine Strebe aus einem Rohr, am Ende geschlitzt und mit vier Nähten an ein Blech geschweisst: "
                       "für Zug und Druck"),
                     Rohranschluss, Paarung.STAHL_STAHL)
    RAHMENKNOTEN = ("rahmenknoten", beschriftung(T("Rahmenknoten")),
                    T("Biegesteif: Flansche und Steg des Trägers an den Flansch einer Stütze geschweisst, mit "
                      "oder ohne Rippen, für Moment, Querkraft und Normalkraft"),
                    Rahmenknoten, Paarung.STAHL_STAHL)
    TRAEGERSTOSS = ("traegerstoss", beschriftung(T("Trägerstoss")),
                    T("Biegesteif: zwei Stücke desselben Trägers, mit Laschen an Flanschen und Steg "
                      "zusammengeschraubt, für Moment, Querkraft und Normalkraft"),
                    Traegerstoss, Paarung.STAHL_STAHL)
    STUETZENSTOSS = ("stuetzenstoss", beschriftung(T("Stützenstoss")),
                     T("Zwei Stücke derselben Stütze, mit Laschen verschraubt; der Druck geht durch die Laschen "
                       "oder durch Kontakt"),
                     Stuetzenstoss, Paarung.STAHL_STAHL)
    STAHLKNOTEN = ("stahlknoten", beschriftung(T("Stahlknoten")),
                   T("Mehrere Anschlüsse an derselben Stütze, von links, rechts, vorn und hinten: ihre Kräfte zusammen "
                     "in der Stütze"),
                   Stahlknoten, Paarung.STAHL_STAHL)
    FREIERKNOTEN = ("freierknoten", beschriftung(T("Freier Knoten")),
                    T("Stäbe und Bleche selbst im Raum hinlegen und mit Nähten und Schrauben verbinden: für "
                      "Knoten, die es hier nicht fertig gibt"),
                    FreierKnoten, Paarung.STAHL_STAHL)
    SCHLITZBLECH = ("schlitzblech", beschriftung(T("Schlitzblech")),
                    T("Ein bis vier Bleche in Schlitzen im Holz, mit Stabdübeln: für Zug, Druck, "
                      "Querkraft und Moment"),
                    Schlitzblech, Paarung.STAHL_HOLZ)
    AUSSENBLECHE = ("aussenbleche", beschriftung(T("Bleche aussen")),
                    T("Zwei Bleche aussen am Holz, mit Bolzen durch alles: für Zug, Druck, "
                      "Querkraft und Moment"),
                    Aussenbleche, Paarung.STAHL_HOLZ)
    LOCHBLECH = ("lochblech", beschriftung(T("Lochbleche")),
                 T("Zwei dünne Lochbleche aussen am Holz, von beiden Seiten genagelt: für Zug, "
                   "Querkraft und Moment"),
                 Genagelt, Paarung.STAHL_HOLZ)
    LASCHENSTOSS = ("laschenstoss", beschriftung(T("Laschenstoss")),
                    T("Ein Stab in der Länge gestossen, mit zwei Laschen aus Holz und Bolzen durch "
                      "alle drei: für Zug, Druck, Querkraft und Moment"),
                    Laschenstoss, Paarung.HOLZ_HOLZ)
    NAGELSTOSS = ("nagelstoss", beschriftung(T("Genagelte Laschen")),
                  T("Ein Stab in der Länge gestossen, mit zwei Laschen aus Holz, von beiden Seiten "
                    "genagelt: für Zug, Druck, Querkraft und Moment"),
                  Nagelstoss, Paarung.HOLZ_HOLZ)
    GEKREUZT = ("gekreuzt", beschriftung(T("Gekreuzte Hölzer")),
                T("Zwei Hölzer unter einem Winkel, nebeneinander oder eines als Zange um das "
                  "andere, mit Bolzen"),
                Gekreuzt, Paarung.HOLZ_HOLZ)
    SCHWELLE = ("schwelle", beschriftung(T("Stütze auf Schwelle")),
                T("Eine Stütze aus Holz steht auf einem liegenden Holz und drückt es quer zur Faser: "
                  "für Druck"),
                Schwelle, Paarung.HOLZ_HOLZ)
    HOLZAUFLAGER = ("holzauflager", beschriftung(T("Trägerauflager")),
                    T("Ein Träger aus Holz liegt auf einem Unterzug oder einer Stütze, mit oder ohne "
                      "Ausklinkung: für die Auflagerkraft"),
                    Holzauflager, Paarung.HOLZ_HOLZ)
    VERSATZ = ("versatz", beschriftung(T("Versatz")),
               T("Eine Strebe aus Holz drückt in einem Einschnitt auf einen Gurt, nur über Kontakt: "
                 "für Druck"),
               Strebenversatz, Paarung.HOLZ_HOLZ)
    VOLLGEWINDE = ("vollgewinde", beschriftung(T("Vollgewinde­schrauben")),
                   T("Ein Nebenträger stirnseitig an einem Hauptträger, mit schrägen Schrauben durch die "
                     "Fuge: für Querkraft und Normalkraft"),
                   Vollgewindeanschluss, Paarung.HOLZ_HOLZ)
    BALKENSCHUH = ("balkenschuh", beschriftung(T("Balkenschuh")),
                   T("Ein Nebenträger liegt in einem genagelten Blechschuh am Hauptträger: für Querkraft, "
                     "mit den Widerständen aus dem Datenblatt"),
                   Balkenschuh, Paarung.HOLZ_HOLZ)
    WINKELVERBINDER = ("winkelverbinder", beschriftung(T("Winkel­verbinder")),
                       T("Ein Holz liegt quer auf einem anderen, mit einem oder zwei Winkeln gehalten: gegen "
                         "Abheben und eine Kraft längs, mit den Widerständen aus dem Datenblatt"),
                       Winkelverbinder, Paarung.HOLZ_HOLZ)
    STUETZENFUSS = ("stuetzenfuss", beschriftung(T("Stützenfuss")),
                    T("Gelenkig: eine Fussplatte auf Mörtel, die Querkraft durch Reibung oder über "
                      "eine Knagge"),
                    Stuetzenfuss, Paarung.STAHL_BETON)
    EINSPANNUNG = ("einspannung", beschriftung(T("Eingespannter Stützenfuss")),
                   T("Biegesteif: eine Fussplatte auf Mörtel, mit Ankern auf beiden Seiten der Stütze, "
                     "für Druck, Zug, Querkraft und Moment"),
                   Eingespannt, Paarung.STAHL_BETON)
    STAHLAUFLAGER = ("stahlauflager", beschriftung(T("Träger auf Beton")),
                     T("Ein Träger liegt mit seinem Ende auf einer Lagerplatte und Mörtel, etwa auf einer Wand: "
                       "für die Auflagerkraft"),
                     Stahlauflager, Paarung.STAHL_BETON)
    ANKERPLATTE = ("ankerplatte", beschriftung(T("Ankerplatte")),
                   T("Eine Platte mit Kopfbolzen, bündig in die Wand einbetoniert, daran ein geschweisstes Blech: für "
                     "Querkraft und Zug"),
                   Ankerplatte, Paarung.STAHL_BETON)
    HOLZSTUETZE = ("holzstuetze", beschriftung(T("Holzstütze auf Beton")),
                   T("Gelenkig: eine Fussplatte auf Mörtel, gegen Querkraft und Abheben Reibung oder ein "
                     "Stützenschuh nach Datenblatt"),
                   Holzstuetze, Paarung.HOLZ_BETON)
    SCHWELLE_BETON = ("schwellebeton", beschriftung(T("Schwelle auf Beton")),
                      T("Ein liegendes Holz auf Mörtel, etwa unter einer Holzwand, gehalten durch Reibung "
                        "oder durch Anker nach Datenblatt"),
                      SchwelleAufBeton, Paarung.HOLZ_BETON)
    BETONIERFUGE = ("betonierfuge", beschriftung(T("Betonierfuge")),
                    T("Eine Fuge unter Schub, durch Haftung und Reibung, mit Stäben quer durch sie oder "
                      "ohne: für Querkraft, Druck und Zug"),
                    Betonierfuge, Paarung.BETON_BETON)
    BEWEHRUNGSANSCHLUSS = ("bewehrungsanschluss", beschriftung(T("Bewehrungs­anschluss")),
                           T("Eine Wand auf ihrem Fundament: Stäbe, die unten verankert sind und oben mit der "
                             "Bewehrung übergreifen, für Druck, Zug, Querkraft und Moment"),
                           Bewehrungsanschluss, Paarung.BETON_BETON)
    KONSOLE = ("konsole", beschriftung(T("Konsole")),
               T("Eine kurze Konsole an einer Stütze, mit einer Last auf einer Lagerplatte: eine schräge Strebe "
                 "und oben ein Zugband"),
               Konsole, Paarung.BETON_BETON)
    BETONAUFLAGER = ("betonauflager", beschriftung(T("Ausgeklinktes Auflager")),
                     T("Ein Träger liegt mit einer Nase auf, mit weniger Höhe als er selbst hat: Bügel hängen die "
                       "Auflagerkraft dahinter auf"),
                     Betonauflager, Paarung.BETON_BETON)
    KOECHER = ("koecher", beschriftung(T("Köcher")),
               T("Eine vorgefertigte Stütze steckt in einem Becher aus Beton auf dem Fundament und ist darin "
                 "vergossen: eingespannt"),
               Koecherfuss, Paarung.BETON_BETON)
