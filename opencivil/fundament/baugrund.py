"""
opencivil/fundament/baugrund.py -- die Nachweise eines Fundaments am Baugrund.

VERANTWORTUNG:
Mit der Ausmitte an der Sohle (:mod:`opencivil.geotechnik.ausmitte`):

- Kippen, je Kombination der Tragsicherheit, mit γ_G,inf nach Typ 1;
- Kern, je Kombination des Gebrauchs: die Fuge klafft nicht.

Ob das Fundament gegenüber dem Boden starr ist, ist kein Nachweis mehr,
sondern ein Hinweis (:mod:`.ausbildung`, seit 2026-12-21).

EINHEITEN:
SI-Basis; der Streifen je Meter.
"""

from __future__ import annotations

from opencivil.core.berechnung import Eingaben
from opencivil.core.nachweis import VERFEHLT, Fallausgang
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.fundament.bauteil import Fundamentbefund, Lastfaktor
from opencivil.fundament.gemeinsam import Fundamentnachweis, fall_des_teils
from opencivil.fundament.herleitung import kraft, moment
from opencivil.geotechnik import ausmitte
from opencivil.geotechnik.ausmitte import REFERENZ_TYP_1


class Kippen(Fundamentnachweis):
    """
    Kippen als Grenzzustand Typ 1 (SIA 267:2013, 8.5.3.6): die Ausmitte an
    der Sohle höchstens die doppelte Kernweite -- mit dem Gewicht unter
    γ_G,inf nach Typ 1 (SIA 260:2013, Tabelle 1). Die Lasten der Stütze
    nimmt der Nachweis, wie die Kombination sie gibt.
    """

    THEMA = T("Kippen", zusammenhang="fundament")
    LANGNAME = T("Kippen des Fundaments")
    ART = "KF"
    FELD = "kippen"

    def vorweg(self, e, p, b) -> None:
        p.annahme(T("Die Lasten der Stütze nimmt der Nachweis, wie die Kombination sie gibt. "
                    "Fürs Kippen gehören sie in eine Kombination nach Typ 1 ({stelle}): Mit "
                    "Werten nach Typ 2, etwa N mit 1.35·G, wäre die haltende Normalkraft zu "
                    "gross.", stelle=normstelle(REFERENZ_TYP_1)))

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        s = fall_des_teils(b, teil).sohle[Lastfaktor.KIPPEN]
        return _ausmitte(p, w, e, b, s, ausmitte.kippen_schreiben,
                         T("Normalkraft an der Sohle, Gewicht mit γ_G,inf nach Typ 1"))


class Kern(Fundamentnachweis):
    """Im Gebrauch liegt die Resultierende im Kern (SIA 267:2013, 8.5.4.7): die Fuge klafft nicht."""

    THEMA = T("Resultierende im Kern")
    ART = "KW"
    FELD = "kern"

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        s = fall_des_teils(b, teil).sohle[Lastfaktor.GEBRAUCH]
        return _ausmitte(p, w, e, b, s, ausmitte.kern_schreiben,
                         T("Normalkraft an der Sohle, im Gebrauch"))


def _ausmitte(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Fundamentbefund, s, schreiben,
              titel: str) -> Fallausgang:
    """Die Ausmitte an der Sohle gegen ihre Grenze -- Kippen oder Kern."""
    streifen = b.geometrie.streifen
    N = kraft(w, "N_S", "N_S", s.N, streifen)
    p.wert(N, titel=titel)
    if s.N <= 0.0:
        return Fallausgang(ausgang=VERFEHLT,
                           begruendung=T("Ohne Druck an der Sohle hebt das Fundament ab."))
    M_x = moment(w, "M_xS", "M_S" if streifen else "M_{x,S}", s.M_x, streifen)
    p.wert(M_x, titel=T("Moment an der Sohle"))
    e_x = ausmitte.ausmitte_schreiben(p, w, M=M_x, N=N, name="e_x",
                                      symbol="e" if streifen else "e_x")
    if streifen:
        v = schreiben(p, w, e_x=e_x, B_x=e["B_x"])
    else:
        M_y = moment(w, "M_yS", "M_{y,S}", s.M_y, streifen)
        p.wert(M_y, titel=T("Moment an der Sohle"))
        e_y = ausmitte.ausmitte_schreiben(p, w, M=M_y, N=N, name="e_y", symbol="e_y")
        v = schreiben(p, w, e_x=e_x, B_x=e["B_x"], e_y=e_y, B_y=e["B_y"])
    return Fallausgang(ausgang=v, begruendung=T("Ausmitte der Resultierenden an der Sohle."))
