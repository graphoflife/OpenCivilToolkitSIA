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

from opencivil.core.sprache import T, auf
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
        Beispiel(T("Geschossdecke"), START, (
            T("Eine Decke von 300 mm aus C30/37 und B500B: die Bewehrung in y aussen, die in x "
              "innen, mit einer Zulage in der zweiten Lage. Drei Einwirkungen – im Feld, im Feld "
              "mit Druck und über der Stütze – und die Durchbiegung im Feld. Alles erfüllt.")),
                 name="Decke über EG"),
        Beispiel(T("Alle Nachweise"), PRUEF, (
            T("Jeder Nachweis der Platte auf einmal: erhöhte Anforderung an die Risse mit allen "
              "Schaltern, Bügel als Querkraftbewehrung, Knicken einer Wand, die Durchbiegung im "
              "Feld und am Kragarm, Stahlspannungen häufig und quasi-ständig, dazu vier "
              "Spannung-Dehnung-Analysen. Nicht auf gehen die Zwängung aus Normalkraft, knapp, "
              "und das spröde Versagen unter Zug: oben reicht ⌀12 dafür nicht.")), name="Decke",
                 verfehlt=("Risse: Zwängung Normalkraft x – 3. Lage",
                           "Sprödes Versagen unter Zug x – 3. Lage")),
        Beispiel(T("Streifen von 500 mm"), PRUEF, (
            T("Eine Platte als Streifen von 500 mm: M und N gelten je Streifen, V je Meter. Die "
              "Bewehrung in x liegt aussen, die Querkraft trägt ohne Bügel. Im Feld geht sie "
              "nicht auf, die Durchbiegung auch nicht, und unter Dauerlast fliesst der Stahl – so "
              "sieht aus, was nicht erfüllt ist.")), name="Dach",
                 verfehlt=("Biegung und Normalkraft x – Feld",
                           "Risse: Quasi-ständige Lastfälle x – Dauerlast", "Verformung x – Feld")),
        Beispiel(T("Rechenarten"), PRUEF, (
            T("Wie der Beton rechnet, je Nachweis gewählt: die Tragsicherheit präzise mit der "
              "Parabel und charakteristischen Werten, die Stahlspannungen einmal mit dem "
              "Spannungsblock 0.85·x und einmal präzise, das Knicken mit eigener Wahl für "
              "Verformung und Widerstand.")), name="Parabel"),
        Beispiel(T("Spannungsblock"), PRUEF, (
            T("Die Tragsicherheit mit dem Spannungsblock 0.85·x. Eine Einwirkung hält das Moment "
              "fest: die Probe zeigt dann, wie weit die Normalkraft noch wachsen darf. Die "
              "Stahlspannung von Hand, das Knicken einer Wand.")), name="Block"),
        Beispiel(T("Kürzester Abstand"), PRUEF, (
            T("Eine Einwirkung mit viel Druck, deren Erfüllungsgrad am kürzesten Abstand zur "
              "Linie des Widerstands gemessen wird. Dazu ⌀40 in y unter der x-Bewehrung: die "
              "x-Bewehrung liegt so hoch, dass sie nicht mehr fliesst.")), name="Konsole"),
        Beispiel(T("Gemischte Werte"), PRUEF, (
            T("Je Material eigene Werte: in der Tragsicherheit der Beton charakteristisch und der "
              "Stahl mit Bemessungswerten – ein Widerstand heisst dann R –, in der Stahlspannung "
              "umgekehrt. Dazu eine Spannung-Dehnung-Analyse.")), name="Gemischt"),
    ),
    "querschnittsanalysen": (
        Beispiel(T("Unterzug mit Torsion"), START, (
            T("Ein Unterzug 300 × 600 mm, gezeichnet. Vier Schubwände auf der Bügelachse "
              "schliessen eine Zelle, so trägt er Torsion; jede Wand kreuzt einen Schenkel des "
              "Bügels. Ein Lastfall mit Biegung, Querkraft und Torsion.")), name="Unterzug"),
        Beispiel(T("Kastenträger"), PRUEF, (
            T("Ein Kasten 800 × 600 mm mit Aussparung und Bewehrung jeder Art: Stablinien nach "
              "Teilung und nach Anzahl, eine verschmierte Fläche und ein einzelner Stab. Vier "
              "Schubwände tragen Torsion; dazu schiefe Biegung und Längszug mit dem "
              "Spannungsblock, jeder Gebrauchsnachweis bei erhöhter Anforderung und drei "
              "Spannung-Dehnung-Analysen. «Aus dem Balkensystem» nimmt die massgebenden Stellen "
              "eines Rahmens im Raum als weitere Lastfälle. Im Feld geht die Biegung nicht auf: "
              "Querkraft und Torsion ziehen den Kasten längs.")), name="Kastenträger",
                 verfehlt=("Biegung und Normalkraft – Feld",)),
        Beispiel(T("Stütze mit Knicken"), PRUEF, (
            T("Eine Stütze 400 × 400 mm, einachsig gerechnet, mit charakteristischen Werten: "
              "Druck und Zug, Knicken nach unten und zur Seite mit Kriechen, eine Analyse aus "
              "vorgegebenen Randdehnungen und die Biegesteifigkeit unter Druck.")), name="Stütze"),
        Beispiel(T("Spannbeton"), PRUEF, (
            T("Ein Träger 400 × 800 mm mit drei Spanngliedern aus Y1860: vier Litzen im Verbund, "
              "eines ohne Verbund mit eingegebener Fläche und eigenen Faktoren der Vorspannung, "
              "zwei schlaffe mit Restfestigkeit. Am Auflager trägt das um 5° geneigte Glied die "
              "Querkraft mit, das um −4° geneigte wirkt ihr entgegen. Bei der Duktilität gilt die "
              "Regel über x/d nicht, wo Spannstahl in der Zugzone liegt, unten und links. Nach "
              "rechts zieht nur Betonstahl: dort geht x/d = 0.49 über die Grenze 0.35.")),
                 verfehlt=("Duktilität – Zug rechts",)),
        Beispiel(T("Stahlträger"), PRUEF, (
            T("Ein IPE 600 aus S355 nach SIA 263 in jeder Querschnittsklasse: im Feld plastisch "
              "und schief, mit einer Querkraft, die dem Steg Fläche nimmt; mit mehr Druck "
              "elastisch und am wirksamen Querschnitt. Dazu Knicken und Kippen, einmal seitlich "
              "gehalten."))),
        Beispiel(T("Holzträger"), PRUEF, (
            T("Ein Rechteck 160 × 400 mm aus GL24h in Feuchteklasse 2 nach SIA 265: Zug, Druck und "
              "Biegung, Querkraft in beiden Richtungen mit Torsion, eine stossartige Last und der "
              "Beiwert der Höhe. Dazu Knicken und Kippen eines Stabs."))),
        Beispiel(T("Verbundträger"), PRUEF, (
            T("Ein HEA 300 aus S460 unter einer Betonplatte 1500 × 120 mm, Beton auch zwischen "
              "den Flanschen, nach SIA 264. Im Feld plastisch und schief, an der Stütze mit "
              "gezogenem Betonstahl, dazu reiner Zug, reiner Druck und ein Druck über dem "
              "Widerstand, der nicht aufgeht. Bei Druck mit Biegung liegt x_p/h über 0.4: dort "
              "rechnet das Werkzeug den Biegewiderstand nicht, der Fall bleibt grau.")),
                 verfehlt=("Biegung und Normalkraft – Zu viel Druck",),
                 grau=("Biegung und Normalkraft – Druck mit Biegung",)),
        Beispiel(T("Verbundträger mit Dübeln"), PRUEF, (
            T("Ein IPE 400 aus S355 unter einer Platte 2000 × 150 mm, verbunden mit "
              "Kopfbolzendübeln: im Feld teilverdübelt, mit zu wenig Dübeln nicht erfüllt, an der "
              "Stütze voll verdübelt. Dazu der Schubfluss in zwei Schnitten – längs der Oberkante "
              "des Profils ist er die Kraft, die die Dübel je Meter tragen. Grau bleiben zwei "
              "Fälle, denen die Zahl der Dübel oder L_e fehlt, und der Nachweis als "
              "Verbundstütze: einen Träger unter einer Platte rechnet das Werkzeug nicht als "
              "Stütze.")),
                 verfehlt=("Verdübelung – Feld, zu wenig Dübel",),
                 grau=("Verdübelung – Ohne Zahl", "Verdübelung – Ohne L_e",
                       "Verbundstütze – Als Stütze")),
        Beispiel(T("Verbundstütze"), PRUEF, (
            T("Ein HEB 300 aus S355, ganz einbetoniert in 500 × 500 mm, mit vier ⌀20 in den Ecken: "
              "Knicken einachsig, zweiachsig und zentrisch, um y gehalten – und Fälle, die grau "
              "bleiben, weil die Stütze zu schlank ist, oder die ausknicken.")),
                 verfehlt=("Verbundstütze – Knickt aus",),
                 grau=("Verbundstütze – Knicklänge zu lang", "Verbundstütze – Zu schlank")),
        Beispiel(T("Gefülltes Rohr"), PRUEF, (
            T("Ein Rundrohr 219.1 × 8 aus S355, gefüllt mit Beton und vier ⌀16: im Rohr zählt der "
              "Beton ganz, nicht nur zu 85 %. Knicken unter Druck und Biegung."))),
        Beispiel(T("Blechverbunddecke"), PRUEF, (
            T("Eine Decke auf einem Profilblech SE 350 G unter 140 mm Beton, das Endfeld einer "
              "durchlaufenden Decke: im Feld Biegung, Querkraft und Längsschub. An der Stütze "
              "trägt ohne Betonstahl nichts den Zug.")),
                 verfehlt=("Biegung und Normalkraft – Stütze ohne Bewehrung",)),
        Beispiel(T("Hinterschnittene Blechdecke"), PRUEF, (
            T("Eine Decke von 200 mm auf hinterschnittenen Rippen, oben ⌀10 alle 150 mm, ein "
              "Innenfeld unter zwei Einzellasten. An der Stütze trägt der Betonstahl; ein Fall "
              "mit Biegung um z zeigt, dass die Decke nur in einer Richtung trägt. Die Querkraft "
              "bleibt grau: so hohe Rippen rechnet das Werkzeug dafür noch nicht.")),
                 grau=("Querkraft – Stütze", "Querkraft – Feld")),
    ),
    "schnee_wind": (
        Beispiel(T("Halle mit Satteldach"), START, (
            T("Eine Halle auf 600 m mit einem flachen und einem steilen Dach: links bleibt der "
              "Schnee ganz liegen, rechts gleitet die Hälfte ab. Dazu die Bilder, in denen der "
              "Wind eine Seite verweht. Der Wind drückt mit 195 kN auf die Längswand und hebt das "
              "Dach an."))),
        Beispiel(T("Flachdach neben Hochbau"), PRUEF, (
            T("Ein grosses Flachdach auf 1000 m neben einem höheren Bau: An dessen Wand liegt "
              "doppelt so viel Schnee, und am Dachrand hängt er über."))),
        Beispiel(T("Pultdach mit Schneefang"), PRUEF, (
            T("Ein steiles Pultdach im Tiefland. Der Schneefang hält den Schnee, darum zählt die "
              "Neigung nicht; auf dem Gelände gilt der kleinste Wert von 0.9 kN/m²."))),
        Beispiel(T("Turm in der Stadt"), PRUEF, (
            T("36 m hoch und nur 6 m tief: So schlank ist keine Form der Norm, die Beiwerte sind "
              "eine Näherung. Und der Wind kann ihn zum Schwingen bringen; beides sagt ein "
              "Hinweis."))),
    ),
    "balkensysteme": (
        Beispiel(T("Durchlaufträger"), EINFACH, (
            T("Ein Balken 300 × 600 mm über drei Felder von 5, 6 und 5 m. Das Eigengewicht rechnet "
              "das System selbst, die Auflast liegt auf allen Feldern, die Nutzlast nur auf dem "
              "mittleren. Kombiniert in Tragsicherheit und Gebrauch: Momente, Querkräfte, "
              "Lagerkräfte und die Durchbiegung."))),
        Beispiel(T("Rahmen"), START, (
            T("Zwei Stützen von 4 m und ein Riegel von 6 m, der Riegel mit dem Querschnitt eines "
              "Unterzugs aus der Querschnittsanalyse. Links eingespannt, rechts eine "
              "Pendelstütze; Eigengewicht, Auflast und Wind, kombiniert in Tragsicherheit und "
              "Gebrauch."))),
        Beispiel(T("Hallenbinder"), START, (
            T("Ein Stahlrahmen unter dem Satteldach einer Halle, alle 5 m einer. Schnee und Wind "
              "kommen aus der App «Schnee und Wind», mal die Einflussbreite: ändert sich dort die "
              "Meereshöhe, ändern sich hier die Momente. Die Kombinationen bilden sich selbst."))),
        Beispiel(T("Alles einmal"), PRUEF, (
            T("Jede Vorlage eines Querschnitts, Stahlprofile um beide Achsen, Kennwerte von Hand, "
              "eine Platte und eine Querschnittsanalyse als Querschnitt, ein eigenes Material; "
              "Gelenke, Federn am Lager, Bettung und feste Linienlager; jede Art Last, auch "
              "projiziert."))),
        Beispiel(T("Beweglich"), PRUEF, (
            T("Ein Träger auf zwei Rollen: nichts hält ihn waagrecht. Statt Zahlen sagt das "
              "System, was ihm fehlt."))),
    ),
    "balkensysteme3d": (
        Beispiel(T("Rahmen im Raum"), EINFACH, (
            T("Vier Stützen 300 × 300 mm, am Fuss eingespannt, und ein Kranz aus Riegeln "
              "300 × 500 mm über 6 × 4 m. Das Eigengewicht von selbst, eine Nutzlast auf den "
              "Riegeln und Wind in y an zwei Ecken: Momente um beide Achsen, Normalkräfte, "
              "Verschiebung und Lagerkräfte."))),
        Beispiel(T("Raumrahmen"), PRUEF, (
            T("Stützen aus Beton, Stahl und Holz mit je anderem Lager, Riegel in x und y – einer "
              "gedreht, einer mit Gelenk –, ein geneigter Kragarm und ein gebetteter "
              "Fundamentbalken. Querschnitte nach Vorlage, als Profil, von Hand, aus einer Platte "
              "und aus einer Querschnittsanalyse; Lasten in jeder Richtung, Torsion und Lasten an "
              "Knoten."))),
    ),
    "balkensysteme_analytisch": (
        Beispiel(T("Einfacher Balken"), EINFACH, (
            T("Ein Balken der Länge L auf zwei Lagern unter der Gleichlast q: in der Mitte das "
              "Moment qL²/8 und die Verschiebung u_z = −5qL⁴/(384EI), an den Lagern je qL/2."))),
        Beispiel(T("Zweifeldträger"), EINFACH, (
            T("Zwei Felder der Länge L unter q: über der mittleren Stütze das Moment −qL²/8, in "
              "jedem Feld 9qL²/128, 3L/8 vom äusseren Lager; die Lagerkräfte 3qL/8, 5qL/4 und "
              "3qL/8."))),
        Beispiel(T("Dreieckslast"), EINFACH, (
            T("Ein Balken auf zwei Lagern unter einer Last, die von 0 auf q steigt: das grösste "
              "Moment √3·qL²/27 bei x = √3·L/3. Die grösste Durchbiegung steht nur genähert da, "
              "bei x ≈ 0.519·L – ihre Stelle löst eine Gleichung vierten Grades."))),
        Beispiel(T("Rahmen mit starrem Riegel"), EINFACH, (
            T("Zwei eingespannte Stützen der Höhe L, die sich nicht dehnen, und ein Riegel, der "
              "sich weder biegt noch dehnt (EI und EA ∞). Eine Kraft F waagrecht am Kopf: jede "
              "Stütze nimmt F/2, oben und unten mit dem Moment FL/4, und der Riegel verschiebt "
              "sich um FL³/(24EI)."))),
        Beispiel(T("Rahmen in Zeichen"), PRUEF, (
            T("Ein Rahmen mit dehnstarrem Riegel, einer doppelt so steifen Stütze mit Gelenk, "
              "einer Wegfeder und einer Drehfeder; Gleich-, Dreiecks- und Einzellast, ein "
              "Moment, ein Lager, das sich senkt, und eine Kombination – vereinfacht in EI "
              "und q."))),
        Beispiel(T("Balken mit q und F"), PRUEF, (
            T("Ein Balken unter q und einer Einzellast F, allgemein gerechnet: wo das grösste "
              "Moment liegt, hängt davon ab, wie F zu qL steht, und steht darum nicht da. Unter "
              "«Vereinfachen» lässt sich F = qL festlegen."))),
    ),
    "decken": (
        Beispiel(T("Kolloquium 4"), PRUEF, (
            T("Eine Platte 9 × 5.5 m auf einer Wand und drei Stützen, mit Trägern in zwei Stufen, "
              "nach der Streifenmethode mit festen 30 % in x. Eine Last von 18.6 kN/m² samt "
              "Eigengewicht; dazu m_x, m_y, die Lagerkräfte und M und V des Trägers, der auf den "
              "anderen liegt."))),
        Beispiel(T("Kolloquium 4 nach FEM"), PRUEF, (
            T("Dieselbe Platte nach der FEM im Netz von 0.5 m, ein Träger 300 mm unter der "
              "Platte: jedes Bild der Platte, auch die Durchbiegung, ein Schnitt quer durch die "
              "Felder und M und V eines Trägers."))),
        Beispiel(T("Jede Wahl"), PRUEF, (
            T("Zwei Platten verschiedener Dicke in einem L, von selbst in Streifen geteilt, mit "
              "einer Zone, einer eingespannten Wand, einem Rand an einer Symmetrieachse und einer "
              "Stütze mit Stützenbereich von Hand; daneben eine schiefe Platte, deren Streifen "
              "ihren Rändern folgen. Lasten auf einer ganzen Platte, gezeichnet, längs einer "
              "Linie und an einem Punkt."))),
    ),
    "durchstanzstellen": (
        Beispiel(T("Innenstütze"), PRUEF, (
            T("Eine Innenstütze 400 × 400 mm mit 900 kN und einer Flächenlast: ohne "
              "Durchstanzbewehrung geht es nicht, das Werkzeug schlägt Leisten vor."))),
        Beispiel(T("Stützenkopf"), EINFACH, (
            T("Eine Innenstütze unter einer Platte von 240 mm mit einem Stützenkopf "
              "1200 × 1200 mm von 320 mm: gerechnet an der Stütze mit der Dicke des Kopfs und an "
              "seiner Kante mit der der Platte, je mit eigenem Urteil. Ohne den Kopf bräuchte "
              "die Stütze Durchstanzbewehrung."))),
        Beispiel(T("Mit Stahlpilz"), PRUEF, (
            T("Eine Innenstütze mit 1000 kN: so viel, dass Leisten allein nicht reichen und es "
              "einen Stahlpilz braucht."))),
        Beispiel(T("Randstütze"), PRUEF, (
            T("Eine Rundstütze ⌀450 am Rand einer Platte von 300 mm, k_e aus der Exzentrizität "
              "statt aus der Näherung."))),
        Beispiel(T("Eckstütze"), PRUEF, (
            T("Eine Eckstütze, die ohne Durchstanzbewehrung aufgeht; die Randstreifen reichen bis "
              "zum zweiten Rand."))),
        Beispiel(T("Randstütze in Stufe 3"), PRUEF, (
            T("Näherungsstufe 3 mit Momenten und r_s von Hand: senkrecht zum Rand steigt r_s auf "
              "zwei Drittel der Breite des Stützstreifens."))),
        Beispiel(T("Ovalstütze"), PRUEF, (
            T("Eine lange Ovalstütze 1200 × 300 mm in einer Bodenplatte von 400 mm, Stufe 3 mit "
              "Momenten von Hand und eine Aussparung neben der Ecke."))),
        Beispiel(T("Wandende"), PRUEF, (
            T("Das Ende einer Wand von 250 mm: ohne Durchstanzbewehrung geht es "
              "nicht auf. Stufe 2 rechnet hier wie Stufe 1, und einen Vorschlag für die "
              "Bewehrung gibt es noch nicht.")),
                 verfehlt=("Durchstanzen – ohne Durchstanzbewehrung",)),
        Beispiel(T("Wandecke"), PRUEF, (
            T("Die Ecke zweier Wände von 250 mm: ohne Durchstanzbewehrung geht es "
              "nicht auf. Stufe 2 rechnet hier wie Stufe 1, und einen Vorschlag für die "
              "Bewehrung gibt es noch nicht.")),
                 verfehlt=("Durchstanzen – ohne Durchstanzbewehrung",)),
    ),
    "fachwerkmodelle": (
        Beispiel(T("Wandscheibe mit Türe"), PRUEF, (
            T("Eine Wandscheibe 6 × 3 m mit einer Türe, links fest, rechts auf Rollen, oben zwei "
              "Lasten, eine schräg. «Fachwerk suchen» findet im Raster von 1 m das leichteste "
              "Fachwerk – Runde um Runde, zum Zusehen."))),
        Beispiel(T("Zug nur waagrecht und senkrecht"), PRUEF, (
            T("Dieselbe Wand mit «Zug nur waagrecht und senkrecht»: Zugstäbe liegen wie eine "
              "Bewehrung, hier im Raster von 0.5 m. Dann «Fachwerk suchen».")),
                 name="Wandscheibe, Zug waagrecht und senkrecht"),
        Beispiel(T("Nach SIMP"), PRUEF, (
            T("Dieselbe Wand nach dem Verfahren SIMP im Netz von 0.2 m: «Fachwerk suchen» "
              "verteilt das Material zur steifsten Form, und daraus liest das Werkzeug ein "
              "Fachwerk.")), name="Wandscheibe mit Türe, SIMP"),
    ),
    "mauerwerke": (
        Beispiel(T("Wand mit Öffnungen"), PRUEF, (
            T("Eine Wand 6 × 2.7 m aus Kalksandstein, 175 mm, mit einer Türe und zwei Fenstern, "
              "über ihnen ein Betonsturz und ein vorfabrizierter. Die Decke liegt 20 mm ausmittig "
              "auf; Wind in der Ebene und quer, Erdbeben quer zur Wand. Sie trennt zwei "
              "Brandabschnitte mit REI 60. Im Erdbeben ist die Normalkraft in zwei Pfeilern "
              "etwas zu hoch.")), name="Wand aus Kalksandstein",
                 verfehlt=("Normalkraftniveau – P2 – GZT Erdbeben",
                           "Normalkraftniveau – P3 – GZT Erdbeben")),
        Beispiel(T("Pfeiler"), PRUEF, (
            T("Ein Pfeiler 1.5 × 2.6 m, 150 mm, am Kopf eingespannt und am Fuss gelenkig, 15 mm "
              "neben der Mitte.")), name="Pfeiler aus Kalksandstein"),
        Beispiel(T("Wand zwischen Querwänden"), PRUEF, (
            T("Eine Wand zwischen zwei Querwänden: den Wind trägt sie auch über ein waagrechtes "
              "Gewölbe. Als Aussenwand liegt die Decke nur auf 125 mm ihrer Dicke."))),
        Beispiel(T("Kellerwand am Hang"), PRUEF, (
            T("Eine Kellerwand 2 × 2.6 m, 150 mm: die Decke liegt 45 mm neben der Mitte, und der "
              "Hang schiebt das Haus ständig in ihrer Ebene, mit hoher Anforderung an die "
              "Verformung. Der Schub am Fuss geht nicht auf, und im Gebrauch reisst sie etwas zu "
              "weit auf.")),
                 verfehlt=("Schub – P1 – GZT", "Rissbreite – P1 – GZG quasi-ständig")),
    ),
    "grundbrueche": (
        Beispiel(T("Einzelfundament"), START, (
            T("Ein Fundament 2.0 × 2.5 m, 1.2 m tief in drainiertem Boden mit φ'_k = 32°, das "
              "Grundwasser tiefer als der Gleitkörper. Erfüllt.")), name="Fundament Stütze"),
        Beispiel(T("Am Hang"), PRUEF, (
            T("Drainiert mit Kohäsion, geneigter Sohle, geneigtem Gelände, einer Auflast und dem "
              "Wasser im Gleitkörper. Die steile Kombination ist so schräg, dass ein Faktor der "
              "Lastneigung unter null fiele: dort gehen Grundbruch und Gleiten nicht auf.")),
                 name="Hang",
                 verfehlt=("Grundbruch – Steil", "Gleiten – Steil")),
        Beispiel(T("Wasser über der Sohle"), PRUEF, (
            T("Ein Fundament 1.5 × 1.5 m, das Grundwasser über der Sohle: unter Wasser wiegt der "
              "Boden weniger, und der Grundbruch geht nicht auf.")), name="Ufer",
                 verfehlt=("Grundbruch – Tragsicherheit",)),
        Beispiel(T("Langer Streifen"), PRUEF, (
            T("Ein Streifen 2 × 20 m, das Grundwasser auf der Höhe der Sohle.")), name="Kai"),
        Beispiel(T("Undrainiert"), PRUEF, (
            T("Undrainierter Ton mit geneigter Sohle und geneigtem Gelände. Eine Kombination ist "
              "so schräg, dass es keinen Grundbruchwiderstand gibt – grau –, und das Gleiten geht "
              "nicht auf.")), name="Seeton",
                 verfehlt=("Gleiten – Zu schräg",),
                 grau=("Grundbruch – Zu schräg",)),
        Beispiel(T("Tief eingebunden"), PRUEF, (
            T("Undrainierter Ton, ein Fundament 1.2 × 1.2 m, 2 m tief eingebunden. Der Grundbruch "
              "geht nicht auf.")), name="Schacht",
                 verfehlt=("Grundbruch – Tragsicherheit",)),
    ),
    "setzungen": (
        Beispiel(T("Einzelfundament"), START, (
            T("Ein Fundament 2.0 × 2.5 m: bis zur Sohle 1.2 m Aushub – so weit belastet es den "
              "Boden wieder –, der Rest der Pressung belastet ihn zum ersten Mal. Unter dem Kies "
              "ein weicher Silt, darunter Moräne.")), name="Fundament Stütze"),
        Beispiel(T("Starres Bauwerk"), PRUEF, (
            T("Das Beispiel der Tabelle 8.4 aus dem Buch von Lang, Huder, Amann und Puzrin: ein "
              "starres Bauwerk 15 × 8 m auf Kiessand über Ton. Mit 20 mm zulässiger Setzung geht "
              "es knapp nicht auf.")), name="Bauwerk",
                 verfehlt=("Setzung – starr, Punkt K",)),
        Beispiel(T("Damm"), PRUEF, (
            T("Ein schlaffer Damm 6 × 40 m auf Auffüllung, Seeton und Ton, mit Wiederbelastung."))),
    ),
    "einzelfundamente": (
        Beispiel(T("Einzelfundament mit Moment"), PRUEF, (
            T("Ein Fundament 2.6 × 2.2 m unter einer Stütze 400 × 400 mm, 1.2 m tief im siltigen "
              "Kies über steifem Lehm, oben und unten bewehrt, die Stäbe am Rand aufgebogen. Im "
              "Wind klafft die Fuge am Rand der Sohle. Grundbruch und Setzung rechnen mit, ans "
              "Fundament gebunden. Erfüllt.")), name=T("Stütze mit Moment")),
        Beispiel(T("Vertiefung in der Bodenplatte"), PRUEF, (
            T("Eine runde Stütze ⌀400 in einer Bodenplatte von 0.3 m, darunter eine Vertiefung "
              "2.2 × 2.2 m, 0.7 m dick, mit senkrechten Seiten. Durch die Platte geht nur, was "
              "die Pressung unter der Sohle ausserhalb des Schnitts in der Platte trägt. "
              "Erfüllt.")), name=T("Stütze in der Bodenplatte")),
    ),
    "streifenfundamente": (
        Beispiel(T("Streifen unter einer Aussenwand"), PRUEF, (
            T("Ein Streifen 1.2 m breit unter einer Aussenwand von 300 mm, die Bodenplatte nur "
              "innen, die Sohle 1.0 m tief im steifen Lehm, mit Moment und Querkraft aus der Wand. "
              "Erfüllt.")), name=T("Aussenwand")),
        Beispiel(T("Breiter Streifen mit geraden Stäben"), PRUEF, (
            T("Ein Streifen 3.0 m breit und nur 0.35 m dick unter einer Wand von 250 mm, auf "
              "steifem Lehm. So weit hinaus bleibt den Stäben genug gerade Länge: Sie enden "
              "gerade. Erfüllt.")), name=T("Innenwand")),
        Beispiel(T("Streifen mit klaffender Fuge"), PRUEF, (
            T("Ein Streifen 2.0 m breit unter einer Wand von 300 mm mit Moment, oben und unten "
              "bewehrt, auf siltigem Kies. Die Fuge klafft am Rand der Sohle, und die obere "
              "Bewehrung trägt das Gewicht über dem abgehobenen Teil. Erfüllt.")),
                 name=T("Wand mit Moment")),
    ),
    "pfaehle": (
        Beispiel(T("Bohrpfahl"), START, (
            T("Ein Bohrpfahl ⌀900, 12 m lang, durch eine Auffüllung, die nicht trägt, und Kies bis "
              "in die Moräne, am Kopf auch quer belastet. Erfüllt.")), name="Pfahl Stütze"),
        Beispiel(T("Im Kies"), PRUEF, (
            T("Ein Bohrpfahl im Kies, das Grundwasser teilt eine Schicht. Sein Fuss schert "
              "örtlich ab, in der Moräne liegt K über K_0, und er wird auch gezogen und am frei "
              "drehbaren Kopf quer und mit einem Moment belastet.")), name="Kies, örtlich"),
        Beispiel(T("Im Ton"), PRUEF, (
            T("Ein Bohrpfahl ⌀1200 im Ton, undrainiert an Mantel und Fuss, der Kopf eingespannt. "
              "Auf Druck geht er nicht auf.")), name="Ton, undrainiert",
                 verfehlt=("Äusserer Pfahlwiderstand – Druck",)),
        Beispiel(T("Mikropfahl aus einem Versuch"), PRUEF, (
            T("Ein Mikropfahl mit Rohr, sein Widerstand aus einem statischen Versuch: ohne "
              "Schichten und darum ohne Steifigkeit, mit Abrostung und η_i über dem Regelwert.")),
                 name="Mikropfahl, Versuch"),
        Beispiel(T("Mikropfahl mit Vollstab"), PRUEF, (
            T("Ein Mikropfahl mit Vollstab, die Mantelreibung aus dem geotechnischen Bericht, der "
              "Spitzendruck eingegeben. Schon leicht quer belastet trägt er nicht: ein gezogener "
              "Stab hält quer wenig.")), name="Mikropfahl, Stab",
                 verfehlt=("Äusserer Pfahlwiderstand quer – Zug", "Bettungskraft am Pfahl – Zug")),
    ),
    "boeschungen": (
        Beispiel(T("Hang"), PRUEF, (
            T("Ein Hang 1 : 2 über einer Tonschicht, das Grundwasser auf der Höhe des Fusses. Ein "
              "Gleitkreis und ein Gleitpolygon von Hand, dazu ein Suchraster: es findet einen "
              "ungünstigeren Kreis und von ihm aus ein Gleitpolygon nach Janbu tiefer im Ton."))),
        Beispiel(T("Beispiel 17.12"), PRUEF, (
            T("Der Hang aus Beispiel 17.12 des Buchs von Lang, Huder, Amann und Puzrin, nach "
              "Fellenius; F mit charakteristischen Werten steht zur Auskunft unter dem Nachweis. "
              "Ein Suchraster findet einen ungünstigeren Kreis."))),
        Beispiel(T("Baugrube"), PRUEF, (
            T("Eine Baugrube, 6 m tief, mit einer Wand und einem vorgespannten Anker, dahinter "
              "eine Last. Wand und Anker halten im Gleitkreis mit."))),
        Beispiel(T("Rasche Absenkung"), PRUEF, (
            T("Ein Ufer 1 : 3: der See wird rasch von 7 m auf 1 m abgesenkt.")), name="Ufer"),
        Beispiel(T("Hang im Erdbeben"), PRUEF, (
            T("Ein Hang 1 : 1.5 im Erdbeben, nach Fellenius, mit Verkehr auf der Krone: vier "
              "Lastfälle, ein Kreis und ein Polygon."))),
        Beispiel(T("Unendlich lange Böschung"), PRUEF, (
            T("Die unendlich lange Böschung aus Kap. 9.1.8 des Buchs: das Wasser strömt "
              "hangparallel bis zur Oberfläche, und mit Bemessungswerten geht sie nicht auf.")),
                 name="Hang ohne Ende",
                 verfehlt=("Geländebruch – Hang",)),
        Beispiel(T("Unendlich lang im Erdbeben"), PRUEF, (
            T("Eine unendlich lange Böschung im Erdbeben, das Wasser hangparallel 1.5 m unter "
              "dem Gelände.")), name="Hang ohne Ende im Erdbeben"),
    ),
    "erddruecke": (
        Beispiel(T("Kellerwand mit Wasser"), START, (
            T("Eine Kellerwand, 3 m hoch, von den Decken gehalten: auf sie drückt der Ruhedruck. "
              "Hinter ihr eine Auffüllung über sandigem Kies, das Grundwasser 1.8 m tief, auf dem "
              "Gelände Verkehr.")), name=T("Kellerwand")),
        Beispiel(T("Stützmauer passiv"), START, (
            T("Der Erdwiderstand vor dem Fuss einer Stützmauer, 1.5 m tief in der Moräne: die "
              "Mauer drückt in den Boden, bis er vor ihr nach oben gleitet.")),
                 name=T("Stützmauer")),
        Beispiel(T("Geneigte Stützmauer"), PRUEF, (
            T("Eine Stützmauer, 5 m hoch und um 10° geneigt, hinter ihr Gelände, das um 20° "
              "ansteigt, mit Auflast, auf Hangschutt über Moräne. Der Gleitkeil knickt an der "
              "Grenze der Schichten; ein Hinweis nennt für so steiles Gelände den erhöhten "
              "aktiven Erddruck."))),
        Beispiel(T("Erhöht aktiv"), PRUEF, (
            T("Eine glatte Wand im Kies, die nur wenig nachgibt: der erhöhte aktive Erddruck, "
              "halb zwischen aktivem Erddruck und Ruhedruck. Das Gelände fällt, das Grundwasser "
              "steht 2 m tief."))),
        Beispiel(T("Undrainierter Ton"), PRUEF, (
            T("Eine Wand im Seeton, undrainiert: ohne Reibung, mit s_u. Oben drückte die "
              "Kohäsion den Erddruck unter null – dort gilt der kleinste Erddruck von 5 kN/m²."))),
    ),
    "stuetzmauern": (
        Beispiel(T("Winkelstützmauer im Kies"), START, (
            T("Eine Mauer von 4 m, die Fussplatte 3.1 m breit, hinter ihr Kies mit einer "
              "Drainage, unter ihr Moräne, auf dem Gelände Verkehr. Grundbruch, Gleiten und "
              "Setzung rechnen mit, an die Mauer gebunden. Erfüllt.")),
                 name=T("Winkelstützmauer")),
        Beispiel(T("Schwergewichtsmauer im Kies"), START, (
            T("Eine Mauer von 3 m aus unbewehrtem Beton, oben 0.5 m und unten 2 m breit: ihr "
              "Gewicht hält den Boden. Statt einer Bewehrung prüft die App die Fugen in der "
              "Mauer. Erfüllt.")),
                 name=T("Schwergewichtsmauer")),
        Beispiel(T("Mauer am Hang mit Wasser"), PRUEF, (
            T("Eine Mauer von 5 m unter einem Hang, der um 10° steigt, das Grundwasser hinten "
              "höher als vorn. Die Wand wird nach oben dünner, am Kopf wirkt ein Geländer, und "
              "der Boden vor dem Fuss hilft gegen das Gleiten. Erfüllt."))),
        Beispiel(T("Mauer auf Ton"), PRUEF, (
            T("Eine Mauer von 2.5 m im Ruhedruck, unter ihr Ton, der gleich nach dem Bau "
              "undrainiert trägt. Ihre Fussplatte ist dünn: gegenüber dem Boden ist sie nicht "
              "starr. Erfüllt."))),
        Beispiel(T("Mauer, an den Boden gelehnt"), PRUEF, (
            T("Eine Schwergewichtsmauer von 3.5 m, deren Rückseite sich an den Boden lehnt: das "
              "verkleinert den Erddruck. Das Grundwasser drückt auch in ihre Fugen. Erfüllt."))),
    ),
    "verbindungen": (
        Beispiel(T("Träger an Stütze"), START, (
            T("Ein IPE 300 an einer HEA 200: ein Fahnenblech 200 × 10 mm, drei Schrauben M20 8.8 "
              "und beidseits eine Kehlnaht von 7 mm, 100 kN Querkraft. Am knappsten sind die "
              "Schrauben, dicht gefolgt vom Loch im Steg des Trägers. Erfüllt."))),
        Beispiel(T("Zugstab am Schlitzblech"), START, (
            T("Ein Stab 160 × 240 mm aus Brettschichtholz GL24h an einem Blech von 8 mm im "
              "Schlitz, mit zwölf Stabdübeln ⌀12, 110 kN Zug. Am knappsten sind die Stabdübel. "
              "Erfüllt."))),
        Beispiel(T("Stützenfuss"), START, (
            T("Eine Stütze HEB 200 auf einer Fussplatte 300 × 300 × 25 mm und 30 mm Mörtel, 1100 kN "
              "Druck und 40 kN Querkraft. Die Reibung hält die Querkraft, und am knappsten ist der "
              "Druck unter der Platte. Erfüllt."))),
        Beispiel(T("Träger im Stahlrahmen"), START, (
            T("V und N kommen von beiden Enden des Trägers im Balkensystem «Stahlrahmen», je "
              "Kombination, die sich dort selbst bildet. Eine neue Last im Rahmen rechnet den "
              "Anschluss neu. Am knappsten sind die Schrauben. Erfüllt."))),
        Beispiel(T("Verband am Knotenblech"), START, (
            T("Ein Winkel L 80 × 80 × 8 mit drei Schrauben M20 8.8 an einem Knotenblech von 10 mm, "
              "unter 45° zur Naht, 130 kN Zug. Die Schrauben sitzen neben der Schwerachse des "
              "Winkels und tragen das Moment daraus; am knappsten sind die Schrauben. "
              "Erfüllt."))),
        Beispiel(T("Träger mit Stirnplatte"), START, (
            T("Ein IPE 300 an einer HEA 200, mit einer Platte von 10 mm und 2 × 3 Schrauben "
              "M20 8.8, V = 150 kN. Die Platte ist nur am Steg geschweisst: am knappsten ist der "
              "Steg neben der Naht. Erfüllt."))),
        Beispiel(T("Nebenträger am Hauptträger"), PRUEF, (
            T("Ein IPE 360 am Steg eines IPE 500. Der Nebenträger endet vor den Flanschen, darum "
              "ist das Blech lang; zwei Lochreihen tragen das Moment, das daraus entsteht. "
              "Erfüllt."))),
        Beispiel(T("Träger mit Zug"), PRUEF, (
            T("Querkraft und Zug zusammen. Das Blech sitzt höher als die Mitte des Trägers, darum "
              "bringt auch der Zug ein Moment in Schrauben und Naht. Erfüllt."))),
        Beispiel(T("Träger unter Druck"), PRUEF, (
            T("Ein IPE 240 am Steg einer Stütze, mit einer Druckkraft. Das Knicken des Blechs "
              "rechnet die App nicht, ebenso wenig die Biegung im Steg der Stütze: beides bleibt "
              "grau und nennt den Grund.")),
                 grau=("Spannung im Blech – Mit Wind", "Steg am Blech – Mit Wind")),
        Beispiel(T("Zu schwacher Anschluss"), PRUEF, (
            T("Zwei Schrauben M16 4.6 an einem Blech von 6 mm sollen 120 kN tragen. Man sieht, "
              "was alles nachgibt.")),
                 verfehlt=("Abscheren der Schrauben – Volle Last", "Lochleibung – Volle Last",
                           "Riss durch die Löcher – Volle Last",
                           "Spannung im Blech – Volle Last", "Kehlnaht – Volle Last")),
        Beispiel(T("Zu nah am Rand"), PRUEF, (
            T("Die Schrauben stehen nur 20 mm vom Ende des Blechs. So nah lässt die Norm sie "
              "nicht zu: der Anschluss rechnet nicht, und im Bild steht das Mass rot."))),
        Beispiel(T("Träger an zwei Winkeln"), START, (
            T("Derselbe Träger, IPE 300, an zwei Winkeln L 100 x 100 x 10 mit je drei Schrauben M20 "
              "8.8 in jedem Schenkel, unter 150 kN. Vom Rücken der Winkel zu den Schrauben sind es "
              "55 mm: am knappsten ist die Lochleibung im Steg des Trägers. Erfüllt."))),
        Beispiel(T("Stirnplatte am Hauptträger"), PRUEF, (
            T("Ein IPE 300 am Steg eines IPE 500, die Platte über der Mitte, mit Wind auch 25 kN "
              "Druck. Druck biegt den Steg quer, und die Norm gibt dafür keine Formel: das bleibt "
              "grau. Die Platte ist dick und biegt sich wenig; ein Hinweis sagt es.")),
                 grau=("Normalkraft am tragenden Bauteil – Mit Wind",)),
        Beispiel(T("Stirnplatte mit Zug"), PRUEF, (
            T("Ein Träger am Flansch einer HEB 260, einmal mit 30 kN Druck, einmal mit 30 kN Zug. "
              "Druck geht durch Kontakt. Zug biegt die Platte, und die Norm gibt dafür keine "
              "Formel: dieser Nachweis bleibt grau, die übrigen sind erfüllt.")),
                 grau=("Normalkraft am tragenden Bauteil – Mit Wind",)),
        Beispiel(T("Zu dünne Stirnplatte"), PRUEF, (
            T("Eine Platte von 5 mm mit vier Schrauben M12 4.6 für V = 160 kN: kein Nachweis ist "
              "erfüllt.")),
                 verfehlt=("Abscheren der Schrauben – Volle Last", "Lochleibung – Volle Last",
                           "Riss durch die Löcher – Volle Last",
                           "Spannung im Blech – Volle Last", "Kehlnaht – Volle Last")),
        Beispiel(T("Kein Platz für die Muttern"), PRUEF, (
            T("Die Spalten stehen nur 70 mm auseinander, neben dem Steg der Stütze und seiner "
              "Ausrundung: der Anschluss rechnet nicht und sagt, wie weit es sein muss."))),
        Beispiel(T("Oben ausgeklinkt"), PRUEF, (
            T("Ein IPE 300 am Steg eines IPE 360, beide oben bündig: sein oberer Flansch ist über "
              "75 mm weggeschnitten. Am Ende der Ausklinkung tragen der Steg und der untere "
              "Flansch die Querkraft und ihr Moment. Erfüllt."))),
        Beispiel(T("Beidseits ausgeklinkt"), PRUEF, (
            T("Zwei gleich hohe Träger, IPE 300, mit einer Stirnplatte: oben und unten ist "
              "ausgeklinkt, und am Ende bleibt nur der Steg. Erfüllt."))),
        Beispiel(T("Ausklinkung zu kurz"), PRUEF, (
            T("Sie endet nach 50 mm, noch zwischen den Flanschen des Hauptträgers: der Anschluss "
              "rechnet nicht und sagt, wie lang sie sein muss."))),
        Beispiel(T("Nebenträger an zwei Winkeln"), PRUEF, (
            T("Ein IPE 300, oben ausgeklinkt, an zwei Winkeln am Steg eines IPE 360. Unter Querkraft "
              "geht er auf. Mit Wind kommt Zug dazu: er biegt die Winkel auf, und dafür gibt die "
              "Norm keine Formel – der Nachweis bleibt offen.")),
                 grau=("Normalkraft am tragenden Bauteil – Mit Wind",)),
        Beispiel(T("Zu schwacher Winkel"), PRUEF, (
            T("Ein einzelner Winkel L 90 x 90 x 8 mit zwei Schrauben M16 je Schenkel soll 150 kN "
              "tragen. Nichts geht auf.")),
                 verfehlt=("Abscheren der Schrauben – Volle Last", "Lochleibung – Volle Last",
                           "Riss durch die Löcher – Volle Last",
                           "Spannung im Blech – Volle Last")),
        Beispiel(T("Muttern auf der Ausrundung"), PRUEF, (
            T("Am tragenden Bauteil sitzen die Schrauben 35 mm neben dem Rücken der Winkel: die "
              "Muttern lägen auf der Ausrundung. Der Anschluss rechnet nicht und nennt das "
              "kleinste Mass."))),
        Beispiel(T("Zwei Winkel am Knotenblech"), PRUEF, (
            T("Zwei L 100 × 100 × 10 beidseits eines Blechs von 15 mm, mit vier Schrauben M24, die "
              "zweimal abscheren, 450 kN Zug. Die Naht sitzt neben der Systemlinie und bekommt "
              "daraus ein Moment. Erfüllt."))),
        Beispiel(T("Winkel unter Druck"), PRUEF, (
            T("Ein L 120 × 80 × 10, der kürzere Schenkel am Blech, 80 kN Druck. Er liegt nur auf "
              "einer Seite und biegt das Blech quer: ob es knickt, rechnet die App dann nicht.")),
                 grau=("Knicken des Knotenblechs – Mit Wind",)),
        Beispiel(T("Flachstahl am Knotenblech"), PRUEF, (
            T("Ein dicker Flachstahl an einem dicken Blech, mit dünnen Schrauben M12. Erfüllt, "
              "aber die Schrauben klemmen mehr als fünfmal ihren Durchmesser, und ein Hinweis "
              "sagt es."))),
        Beispiel(T("Zu wenige Schrauben"), PRUEF, (
            T("Zwei Schrauben M16 4.6 sollen 150 kN Zug aus einem Winkel übertragen. Das volle "
              "Blech und die Naht halten, die Schrauben und ihre Löcher nicht.")),
                 verfehlt=("Abscheren der Schrauben – Volle Last", "Lochleibung – Volle Last",
                           "Riss durch die Löcher – Volle Last")),
        Beispiel(T("Stab stösst an die Naht"), PRUEF, (
            T("Der Winkel endet 20 mm vor der Naht. Weil sie schräg läuft, stösst seine Ecke schon "
              "an sie: der Anschluss rechnet nicht und sagt, wie gross der Abstand sein muss."))),
        Beispiel(T("Balken am Schlitzblech"), PRUEF, (
            T("Vier Stabdübel übereinander tragen die Querkraft und das Moment bis zum Gelenk. Sie "
              "reichen fast über die ganze Höhe, darum reisst das Holz nicht quer zur Faser auf. "
              "Erfüllt."))),
        Beispiel(T("Balken ohne Verstärkung"), PRUEF, (
            T("Die Stabdübel sitzen nur im oberen Teil eines hohen Balkens. Die Querkraft reisst "
              "das Holz quer zur Faser auf, und die Norm verlangt eine Verstärkung: der Querzug "
              "bleibt grau.")),
                 grau=("Querzug im Holz – Volle Last",)),
        Beispiel(T("Balken mit Verstärkung"), PRUEF, (
            T("Derselbe Balken mit Vollgewindeschrauben quer zur Faser. Ihr Widerstand von 20 kN "
              "kommt aus dem Datenblatt und nimmt den Querzug allein auf. Erfüllt."))),
        Beispiel(T("Knoten mit drei Blechen"), PRUEF, (
            T("Drei Bleche und zwanzig Stabdübel ⌀16 in feuchtem Holz, mit Zug, Querkraft und "
              "Moment. Im Anprall drückt der Stab: das Knicken der Bleche rechnet die App nicht, "
              "es bleibt grau.")),
                 grau=("Spannung im Blech – Anprall",)),
        Beispiel(T("Ungleiche Teilung"), PRUEF, (
            T("Zwei Bleche, die zu nah beieinander liegen: für ein so dünnes Holz dazwischen gibt "
              "die Norm keine Formel, und die Stabdübel bleiben grau.")),
                 grau=("Stabdübel im Holz – Volle Last",)),
        Beispiel(T("Zu wenige Stabdübel"), PRUEF, (
            T("Vier Stabdübel sollen 100 kN Zug tragen. Sie geben nach, und auch das Holz um sie "
              "herum reisst aus.")),
                 verfehlt=("Stabdübel im Holz – Volle Last", "Holz im Anschluss – Volle Last")),
        Beispiel(T("Zu nah am Hirnholz"), PRUEF, (
            T("Die vordersten Stabdübel stehen nur 50 mm vom Hirnholz. So nah lässt die Norm sie "
              "nicht zu: der Anschluss rechnet nicht, und im Bild steht das Mass rot."))),
        Beispiel(T("Zugstab zwischen zwei Blechen"), START, (
            T("Ein Stab aus Brettschichtholz, 120 × 200 mm, zwischen zwei Blechen von 8 mm, mit "
              "sechs Bolzen M16 4.6. Am knappsten sind die Bolzen: drei hintereinander tragen je "
              "weniger als einer allein. Erfüllt."))),
        Beispiel(T("Balken zwischen zwei Blechen"), PRUEF, (
            T("Drei Bolzen übereinander tragen die Querkraft und das Moment bis zum Gelenk. "
              "Erfüllt."))),
        Beispiel(T("Balken mit Bolzen im Freien"), PRUEF, (
            T("Feuchtes Holz, und die Bolzen sitzen nur im oberen Teil des Balkens. Das Holz trägt "
              "weniger, und gegen den Querzug braucht es eine Verstärkung. Erfüllt."))),
        Beispiel(T("Zu schmales Holz"), PRUEF, (
            T("Vier starke Bolzen M20 8.8 in einem Holz von nur 80 mm. Die Bolzen halten, aber das "
              "Holz um sie herum reisst aus.")),
                 verfehlt=("Holz im Anschluss – Volle Last",)),
        Beispiel(T("Zugstab mit Laschen"), START, (
            T("Ein Stab, 120 × 200 mm, in der Länge gestossen: zwei Laschen von 80 mm und je Seite "
              "sechs Bolzen M16. Die Kraft biegt die Laschen quer, darum sind sie dicker als der "
              "halbe Stab. Erfüllt."))),
        Beispiel(T("Gestossener Balken"), PRUEF, (
            T("Drei Bolzen übereinander und zwei hintereinander tragen Querkraft und Moment über "
              "den Stoss. Stab und Laschen sind aus verschiedenem Holz. Erfüllt."))),
        Beispiel(T("Stoss mit Verstärkung"), PRUEF, (
            T("Die Bolzen sitzen nur im unteren Teil des Balkens. Die Querkraft reisst Stab und "
              "Laschen quer zur Faser auf: beide brauchen eine Verstärkung. Erfüllt."))),
        Beispiel(T("Zu dünne Laschen"), PRUEF, (
            T("Laschen von nur 30 mm. Die Bolzen halten, aber sie ziehen an der Innenseite der "
              "Laschen und biegen sie: das Holz hält das nicht.")),
                 verfehlt=("Holz im Anschluss – Volle Last",)),
        Beispiel(T("Zange an der Stütze"), START, (
            T("Zwei Hölzer, je 60 × 200 mm, fassen eine Stütze, 120 × 200 mm. Vier Bolzen M12 gehen "
              "durch alle drei. Im Holz der Stütze drücken sie quer zur Faser: dort hält es "
              "weniger. Erfüllt."))),
        Beispiel(T("Strebe am Träger"), PRUEF, (
            T("Eine Strebe unter 45° liegt neben dem Träger und drückt mit 25 kN. Es gibt nur eine "
              "Scherfuge, und die Kraft greift neben der Achse an. Erfüllt."))),
        Beispiel(T("Zange mit einem Bolzen"), PRUEF, (
            T("Ein einzelner Bolzen M16 als Gelenk. Er sitzt in der Mitte der Stütze und reisst sie "
              "quer zur Faser auf, darum braucht sie eine Verstärkung. Erfüllt."))),
        Beispiel(T("Stab am hohen Riegel"), PRUEF, (
            T("Die Bolzen sitzen in der Mitte eines 400 mm hohen Riegels, der Stab zieht quer zu "
              "seiner Faser. Ohne Verstärkung gibt die Norm keinen Widerstand: der Nachweis bleibt "
              "grau.")),
                 grau=("Querzug im Holz – Volle Last",)),
        Beispiel(T("Stützenfuss mit Knagge"), PRUEF, (
            T("Ein Stück HEB 100 unter der Fussplatte hält die Querkraft. Es gibt sie tiefer ab, "
              "als sie ankommt: der Druck muss das Moment daraus aufnehmen. Mit wenig Druck geht "
              "das nicht mehr, es bräuchte Anker, und der Nachweis bleibt grau.")),
                 grau=("Druck unter der Fussplatte – Wenig Druck",)),
        Beispiel(T("Stützenfuss über Kontakt"), PRUEF, (
            T("Eine HEA 240, eben gesägt, steht auf ihrer Platte auf: die Naht hält nur noch quer. "
              "Der Wind drückt längs der Flansche, und der Sockel ist kaum breiter als die Platte. "
              "Erfüllt; die Mörtelfuge ist dicker als empfohlen."))),
        Beispiel(T("Zu dünne Fussplatte"), PRUEF, (
            T("Eine Platte von 12 mm biegt sich neben der Stütze weg und drückt nur auf einer "
              "kleinen Fläche. Auch Naht und Reibung reichen nicht.")),
                 verfehlt=("Druck unter der Fussplatte – Volle Last",
                           "Querkraft am Fuss – Volle Last", "Kehlnähte am Fuss – Volle Last")),
        Beispiel(T("Stützenfuss mit Zug"), PRUEF, (
            T("Der Wind hebt die Stütze an. Das halten nur Anker im Beton, und die rechnet die App "
              "nicht: der Nachweis bleibt grau und nennt den Grund.")),
                 grau=("Druck unter der Fussplatte – Wind hebt ab",)),
        Beispiel(T("Zu kleine Fussplatte"), PRUEF, (
            T("Die Platte ist so breit wie die Stütze: für die Naht ringsum bleibt kein Platz. Der "
              "Fuss rechnet nicht, und im Bild steht das Mass rot."))),
    ),
    "erdbeben": (
        Beispiel(T("Wohnhaus"), START, (
            T("Vier Geschosse auf einem Kern aus vier getrennten Wänden, gezeichnet in der "
              "Querschnittsanalyse: jede Wand zählt um ihren eigenen Schwerpunkt, und am Fuss "
              "trägt jede ihren Anteil. Grund- und Aufriss sind regelmässig – erfüllt."))),
        Beispiel(T("Schwingzeit von Hand"), PRUEF, (
            T("T₁ von Hand und ohne Kern: die Kräfte je Geschoss bleiben ohne Verteilung auf "
              "Wände. In y ist T₁ länger als 4·T_C, der Grundriss ist nicht regelmässig und das "
              "Dach schwerer als das Erdgeschoss – das Verfahren gilt hier nicht.")),
                 name="Lager, von Hand",
                 verfehlt=("Ersatzkraftverfahren – Richtung y",),
                 grau=("Ersatzkraftverfahren – Regelmässigkeit",)),
        Beispiel(T("Turm"), EINFACH, (
            T("Acht Geschosse auf einem Kern aus einer Winkelwand, deren y und z keine "
              "Hauptachsen sind – ein grauer Hinweis sagt es. In y schwingt der Turm so langsam, "
              "dass das Ersatzkraftverfahren nicht mehr gilt.")),
                 verfehlt=("Ersatzkraftverfahren – Richtung y",)),
        Beispiel(T("Kern ohne Querschnitt"), PRUEF, (
            T("Ein Gebäude, dessen Dach noch keinen Kern hat: statt zu rechnen sagt es, was "
              "fehlt."))),
    ),
    "skripte": (
        Beispiel(T("Erstes Diagramm"), EINFACH, (
            T("Ein Diagramm mit dem Modul «zeichnen»: Linie, Achsen, Gitter und Legende, ohne "
              "Download."))),
        Beispiel(T("Eine Platte rechnen"), EINFACH, (
            T("Eine Platte ganz in Python: Projekt, Materialien und Einwirkungen anlegen, rechnen, "
              "die Zusammenfassung drucken und jeden Erfüllungsgrad einzeln lesen."))),
        Beispiel(T("Wie dick muss die Decke sein?"), EINFACH, (
            T("Eine kleine Studie: dieselbe Decke in sieben Dicken rechnen, den kleinsten "
              "Erfüllungsgrad zeichnen und sagen, ab welcher Dicke alles aufgeht."))),
        Beispiel(T("Momentenlinie"), EINFACH, (
            T("Ein Träger als Balkensystem in Python: rechnen, die Momentenlinie aus dem Verlauf "
              "zeichnen und gegen q·L²/8 prüfen."))),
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
        raise ProjektFehler(T("Ein Beispiel «{schluessel}» gibt es hier nicht.",
                              schluessel=schluessel))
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
            d["beschreibung"] = auf(beispiel.beschreibung if app == liste else T(
                "Kam mit dem Beispiel «{titel}» ({app}).", titel=beispiel.titel,
                app=APPLISTEN[liste][0].BEZEICHNUNG), sprache)
        sandbox = klasse.aus_dict(d)
        eintraege = getattr(projekt, app)
        stelle = [e.kennung for e in eintraege].index(sandbox.kennung)
        # Ein Fundament bindet Eintraege unter eigenen Kennungen: die der
        # Quelle gelten hier nicht -- es nimmt die der Sandbox vorher.
        sandbox.gebundene_vergeben(projekt.kennung_fuer, neu=True, vorher=eintraege[stelle])
        eintraege[stelle] = sandbox
        sandboxen[app] = sandbox
    return Geladen(sandboxen, neu)


def _beispiele(liste: str) -> Tuple[Beispiel, ...]:
    if liste not in SAMMLUNG:
        raise ProjektFehler(T("Beispiele hat jede App ausser den Materialien – eine Liste "
                              "'{liste}' gibt es dafür nicht. Möglich sind: {listen}.",
                              liste=liste, listen=", ".join(SAMMLUNG)))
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
            raise ProjektFehler(T("Das Beispiel «{titel}» braucht zwei Einträge der App {app} – "
                                  "ihre Sandbox fasst nur einen.", titel=beispiel.titel,
                                  app=APPLISTEN[app][0].BEZEICHNUNG))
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
                raise ProjektFehler(T("Das Beispiel braucht {name} – im Projekt heisst schon ein "
                                      "anderes Material so. Umbenennen, dann geht es.",
                                      name=m.anzeigename))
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
