"""
opencivil/stuetzmauer/unbewehrt.py -- die Nachweise im Beton einer Schwergewichtsmauer.

VERANTWORTUNG:
Mit den Fugen von :mod:`.fugen`, je Meter Mauer: der exzentrische Druck, das
Klaffen im Gebrauch und das Abscheren. Gerechnet ist jede Fuge in jedem
Fall, aufgeschrieben die massgebende.

EINHEITEN:
SI-Basis, je Meter Mauer.
"""

from __future__ import annotations

from typing import List, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import N_PRO_MM2, Groesse
from opencivil.core.nachweis import VERFEHLT, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.wert import Wert
from opencivil.geotechnik.ausmitte import betrag_wert
from opencivil.nachweis.bauteilnachweis import Einzelnachweis
from opencivil.nachweis.groessen import kraft, meter, moment
from opencivil.stuetzmauer import fugen
from opencivil.stuetzmauer.bauteil import Stuetzmauer
from opencivil.stuetzmauer.fugen import REFERENZ_FUGE, Stelle
from opencivil.stuetzmauer.herleitung import postentabelle
from opencivil.stuetzmauer.kraefte import Befund

REFERENZ_UNBEWEHRT = "SIA 262:2025, 5.5.1.2"
REFERENZ_KAPITEL = "SIA 262:2025, 5.5.1"
REFERENZ_GLEICHGEWICHT = "SIA 262:2025, 5.5.1.3"

#: Wo nichts die Fuge zusammendrückt.
OHNE_DRUCK = T("Ohne Druck in der Fuge hebt die Mauer dort ab.")


class Fugennachweis(Einzelnachweis):
    """Ein Nachweis in der massgebenden Fuge."""

    def ergebnis(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Befund) -> Fallausgang:
        stelle = self.stelle(e, b)
        p.text(T("Geschnitten in {n} waagrechten Fugen gleichen Abstands, die unterste an der "
                 "Sohle; hier die massgebende.", n=fugen.STELLEN))
        if stelle.fall is not None:
            p.text(T("Massgebend: {fall}.", fall=stelle.fall.name))
        erg = self.in_der_fuge(e, p, w, stelle)
        erg.begruendung = erg.begruendung or T("{z:.2f} m unter der Oberkante der Mauer.",
                                               z=stelle.fuge.z)
        return erg

    def stelle(self, e: Eingaben, b: Befund) -> Stelle:
        raise NotImplementedError

    def in_der_fuge(self, e: Eingaben, p: Protokoll, w: Zwischenwerte,
                    stelle: Stelle) -> Fallausgang:
        raise NotImplementedError


def _dicke_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, stelle: Stelle) -> Wert:
    """Wo die Fuge liegt, was über ihr wirkt und wie dick die Mauer dort ist."""
    z = meter(w, "z", "z", stelle.fuge.z)
    p.wert(z, titel=T("Tiefe der Fuge unter der Oberkante der Mauer"))
    p.tabelle(*postentabelle(stelle.sohle),
              titel=T("Was über der Fuge wirkt, charakteristisch, und die Beiwerte"))
    d = meter(w, "d", "d", stelle.fuge.d)
    p.formel(d, r"@d_o + \left(@a_V + @a_H\right) \cdot \frac{@z}{@H}",
             {**{n: e[n] for n in ("d_o", "a_V", "a_H", "H")}, "z": z},
             titel=T("Dicke der Mauer in der Fuge"),
             name="Dicke einer Schwergewichtsmauer in der Fuge")
    return d


def _ausmitte_schreiben(p: Protokoll, w: Zwischenwerte, stelle: Stelle,
                        bemessen: bool) -> Tuple[Wert, Wert]:
    """N und |e| in der Fuge -- erst, wo sie gedrückt ist."""
    index = "Ed" if bemessen else "ser"
    N = kraft(w, "N", rf"N_{{{index}}}", 1e3 * stelle.sohle.N, True)
    p.wert(N, titel=T("Normalkraft in der Fuge"))
    M = moment(w, "M", rf"M_{{{index}}}", 1e3 * stelle.sohle.M, True)
    p.wert(M, titel=T("Moment um die Mitte der Fuge, positiv nach vorn"))
    e = meter(w, "e", "e", stelle.sohle.e)
    p.formel(e, r"\frac{@M}{@N}", {"M": M, "N": N}, titel=T("Ausmitte in der Fuge"),
             name="Ausmitte in der Fuge einer Schwergewichtsmauer")
    return N, betrag_wert(w, e, "e_betrag")


