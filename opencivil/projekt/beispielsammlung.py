"""
opencivil/projekt/beispielsammlung.py -- Beispiele zum Laden in die Sandbox.

VERANTWORTUNG:
Je App einige Beispiele, die zusammen fast alles zeigen, was die App kann
(Benutzer, 2026-12-03): je ein Titel und in einfachen Worten, was es zeigt.
Gebaut sind sie nicht hier, sondern in den Projekten, aus denen sie kommen:
dem Startbeispiel, dem Prüfprojekt (:mod:`.beispiele`) und den einfachen
Beispielen (:mod:`.beispiele_einfach`). So rechnet ein Beispiel aus dem
Startbeispiel oder dem Prüfprojekt in der Sandbox, was der Schnappschuss
des Berichts prüft. Was ein Beispiel nicht aufgehen lässt und was grau
bleibt, nennt es selbst (:class:`Beispiel`), und ``test_beispielsammlung.py``
prüft es an der Rechnung.

:func:`laden` legt ein Beispiel in die Sandbox seiner App. Was es braucht --
den Querschnitt eines Riegels, den Kern eines Gebäudes --, kommt in die
Sandbox der App, in die es gehört, und ein fehlendes Material ins Projekt.
"""

from __future__ import annotations

import copy
import dataclasses
from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Callable, Dict, Iterable, Iterator, List, Tuple

from opencivil.core.sprache import T
from opencivil.material.arten import MATERIALARTEN
from opencivil.projekt import beispiele
from opencivil.projekt.beispiele_einfach import einfache
from opencivil.projekt.eintraege import BauteilEintrag, MaterialEintrag
from opencivil.projekt.meldung import ProjektFehler
from opencivil.projekt.projekt import APPLISTEN, SANDBOX, Projekt

#: Die Projekte, aus denen die Beispiele kommen -- je einmal gebaut. Wer
#: lädt, kopiert daraus; geändert werden sie nie.
START = lru_cache(maxsize=None)(beispiele.beispiel)
PRUEF = lru_cache(maxsize=None)(beispiele.pruefprojekt)
EINFACH = lru_cache(maxsize=None)(einfache)


@dataclass(frozen=True)
class Beispiel:
    """
    Ein Beispiel der Sandbox: wie es heisst, was es zeigt und woher es kommt
    -- und was davon nicht aufgeht, je nach dem Namen seiner Nachweise. Das
    prueft ``tests/test_beispielsammlung.py`` an der Rechnung: aendert sich
    dort etwas, ist auch der Satz der Beschreibung nachzuziehen.
    """

    titel: str
    quelle: Callable[[], Projekt]
    beschreibung: str
    name: str = ""
    """Wie der Eintrag in der Quelle heisst -- ohne Angabe wie das Beispiel."""
    verfehlt: Tuple[str, ...] = ()
    """Die Nachweise, die nicht aufgehen -- rot."""
    grau: Tuple[str, ...] = ()
    """Die Nachweise, die sich nicht fuehren lassen -- grau."""

    @property
    def schluessel(self) -> str:
        """Woran man es wählt: der Titel auf Deutsch, in jeder Sprache derselbe."""
        return str.__str__(self.titel)


