"""
opencivil/projekt/stabilitaet.py -- ein Fall von Knicken und Kippen, wie die Oberflaeche ihn beschreibt.

VERANTWORTUNG:
Der :class:`QAStabilitaetEintrag` einer Querschnittsanalyse aus Stahl, Holz
oder im Verbund
(:class:`~opencivil.projekt.querschnittsanalyse.QuerschnittsanalyseEintrag`):
ein Stab mit dem gezeichneten Querschnitt, seine Druckkraft, die groessten
Momente 1. Ordnung in ihm, je Achse das Verhaeltnis ψ seiner Endmomente und
die Knick- und Kipplaengen. Gerechnet wird beim Stahl in
:mod:`opencivil.stahlbau.stabilitaet`, die Herleitung schreibt
:mod:`opencivil.nachweis.qa_stahl_stabilitaet`; beim Holz beides
:mod:`opencivil.nachweis.qa_holz_stabilitaet`; im Verbund rechnet
:mod:`opencivil.verbund.stuetze`, die Herleitung schreibt
:mod:`opencivil.nachweis.qa_verbund_stuetze`. Der Verbund braucht dazu den
staendigen Anteil der Normalkraft und die Laenge der Stuetze; die
Kipplaenge braucht er nicht.

EINE LAENGE NULL heisst gehalten: um diese Achse knickt der Stab nicht, oder
er kippt nicht. So bleibt jede Laenge eine Zahl, und kein Schalter steht
neben ihr.

ψ gilt beim Stahl fuer ``ω`` (5.1.9.1) und fuer ``η`` beim Kippen
(Anhang B.6) -- dieselben Endmomente. Mit Querlast oder bei einem
verschieblichen Stab gilt ``ω = 1`` (5.1.10.3): dann ist ψ eins. Das Holz
rechnet ohne ψ, dafuer mit «stossartig» (SIA 265:2012, 2.2.6).

DIE SPALTEN DER MASKE:
Welche Zahlen ein Fall zeigt, mit Zeichen, Schritt und Titel, sagt
:attr:`QAStabilitaetEintrag.VORGABEN` -- je Bauweise und danach, ob die Analyse einachsig ist
(:mod:`opencivil.core.vorgaben`). Bis 2026-12-03 standen sie in
``qa_stabilitaet.js``.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, List, Optional, Tuple

from opencivil.core.einheiten import EINHEITSLOS, KN, KNM, M, PROZENT
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld, Gruppe
from opencivil.projekt.eintraege import Beschreibung
from opencivil.projekt.felder import als_groesse, bereich, feld_von
from opencivil.querschnitt.bauweise import Bauweise
from opencivil.stahlbau.stabilitaet import Stabfall


def _psi(achse: str) -> Any:
    """
    Das Verhaeltnis der Endmomente um ``achse``: -1 bis 1, Vorgabe 1 -- das
    konstante Moment und der unguenstigste Wert: mit ihm ist ω (49) am
    groessten, η (94) am kleinsten und im Verbund k (24) am groessten. So
    liegt ein Fall, an dessen ψ niemand denkt, auf der sicheren Seite
    (Benutzer, 2026-11-27).
    """
    return bereich(1.0, heisst=T("Verhältnis der Endmomente ψ_{achse}", achse=achse), ab=-1.0,
                   bis=1.0)


def _laenge(heisst: str) -> Any:
    """Eine Laenge in m, Vorgabe 3 m -- als Knick- oder Kipplaenge heisst null gehalten."""
    return bereich(3.0, heisst=heisst, einheit=M, ab=0.0)


@dataclass
class QAStabilitaetEintrag(Beschreibung):
    """Ein Fall von Knicken und Kippen -- siehe Dateikopf. kN, kNm und m."""

    IM_ORT = T("Stabilitätsnachweis")

    name: str
    N_Ed: float = bereich(0.0, heisst=T("Normalkraft N_Ed (Druck negativ)"), einheit=KN, bis=0.0)
    """Druck negativ -- Zug traegt der Querschnitt, das prueft die Tragsicherheit."""

    M_y_Ed: float = bereich(0.0, heisst="Moment M_y,Ed", einheit=KNM)
    """Das groesste Moment 1. Ordnung um y im Stab; positiv zieht es unten."""

    M_z_Ed: float = bereich(0.0, heisst="Moment M_z,Ed", einheit=KNM)
    """Das groesste um z; positiv zieht es links."""

    psi_y: float = _psi("y")
    psi_z: float = _psi("z")
    L_K_y: float = _laenge(T("Knicklänge L_K,y"))
    """Fuer das Knicken um y."""

    L_K_z: float = _laenge(T("Knicklänge L_K,z"))
    L_D: float = _laenge(T("Kipplänge L_D"))
    """
    Der Abstand der Punkte, an denen der Druckgurt seitlich gehalten ist --
    beim Holz ``a`` in (41), der Abstand der seitlichen Halterungen.
    """

    stossartig: bool = False
    """Nur beim Holz: η_t = 1.4 bei stossartiger Einwirkung (SIA 265:2012, 2.2.6)."""

    staendig: float = bereich(100.0, heisst=T("Ständiger Anteil N_G,Ed/N_Ed"), einheit=PROZENT,
                              ab=0.0, bis=100.0)
    """Nur im Verbund: welcher Teil der Normalkraft staendig wirkt und kriecht (SIA 264, (19))."""

    L: float = _laenge(T("Stützenlänge L"))
    """
    Nur im Verbund: die Laenge der Stuetze zwischen ihren Enden -- fuer ``k``
    (24) und die Ersatzimperfektion der Tabelle 7.
    """

    aktiv: bool = True
    """Ob der Fall gerechnet wird. Ausgeschaltet bleibt er stehen."""

    def stabfall(self) -> Stabfall:
        """Der Fall in SI, aus der Einheit seiner Felder."""
        kraefte = {g: als_groesse(self, f"{g}_Ed").si for g in ("N", "M_y", "M_z")}
        laengen = {l: als_groesse(self, l).si for l in ("L_K_y", "L_K_z", "L_D", "L")}
        return Stabfall(name=self.name, psi_y=self.psi_y, psi_z=self.psi_z,
                        staendig=als_groesse(self, "staendig").si, **kraefte, **laengen)


# ===========================================================================
# Die Spalten der Maske
# ===========================================================================

#: Die Bauweisen, deren Stab knickt und kippt -- je mit eigener Kachel.
STABILE = (Bauweise.STAHL, Bauweise.HOLZ, Bauweise.VERBUND)

#: Was hinter einer Knick- oder Kipplänge steht.
GEHALTEN = T("null: gehalten")

#: Was hinter ψ steht (:func:`_psi`).
PSI_HINWEIS = (T("konstantes Moment, Querlast oder verschieblich: 1. Die Vorgabe 1 ist der "
                 "ungünstigste Wert"))


def _spalte(kurz: str, zeichen: str, beschreibung: str, schritt: float, hinweis: str = "", *,
            referenz: str = "", leer: Optional[float] = None) -> Feld:
    """Eine Spalte, in der Einheit ihres Feldes -- der, in der die Maske die Zahl zeigt."""
    einheit = feld_von(QAStabilitaetEintrag, kurz).metadata["bereich"].einheit
    return Feld(kurz, zeichen, einheit or EINHEITSLOS, beschreibung, referenz=referenz,
                schritt=schritt, hinweis=hinweis, leer=leer)


def _spalten(bauweise: Bauweise, einachsig: bool) -> Tuple[Feld, ...]:
    """
    Die Spalten eines Falls, auf einer Zeile von N bis ψ: einachsig ohne M_z
    und ψ_z, beim Holz ohne ψ, im Verbund mit dem ständigen Anteil und der
    Länge der Stütze statt der Kipplänge. Eine Last, die man leert, ist keine
    Last; eine Länge, ein Anteil oder ein ψ behält seine Zahl, denn null
    heisst dort etwas: gehalten, nichts ständig, ein dreieckiges Moment.
    """
    holz, verbund = bauweise is Bauweise.HOLZ, bauweise is Bauweise.VERBUND
    spalten: List[Feld] = [_spalte("N_Ed", "N_{Ed}", T("Normalkraft"), 50, T("Druck negativ"),
                                   leer=0.0)]
    if verbund:
        spalten.append(_spalte("staendig", "N_{G}/N",
                               T("Ständiger Anteil der Normalkraft N_G,Ed/N_Ed"),
                               10, T("er kriecht"), referenz="SIA 264, (19)"))
    spalten += [_spalte(f"L_K_{a}", f"L_{{K,{a}}}", T("Knicklänge um {a}", a=a), 0.5,
                        GEHALTEN) for a in "yz"]
    if verbund:
        spalten.append(_spalte("L", "L",
                               T("Länge der Stütze zwischen ihren seitlich gehaltenen Enden"), 0.5,
                               T("für k (24) und die Imperfektion")))
    else:
        wo = (T("Abstand der seitlichen Halterungen") if holz
              else T("Abstand der Punkte, an denen der Druckgurt seitlich gehalten ist"))
        spalten.append(_spalte("L_D", "L_D", T("Kipplänge: {wo}", wo=wo), 0.5, GEHALTEN))
    for achse, zug in (("y", T("positiv: Zug unten")),
                       ("z", T("positiv: Zug links")))[:1 if einachsig else 2]:
        spalten.append(_spalte(f"M_{achse}_Ed", f"M_{{{achse},Ed}}",
                               T("Grösstes Moment 1. Ordnung um {achse} im Stab", achse=achse), 10,
                               zug, leer=0.0))
        if not holz:
            spalten.append(_spalte(f"psi_{achse}", rf"\psi_{achse}",
                                   T("Verhältnis der Endmomente um {achse}, −1 bis 1", achse=achse),
                                   0.25, PSI_HINWEIS))
    return tuple(spalten)


# Die Spalten eines Falls je Bauweise und danach, ob die Analyse einachsig
# ist -- die Maske gibt beides aus der Analyse (``qa_stabilitaet.js``).
QAStabilitaetEintrag.VORGABEN = (
    Gruppe(T("Fall"), _spalten, nach=("bauweise", "einachsig"),
           stellungen=(("bauweise", STABILE), ("einachsig", (True, False)))),)
