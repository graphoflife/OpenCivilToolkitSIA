"""
opencivil/stuetzmauer/beton.py -- die Nachweise in Wand und Fussplatte einer Winkelstützmauer.

VERANTWORTUNG:
Mit den Schnitten von :mod:`.schnitte`, je Meter Mauer:

- Biegung und Querkraft ohne Bügel, je Kragarm: Wand, Fussplatte vorn,
  Fussplatte hinten. Gerechnet ist jeder Schnitt in jedem Fall,
  aufgeschrieben der massgebende;
- Druckzonenhöhe und sprödes Versagen am Anschnitt jedes Kragarms, mit der
  Lage, die dort sonst zieht;
- Mindestbewehrung gegen Risse, je Lage und längs.

Die Zeilen der Herleitung, die eine Mauer mit einem Fundament teilt,
schreiben dessen Module (:mod:`opencivil.fundament.gemeinsam`).

EINHEITEN:
SI-Basis, je Meter Mauer.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Tuple, Union

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import KN_PRO_M, Groesse, fest
from opencivil.core.latex import Mathe
from opencivil.core.nachweis import (
    NICHT_FUEHRBAR, OHNE_EINWIRKUNG, UNBESCHRAENKT, VERFEHLT, Fallausgang, Vergleich,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, beschriftung
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert
from opencivil.fundament.biegung import druckzone_schreiben
from opencivil.fundament.gemeinsam import (
    UEBERBEWEHRT, Betonnachweis, bewehrung_je_meter, biegewiderstand_schreiben, dehnung_schreiben,
)
from opencivil.fundament.herleitung import kraft, meter, moment
from opencivil.fundament.konstruktiv import (
    gegen_risskraft, risskraft_schreiben, rissmoment_schreiben,
)
from opencivil.fundament.querkraft import REFERENZ_SCHNITT_V
from opencivil.nachweis import duktilitaet
from opencivil.nachweis.querkraft_ohne_buegel import protokoll_ohne_buegel, tau_cd_wert
from opencivil.stuetzmauer import schnitte
from opencivil.stuetzmauer.bauteil import Stuetzmauer
from opencivil.stuetzmauer.kraefte import Befund
from opencivil.stuetzmauer.schnitte import (
    Betonbefund, Kragarm, Laengslage, Lage, Schnitt, streifen,
)

#: Wo ein Schnitt liegt, je Kragarm.
_LAGE_DES_SCHNITTS = {
    Kragarm.WAND: T("Schnitt durch die Wand, über der Oberseite der Fussplatte"),
    Kragarm.VORN: T("Schnitt durch die Fussplatte, vor der Vorderseite der Wand"),
    Kragarm.HINTEN: T("Schnitt durch die Fussplatte, hinter der Rückseite der Wand"),
}


@dataclass(frozen=True)
class Teil:
    """Ein Teil eines Nachweises: ein Kragarm oder eine Lage der Bewehrung."""

    name: str
    kennung: str
    was: Union[Kragarm, Lage, "Laengs"]


class Laengs(Wahl):
    """Die Längseisen, je Bauteil."""

    WAND = "wl", beschriftung(T("Wand längs"))
    PLATTE = "pl", beschriftung(T("Fussplatte längs"))


def _teile(*wahlen: Wahl) -> List[Teil]:
    return [Teil(w.beschriftung, w.value, w) for w in wahlen]


# ===========================================================================
# Die Stücke der Herleitung
# ===========================================================================


def a_s_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, lage: Lage) -> Wert:
    k = lage.value
    return bewehrung_je_meter(p, w, e, f"phi_{k}", f"s_{k}", f"a_s_{k}",
                              rf"a_{{s,{lage.index}}}")


def hoehe_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Betonbefund, arm: Kragarm,
                    s: Optional[Wert]) -> Wert:
    """Die Dicke am Schnitt ``s`` -- am Anschnitt, wo keiner steht."""
    form = b.mauer.form
    if arm is not Kragarm.WAND:
        return e["h_F"]
    if s is None or form.d_o == form.d_u:
        return e["d_u"]
    h = meter(w, "h_s", "h_s", arm.dicke(form, s.groesse.si))
    p.formel(h, r"@d_u - \left(@d_u - @d_o\right) \cdot \frac{@s}{@H - @h_F}",
             {"d_u": e["d_u"], "d_o": e["d_o"], "s": s, "H": e["H"], "h_F": e["h_F"]},
             titel=T("Dicke der Wand am Schnitt"), name="Dicke der Wand einer Stützmauer am Schnitt")
    return h


def d_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Betonbefund, lage: Lage,
                h: Wert) -> Wert:
    """Die statische Höhe der Lage bei der Dicke ``h``, mit ihrer Zeile."""
    k = lage.value
    d = w.laenge("d", "d", b.bewehrung.d(lage, h.groesse.si), stellen=0)
    werte = {"h": h, "c": e[lage.ueberdeckung], "phi": e[f"phi_{k}"]}
    if b.bewehrung.laengs is Laengslage.AUSSEN:
        p.formel(d, r"@h - @c - @phi_l - \frac{@phi}{2}", {**werte, "phi_l": e["phi_l"]},
                 titel=T("Statische Höhe, die Längseisen liegen aussen"), name="Statische Höhe")
    else:
        p.formel(d, r"@h - @c - \frac{@phi}{2}", werte, titel=T("Statische Höhe"),
                 name="Statische Höhe")
    return d


def schnitt_schreiben(p: Protokoll, w: Zwischenwerte, schnitt: Schnitt, *,
                      referenz: str = "") -> Wert:
    """Wo der Schnitt liegt und was dort je Einwirkung wirkt. Zurück kommt sein Abstand."""
    if schnitt.fall is not None:
        p.text(T("Massgebend: {fall}. Die Pressung dazu steht bei «Kräfte in Wand und "
                 "Fussplatte».", fall=schnitt.fall.name))
    s = meter(w, "s", "s", schnitt.s)
    p.wert(s, titel=_LAGE_DES_SCHNITTS[schnitt.arm], referenz=referenz)
    if schnitt.posten:
        p.tabelle([T("Einwirkung"), Mathe(r"V_k\ [\mathrm{kN/m}]"), Mathe(r"M_k\ [\mathrm{kNm/m}]"),
                   Mathe(r"\gamma")],
                  [[q.name, Mathe(fest(q.V, 1)), Mathe(fest(q.M, 1)), Mathe(fest(q.gamma, 2))]
                   for q in schnitt.posten],
                  titel=T("Was jenseits des Schnitts wirkt; positiv, wo es an der Lage «{lage}» "
                          "zieht", lage=schnitt.arm.lage.beschriftung))
    if schnitt.lage is not schnitt.arm.lage:
        p.text(T("Zusammen dreht das Moment sein Vorzeichen: es zieht an der Lage «{lage}».",
                 lage=schnitt.lage.beschriftung))
    return s


# ===========================================================================
# Die Nachweise
# ===========================================================================


class Mauernachweis(Betonnachweis):
    """Ein Nachweis im Beton der Mauer, je :class:`Teil`."""

    TEILE: Tuple[Wahl, ...] = tuple(Kragarm)

    def __init__(self, mauer: Stuetzmauer) -> None:
        super().__init__(mauer, _teile(*self.TEILE))

    def ein_teil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Befund, teil: Teil,
                 vorweg) -> Optional[Fallausgang]:
        """Der Teil -- ausser an einer Fussplatte, die dort nicht auskragt oder nicht gedrückt wird."""
        arm, k = teil.was, b.beton
        if isinstance(arm, Kragarm):
            if not schnitte.stellen(arm, k.mauer.form):
                p.text(T("Hier kragt nichts aus."))
                return None
            if arm is not Kragarm.WAND and self.MIT_PRESSUNG and k.ohne_pressung is not None:
                return Fallausgang(ausgang=VERFEHLT, begruendung=T(
                    "Die Resultierende verlässt die Sohle ({fall}): so steht die Mauer nicht. "
                    "Eine breitere Fussplatte hilft.", fall=k.ohne_pressung.name))
        return self.im_beton(e, p, w, k, teil, vorweg)

    MIT_PRESSUNG = False
    """Ob der Teil an der Fussplatte ihre Pressung braucht."""

    def im_beton(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Betonbefund, teil: Teil,
                 vorweg) -> Fallausgang:
        raise NotImplementedError


class Biegung(Mauernachweis):
    """Biegung je Kragarm: das Moment am massgebenden Schnitt gegen den Widerstand der Lage, die zieht."""

    THEMA = T("Biegung")
    ART = "M"
    FELD = "biegung"
    MIT_PRESSUNG = True

    def im_beton(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        arm = teil.was
        stelle = min(schnitte.biegung(b, arm, f_yd=e.g("f_yd").si, f_cd=e.g("f_cd").si),
                     key=lambda q: q.grad)
        p.text(T("Geschnitten am Anschnitt und an {n} Stellen bis zum freien Ende; hier die "
                 "massgebende.", n=schnitte.WEITERE))
        schnitt = stelle.schnitt
        s = schnitt_schreiben(p, w, schnitt)
        M_Ed = moment(w, "M_Ed", "M_{Ed}", schnitt.M, True)
        p.wert(M_Ed, titel=T("Moment am Schnitt, mit den Beiwerten"))
        if schnitt.M <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
        h = hoehe_schreiben(p, w, e, b, arm, s)
        d = d_schreiben(p, w, e, b, schnitt.lage, h)
        M_Rd = biegewiderstand_schreiben(p, w, e, streifen(schnitt.h), stelle.widerstand,
                                         a_s_schreiben(p, w, e, schnitt.lage), d, None)
        if M_Rd is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=UEBERBEWEHRT)
        v = Vergleich(M_Ed, M_Rd)
        v.bedingung(p, T("Moment gegen Biegewiderstand"))
        return Fallausgang(ausgang=v, begruendung=_wo(schnitt))


class Querkraft(Mauernachweis):
    """
    Querkraft ohne Bügel je Kragarm (SIA 262:2025, 4.3.3.2), je mit der
    Dehnung aus dem Moment am selben Schnitt (39).
    """

    THEMA = T("Querkraft")
    ART = "V"
    FELD = "querkraft"
    MIT_K_G = True
    MIT_PRESSUNG = True

    def im_beton(self, e, p, w, b, teil, k_g) -> Fallausgang:
        arm = teil.was
        stellen = schnitte.querkraft(b, arm, f_yd=e.g("f_yd").si, f_cd=e.g("f_cd").si,
                                     E_s=e.g("E_s").si, tau_cd=e.g("tau_cd").si,
                                     k_g=k_g.groesse.si)
        if not stellen:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T(
                "Der Schnitt d_v/2 vom Anschnitt liegt jenseits des Rands: keine Querkraft."))
        stelle = min(stellen, key=lambda q: q.grad)
        if arm is Kragarm.HINTEN:
            p.annahme(T("Die Fussplatte hinten hängt an der Wand, statt auf ihr zu lagern: "
                        "geschnitten wird darum schon am Anschnitt und nicht erst d_v/2 davor "
                        "(nach Vorgabe, nicht nachgeschlagen), dazu an {n} Stellen weiter aussen; "
                        "hier die massgebende.", n=schnitte.WEITERE))
        else:
            p.text(T("Geschnitten d_v/2 vom Anschnitt und an {n} Stellen weiter aussen; hier die "
                     "massgebende.", n=schnitte.WEITERE))
        schnitt, punkt = stelle.schnitt, stelle.punkt
        s = schnitt_schreiben(p, w, schnitt, referenz=REFERENZ_SCHNITT_V)
        V_Ed = kraft(w, "V_Ed", "V_{Ed}", schnitt.V, True)
        p.wert(V_Ed, titel=T("Querkraft am Schnitt, mit den Beiwerten"))
        if schnitt.V <= 0.0:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_EINWIRKUNG)
        d = d_schreiben(p, w, e, b, schnitt.lage, hoehe_schreiben(p, w, e, b, arm, s))
        if punkt.grund:
            p.hinweis(punkt.grund)
            return Fallausgang(ausgang=VERFEHLT, begruendung=punkt.grund)
        eps = dehnung_schreiben(p, w, e, punkt, M=schnitt.M, m_Rd=stelle.m_Rd, streifen=True)
        v_Rd = w.wert("v_Rd", "v_{Rd}", Groesse.aus_si(punkt.v_Rd, KN_PRO_M), 1)
        protokoll_ohne_buegel(p, w, v_Rd, k_d=punkt.k_d, eps_v=eps, d=d, d_v=d, k_g=k_g,
                              tau_cd=tau_cd_wert(w, e), je_meter=True)
        v = Vergleich(V_Ed, v_Rd)
        v.bedingung(p, T("Querkraft gegen Widerstand"))
        return Fallausgang(ausgang=v, begruendung=_wo(schnitt))


def _wo(schnitt: Schnitt) -> str:
    """Wo der massgebende Schnitt liegt und welche Lage dort zieht, als Begründung des Urteils."""
    if schnitt.s == 0.0:
        return T("Am Anschnitt, Zug: {lage}.", lage=schnitt.lage.beschriftung)
    return T("{s:.2f} m vom Anschnitt, Zug: {lage}.", s=schnitt.s,
             lage=schnitt.lage.beschriftung)


class Druckzonenhoehe(Mauernachweis):
    """Die Druckzonenhöhe am Anschnitt je Kragarm: x/d ≤ 0.35·435/f_yd (SIA 262:2025, 4.1.4.2.5)."""

    THEMA = T("Druckzonenhöhe")
    ART = "x/d"
    FELD = "druckzone"

    def im_beton(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        hindernis = duktilitaet.hindernis([self.bauteil.stahl], e.g("f_ck").si)
        if hindernis:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=hindernis)
        h = hoehe_schreiben(p, w, e, b, teil.was, None)
        d = d_schreiben(p, w, e, b, teil.was.lage, h)
        wid = _am_anschnitt(e, b, teil.was, h)
        if wid is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=UEBERBEWEHRT)
        return druckzone_schreiben(p, w, e, wid.x, d)


def _am_anschnitt(e: Eingaben, b: Betonbefund, arm: Kragarm, h: Wert):
    """Der Biegewiderstand der Lage, die am Anschnitt sonst zieht."""
    return schnitte.widerstand_der_lage(b.bewehrung, arm.lage, h.groesse.si, f_yd=e.g("f_yd").si,
                                        f_cd=e.g("f_cd").si)


class SproedesVersagen(Mauernachweis):
    """
    Sprödes Versagen (SIA 262:2025, 4.3.1.2) je Kragarm: der Biegewiderstand
    am Anschnitt mindestens das Rissmoment dort.
    """

    THEMA = T("Sprödes Versagen")
    ART = "SV"
    FELD = "sproede"

    def im_beton(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        arm = teil.was
        h = hoehe_schreiben(p, w, e, b, arm, None)
        form = streifen(h.groesse.si)
        M_r = rissmoment_schreiben(p, w, e, form, h, None)
        d = d_schreiben(p, w, e, b, arm.lage, h)
        M_Rd = biegewiderstand_schreiben(p, w, e, form, _am_anschnitt(e, b, arm, h),
                                         a_s_schreiben(p, w, e, arm.lage), d, None)
        if M_Rd is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=UEBERBEWEHRT)
        v = Vergleich(M_r, M_Rd)
        v.bedingung(p, T("Biegewiderstand mindestens das Rissmoment"))
        return Fallausgang(ausgang=v, begruendung=T("Am Anschnitt."))


class Mindestbewehrung(Mauernachweis):
    """
    Mindestbewehrung gegen Risse je Lage und längs (SIA 262:2025, 4.4.2.3):
    was die gezogene Hälfte beim Reissen abgibt, gegen die Bewehrung einer
    Seite unter der zulässigen Spannung (Tabelle 17) -- die Wand mit ihrer
    Dicke unten, wo die Fussplatte sie am meisten hält.
    """

    THEMA = T("Mindestbewehrung gegen Risse")
    ART = "MB"
    FELD = "mindestbewehrung"
    TEILE = (*Lage, *Laengs)

    def im_beton(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        lage = teil.was
        N_r = risskraft_schreiben(p, w, e, e["d_u"] if _in_der_wand(lage) else e["h_F"])
        if isinstance(lage, Laengs):
            a_s = bewehrung_je_meter(p, w, e, "phi_l", "s_l", "a_s_l", r"a_{s,l}")
            durchmesser = e["phi_l"]
        else:
            a_s, durchmesser = a_s_schreiben(p, w, e, lage), e[f"phi_{lage.value}"]
        return gegen_risskraft(p, w, e, N_r, a_s, durchmesser, self.bauteil.rissanforderung)


def _in_der_wand(lage: Union[Lage, Laengs]) -> bool:
    return lage is Laengs.WAND or (isinstance(lage, Lage) and lage.wand)


#: Die Nachweise der Mauer im Beton, in der Folge ihrer Herleitung.
KLASSEN = (Biegung, Querkraft, Druckzonenhoehe, SproedesVersagen, Mindestbewehrung)


def nachweise(mauer: Stuetzmauer) -> List[Mauernachweis]:
    return [klasse(mauer) for klasse in KLASSEN]