def _spannung(w: Zwischenwerte, name: str, symbol: str, si: float, stellen: int = 2) -> Wert:
    return w.wert(name, symbol, Groesse.aus_si(si, N_PRO_MM2), stellen)


class Druck(Fugennachweis):
    """Exzentrischer Druck auf unbewehrten Beton: die Ausmitte, bei der der Block noch trägt."""

    THEMA = T("Exzentrischer Druck in der Mauer")
    ART = "M-N"
    FELD = "druck"
    REFERENZ = REFERENZ_GLEICHGEWICHT

    def stelle(self, e, b) -> Stelle:
        return fugen.druck(b.fugen, e.g("f_cd").si)

    def in_der_fuge(self, e, p, w, stelle) -> Fallausgang:
        d = _dicke_schreiben(p, w, e, stelle)
        if stelle.sohle.e is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=OHNE_DRUCK)
        N, betrag = _ausmitte_schreiben(p, w, stelle, True)
        f = _spannung(w, "f_cd_red", "f_{cd,red}", fugen.ABMINDERUNG * e.g("f_cd").si, 1)
        p.formel(f, rf"{fugen.ABMINDERUNG} \cdot @f_cd", {"f_cd": e["f_cd"]},
                 titel=T("Druckfestigkeit des unbewehrten Betons"), referenz=REFERENZ_UNBEWEHRT,
                 name="Druckfestigkeit des unbewehrten Betons")
        p.text(T("Der Beton zieht nicht: die Druckzone liegt mitten um die Resultierende und ist "
                 "d − 2·|e| breit. Mit ihrer vollen Festigkeit folgt daraus die grösste Ausmitte."))
        e_Rd = meter(w, "e_Rd", "e_{Rd}", stelle.fuge.d / 2.0 * (
            1.0 - N.groesse.si / (stelle.fuge.d * f.groesse.si)))
        p.formel(e_Rd, r"\frac{@d}{2} \cdot \left(1 - \frac{@N}{@d \cdot @f}\right)",
                 {"d": d, "N": N, "f": f}, titel=T("Grösste Ausmitte, die der Beton trägt"),
                 referenz=REFERENZ_GLEICHGEWICHT,
                 name="Grösste Ausmitte in unbewehrtem Beton")
        if e_Rd.groesse.si <= 0.0:
            return Fallausgang(ausgang=VERFEHLT, begruendung=T(
                "Schon mittig trägt der Beton die Normalkraft nicht."))
        v = Vergleich(betrag, e_Rd)
        v.bedingung(p, T("Die Ausmitte höchstens so gross, wie der Beton trägt"))
        return Fallausgang(ausgang=v)


class Klaffen(Fugennachweis):
    """Im Gebrauch klafft die Fuge höchstens bis zur Mitte, |e| ≤ d/3 -- nach Vorgabe."""

    THEMA = T("Klaffende Fuge in der Mauer")
    ART = "KL"
    FELD = "klaffen"

    def stelle(self, e, b) -> Stelle:
        return fugen.klaffen(b.fugen)

    def in_der_fuge(self, e, p, w, stelle) -> Fallausgang:
        d = _dicke_schreiben(p, w, e, stelle)
        if stelle.sohle.e is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=OHNE_DRUCK)
        _, betrag = _ausmitte_schreiben(p, w, stelle, False)
        p.annahme(T("Im Gebrauch darf eine Fuge in der Mauer höchstens bis zur Mitte klaffen – "
                    "nach Vorgabe, nicht nachgeschlagen: beim unbewehrten Beton ({stelle}) steht "
                    "keine Grenze.", stelle=normstelle(REFERENZ_KAPITEL)))
        grenze = meter(w, "e_max", "e_{max}", stelle.widerstand)
        p.formel(grenze, r"\frac{@d}{3}", {"d": d}, titel=T("Grenze der Ausmitte im Gebrauch"),
                 name="Grenze der Ausmitte in der Fuge im Gebrauch")
        v = Vergleich(betrag, grenze)
        v.bedingung(p, T("Die Fuge klafft höchstens bis zur Mitte"))
        return Fallausgang(ausgang=v)


