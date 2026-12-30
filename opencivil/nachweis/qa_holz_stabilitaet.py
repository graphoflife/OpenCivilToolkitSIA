"""
opencivil/nachweis/qa_holz_stabilitaet.py -- Knicken und Kippen eines Holzstabs nach SIA 265:2012.

VERANTWORTUNG:
Je Stabilitaetsfall der Querschnittsanalyse ein Nachweis mit seiner
Herleitung, je Hauptachse fuer sich (4.2.8.5) -- gerechnet wird in
:mod:`opencivil.holzbau.gleichungen`:

* Knicken um eine Achse, wo der Stab gedrueckt ist und um sie eine
  Knicklaenge hat: die Schlankheit ``λ = L_K/i``, die relative nach (34) mit
  ``f_c,0,k`` und ``E_0,05`` aus Anhang B, ``k_c`` nach (30) und (31);
* Kippen um die starke Achse, wo ein Moment um sie wirkt und die Kipplaenge
  ``L_D`` nicht null ist: ``σ_m,crit`` nach (41), ``λ_rel,m`` nach (40),
  ``k_m`` nach (39);
* je Achse (29) mit Druck allein, (37) mit Druck und Biegung, (38) mit
  Biegung allein.

Der Erfuellungsgrad wie in der Tragsicherheit
(:mod:`opencivil.nachweis.qa_holz`): die Normalkraft bleibt, die Momente
wachsen um ``λ``; massgebend ist die Achse mit dem kleineren. Ohne Moment
steht die Druckkraft gegen den Knickwiderstand.

NACH VORGABE, NICHT NACHGESCHLAGEN:
* ``λ_rel`` und ``σ_m,crit`` mit den Werten aus Anhang B, ohne η_w: die
  Feuchteklasse mindert die Steifigkeit dort nicht.
* ``k_h`` gilt beim Brettschichtholz auch in (37) und (38), wie im
  Querschnitt.
* ψ zaehlt nicht: (37) und (38) nehmen das groesste Moment im Stab, wie es
  eingegeben ist.

WAS GRAU STEHT:
Kippen eines Querschnitts, der kein Rechteck ist: (41) gilt fuer das
Rechteck ``b × h`` (:data:`KIPPEN_NUR_RECHTECK`).

VORZEICHEN:
N < 0 Druck; M_y > 0 zieht unten, M_z > 0 links. Die Gleichungen nehmen
Betraege.
"""

from __future__ import annotations

import math
from typing import AbstractSet, Dict, List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import fest, kleinstes, knapp
from opencivil.core.nachweis import NICHT_FUEHRBAR, UNBESCHRAENKT, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.holzbau import gleichungen as gl
from opencivil.holzbau.querschnitt import starke_achse
from opencivil.material.holz import eta_t
from opencivil.nachweis.lastfallnachweis import (
    Lastfallnachweis, ansatz_erfuellungsgrad, einwirkungstabelle, richtungswiderstand,
)
from opencivil.nachweis.qa_holz import ansaetze, bemessungswerte
from opencivil.nachweis.qa_holz_werte import (
    KENNWERTE, KENNWERTE_STAB, HolzwerteQA, beiwert, kennwert, stoffbezuege,
)
from opencivil.querschnitt.analyse import Querschnittsanalyse
from opencivil.stahlbau.stabilitaet import Stabfall

#: Warum ein Querschnitt, der kein Rechteck ist, beim Kippen grau steht.
KIPPEN_NUR_RECHTECK = (T("Kippen weist das Werkzeug beim Holz nur für ein Rechteck nach, mit "
                         "(41). Ist der Stab seitlich gehalten, gilt die Kipplänge L_D = 0."))

#: Was ein Fall sagt, in dem weder Knicken noch Kippen zaehlt.
NICHTS_ZU_PRUEFEN = (T("Kein Knicken und kein Kippen: der Stab ist nicht gedrückt, wo er eine "
                       "Knicklänge hat, und kein Moment um die starke Achse wirkt über eine "
                       "Kipplänge."))