#: Je Liste einer App ihre Beispiele, das einfachste zuerst.
SAMMLUNG: Dict[str, Tuple[Beispiel, ...]] = {
    "querschnitte": (
        Beispiel("Geschossdecke", START, (
            "Eine Decke von 300 mm aus C30/37 und B500B: die Bewehrung in y aussen, die in x "
            "innen, mit einer Zulage in der zweiten Lage. Drei Einwirkungen – im Feld, im Feld "
            "mit Druck und über der Stütze – und die Durchbiegung im Feld. Alles erfüllt."),
                 name="Decke über EG"),
        Beispiel("Alle Nachweise", PRUEF, (
            "Jeder Nachweis der Platte auf einmal: erhöhte Anforderung an die Risse mit allen "
            "Schaltern, Bügel als Querkraftbewehrung, Knicken einer Wand, die Durchbiegung im "
            "Feld und am Kragarm, Stahlspannungen häufig und quasi-ständig, dazu vier "
            "Spannung-Dehnung-Analysen. Nicht auf gehen die Zwängung aus Normalkraft, knapp, "
            "und das spröde Versagen unter Zug: oben reicht ⌀12 dafür nicht."), name="Decke",
                 verfehlt=("Risse: Zwängung Normalkraft x – 3. Lage",
                           "Sprödes Versagen unter Zug x – 3. Lage")),
        Beispiel("Streifen von 500 mm", PRUEF, (
            "Eine Platte als Streifen von 500 mm: M und N gelten je Streifen, V je Meter. Die "
            "Bewehrung in x liegt aussen, die Querkraft trägt ohne Bügel. Im Feld geht sie "
            "nicht auf, die Durchbiegung auch nicht, und unter Dauerlast fliesst der Stahl – so "
            "sieht aus, was nicht erfüllt ist."), name="Dach",
                 verfehlt=("Biegung und Normalkraft x – Feld",
                           "Risse: Quasi-ständige Lastfälle x – Dauerlast", "Verformung x – Feld")),
        Beispiel("Rechenarten", PRUEF, (
            "Wie der Beton rechnet, je Nachweis gewählt: die Tragsicherheit präzise mit der "
            "Parabel und charakteristischen Werten, die Stahlspannungen einmal mit dem "
            "Spannungsblock 0.85·x und einmal präzise, das Knicken mit eigener Wahl für "
            "Verformung und Widerstand."), name="Parabel"),
        Beispiel("Spannungsblock", PRUEF, (
            "Die Tragsicherheit mit dem Spannungsblock 0.85·x. Eine Einwirkung hält das Moment "
            "fest: die Probe zeigt dann, wie weit die Normalkraft noch wachsen darf. Die "
            "Stahlspannung von Hand, das Knicken einer Wand."), name="Block"),
        Beispiel("Kürzester Abstand", PRUEF, (
            "Eine Einwirkung mit viel Druck, deren Erfüllungsgrad am kürzesten Abstand zur "
            "Linie des Widerstands gemessen wird. Dazu ⌀40 in y unter der x-Bewehrung: die "
            "x-Bewehrung liegt so hoch, dass sie nicht mehr fliesst."), name="Konsole"),
        Beispiel("Gemischte Werte", PRUEF, (
            "Je Material eigene Werte: in der Tragsicherheit der Beton charakteristisch und der "
            "Stahl mit Bemessungswerten – ein Widerstand heisst dann R –, in der Stahlspannung "
            "umgekehrt. Dazu eine Spannung-Dehnung-Analyse."), name="Gemischt"),
    ),
    "querschnittsanalysen": (
        Beispiel("Unterzug mit Torsion", START, (
            "Ein Unterzug 300 × 600 mm, gezeichnet. Vier Schubwände auf der Bügelachse "
            "schliessen eine Zelle, so trägt er Torsion; jede Wand kreuzt einen Schenkel des "
            "Bügels. Ein Lastfall mit Biegung, Querkraft und Torsion."), name="Unterzug"),
        Beispiel("Kastenträger", PRUEF, (
            "Ein Kasten 800 × 600 mm mit Aussparung und Bewehrung jeder Art: Stablinien nach "
            "Teilung und nach Anzahl, eine verschmierte Fläche und ein einzelner Stab. Vier "
            "Schubwände tragen Torsion; dazu schiefe Biegung und Längszug mit dem "
            "Spannungsblock, jeder Gebrauchsnachweis bei erhöhter Anforderung und drei "
            "Spannung-Dehnung-Analysen. «Aus dem Balkensystem» nimmt die massgebenden Stellen "
            "eines Rahmens im Raum als weitere Lastfälle. Im Feld geht die Biegung nicht auf: "
            "Querkraft und Torsion ziehen den Kasten längs."), name="Kastenträger",
                 verfehlt=("Biegung und Normalkraft – Feld",)),
        Beispiel("Stütze mit Knicken", PRUEF, (
            "Eine Stütze 400 × 400 mm, einachsig gerechnet, mit charakteristischen Werten: "
            "Druck und Zug, Knicken nach unten und zur Seite mit Kriechen, eine Analyse aus "
            "vorgegebenen Randdehnungen und die Biegesteifigkeit unter Druck."), name="Stütze"),
        Beispiel("Spannbeton", PRUEF, (
            "Ein Träger 400 × 800 mm mit drei Spanngliedern aus Y1860: vier Litzen im Verbund, "
            "eines ohne Verbund mit eingegebener Fläche und eigenen Faktoren der Vorspannung, "
            "zwei schlaffe mit Restfestigkeit. Am Auflager trägt das um 5° geneigte Glied die "
            "Querkraft mit, das um −4° geneigte wirkt ihr entgegen. Bei der Duktilität gilt die "
            "Regel über x/d nicht, wo Spannstahl in der Zugzone liegt, unten und links. Nach "
            "rechts zieht nur Betonstahl: dort geht x/d = 0.49 über die Grenze 0.35."),
                 verfehlt=("Duktilität – Zug rechts",)),
        Beispiel("Stahlträger", PRUEF, (
            "Ein IPE 600 aus S355 nach SIA 263 in jeder Querschnittsklasse: im Feld plastisch "
            "und schief, mit einer Querkraft, die dem Steg Fläche nimmt; mit mehr Druck "
            "elastisch und am wirksamen Querschnitt. Dazu Knicken und Kippen, einmal seitlich "
            "gehalten.")),
        Beispiel("Holzträger", PRUEF, (
            "Ein Rechteck 160 × 400 mm aus GL24h in Feuchteklasse 2 nach SIA 265: Zug, Druck und "
            "Biegung, Querkraft in beiden Richtungen mit Torsion, eine stossartige Last und der "
            "Beiwert der Höhe. Dazu Knicken und Kippen eines Stabs.")),
        Beispiel("Verbundträger", PRUEF, (
            "Ein HEA 300 aus S460 unter einer Betonplatte 1500 × 120 mm, Beton auch zwischen "
            "den Flanschen, nach SIA 264. Im Feld plastisch und schief, an der Stütze mit "
            "gezogenem Betonstahl, dazu reiner Zug, reiner Druck und ein Druck über dem "
            "Widerstand, der nicht aufgeht. Bei Druck mit Biegung liegt x_p/h über 0.4: dort "
            "rechnet das Werkzeug den Biegewiderstand nicht, der Fall bleibt grau."),
                 verfehlt=("Biegung und Normalkraft – Zu viel Druck",),
                 grau=("Biegung und Normalkraft – Druck mit Biegung",)),
        Beispiel("Verbundträger mit Dübeln", PRUEF, (
            "Ein IPE 400 aus S355 unter einer Platte 2000 × 150 mm, verbunden mit "
            "Kopfbolzendübeln: im Feld teilverdübelt, mit zu wenig Dübeln nicht erfüllt, an der "
            "Stütze voll verdübelt. Dazu der Schubfluss in zwei Schnitten – längs der Oberkante "
            "des Profils ist er die Kraft, die die Dübel je Meter tragen. Grau bleiben zwei "
            "Fälle, denen die Zahl der Dübel oder L_e fehlt, und der Nachweis als "
            "Verbundstütze: einen Träger unter einer Platte rechnet das Werkzeug nicht als "
            "Stütze."),
                 verfehlt=("Verdübelung – Feld, zu wenig Dübel",),
                 grau=("Verdübelung – Ohne Zahl", "Verdübelung – Ohne L_e",
                       "Verbundstütze – Als Stütze")),
        Beispiel("Verbundstütze", PRUEF, (
            "Ein HEB 300 aus S355, ganz einbetoniert in 500 × 500 mm, mit vier ⌀20 in den Ecken: "
            "Knicken einachsig, zweiachsig und zentrisch, um y gehalten – und Fälle, die grau "
            "bleiben, weil die Stütze zu schlank ist, oder die ausknicken."),
                 verfehlt=("Verbundstütze – Knickt aus",),
                 grau=("Verbundstütze – Knicklänge zu lang", "Verbundstütze – Zu schlank")),
        Beispiel("Gefülltes Rohr", PRUEF, (
            "Ein Rundrohr 219.1 × 8 aus S355, gefüllt mit Beton und vier ⌀16: im Rohr zählt der "
            "Beton ganz, nicht nur zu 85 %. Knicken unter Druck und Biegung.")),
        Beispiel("Blechverbunddecke", PRUEF, (
            "Eine Decke auf einem Profilblech SE 350 G unter 140 mm Beton, das Endfeld einer "
            "durchlaufenden Decke: im Feld Biegung, Querkraft und Längsschub. An der Stütze "
            "trägt ohne Betonstahl nichts den Zug."),
                 verfehlt=("Biegung und Normalkraft – Stütze ohne Bewehrung",)),
        Beispiel("Hinterschnittene Blechdecke", PRUEF, (
            "Eine Decke von 200 mm auf hinterschnittenen Rippen, oben ⌀10 alle 150 mm, ein "
            "Innenfeld unter zwei Einzellasten. An der Stütze trägt der Betonstahl; ein Fall "
            "mit Biegung um z zeigt, dass die Decke nur in einer Richtung trägt. Die Querkraft "
            "bleibt grau: so hohe Rippen rechnet das Werkzeug dafür noch nicht."),
                 grau=("Querkraft – Stütze", "Querkraft – Feld")),
    ),
    "balkensysteme": (
        Beispiel("Durchlaufträger", EINFACH, (
            "Ein Balken 300 × 600 mm über drei Felder von 5, 6 und 5 m. Das Eigengewicht rechnet "
            "das System selbst, die Auflast liegt auf allen Feldern, die Nutzlast nur auf dem "
            "mittleren. Kombiniert in Tragsicherheit und Gebrauch: Momente, Querkräfte, "
            "Lagerkräfte und die Durchbiegung.")),
        Beispiel("Rahmen", START, (
            "Zwei Stützen von 4 m und ein Riegel von 6 m, der Riegel mit dem Querschnitt eines "
            "Unterzugs aus der Querschnittsanalyse. Links eingespannt, rechts eine "
            "Pendelstütze; Eigengewicht, Auflast und Wind, kombiniert in Tragsicherheit und "
            "Gebrauch.")),
        Beispiel("Alles einmal", PRUEF, (
            "Jede Vorlage eines Querschnitts, Stahlprofile um beide Achsen, Kennwerte von Hand, "
            "eine Platte und eine Querschnittsanalyse als Querschnitt, ein eigenes Material; "
            "Gelenke, Federn am Lager, Bettung und feste Linienlager; jede Art Last, auch "
            "projiziert.")),
        Beispiel("Beweglich", PRUEF, (
            "Ein Träger auf zwei Rollen: nichts hält ihn waagrecht. Statt Zahlen sagt das "
            "System, was ihm fehlt.")),
    ),
    "balkensysteme3d": (
        Beispiel("Rahmen im Raum", EINFACH, (
            "Vier Stützen 300 × 300 mm, am Fuss eingespannt, und ein Kranz aus Riegeln "
            "300 × 500 mm über 6 × 4 m. Das Eigengewicht von selbst, eine Nutzlast auf den "
            "Riegeln und Wind in y an zwei Ecken: Momente um beide Achsen, Normalkräfte, "
            "Verschiebung und Lagerkräfte.")),
        Beispiel("Raumrahmen", PRUEF, (
            "Stützen aus Beton, Stahl und Holz mit je anderem Lager, Riegel in x und y – einer "
            "gedreht, einer mit Gelenk –, ein geneigter Kragarm und ein gebetteter "
            "Fundamentbalken. Querschnitte nach Vorlage, als Profil, von Hand, aus einer Platte "
            "und aus einer Querschnittsanalyse; Lasten in jeder Richtung, Torsion und Lasten an "
            "Knoten.")),
    ),
    "decken": (
        Beispiel("Kolloquium 4", PRUEF, (
            "Eine Platte 9 × 5.5 m auf einer Wand und drei Stützen, mit Trägern in zwei Stufen, "
            "nach der Streifenmethode mit festen 30 % in x. Eine Last von 18.6 kN/m² samt "
            "Eigengewicht; dazu m_x, m_y, die Lagerkräfte und M und V des Trägers, der auf den "
            "anderen liegt.")),
        Beispiel("Kolloquium 4 nach FEM", PRUEF, (
            "Dieselbe Platte nach der FEM im Netz von 0.5 m, ein Träger 300 mm unter der "
            "Platte: jedes Bild der Platte, auch die Durchbiegung, ein Schnitt quer durch die "
            "Felder und M und V eines Trägers.")),
        Beispiel("Jede Wahl", PRUEF, (
            "Zwei Platten verschiedener Dicke in einem L, von selbst in Streifen geteilt, mit "
            "einer Zone, einer eingespannten Wand, einem Rand an einer Symmetrieachse und einer "
            "Stütze mit Stützenbereich von Hand; daneben eine schiefe Platte, deren Streifen "
            "ihren Rändern folgen. Lasten auf einer ganzen Platte, gezeichnet, längs einer "
            "Linie und an einem Punkt.")),
    ),
    "durchstanzstellen": (
        Beispiel("Innenstütze", PRUEF, (
            "Eine Innenstütze 400 × 400 mm mit 900 kN und einer Flächenlast: ohne "
            "Durchstanzbewehrung geht es nicht, das Werkzeug schlägt Leisten vor.")),
        Beispiel("Stützenkopf", EINFACH, (
            "Eine Innenstütze unter einer Platte von 240 mm mit einem Stützenkopf "
            "1200 × 1200 mm von 320 mm: gerechnet an der Stütze mit der Dicke des Kopfs und an "
            "seiner Kante mit der der Platte, je mit eigenem Urteil. Ohne den Kopf bräuchte "
            "die Stütze Durchstanzbewehrung.")),
        Beispiel("Mit Stahlpilz", PRUEF, (
            "Eine Innenstütze mit 1000 kN: so viel, dass Leisten allein nicht reichen und es "
            "einen Stahlpilz braucht.")),
        Beispiel("Randstütze", PRUEF, (
            "Eine Rundstütze ⌀450 am Rand einer Platte von 300 mm, k_e aus der Exzentrizität "
            "statt aus der Näherung.")),
        Beispiel("Eckstütze", PRUEF, (
            "Eine Eckstütze, die ohne Durchstanzbewehrung aufgeht; die Randstreifen reichen bis "
            "zum zweiten Rand.")),
        Beispiel("Randstütze in Stufe 3", PRUEF, (
            "Näherungsstufe 3 mit Momenten und r_s von Hand: senkrecht zum Rand steigt r_s auf "
            "zwei Drittel der Breite des Stützstreifens.")),
        Beispiel("Ovalstütze", PRUEF, (
            "Eine lange Ovalstütze 1200 × 300 mm in einer Bodenplatte von 400 mm, Stufe 3 mit "
            "Momenten von Hand und eine Aussparung neben der Ecke.")),
        Beispiel("Wandende", PRUEF, (
            "Das Ende einer Wand von 250 mm: ohne Durchstanzbewehrung geht es "
            "nicht auf. Stufe 2 rechnet hier wie Stufe 1, und einen Vorschlag für die "
            "Bewehrung gibt es noch nicht."),
                 verfehlt=("Durchstanzen – ohne Durchstanzbewehrung",)),
        Beispiel("Wandecke", PRUEF, (
            "Die Ecke zweier Wände von 250 mm: ohne Durchstanzbewehrung geht es "
            "nicht auf. Stufe 2 rechnet hier wie Stufe 1, und einen Vorschlag für die "
            "Bewehrung gibt es noch nicht."),
                 verfehlt=("Durchstanzen – ohne Durchstanzbewehrung",)),
    ),
    "fachwerkmodelle": (
        Beispiel("Wandscheibe mit Türe", PRUEF, (
            "Eine Wandscheibe 6 × 3 m mit einer Türe, links fest, rechts auf Rollen, oben zwei "
            "Lasten, eine schräg. «Fachwerk suchen» findet im Raster von 1 m das leichteste "
            "Fachwerk – Runde um Runde, zum Zusehen.")),
        Beispiel("Zug nur waagrecht und senkrecht", PRUEF, (
            "Dieselbe Wand mit «Zug nur waagrecht und senkrecht»: Zugstäbe liegen wie eine "
            "Bewehrung. Im Raster von 1 m ginge so kein Fachwerk auf, darum 0.5 m. Dann "
            "«Fachwerk suchen»."), name="Wandscheibe, Zug waagrecht und senkrecht"),
        Beispiel("Nach SIMP", PRUEF, (
            "Dieselbe Wand nach dem Verfahren SIMP im Netz von 0.2 m: «Fachwerk suchen» "
            "verteilt das Material zur steifsten Form, und daraus liest das Werkzeug ein "
            "Fachwerk."), name="Wandscheibe mit Türe, SIMP"),
    ),
    "mauerwerke": (
        Beispiel("Wand mit Öffnungen", PRUEF, (
            "Eine Wand 6 × 2.7 m aus Kalksandstein, 175 mm, mit einer Türe und zwei Fenstern, "
            "über ihnen ein Betonsturz und ein vorfabrizierter. Die Decke liegt 20 mm ausmittig "
            "auf; Wind in der Ebene und quer, Erdbeben quer zur Wand. Sie trennt zwei "
            "Brandabschnitte mit REI 60. Im Erdbeben ist die Normalkraft in zwei Pfeilern "
            "etwas zu hoch."), name="Wand aus Kalksandstein",
                 verfehlt=("Normalkraftniveau – P2 – GZT Erdbeben",
                           "Normalkraftniveau – P3 – GZT Erdbeben")),
        Beispiel("Pfeiler", PRUEF, (
            "Ein Pfeiler 1.5 × 2.6 m, 150 mm, am Kopf eingespannt und am Fuss gelenkig, 15 mm "
            "neben der Mitte."), name="Pfeiler aus Kalksandstein"),
        Beispiel("Wand zwischen Querwänden", PRUEF, (
            "Eine Wand zwischen zwei Querwänden: den Wind trägt sie auch über ein waagrechtes "
            "Gewölbe. Als Aussenwand liegt die Decke nur auf 125 mm ihrer Dicke.")),
        Beispiel("Kellerwand am Hang", PRUEF, (
            "Eine Kellerwand 2 × 2.6 m, 150 mm: die Decke liegt 45 mm neben der Mitte, und der "
            "Hang schiebt das Haus ständig in ihrer Ebene, mit hoher Anforderung an die "
            "Verformung. Der Schub am Fuss geht nicht auf, und im Gebrauch reisst sie etwas zu "
            "weit auf."),
                 verfehlt=("Schub – P1 – GZT", "Rissbreite – P1 – GZG quasi-ständig")),
    ),
    "grundbrueche": (
        Beispiel("Einzelfundament", START, (
            "Ein Fundament 2.0 × 2.5 m, 1.2 m tief in drainiertem Boden mit φ'_k = 32°, das "
            "Grundwasser tiefer als der Gleitkörper. Erfüllt."), name="Fundament Stütze"),
        Beispiel("Am Hang", PRUEF, (
            "Drainiert mit Kohäsion, geneigter Sohle, geneigtem Gelände, einer Auflast und dem "
            "Wasser im Gleitkörper. Die steile Kombination ist so schräg, dass ein Faktor der "
            "Lastneigung unter null fiele: dort gehen Grundbruch und Gleiten nicht auf."),
                 name="Hang",
                 verfehlt=("Grundbruch – Steil", "Gleiten – Steil")),
        Beispiel("Wasser über der Sohle", PRUEF, (
            "Ein Fundament 1.5 × 1.5 m, das Grundwasser über der Sohle: unter Wasser wiegt der "
            "Boden weniger, und der Grundbruch geht nicht auf."), name="Ufer",
                 verfehlt=("Grundbruch – Tragsicherheit",)),
        Beispiel("Langer Streifen", PRUEF, (
            "Ein Streifen 2 × 20 m, das Grundwasser auf der Höhe der Sohle."), name="Kai"),
        Beispiel("Undrainiert", PRUEF, (
            "Undrainierter Ton mit geneigter Sohle und geneigtem Gelände. Eine Kombination ist "
            "so schräg, dass es keinen Grundbruchwiderstand gibt – grau –, und das Gleiten geht "
            "nicht auf."), name="Seeton",
                 verfehlt=("Gleiten – Zu schräg",),
                 grau=("Grundbruch – Zu schräg",)),
        Beispiel("Tief eingebunden", PRUEF, (
            "Undrainierter Ton, ein Fundament 1.2 × 1.2 m, 2 m tief eingebunden. Der Grundbruch "
            "geht nicht auf."), name="Schacht",
                 verfehlt=("Grundbruch – Tragsicherheit",)),
    ),
    "setzungen": (
        Beispiel("Einzelfundament", START, (
            "Ein Fundament 2.0 × 2.5 m: bis zur Sohle 1.2 m Aushub – so weit belastet es den "
            "Boden wieder –, der Rest der Pressung belastet ihn zum ersten Mal. Unter dem Kies "
            "ein weicher Silt, darunter Moräne."), name="Fundament Stütze"),
        Beispiel("Starres Bauwerk", PRUEF, (
            "Das Beispiel der Tabelle 8.4 aus dem Buch von Lang, Huder, Amann und Puzrin: ein "
            "starres Bauwerk 15 × 8 m auf Kiessand über Ton. Mit 20 mm zulässiger Setzung geht "
            "es knapp nicht auf."), name="Bauwerk",
                 verfehlt=("Setzung – starr, Punkt K",)),
        Beispiel("Damm", PRUEF, (
            "Ein schlaffer Damm 6 × 40 m auf Auffüllung, Seeton und Ton, mit Wiederbelastung.")),
    ),
    "pfaehle": (
        Beispiel("Bohrpfahl", START, (
            "Ein Bohrpfahl ⌀900, 12 m lang, durch eine Auffüllung, die nicht trägt, und Kies bis "
            "in die Moräne, am Kopf auch quer belastet. Erfüllt."), name="Pfahl Stütze"),
        Beispiel("Im Kies", PRUEF, (
            "Ein Bohrpfahl im Kies, das Grundwasser teilt eine Schicht. Sein Fuss schert "
            "örtlich ab, in der Moräne liegt K über K_0, und er wird auch gezogen und am frei "
            "drehbaren Kopf quer und mit einem Moment belastet."), name="Kies, örtlich"),
        Beispiel("Im Ton", PRUEF, (
            "Ein Bohrpfahl ⌀1200 im Ton, undrainiert an Mantel und Fuss, der Kopf eingespannt. "
            "Auf Druck geht er nicht auf."), name="Ton, undrainiert",
                 verfehlt=("Äusserer Pfahlwiderstand – Druck",)),
        Beispiel("Mikropfahl aus einem Versuch", PRUEF, (
            "Ein Mikropfahl mit Rohr, sein Widerstand aus einem statischen Versuch: ohne "
            "Schichten und darum ohne Steifigkeit, mit Abrostung und η_i über dem Regelwert."),
                 name="Mikropfahl, Versuch"),
        Beispiel("Mikropfahl mit Vollstab", PRUEF, (
            "Ein Mikropfahl mit Vollstab, die Mantelreibung aus dem geotechnischen Bericht, der "
            "Spitzendruck eingegeben. Schon leicht quer belastet trägt er nicht: ein gezogener "
            "Stab hält quer wenig."), name="Mikropfahl, Stab",
                 verfehlt=("Äusserer Pfahlwiderstand quer – Zug", "Bettungskraft am Pfahl – Zug")),
    ),
    "boeschungen": (
        Beispiel("Hang", PRUEF, (
            "Ein Hang 1 : 2 über einer Tonschicht, das Grundwasser auf der Höhe des Fusses. Ein "
            "Gleitkreis und ein Gleitpolygon von Hand, dazu ein Suchraster: es findet einen "
            "ungünstigeren Kreis und von ihm aus ein Gleitpolygon nach Janbu tiefer im Ton.")),
        Beispiel("Beispiel 17.12", PRUEF, (
            "Der Hang aus Beispiel 17.12 des Buchs von Lang, Huder, Amann und Puzrin, nach "
            "Fellenius; F mit charakteristischen Werten steht zur Auskunft unter dem Nachweis. "
            "Ein Suchraster findet einen ungünstigeren Kreis.")),
        Beispiel("Baugrube", PRUEF, (
            "Eine Baugrube, 6 m tief, mit einer Wand und einem vorgespannten Anker, dahinter "
            "eine Last. Wand und Anker halten im Gleitkreis mit.")),
        Beispiel("Rasche Absenkung", PRUEF, (
            "Ein Ufer 1 : 3: der See wird rasch von 7 m auf 1 m abgesenkt."), name="Ufer"),
        Beispiel("Hang im Erdbeben", PRUEF, (
            "Ein Hang 1 : 1.5 im Erdbeben, nach Fellenius, mit Verkehr auf der Krone: vier "
            "Lastfälle, ein Kreis und ein Polygon.")),
        Beispiel("Unendlich lange Böschung", PRUEF, (
            "Die unendlich lange Böschung aus Kap. 9.1.8 des Buchs: das Wasser strömt "
            "hangparallel bis zur Oberfläche, und mit Bemessungswerten geht sie nicht auf."),
                 name="Hang ohne Ende",
                 verfehlt=("Geländebruch – Hang",)),
        Beispiel("Unendlich lang im Erdbeben", PRUEF, (
            "Eine unendlich lange Böschung im Erdbeben, das Wasser hangparallel 1.5 m unter "
            "dem Gelände."), name="Hang ohne Ende im Erdbeben"),
    ),
    "erdbeben": (
        Beispiel("Wohnhaus", START, (
            "Vier Geschosse auf einem Kern aus vier getrennten Wänden, gezeichnet in der "
            "Querschnittsanalyse: jede Wand zählt um ihren eigenen Schwerpunkt, und am Fuss "
            "trägt jede ihren Anteil. Grund- und Aufriss sind regelmässig – erfüllt.")),
        Beispiel("Schwingzeit von Hand", PRUEF, (
            "T₁ von Hand und ohne Kern: die Kräfte je Geschoss bleiben ohne Verteilung auf "
            "Wände. In y ist T₁ länger als 4·T_C, der Grundriss ist nicht regelmässig und das "
            "Dach schwerer als das Erdgeschoss – das Verfahren gilt hier nicht."),
                 name="Lager, von Hand",
                 verfehlt=("Ersatzkraftverfahren – Richtung y",),
                 grau=("Ersatzkraftverfahren – Regelmässigkeit",)),
        Beispiel("Turm", EINFACH, (
            "Acht Geschosse auf einem Kern aus einer Winkelwand, deren y und z keine "
            "Hauptachsen sind – ein grauer Hinweis sagt es. In y schwingt der Turm so langsam, "
            "dass das Ersatzkraftverfahren nicht mehr gilt."),
                 verfehlt=("Ersatzkraftverfahren – Richtung y",)),
        Beispiel("Kern ohne Querschnitt", PRUEF, (
            "Ein Gebäude, dessen Dach noch keinen Kern hat: statt zu rechnen sagt es, was "
            "fehlt.")),
    ),
    "skripte": (
        Beispiel("Erstes Diagramm", EINFACH, (
            "Ein Diagramm mit dem Modul «zeichnen»: Linie, Achsen, Gitter und Legende, ohne "
            "Download.")),
        Beispiel("Eine Platte rechnen", EINFACH, (
            "Eine Platte ganz in Python: Projekt, Materialien und Einwirkungen anlegen, rechnen, "
            "die Zusammenfassung drucken und jeden Erfüllungsgrad einzeln lesen.")),
        Beispiel("Wie dick muss die Decke sein?", EINFACH, (
            "Eine kleine Studie: dieselbe Decke in sieben Dicken rechnen, den kleinsten "
            "Erfüllungsgrad zeichnen und sagen, ab welcher Dicke alles aufgeht.")),
        Beispiel("Momentenlinie", EINFACH, (
            "Ein Träger als Balkensystem in Python: rechnen, die Momentenlinie aus dem Verlauf "
            "zeichnen und gegen q·L²/8 prüfen.")),
    ),
}


