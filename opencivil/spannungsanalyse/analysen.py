"""
opencivil/spannungsanalyse/analysen.py -- die Analysen eines Projekts.

VERANTWORTUNG:
Je Bauteil -- Platte oder gezeichneter Querschnitt -- und je Fall die eine
Frage, mit dem Paar seiner Richtung und seiner Wahl, dazu die Herleitung
jeder Linie (:func:`analysen`). Ein gezeichneter Querschnitt aus Stahlbeton
reisst (:func:`~opencivil.spannungsanalyse.schnitt.schnittpaar`), einer aus
Stahl oder Holz nicht (:func:`~opencivil.spannungsanalyse.rissfrei.rissfreies_paar`).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import (
    TYPE_CHECKING, Any, Callable, Collection, Dict, List, Mapping, Optional, Tuple, Union,
)

from opencivil.core.protokoll import Protokoll, StillesProtokoll
from opencivil.core.sprache import T
from opencivil.querschnitt.analyse import Querschnittsanalyse
from opencivil.querschnitt.bauweise import Bauweise
from opencivil.querschnitt.gesetzwahl import Rechenwahl
from opencivil.querschnitt.zugseite import Zugseite
from opencivil.spannungsanalyse.art import Analyseart
from opencivil.spannungsanalyse.bild import (
    Querschnittsbild, aus_dehnungen, aus_schnittgroessen,
)
from opencivil.spannungsanalyse.herleitung import herleitung
from opencivil.spannungsanalyse.linie import Linie, Paar, moment_kruemmung, normalkraft_dehnung
from opencivil.spannungsanalyse.modul import Modullinie, aequivalenter_modul
from opencivil.spannungsanalyse.platte import loeserpaar
from opencivil.spannungsanalyse.rissfrei import rissfreies_paar
from opencivil.spannungsanalyse.schnitt import schnittpaar

if TYPE_CHECKING:
    from opencivil.core.rechenwerk import Loesung
    from opencivil.projekt import Aufbau


# ===========================================================================
# Die Analysen eines Projekts
# ===========================================================================

#: Was eine Analyse vom Eintrag ihres Bauteils nicht liest: die Einwirkungen
#: seiner Nachweise. Sie fragt mit eigenen Zahlen (``spannungsfaelle``). Der
#: Zwischenspeicher (:meth:`opencivil.web.speicher.Lauf.analysen`) laesst die
#: Linien darum stehen, wenn sich nur ein Lastfall aendert; dass das stimmt,
#: haelt ``tests/test_speicher.py`` fest. Ein neues Feld gilt als gelesen, bis
#: es hier steht.
LIEST_NICHT = ("lastfaelle", "kombinationen", "knickfaelle", "stabilitaetsfaelle",
               "schubflussfaelle", "aus_system")


@dataclass
class Analyse:
    """Ein Spannungsfall der Beschreibung -- und was die Auswertung ergab."""

    fall: Any
    """Der :class:`SpannungsfallEintrag`, wie er in der Beschreibung steht."""

    art: Analyseart
    richtung: Any
    """Die Tragrichtung einer Platte (:class:`Richtung`) oder die Zugseite eines
    gezeichneten Querschnitts (:class:`~opencivil.querschnitt.zugseite.Zugseite`)."""

    richtung_text: str = ""
    """Wie sie neben dem Titel steht -- «x», «Zug unten»."""

    raender: Tuple[str, str] = Zugseite.UNTEN.raender
    """
    Wie die Raender heissen, zwischen denen das Bild laeuft: der bei z = 0
    und der bei z = h -- dieselben Namen wie die Randdehnungen der Eingabe.
    Die Platte zaehlt z immer ab oben; der gezeichnete Querschnitt ab dem
    Rand gegenueber seiner Zugseite. Bis 2026-11-19 schrieb das Bild immer
    «ab Oberkante», auch bei Zug oben, links oder rechts.
    """

    bild: Optional[Querschnittsbild] = None
    kurve: Optional[Union[Linie, "Modullinie"]] = None
    """Die M-chi- oder N-eps-Linie -- oder der aequivalente Modul daraus."""

    paar: Optional[Paar] = None
    """Womit gerechnet wurde -- das Paar mit Kriechzahl, Wertesatz, Betongesetz:
    das der Platte oder das des gezeichneten Querschnitts."""

    hinweis: str = ""
    """Warum es nichts auszuwerten gab, falls es nichts gab."""

    @property
    def moeglich(self) -> bool:
        return self.bild is not None or self.kurve is not None


def auswerten(fall, art: Analyseart, paar: Paar) -> Tuple[
        Optional[Querschnittsbild], Optional[Union[Linie, Modullinie]]]:
    """
    Die eine der sechs Fragen stellen, die dieser Fall stellt -- in SI, an
    das Paar einer Platte oder eines gezeichneten Querschnitts. Gelesen wird
    nur, was die Frage braucht (:attr:`Analyseart.eingaben`), und in der
    Einheit seines Feldes: in der zeigt die Maske die Zahl. Bis 2026-10-18
    rechnete hier ein eigenes ``* 1e3`` -- eine zweite Angabe der Einheit,
    die still um 10³ haette abweichen koennen, wie zuvor beim Grundbruch.
    """
    si = {feld: fall.si(feld) for feld in art.eingaben}
    if art is Analyseart.DEHNUNGEN:
        return aus_dehnungen(paar.gerissen, eps_oben=si["eps_oben"],
                             eps_unten=si["eps_unten"]), None
    if art.linie is Analyseart.MOMENT_KRUEMMUNG:
        linie = moment_kruemmung(paar, N=si["N_Ed"])
    elif art.linie is Analyseart.NORMALKRAFT_DEHNUNG:
        linie = normalkraft_dehnung(paar, M=si["M_Ed"])
    else:
        return aus_schnittgroessen(paar.ebenen().gerissen, N=si["N_Ed"],
                                   M=si["M_Ed"], arten=paar.wahl.arten), None
    if art.modul:
        return None, aequivalenter_modul(linie, paar.modulbezug)
    return None, linie


@dataclass(frozen=True)
class _Bauteilart:
    """
    Wie eine Analyse zu ihrem Bauteil kommt: wo es im Aufbau steht, wie sein
    Paar je Richtung entsteht, wie die Richtung neben dem Titel heisst, wie
    die Raender des Bildes heissen und was dasteht, wo es kein Paar gibt.
    """

    teile: Callable[["Aufbau"], Mapping[str, Any]]
    paar: Callable[..., Optional[Paar]]
    richtung_text: Callable[[Any], str]
    raender: Callable[[Any], Tuple[str, str]]
    ohne_bewehrung: Callable[[Any], str]


def _paar_am_schnitt(analyse: Querschnittsanalyse, seite: Zugseite,
                     wert: Callable[[str], float], wahl: Rechenwahl) -> Optional[Paar]:
    """
    Das Paar eines gezeichneten Querschnitts: mit Beton reisst er, aus Stahl
    oder Holz nicht. Einen Verbundquerschnitt meldet der Aufbau gar nicht erst
    an (:func:`~opencivil.projekt.aufbau.querschnittsanalyse.ohne_analysen`).
    """
    if analyse.bauweise is Bauweise.STAHLBETON:
        return schnittpaar(analyse, seite, wert, wahl)
    return rissfreies_paar(analyse, seite, wert, wahl)


#: Die Platte je Tragrichtung, der gezeichnete Querschnitt je Zugseite.
_BAUTEILARTEN = (
    _Bauteilart(
        teile=lambda aufbau: aufbau.querschnitte, paar=loeserpaar,
        richtung_text=lambda richtung: richtung.value,
        raender=lambda richtung: Zugseite.UNTEN.raender,
        ohne_bewehrung=lambda richtung: (
            T("In {richtung} liegt keine Bewehrung – ohne sie gibt es keinen Querschnitt zum "
              "Auswerten.", richtung=richtung.beschriftung))),
    _Bauteilart(
        teile=lambda aufbau: aufbau.querschnittsanalysen, paar=_paar_am_schnitt,
        richtung_text=lambda seite: seite.beschriftung,
        raender=lambda seite: seite.raender,
        ohne_bewehrung=lambda seite: (
            T("Der Querschnitt hat keine Bewehrung – ohne sie gibt es nichts zum Auswerten."))),
)


def analysen(aufbau: "Aufbau", loesung: "Loesung", protokoll: Optional[Protokoll] = None,
             *, nur: Optional[Collection[str]] = None) -> Dict[str, List[Analyse]]:
    """
    Die Auswertungen am Querschnitt, je Platte und je gezeichnetem Querschnitt.

    Kein Nachweis: hier steht kein Erfuellungsgrad und kein Urteil, sondern
    eine Antwort auf die Frage, was im Querschnitt geschieht. Gerechnet wird
    trotzdem mit demselben Faserintegral und denselben Werkstoffgesetzen wie
    in den Nachweisen -- ein zweites Modell daneben waere eine zweite
    Wahrheit ueber denselben Querschnitt.

    Mit ``protokoll`` schreibt jede Linie dorthin, wie sie entstand -- daraus
    sammelt die Formelsammlung ihr Thema. ``nur`` rechnet nur diese Bauteile:
    die uebrigen hat der Zwischenspeicher der Oberflaeche noch
    (:func:`opencivil.web.dienst.rechnen`). Eine Schleife fuer beide
    Bauteilarten (:data:`_BAUTEILARTEN`); bis 2026-10-17 stand die des
    gezeichneten Querschnitts ein zweites Mal in dessen Modul, geladen mit
    einem Import in dieser Funktion.
    """
    p = protokoll if protokoll is not None else StillesProtokoll()

    def wert(kid: str) -> float:
        return loesung.werte[kid].groesse.si

    ergebnis: Dict[str, List[Analyse]] = {}
    for art in _BAUTEILARTEN:
        teile = art.teile(aufbau)
        for kennung, faelle in aufbau.spannungsfaelle.items():
            teil = teile.get(kennung)
            if teil is None or (nur is not None and kennung not in nur):
                continue
            paare: Dict[tuple, Optional[Paar]] = {}
            liste: List[Analyse] = []
            for fall, wahl in faelle:
                schluessel = (fall.richtung, wahl)
                if schluessel not in paare:
                    paare[schluessel] = art.paar(teil, fall.richtung, wert, wahl)
                paar = paare[schluessel]
                analyse = Analyse(fall=fall, art=fall.art, richtung=fall.richtung,
                                  richtung_text=art.richtung_text(fall.richtung),
                                  raender=art.raender(fall.richtung), paar=paar)
                if paar is None:
                    analyse.hinweis = art.ohne_bewehrung(fall.richtung)
                else:
                    analyse.bild, analyse.kurve = auswerten(fall, analyse.art, paar)
                    kurve = analyse.kurve
                    if kurve is not None:
                        modul = kurve if isinstance(kurve, Modullinie) else None
                        herleitung(p, fall, paar, kurve.linie if modul else kurve,
                                   loesung.werte, teil.id, modul=modul,
                                   raender=analyse.raender)
                liste.append(analyse)
            ergebnis[kennung] = liste
    return ergebnis
