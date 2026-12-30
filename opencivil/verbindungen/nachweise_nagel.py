"""
opencivil/verbindungen/nachweise_nagel.py -- die Nachweise am genagelten Holz (SIA 265:2012, 6.4).

VERANTWORTUNG:
Was Nägel anders machen als Stabdübel und Bolzen (:mod:`.nachweise_holz`):

- ihr Widerstand steht in Tabellen, ohne Hilfswerte der Holzdicke
  (:mod:`.mittel.nagel`). Schweres Holz ist vorzubohren: wo es das nicht ist,
  geht der Nachweis nicht auf;
- der Block, der unter Zug ausreisst, reicht nur so tief, wie der Nagel auf
  das Holz drückt, nicht durch das ganze Holz -- auf jeder Seite einer.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Der Block an Nägeln. Die SIA 265 sagt nur, dass er zu prüfen ist (6.1.1.7).
Seine Tiefe t_ef ist die eines dünnen Blechs aus dem Anhang A der EN 1995-1-1,
aus dem Gedächtnis: höchstens 0.4 Mal die Einschlagtiefe und höchstens das
1.16-Fache von √(M_u/(f_h·d)). Er hält mit dem Grösseren aus dem Zug hinten
und dem Abscheren an Flanken und Boden, neben den Nägeln; die Beiwerte und die
kleinste Länge der Scherfläche sind die der übrigen Stifte.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import Any, Optional, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import KG_PRO_M3, MM, NMM, N_PRO_MM2, Groesse, groesstes
from opencivil.core.nachweis import VERFEHLT, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.wert import Wert
from opencivil.verbindungen.bausteine import Holzanschluss
from opencivil.verbindungen.gruppe import Schnittkraefte
from opencivil.verbindungen.mittel.nagel import (
    F_UK, REFERENZ_VORBOHREN, ROHDICHTE_BIS, TIEFE_VOLL, Nageltrag, lochleibung, nageltrag_schreiben,
)
from opencivil.verbindungen.mittel.stabduebel import REFERENZ_FLIESSMOMENT, TABELLE_18, Wandwerte
from opencivil.verbindungen.nachweise import Ausnuetzung
from opencivil.verbindungen.nachweise_holz import (
    FLANKE, FLANKE_AB, REFERENZ_FLANKE, HolzImAnschluss, Querzug, Stabduebeltrag,
)

#: Wie tief der Block höchstens reicht: ein Teil der Einschlagtiefe, und ein
#: Vielfaches von √(M_u/(f_h·d)).
TIEFE_TEIL, TIEFE_STAHL = 0.4, 1.16


class Nageltragfaehigkeit(Stabduebeltrag):
    """Die zwei Nägel einer Stelle mit ihrer Kraft und ihrem Widerstand unter deren Winkel."""

    THEMA = T("Nägel im Holz")

    MEISTE = T("Kraft an der am stärksten ausgenützten Stelle, für zwei Nägel")
    BEDINGUNG = T("Kraft gegen Widerstand einer Stelle")

    def in_allen(self, e, p, w, stifte, s, stossartig) -> Fallausgang:
        for holz in stifte.hoelzer:
            rho = e.g(f"rho_k_{holz.rolle}").si
            if rho > ROHDICHTE_BIS and not stifte.stift.bohrung.vorgebohrt:
                grund = T("Holz mit einer Rohdichte ρ_k von {rho:.0f} kg/m³ ist vorzubohren: ohne geht "
                          "es nur bis {bis:.0f} kg/m³ ({stelle}).", rho=rho, bis=ROHDICHTE_BIS,
                          stelle=normstelle(REFERENZ_VORBOHREN))
                p.warnung(grund)
                return Fallausgang(ausgang=VERFEHLT, begruendung=grund)
        return super().in_allen(e, p, w, stifte, s, stossartig)

    @staticmethod
    def widerstand(e: Eingaben, p: Protokoll, w: Zwischenwerte, trag: Nageltrag, eta: Wert,
                   werte: Sequence[Wandwerte]) -> Wert:
        return nageltrag_schreiben(p, w, trag, d=e["d"], l=e["l"], waende=werte, eta=eta,
                                   t=e["t" if trag.lagen.bleche else "t_L"])

    @staticmethod
    def grund(trag: Any) -> str:
        return (T("Die Nägel stecken tief genug für den vollen Widerstand.") if trag.duktil else
                T("Die Laschen sind dünner als 9 Durchmesser, darum tragen die Nägel weniger.")
                if trag.k_tief < trag.tief / TIEFE_VOLL - 1e-9 else
                T("Die Nägel stecken weniger als 9 Durchmesser tief und tragen darum weniger."))


class GenageltesHolz(HolzImAnschluss):
    """Der Querschnitt neben den Nägeln, und die zwei Blöcke, die mit ihnen ausreissen."""

    def _block(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss,
               s: Schnittkraefte, eta: Wert) -> Optional[Ausnuetzung]:
        """Je Seite ein Block, so tief, wie der Nagel drückt -- ``None``: nichts hält ihn."""
        bild, d = holz.bild, holz.stift.d
        zwei = holz.seiten == 2
        mal = r"2 \cdot " if zwei else ""
        t_ef = self._tiefe(e, p, w, holz)
        netto = (bild.reihen - 1) * (bild.p_1 - d)
        b_n = w.laenge("b_n", "b_n", netto)
        if netto > 0.0:
            p.formel(b_n, r"\left(@n - 1\right) \cdot \left(@a - @d\right)",
                     {"n": e["reihen"], "a": e["a_2"], "d": e["d"]},
                     titel=T("Seine Breite, neben den Nägeln"), name="Breite des Blocks an Nägeln")
        widerstaende = []
        if netto > 0.0:
            f = e[f"f_t_0_d_{holz.rolle}"]
            R = w.kraft("R_t", "R_{t,d}",
                        holz.seiten * eta.groesse.si * f.groesse.si * netto * t_ef.groesse.si)
            p.formel(R, mal + r"@e \cdot @f \cdot @b \cdot @t", {"e": eta, "f": f, "b": b_n, "t": t_ef},
                     titel=(T("Beide Blöcke halten hinten auf Zug") if zwei else
                            T("Der Block hält hinten auf Zug, zwischen den Reihen")), referenz="nach Vorgabe",
                     name="Ausreissen genagelter Blöcke, auf Zug")
            widerstaende.append(R)
        laenge = holz.a_3 + bild.breite
        if laenge >= FLANKE_AB - 1e-9:
            f, k = e[f"f_v_d_{holz.rolle}"], FLANKE[holz.brettschicht]
            l_n = w.laenge("l_n", "l_n", laenge - (bild.spalten - 0.5) * d)
            p.formel(l_n, (r"@c + \left(@m - 1\right) \cdot @a - \left(@m - 0.5\right) \cdot @d"
                           if bild.spalten > 1 else r"@c - 0.5 \cdot @d"),
                     {"c": e["a_3"], "d": e["d"],
                      **({"m": e["spalten"], "a": e["a_1"]} if bild.spalten > 1 else {})},
                     titel=T("Seine Länge bis zum Hirnholz, neben den Nägeln"),
                     name="Länge des Blocks an Nägeln")
            R = w.kraft("R_v", "R_{v,d}", holz.seiten * eta.groesse.si * k * f.groesse.si * l_n.groesse.si
                        * (netto + 2.0 * t_ef.groesse.si))
            p.formel(R, mal + rf"@e \cdot {k} \cdot @f \cdot @l \cdot \left(@b + 2 \cdot @t\right)",
                     {"e": eta, "f": f, "l": l_n, "b": b_n, "t": t_ef},
                     titel=T("Oder auf Abscheren, am Boden und an beiden Flanken"),
                     referenz=REFERENZ_FLANKE[holz.brettschicht],
                     name=("Ausreissen genagelter Blöcke aus Brettschichtholz, auf Abscheren"
                           if holz.brettschicht else
                           "Ausreissen genagelter Blöcke aus Vollholz, auf Abscheren"))
            widerstaende.append(R)
        if not widerstaende:
            return None
        N = w.kraft("N_b", "N_{Ed}", s.N)
        return Ausnuetzung(T("die Blöcke mit den Nägeln, die ausreissen") if zwei else
                           T("der Block mit den Nägeln, der ausreisst"),
                           Vergleich(N, groesstes(widerstaende, lambda r: r.groesse.si)))

    @staticmethod
    def _tiefe(e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss) -> Wert:
        """Wie tief der Block reicht: nach Vorgabe, siehe Dateikopf."""
        stift, rho = holz.stift, e[f"rho_k_{holz.rolle}"]
        d, vorgebohrt = stift.groesse.d, stift.bohrung.vorgebohrt
        f_si = lochleibung(d, rho.groesse.si, stift.bohrung)
        f_h = w.spannung("f_h", "f_{h,k}", f_si * 1e6, stellen=1)
        p.formel(f_h, (r"0.082 \cdot \left(1 - 0.01 \cdot @d\right) \cdot @r" if vorgebohrt else
                       r"0.082 \cdot \left(@d\right)^{-0.3} \cdot @r"), {"d": e["d"], "r": rho},
                 empirisch={"d": MM, "r": KG_PRO_M3},
                 titel=(T("Lochleibungsfestigkeit längs der Faser, vorgebohrt") if vorgebohrt else
                        T("Lochleibungsfestigkeit längs der Faser, nicht vorgebohrt")),
                 referenz=TABELLE_18,
                 name=("Lochleibungsfestigkeit längs der Faser" if vorgebohrt else
                       "Lochleibungsfestigkeit ohne Vorbohrung"))
        M_si = 0.3 * F_UK * d ** 2.6
        M_u = w.wert("M_u", "M_{u,k}", Groesse(M_si, NMM), 0)
        p.formel(M_u, r"0.3 \cdot @f \cdot \left(@d\right)^{2.6}", {"f": e["f_uk"], "d": e["d"]},
                 empirisch={"f": N_PRO_MM2, "d": MM}, titel=T("Fliessmoment des Stifts"),
                 referenz=REFERENZ_FLIESSMOMENT, name="Fliessmoment eines Stabdübels")
        s = w.laenge("s", "s", holz.eindringung) if holz.seiten == 2 else e["t_L"]
        t_ef = w.laenge("t_ef", "t_{ef}", min(TIEFE_TEIL * holz.eindringung,
                                              TIEFE_STAHL * math.sqrt(M_si / (f_si * d)) * 1e-3))
        p.formel(t_ef, r"\min\left(0.4 \cdot @s;\ 1.16 \cdot \sqrt{\frac{@M}{@f \cdot @d}}\right)",
                 {"s": s, "M": M_u, "f": f_h, "d": e["d"]},
                 titel=(T("So tief reicht der Block, der auf jeder Seite ausreisst") if holz.seiten == 2 else
                        T("So tief reicht der Block, der ausreisst")),
                 referenz="nach Vorgabe", name="Tiefe des Blocks an Nägeln")
        return t_ef


#: Die Nachweise am genagelten Holz, in der Folge ihrer Herleitung.
NACHWEISE = (Nageltragfaehigkeit, GenageltesHolz, Querzug)
