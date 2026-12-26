"""
opencivil/verbindungen/arten -- je Art einer Verbindung ein Modul.

Eine Art sagt, welche Zahlen sie hat (``VORGABEN``), wie aus ihnen ihre Form
wird, welche Bausteine die Nachweise bekommen und was in ihnen wirkt.
:data:`ARTEN` gibt je :class:`Verbindungsart` ihre Klasse.

Gewählt wird in zwei Schritten: was verbunden wird (:class:`Paarung`), und
wie. Gespeichert ist nur die Art; sie kennt ihre Paarung.
"""

from __future__ import annotations

from typing import Dict, List, Type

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
    """Womit verbunden wird."""

    FAHNENBLECH = ("fahnenblech", beschriftung(T("Fahnenblech")),
                   T("Gelenkig: ein Blech an Stütze oder Hauptträger geschweisst, der Steg des "
                     "Trägers daran geschraubt"))
    STIRNPLATTE = ("stirnplatte", beschriftung(T("Kurze Stirnplatte")),
                   T("Gelenkig: eine Platte am Ende des Trägers, nur an seinen Steg geschweisst "
                     "und an Stütze oder Hauptträger geschraubt"))
    WINKELANSCHLUSS = ("winkelanschluss", beschriftung(T("Winkelanschluss")),
                       T("Gelenkig: ein oder zwei Winkel, an den Steg des Trägers und an Stütze "
                         "oder Hauptträger geschraubt, ohne Naht"))
    KNOTENBLECH = ("knotenblech", beschriftung(T("Stab an Knotenblech")),
                   T("Ein Winkel oder Flachstahl eines Verbands, mit einer Reihe Schrauben an "
                     "einem angeschweissten Blech: für Zug und Druck"))
    ROHRANSCHLUSS = ("rohranschluss", beschriftung(T("Rohr an Knotenblech")),
                     T("Eine Strebe aus einem Rohr, am Ende geschlitzt und mit vier Nähten an ein Blech geschweisst: "
                       "für Zug und Druck"))
    RAHMENKNOTEN = ("rahmenknoten", beschriftung(T("Rahmenknoten")),
                    T("Biegesteif: Flansche und Steg des Trägers an den Flansch einer Stütze geschweisst, mit "
                      "oder ohne Rippen, für Moment, Querkraft und Normalkraft"))
    TRAEGERSTOSS = ("traegerstoss", beschriftung(T("Trägerstoss")),
                    T("Biegesteif: zwei Stücke desselben Trägers, mit Laschen an Flanschen und Steg "
                      "zusammengeschraubt, für Moment, Querkraft und Normalkraft"))
    STUETZENSTOSS = ("stuetzenstoss", beschriftung(T("Stützenstoss")),
                     T("Zwei Stücke derselben Stütze, mit Laschen verschraubt; der Druck geht durch die Laschen "
                       "oder durch Kontakt"))
    STAHLKNOTEN = ("stahlknoten", beschriftung(T("Stahlknoten")),
                   T("Mehrere Anschlüsse an derselben Stütze, von links, rechts, vorn und hinten: ihre Kräfte zusammen "
                     "in der Stütze"))
    FREIERKNOTEN = ("freierknoten", beschriftung(T("Freier Knoten")),
                    T("Stäbe und Bleche selbst im Raum hinlegen und mit Nähten und Schrauben verbinden: für "
                      "Knoten, die es hier nicht fertig gibt"))
    SCHLITZBLECH = ("schlitzblech", beschriftung(T("Schlitzblech")),
                    T("Ein bis vier Bleche in Schlitzen im Holz, mit Stabdübeln: für Zug, Druck, "
                      "Querkraft und Moment"))
    AUSSENBLECHE = ("aussenbleche", beschriftung(T("Bleche aussen")),
                    T("Zwei Bleche aussen am Holz, mit Bolzen durch alles: für Zug, Druck, "
                      "Querkraft und Moment"))
    LOCHBLECH = ("lochblech", beschriftung(T("Lochbleche")),
                 T("Zwei dünne Lochbleche aussen am Holz, von beiden Seiten genagelt: für Zug, "
                   "Querkraft und Moment"))
    LASCHENSTOSS = ("laschenstoss", beschriftung(T("Laschenstoss")),
                    T("Ein Stab in der Länge gestossen, mit zwei Laschen aus Holz und Bolzen durch "
                      "alle drei: für Zug, Druck, Querkraft und Moment"))
    NAGELSTOSS = ("nagelstoss", beschriftung(T("Genagelte Laschen")),
                  T("Ein Stab in der Länge gestossen, mit zwei Laschen aus Holz, von beiden Seiten "
                    "genagelt: für Zug, Druck, Querkraft und Moment"))
    GEKREUZT = ("gekreuzt", beschriftung(T("Gekreuzte Hölzer")),
                T("Zwei Hölzer unter einem Winkel, nebeneinander oder eines als Zange um das "
                  "andere, mit Bolzen"))
    SCHWELLE = ("schwelle", beschriftung(T("Stütze auf Schwelle")),
                T("Eine Stütze aus Holz steht auf einem liegenden Holz und drückt es quer zur Faser: "
                  "für Druck"))
    HOLZAUFLAGER = ("holzauflager", beschriftung(T("Trägerauflager")),
                    T("Ein Träger aus Holz liegt auf einem Unterzug oder einer Stütze, mit oder ohne "
                      "Ausklinkung: für die Auflagerkraft"))
    VERSATZ = ("versatz", beschriftung(T("Versatz")),
               T("Eine Strebe aus Holz drückt in einem Einschnitt auf einen Gurt, nur über Kontakt: "
                 "für Druck"))
    VOLLGEWINDE = ("vollgewinde", beschriftung(T("Vollgewinde­schrauben")),
                   T("Ein Nebenträger stirnseitig an einem Hauptträger, mit schrägen Schrauben durch die "
                     "Fuge: für Querkraft und Normalkraft"))
    BALKENSCHUH = ("balkenschuh", beschriftung(T("Balkenschuh")),
                   T("Ein Nebenträger liegt in einem genagelten Blechschuh am Hauptträger: für Querkraft, "
                     "mit den Widerständen aus dem Datenblatt"))
    WINKELVERBINDER = ("winkelverbinder", beschriftung(T("Winkel­verbinder")),
                       T("Ein Holz liegt quer auf einem anderen, mit einem oder zwei Winkeln gehalten: gegen "
                         "Abheben und eine Kraft längs, mit den Widerständen aus dem Datenblatt"))
    STUETZENFUSS = ("stuetzenfuss", beschriftung(T("Stützenfuss")),
                    T("Gelenkig: eine Fussplatte auf Mörtel, die Querkraft durch Reibung oder über "
                      "eine Knagge"))
    EINSPANNUNG = ("einspannung", beschriftung(T("Eingespannter Stützenfuss")),
                   T("Biegesteif: eine Fussplatte auf Mörtel, mit Ankern auf beiden Seiten der Stütze, "
                     "für Druck, Zug, Querkraft und Moment"))
    STAHLAUFLAGER = ("stahlauflager", beschriftung(T("Träger auf Beton")),
                     T("Ein Träger liegt mit seinem Ende auf einer Lagerplatte und Mörtel, etwa auf einer Wand: "
                       "für die Auflagerkraft"))
    ANKERPLATTE = ("ankerplatte", beschriftung(T("Ankerplatte")),
                   T("Eine Platte mit Kopfbolzen, bündig in die Wand einbetoniert, daran ein geschweisstes Blech: für "
                     "Querkraft und Zug"))
    HOLZSTUETZE = ("holzstuetze", beschriftung(T("Holzstütze auf Beton")),
                   T("Gelenkig: eine Fussplatte auf Mörtel, gegen Querkraft und Abheben Reibung oder ein "
                     "Stützenschuh nach Datenblatt"))
    SCHWELLE_BETON = ("schwellebeton", beschriftung(T("Schwelle auf Beton")),
                      T("Ein liegendes Holz auf Mörtel, etwa unter einer Holzwand, gehalten durch Reibung "
                        "oder durch Anker nach Datenblatt"))
    BETONIERFUGE = ("betonierfuge", beschriftung(T("Betonierfuge")),
                    T("Eine Fuge unter Schub, durch Haftung und Reibung, mit Stäben quer durch sie oder "
                      "ohne: für Querkraft, Druck und Zug"))
    BEWEHRUNGSANSCHLUSS = ("bewehrungsanschluss", beschriftung(T("Bewehrungs­anschluss")),
                           T("Eine Wand auf ihrem Fundament: Stäbe, die unten verankert sind und oben mit der "
                             "Bewehrung übergreifen, für Druck, Zug, Querkraft und Moment"))
    KONSOLE = ("konsole", beschriftung(T("Konsole")),
               T("Eine kurze Konsole an einer Stütze, mit einer Last auf einer Lagerplatte: eine schräge Strebe "
                 "und oben ein Zugband"))
    BETONAUFLAGER = ("betonauflager", beschriftung(T("Ausgeklinktes Auflager")),
                     T("Ein Träger liegt mit einer Nase auf, mit weniger Höhe als er selbst hat: Bügel hängen die "
                       "Auflagerkraft dahinter auf"))
    KOECHER = ("koecher", beschriftung(T("Köcher")),
               T("Eine vorgefertigte Stütze steckt in einem Becher aus Beton auf dem Fundament und ist darin "
                 "vergossen: eingespannt"))

    @property
    def paarung(self) -> Paarung:
        return {Verbindungsart.FAHNENBLECH: Paarung.STAHL_STAHL,
                Verbindungsart.STIRNPLATTE: Paarung.STAHL_STAHL,
                Verbindungsart.WINKELANSCHLUSS: Paarung.STAHL_STAHL,
                Verbindungsart.KNOTENBLECH: Paarung.STAHL_STAHL,
                Verbindungsart.ROHRANSCHLUSS: Paarung.STAHL_STAHL,
                Verbindungsart.RAHMENKNOTEN: Paarung.STAHL_STAHL,
                Verbindungsart.TRAEGERSTOSS: Paarung.STAHL_STAHL,
                Verbindungsart.STUETZENSTOSS: Paarung.STAHL_STAHL,
                Verbindungsart.STAHLKNOTEN: Paarung.STAHL_STAHL,
                Verbindungsart.FREIERKNOTEN: Paarung.STAHL_STAHL,
                Verbindungsart.SCHLITZBLECH: Paarung.STAHL_HOLZ,
                Verbindungsart.AUSSENBLECHE: Paarung.STAHL_HOLZ,
                Verbindungsart.LOCHBLECH: Paarung.STAHL_HOLZ,
                Verbindungsart.LASCHENSTOSS: Paarung.HOLZ_HOLZ,
                Verbindungsart.NAGELSTOSS: Paarung.HOLZ_HOLZ,
                Verbindungsart.GEKREUZT: Paarung.HOLZ_HOLZ,
                Verbindungsart.SCHWELLE: Paarung.HOLZ_HOLZ,
                Verbindungsart.HOLZAUFLAGER: Paarung.HOLZ_HOLZ,
                Verbindungsart.VERSATZ: Paarung.HOLZ_HOLZ,
                Verbindungsart.VOLLGEWINDE: Paarung.HOLZ_HOLZ,
                Verbindungsart.BALKENSCHUH: Paarung.HOLZ_HOLZ,
                Verbindungsart.WINKELVERBINDER: Paarung.HOLZ_HOLZ,
                Verbindungsart.STUETZENFUSS: Paarung.STAHL_BETON,
                Verbindungsart.EINSPANNUNG: Paarung.STAHL_BETON,
                Verbindungsart.STAHLAUFLAGER: Paarung.STAHL_BETON,
                Verbindungsart.ANKERPLATTE: Paarung.STAHL_BETON,
                Verbindungsart.HOLZSTUETZE: Paarung.HOLZ_BETON,
                Verbindungsart.SCHWELLE_BETON: Paarung.HOLZ_BETON,
                Verbindungsart.BETONIERFUGE: Paarung.BETON_BETON,
                Verbindungsart.BEWEHRUNGSANSCHLUSS: Paarung.BETON_BETON,
                Verbindungsart.KONSOLE: Paarung.BETON_BETON,
                Verbindungsart.BETONAUFLAGER: Paarung.BETON_BETON,
                Verbindungsart.KOECHER: Paarung.BETON_BETON}[self]


