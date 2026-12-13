"""
opencivil/projekt/qa_lastfaelle.py -- die Lastfaelle einer Querschnittsanalyse und die Spalten ihrer Maske.

VERANTWORTUNG:
Ein Lastfall der Tragsicherheit (:class:`QALastfallEintrag`) und einer
unter Gebrauchslast (:class:`QAGebrauchsfallEintrag`), dazu, welche Zahlen
die Maske je Fall zeigt, mit Zeichen, Schritt und Titel
(``VORGABEN`` beider Klassen). Bis 2026-12-03
standen die Faelle in :mod:`opencivil.projekt.querschnittsanalyse` und die
Spalten in ``querschnittsanalyse.js``.

VORZEICHEN:
N > 0 Zug. Ein positives Moment zieht auf der negativen Seite seiner Achse:
M_y > 0 unten (wie bei der Platte), M_z > 0 links. V_y und V_z wirken in
Achsrichtung, T im Gegenuhrzeigersinn.

DIE SPALTEN:
Einachsig ohne M_z und V_y. Eine Blechverbunddecke traegt nur N, M_y und
V_z (SIA 264:2014, 5.4.1.1): was sie nicht traegt
(:data:`NICHT_IN_DER_BLECHDECKE`), steht bei ihr nur, solange ein Fall dort
noch eine Zahl hat (``Feld.nur_mit_zahl``) -- der Aufbau warnt dann, und in
der Maske laesst sich die Zahl loeschen. Ein Fall des Gebrauchs hat nur N
und die Momente: begrenzt wird die Stahlspannung.
"""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass
from typing import Callable, List, Optional, Tuple

from opencivil.core.einheiten import KN, KNM, M
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.projekt.eintraege import Beschreibung
from opencivil.projekt.felder import bereich


@dataclass
class QALastfallEintrag(Beschreibung):
    """Ein Lastfall der Querschnittsanalyse -- kN und kNm, Vorzeichen siehe oben."""

    IM_ORT = T("Lastfall")

    name: str
    N_Ed: float = bereich(0.0, heisst=T("Normalkraft N_Ed"), einheit=KN)
    M_y_Ed: float = bereich(0.0, heisst="Moment M_y,Ed", einheit=KNM)
    M_z_Ed: float = bereich(0.0, heisst="Moment M_z,Ed", einheit=KNM)
    V_y_Ed: float = bereich(0.0, heisst="Querkraft V_y,Ed", einheit=KN)
    V_z_Ed: float = bereich(0.0, heisst="Querkraft V_z,Ed", einheit=KN)
    T_Ed: float = bereich(0.0, heisst="Torsion T_Ed", einheit=KNM)
    stossartig: bool = False
    """
    Nur beim Holz: ob die Einwirkung stossartig ist -- dann vergroessert
    η_t = 1.4 seine Bemessungswerte (SIA 265:2012, 2.2.6). Stahlbeton und
    Stahl kennen das nicht; ihr Lastfall rechnet ohne.
    """

    duebelzahl: Optional[int] = bereich(None, heisst=T("Dübel bis zum Momentennullpunkt"), ab=0)
    """
    Nur im Verbund mit Kopfbolzenduebeln: wie viele Duebel zwischen diesem
    Schnitt und dem naechsten Momentennullpunkt sitzen -- ``N`` in (29),
    SIA 264:2014. Leer: noch keine Zahl.
    """

    L_e: Optional[float] = bereich(None, heisst=T("Länge L_e"), einheit=M, ueber=0.0)
    """
    Nur im Verbund mit Kopfbolzenduebeln: der Abstand der Momentennullpunkte
    in m, fuer (29). Leer: noch keiner.
    """

    aktiv: bool = True