REFERENZ = "SIA 265:2012, 4.2.8; 4.2.9"


class HolzStabilitaetQA(Lastfallnachweis):
    """Knicken und Kippen eines Holzstabs, je Fall -- siehe Dateikopf."""

    THEMA = T("Knicken und Kippen eines Holzstabs")
    LANGNAME = T("Knicken und Kippen")
    ART = T("Stab")
    KURZ = "holz_stab"

    def __init__(self, analyse: Querschnittsanalyse, faelle: Sequence[Stabfall],
                 werte: HolzwerteQA, stossartig: AbstractSet[str] = frozenset()) -> None:
        self.werte = werte
        self.stossartig = frozenset(stossartig)
        bezuege = ([Eingabebezug(k, analyse.id_von(k)) for k in ("A", "I_y", "I_z")]
                   + werte.als_eingaben() + stoffbezuege(werte.stoff, *KENNWERTE, *KENNWERTE_STAB))
        super().__init__(analyse, faelle, bezuege=bezuege, referenz=REFERENZ)

    def belastet(self, fall: Stabfall) -> bool:
        return fall.N != 0.0 or any(self._momente(fall).values())

    def einwirkung(self, p: Protokoll, fall: Stabfall) -> None:
        einwirkungstabelle(p, self.analyse.biegung, fall,
                           ("N", "M_y", "M_z", "L_K_y", "L_K_z", "L_D"), kopf=T("Einwirkung und "
                                                                                "Stab"),
                           titel=T("Einwirkung und Stab – eine Länge null heisst gehalten"))

    # -- Pruefen ----------------------------------------------------------------

    def pruefe(self, e: Eingaben, p: Protokoll):
        p.titel(self.langname)
        p.erklaerung(
            T("Der Stab hat den gezeichneten Querschnitt. Je Achse für sich: wo er gedrückt ist "
              "und eine Knicklänge hat, mindert k_c die Druckfestigkeit; um die starke Achse, wo "
              "ein Moment über eine Kipplänge wirkt, mindert k_m die Biegefestigkeit. Dann (37) "
              "mit Druck, (38) ohne. Die Normalkraft bleibt, die Momente wachsen um λ, bis die "
              "Gleichung aufgeht."))
        p.annahme(T("Die relative Schlankheit beim Knicken und beim Kippen mit f_c,0,k, f_m,k und"
                    " E_0,05 aus Anhang B, ohne η_w; beim Brettschichtholz mindert k_h auch in "
                    "(37) und (38) – nach Vorgabe, nicht nachgeschlagen."))
        bemessungswerte(p)
        ansaetze(p, self._gleichungen(e))
        ansatz_erfuellungsgrad(p)
        return self.je_fall(p, lambda fall, werte: self._ein_fall(p, werte, e, fall))

    def _gleichungen(self, e: Eingaben) -> set:
        """Welche Gleichungen die Faelle brauchen -- fuer die Ansaetze vorweg."""
        kipp = self._kippachse(e)
        gleichungen = set()
        for fall in self.faelle:
            M = self._momente(fall)
            for a in ("y", "z"):
                if fall.N < 0.0 and fall.knicklaenge(a) > 0.0:
                    gleichungen.add("(37)" if M[a] else "(29)")
                elif a == kipp and fall.L_D > 0.0 and M[a]:
                    gleichungen.add("(38)")
        return gleichungen

    def _kippachse(self, e: Eingaben) -> str:
        """Um welche Achse der Stab kippen kann: die starke."""
        return starke_achse(e.g("I_y").si, e.g("I_z").si)

    def _momente(self, fall: Stabfall) -> Dict[str, float]:
        """Je Achse das Moment in Nm, das zaehlt -- einachsig ohne M_z."""
        return dict(zip(("y", "z"), self.analyse.biegung.wirkt(fall.M_y, fall.M_z)))

    # -- Ein Fall ---------------------------------------------------------------

    def _ein_fall(self, p: Protokoll, werte: Zwischenwerte, e: Eingaben,
                  fall: Stabfall) -> Fallausgang:
        M = self._momente(fall)
        kipp = self._kippachse(e)
        kippt = fall.L_D > 0.0 and M[kipp] != 0.0
        if kippt and not self.werte.holz.rechteck:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=KIPPEN_NUR_RECHTECK)
        knickt = {a: fall.N < 0.0 and fall.knicklaenge(a) > 0.0 for a in ("y", "z")}
        achsen = [a for a in ("y", "z") if knickt[a] or (kippt and a == kipp)]
        if not achsen:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=NICHTS_ZU_PRUEFEN)
        if any(M[a] and fall.psi(a) != 1.0 for a in ("y", "z")):
            p.text(T("ψ zählt beim Holz nicht: (37) und (38) nehmen das grösste Moment im Stab, "
                     "wie es oben steht."))
        r = _Herleitung(p, e, werte, self.werte, beiwert(p, werte, e["eta_w"],
                                                         fall.name in self.stossartig),
                        fall, M, eta_t(fall.name in self.stossartig))
        ergebnisse = [r.achse(a, knickt[a], kippt and a == kipp) for a in achsen]
        return self._urteil(p, werte, r, fall, kleinstes(ergebnisse, lambda x: x[1].alpha))

    def _urteil(self, p: Protokoll, werte: Zwischenwerte, r: "_Herleitung", fall: Stabfall,
                massgebend: Tuple[str, gl.Stabachse]) -> Fallausgang:
        """Der Vergleich der massgebenden Achse: die Momente gegen ihren Widerstand, ohne Druck."""
        a, x = massgebend
        N_Ed = werte.kraft("N_Ed", "N_{Ed}", fall.N)
        begruendung = (T("{gleichung} um {a}, bei N_Ed = {N:.1f} kN.", gleichung=x.gleichung, a=a,
                         N=fall.N / 1e3) if fall.N
                       else T("{gleichung} um {a}.", gleichung=x.gleichung, a=a))
        if x.nur_druck:
            if x.biegung:
                p.text(T("Um {a} trägt schon die Druckkraft allein nicht: so weit müsste sie "
                         "kleiner sein.", a=a))
            return Fallausgang(ausgang=Vergleich(N_Ed, r.knickwiderstand(a, fall.N * x.alpha)),
                               begruendung=begruendung)
        M_Ed = werte.moment(f"M_{a}_Ed", rf"M_{{{a},Ed}}", abs(r.M[a]))
        M_Rd = richtungswiderstand(p, werte, M_Ed, x.alpha, kurz=f"M_{a}_Rd",
                                   symbol=rf"M_{{{a},Rd}}")
        return Fallausgang(ausgang=Vergleich(M_Ed, M_Rd),
                           begruendung=begruendung)