#: Je Art ihre Klasse im Rechenwerk.
ARTEN: Dict[Verbindungsart, Type[Verbindung]] = {Verbindungsart.FAHNENBLECH: Fahnenblech,
                                                 Verbindungsart.STIRNPLATTE: Stirnplatte,
                                                 Verbindungsart.WINKELANSCHLUSS: Winkelanschluss,
                                                 Verbindungsart.KNOTENBLECH: Knotenblech,
                                                 Verbindungsart.ROHRANSCHLUSS: Rohranschluss,
                                                 Verbindungsart.RAHMENKNOTEN: Rahmenknoten,
                                                 Verbindungsart.TRAEGERSTOSS: Traegerstoss,
                                                 Verbindungsart.STUETZENSTOSS: Stuetzenstoss,
                                                 Verbindungsart.STAHLKNOTEN: Stahlknoten,
                                                 Verbindungsart.FREIERKNOTEN: FreierKnoten,
                                                 Verbindungsart.SCHLITZBLECH: Schlitzblech,
                                                 Verbindungsart.AUSSENBLECHE: Aussenbleche,
                                                 Verbindungsart.LOCHBLECH: Genagelt,
                                                 Verbindungsart.LASCHENSTOSS: Laschenstoss,
                                                 Verbindungsart.NAGELSTOSS: Nagelstoss,
                                                 Verbindungsart.GEKREUZT: Gekreuzt,
                                                 Verbindungsart.SCHWELLE: Schwelle,
                                                 Verbindungsart.HOLZAUFLAGER: Holzauflager,
                                                 Verbindungsart.VERSATZ: Strebenversatz,
                                                 Verbindungsart.VOLLGEWINDE: Vollgewindeanschluss,
                                                 Verbindungsart.BALKENSCHUH: Balkenschuh,
                                                 Verbindungsart.WINKELVERBINDER: Winkelverbinder,
                                                 Verbindungsart.STUETZENFUSS: Stuetzenfuss,
                                                 Verbindungsart.EINSPANNUNG: Eingespannt,
                                                 Verbindungsart.STAHLAUFLAGER: Stahlauflager,
                                                 Verbindungsart.ANKERPLATTE: Ankerplatte,
                                                 Verbindungsart.HOLZSTUETZE: Holzstuetze,
                                                 Verbindungsart.SCHWELLE_BETON: SchwelleAufBeton,
                                                 Verbindungsart.BETONIERFUGE: Betonierfuge,
                                                 Verbindungsart.BEWEHRUNGSANSCHLUSS: Bewehrungsanschluss,
                                                 Verbindungsart.KONSOLE: Konsole,
                                                 Verbindungsart.BETONAUFLAGER: Betonauflager,
                                                 Verbindungsart.KOECHER: Koecherfuss}
