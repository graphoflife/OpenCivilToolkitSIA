"""
opencivil/mauerwerk/schub.py -- die Nachweise des Schubs in der Ebene einer Wand.

VERANTWORTUNG:
Je Pfeiler und Kombination die beiden Bedingungen des einfachen Nachweises
nach SIA 266:2015, 4.3.2.2: die geneigte Druckstrebe (:class:`Schub`,
Gl. (13)) und das Gleiten in der Lagerfuge (:class:`Gleiten`, Gl. (14)).
Die Querkraft und je Ende des Pfeilers Normalkraft und Moment kommen aus
dem Abtrag der Wand (:mod:`~opencivil.mauerwerk.lasten`,
:mod:`~opencivil.mauerwerk.scheibe`); ohne Querkraft gibt es keinen
Nachweis. Wie bei der Normalkraft ist er nicht erfüllt, rot mit dem Grad 0,
wo der Pfeiler nicht gedrückt ist: ohne Druck trägt unbewehrtes Mauerwerk
keinen Schub (4.1.2).

AN BEIDEN ENDEN:
Geprüft wird am Fuss und am Kopf des Pfeilers, je mit ihrer Normalkraft und
ihrem Moment (:func:`~opencivil.mauerwerk.nachweise.enden`), und das
strengere Ende urteilt (Benutzer, 2026-12-03). Am Fuss ist die Normalkraft
am grössten; am Kopf fehlt ihr das Gewicht des Pfeilers, und im Rahmen mit
dem starren Teil ist das Moment dort oft fast so gross wie am Fuss.

DIE DRUCKSTREBE (Gl. (13)):
Die Resultierende aus N_xd und V_d geht als Strebe durch den Pfeiler,
geneigt um tan α = V_d / N_xd. Geneigt trägt das Mauerwerk nur f_yd
(Figur 7), an jedem Ende auf der gedrückten Länge
l_2 = l_w − 2 · M_z2d / N_xd: N_xd ≤ f_yd · l_2 · t · cos² α. Steht die
Normalkraft quer zur Wand ausmittig, gilt 4.3.3.1: die Strebe trägt nur auf
der Dicke t_nom = t_w − 2 · e_z, mit e_z der grössten Ausmitte der
verformten Wand unter N_xd auf der Länge l_2 (4.3.1.3,
:mod:`~opencivil.mauerwerk.knicken`); findet die Wand dort kein
Gleichgewicht, gilt vereinfacht t_nom = 0.25 · t_w. Die Norm verlangt mit
t_nom den Nachweis nach Figur 9 (Gl. (18)); das Werkzeug rechnet ihn mit
dem einfachen der Gl. (13), denn der erweiterte nach 4.3.2.3 legt der
Strebe nur Druck zu (Gl. (15)) -- nach Vorgabe, nicht nachgeschlagen, auf
der sicheren Seite.

DAS GLEITEN (Gl. (14)):
Steiler als arctan μ_d kann die Strebe nicht stehen: V_d / N_xd ≤ μ_d,
nach V_d aufgelöst V_d ≤ V_Rd = μ_d · N_xd.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, Callable, List, Optional

from opencivil.core.einheiten import GRAD, Groesse
from opencivil.core.nachweis import VERFEHLT, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.core.wert import Wert
from opencivil.mauerwerk import knicken
from opencivil.mauerwerk.lasten import Abtrag
from opencivil.mauerwerk.modell import Pfeiler
from opencivil.mauerwerk.nachweise import (
    AN_BEIDEN_ENDEN, NULL, Bedingung, Ende, Stelle, Stellenausgang, Wandnachweis, ausmitten,
    ausmittig, enden, gedrueckte_laenge, knicken_unter, ohne_einwirkung, pfeiler_von, zug,
)

if TYPE_CHECKING:
    from opencivil.mauerwerk.werk import Wandbefund

#: Wo die Regeln stehen.
REFERENZ_GL_13 = "SIA 266:2015, 4.3.2.2, Gl. (13), Figur 7 und 8"
REFERENZ_GL_14 = "SIA 266:2015, 4.3.2.2, Gl. (14)"
REFERENZ_T_NOM = "SIA 266:2015, 4.3.3.1"

#: So dünn rechnet eine Wand mit ausmittiger Normalkraft höchstens, in Dicken -- 4.3.3.1.
T_NOM_MIN = 0.25

class Schubnachweis(Wandnachweis):
    """
    Was beide teilen: die Querkraft -- ohne sie kein Nachweis -- und die
    beiden Enden des Pfeilers, je mit ihrer Normalkraft: ohne Druck ein
    Nachweis, der nicht aufgeht.
    """

    def stelle(self, p: Protokoll, befund: "Wandbefund", s: Stelle) -> Stellenausgang:
        pf = pfeiler_von(befund, s.ort)
        a = befund.kombinationen[s.kombination]
        zw = Zwischenwerte(f"{self.id}.{s.kennung}")
        p.titel(verbunden((self.LANGNAME, s.name), " – "), ebene=3)
        V = zw.kraft("V_d", "V_d", abs(a.V[pf.name]), T("Querkraft in der Wandebene, Betrag"))
        p.wert(V, titel=T("Querkraft des Pfeilers in der Wandebene, aus dem Lastabtrag – ihr "
                          "Betrag"))
        if V.groesse.si <= NULL:
            return ohne_einwirkung(p, s)
        ohne_druck = zug(p, s, pf, a)
        if ohne_druck is not None:
            return ohne_druck
        return self.gedrueckt(p, befund, s, pf, a, zw, V)

    def gedrueckt(self, p: Protokoll, befund: "Wandbefund", s: Stelle, pf: Pfeiler, a: Abtrag,
                  zw: Zwischenwerte, V: Wert) -> Stellenausgang:
        """Der Nachweis eines Pfeilers mit Querkraft, an dessen Kopf die Lasten drücken."""
        raise NotImplementedError

    def beide_enden(self, p: Protokoll, s: Stelle, pf: Pfeiler, a: Abtrag, zw: Zwischenwerte,
                    pruefen: Callable[[Ende, Zwischenwerte, Wert], Bedingung]) -> Stellenausgang:
        """
        Fuss und Kopf, je unter eigenem Titel: ``pruefen`` gibt die Bedingung
        eines gedrückten Endes, aus seinen Zwischenwerten und seiner
        Normalkraft, und die strengere urteilt. Ist ein Ende nicht gedrückt,
        ist der Nachweis nicht erfüllt.
        """
        bedingungen: List[Bedingung] = []
        for ende in enden(a, pf):
            p.titel(ende.titel, ebene=4)
            zw_e = ende.zwischenwerte(zw)
            N = zw_e.kraft("N_xd", ende.zeichen("N_{xd}"), ende.N,
                           T("Normalkraft {ende.wo} des Pfeilers", ende=ende))
            p.wert(N, titel=T("Normalkraft {ende.wo} des Pfeilers, aus dem Lastabtrag", ende=ende))
            if N.groesse.si <= NULL:
                grund = (T("Der Pfeiler {pf.name} ist {ende.wo} nicht gedrückt: ohne Normalkraft "
                           "trägt unbewehrtes Mauerwerk keinen Schub (SIA 266:2015, 4.1.2) – "
                           "nicht erfüllt.", pf=pf, ende=ende))
                p.warnung(grund)
                return Stellenausgang(stelle=s, ausgang=VERFEHLT, begruendung=grund)
            bedingungen.append(pruefen(ende, zw_e, N))
        p.titel(T("Beide Enden"), ebene=4)
        return self.strengste(p, s, bedingungen)


class Schub(Schubnachweis):
    """Die geneigte Druckstrebe -- siehe Dateikopf."""

    LANGNAME = T("Schub")
    ART = "V"
    FELD = "schub"

    def ansatz(self, p: Protokoll, befund: "Wandbefund") -> None:
        p.erklaerung(
            verbunden((T("Die Querkraft geht mit der Normalkraft als geneigte Druckstrebe durch "
                         "den Pfeiler. Geneigt trägt Mauerwerk nur f_yd (Figur 7), und an seinen "
                         "Enden nur auf der gedrückten Länge l_2, wo die Resultierende hinkommt. "
                         "Darum vergleicht der Nachweis Normalkräfte: je schräger die Strebe, "
                         "desto weniger Normalkraft trägt sie."), AN_BEIDEN_ENDEN), " "))
        p.annahme(T("Steht die Normalkraft quer zur Wand ausmittig, rechnet das Werkzeug den "
                    "einfachen Nachweis der Gl. (13) mit der Dicke t_nom nach 4.3.3.1 statt mit "
                    "Figur 9: der erweiterte Nachweis nach 4.3.2.3 legt der Strebe nur Druck zu –"
                    " nach Vorgabe, nicht nachgeschlagen, auf der sicheren Seite."))

    def gedrueckt(self, p: Protokoll, befund: "Wandbefund", s: Stelle, pf: Pfeiler, a: Abtrag,
                  zw: Zwischenwerte, V: Wert) -> Stellenausgang:
        e_o, e_u = ausmitten(p, zw, befund, a, pf)
        return self.beide_enden(p, s, pf, a, zw, lambda ende, zw_e, N: self._strebe(
            p, befund, pf, ende, zw_e, V, N, e_o, e_u))

    def _strebe(self, p: Protokoll, befund: "Wandbefund", pf: Pfeiler, ende: Ende,
                zw: Zwischenwerte, V: Wert, N: Wert, e_o: Optional[Wert],
                e_u: Optional[Wert]) -> Bedingung:
        """Die Druckstrebe an einem gedrückten Ende."""
        alpha = zw.wert("alpha", ende.zeichen(r"\alpha"),
                        Groesse.aus_si(math.atan(V.groesse.si / N.groesse.si), GRAD), 1,
                        T("Neigung der Druckstrebe"))
        p.formel(alpha, r"\arctan\frac{@V}{@N}", {"V": V, "N": N},
                 titel=T("Neigung der Druckstrebe gegen die Lotrechte, in Grad"),
                 referenz=REFERENZ_GL_13, name="Neigung der Druckstrebe in einem Pfeiler")
        l_w = zw.laenge("l_w", "l_w", pf.b, T("Breite des Pfeilers"), stellen=0)
        l_2 = gedrueckte_laenge(p, zw, pf, ende, N, l_w)
        if l_2.groesse.si <= 0.0:
            p.text(T("l_2 ≤ 0: die Resultierende liegt ausserhalb des Pfeilers – er kippt, und "
                     "die Strebe trägt nichts."))
            N_Rd = zw.kraft("N_Rd", ende.zeichen("N_{Rd}"), 0.0, T("Widerstand der Druckstrebe"))
        else:
            t_nom = self._dicke(p, zw, befund, ende, N, l_2, e_o, e_u)
            f_yd = zw.spannung("f_yd", "f_{yd}", befund.werte.f_yd * 1e6,
                               T("Druckfestigkeit der Wand parallel zu den Lagerfugen"), stellen=2)
            N_Rd = zw.kraft("N_Rd", ende.zeichen("N_{Rd}"), f_yd.groesse.si * l_2.groesse.si
                            * t_nom.groesse.si * math.cos(alpha.groesse.si) ** 2,
                            T("Widerstand der Druckstrebe"))
            p.formel(N_Rd, r"@f \cdot @l \cdot @t \cdot \cos^{2} @a",
                     {"f": f_yd, "l": l_2, "t": t_nom, "a": alpha}, referenz=REFERENZ_GL_13,
                     name="Widerstand der Druckstrebe in einem Pfeiler")
        return Bedingung(T("Druckstrebe {ende.wo}", ende=ende), Vergleich(N, N_Rd), ("N_xd",
                                                                                     "N_Rd"), "kN",
                         ende.wo)

    @staticmethod
    def _dicke(p: Protokoll, zw: Zwischenwerte, befund: "Wandbefund", ende: Ende, N: Wert,
               l_2: Wert, e_o: Optional[Wert], e_u: Optional[Wert]) -> Wert:
        """t_nom: auf dieser Dicke trägt die Strebe -- t_w, wo die Normalkraft mittig steht."""
        t = befund.t
        t_w = zw.laenge("t_w", "t_w", t, T("Dicke der Wand"), stellen=0)
        symbol = ende.zeichen("t_{nom}")
        if not ausmittig(e_o, e_u):
            p.text(T("Quer zur Wand steht die Normalkraft mittig: die Strebe trägt auf der ganzen"
                     " Dicke, t_nom = t_w (4.3.2)."))
            return zw.laenge("t_nom", symbol, t, T("Dicke, auf der die Strebe trägt"), stellen=0)
        erg = knicken_unter(befund, l_2.groesse.si, N.groesse.si, e_o, e_u)
        if erg.bei_n_d is None:
            p.text(T("Auf der Länge l_2 findet die Wand unter N_xd kein Gleichgewicht – siehe den"
                     " Nachweis der Normalkraft: vereinfacht t_nom = 0.25 · t_w (4.3.3.1)."))
            t_nom = zw.laenge("t_nom", symbol, T_NOM_MIN * t, T("Dicke, auf der die Strebe trägt"),
                              stellen=1)
            p.formel(t_nom, r"0.25 \cdot @t", {"t": t_w}, referenz=REFERENZ_T_NOM,
                     name="Dicke einer Schubwand mit ausmittiger Normalkraft, vereinfacht")
            return t_nom
        e_z = zw.laenge("e_z", ende.zeichen("e_z"), abs(erg.bei_n_d.e_max) * t,
                        T("Grösste Ausmitte quer zur Wand unter N_xd"), stellen=1)
        p.wert(e_z, titel=T("Grösste Ausmitte der verformten Wand unter N_xd, auf der Länge l_2 "
                            "nach Theorie 2. Ordnung gerechnet"), referenz=knicken.REFERENZ_FIGUR_3)
        t_nom = zw.laenge("t_nom", symbol, t - 2.0 * e_z.groesse.si,
                          T("Dicke, auf der die Strebe trägt"), stellen=1)
        p.formel(t_nom, r"@t - 2 \cdot @e", {"t": t_w, "e": e_z}, referenz=REFERENZ_T_NOM,
                 name="Dicke einer Schubwand mit ausmittiger Normalkraft")
        return t_nom


class Gleiten(Schubnachweis):
    """Das Gleiten in der Lagerfuge -- siehe Dateikopf."""

    LANGNAME = T("Gleiten")
    ART = "G"
    FELD = "gleiten"

    def ansatz(self, p: Protokoll, befund: "Wandbefund") -> None:
        p.erklaerung(
            verbunden((T("Steiler als arctan μ_d kann die Druckstrebe nicht stehen: sonst "
                         "gleitet der Pfeiler in einer Lagerfuge. Die Reibung trägt μ_d · N_xd."),
                       AN_BEIDEN_ENDEN), " "))

    def gedrueckt(self, p: Protokoll, befund: "Wandbefund", s: Stelle, pf: Pfeiler, a: Abtrag,
                  zw: Zwischenwerte, V: Wert) -> Stellenausgang:
        mu = zw.zahl("mu_d", r"\mu_d", befund.werte.mu_d, T("Reibungsbeiwert der Lagerfugen"),
                     stellen=2)
        p.wert(mu, titel=T("Bemessungswert des Reibungsbeiwerts in den Lagerfugen, aus dem "
                           "Mauerwerk"), referenz="SIA 266:2015, 4.2.1.3")
        return self.beide_enden(p, s, pf, a, zw,
                                lambda ende, zw_e, N: self._reibung(p, ende, zw_e, V, N, mu))

    @staticmethod
    def _reibung(p: Protokoll, ende: Ende, zw: Zwischenwerte, V: Wert, N: Wert,
                 mu: Wert) -> Bedingung:
        """Das Gleiten an einem gedrückten Ende."""
        V_Rd = zw.kraft("V_Rd", ende.zeichen("V_{Rd}"), mu.groesse.si * N.groesse.si,
                        T("Widerstand gegen Gleiten"))
        p.formel(V_Rd, r"@mu \cdot @N", {"mu": mu, "N": N},
                 titel=T("Widerstand gegen Gleiten: Gl. (14), V_d / N_xd ≤ μ_d, nach V_d aufgelöst"),
                 referenz=REFERENZ_GL_14, name="Widerstand eines Pfeilers gegen Gleiten")
        return Bedingung(T("Gleiten {ende.wo}", ende=ende), Vergleich(V, V_Rd), ("V_d", "V_Rd"),
                         "kN", ende.wo)