def angebot(liste: str) -> List[Dict[str, Any]]:
    """
    Die Beispiele einer App, wie die Oberfläche sie anbietet: Schlüssel,
    Titel, Beschreibung und die Listen der anderen Apps, deren Sandbox es mit
    füllt (``dazu``) -- das sagt das Fenster, bevor man lädt.
    """
    return [{"schluessel": b.schluessel, "titel": b.titel, "beschreibung": b.beschreibung,
             "dazu": list(_teile(b, liste))[1:]} for b in _beispiele(liste)]


@dataclass
class Geladen:
    """Was :func:`laden` ins Projekt brachte."""

    sandboxen: Dict[str, Any]
    """Je Liste einer App ihre neue Sandbox -- zuerst die des Beispiels."""

    materialien: List[MaterialEintrag]
    """Was das Projekt dafür an Materialien neu bekam."""


def laden(projekt: Projekt, liste: str, schluessel: str, sprache: str = "de") -> Geladen:
    """
    Legt das Beispiel ``schluessel`` (:attr:`Beispiel.schluessel`) der App
    ``liste`` in ihre Sandbox: an deren Platz und mit deren Kennung, wie
    :meth:`~Projekt.sandbox_zuruecksetzen`.
    Was es braucht, kommt in die Sandbox der App, in die es gehört -- jede
    App hat nur eine, darum nimmt ein Beispiel aus jeder App höchstens einen
    Eintrag (:func:`_teile`). Ein Material nimmt es aus dem Projekt, wenn es
    dort dasselbe gibt; sonst kommt eine Kopie dazu.

    Die Verweise schreibt es um, wo sie stehen: jeder Text des Eintrags, der
    gleich der Kennung eines Materials oder Bauteils der Quelle ist, und jeder
    solche Schlüssel -- der Wertesatz je Material etwa. Das geht, weil eine
    Kennung im Projekt nur einmal vorkommt und die Kennungen in einem
    Eintrag gross geschrieben sind (``L1``, ``P2``).

    Eine Sandbox, die es noch nicht gab, und der Satz, mit welchem Beispiel
    eine kam, stehen in ``sprache``. Das Beispiel selbst kommt, wie es
    gebaut ist.
    """
    beispiel = next((b for b in _beispiele(liste) if b.schluessel == schluessel), None)
    if beispiel is None:
        raise ProjektFehler(f"Ein Beispiel «{schluessel}» gibt es hier nicht.")
    quelle = beispiel.quelle()
    teile = _teile(beispiel, liste)
    roh = {app: eintrag.als_dict() for app, eintrag in teile.items()}
    karte, neu = _materialien(projekt, quelle, roh.values())
    for app, eintrag in teile.items():
        if app not in projekt.sandboxen:
            projekt.sandbox_zuruecksetzen(app, sprache)
        karte[eintrag.kennung] = projekt.sandboxen[app]
    sandboxen = {}
    for app, d in roh.items():
        klasse = APPLISTEN[app][0]
        d = {**_umschreiben(d, karte), "name": SANDBOX}
        if "beschreibung" in {f.name for f in dataclasses.fields(klasse)}:
            d["beschreibung"] = (beispiel.beschreibung if app == liste else T(
                "Kam mit dem Beispiel «{titel}» ({app}).", titel=beispiel.titel,
                app=APPLISTEN[liste][0].BEZEICHNUNG).auf(sprache))
        sandbox = klasse.aus_dict(d)
        eintraege = getattr(projekt, app)
        eintraege[[e.kennung for e in eintraege].index(sandbox.kennung)] = sandbox
        sandboxen[app] = sandbox
    return Geladen(sandboxen, neu)