@dataclass
class QAGebrauchsfallEintrag(Beschreibung):
    """
    Ein Lastfall unter Gebrauchslast -- wie ein Lastfall der Tragsicherheit,
    ohne Querkraft und Torsion: begrenzt wird die Stahlspannung, und dafuer
    zaehlen N und die Momente. kN und kNm, Vorzeichen siehe oben.
    """

    IM_ORT = T("Lastfall")

    name: str
    N_Ed: float = bereich(0.0, heisst=T("Normalkraft N_Ed"), einheit=KN)
    M_y_Ed: float = bereich(0.0, heisst="Moment M_y,Ed", einheit=KNM)
    M_z_Ed: float = bereich(0.0, heisst="Moment M_z,Ed", einheit=KNM)
    aktiv: bool = True



#: Was eine Blechverbunddecke nicht traegt -- siehe Dateikopf. Der Aufbau
#: warnt, wo ein Fall hier eine Zahl hat.
NICHT_IN_DER_BLECHDECKE = ("M_z", "V_y", "T")

#: Was nur bei schiefer Biegung zaehlt: einachsig steht es nicht da.
ZWEIACHSIG = ("M_z", "V_y")

#: Je Schnittgroesse ihr Zeichen, was sie ist, der Schritt der Pfeile und ihr
#: Vorzeichen (siehe Dateikopf). Das Feld eines Falls heisst wie das Zeichen
#: mit «_Ed».
_SCHNITTGROESSEN = (
    ("N", T("Normalkraft"), 50, T("Zug positiv")),
    ("M_y", T("Moment um y"), 10, T("positiv: Zug unten")),
    ("M_z", T("Moment um z"), 10, T("positiv: Zug links")),
    ("V_y", T("Querkraft in y"), 10, T("positiv nach rechts")),
    ("V_z", T("Querkraft in z"), 10, T("positiv nach oben")),
    ("T", T("Torsion"), 5, T("positiv im Gegenuhrzeigersinn")),
)


def _spalten(fall: type) -> Callable[[bool, bool], Tuple[Feld, ...]]:
    """
    Die Spalten eines Falls der Klasse ``fall``, in der Einheit ihres Feldes:
    was er hat, einachsig ohne M_z und V_y; bei einer Blechverbunddecke, was
    sie nicht traegt, nur mit einer Zahl. Eine Last, die man leert, ist keine
    Last.
    """
    felder = {f.name: f for f in dataclasses.fields(fall)}

    def spalten(blechverbund: bool, einachsig: bool) -> Tuple[Feld, ...]:
        aus: List[Feld] = []
        for zeichen, beschreibung, schritt, hinweis in _SCHNITTGROESSEN:
            kurz = f"{zeichen}_Ed"
            quer = blechverbund and zeichen in NICHT_IN_DER_BLECHDECKE
            if kurz not in felder or (einachsig and not blechverbund and zeichen in ZWEIACHSIG):
                continue
            aus.append(Feld(
                kurz, zeichen, felder[kurz].metadata["bereich"].einheit, beschreibung,
                referenz="SIA 264, 5.4.1.1" if quer else "", schritt=schritt,
                hinweis=T("{hinweis}; eine Blechverbunddecke trägt das nicht",
                          hinweis=hinweis) if quer else hinweis,
                leer=0.0, nur_mit_zahl=quer))
        return tuple(aus)

    return spalten


def _gruppe(titel: str, fall: type) -> Tuple[Gruppe, ...]:
    """Die Spalten als Gruppe -- nach Wahlen der Analyse, nicht des Falls: die Maske gibt sie."""
    return (Gruppe(titel, _spalten(fall), nach=("blechverbund", "einachsig"),
                   stellungen=(("blechverbund", (True, False)), ("einachsig", (True, False)))),)


# Die Spalten eines Lastfalls der Tragsicherheit.
QALastfallEintrag.VORGABEN = _gruppe(T("Lastfall"), QALastfallEintrag)

# Die Spalten eines Falls unter Gebrauchslast: N und die Momente.
QAGebrauchsfallEintrag.VORGABEN = _gruppe(T("Gebrauchsfall"), QAGebrauchsfallEintrag)