class _Herleitung:
    """Die Herleitung eines Falls, Achse fuer Achse -- mit den Werten, die die Achsen teilen."""

    def __init__(self, p: Protokoll, e: Eingaben, werte: Zwischenwerte, holz: HolzwerteQA,
                 eta: Wert, fall: Stabfall, M: Dict[str, float], eta_t_: float) -> None:
        self.p, self.e, self.werte, self.holz, self.eta, self.fall, self.M = (
            p, e, werte, holz, eta, fall, M)
        self.eta_zahl = e.g("eta_w").si * eta_t_
        self.sigma_c: Optional[Wert] = None
        if fall.N < 0.0:
            self.sigma_c = werte.spannung("sigma_c", r"\sigma_{c,0,d}", -fall.N / e.g("A").si,
                                          T("Druckspannung"), stellen=2)
            p.formel(self.sigma_c, r"\frac{@N}{@A}",
                     {"N": werte.kraft("N_betrag", r"|N_{Ed}|", -fall.N), "A": e["A"]},
                     titel=T("Druckspannung"), name="Normalspannung im Holz")
        self.k_c: Dict[str, Wert] = {}

    def kennwert(self, kurz: str) -> Wert:
        return kennwert(self.e, self.holz.stoff, kurz)

    def zahl(self, kurz: str) -> float:
        """Ein Kennwert des Holzes in N/mm²."""
        return self.kennwert(kurz).groesse.si / 1e6

    # -- Je Achse --------------------------------------------------------------------

    def achse(self, a: str, knickt: bool, kippt: bool) -> Tuple[str, gl.Stabachse]:
        """Knicken, Kippen und die Gleichung um ``a`` -- ihr Ergebnis mit der Achse."""
        p = self.p
        p.titel(T("Um {a}", a=a), ebene=4)
        k_c = self._knicken(a) if knickt else 1.0
        k_m = self._kippen(a) if kippt else 1.0
        sigma_m = self._biegespannung(a)
        f_m = self.zahl("f_m_d") * (self.e.g("k_h").si if self._mit_k_h(a) else 1.0)
        sigma_c = self.sigma_c.groesse.si / 1e6 if self.sigma_c is not None and knickt else 0.0
        x = gl.stabachse(sigma_c, sigma_m, f_c=self.eta_zahl * self.zahl("f_c_0_d"),
                         f_m=self.eta_zahl * f_m, k_c_=k_c, k_m_=k_m)
        self._gleichung(a, x, sigma_c, sigma_m, k_c, k_m)
        return a, x

    def _mit_k_h(self, a: str) -> bool:
        return self.holz.brettschicht and a == "y"

    def _biegespannung(self, a: str) -> float:
        """σ_m um ``a`` in N/mm², in die Herleitung -- null ohne Moment."""
        if not self.M[a]:
            return 0.0
        sigma = self.werte.spannung(f"sigma_m_{a}", rf"\sigma_{{m,{a},d}}",
                                    abs(self.M[a]) / self.e.g(f"W_{a}").si,
                                    T("Biegespannung um {a}", a=a), stellen=2)
        self.p.formel(sigma, r"\frac{@M}{@W}",
                      {"M": self.werte.moment(f"M_{a}_betrag", rf"|M_{{{a},Ed}}|",
                                              abs(self.M[a])),
                       "W": self.e[f"W_{a}"]},
                      titel=T("Biegespannung um {a}, an der weitesten Faser", a=a),
                      name="Biegespannung im Holz")
        return sigma.groesse.si / 1e6

    def _knicken(self, a: str) -> float:
        p, werte, e = self.p, self.werte, self.e
        i = werte.laenge(f"i_{a}", rf"i_{a}", math.sqrt(e.g(f"I_{a}").si / e.g("A").si),
                         T("Trägheitsradius"))
        p.formel(i, r"\sqrt{\frac{@I}{@A}}", {"I": e[f"I_{a}"], "A": e["A"]},
                 titel=T("Trägheitsradius um {a}", a=a), name="Trägheitsradius")
        L = werte.laenge(f"L_K_{a}", rf"L_{{K,{a}}}", self.fall.knicklaenge(a) * 1e-3,
                         T("Knicklänge"))
        lam = werte.zahl(f"lam_{a}", rf"\lambda_{a}", L.groesse.si / i.groesse.si,
                         T("Schlankheit"), stellen=1)
        p.formel(lam, r"\frac{@L}{@i}", {"L": L, "i": i}, titel=T("Schlankheit um {a}", a=a),
                 referenz=gl.REFERENZ_SCHLANKHEIT, name="Schlankheit eines Holzstabs")
        rel = gl.lambda_rel(lam.groesse.zahl, self.zahl("f_c_0_k"), self.zahl("E_0_05"))
        lam_rel = werte.zahl(f"lam_rel_{a}", rf"\lambda_{{rel,{a}}}", rel,
                             T("Relative Schlankheit beim Knicken"))
        p.formel(lam_rel, r"\frac{@lam}{\pi} \cdot \sqrt{\frac{@f}{@E}}",
                 {"lam": lam, "f": self.kennwert("f_c_0_k"), "E": self.kennwert("E_0_05")},
                 titel=T("Relative Schlankheit um {a}", a=a), referenz=gl.REFERENZ_LAMBDA,
                 name="Relative Schlankheit beim Knicken von Holz")
        k_c = self.k_c[a] = werte.zahl(f"k_c_{a}", rf"k_{{c,{a}}}",
                                       gl.k_c(rel, self.holz.art.beta_c), T("Knickbeiwert"))
        if rel <= gl.LAMBDA_0:
            p.wert(k_c, titel=T("λ_rel,{a} nicht über {knapp_gl_lambda_0}: der Stab knickt nicht,"
                                " k_c = 1", a=a, knapp_gl_lambda_0=knapp(gl.LAMBDA_0, 3)),
                   referenz=gl.REFERENZ_K_C)
            return 1.0
        beta = werte.zahl("beta_c", r"\beta_c", self.holz.art.beta_c,
                          T("Beiwert der Geradheit"), stellen=1)
        k = werte.zahl(f"k_{a}", rf"k_{a}", 0.5 * (1.0 + beta.groesse.zahl * (rel - gl.LAMBDA_0)
                                                    + rel * rel), T("Hilfswert beim Knicken"))
        p.formel(k, rf"0.5 \cdot \left(1 + @beta \cdot \left(@lam - {knapp(gl.LAMBDA_0, 3)}"
                    r"\right) + @lam^2\right)",
                 {"beta": beta, "lam": lam_rel},
                 titel=T("Hilfswert um {a}, β_c für {self.holz.art.value}", a=a, self=self),
                 referenz=gl.REFERENZ_K_C, name="Hilfswert beim Knicken von Holz")
        p.formel(k_c, r"\frac{1}{@k + \sqrt{@k^2 - @lam^2}}", {"k": k, "lam": lam_rel},
                 titel=T("Knickbeiwert um {a}", a=a), referenz=gl.REFERENZ_K_C,
                 name="Knickbeiwert des Holzes")
        return k_c.groesse.zahl

    def _kippen(self, a: str) -> float:
        p, werte, holz = self.p, self.werte, self.holz.holz
        b = werte.laenge("b_D", "b", holz.breite(a) * 1e-3, T("Breite des Rechtecks"))
        h = werte.laenge("h_D", "h", holz.hoehe(a) * 1e-3, T("Höhe des Rechtecks"))
        L = werte.laenge("L_D", "a", self.fall.L_D, T("Abstand der seitlichen Halterungen"))
        krit = werte.spannung("sigma_crit", r"\sigma_{m,crit}",
                              gl.sigma_m_crit(L.groesse.si * 1e3, b.groesse.si * 1e3,
                                              h.groesse.si * 1e3, self.zahl("E_0_05")) * 1e6,
                              T("Kippspannung"), stellen=1)
        p.formel(krit, r"\frac{0.75 \cdot @E \cdot @b^2}{@a \cdot @h}",
                 {"E": self.kennwert("E_0_05"), "b": b, "a": L, "h": h},
                 titel=T("Kippspannung des Rechtecks, Biegung um {a}", a=a), referenz=gl.REFERENZ_KIPPEN,
                 name="Kippspannung eines Rechtecks aus Holz")
        rel = gl.lambda_rel_m(self.zahl("f_m_k"), krit.groesse.si / 1e6)
        lam = werte.zahl("lam_rel_m", r"\lambda_{rel,m}", rel, T("Relative Schlankheit beim Kippen"))
        p.formel(lam, r"\sqrt{\frac{@f}{@s}}", {"f": self.kennwert("f_m_k"), "s": krit},
                 titel=T("Relative Schlankheit beim Kippen"), referenz=gl.REFERENZ_KIPPEN,
                 name="Relative Schlankheit beim Kippen von Holz")
        k_m = werte.zahl("k_m", "k_m", gl.k_m(rel), T("Kippbeiwert"))
        if rel <= 0.75:
            p.wert(k_m, titel=T("λ_rel,m nicht über 0.75: der Stab kippt nicht, k_m = 1"),
                   referenz=gl.REFERENZ_K_M)
        elif rel <= 1.4:
            p.formel(k_m, r"1.56 - 0.75 \cdot @lam", {"lam": lam},
                     titel=T("λ_rel,m zwischen 0.75 und 1.4"), referenz=gl.REFERENZ_K_M,
                     name="Kippbeiwert des Holzes")
        else:
            p.formel(k_m, r"\frac{1}{@lam^2}", {"lam": lam}, titel=T("λ_rel,m über 1.4"),
                     referenz=gl.REFERENZ_K_M, name="Kippbeiwert des Holzes")
        return k_m.groesse.zahl

    # -- Gleichung und Widerstand --------------------------------------------------------

    def _gleichung(self, a: str, x: gl.Stabachse, sigma_c: float, sigma_m: float,
                   k_c: float, k_m: float) -> None:
        """(37) oder (38) um ``a`` mit Zahlen -- und wie weit die Momente wachsen duerfen."""
        eta = fest(self.eta_zahl, 2)
        glieder: List[str] = []
        if sigma_c:
            glieder.append(rf"\frac{{{fest(sigma_c, 2)}}}{{{fest(k_c, 3)} \cdot {eta} \cdot "
                           rf"{fest(self.zahl('f_c_0_d'), 1)}}}")
        if sigma_m:
            k_h = rf"{fest(self.e.g('k_h').si, 3)} \cdot " if self._mit_k_h(a) else ""
            glieder.append(rf"{'' if x.nur_druck else r'\lambda \cdot '}"
                           rf"\frac{{{fest(sigma_m, 2)}}}{{{fest(k_m, 3)} \cdot {eta} \cdot "
                           rf"{k_h}{fest(self.zahl('f_m_d'), 1)}}}")
        links = " + ".join(glieder)
        referenz = gl.REFERENZEN[x.gleichung]
        if not x.nur_druck:
            self.p.gleichung(rf"{links} = 1 \quad\Rightarrow\quad \lambda = {fest(x.alpha, 3)}",
                             titel=T("{x.gleichung} um {a}: wie weit die Momente wachsen dürfen",
                                     x=x, a=a),
                             referenz=referenz)
            return
        wert = x.druck + x.biegung
        zeichen = r"\le" if wert <= 1.0 else ">"
        titel = (T("{x.gleichung} um {a}: die Druckkraft allein", x=x, a=a) if x.biegung == 0.0
                 else T("{x.gleichung} um {a}: schon die Druckkraft allein trägt nicht", x=x, a=a))
        self.p.gleichung(rf"{links} = {fest(wert, 3)} {zeichen} 1", titel=titel,
                         referenz=referenz)

    def knickwiderstand(self, a: str, si: float) -> Wert:
        """
        ``N_K,Rd = -k_c η f_c,0,d A`` um ``a``, mit dem Zeichen der Druckkraft
        -- ``si`` ist dasselbe, aus dem Erfuellungsgrad der Achse.
        """
        R = self.werte.kraft(f"N_K_Rd_{a}", rf"N_{{K,{a},Rd}}", si, T("Knickwiderstand"))
        self.p.formel(R, r"-@k \cdot @eta \cdot @f_c \cdot @A",
                      {"k": self.k_c[a], "eta": self.eta, "f_c": self.kennwert("f_c_0_d"),
                       "A": self.e["A"]},
                      titel=T("Knickwiderstand um {a}", a=a), referenz=gl.REFERENZ_29,
                      name="Knickwiderstand eines Holzstabs")
        return R
