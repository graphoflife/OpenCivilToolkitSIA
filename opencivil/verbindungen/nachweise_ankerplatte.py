"""
opencivil/verbindungen/nachweise_ankerplatte.py -- die Nachweise an einer Ankerplatte im Beton.

VERANTWORTUNG:
Neben dem Blech und seiner Kehlnaht, die wie an jedem Blech geführt werden, sechs
Fragen, je mit einem Erfüllungsgrad je Kombination:

- ob der gedrückte Streifen Platz hat -- dabei steht, wie viel die Bolzen ziehen;
- ob die Platte diesen Zug bis zum Blech trägt;
- ob der Schaft der Bolzen Zug und Schub zusammen trägt;
- ob der Beton den Zug hält: am Kopf und im Kegel;
- ob er den Schub hält: vor den Bolzen, hinter ihnen und an den Kanten;
- ob er beides zusammen hält.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Die Verteilung (:mod:`.ankerplatte`). Die Platte ist neben dem Blech ein Kragarm,
plastisch gerechnet; der Zug eines Bolzens breitet sich unter 45° aus. Sie trägt ihn
allein, ihr Rand stützt sich nicht ab: Hebelkräfte braucht es dann keine.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import List, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import kleinstes
from opencivil.core.nachweis import NICHT_FUEHRBAR, UNBESCHRAENKT, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, StillesProtokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle, satzanfang
from opencivil.core.wert import Wert
from opencivil.verbindungen.ankerplatte import Ankerplatte, Plattenkraefte
from opencivil.verbindungen.mittel import kopfbolzen
from opencivil.verbindungen.nachweise import (
    NICHTS, OHNE, Ausnuetzung, Blechspannung, Kehlnaht, Verbindungsnachweis, massgebend,
)
from opencivil.verbindungen.nachweise_fuss import REFERENZ_BIEGUNG

#: Mit welcher Hochzahl Zug und Schub im Beton zusammen zählen.
HOCHZAHL = 1.5

#: Bis zu welchem Teil von h_ef ein Rand so nahe ist, dass der Kopf den Beton zur Seite sprengt.
SEITLICH_BIS = 0.5


def moment_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, k: Plattenkraefte) -> Wert:
    """Was V mit seinem Abstand von der Platte dreht."""
    M = w.moment("M_Ed", "M_{Ed}", k.M, stellen=2)
    p.formel(M, r"@V \cdot @e", {"V": w.kraft("V_Ed", "V_{Ed}", k.V), "e": e["e"]},
             titel=T("V greift neben der Platte an und dreht an ihr"), name="Moment an einer Ankerplatte")
    return M


def druck_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Ankerplatte, k: Plattenkraefte) -> Wert:
    """Der Druck auf der einen Seite, im Gleichgewicht mit dem Zug auf der anderen."""
    M, N = moment_schreiben(p, w, e, k), w.kraft("N_Ed", "N_{Ed}", k.N)
    b_c, f = w.laenge("b_c", "b_c", b.b_c), e["f_cd_beton"]
    D = w.laenge("D", "D", b.bolzen.p / 2.0 + b.r_c)
    p.formel(D, r"\frac{@p}{2} + @r", {"p": e["p"], "r": w.laenge("r_c", "r_c", b.r_c)},
             titel=T("Von den gezogenen Bolzen bis zum äusseren Ende des Drucks"), referenz="nach Vorgabe",
             name="Grösster Hebelarm an einer Ankerplatte")
    y = w.laenge("y", "y", k.y)
    p.formel(y, r"@D - \sqrt{\left(@D\right)^{2} - \frac{2 \cdot \left(@M - @N \cdot @p / 2\right)}{@b \cdot @f}}",
             {"D": D, "M": M, "N": N, "p": e["p"], "b": b_c, "f": f}, titel=T("Wie hoch der gedrückte Streifen ist"),
             referenz="nach Vorgabe", name="Höhe des gedrückten Streifens an einer Ankerplatte")
    C = w.kraft("C_Ed", "C_{Ed}", k.C)
    p.formel(C, r"@b \cdot @y \cdot @f", {"b": b_c, "y": y, "f": f}, titel=T("Der Druck in ihm"),
             referenz="nach Vorgabe", name="Druck unter einer Ankerplatte")
    return C


def zug_ohne_druck_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, k: Plattenkraefte) -> None:
    """Der Zug der stärker gezogenen Reihe, wo beide ziehen."""
    M = moment_schreiben(p, w, e, k)
    p.formel(w.kraft("T_Ed", "T_{Ed}", k.T), r"\frac{@N}{2} + \frac{@M}{@p}",
             {"N": w.kraft("N_Ed", "N_{Ed}", k.N), "M": M, "p": e["p"]},
             titel=T("Zug der stärker gezogenen Reihe: unter der Platte drückt nichts"), referenz="nach Vorgabe",
             name="Zug der Kopfbolzen, wenn beide Reihen ziehen")


def je_bolzen_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Ankerplatte, k: Plattenkraefte) -> Wert:
    """Der Zug eines Bolzens; woher der seiner Reihe kommt, steht beim Druck unter der Platte."""
    T_Ed = w.kraft("T_Ed", "T_{Ed}", k.T)
    p.wert(T_Ed, titel=T("Zug der einen Reihe, wie unter «{nachweis}»", nachweis=Ankerplattendruck.THEMA))
    F = w.kraft("N_1", "N_{Ed,1}", k.T / b.bolzen.n)
    p.formel(F, r"\frac{@T}{@n}", {"T": T_Ed, "n": e["n"]}, titel=T("Zug je Bolzen"),
             name="Zug je Kopfbolzen einer Reihe")
    return F


def schub_schreiben(p: Protokoll, w: Zwischenwerte, e: Eingaben, b: Ankerplatte, k: Plattenkraefte) -> Wert:
    F = w.kraft("V_1", "V_{Ed,1}", k.V / b.bolzen.anzahl)
    p.formel(F, r"\frac{@V}{2 \cdot @n}", {"V": w.kraft("V_Ed", "V_{Ed}", k.V), "n": e["n"]},
             titel=T("Schub je Bolzen, auf alle verteilt"), referenz="nach Vorgabe", name="Schub je Kopfbolzen")
    return F


class _AnDerPlatte(Verbindungsnachweis):
    """Ein Nachweis, der das Gleichgewicht braucht: geht es nicht auf, bleibt er offen."""

    ZIEHT = True
    """Ob ohne Zug in den Bolzen nichts zu prüfen ist."""

    def fall(self, e, p, w, b, wirkung: Plattenkraefte) -> Fallausgang:
        if max(abs(wirkung.N), wirkung.V) <= NICHTS:
            return OHNE
        if not wirkung.geht_auf:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Der Druck hat unter der Platte keinen Platz: sie muss höher oder dicker sein."))
        if self.ZIEHT and wirkung.T <= NICHTS:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T("Die Platte drückt: die Bolzen ziehen nicht."))
        return self.an_der_platte(e, p, w, b, b.bausteine, wirkung)

    def an_der_platte(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, befund: object, b: Ankerplatte,
                      k: Plattenkraefte) -> Fallausgang:
        raise NotImplementedError


class Ankerplattendruck(_AnDerPlatte):
    """Der Druck unter der Platte gegen das, was auf seiner Seite Platz hat."""

    THEMA = T("Druck unter der Ankerplatte")
    ART = "C"
    FELD = "ankerplatte_druck"
    ZIEHT = False

    def an_der_platte(self, e, p, w, befund, b, k) -> Fallausgang:
        if k.C <= NICHTS:
            zug_ohne_druck_schreiben(p, w, e, k)
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T("Unter der Platte drückt nichts."))
        if k.T > NICHTS:
            C = druck_schreiben(p, w, e, b, k)
            p.formel(w.kraft("T_Ed", "T_{Ed}", k.T), r"@C + @N", {"C": C, "N": w.kraft("N_Ed", "N_{Ed}", k.N)},
                     titel=T("Zug der einen Reihe"), referenz="nach Vorgabe", name="Zug der Kopfbolzen neben Druck")
            y = w.laenge("y_max", "y_{max}", k.y_max)
            p.formel(y, r"@r", {"r": w.laenge("r_c", "r_c", b.r_c)},
                     titel=T("So hoch darf er höchstens sein: bis zur Mitte der Platte"), referenz="nach Vorgabe",
                     name="Platz für den Druck unter einer Ankerplatte")
        else:
            M, C = moment_schreiben(p, w, e, k), w.kraft("C_Ed", "C_{Ed}", k.C)
            p.wert(C, titel=T("Die Platte drückt mit der ganzen Normalkraft"))
            y = w.laenge("y_max", "y_{max}", k.y_max)
            p.formel(y, r"2 \cdot \left(@r - \frac{@M}{@N}\right)",
                     {"r": w.laenge("r_c", "r_c", b.r_c), "M": M, "N": C},
                     titel=T("So hoch darf der gedrückte Streifen sein, um die Last herum"), referenz="nach Vorgabe",
                     name="Platz für den Druck unter einer Ankerplatte ohne Zug")
        C_Rd = w.kraft("C_Rd", "C_{Rd}", b.b_c * max(k.y_max, 0.0) * b.f_cd)
        p.formel(C_Rd, r"@b \cdot @y \cdot @f",
                 {"b": w.laenge("b_c", "b_c", b.b_c), "y": y, "f": e["f_cd_beton"]},
                 titel=T("Was der Beton dort trägt"), referenz="nach Vorgabe",
                 name="Druckwiderstand unter einer Ankerplatte")
        v = Vergleich(C, C_Rd)
        v.bedingung(p, T("Druck gegen Widerstand"))
        return Fallausgang(ausgang=v, begruendung=T("Am Ende des Blechs, auf der gedrückten Seite."))


class Ankerplattenbiegung(_AnDerPlatte):
    """Die Platte als Kragarm zwischen dem Blech und den Bolzen."""

    THEMA = T("Biegung der Ankerplatte")
    ART = "Mp"
    FELD = "ankerplatte_biegung"

    def an_der_platte(self, e, p, w, befund, b, k) -> Fallausgang:
        F = je_bolzen_schreiben(p, w, e, b, k)
        M = w.moment("M_p", "M_{p,Ed}", k.T / b.bolzen.n * b.hebel, stellen=2)
        p.formel(M, r"@F \cdot @m", {"F": F, "m": w.laenge("m", r"\Sigma m", b.hebel)},
                 titel=T("Moment in der Platte am Blech, aus den Bolzen einer Seite"), referenz="nach Vorgabe",
                 name="Moment in einer Ankerplatte am Blech")
        t, f_yd = e["t_P"], e["f_yd_blech"]
        M_Rd = w.moment("M_p_Rd", "M_{p,Rd}", b.b_t * t.groesse.si ** 2 / 4.0 * f_yd.groesse.si, stellen=2)
        p.formel(M_Rd, r"\frac{@b \cdot @t^{2}}{4} \cdot @f",
                 {"b": w.laenge("b_t", "b_t", b.b_t), "t": t, "f": f_yd},
                 titel=T("Moment, das die Platte plastisch trägt"), referenz=REFERENZ_BIEGUNG,
                 name="Plastischer Biegewiderstand eines Blechs")
        v = Vergleich(M, M_Rd)
        v.bedingung(p, T("Moment gegen Biegewiderstand"))
        return Fallausgang(ausgang=v, begruendung=T("Am Blech, auf der Seite, auf der die Bolzen mehr ziehen."))


class Bolzenstahl(_AnDerPlatte):
    """Der Schaft des am stärksten gezogenen Bolzens, mit seinem Schub."""

    THEMA = T("Stahl der Kopfbolzen")
    ART = "B"
    FELD = "bolzen_stahl"
    ZIEHT = False

    def an_der_platte(self, e, p, w, befund, b, k) -> Fallausgang:
        if max(k.T, k.V) <= NICHTS:
            return OHNE
        N_Rd, V_Rd = kopfbolzen.stahl_schreiben(p, w, e, b.bolzen.bolzen)
        teile: List[Tuple[Wert, Wert]] = []
        if k.T > NICHTS:
            teile.append((je_bolzen_schreiben(p, w, e, b, k), N_Rd))
        if k.V > NICHTS:
            teile.append((schub_schreiben(p, w, e, b, k), V_Rd))
        if len(teile) == 1:
            v = Vergleich(*teile[0])
            v.bedingung(p, T("Kraft je Bolzen gegen Widerstand"))
            return Fallausgang(ausgang=v, begruendung=T("Im Schaft eines Bolzens."))
        (N, _), (V, _) = teile
        eta = w.zahl("eta_B", r"\eta_{B}", math.hypot(N.groesse.si / N_Rd.groesse.si, V.groesse.si / V_Rd.groesse.si))
        p.formel(eta, r"\sqrt{\left(\frac{@N}{@A}\right)^{2} + \left(\frac{@V}{@B}\right)^{2}}",
                 {"N": N, "A": N_Rd, "V": V, "B": V_Rd}, titel=T("Zug und Schub zusammen, quadratisch"),
                 referenz=kopfbolzen.REFERENZ_BEIDES, name="Zug und Schub im Schaft eines Kopfbolzens")
        v = Vergleich(eta, w.zahl("eins", "1", 1.0, stellen=0))
        v.bedingung(p, T("Beides zusammen gegen eins"))
        return Fallausgang(ausgang=v, begruendung=T("Im Schaft eines Bolzens."))


class _ImBeton(_AnDerPlatte):
    """Was mehrere Nachweise im Beton brauchen: je Art zu versagen Einwirkung und Widerstand."""

    @staticmethod
    def am_rand(b: Ankerplatte) -> bool:
        """Ob die Köpfe den Beton zur Seite sprengen können."""
        return b.rand.kleinster < SEITLICH_BIS * b.bolzen.bolzen.h_ef

    @staticmethod
    def _gegen(p: Protokoll, ort: str, E: Wert, R: Wert) -> Ausnuetzung:
        v = Vergleich(E, R)
        v.bedingung(p, T("Kraft gegen Widerstand"))
        return Ausnuetzung(ort, v)

    def zug(self, e, p, w, befund, b: Ankerplatte, k: Plattenkraefte) -> List[Ausnuetzung]:
        """Am Kopf und im Kegel."""
        zustand, f_ck = befund.form.zustand, e.g("f_ck_beton").si
        kopf, ausbruch = T("am Kopf eines Bolzens"), T("Ausbruch des Betons")
        p.titel(satzanfang(kopf), ebene=4)
        F = je_bolzen_schreiben(p, w, e, b, k)
        orte = [self._gegen(p, kopf, F, kopfbolzen.kopf_schreiben(p, w, e, b.bolzen.bolzen, zustand))]
        p.titel(satzanfang(ausbruch), ebene=4)
        beide = k.T_2 > NICHTS
        kegel = kopfbolzen.kegel(b.bolzen, b.rand, zustand, f_ck, reihen=2 if beide else 1, nach_unten=k.nach_unten,
                                 e_N=k.e_N)
        N = w.kraft("N_g", "N_{Ed,g}", k.zug)
        p.wert(N, titel=T("Zug beider Reihen zusammen") if beide else T("Zug der einen Reihe"))
        return [*orte, self._gegen(p, ausbruch, N, kopfbolzen.kegel_schreiben(p, w, e, b.bolzen, kegel, zustand))]

    def schub(self, e, p, w, befund, b: Ankerplatte, k: Plattenkraefte) -> List[Ausnuetzung]:
        """Vor den Bolzen, hinter ihnen und an den Kanten."""
        zustand, f_ck = befund.form.zustand, e.g("f_ck_beton").si
        davor, dahinter = T("vor einem Bolzen"), T("Ausbruch nach hinten")
        p.titel(satzanfang(davor), ebene=4)
        orte = [self._gegen(p, davor, schub_schreiben(p, w, e, b, k),
                            kopfbolzen.stauchung_schreiben(p, w, e, b.bolzen.bolzen))]
        p.titel(satzanfang(dahinter), ebene=4)
        V = w.kraft("V_Ed", "V_{Ed}", k.V)
        kegel = kopfbolzen.kegel(b.bolzen, b.rand, zustand, f_ck, reihen=2)
        orte.append(self._gegen(p, dahinter, V, kopfbolzen.kegel_schreiben(
            p, w, e, b.bolzen, kegel, zustand, rueckwaerts=True)))
        for ort, laengs in ((T("Kante, zu der die Querkraft drückt"), False), (T("seitliche Kante"), True)):
            p.titel(satzanfang(ort), ebene=4)
            kante = kopfbolzen.kante(b.bolzen, b.rand, zustand, f_ck, nach_unten=k.nach_unten, laengs=laengs)
            if kante is None:
                p.text(T("Sie ist weiter weg als 10 · h_ef und 60 · d und zählt nicht ({stelle}).",
                         stelle=normstelle(kopfbolzen.REFERENZ_KANTE)))
                continue
            orte.append(self._gegen(p, ort, V, kopfbolzen.kante_schreiben(p, w, e, kante, zustand)))
        return orte


class Betonzug(_ImBeton):
    """Der Beton, den die gezogenen Bolzen halten müssen."""

    THEMA = T("Beton auf Zug")
    ART = "Nc"
    FELD = "beton_zug"

    def an_der_platte(self, e, p, w, befund, b, k) -> Fallausgang:
        if self.am_rand(b):
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Ein Rand ist näher als die halbe Tiefe der Bolzen: ihre Köpfe können den Beton dort zur Seite "
                "sprengen ({stelle}), und das ist hier nicht geprüft.",
                stelle=normstelle(kopfbolzen.REFERENZ_SEITLICH)))
        return massgebend(self.zug(e, p, w, befund, b, k))


class Betonschub(_ImBeton):
    """Der Beton, gegen den die Bolzen V drücken."""

    THEMA = T("Beton auf Schub")
    ART = "Vc"
    FELD = "beton_schub"
    ZIEHT = False

    def an_der_platte(self, e, p, w, befund, b, k) -> Fallausgang:
        if k.V <= NICHTS:
            return OHNE
        return massgebend(self.schub(e, p, w, befund, b, k))


class BetonBeides(_ImBeton):
    """Zug und Schub zusammen im Beton."""

    THEMA = T("Beton auf Zug und Schub")
    ART = "NV"
    FELD = "beton_beides"

    def an_der_platte(self, e, p, w, befund, b, k) -> Fallausgang:
        if k.V <= NICHTS:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T("Ohne Querkraft zählt nur der Zug."))
        if self.am_rand(b):
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Der Zug im Beton ist nicht geprüft: ein Rand ist zu nahe."))
        still = StillesProtokoll()
        betas = []
        for name, zeichen, orte in (("beta_N", r"\beta_N", self.zug(e, still, w, befund, b, k)),
                                    ("beta_V", r"\beta_V", self.schub(e, still, w, befund, b, k))):
            v = kleinstes((o.vergleich for o in orte), lambda x: x.grad)
            beta = w.zahl(name, zeichen, v.einwirkung.groesse.si / v.widerstand.groesse.si)
            p.formel(beta, r"\frac{@E}{@R}", {"E": v.einwirkung, "R": v.widerstand},
                     titel=T("Zug im Beton, ausgenützt") if name == "beta_N" else T("Schub im Beton, ausgenützt"),
                     name="Ausnützung des Betons an einer Ankerplatte")
            betas.append(beta)
        eta = w.zahl("eta_c", r"\eta_{c}", sum(x.groesse.si ** HOCHZAHL for x in betas) ** (1.0 / HOCHZAHL))
        p.formel(eta, r"\left(\left(@N\right)^{1.5} + \left(@V\right)^{1.5}\right)^{2/3}", dict(zip("NV", betas)),
                 titel=T("Beide zusammen, als Teil der Last, die der Beton trägt"), referenz=kopfbolzen.REFERENZ_BEIDES,
                 name="Zug und Schub im Beton an einer Ankerplatte")
        v = Vergleich(eta, w.zahl("eins", "1", 1.0, stellen=0))
        v.bedingung(p, T("Beides zusammen gegen eins"))
        return Fallausgang(ausgang=v, begruendung=T("Je mit dem Knappsten aus den zwei Nachweisen davor."))


#: Was nur eine Ankerplatte nachweist.
EIGENE = (Ankerplattendruck, Ankerplattenbiegung, Bolzenstahl, Betonzug, Betonschub, BetonBeides)

#: Ihre Nachweise, in der Folge ihrer Herleitung.
NACHWEISE = (Blechspannung, Kehlnaht, *EIGENE)
