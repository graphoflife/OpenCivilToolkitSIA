"""
opencivil/geotechnik/gleiten.py -- das Gleiten eines Flachfundaments in seiner Sohle.

VERANTWORTUNG:
Der Nachweis :class:`Gleiten`: je Einwirkungskombination der
Gleitwiderstand in der Sohle nach SIA 267:2013, 8.5.2.2 -- drainiert
T_Rd = N_Ed · tan delta_d / gamma_R, Gl. (31), mit
delta_k = min(k_delta · phi_k; 35°) nach 8.4.1.1 und
tan delta_d = tan delta_k / gamma_phi; undrainiert T_Rd = A' · s_u,d / gamma_R,
Gl. (32), mit der Fläche A', auf der die Last mittig steht: b · L, am
Streifen b je Meter, ausmittig b' · L'
(:meth:`~opencivil.geotechnik.fundament.Fundamentnachweis.wirksame_sohle`).
Das Fundament und seine Bemessungswerte stehen in
:mod:`~opencivil.geotechnik.fundament`. Mit phi'_k auch beim örtlichen
Abscheren: es betrifft den Grundbruch, nicht die Fuge.

EINHEITEN:
Alles in SI-Basis; die Winkel als Groessen in Grad.
"""

from __future__ import annotations

import math

from opencivil.core.berechnung import Ausfuehrung, Eingaben
from opencivil.core.einheiten import GRAD, Groesse
from opencivil.core.nachweis import VERFEHLT, Fallausgang
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.geotechnik.fundament import (
    OHNE_FLAECHE, Fundamentnachweis, Kombination, Sohle,
)
from opencivil.geotechnik.verhalten import Verhalten

#: Wie gross der Sohlreibungswinkel delta_k höchstens ist, in Grad -- SIA 267:2013, 8.4.1.1.
SOHLREIBUNG_GRENZE = 35.0


class Gleiten(Fundamentnachweis):
    """
    Der Gleitwiderstand in der Sohle je Kombination nach SIA 267:2013,
    8.5.2.2 -- drainiert aus der Reibung, undrainiert aus der Scherfestigkeit
    --, ohne Erdwiderstand, wie im Buch für eine geneigte Sohle.
    """

    THEMA = T("Gleiten")
    ART = "GL"
    FELD = "gleiten"
    BODEN = {Verhalten.DRAINIERT: ("phi_k", "gamma_phi", "delta_faktor", "c_eff"),
             Verhalten.UNDRAINIERT: ("s_u_d",)}
    MASSE = ("b", "L", "gamma_R")

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        p.titel(T("Gleiten"))
        p.erklaerung(
            T("Die Kraft T in der Sohle muss die Sohlfuge aufnehmen: drainiert durch Reibung "
              "zwischen Fundament und Boden, undrainiert durch die Scherfestigkeit des Bodens. "
              "Ein Erdwiderstand vor dem Fundament wird nicht angesetzt.")
        )
        delta = (self._sohlreibung(e, p)
                 if self.fundament.verhalten is Verhalten.DRAINIERT else None)

        def ein_teil(k: Kombination) -> Fallausgang:
            zw = Zwischenwerte(f"{self.id}.{k.kennung}")
            p.titel(T("Gleiten – {k.name}", k=k), ebene=3)
            N = zw.wert("N_Ed", "N_{Ed}", k.N_Ed, 1, T("Einwirkung normal zur Sohle"))
            T_Ed = zw.wert("T_Ed", "T_{Ed}", k.T_Ed, 1, T("Einwirkung"))
            if delta is None:
                # Undrainiert trägt die Fläche, auf der die Last mittig steht (32).
                sohle = self.wirksame_sohle(e, p, zw, k, N)
                if not sohle.traegt:
                    p.text(OHNE_FLAECHE)
                    return Fallausgang(ausgang=VERFEHLT, begruendung=OHNE_FLAECHE)
                T_Rd = self._undrainiert(e, p, zw, sohle)
            else:
                T_Rd = self._drainiert(e, p, zw, N, delta)
            v, satz = self.vergleichen(p, k, T_Ed, T_Rd, ("T_Ed", "T_Rd"))
            return Fallausgang(ausgang=v, begruendung=satz)

        return self.je_teil(p, self.kombinationen, ein_teil)

    def _sohlreibung(self, e: Eingaben, p: Protokoll) -> Wert:
        """delta_k nach SIA 267:2013, 8.4.1.1, und daraus der Bemessungswert delta_d."""
        werte = Zwischenwerte(self.id)
        phi_k, k_delta, gamma_phi = e["phi_k"], e["delta_faktor"], e["gamma_phi"]
        delta_k = werte.wert("delta_k", r"\delta_k", Groesse.aus_si(min(
            k_delta.groesse.si * phi_k.groesse.si, math.radians(SOHLREIBUNG_GRENZE)), GRAD), 2,
            T("Sohlreibungswinkel, charakteristisch"))
        p.formel(delta_k, rf"\min\left[@k \cdot @phi_k;\ {SOHLREIBUNG_GRENZE:g}^\circ\right]",
                 {"k": k_delta, "phi_k": phi_k}, titel=T("Sohlreibungswinkel, charakteristisch"),
                 referenz="SIA 267:2013, 8.4.1.1, (27), (28)", name="Reibungswinkel der Sohlfuge")
        delta_d = werte.wert("delta_d", r"\delta_d", Groesse.aus_si(
            math.atan(math.tan(delta_k.groesse.si) / gamma_phi.groesse.si), GRAD), 2,
            T("Sohlreibungswinkel, Bemessungswert"))
        p.formel(delta_d, r"\arctan\left(\frac{\tan @delta_k}{@gamma_phi}\right)",
                 {"delta_k": delta_k, "gamma_phi": gamma_phi},
                 titel=T("Sohlreibungswinkel, Bemessungswert"), referenz="SIA 267:2013, 8.5.2.2",
                 name="Bemessungswert des Sohlreibungswinkels")
        if e.g("c_eff").si > 0.0:
            p.text(T("Die Kohäsion zählt in der Sohlfuge nicht: SIA 267:2013, 8.4.1.2, lässt sie "
                     "nur zu, wo sicher ist, dass sie dauerhaft bleibt."))
        return delta_d

    def _undrainiert(self, e: Eingaben, p: Protokoll, zw: Zwischenwerte, sohle: Sohle) -> Wert:
        """Die Scherfestigkeit auf der Fläche A', durch γ_R geteilt, wie (32) es schreibt."""
        s_u = e["s_u_d"]
        return self.geteilt(p, zw, "T_Rd", sohle.flaeche * s_u.groesse.si,
                            rf"{sohle.vorlage} \cdot @s_u", {**sohle.masse, "s_u": s_u},
                            e["gamma_R"], titel=T("Gleitwiderstand, undrainiert"),
                            referenz="SIA 267:2013, 8.5.2.2, (32)", name="Gleitwiderstand")

    def _drainiert(self, e: Eingaben, p: Protokoll, zw: Zwischenwerte, N: Wert,
                   delta: Wert) -> Wert:
        """Die Reibung unter N, durch γ_R geteilt, wie (31) es schreibt."""
        return self.geteilt(p, zw, "T_Rd", N.groesse.si * math.tan(delta.groesse.si),
                            r"@N \cdot \tan @delta", {"N": N, "delta": delta}, e["gamma_R"],
                            titel=T("Gleitwiderstand"), referenz="SIA 267:2013, 8.5.2.2, (31)",
                            name="Gleitwiderstand")
