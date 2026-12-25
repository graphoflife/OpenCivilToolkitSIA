"""
opencivil/verbindungen/nachweise_auflager.py -- die Nachweise am Auflager eines Stahlträgers auf Beton.

VERANTWORTUNG:
Drei Fragen, je mit einem Erfüllungsgrad je Kombination, aus den Bausteinen
des Auflagers (:mod:`.auflager`):

- ob Mörtel und Beton unter der Lagerplatte die Auflagerkraft tragen;
- ob der Steg des Trägers sie einleitet, ohne zu fliessen und ohne
  auszuweichen (SIA 263:2013, 4.6.2 und 4.6.3);
- ob die Reibung eine Kraft längs des Trägers hält.

WAS OFFEN BLEIBT:
Ein Träger, der abhebt: das braucht Anker im Beton.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from opencivil.core.nachweis import NICHT_FUEHRBAR, Fallausgang, Vergleich
from opencivil.core.sprache import T
from opencivil.verbindungen.auflager import Auflager, Auflagerkraefte
from opencivil.verbindungen.nachweise import NICHTS, OHNE, Ausnuetzung, Verbindungsnachweis, massgebend


class Auflagerdruck(Verbindungsnachweis):
    """Die Auflagerkraft gegen das, was Mörtel und Beton unter der Platte tragen."""

    THEMA = T("Druck unter der Lagerplatte")
    ART = "N"
    FELD = "auflagerdruck"

    def fall(self, e, p, w, b, wirkung: Auflagerkraefte) -> Fallausgang:
        if wirkung.A < -NICHTS:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Der Träger hebt ab: das braucht Anker im Beton, und die sind hier nicht geprüft."))
        if wirkung.A <= NICHTS:
            return OHNE
        a: Auflager = b.bausteine
        A = w.kraft("A_Ed", "A_{Ed}", wirkung.A)
        R = w.kraft("R_P", "R_{P,Rd}", a.l_eff * a.b_eff * a.f)
        p.formel(R, r"@l \cdot @b \cdot @f",
                 {"l": w.laenge("l_eff", "l_{eff}", a.l_eff), "b": w.laenge("b_eff", "b_{eff}", a.b_eff),
                  "f": w.spannung("f_Rd", "f_{Rd}", a.f, stellen=2)},
                 titel=T("Was die Fläche trägt, die unter der Platte drückt"), referenz="nach Vorgabe",
                 name="Druckwiderstand unter einer Lagerplatte")
        v = Vergleich(A, R)
        v.bedingung(p, T("Auflagerkraft gegen Widerstand"))
        return Fallausgang(ausgang=v)


class Stegeinleitung(Verbindungsnachweis):
    """Die Auflagerkraft gegen das, was der Steg ohne Rippen einleitet."""

    THEMA = T("Steg über dem Auflager")
    ART = "Fcw"
    FELD = "stegeinleitung"

    def fall(self, e, p, w, b, wirkung: Auflagerkraefte) -> Fallausgang:
        if wirkung.A <= NICHTS:
            return OHNE
        a: Auflager = b.bausteine
        A = w.kraft("A_Ed", "A_{Ed}", wirkung.A)
        orte = []
        for ort, F, titel in (
                (T("der Steg fliesst"), w.kraft("F_w", "F_{w,Rd}", a.F_w), T("Bis der Steg fliesst")),
                (T("der Steg weicht aus"), w.kraft("F_D", "F_{D,Rd}", a.druck.F), T("Bis der Steg ausweicht"))):
            v = Vergleich(A, F)
            v.bedingung(p, titel)
            orte.append(Ausnuetzung(ort, v))
        return massgebend(orte)


class Auflagerreibung(Verbindungsnachweis):
    """Eine Kraft längs des Trägers gegen die Reibung unter der Lagerplatte."""

    THEMA = T("Kraft längs des Trägers")
    ART = "V"
    FELD = "auflagerreibung"

    def fall(self, e, p, w, b, wirkung: Auflagerkraefte) -> Fallausgang:
        if wirkung.H <= NICHTS:
            return OHNE
        H = w.kraft("H_Ed", "H_{Ed}", wirkung.H)
        A = w.kraft("A_Ed", "A_{Ed}", max(wirkung.A, 0.0))
        R = w.kraft("H_Rd", "H_{Rd}", e.g("mu").si * A.groesse.si)
        p.formel(R, r"@m \cdot @A", {"m": e["mu"], "A": A},
                 titel=T("Reibung unter der Lagerplatte, mit der Auflagerkraft dieser Kombination"),
                 referenz="nach Vorgabe", name="Reibung unter einer Lagerplatte")
        v = Vergleich(H, R)
        v.bedingung(p, T("Kraft längs gegen Reibung"))
        return Fallausgang(ausgang=v, begruendung=T("Durch Reibung.") if wirkung.A > NICHTS else T(
            "Ohne Druck gibt es keine Reibung."))


NACHWEISE = (Auflagerdruck, Stegeinleitung, Auflagerreibung)
