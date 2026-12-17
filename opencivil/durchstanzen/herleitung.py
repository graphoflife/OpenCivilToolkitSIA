"""
opencivil/durchstanzen/herleitung.py -- wie ein Nachweisschnitt in der Herleitung steht.

VERANTWORTUNG:
Die Schritte, die jeder Schnitt durchläuft -- was von ihm nicht zählt, k_e
nach (57), der wirksame Umfang, die Querkraft und der Widerstand (58) --, einmal
geschrieben: für den Schnitt um die Stütze (:mod:`.nachweis`), um die
äussersten Anker und um einen Stahlpilz (:mod:`.mit_bewehrung`). Läuft ein
Schnitt durch Stellen verschiedener Dicke, stehen (58) und (59) je Stelle
(:func:`stellen`): am Schnitt durch verschiedene Dicken (:mod:`.weg`) und im
äusseren Schnitt der Leisten, der durch Plattenbereiche läuft. Die Zahlen
kommen aus der :class:`~.pruefung.Schnittpruefung`, sie werden hier nicht
gerechnet. Weil es dieselben Formeln sind, hat jede in der Formelsammlung
eine Seite, gleich an welchem Schnitt sie steht.

DIE ZEICHEN (:class:`Index`):
Um die Stütze u_0, u_red, u, V_{d,red} und V_{Rd,c}; aussen um die Anker mit
«out», um den Pilz mit «P», der Index zuletzt: u_{red,out}, V_{d,P} ...

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, Optional, Sequence

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import M2, MM, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert, WertDef
from opencivil.durchstanzen.bereiche import Anteil, Plattenbereich
from opencivil.durchstanzen.pruefung import (
    K_R_GRENZE, KeNaeherung, Schnittlast, Schnittpruefung, beiwert_k_r, kreisdurchmesser,
)
from opencivil.durchstanzen.schnitt import Auswertung


@dataclass(frozen=True)
class Index:
    """
    Wie die Werte eines Schnitts heissen: ``zeichen`` hängt am Symbol -- leer um
    die Stütze, «out» aussen um die Anker, «P» um den Pilz --, ``vorsilbe`` an
    den Namen der Zwischenwerte, damit die Leisten um die Stütze, um den Pilz
    und an den Stufen der Bereiche nebeneinander stehen können.
    """

    zeichen: str = ""
    vorsilbe: str = ""

    def name(self, grund: str) -> str:
        """Der Name eines Zwischenwerts -- ein Zeichen aus zwei Teilen, «W,B2», heisst «W_B2»."""
        zeichen = self.zeichen.replace(",", "_")
        return f"{self.vorsilbe}{zeichen}_{grund}" if zeichen else f"{self.vorsilbe}{grund}"

    def unten(self, *teile: str) -> str:
        """Der Index eines Symbols, der eigene zuletzt: ``unten("red")`` -- «red» oder «red,out»."""
        return ",".join(t for t in (*teile, self.zeichen) if t)

    def symbol(self, grund: str, *teile: str) -> str:
        """``symbol("V", "d")`` -- «V_{d,out}»; ohne Index «V_d», «u»."""
        unten = self.unten(*teile)
        if not unten:
            return grund
        return f"{grund}_{{{unten}}}" if "," in unten or len(unten) > 1 else f"{grund}_{unten}"


STUETZE = Index()


def d_im_bereich(p: Protokoll, w: Zwischenwerte, e: Eingaben, h_B: Dict[str, Wert], d: Wert,
                 b: Optional[Plattenbereich], name: str, symbol: str, *, titel: str,
                 referenz: str) -> Wert:
    """
    d im Bereich ``b``: d der Platte, um den Unterschied der Dicke verschoben
    (:mod:`.bereiche`) -- ``None``: die Platte selbst. ``h_B`` sind die Dicken
    der Bereiche, wie sie in der Herleitung stehen.
    """
    if b is None:
        ergebnis = w.laenge(name, symbol, d.groesse.si)
        p.formel(ergebnis, "@d", {"d": d}, titel=T("{titel}: die der Platte", titel=titel), referenz=referenz)
        return ergebnis
    ergebnis = w.laenge(name, symbol, d.groesse.si + b.h - e.g("h").si)
    p.formel(ergebnis, "@d + @h_B - @h", {"d": d, "h_B": h_B[b.name], "h": e["h"]},
             titel=T("{titel}, im {b.titel}: d der Platte, um den Unterschied der Dicke "
                     "verschoben", titel=titel, b=b),
             referenz=referenz, name="Statische Höhe in einem Plattenbereich")
    return ergebnis


def rand(p: Protokoll, w: Zwischenwerte, a: Auswertung, *, ix: Index, titel: str,
         referenz: str) -> Wert:
    """u_0: der Schnitt, soweit er in der Platte liegt."""
    u_0 = w.laenge(ix.name("u_0"), ix.symbol("u", "0"), a.in_der_platte, stellen=0)
    p.wert(u_0, titel=titel, referenz=referenz)
    return u_0


def abzuege(p: Protokoll, w: Zwischenwerte, a: Auswertung, u_0: Wert, *, ix: Index,
            ecken_text: str, ecken_referenz: str, ecken: bool = True) -> Wert:
    """
    Was vom Schnitt nicht zählt -- neben den Ecken und hinter Aussparungen
    (Figur 23) -- und was bleibt, u_red. ``ecken`` falsch, wo u_0 die Ecken
    schon nicht mitzählt (die Formeln um Wandende und Wandecke). Die Zahl ist
    die der Auswertung, mit der auch die Prüfung rechnet.
    """
    teile = [("u_0", u_0)]
    if ecken and a.an_ecken > 1e-6:
        du_E = w.laenge(ix.name("du_E"), rf"\Delta {ix.symbol('u', 'E')}", a.an_ecken, stellen=0)
        p.erklaerung(ecken_text)
        p.wert(du_E, titel=T("Was neben den Ecken nicht zählt"), referenz=ecken_referenz)
        teile.append(("du_E", du_E))
    if a.hinter_aussparungen > 1e-6:
        du_A = w.laenge(ix.name("du_A"), rf"\Delta {ix.symbol('u', 'A')}", a.hinter_aussparungen,
                        stellen=0)
        p.erklaerung(
            T("Hinter einer Aussparung, die näher als 5·d_v am Schnitt liegt, zählt nicht, was "
              "zwischen den beiden Strahlen von der Stützenachse an ihr vorbei liegt."))
        p.wert(du_A, titel=T("Was hinter Aussparungen nicht zählt"),
               referenz="SIA 262:2025, 4.3.6.2.3, Figur 23d")
        teile.append(("du_A", du_A))
    u_red = w.laenge(ix.name("u_red"), ix.symbol("u", "red"), a.u, stellen=0)
    p.formel(u_red, " - ".join(f"@{n}" for n, _ in teile), dict(teile),
             titel=T("Nachweisschnitt ohne das, was nicht zählt") if len(teile) > 1
             else T("Nichts mindert den Schnitt"),
             referenz="SIA 262:2025, 4.3.6.2.3", name="Nachweisschnitt ohne das, was nicht zählt")
    return u_red


def k_e(p: Protokoll, w: Zwischenwerte, s: Schnittlast, *, ix: Index,
        an_der_stuetze: Optional[Wert] = None) -> Wert:
    """
    k_e an diesem Schnitt, wie die Regel der Stelle ihn gibt
    (:class:`~.pruefung.KeRegel`). ``an_der_stuetze`` ist k_e am Schnitt um
    die Stütze -- fehlt es, ist es dieser. Die Näherung steht nur dort und
    gilt an jedem Schnitt; (57) steht an jedem, mit seiner Fläche, b und e_u.
    """
    regel, a = s.regel, s.auswertung
    if isinstance(regel, KeNaeherung):
        if an_der_stuetze is not None:
            p.erklaerung(T("Die Näherung für k_e gilt für die gestützte Fläche, an jedem ihrer "
                           "Schnitte (4.3.6.2.5)."))
            return an_der_stuetze
        p.erklaerung(
            T("Die festen Werte für k_e gelten nur für Flachdecken mit regelmässigem "
              "Stützenraster und ähnlich langen Feldern, deren Stützen biegesteif an die Platte "
              "anschliessen, aber keine Horizontalkräfte abtragen."))
        ergebnis = w.zahl(ix.name("k_e"), ix.symbol("k", "e"), s.k_e, stellen=2)
        p.wert(ergebnis, titel=regel.titel, referenz="SIA 262:2025, 4.3.6.2.5")
        return ergebnis
    p.erklaerung(
        T("e_u ist der Abstand zwischen der Resultierenden der Auflagerkraft – in der "
          "Stützenachse, verschoben um die Exzentrizität e_x, e_y – und dem Schwerpunkt der "
          "zählenden Teile des Nachweisschnitts.") if an_der_stuetze is None else
        T("k_e nach (57) gilt für jeden Schnitt mit seiner eigenen Fläche und dem Schwerpunkt "
          "seiner zählenden Teile (4.3.6.2.3, 4.3.6.2.4)."))
    A = w.wert(ix.name("A_u"), ix.symbol("A", "u"), Groesse.aus_si(a.flaeche, M2), 3,
               T("Fläche innerhalb des Nachweisschnitts"))
    p.wert(A, titel=T("Fläche innerhalb des Nachweisschnitts"), referenz="SIA 262:2025, Figur 22")
    b = w.laenge(ix.name("b"), ix.symbol("b"), kreisdurchmesser(a.flaeche), stellen=0)
    p.formel(b, r"\sqrt{\frac{4 \cdot @A_u}{\pi}}", {"A_u": A},
             titel=T("Durchmesser des flächengleichen Kreises"), referenz="SIA 262:2025, 4.3.6.2.4")
    e_u = w.laenge(ix.name("e_u"), ix.symbol("e", "u"), math.hypot(*regel.e_u(a)), stellen=0)
    p.wert(e_u, titel=T("Exzentrizität zum Schwerpunkt des Nachweisschnitts"),
           referenz="SIA 262:2025, 4.3.6.2.4")
    ergebnis = w.zahl(ix.name("k_e"), ix.symbol("k", "e"), s.k_e, stellen=3)
    p.formel(ergebnis, r"\frac{1}{1 + \frac{@e_u}{@b}}", {"e_u": e_u, "b": b},
             titel=T("Beiwert der Momentenübertragung"), referenz="SIA 262:2025, 4.3.6.2.4, (57)")
    return ergebnis


def wirksam(p: Protokoll, w: Zwischenwerte, k_e: Wert, u_red: Wert, *, ix: Index,
            titel: str) -> Wert:
    """Der wirksame Umfang u = k_e · u_red."""
    u = w.laenge(ix.name("u"), ix.symbol("u"), k_e.groesse.si * u_red.groesse.si, stellen=0)
    p.formel(u, r"@k_e \cdot @u_red", {"k_e": k_e, "u_red": u_red}, titel=titel,
             referenz="SIA 262:2025, 4.3.6.2.3", name="Wirksamer Umfang des Nachweisschnitts")
    return u


def querkraft(p: Protokoll, w: Zwischenwerte, e: Eingaben, s: Schnittlast, *, ix: Index,
              titel_last: str, titel: str, V_d: Optional[Wert] = None) -> Wert:
    """
    Die Querkraft, die den Schnitt kreuzt: V_d ohne die Flächenlast darin
    (4.3.6.2.6), gerechnet aus den Zahlen, die dastehen. ``titel_last`` sagt,
    was die Flächenlast ist; ``V_d`` die Stützenkraft, wo es nicht die
    eingegebene ist -- die gesuchte der Kennzahl (:mod:`.kennzahl`).
    """
    V_d, q_d = (e["V_d"] if V_d is None else V_d), e["q_d"]
    symbol = ix.symbol("V", "d") if ix.zeichen else "V_{d,red}"
    if q_d.groesse.si <= 0.0:
        ergebnis = w.kraft(ix.name("V_d_red"), symbol, V_d.groesse.si)
        p.formel(ergebnis, "@V_d", {"V_d": V_d}, titel=T("{titel}: keine Flächenlast abgezogen",
                                                         titel=titel),
                 referenz="SIA 262:2025, 4.3.6.2.6",
                 name="Bemessungswert der Querkraft im Nachweisschnitt")
        return ergebnis
    A = w.wert(ix.name("A_q"), ix.symbol("A", "q"), Groesse.aus_si(s.flaeche, M2), 3,
               T("Fläche innerhalb des Schnitts, ohne Aussparungen"))
    p.wert(A, titel=T("Fläche innerhalb des Schnitts, ohne Aussparungen"))
    dV = w.kraft(ix.name("dV"), rf"\Delta {ix.symbol('V', 'd')}", s.abzug)
    p.formel(dV, r"@q_d \cdot @A_q", {"q_d": q_d, "A_q": A}, titel=titel_last,
             referenz="SIA 262:2025, 4.3.6.2.6", name="Flächenlast innerhalb des Nachweisschnitts")
    ergebnis = w.kraft(ix.name("V_d_red"), symbol, V_d.groesse.si - s.abzug)
    p.formel(ergebnis, r"@V_d - @dV", {"V_d": V_d, "dV": dV}, titel=titel,
             referenz="SIA 262:2025, 4.3.6.2.6", name="Bemessungswert der Querkraft im Nachweisschnitt")
    return ergebnis


def k_r(p: Protokoll, w: Zwischenwerte, psi: Wert, d: Wert, k_g: Wert, *, ix: Index,
        titel: str) -> Wert:
    """
    Der Beiwert k_r (59) an diesem Schnitt, mit dem d seiner Stelle -- um die
    Stütze und an den Stufen von Plattenbereichen (:mod:`.stufen`) je ein
    eigenes.
    """
    ergebnis = w.zahl(ix.name("k_r"), ix.symbol("k", "r"),
                      beiwert_k_r(psi.groesse.si, d.groesse.si, k_g.groesse.si), stellen=3)
    p.formel(ergebnis, rf"\min\left[{K_R_GRENZE:g};\ \frac{{1}}{{0.45 + 0.18 \cdot @psi \cdot @d "
                       r"\cdot @k_g}\right]",
             {"psi": psi, "d": d, "k_g": k_g}, empirisch={"d": MM}, titel=titel,
             referenz="SIA 262:2025, 4.3.6.3.2, (59)", name="Beiwert k_r")
    return ergebnis


def widerstand(p: Protokoll, w: Zwischenwerte, s: Schnittpruefung, *, ix: Index, k_r: Wert,
               tau_cd: Wert, d_v: Wert, u: Wert, titel: str, referenz: str,
               ergebnis: Optional[WertDef] = None) -> Wert:
    """
    V_Rd,c nach (58) an diesem Schnitt -- ein Zwischenwert, oder ``ergebnis``
    belegt, wo V_Rd,c selbst ein Wert des Rechenwerks ist: die Kennzahl
    (:mod:`.kennzahl`).
    """
    si = s.V_Rd_c(k_r.groesse.si, tau_cd.groesse.si)
    V_Rd_c = (w.kraft(ix.name("V_Rd_c"), ix.symbol("V", "Rd", "c"), si, titel) if ergebnis is None
              else ergebnis.belegen(Groesse.aus_si(si, ergebnis.einheit)))
    p.formel(V_Rd_c, r"@k_r \cdot @tau_cd \cdot @d_v \cdot @u",
             {"k_r": k_r, "tau_cd": tau_cd, "d_v": d_v, "u": u}, titel=titel, referenz=referenz,
             name="Durchstanzwiderstand ohne Durchstanzbewehrung")
    return V_Rd_c


def stellen(p: Protokoll, w: Zwischenwerte, e: Eingaben, anteile: Sequence[Anteil], *,
            ix: Index, d: Wert, h_B: Dict[str, Wert], psi: Wert, k_g: Wert, tau_cd: Wert,
            k_e: Wert, schnitt: str, titel: str, referenz: str,
            c_v: Optional[Wert] = None) -> Wert:
    """
    Der Widerstand eines Schnitts durch verschiedene Dicken
    (:func:`.pruefung.widerstand_der_stellen`): je Stelle (58) mit k_r (59)
    und d_v ihres d -- d_v = d, im äusseren Schnitt der Leisten d − ``c_v``
    (Figur 26) --, dann die Summe. ``d`` ist das d der Platte, ``h_B`` sind
    die Dicken der Bereiche; ``schnitt`` nennt ihn in den Titeln je Stelle:
    «Schnitt», «äusseren Schnitt».
    """
    teile = {f"V_{i}": _anteil(p, w, e, a, ix=ix, d=d, h_B=h_B, psi=psi, k_g=k_g,
                               tau_cd=tau_cd, k_e=k_e, schnitt=schnitt, referenz=referenz,
                               c_v=c_v)
             for i, a in enumerate(anteile)}
    V = w.kraft(ix.name("V_Rd_c"), ix.symbol("V", "Rd", "c"),
                sum(t.groesse.si for t in teile.values()), titel)
    p.formel(V, " + ".join(f"@{n}" for n in teile), teile,
             titel=T("{titel}: die Summe der Stellen", titel=titel), referenz=referenz,
             name="Durchstanzwiderstand durch verschiedene Dicken")
    return V


def _anteil(p: Protokoll, w: Zwischenwerte, e: Eingaben, a: Anteil, *, ix: Index, d: Wert,
            h_B: Dict[str, Wert], psi: Wert, k_g: Wert, tau_cd: Wert, k_e: Wert, schnitt: str,
            referenz: str, c_v: Optional[Wert]) -> Wert:
    """Was der Schnitt an einer Stelle trägt: (58) mit ihrem d und ihrem Teil des Schnitts."""
    ix = Index(f"{ix.zeichen},{'Pl' if a.wo is None else a.wo.name}", ix.vorsilbe)
    wo = T("in der Platte") if a.wo is None else T("im {bereich.titel}", bereich=a.wo)
    d_s = d if a.wo is None else d_im_bereich(
        p, w, e, h_B, d, a.wo, ix.name("d"), ix.symbol("d"), titel=T("Statische Höhe"),
        referenz=referenz)
    d_v = d_s
    if c_v is not None:
        d_v = w.laenge(ix.name("d_v"), ix.symbol("d", "v"), d_s.groesse.si - c_v.groesse.si)
        p.formel(d_v, "@d - @c_v", {"d": d_s, "c_v": c_v},
                 titel=T("Wirksame statische Höhe {wo}, bis zur Verankerung auf der Druckseite",
                         wo=wo),
                 referenz="SIA 262:2025, 4.3.6.5.10, Figur 26",
                 name="Wirksame statische Höhe im äusseren Nachweisschnitt")
    u_red = w.laenge(ix.name("u_red"), ix.symbol("u", "red"), a.u_red, stellen=0)
    p.wert(u_red, titel=T("Was vom {schnitt} {wo} zählt", schnitt=schnitt, wo=wo), referenz=referenz)
    u = wirksam(p, w, k_e, u_red, ix=ix, titel=T("Wirksamer Umfang {wo}", wo=wo))
    k_r_dort = k_r(p, w, psi, d_s, k_g, ix=ix, titel=T("Beiwert k_r {wo}, mit dem d dort", wo=wo))
    V = w.kraft(ix.name("V_Rd_c"), ix.symbol("V", "Rd", "c"),
                k_r_dort.groesse.si * tau_cd.groesse.si * d_v.groesse.si * u.groesse.si,
                T("Durchstanzwiderstand {wo}", wo=wo))
    p.formel(V, r"@k_r \cdot @tau_cd \cdot @d_v \cdot @u",
             {"k_r": k_r_dort, "tau_cd": tau_cd, "d_v": d_v, "u": u},
             titel=T("Durchstanzwiderstand {wo}", wo=wo), referenz="SIA 262:2025, 4.3.6.3.1, (58)",
             name="Durchstanzwiderstand ohne Durchstanzbewehrung")
    return V