class Abscheren(Fugennachweis):
    """Abscheren in einer Betonierfuge (SIA 262:2025, 4.3.4.3.2), auf ihrer gedrückten Breite."""

    THEMA = T("Abscheren in der Mauer")
    ART = "V"
    FELD = "abscheren"
    REFERENZ = REFERENZ_FUGE

    def stelle(self, e, b) -> Stelle:
        return fugen.abscheren(b.fugen, self.bauteil.fuge, tau_cd=e.g("tau_cd").si,
                               f_cd=e.g("f_cd").si)

    def in_der_fuge(self, e, p, w, stelle) -> Fallausgang:
        d = _dicke_schreiben(p, w, e, stelle)
        if stelle.sohle.e is None:
            return Fallausgang(ausgang=VERFEHLT, begruendung=OHNE_DRUCK)
        V = kraft(w, "V_Ed", "V_{Ed}", 1e3 * abs(stelle.sohle.H), True)
        p.wert(V, titel=T("Schub in der Fuge"))
        N, betrag = _ausmitte_schreiben(p, w, stelle, True)
        breite = meter(w, "d_c", "d_c", d.groesse.si - 2.0 * betrag.groesse.si)
        p.formel(breite, r"@d - 2 \cdot @e", {"d": d, "e": betrag},
                 titel=T("Gedrückte Breite der Fuge"), name="Gedrückte Breite der Fuge",
                 referenz=REFERENZ_GLEICHGEWICHT)
        if breite.groesse.si <= 0.0:
            return Fallausgang(ausgang=VERFEHLT, begruendung=T(
                "Die Resultierende verlässt die Fuge: nichts drückt sie zusammen."))
        sigma = _spannung(w, "sigma_d", r"\sigma_d", N.groesse.si / breite.groesse.si)
        p.formel(sigma, r"\frac{@N}{@d_c}", {"N": N, "d_c": breite},
                 titel=T("Druck in der Fuge, hier positiv"), name="Druck in der Fuge")
        k_tau, k_sigma = self.bauteil.fuge.beiwerte
        k_ct = w.zahl("k_ct", r"k_{c\tau}", k_tau, stellen=3)
        k_cs = w.zahl("k_cs", r"k_{c\sigma}", k_sigma, stellen=1)
        p.wert(k_ct, titel=T("Beiwert der Haftung, Betonierfuge {flaeche}",
                             flaeche=self.bauteil.fuge.beschriftung), referenz=REFERENZ_FUGE)
        p.wert(k_cs, titel=T("Beiwert der Reibung, Betonierfuge {flaeche}",
                             flaeche=self.bauteil.fuge.beschriftung), referenz=REFERENZ_FUGE)
        tau = _spannung(w, "tau_red", r"\tau_{cd,red}", fugen.schubfestigkeit(
            self.bauteil.fuge, sigma.groesse.si, tau_cd=e.g("tau_cd").si, f_cd=e.g("f_cd").si))
        p.formel(tau, r"\min\left(@k_ct \cdot @tau_cd + @k_cs \cdot @sigma;\; "
                      rf"{fugen.SCHUBGRENZE:.2f} \cdot {fugen.K_C} \cdot @f_cd\right)",
                 {"k_ct": k_ct, "tau_cd": e["tau_cd"], "k_cs": k_cs, "sigma": sigma,
                  "f_cd": e["f_cd"]}, titel=T("Schubfestigkeit der Fuge"), referenz=REFERENZ_FUGE,
                 name="Schubfestigkeit einer Betonierfuge")
        V_Rd = kraft(w, "V_Rd", "V_{Rd}", stelle.widerstand, True)
        p.formel(V_Rd, r"@tau \cdot @d_c", {"tau": tau, "d_c": breite},
                 titel=T("Widerstand gegen Abscheren"), name="Widerstand der Fuge gegen Abscheren")
        v = Vergleich(V, V_Rd)
        v.bedingung(p, T("Schub gegen Widerstand der Fuge"))
        return Fallausgang(ausgang=v)


#: Die Nachweise in der Schwergewichtsmauer, in der Folge ihrer Herleitung.
KLASSEN = (Druck, Klaffen, Abscheren)


def nachweise(mauer: Stuetzmauer) -> List[Fugennachweis]:
    return [klasse(mauer) for klasse in KLASSEN]
