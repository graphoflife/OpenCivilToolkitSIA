"""
opencivil/verbindungen/nachweise_holzfuss.py -- die Nachweise für ein Holz auf Beton (SIA 265:2012, SIA 262:2025).

VERANTWORTUNG:
Drei Fragen, je mit einem Erfüllungsgrad je Kombination, aus den Bausteinen
eines Holzfusses (:mod:`.holzfuss`):

- ob das Holz den Druck trägt: längs der Faser an seiner Stirn, quer dazu als
  Schwelle;
- ob Mörtel und Beton ihn tragen;
- was V hält und was abhebt: die Reibung oder ein Produkt.

Die Bemessungswerte des Holzes gelten für die Feuchteklasse 1 ohne stossartige
Einwirkung: sie bekommen η = η_w · η_t, die übrigen nicht.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Querkraft und Zug am selben Produkt zählen zusammen, jede mit dem Teil, den sie
braucht. Das ist nie zu günstig; manches Datenblatt lässt mehr zu.

WAS OFFEN BLEIBT:
Eine Kraft, die abhebt, wo nur die Reibung hält.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from opencivil.core.berechnung import Eingaben
from opencivil.core.nachweis import NICHT_FUEHRBAR, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.nachweis.qa_holz_werte import beiwert
from opencivil.verbindungen.holzfuss import Fusskraefte, Halt, Holzfuss
from opencivil.verbindungen.mittel import querdruck
from opencivil.verbindungen.nachweise import NICHTS, OHNE, Verbindungsnachweis


class Holzfussnachweis(Verbindungsnachweis):
    """Ein Nachweis am Fuss: er liest seine Kräfte und ob sie stossartig sind."""

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        return self.am_fuss(e, p, w, b.bausteine, b.wirkungen[teil.kennung], teil.stossartig)

    def am_fuss(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, fuss: Holzfuss, k: Fusskraefte,
                stossartig: bool) -> Fallausgang:
        raise NotImplementedError


class Holzpressung(Holzfussnachweis):
    """Der Druck gegen das, was das Holz dort trägt."""

    THEMA = T("Druck im Holz")
    ART = "Fc"
    FELD = "holzpressung"

    def am_fuss(self, e, p, w, fuss, k, stossartig) -> Fallausgang:
        if k.P <= NICHTS:
            return OHNE
        kraft = w.kraft("P_Ed", "P_{Ed}", k.P)
        eta = beiwert(p, w, e["eta_w"], stossartig)
        fest = e["f_c_0_d_holz" if fuss.laengs else "f_c_90_d_holz"]
        R = w.kraft("R_H", "R_{H,d}", eta.groesse.si * fuss.f_H * fuss.A_H)
        p.formel(R, r"@e \cdot @f \cdot @A",
                 {"e": eta, "f": fest, "A": w.flaeche("A_H", "A_H", fuss.A_H)},
                 titel=(T("Was die Stirn auf Stahl trägt, längs der Faser gedrückt") if fuss.laengs else
                        T("Was die Schwelle trägt, auf ganzer Länge quer zur Faser gedrückt")),
                 referenz=querdruck.REFERENZ_STIRN_STEIF if fuss.laengs else querdruck.REFERENZ_QUER,
                 name="Druckwiderstand eines Holzes auf Beton")
        v = Vergleich(kraft, R)
        v.bedingung(p, T("Druck gegen Widerstand"))
        return Fallausgang(ausgang=v)


class Betonpressung(Holzfussnachweis):
    """Der Druck gegen das, was Mörtel und Beton tragen."""

    THEMA = T("Druck auf Mörtel und Beton")
    ART = "N"
    FELD = "betonpressung"

    def am_fuss(self, e, p, w, fuss, k, stossartig) -> Fallausgang:
        if k.P <= NICHTS:
            return OHNE
        kraft = w.kraft("P_Ed", "P_{Ed}", k.P)
        R = w.kraft("R_B", "R_{B,d}", fuss.f_B * fuss.A_B)
        p.formel(R, r"@f \cdot @A", {"f": w.spannung("f_Rd", "f_{Rd}", fuss.f_B, stellen=2),
                                     "A": w.flaeche("A_eff", "A_{eff}", fuss.A_B)},
                 titel=T("Was Mörtel und Beton unter dieser Fläche tragen"), referenz="nach Vorgabe",
                 name="Druckwiderstand unter einem Holz auf Beton")
        v = Vergleich(kraft, R)
        v.bedingung(p, T("Druck gegen Widerstand"))
        return Fallausgang(ausgang=v)


class Verankerung(Holzfussnachweis):
    """Was V hält und was abhebt."""

    THEMA = T("Querkraft und Abheben am Holz")
    ART = "V"
    FELD = "holzverankerung"

    def am_fuss(self, e, p, w, fuss, k, stossartig) -> Fallausgang:
        if fuss.halt is Halt.REIBUNG:
            return self._reibung(e, p, w, k)
        return self._produkt(p, w, fuss, k)

    @staticmethod
    def _reibung(e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Fusskraefte) -> Fallausgang:
        if k.Z > NICHTS:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Zug hebt das Holz ab, und Reibung hält ihn nicht: es braucht ein Produkt mit einem "
                "Widerstand aus dem Datenblatt."))
        if k.V <= NICHTS:
            return OHNE
        V = w.kraft("V_Ed", "V_{Ed}", k.V)
        druck = w.kraft("P_Ed", "P_{Ed}", max(k.P, 0.0))
        R = w.kraft("V_Rd", "V_{Rd}", e.g("mu").si * druck.groesse.si)
        p.formel(R, r"@m \cdot @P", {"m": e["mu"], "P": druck},
                 titel=T("Reibung mit dem Druck dieser Kombination"), referenz="nach Vorgabe",
                 name="Reibung unter einem Holz auf Beton")
        v = Vergleich(V, R)
        v.bedingung(p, T("Querkraft gegen Reibung"))
        return Fallausgang(ausgang=v, begruendung=T("Durch Reibung.") if k.P > NICHTS else T(
            "Ohne Druck gibt es keine Reibung: V braucht ein Produkt."))

    @staticmethod
    def _produkt(p: Protokoll, w: Zwischenwerte, fuss: Holzfuss, k: Fusskraefte) -> Fallausgang:
        if k.V <= NICHTS and k.Z <= NICHTS:
            return OHNE
        if k.Z > NICHTS and fuss.Z_R <= NICHTS:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Zug hebt das Holz ab, und das Produkt hat keinen Widerstand dagegen."))
        V, V_Rd = w.kraft("V_Ed", "V_{Ed}", k.V), w.kraft("V_Rd", "V_{Rd}", fuss.V_R)
        Z, Z_Rd = w.kraft("Z_Ed", "Z_{Ed}", k.Z), w.kraft("Z_Rd", "Z_{Rd}", fuss.Z_R)
        if k.Z <= NICHTS:
            v, titel = Vergleich(V, V_Rd), T("Querkraft gegen Widerstand")
        elif k.V <= NICHTS:
            v, titel = Vergleich(Z, Z_Rd), T("Zug gegen Widerstand")
        else:
            summe = w.zahl("n", "n", k.V / fuss.V_R + k.Z / fuss.Z_R, stellen=2)
            p.formel(summe, r"\frac{@V}{@R} + \frac{@Z}{@S}", {"V": V, "R": V_Rd, "Z": Z, "S": Z_Rd},
                     titel=T("Wie viel vom Widerstand des Produkts Querkraft und Zug zusammen brauchen"),
                     referenz="nach Vorgabe", name="Querkraft und Zug an einem Produkt")
            v, titel = Vergleich(summe, w.zahl("eins", "1", 1.0, stellen=0)), T(
                "Querkraft und Zug zusammen")
        v.bedingung(p, titel)
        return Fallausgang(ausgang=v, begruendung=T("Nach dem Datenblatt des Produkts."))


NACHWEISE = (Holzpressung, Betonpressung, Verankerung)
