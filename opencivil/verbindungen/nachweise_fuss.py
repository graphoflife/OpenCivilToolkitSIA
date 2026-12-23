"""
opencivil/verbindungen/nachweise_fuss.py -- die Nachweise am Fuss einer Stahlstütze auf Beton.

VERANTWORTUNG:
Drei Fragen, je mit einem Erfüllungsgrad je Kombination, aus den Bausteinen
des Fusses (:mod:`.fuss`):

- ob die wirksame Fläche unter der Platte den Druck trägt;
- ob V in den Beton kommt, über die Reibung oder über die Knagge -- dort der
  Beton vor ihr und ihr Stahl;
- ob die Kehlnähte an Stütze und Knagge halten, (87) und (88).

NACH VORGABE, NICHT NACHGESCHLAGEN:
Reibung und Knagge zählen nie zusammen. Vor der Knagge gilt f_cd ohne
Erhöhung für örtliche Pressung, denn nach oben kann sich der Druck nicht
ausbreiten. In der Knagge tragen die Flansche das Moment und der Steg die
Querkraft -- ein Zustand im Gleichgewicht, wie 5.1.1.2 ihn erlaubt --, ebenso
in ihrer Naht.

WAS OFFEN BLEIBT:
Zug im Fuss, und ein Moment, das der Druck nicht mehr aufnimmt: beides
braucht Anker, und was sie im Beton halten, steht weder in SIA 262 noch in
SIA 263 (6.8.2.3 verweist auf SIA 179).

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import List, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import N_PRO_MM, Groesse
from opencivil.core.nachweis import NICHT_FUEHRBAR, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.wert import Wert
from opencivil.verbindungen.fuss import Fuss, Fusswirkung, Knagge, Naht, Streifen
from opencivil.verbindungen.mittel import kehlnaht
from opencivil.verbindungen.nachweise import (
    NICHTS, OHNE, REFERENZ_SCHUB, Ausnuetzung, Verbindungsnachweis, massgebend, wirkt,
)

REFERENZ_ANKER = "SIA 263:2013, 6.8.2.3"
REFERENZ_KONTAKT = "SIA 263:2013, 6.5.2.1"
REFERENZ_QUER = "SIA 263:2013, 6.5.2.2"
REFERENZ_BIEGUNG = "SIA 263:2013, 5.1.1.2; 5.1.3.1"

#: Was ein Kontaktstoss quer zur Stütze mindestens hält, bezogen auf seinen Druck (6.5.2.2).
QUER_AB = 0.025


def _braucht_anker(satz: str) -> Fallausgang:
    return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=satz)


class Fussdruck(Verbindungsnachweis):
    """Der Druck unter der Fussplatte gegen das, was ihre wirksame Fläche trägt."""

    THEMA = T("Druck unter der Fussplatte")
    ART = "N"
    FELD = "fussdruck"

    def fall(self, e, p, w, b, wirkung: Fusswirkung) -> Fallausgang:
        if wirkung.N > NICHTS:
            return _braucht_anker(T(
                "Zug am Fuss braucht Anker. Was sie im Beton halten, sagen SIA 262 und SIA 263 "
                "nicht ({stelle}): das ist hier nicht geprüft.", stelle=normstelle(REFERENZ_ANKER)))
        druck = -wirkung.N
        if druck <= NICHTS and wirkung.M <= NICHTS:
            return OHNE
        fuss: Fuss = b.bausteine
        N = w.kraft("N_Ed", "N_{Ed}", max(druck, 0.0))
        A = w.flaeche("A_eff", "A_{eff}", fuss.aufstand.A)
        if wirkung.M > NICHTS:
            streifen = (fuss.aufstand.ohne_pressung(wirkung.M / druck, fuss.laengs)
                        if druck > NICHTS else None)
            if streifen is None:
                return _braucht_anker(T(
                    "Die Knagge gibt V tiefer ab, als es ankommt. Das Moment daraus hält dieser "
                    "Druck nicht im Gleichgewicht: es bräuchte Anker auf Zug, und die sind hier "
                    "nicht geprüft."))
            A = self._neben_der_mitte(p, w, A, N, wirkung, streifen)
        f = w.spannung("f_Rd", "f_{Rd}", fuss.f, stellen=2)
        N_Rd = w.kraft("N_Rd", "N_{Rd}", A.groesse.si * fuss.f)
        p.formel(N_Rd, r"@A \cdot @f", {"A": A, "f": f},
                 titel=T("Was die wirksame Fläche trägt"), referenz="nach Vorgabe",
                 name="Druckwiderstand einer Fussplatte")
        v = Vergleich(N, N_Rd)
        v.bedingung(p, T("Druck gegen Widerstand"))
        return Fallausgang(ausgang=v, begruendung=T("Unter Flanschen und Steg der Stütze."))

    @staticmethod
    def _neben_der_mitte(p: Protokoll, w: Zwischenwerte, A: Wert, N: Wert, wirkung: Fusswirkung,
                         s: Streifen) -> Wert:
        """Die Fläche ohne den Streifen am Rand, den das Moment der Knagge entlastet."""
        M = w.moment("M_K", "M_{K,Ed}", wirkung.M, stellen=2)
        arm = w.laenge("e", "e", wirkung.M / N.groesse.si)
        p.formel(arm, r"\frac{@M}{@N}", {"M": M, "N": N},
                 titel=T("Wie weit der Druck neben die Mitte rückt"), referenz="nach Vorgabe",
                 name="Ausmitte am Stützenfuss")
        B = w.laenge("B_r", "B_{r}", s.breite)
        H = w.laenge("H_r", "H_{r}", s.hoehe)
        delta = w.laenge("delta", r"\delta", s.delta)
        p.formel(delta, r"\frac{@H}{2} + @e - \sqrt{\left(\frac{@H}{2} + @e\right)^{2} - "
                        r"\frac{2 \cdot @e \cdot @A}{@B}}", {"H": H, "e": arm, "A": A, "B": B},
                 titel=T("Streifen am Rand, der nicht drückt: der Rest hat dort seinen "
                         "Schwerpunkt"), referenz="nach Vorgabe",
                 name="Streifen ohne Pressung unter einer Fussplatte")
        rest = w.flaeche("A_red", "A_{red}", A.groesse.si - s.breite * s.delta)
        p.formel(rest, r"@A - @B \cdot @d", {"A": A, "B": B, "d": delta},
                 titel=T("Fläche, die drückt"), referenz="nach Vorgabe",
                 name="Gedrückte Fläche unter einer Fussplatte")
        return rest


class Fussschub(Verbindungsnachweis):
    """Wie V in den Beton kommt: über die Reibung oder über die Knagge."""

    THEMA = T("Querkraft am Fuss")
    ART = "V"
    FELD = "fussschub"

    def fall(self, e, p, w, b, wirkung: Fusswirkung) -> Fallausgang:
        if wirkung.V <= NICHTS:
            return OHNE
        V = w.kraft("V_Ed", "V_{Ed}", wirkung.V)
        fuss: Fuss = b.bausteine
        return self._reibung(e, p, w, V, wirkung) if fuss.knagge is None else massgebend(
            self._knagge(e, p, w, V, fuss.knagge))

    @staticmethod
    def _reibung(e: Eingaben, p: Protokoll, w: Zwischenwerte, V: Wert,
                 wirkung: Fusswirkung) -> Fallausgang:
        N = w.kraft("N_Ed", "N_{Ed}", max(-wirkung.N, 0.0))
        V_Rd = w.kraft("V_Rd", "V_{Rd}", e.g("mu").si * N.groesse.si)
        p.formel(V_Rd, r"@m \cdot @N", {"m": e["mu"], "N": N},
                 titel=T("Reibung unter der Fussplatte, mit dem Druck dieser Kombination"),
                 referenz="nach Vorgabe", name="Reibung unter einer Fussplatte")
        v = Vergleich(V, V_Rd)
        v.bedingung(p, T("Querkraft gegen Reibung"))
        return Fallausgang(ausgang=v, begruendung=T("Durch Reibung.") if N.groesse.si > NICHTS else T(
            "Ohne Druck gibt es keine Reibung: V braucht eine Knagge."))

    @staticmethod
    def _knagge(e: Eingaben, p: Protokoll, w: Zwischenwerte, V: Wert,
                k: Knagge) -> List[Ausnuetzung]:
        """Der Beton vor der Knagge, ihre Flansche unter V · z, ihr Steg unter V."""
        def mass(name: str) -> Wert:
            return w.laenge(f"{name}_K", rf"{name}_{{K}}" if "_" not in name else
                            f"{name[:-1]}{{{name[-1]},K}}", k.profil.masse[name] * 1e-3)

        def ort(name: str, E: Wert, R: Wert, titel: str) -> Ausnuetzung:
            v = Vergleich(E, R)
            v.bedingung(p, titel)
            return Ausnuetzung(name, v)

        F = w.kraft("F_Rd", "F_{c,Rd}", k.b_eff * k.h_n * k.f)
        p.formel(F, r"@b \cdot @h \cdot @f",
                 {"b": w.laenge("b_eff", "b_{eff}", k.b_eff), "h": w.laenge("h_n", "h_n", k.h_n),
                  "f": w.spannung("f_K", "f_{K,Rd}", k.f, stellen=2)},
                 titel=T("Beton vor der Knagge"), referenz="nach Vorgabe",
                 name="Druck vor einer Knagge")
        orte = [ort(T("Beton vor der Knagge"), V, F, T("Querkraft gegen Druck vor der Knagge"))]
        h, b_K, t_f, t_w = (mass(n) for n in ("h", "b", "t_f", "t_w"))
        M = w.moment("M_K", "M_{K,Ed}", V.groesse.si * k.z, stellen=2)
        p.formel(M, r"@V \cdot @z", {"V": V, "z": w.laenge("z_K", "z_K", k.z)},
                 titel=T("Moment in der Knagge an der Fussplatte"), referenz="nach Vorgabe",
                 name="Moment einer Knagge")
        f_yd = e["f_yd_blech"]
        M_Rd = w.moment("M_Rd", "M_{K,Rd}", b_K.groesse.si * t_f.groesse.si
                        * (h.groesse.si - t_f.groesse.si) * f_yd.groesse.si, stellen=2)
        p.formel(M_Rd, r"@b \cdot @t \cdot \left(@h - @t\right) \cdot @f",
                 {"b": b_K, "t": t_f, "h": h, "f": f_yd}, titel=T("Moment, das ihre Flansche tragen"),
                 referenz=REFERENZ_BIEGUNG, name="Biegewiderstand der Flansche eines I-Profils")
        orte.append(ort(T("Flansche der Knagge"), M, M_Rd, T("Moment gegen Biegewiderstand")))
        tau_y, g = e["tau_y_blech"], e["gamma_M1_blech"]
        V_Rd = w.kraft("V_Rd", "V_{K,Rd}", (h.groesse.si - 2.0 * t_f.groesse.si) * t_w.groesse.si
                       * tau_y.groesse.si / g.groesse.si)
        p.formel(V_Rd, r"\left(@h - 2 \cdot @t\right) \cdot @s \cdot \frac{@f}{@g}",
                 {"h": h, "t": t_f, "s": t_w, "f": tau_y, "g": g},
                 titel=T("Querkraft, die ihr Steg trägt"), referenz=REFERENZ_SCHUB,
                 name="Schubwiderstand des Stegs eines I-Profils")
        orte.append(ort(T("Steg der Knagge"), V, V_Rd, T("Querkraft gegen Schubwiderstand")))
        return orte


class Fussnaht(Verbindungsnachweis):
    """Die Kehlnähte rings um die Stütze und um die Knagge."""

    THEMA = T("Kehlnähte am Fuss")
    ART = "Fw"
    FELD = "fussnaht"

    def fall(self, e, p, w, b, wirkung: Fusswirkung) -> Fallausgang:
        if not wirkt(wirkung):
            return OHNE
        fuss: Fuss = b.bausteine
        zu_weich = kehlnaht.zu_weich(e, ("stuetze", "blech"))
        if zu_weich:
            return zu_weich
        orte = self._stuetze(e, p, w, fuss, wirkung)
        if fuss.knagge is not None and wirkung.V > NICHTS:
            orte += self._knagge(e, p, w, fuss, wirkung)
        return massgebend(orte)

    @staticmethod
    def _je_laenge(w: Zwischenwerte, name: str, symbol: str, si: float) -> Wert:
        return w.wert(name, symbol, Groesse.aus_si(si, N_PRO_MM), 0)

    def _gegen(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, kurz: str, a: str,
               staehle: Tuple[str, ...], orte: List[Tuple[str, Wert]]) -> List[Ausnuetzung]:
        """Die Kräfte je Länge an einer Naht gegen ihren Widerstand."""
        R = kehlnaht.widerstand_schreiben(
            p, Zwischenwerte(f"{w.basis}.{kurz}"), a=e[a], f_uE=e["f_uE"],
            f_y=kehlnaht.schwaechster(e, staehle), gamma_M2=e["gamma_M2_blech"])
        heraus = []
        for ort, q in orte:
            v = Vergleich(q, R)
            v.bedingung(p, T("Kraft je Länge gegen Widerstand der Naht"))
            heraus.append(Ausnuetzung(ort, v))
        return heraus

    def _stuetze(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, fuss: Fuss,
                 wirkung: Fusswirkung) -> List[Ausnuetzung]:
        N = w.kraft("N_Ed", "N_{Ed}", abs(wirkung.N))
        V = w.kraft("V_Ed", "V_{Ed}", wirkung.V)
        l_V = w.laenge("l_V", "l_V", fuss.l_V, stellen=0)
        if fuss.kontakt and wirkung.N < -NICHTS:
            p.annahme(T("Der Druck geht über Kontakt in die Fussplatte: das Ende der Stütze liegt "
                        "eben auf ({stelle}).", stelle=normstelle(REFERENZ_KONTAKT)))
            quer = w.kraft("V_w", "V_{w,Ed}", max(wirkung.V, QUER_AB * N.groesse.si))
            p.formel(quer, r"\max\left[@V;\ 0.025 \cdot @N\right]", {"V": V, "N": N},
                     titel=T("Was die Naht quer zur Stütze mindestens hält"),
                     referenz=REFERENZ_QUER, name="Querkraft an einem Kontaktstoss")
            q = self._je_laenge(w, "q_V", "q_{V,Ed}", quer.groesse.si / fuss.l_V)
            p.formel(q, r"\frac{@V}{@l}", {"V": quer, "l": l_V},
                     titel=T("Querkraft je Länge, auf die Nähte in ihrer Richtung"),
                     referenz="nach Vorgabe", name="Querkraft je Länge einer Naht")
            F = q
        else:
            U = w.laenge("U_w", "U_w", fuss.naht.umfang, stellen=0)
            q_N = self._je_laenge(w, "q_N", "q_{N,Ed}", N.groesse.si / fuss.naht.umfang)
            p.formel(q_N, r"\frac{@N}{@U}", {"N": N, "U": U},
                     titel=T("Normalkraft je Länge, auf die Naht ringsum"), referenz="nach Vorgabe",
                     name="Normalkraft je Länge einer Naht ringsum")
            q_V = self._je_laenge(w, "q_V", "q_{V,Ed}", wirkung.V / fuss.l_V)
            p.formel(q_V, r"\frac{@V}{@l}", {"V": V, "l": l_V},
                     titel=T("Querkraft je Länge, auf die Nähte in ihrer Richtung"),
                     referenz="nach Vorgabe", name="Querkraft je Länge einer Naht")
            F = self._je_laenge(w, "F_Ed", "F_{Ed}", math.hypot(q_N.groesse.si, q_V.groesse.si))
            p.formel(F, r"\sqrt{\left(@x\right)^{2} + \left(@z\right)^{2}}", {"x": q_N, "z": q_V},
                     titel=T("Resultierende je Länge"), referenz="SIA 263:2013, 6.3.2.1",
                     name="Resultierende in einer Kehlnaht")
        return self._gegen(e, p, w, "stuetze", "a", ("stuetze", "blech"),
                           [(T("Naht an der Stütze"), F)])

    def _knagge(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, fuss: Fuss,
                wirkung: Fusswirkung) -> List[Ausnuetzung]:
        """Das Moment als Kräftepaar in den Nähten der Flansche, V in denen des Stegs."""
        naht = Naht(fuss.knagge.profil)
        V = w.kraft("V_Ed", "V_{Ed}", wirkung.V)
        M = w.moment("M_K", "M_{K,Ed}", wirkung.M, stellen=2)
        arm = naht.mm("h") - naht.mm("t_f")
        q_f = self._je_laenge(w, "q_f", "q_{f,Ed}", wirkung.M / (arm * naht.am_flansch))
        p.formel(q_f, r"\frac{@M}{\left(@h - @t\right) \cdot @l}",
                 {"M": M, "h": w.laenge("h_K", "h_{K}", naht.mm("h")),
                  "t": w.laenge("t_f_K", "t_{f,K}", naht.mm("t_f")),
                  "l": w.laenge("l_f", "l_f", naht.am_flansch, stellen=0)},
                 titel=T("Knagge: Kraft je Länge an einem Flansch, aus dem Moment"),
                 referenz="nach Vorgabe", name="Moment in den Nähten der Flansche")
        q_w = self._je_laenge(w, "q_w", "q_{w,Ed}", wirkung.V / naht.am_steg)
        p.formel(q_w, r"\frac{@V}{@l}",
                 {"V": V, "l": w.laenge("l_w", "l_w", naht.am_steg, stellen=0)},
                 titel=T("Knagge: Kraft je Länge am Steg, aus V"), referenz="nach Vorgabe",
                 name="Querkraft je Länge einer Naht")
        return self._gegen(e, p, w, "knagge", "a_K", ("blech",),
                           [(T("Naht am Flansch der Knagge"), q_f),
                            (T("Naht am Steg der Knagge"), q_w)])


#: Alle Nachweise am Fuss, in der Folge ihrer Herleitung.
NACHWEISE = (Fussdruck, Fussschub, Fussnaht)
