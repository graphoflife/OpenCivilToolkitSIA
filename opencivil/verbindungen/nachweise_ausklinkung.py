"""
opencivil/verbindungen/nachweise_ausklinkung.py -- die Nachweise eines ausgeklinkten Trägerendes aus Beton.

VERANTWORTUNG:
In der Nase gilt dasselbe Stabwerk wie in einer Konsole
(:mod:`.nachweise_stabwerk`), nur auf dem Kopf. Dazu kommt, was die
Auflagerkraft in den Träger bringt (SIA 262:2025):

- die Bügel gleich hinter der Ausklinkung hängen sie auf: sie tragen die ganze
  Kraft nach oben (4.3.3.4.5);
- die Stäbe unten im Träger halten die Strebe, die am Fuss dieser Bügel ansetzt;
- sie sind dort verankert, (108) und 5.2.5.8.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Die Strebe im Träger steht unter 45°, die Stäbe unten halten also so viel, wie die
Bügel aufhängen. Verankert sind sie zwischen der Stirne und dem hinteren Rand der
Aufhängung, das Zugband der Nase erst dahinter.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from opencivil.core.nachweis import Fallausgang, Vergleich
from opencivil.core.sprache import T
from opencivil.nachweis import verankerung
from opencivil.verbindungen.fuge import Stabende
from opencivil.verbindungen.nachweise import NICHTS, OHNE, Verbindungsnachweis
from opencivil.verbindungen.nachweise_stabwerk import Lagerdruck, Strebe, Zugbandlaenge, Zugbandzug
from opencivil.verbindungen.stabwerk import Ausklinkung, Stabkraefte

REFERENZ_AUFHAENGUNG = "SIA 262:2025, 4.3.3.4.5"


class Nasenlaenge(Zugbandlaenge):
    """Ob die Stäbe der Nase vorn und hinter der Aufhängung lang genug sind."""

    ORTE = (T("in der Nase"), T("im Träger"))

    def innen(self, e, p, w, s):
        l = w.laenge("l_T", "l_T", s.l_innen, stellen=0)
        p.formel(l, r"@l - 2 \cdot @e", {"l": e["l_S"], "e": w.laenge("e_h", "e_h", s.e_h)},
                 titel=T("Was hinter der Aufhängung bleibt"), referenz="nach Vorgabe",
                 name="Länge des Zugbands hinter einer Aufhängung")
        return l


class _AmTraeger(Verbindungsnachweis):
    """Ein Nachweis im Träger, der nur die Auflagerkraft braucht."""

    def fall(self, e, p, w, b, wirkung: Stabkraefte) -> Fallausgang:
        if wirkung.F <= NICHTS:
            return OHNE
        return Fallausgang(ausgang=self.vergleich(e, p, w, b.bausteine, wirkung.F))

    def vergleich(self, e, p, w, s: Ausklinkung, F: float) -> Vergleich:
        raise NotImplementedError


class Aufhaengungszug(_AmTraeger):
    """Die Auflagerkraft gegen das, was die Bügel tragen."""

    THEMA = T("Aufhängebewehrung")
    ART = "Fh"
    FELD = "aufhaengung"

    def vergleich(self, e, p, w, s, F) -> Vergleich:
        A = w.flaeche("A_sh", "A_{s,h}", s.aufhaengung.A_s)
        p.formel(A, r"2 \cdot @n \cdot \frac{\pi \cdot \left(@D\right)^{2}}{4}", {"n": e["n_h"], "D": e["D_h"]},
                 titel=T("Querschnitt der Bügel, je zwei Schenkel"), name="Stahlquerschnitt einer Aufhängung")
        f_yd = e["f_yd_betonstahl"]
        R = w.kraft("F_hRd", "F_{h,Rd}", s.aufhaengung.A_s * f_yd.groesse.si)
        p.formel(R, r"@A \cdot @f", {"A": A, "f": f_yd}, titel=T("Was die Bügel aufhängen"),
                 referenz=REFERENZ_AUFHAENGUNG, name="Widerstand einer Aufhängung")
        v = Vergleich(w.kraft("F_Ed", "F_{Ed}", F), R)
        v.bedingung(p, T("Auflagerkraft gegen Widerstand der Bügel"))
        return v


class _StaebeUnten(_AmTraeger):

    def zug_schreiben(self, p, w, F: float):
        T_u = w.kraft("T_uEd", "T_{u,Ed}", F)
        p.formel(T_u, r"@F \cdot \cot 45^{\circ}", {"F": w.kraft("F_Ed", "F_{Ed}", F)},
                 titel=T("Zug in den Stäben unten, die Strebe im Träger unter 45°"), referenz="nach Vorgabe",
                 name="Zug unten an einem ausgeklinkten Auflager")
        return T_u

    def flaeche_schreiben(self, e, p, w, s: Ausklinkung):
        A = w.flaeche("A_su", "A_{s,u}", s.unten.A_s)
        p.formel(A, r"@n \cdot \frac{\pi \cdot \left(@D\right)^{2}}{4}", {"n": e["n_u"], "D": e["D_u"]},
                 titel=T("Querschnitt der Stäbe unten"), name="Stahlquerschnitt eines Zugbands")
        return A


class Laengszug(_StaebeUnten):
    """Der Zug unten im Träger gegen das, was seine Stäbe halten."""

    THEMA = T("Stäbe unten im Träger")
    ART = "Tu"
    FELD = "stab_unten"

    def vergleich(self, e, p, w, s, F) -> Vergleich:
        T_u, A = self.zug_schreiben(p, w, F), self.flaeche_schreiben(e, p, w, s)
        f_yd = e["f_yd_betonstahl"]
        R = w.kraft("T_uRd", "T_{u,Rd}", s.unten.A_s * f_yd.groesse.si)
        p.formel(R, r"@A \cdot @f", {"A": A, "f": f_yd}, titel=T("Was die Stäbe halten"),
                 name="Zugwiderstand eines Zugbands")
        v = Vergleich(T_u, R)
        v.bedingung(p, T("Zug gegen Widerstand der Stäbe"))
        return v


class Laengslaenge(_StaebeUnten):
    """Ob die Stäbe unten am Ende des Trägers lang genug verankert sind."""

    THEMA = T("Verankerung der Stäbe unten")
    ART = "lu"
    FELD = "stab_unten_laenge"

    def vergleich(self, e, p, w, s, F) -> Vergleich:
        T_u, A = self.zug_schreiben(p, w, F), self.flaeche_schreiben(e, p, w, s)
        sigma = w.spannung("sigma_su", r"\sigma_{su}", F / s.unten.A_s)
        p.formel(sigma, r"\frac{@T}{@A}", {"T": T_u, "A": A}, titel=T("Stahlspannung in den Stäben unten"),
                 name="Stahlspannung in einem Zugband")
        c, D = e["c"], e["D_u"]
        c_s = w.laenge("c_s", "c_s", s.unten.licht(s.b))
        p.formel(c_s, r"\frac{@b - 2 \cdot @c - @n \cdot @D}{@n - 1}", {"b": e["b"], "c": c, "n": e["n_u"], "D": D},
                 titel=T("Lichter Abstand der Stäbe"), name="Lichter Abstand der Stäbe eines Zugbands")
        noetig = verankerung.schreiben(p, w, durchmesser=D, sigma_sd=sigma, f_ck=e["f_ck_beton"], c_s=c_s,
                                       c_x=c, c_y=c)
        if s.unten.ende is Stabende.HAKEN:
            noetig = verankerung.haken_schreiben(p, w, noetig, D)
        l = w.laenge("l_u", "l_u", s.l_unten, stellen=0)
        p.formel(l, r"2 \cdot @e - @c", {"e": w.laenge("e_h", "e_h", s.e_h), "c": c},
                 titel=T("Von der Stirne bis hinter die Aufhängung"), referenz="nach Vorgabe",
                 name="Länge der Stäbe unten an einem ausgeklinkten Auflager")
        v = Vergleich(noetig, l)
        v.bedingung(p, T("Nötige Länge gegen Länge der Stäbe"))
        return v


#: Was nur das ausgeklinkte Auflager nachweist.
EIGENE = (Aufhaengungszug, Laengszug, Laengslaenge)

#: Seine Nachweise, in der Folge ihrer Herleitung.
NACHWEISE = (Lagerdruck, Strebe, Zugbandzug, Nasenlaenge, *EIGENE)