def _beispiele(liste: str) -> Tuple[Beispiel, ...]:
    if liste not in SAMMLUNG:
        raise ProjektFehler(f"Beispiele hat jede App ausser den Materialien – eine Liste "
                            f"'{liste}' gibt es dafür nicht. Möglich sind: {', '.join(SAMMLUNG)}.")
    return SAMMLUNG[liste]


def _teile(beispiel: Beispiel, liste: str) -> Dict[str, Any]:
    """
    Je Liste einer App, was das Beispiel aus ihr braucht: zuerst es selbst,
    dann was es nimmt, auch über Umwege (:meth:`~Projekt.bezuege_von`). Ein
    Skript nimmt nichts, es ist kein Bauteil.
    """
    quelle = beispiel.quelle()
    name = beispiel.name or beispiel.schluessel
    eintrag = next(e for e in getattr(quelle, liste) if e.name == name)
    teile = {liste: eintrag}
    bezuege = quelle.bezuege_von(eintrag.kennung) if isinstance(eintrag, BauteilEintrag) else []
    for kennung in bezuege:
        app = next(a for a in APPLISTEN if any(e.kennung == kennung for e in getattr(quelle, a)))
        if app in teile:
            raise ProjektFehler(f"Das Beispiel «{beispiel.titel}» braucht zwei Einträge der App "
                                f"{APPLISTEN[app][0].BEZEICHNUNG} – ihre Sandbox fasst nur einen.")
        teile[app] = quelle.bauteil(kennung)
    return teile


