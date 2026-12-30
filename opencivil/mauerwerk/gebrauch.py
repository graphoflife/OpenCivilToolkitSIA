"""
opencivil/mauerwerk/gebrauch.py -- der Gebrauch einer Wand: Rissbreite und Verformungen.

VERANTWORTUNG:
Je Pfeiler und Kombination des Gebrauchs die rechnerische Rissbreite
(:class:`Rissbreite`); wo eine Last die Wand waagrecht schiebt, auch die
Stockwerksverschiebung (:class:`Stockwerksverschiebung`) und die
Randzugdehnung (:class:`Randdehnung`) -- nach SIA 266:2015, 4.4, gegen die
Richtwerte der Tabelle 8 in der Spalte, die die Wand wählt
(:class:`~opencivil.mauerwerk.modell.Anforderung`). Alle drei sind
Verformungen unter quasi-ständigen Lasten: gerechnet mit E_xk und G_k, für
die Dauer mal (1 + φ) (4.2.2.1).

DIE RISSBREITE (4.4.1.3, Gl. (21)):
r = (1 + φ) · k_r · N_x · h_0 / (E_xk · l_w · t_w). Steht die Normalkraft
ausserhalb des Kerns, |e_z| > t_w/6, ist der Querschnitt nur auf der Länge
3 · (t_w/2 − |e_z|) gedrückt, linear elastisch, und der gezogene Rand dehnt
sich um χ · t_w · (3 u − 0.5), u = |e_z|/t_w. Mit der Krümmung χ der
Figur 3 (:func:`~opencivil.mauerwerk.knicken.g`) ist

    k_r = 12 · 4.1/π² · tan(2.4 u) · [1 + tan²(2.4 u)] · (3 u − 0.5)

(:func:`k_r`), null bis u = 1/6. e_z ist die grösste Ausmitte der verformten
Wand nach Theorie 2. Ordnung (:func:`~opencivil.mauerwerk.knicken.gebrauch`),
mit der Querlast der Kombination (4.4.4). So trifft die Rechnung die oberen
Kurven der Figur 12 (tests/test_mauerwerk_gebrauch.py). Nach Vorgabe, nicht
nachgeschlagen: die Normalkraft in halber Höhe gilt über die ganze Höhe, wie
beim lotrechten Gewölbe; ohne die Drehung, die eine Decke der Wand aufzwingt
(4.4.1.2, die unteren Bilder der Figur 12); über 0.375 · t_w, wo Figur 3
endet, lässt sich der Nachweis nicht führen.

DIE VERFORMUNG IN DER WANDEBENE (4.4.2.2, Gl. (22) und (23), Figur 13):
Je Pfeiler aus der Scheibe (:mod:`~opencivil.mauerwerk.scheibe`) V, N und
die Momente am Fuss, M_z, und am Kopf, M_z1 = M_z − V · h. In beiden
Gleichungen gelten die Breite des Pfeilers als l_w und seine Höhe bis zum
starren Teil über den Öffnungen als h -- nach Vorgabe, nicht nachgeschlagen,
wie in der Scheibe. Die Grenze der Verschiebung misst sich an der Höhe der
Wand h_w: über dem Pfeiler ist sie starr.

Gl. (23) gibt die Randzugdehnung am Fuss, mit M_z1 + V · h. Das Werkzeug
prüft sie auch am Kopf, mit M_z1 und der Normalkraft dort, der das Gewicht
des Pfeilers fehlt, und das strengere Ende urteilt (Benutzer, 2026-12-03)
-- nach Vorgabe, nicht nachgeschlagen, wie bei Schub und Gleiten
(:func:`~opencivil.mauerwerk.nachweise.enden`).

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, List, Optional

from opencivil.core.einheiten import M, Groesse, groesstes
from opencivil.core.nachweis import NICHT_FUEHRBAR, UNBESCHRAENKT, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.core.wert import Wert
from opencivil.mauerwerk import knicken
from opencivil.mauerwerk.lasten import Abtrag
from opencivil.mauerwerk.modell import Pfeiler, koepfe
from opencivil.mauerwerk.nachweise import (
    AN_BEIDEN_ENDEN, NULL, Bedingung, Ende, Stelle, Stellenausgang, Wandnachweis, ausmitten,
    enden, normalkraft_in_halber_hoehe, ohne_einwirkung, pfeiler_von, wo, zug,
)
from opencivil.mauerwerk.querlast import einwirkungen, einzugsbreite

if TYPE_CHECKING:
    from opencivil.mauerwerk.werk import Wandbefund

#: Wo die Regeln stehen.
REFERENZ_TABELLE_8 = "SIA 266:2015, 4.2.2.2, Tabelle 8"
REFERENZ_DAUER = "SIA 266:2015, 4.2.2.1"
REFERENZ_GL_21 = "SIA 266:2015, 4.4.1.5, Gl. (21)"
REFERENZ_K_R = "SIA 266:2015, 4.4.1.3, Figur 3 und 12"
REFERENZ_GL_22 = "SIA 266:2015, 4.4.2.2, Gl. (22), Figur 13"
REFERENZ_GL_23 = "SIA 266:2015, 4.4.2.2, Gl. (23), Figur 13"

#: Bis zu dieser Ausmitte in Dicken bleibt der Querschnitt ganz gedrückt.
KERN = 1.0 / 6.0


def k_r(u: float) -> float:
    """Der Beiwert der Rissbreite zur Ausmitte von ``u`` Dicken -- siehe Dateikopf."""
    u = abs(u)
    return 12.0 / math.pi ** 2 * knicken.g(u) * max(0.0, 3.0 * u - 0.5)


class _Gebrauchsnachweis(Wandnachweis):
    """Was die drei teilen: die Werte des Gebrauchs, je Stelle mit Zeichen."""

    @staticmethod
    def werte(zw: Zwischenwerte, befund: "Wandbefund", pf: Pfeiler) -> List[Wert]:
        """l_w, t_w, E_xk, G_k und φ -- die Moduln der Wand, im Verband mit dem Faktor."""
        w = befund.werte
        return [zw.laenge("l_w", "l_w", pf.b, T("Breite des Pfeilers"), stellen=0),
                zw.laenge("t_w", "t_w", befund.t, T("Dicke der Wand"), stellen=0),
                zw.spannung("E_xk", "E_{xk}", w.E_xk * 1e6, T("Elastizitätsmodul der Wand")),
                zw.spannung("G_k", "G_k", w.G_k * 1e6, T("Schubmodul der Wand")),
                zw.zahl("phi", r"\varphi", w.phi, T("Endkriechwert"), stellen=1)]

    @staticmethod
    def grenze(p: Protokoll, befund: "Wandbefund", grenze: Wert, was: str) -> Wert:
        """Der Richtwert der Tabelle 8 in die Herleitung -- ``was`` sagt, wie er heisst."""
        p.wert(grenze, titel=T("{was}, Anforderung {befund.wand.anforderung.beschriftung}",
                               was=was, befund=befund),
               referenz=REFERENZ_TABELLE_8)
        return grenze


class Rissbreite(_Gebrauchsnachweis):
    """Siehe Dateikopf."""

    LANGNAME = T("Rissbreite")
    ART = "r"
    FELD = "rissbreite"

    def ansatz(self, p: Protokoll, befund: "Wandbefund") -> None:
        p.erklaerung(
            T("Steht die Normalkraft ausserhalb des Kerns, öffnet sich die Lagerfuge auf der "
              "anderen Seite. Die rechnerische Rissbreite ist die Dehnung dieses Randes, über "
              "eine Lage summiert: aus der Krümmung, wo die Wand am stärksten ausweicht, und "
              "einer Druckzone, in der die Spannung linear wächst."))
        p.annahme(T("Die Normalkraft in halber Höhe gilt über die ganze Höhe; eine Drehung, die "
                    "eine Decke der Wand aufzwingt, zählt nicht (4.4.1.2); über 0.375 · t_w, wo "
                    "Figur 3 endet, lässt sich der Nachweis nicht führen – nach Vorgabe, nicht "
                    "nachgeschlagen."))

    def stelle(self, p: Protokoll, befund: "Wandbefund", s: Stelle) -> Stellenausgang:
        pf = pfeiler_von(befund, s.ort)
        a = befund.kombinationen[s.kombination]
        zw = Zwischenwerte(f"{self.id}.{s.kennung}")
        p.titel(verbunden((self.LANGNAME, s.name), " – "), ebene=3)
        if a.N[pf.name] == 0.0:
            return ohne_einwirkung(p, s)
        ohne_druck = zug(p, s, pf, a)
        if ohne_druck is not None:
            return ohne_druck
        t, h = befund.t, befund.wand.flaeche.hoehe
        e_o, e_u = ausmitten(p, zw, befund, a, pf, index="")
        N = normalkraft_in_halber_hoehe(p, zw, a, pf, index="")
        l_w, t_w, E, _, phi = self.werte(zw, befund, pf)
        N_x = N.groesse.si
        h_E = zw.wert("h_E", "h_E", Groesse.aus_si(math.pi * math.sqrt(
            E.groesse.si * pf.b * t ** 3 / (12.0 * N_x)), M), 2, T("Bezugswert der Knicklänge"))
        p.formel(h_E, r"\pi \cdot \sqrt{\frac{@E \cdot @l \cdot @t^{3}}{12 \cdot @N}}",
                 {"E": E, "l": l_w, "t": t_w, "N": N}, referenz=REFERENZ_GL_21,
                 name="Bezugswert der Knicklänge einer Wand")
        p.text(f"h_w / h_E = {h / h_E.groesse.si:.2f}.")
        n_E = N_x / (E.groesse.si * pf.b * t)
        z = self._verformt(p, befund, a, pf, N_x, n_E,
                           None if e_u is None else e_u.groesse.si / t,
                           None if e_o is None else e_o.groesse.si / t)
        if z is None:
            grund = (T("Unter der Last des Gebrauchs findet die Wand kein Gleichgewicht: die "
                       "Rissbreite lässt sich nicht rechnen – siehe den Nachweis der Normalkraft."))
            p.warnung(grund)
            return Stellenausgang(stelle=s, ausgang=NICHT_FUEHRBAR, begruendung=grund)
        e_z = zw.laenge("e_z", "e_z", abs(z.e_max) * t, T("Grösste Ausmitte, Betrag"))
        p.wert(e_z, titel=T("Grösste Ausmitte der verformten Wand, {wo}, nach Theorie "
                            "2. Ordnung", wo=wo(z.hoehe, h)), referenz=knicken.REFERENZ_FIGUR_3)
        u = abs(z.e_max)
        if u > knicken.PLATEAU:
            grund = (T("Die Ausmitte liegt über 0.375 · t_w = {grenze:.0f} mm, wo "
                       "Figur 3 endet: die Rissbreite lässt sich nicht rechnen.",
                       grenze=knicken.PLATEAU * t * 1000.0))
            p.warnung(grund)
            return Stellenausgang(stelle=s, ausgang=NICHT_FUEHRBAR, begruendung=grund)
        if u <= KERN:
            grund = T("Die Lagerfuge bleibt ganz gedrückt, kein Riss.")
            p.text(T("|e_z| ≤ t_w/6 = {grenze:.1f} mm – die Lagerfuge bleibt ganz gedrückt, kein "
                     "Riss.", grenze=t / 6.0 * 1e3))
            return Stellenausgang(stelle=s, ausgang=UNBESCHRAENKT, begruendung=grund)
        k = zw.zahl("k_r", "k_r", k_r(u), T("Beiwert der Rissbreite"), stellen=2)
        p.formel(k, r"\frac{12 \cdot 4.1}{\pi^{2}} \cdot \tan\left(2.4 \cdot \frac{@e}{@t}\right) "
                    r"\cdot \left[1 + \tan^{2}\left(2.4 \cdot \frac{@e}{@t}\right)\right] \cdot "
                    r"\left(3 \cdot \frac{@e}{@t} - 0.5\right)", {"e": e_z, "t": t_w},
                 referenz=REFERENZ_K_R, name="Beiwert der Rissbreite einer Wand aus Mauerwerk")
        h_0 = zw.laenge("h_0", "h_0", befund.h_0, T("Schichthöhe"), stellen=0)
        r = zw.laenge("r", "r", (1.0 + phi.groesse.si) * k.groesse.si * N_x * befund.h_0
                      / (E.groesse.si * pf.b * t), T("Rechnerische Rissbreite"), stellen=3)
        p.formel(r, r"\left(1 + @phi\right) \cdot @k \cdot \frac{@N \cdot @h}{@E \cdot @l "
                    r"\cdot @t}",
                 {"phi": phi, "k": k, "N": N, "h": h_0, "E": E, "l": l_w, "t": t_w},
                 referenz=f"{REFERENZ_GL_21}; {REFERENZ_DAUER}",
                 name="Rechnerische Rissbreite einer Wand aus Mauerwerk")
        r_zul = self.grenze(p, befund, zw.laenge(
            "r_zul", r"r_{zul}", befund.wand.anforderung.r, T("Grösste Rissbreite"), stellen=2),
            T("Grösste Rissbreite"))
        v = self.vergleichen(p, r, r_zul, self.d_ausnutzung[s.name])
        return Stellenausgang(stelle=s, ausgang=v, begruendung=self.satz(v, ("r", "r_zul"), "mm"))

    @staticmethod
    def _verformt(p: Protokoll, befund: "Wandbefund", a: Abtrag, pf: Pfeiler, N_x: float,
                  n_E: float, e_u: Optional[float],
                  e_o: Optional[float]) -> Optional[knicken.Zustand]:
        """
        Die verformte Wand, mit der Querlast der Kombination -- im Erdbeben in
        der Richtung, in der sie stärker ausweicht. ``None`` ohne Gleichgewicht.
        """
        t, h = befund.t, befund.wand.flaeche.hoehe
        lasten = einwirkungen(a)
        b_q = 0.0
        if lasten:
            links, rechts = einzugsbreite(befund, pf)
            b_q = rechts - links
            p_q = abs(max(lasten, key=abs))
            e_1 = p_q * b_q * h * h / (8.0 * N_x)
            p.text(T("Die Querlast p = {p_q:.2f} kN/m² auf der Breite b_q = {b_q:.2f} m, von der "
                     "der Pfeiler sie bekommt, gibt in halber Höhe die Ausmitte p · b_q · h_w²/(8"
                     " · N_m) = {e_1:.1f} mm nach Theorie 1. Ordnung; die Rechnung nimmt sie in "
                     "die verformte Wand mit (4.4.4).", p_q=p_q / 1000.0, b_q=b_q, e_1=e_1 * 1000.0))
        zustaende = [knicken.gebrauch(h / t, e_u, e_o, n_E, p_q * b_q * h * h / (2.0 * N_x * t))
                     for p_q in lasten or [0.0]]
        if any(z is None for z in zustaende):
            return None
        return groesstes(zustaende, lambda z: abs(z.e_max))


class Stockwerksverschiebung(_Gebrauchsnachweis):
    """Siehe Dateikopf."""

    LANGNAME = T("Stockwerksverschiebung")
    ART = "v"
    FELD = "verschiebung"

    def ansatz(self, p: Protokoll, befund: "Wandbefund") -> None:
        p.erklaerung(
            T("Was die Wand in ihrer Ebene schiebt, verschiebt ihre Krone gegen den Fuss: jeder "
              "Pfeiler biegt sich unter der Querkraft und dem Moment an seinem Kopf, und er "
              "verformt sich auf Schub."))
        p.annahme(T("Die Breite des Pfeilers gilt als l_w, seine Höhe bis zum starren Teil über "
                    "den Öffnungen als h; die Verschiebung misst sich an der Höhe der Wand h_w – "
                    "nach Vorgabe, nicht nachgeschlagen."))

    def stelle(self, p: Protokoll, befund: "Wandbefund", s: Stelle) -> Stellenausgang:
        pf = pfeiler_von(befund, s.ort)
        a = befund.kombinationen[s.kombination]
        zw = Zwischenwerte(f"{self.id}.{s.kennung}")
        p.titel(verbunden((self.LANGNAME, s.name), " – "), ebene=3)
        if abs(a.V[pf.name]) <= NULL and abs(a.M_z[pf.name]) <= NULL:
            return ohne_einwirkung(p, s)
        r = befund.wand.flaeche
        hoehe = koepfe(r, befund.wand.oeffnungen, befund.pfeiler)[pf.name] - r.y0
        V, M_z1, h = _scheibe(p, zw, a, pf, hoehe)
        l_w, t_w, E, G, phi = self.werte(zw, befund, pf)
        biegen = (6.0 * M_z1.groesse.si * hoehe ** 2 + 4.0 * V.groesse.si * hoehe ** 3) \
            / (E.groesse.si * pf.b ** 3 * befund.t)
        schub = 6.0 * V.groesse.si * hoehe / (5.0 * G.groesse.si * pf.b * befund.t)
        v = zw.laenge("v", "v", (1.0 + phi.groesse.si) * abs(biegen + schub),
                      T("Stockwerksverschiebung, Betrag"), stellen=2)
        p.formel(v, r"\left(1 + @phi\right) \cdot \left|\frac{6 \cdot @M \cdot @h^{2} + 4 \cdot "
                    r"@V \cdot @h^{3}}{@E \cdot @l^{3} \cdot @t} + \frac{6 \cdot @V \cdot @h}"
                    r"{5 \cdot @G \cdot @l \cdot @t}\right|",
                 {"phi": phi, "M": M_z1, "V": V, "h": h, "E": E, "G": G, "l": l_w, "t": t_w},
                 referenz=f"{REFERENZ_GL_22}; {REFERENZ_DAUER}",
                 name="Stockwerksverschiebung einer Wand aus Mauerwerk")
        anteil = befund.wand.anforderung.v
        v_zul = self.grenze(p, befund, zw.laenge(
            "v_zul", r"v_{zul}", anteil * r.hoehe, T("Grösste Stockwerksverschiebung"), stellen=2),
            T("Grösste Stockwerksverschiebung, {anteil:g} · h_w mit h_w = {r.hoehe:.2f} m",
              anteil=anteil, r=r))
        vergleich = self.vergleichen(p, v, v_zul, self.d_ausnutzung[s.name])
        return Stellenausgang(stelle=s, ausgang=vergleich,
                              begruendung=self.satz(vergleich, ("v", "v_zul"), "mm"))


class Randdehnung(_Gebrauchsnachweis):
    """Siehe Dateikopf."""

    LANGNAME = T("Randdehnung")
    ART = "eps"
    FELD = "randdehnung"

    def ansatz(self, p: Protokoll, befund: "Wandbefund") -> None:
        p.erklaerung(
            verbunden((T("Das Moment in der Wandebene dehnt einen Rand des Pfeilers, die "
                         "Normalkraft drückt ihn zusammen. Bleibt mehr Dehnung, als Tabelle 8 "
                         "zulässt, reisst die Lagerfuge dort auf."), AN_BEIDEN_ENDEN), " "))
        p.annahme(T("Die Breite des Pfeilers gilt als l_w. Gl. (23) nennt nur den Fuss, mit dem "
                    "Moment M_z1 + V · h; am Kopf gilt sie mit M_z1 und der Normalkraft dort – "
                    "nach Vorgabe, nicht nachgeschlagen."))

    def stelle(self, p: Protokoll, befund: "Wandbefund", s: Stelle) -> Stellenausgang:
        pf = pfeiler_von(befund, s.ort)
        a = befund.kombinationen[s.kombination]
        zw = Zwischenwerte(f"{self.id}.{s.kennung}")
        p.titel(verbunden((self.LANGNAME, s.name), " – "), ebene=3)
        if all(abs(ende.M_z) <= NULL for ende in enden(a, pf)):
            return ohne_einwirkung(p, s)
        werte = self.werte(zw, befund, pf)
        eps_zul = zw.dehnung("eps_zul", r"\varepsilon_{zul}", befund.wand.anforderung.epsilon,
                             T("Grösste Randzugdehnung"), stellen=1)
        bedingungen: List[Bedingung] = []
        for ende in enden(a, pf):
            p.titel(ende.titel, ebene=4)
            eps = self._dehnung(p, ende, ende.zwischenwerte(zw), werte)
            if eps.groesse.si > 0.0:
                bedingungen.append(Bedingung(T("Randzugdehnung {ende.wo}", ende=ende),
                                             Vergleich(eps, eps_zul),
                                             ("ε_x,max", "ε_zul"), "‰", ende.wo))
            else:
                p.text(T("Der Rand bleibt {ende.wo} gedrückt.", ende=ende))
        p.titel(T("Beide Enden"), ebene=4)
        if not bedingungen:
            grund = T("Der Rand bleibt an beiden Enden gedrückt, keine Zugdehnung.")
            p.text(grund)
            return Stellenausgang(stelle=s, ausgang=UNBESCHRAENKT, begruendung=grund)
        self.grenze(p, befund, eps_zul, T("Grösste Randzugdehnung"))
        return self.strengste(p, s, bedingungen)

    @staticmethod
    def _dehnung(p: Protokoll, ende: Ende, zw: Zwischenwerte, werte: List[Wert]) -> Wert:
        """ε_x,max nach Gl. (23) an einem Ende, mit dem Betrag seines Moments."""
        l_w, t_w, E, _, phi = werte
        M_z = zw.moment("M_z", ende.zeichen("M_z"), abs(ende.M_z),
                        T("Moment in der Wandebene {ende.wo}, Betrag", ende=ende), stellen=2)
        p.wert(M_z, titel=(T("Moment in der Wandebene {ende.wo} des Pfeilers, M_z1, aus der "
                             "Scheibe – sein Betrag", ende=ende) if ende.oben
                           else T("Moment in der Wandebene {ende.wo} des Pfeilers, M_z1 + V · h, "
                                  "aus der Scheibe – sein Betrag", ende=ende)))
        N = zw.kraft("N_x", ende.zeichen("N_x"), ende.N, T("Normalkraft {ende.wo} des Pfeilers",
                                                           ende=ende))
        p.wert(N, titel=T("Normalkraft {ende.wo} des Pfeilers, aus dem Lastabtrag", ende=ende))
        l, flaeche = l_w.groesse.si, E.groesse.si * l_w.groesse.si * t_w.groesse.si
        eps = zw.dehnung("eps", ende.zeichen(r"\varepsilon_{x,max}"), (1.0 + phi.groesse.si) * (
            6.0 * M_z.groesse.si / (flaeche * l) - N.groesse.si / flaeche),
            T("Randzugdehnung {ende.wo}", ende=ende), stellen=3)
        p.formel(eps, r"\left(1 + @phi\right) \cdot \left(\frac{6 \cdot @M}{@E \cdot @l^{2} "
                      r"\cdot @t} - \frac{@N}{@E \cdot @l \cdot @t}\right)",
                 {"phi": phi, "M": M_z, "N": N, "E": E, "l": l_w, "t": t_w},
                 referenz=f"{REFERENZ_GL_23}; {REFERENZ_DAUER}",
                 name="Randzugdehnung einer Wand aus Mauerwerk")
        return eps


def _scheibe(p: Protokoll, zw: Zwischenwerte, a: Abtrag, pf: Pfeiler,
             hoehe: float) -> List[Wert]:
    """V und das Moment am Kopf des Pfeilers aus der Scheibe, dazu seine Höhe -- in die Herleitung."""
    V = zw.kraft("V", "V", a.V[pf.name], T("Querkraft des Pfeilers"))
    p.wert(V, titel=T("Querkraft des Pfeilers, aus der Scheibe – nach rechts positiv"))
    M_z1 = zw.moment("M_z1", "M_{z1}", a.M_zo[pf.name],
                     T("Moment in der Wandebene am Kopf des Pfeilers"), stellen=2)
    p.wert(M_z1, titel=T("Moment in der Wandebene am Kopf des Pfeilers, M_z − V · h, aus der "
                         "Scheibe – positiv, wenn es die Resultierende nach rechts schiebt"))
    h = zw.wert("h", "h", Groesse.aus_si(hoehe, M), 2, T("Höhe des Pfeilers"))
    p.wert(h, titel=T("Höhe des Pfeilers bis zum starren Teil über den Öffnungen"))
    return [V, M_z1, h]
