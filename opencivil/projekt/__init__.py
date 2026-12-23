"""
opencivil/projekt -- Serialisierbare Beschreibung eines ganzen Projekts.

VERANTWORTUNG:
Eine Oberflaeche braucht Materialien und Querschnitte als Daten: etwas, das sich
als JSON speichern, im Browser bearbeiten und wieder zu einem :class:`Rechenwerk`
zusammenbauen laesst. Genau das ist ein :class:`Projekt` -- eine reine
Beschreibung ohne Rechenlogik.

AUFTEILUNG:
Frueher eine Datei mit knapp zweitausend Zeilen und drei Aufgaben. Jetzt je
Aufgabe ein Modul::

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

Die Abhaengigkeit laeuft in eine Richtung: meldung, felder <- lesen <-
eintraege <- platte <- aufbau <- projekt <- mappe. Wer von aussen kommt,
importiert aus dem Paket, nicht aus den Modulen: ``from opencivil.projekt
import Projekt``.

NORMSORTE ODER EIGENES MATERIAL:
Ein Material ist entweder eine Normsorte nach SIA oder ein eigenes. Die
Normsorte traegt die Sortenbezeichnung und bleibt, wie sie ist: steht 'C30/37'
auf einem Bauteil, sind die Kennwerte die der Norm. Wer abweichen will, legt
ein eigenes Material an (:meth:`Projekt.eigener_beton`,
:meth:`Projekt.eigener_stahl`), mit einer Sorte als Vorlage; es heisst BE1,
BE2 ... oder S1 ... So kann keine abgeaenderte Festigkeit unter dem
Deckmantel einer Normbezeichnung im Bericht landen.

EINHEITEN IN DER BESCHREIBUNG:
Alle Zahlen stehen in der Anzeige-Einheit des jeweiligen Kennwerts (mm, N/mm^2,
kNm, ...) -- also so, wie der Benutzer sie eintippt. Die Umrechnung in SI
geschieht erst beim Aufbau, ueber die :class:`Groesse`.
"""

from opencivil.projekt.meldung import ProjektFehler
from opencivil.projekt.eintraege import (
    HAEUFIG_ANTEIL, QUASISTAENDIG_ANTEIL, Beschreibung, GebrauchsfallEintrag,
    Gebrauchsliste, Gebrauchswahl, KnickEintrag, KnickVerformungswahl, KnickWiderstandswahl,
    KombinationEintrag, MaterialEintrag, RechenwahlEintrag, SpannungsfallEintrag,
    VerformungEintrag, VerformungsfallEintrag, abgeleiteter_fallname,
)
from opencivil.projekt.platte import (
    LageEintrag, ObergrenzeEintrag, PostenEintrag, QuerkraftbewehrungEintrag, QuerschnittEintrag,
)
from opencivil.projekt.faelle import LastfallEintrag, LastkombinationEintrag
from opencivil.projekt.einwirkungen import ArtkombinationEintrag, EinwirkungsfallEintrag
from opencivil.projekt.balkensystem import (
    BalkensystemEintrag, KnotenlastEintrag, LagerEintrag, StablastEintrag, StabquerschnittEintrag,
    StatikdiagrammEintrag, SystemknotenEintrag, SystemlinieEintrag,
)
from opencivil.projekt.balkensystem3d import Balkensystem3dEintrag
from opencivil.projekt.balkensystem_analytisch import BalkensystemAnalytischEintrag
from opencivil.projekt.querschnittsanalyse import (
    QAGebrauchswahl, QALastfallEintrag, QuerschnittsanalyseEintrag,
)
from opencivil.projekt.qa_elemente import (
    FlaecheEintrag, HilfslinieEintrag, KnotenEintrag, SchubwandEintrag, StabEintrag,
    StablinieEintrag,
)
from opencivil.projekt.skript import SkriptEintrag
from opencivil.projekt.grundbruch import GrundbruchEintrag, GrundbruchkombinationEintrag
from opencivil.projekt.setzung import SchichtEintrag, SetzungEintrag
from opencivil.projekt.pfahl import (
    PfahlEintrag, PfahlkombinationEintrag, PfahlschichtEintrag,
)
from opencivil.projekt.erdbeben import ErdbebenEintrag, GeschossEintrag
from opencivil.projekt.erddruck import ErddruckEintrag, ErddruckschichtEintrag
from opencivil.projekt.schnee_wind import SchneeWindEintrag
from opencivil.projekt.stuetzmauer import StuetzmauerEintrag
from opencivil.projekt.verbindung import VerbindungEintrag
from opencivil.projekt.durchstanzen import (
    AussparungEintrag, DurchstanzEintrag, GrundrissknotenEintrag,
)
from opencivil.projekt.decke import (
    DeckeEintrag, DeckendiagrammEintrag, DeckenknotenEintrag, DeckenplatteEintrag, DeckenschnittEintrag,
    FlaechenlastEintrag, LinienlagerEintrag, LinienlastEintrag, PlattenlastEintrag, PunktlastEintrag,
    StuetzeEintrag, TraegerEintrag, ZoneEintrag,
)
from opencivil.projekt.fachwerkmodell import (
    FachwerkmodellEintrag, LochEintrag, ScheibeEintrag, ScheibenknotenEintrag, ScheibenlagerEintrag,
    ScheibenlastEintrag,
)
from opencivil.projekt.mauerwerk import (
    MauerwerkEintrag, OeffnungEintrag, WandEintrag, WandknotenEintrag,
)
from opencivil.projekt.boeschung import (
    BoeschungEintrag, BoeschungsknotenEintrag, BoeschungsschichtEintrag, GrundwasserEintrag, HangEintrag,
)
from opencivil.projekt.aufbau import BAUTEILE, Aufbau, Bauteil, Bauteilart, aufbauen
from opencivil.projekt.projekt import Projekt
from opencivil.projekt.mappe import Mappe