def _materialien(projekt: Projekt, quelle: Projekt, roh: Iterable[Any]
                 ) -> Tuple[Dict[str, str], List[MaterialEintrag]]:
    """
    Je Material der Quelle, auf das ``roh`` zeigt, die Kennung desselben im
    Projekt -- fehlt es, kommt eine Kopie dazu, unter einer freien Kennung.
    """
    vorkommen = set(_texte(list(roh)))
    karte: Dict[str, str] = {}
    neu: List[MaterialEintrag] = []
    for m in quelle.materialien:
        if m.kennung not in vorkommen:
            continue
        ziel = next((z for z in projekt.materialien if _ohne_kennung(z) == _ohne_kennung(m)), None)
        if ziel is None:
            if any(z.anzeigename == m.anzeigename for z in projekt.materialien):
                raise ProjektFehler(f"Das Beispiel braucht {m.anzeigename} – im Projekt heisst "
                                    f"schon ein anderes Material so. Umbenennen, dann geht es.")
            ziel = copy.deepcopy(m)
            ziel.kennung = projekt.freie_kennung(MATERIALARTEN[m.art].kennung)
            projekt.materialien.append(ziel)
            neu.append(ziel)
        karte[m.kennung] = ziel.kennung
    return karte, neu


def _ohne_kennung(m: MaterialEintrag) -> Dict[str, Any]:
    """Was ein Material ausmacht -- alles ausser der Kennung; der Name, wie er angezeigt wird."""
    return {**m.als_dict(), "kennung": "", "name": m.anzeigename}


def _texte(wert: Any) -> Iterator[str]:
    """Jeder Text in ``wert``, auch jeder Schlüssel."""
    if isinstance(wert, str):
        yield wert
    elif isinstance(wert, (list, tuple)):
        for w in wert:
            yield from _texte(w)
    elif isinstance(wert, dict):
        for k, w in wert.items():
            yield k
            yield from _texte(w)


def _umschreiben(wert: Any, karte: Dict[str, str]) -> Any:
    """``wert`` mit jedem Text und Schlüssel, der in ``karte`` steht, ersetzt."""
    if isinstance(wert, str):
        return karte.get(wert, wert)
    if isinstance(wert, (list, tuple)):
        return type(wert)(_umschreiben(w, karte) for w in wert)
    if isinstance(wert, dict):
        return {karte.get(k, k): _umschreiben(w, karte) for k, w in wert.items()}
    return wert