__all__ = [
    "ArtkombinationEintrag", "EinwirkungsfallEintrag",
    "Aufbau", "BAUTEILE", "Balkensystem3dEintrag", "BalkensystemAnalytischEintrag",
    "BalkensystemEintrag", "Bauteil",
    "Bauteilart", "Beschreibung",
    "FlaecheEintrag", "KnotenlastEintrag", "LagerEintrag", "LastfallEintrag",
    "LastkombinationEintrag", "StablastEintrag", "StabquerschnittEintrag",
    "StatikdiagrammEintrag", "SystemknotenEintrag", "SystemlinieEintrag",
    "GebrauchsfallEintrag", "HilfslinieEintrag", "KnotenEintrag",
    "QALastfallEintrag", "QuerschnittsanalyseEintrag",
    "SchubwandEintrag", "StabEintrag", "StablinieEintrag",
    "Gebrauchsliste", "Gebrauchswahl", "KnickVerformungswahl", "KnickWiderstandswahl",
    "QAGebrauchswahl",
    "HAEUFIG_ANTEIL", "KnickEintrag", "KombinationEintrag", "LageEintrag",
    "Mappe", "MaterialEintrag", "ObergrenzeEintrag", "PostenEintrag", "Projekt", "ProjektFehler",
    "QUASISTAENDIG_ANTEIL", "QuerkraftbewehrungEintrag", "QuerschnittEintrag",
    "RechenwahlEintrag", "SkriptEintrag", "SpannungsfallEintrag",
    "VerformungEintrag", "VerformungsfallEintrag", "abgeleiteter_fallname",
    "GrundbruchEintrag", "GrundbruchkombinationEintrag",
    "SchichtEintrag", "SetzungEintrag",
    "PfahlEintrag", "PfahlkombinationEintrag", "PfahlschichtEintrag",
    "ErdbebenEintrag", "GeschossEintrag", "ErddruckEintrag", "ErddruckschichtEintrag",
    "StuetzmauerEintrag",
    "VerbindungEintrag",
    "SchneeWindEintrag",
    "AussparungEintrag", "DurchstanzEintrag", "GrundrissknotenEintrag",
    "DeckeEintrag", "DeckendiagrammEintrag", "DeckenknotenEintrag", "DeckenplatteEintrag",
    "DeckenschnittEintrag", "FlaechenlastEintrag",
    "LinienlagerEintrag", "LinienlastEintrag", "PlattenlastEintrag", "PunktlastEintrag",
    "StuetzeEintrag", "TraegerEintrag", "ZoneEintrag",
    "FachwerkmodellEintrag", "LochEintrag", "ScheibeEintrag", "ScheibenknotenEintrag",
    "ScheibenlagerEintrag", "ScheibenlastEintrag",
    "MauerwerkEintrag", "OeffnungEintrag", "WandEintrag", "WandknotenEintrag",
    "BoeschungEintrag", "BoeschungsknotenEintrag", "BoeschungsschichtEintrag", "GrundwasserEintrag",
    "HangEintrag", "aufbauen",
]
