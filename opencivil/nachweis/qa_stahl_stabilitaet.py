"""
opencivil/nachweis/qa_stahl_stabilitaet.py -- Knicken und Kippen eines Stahlstabs nach SIA 263:2013.

VERANTWORTUNG:
Je Stabilitaetsfall der Querschnittsanalyse ein Nachweis mit seiner
Herleitung; gerechnet wird in :mod:`opencivil.stahlbau.stabilitaet`. Der
Reihe nach: die Klasse im Fall, die Widerstaende nach ihr, das Knicken je
Achse, das Kippen um die starke Achse, dann das Zusammenwirken -- (50) und
(51) in den Klassen 1 bis 3, (62) und (63) in Klasse 4 -- und der
Erfuellungsgrad wie in der Tragsicherheit: die Normalkraft bleibt, die
Momente wachsen. Ohne Moment steht die Normalkraft gegen den kleineren
Knickwiderstand.

WAS FEHLT -- GRAU:
Was :attr:`~opencivil.stahlbau.stabilitaet.Ergebnis.fehlt` nennt: eine
Knickspannungskurve, wo der Querschnitt nicht aus einem einzigen Profil
besteht und keine gewaehlt ist; das Kippen eines Querschnitts, den Anhang B
nicht kennt; ein Rundrohr der Klasse 4.

VORZEICHEN:
N < 0 Druck; M_y > 0 zieht unten, M_z > 0 links -- um den Schwerpunkt.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import CM3, MIO_MM4, Groesse, fest, knapp
from opencivil.core.nachweis import NICHT_FUEHRBAR, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wert import Wert
from opencivil.nachweis.lastfallnachweis import (
    Lastfallnachweis, ansatz_erfuellungsgrad, einwirkungstabelle, richtungswiderstand,
)
from opencivil.nachweis.qa_stahl import bezug_von, glied_text
from opencivil.nachweis.qa_stahl_kennzahlen import REFERENZ_38, REFERENZ_40, REFERENZ_55
from opencivil.nachweis.qa_stahl_werte import (
    ELASTISCH, NORMALKRAFT, PLASTISCH, WIDERSTANDSMOMENT, Stahlwerte, breiten, klassen,
    querschnittsklasse, stoffbezuege,
)
from opencivil.querschnitt.analyse import Querschnittsanalyse
from opencivil.querschnitt.zugseite import Zugseite
from opencivil.stahlbau import stabilitaet as st
from opencivil.stahlbau import widerstand as wd
from opencivil.stahlbau.querschnitt import Stahlquerschnitt, normale
from opencivil.stahlprofile.formen import RUNDROHR, Bauart

#: Der Name der Formel, die Knicken und Kippen beide schreiben.
ABMINDERUNG = T("Abminderungsfaktor beim Knicken und Kippen")


def protokoll_abminderung(p: Protokoll, phi: Wert, chi: Wert, alpha: Wert, lam: Wert,
                          lam_0: float, *, wo: str, referenz: str, name: str) -> None:
    """
    Φ nach (8), beim Kippen nach (10), und χ daraus -- mit dem λ̄_0, mit dem
    :func:`~opencivil.stahlbau.stabilitaet.abminderung` rechnet. ``wo`` sagt,
    worum es geht («um y», «beim Kippen»), ``name`` die Formel von Φ. Bis
    2026-12-10 stand λ̄_0 in drei Vorlagen als Zahl, im Stahl und im Verbund.
    """
    p.formel(phi, rf"0.5 \cdot \left(1 + @alpha \cdot \left(@lam - {knapp(lam_0, 3)}\right)"
                  r" + @lam^2\right)",
             {"alpha": alpha, "lam": lam}, titel=T("Beiwert {wo}", wo=wo), referenz=referenz,
             name=name)
    p.formel(chi, r"\min\left(1;\ \frac{1}{@Phi + \sqrt{@Phi^2 - @lam^2}}\right)",
             {"Phi": phi, "lam": lam}, titel=T("Abminderung {wo}", wo=wo), referenz=referenz,
             name=ABMINDERUNG)


def protokoll_omega(p: Protokoll, omega: Wert, psi: Wert, achse: str) -> None:
    """ω nach 5.1.9.1 -- mit der Untergrenze, mit der :func:`~.stabilitaet.omega` rechnet."""
    p.formel(omega, rf"\max\left({knapp(st.OMEGA_MIN, 3)};\ 0.6 + 0.4 \cdot @psi\right)",
             {"psi": psi}, titel=T("Beiwert der Momentenverteilung um {achse}", achse=achse),
             referenz=st.REFERENZ_OMEGA, name="Beiwert ω der Momentenverteilung")

#: Wie die Klassen rechnen.
_WIE = {1: T("plastisch"), 2: T("plastisch"), 3: T("elastisch (5.2.9)"),
        4: T("am wirksamen Querschnitt")}


def _seite_der(g: wd.Glied, faktor: float) -> Zugseite:
    """Die Seite, die ein Glied bei ``λ`` zieht."""
    return st.seite_von(g.achse, faktor * g.a + g.b)


class StahlStabilitaetQA(Lastfallnachweis):
    """Knicken und Kippen eines Stahlstabs, je Fall -- siehe Dateikopf."""

    THEMA = T("Knicken und Kippen")
    ART = T("Stab")
    KURZ = "stabilitaet"

    def __init__(self, analyse: Querschnittsanalyse, faelle: Sequence[st.Stabfall],
                 kurven: Dict[str, st.Knickkurve]) -> None:
        self.kurven = dict(kurven)
        self.stahl = Stahlquerschnitt(analyse.flaechen, analyse.eltern)
        self.profil = st.einzelprofil((f.kennung, f.profil) for f in analyse.flaechen)
        stoffe = {g.stoff.id: g.stoff for g in self.stahl.gruppen}.values()
        bezuege = ([Eingabebezug(k, analyse.id_von(k)) for k in ("y_S", "z_S", "A", "I_y", "I_z")]
                   + [Eingabebezug("I_T", analyse.d_torsion.id)]
                   + stoffbezuege(self.stahl) + [s.bezug("G_a") for s in stoffe])
        super().__init__(analyse, faelle, bezuege=bezuege,
                         referenz="SIA 263:2013, 4.5; 5.1.9; 5.1.10; 5.3.9",
                         gradreferenz=st.REFERENZ_50)

    def belastet(self, fall: st.Stabfall) -> bool:
        return fall.N != 0.0 or any(self.analyse.biegung.wirkt(fall.M_y, fall.M_z))

    def einwirkung(self, p: Protokoll, fall: st.Stabfall) -> None:
        einwirkungstabelle(
            p, self.analyse.biegung, fall,
            ("N", "M_y", "psi_y", "M_z", "psi_z", "L_K_y", "L_K_z", "L_D"),
            kopf=T("Einwirkung und Stab"),
            titel=T("Einwirkung 1. Ordnung, ohne Imperfektionen; eine Länge null heisst gehalten"))

    # -- Pruefen ----------------------------------------------------------------

    def pruefe(self, e: Eingaben, p: Protokoll):
        p.titel(self.langname)
        sw = Stahlwerte(self.stahl, e, self.analyse.wahl)
        gruppen = range(len(self.stahl.gruppen))
        stab = st.Stab(
            self.stahl, sw.f, [sw.zahl(g, "f_y") for g in gruppen], sw.eps,
            E=sw.zahl(0, "E_a"), G=sw.zahl(0, "G_a"),
            I={"y": e.g("I_y").si * 1e12, "z": e.g("I_z").si * 1e12},
            I_T=e.g("I_T").si * 1e12, bezug=bezug_von(e),
            biegung=self.analyse.biegung, kurven=self.kurven, profil=self.profil)
        p.erklaerung(
            T("Der Stab hat den gezeichneten Querschnitt. Je Fall zuerst die Klasse bei N_Ed und "
              "den Momenten 1. Ordnung, dann die Widerstände nach ihr: plastisch in den Klassen 1"
              " und 2, elastisch in Klasse 3, am wirksamen Querschnitt in Klasse 4. Je Achse das "
              "Knicken nach der Knickspannungskurve, um die starke Achse das Kippen, dann das "
              "Zusammenwirken. Die Normalkraft bleibt, die Momente wachsen, bis die Gleichung "
              "aufgeht."))
        ansatz_erfuellungsgrad(p)
        if stab.profil is not None:
            p.text(T("Der Querschnitt ist ein {stab.profil.name}: daraus kommen die "
                     "Knickspannungskurven, die nicht gewählt sind, und der Druckgurt.", stab=stab))
        return self.je_fall(p, lambda fall, werte: self._ein_fall(p, werte, e, sw, stab, fall))

    # -- Ein Fall ---------------------------------------------------------------

    def _ein_fall(self, p: Protokoll, werte: Zwischenwerte, e: Eingaben, sw: Stahlwerte,
                  stab: st.Stab, fall: st.Stabfall) -> Fallausgang:
        x = st.rechnen(stab, fall)
        if x.fehlt:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=x.fehlt)
        _, wer = klassen(p, x.x.zustaende, x.x.freie, T("Bleche im Fall"))
        querschnittsklasse(p, werte.zahl("klasse", r"\mathrm{QK}", float(x.klasse),
                                         T("Querschnittsklasse"), stellen=0), wer)
        r = _Herleitung(p, e, werte, sw, stab, x)
        r.widerstaende()
        for achse in ("y", "z"):
            r.knicken(achse)
        if x.kippen is not None:
            r.kippen()
        if x.g62:
            r.gleichungen_62()
        elif x.mit_moment:
            r.gleichung_50()
            if x.g51 is not None:
                r.gleichung_51()
        if x.alpha_9 is not None:
            r.kippen_allein()
        return self._urteil(p, werte, r)

    def _urteil(self, p: Protokoll, werte: Zwischenwerte, r: "_Herleitung") -> Fallausgang:
        """Der Vergleich: die Momente gegen ihren Widerstand -- ohne Moment die Normalkraft."""
        x = r.x
        N_Ed = werte.kraft("N_Ed", "N_{Ed}", x.N)
        if x.alpha_N is not None:
            p.text(T("Schon die Normalkraft allein trägt nicht: so weit müsste sie kleiner sein."))
            return Fallausgang(
                ausgang=Vergleich(N_Ed, werte.kraft("N_Rd_stab", r"N_{Rd}", x.N * x.alpha_N)),
                begruendung=T("Klasse {x.klasse}: schon N_Ed allein überschreitet den Widerstand.",
                              x=x))
        if not x.mit_moment:
            if x.g62:
                R = werte.kraft("N_Rd_stab", r"N_{Rd}", x.N * x.alpha)
                text = T("Klasse 4, ohne Moment, mit dem Versatz des wirksamen Schwerpunkts.")
            else:
                R = werte.kraft("N_K_Rd", r"N_{K,Rd}", -x.N_K_Rd)
                p.wert(R, titel=T("Der kleinere Knickwiderstand"), referenz=st.REFERENZ_KNICKEN)
                text = T("Klasse {x.klasse}, ohne Moment.", x=x)
            return Fallausgang(ausgang=Vergleich(N_Ed, R), begruendung=text)
        M = self.analyse.biegung.betrag(x.M["y"], x.M["z"])
        M_Ed = werte.moment("M_Ed", "M_{Ed}", M / 1e3)
        M_Rd = richtungswiderstand(p, werte, M_Ed, x.alpha)
        massgebend = (T("(62) und (63)") if x.g62 else
                      "(51)" if x.g51 is not None and x.alpha == x.g51.alpha else "(50)")
        if x.alpha_9 is not None and x.alpha == x.alpha_9:
            massgebend = T("Kippen nach (9)")
        begruendung = (T("Klasse {klasse}, massgebend {massgebend}, bei N_Ed = {N:.1f} kN.",
                         klasse=x.klasse, massgebend=massgebend, N=x.N / 1e3) if x.N
                       else T("Klasse {klasse}, massgebend {massgebend}.", klasse=x.klasse,
                              massgebend=massgebend))
        return Fallausgang(ausgang=Vergleich(M_Ed, M_Rd), begruendung=begruendung)


class _Herleitung:
    """Die Herleitung eines Falls -- Schritt fuer Schritt, mit den Werten, die sie teilen."""

    def __init__(self, p: Protokoll, e: Eingaben, werte: Zwischenwerte, sw: Stahlwerte,
                 stab: st.Stab, x: st.Ergebnis) -> None:
        self.p, self.e, self.werte, self.sw, self.stab, self.x = p, e, werte, sw, stab, x
        self.eine = len(stab.stahl.gruppen) == 1
        self.N = werte.kraft("N_betrag", r"|N_{Ed}|", abs(x.N), T("Druckkraft"))
        self.A: Wert = e["A"]
        self.N_Rd: Optional[Wert] = None
        self.M_Rd: Dict[Zugseite, Wert] = {}
        self.W: Dict[Zugseite, Wert] = {}
        self.N_cr: Dict[str, Wert] = {}
        self.L_K: Dict[str, Wert] = {}
        self.omega: Dict[str, Wert] = {}
        self.M_D: Optional[Wert] = None
        self.M_D_min: Optional[Wert] = None

    # -- Widerstaende -------------------------------------------------------------

    def seiten(self) -> List[Zugseite]:
        """Die Seiten, deren Biegewiderstand eine Gleichung braucht."""
        x = self.x
        achsen = ["y", "z"] if x.g51 is not None else [a for a in ("y", "z") if x.M[a]]
        seiten = [st.seite_von(a, x.M[a]) for a in achsen]
        for g in x.g62:
            faktor = g.alpha if g.alpha is not None and x.mit_moment else 0.0
            seiten += [_seite_der(gl, faktor) for gl in g.glieder]
        return list(dict.fromkeys(seiten))

    def widerstaende(self) -> None:
        p, x, werte, sw = self.p, self.x, self.werte, self.sw
        p.text(T("Widerstände in Klasse {x.klasse}: {wie}.", x=x, wie=_WIE[x.klasse]))
        if x.klasse == 4:
            if x.wirksam.druck:
                breiten(p, x.wirksam.druck, T("Mitwirkende Breiten bei Druck"))
            self.A = werte.flaeche("A_eff", "A_{eff}", x.wirksam.A_eff * 1e-6, T("Wirksame Fläche"))
        self.N_Rd = werte.kraft("N_Rd", "N_{Rd}", x.rd.N_druck, T("Druckwiderstand des "
                                                                  "Querschnitts"))
        referenz = REFERENZ_55 if x.klasse == 4 else REFERENZ_38
        if self.eine:
            vorlage, eingaben = sw.formel(0, "@X")
            p.formel(self.N_Rd, vorlage, {**eingaben, "X": self.A},
                     titel=T("Druckwiderstand des Querschnitts"), referenz=referenz,
                     name=NORMALKRAFT)
        else:
            p.wert(self.N_Rd, titel=T("Druckwiderstand des Querschnitts, je Baustahl mit seinem "
                                      "f_y"),
                   referenz=referenz)
        for seite in self.seiten():
            self._biegung(seite)

    def _biegung(self, seite: Zugseite) -> None:
        """Der Biegewiderstand zu einer Seite, nach der Klasse."""
        p, x, werte, sw, stahl = self.p, self.x, self.werte, self.sw, self.stab.stahl
        achse = seite.achse
        kurz = seite.value
        M_Rd = werte.moment(f"M_Rd_{kurz}", rf"M_{{{achse},Rd}}^{{{seite.zeichen}}}",
                            x.rd.M[seite] / 1e3, T("Biegewiderstand des Querschnitts"))
        self.M_Rd[seite] = M_Rd
        titel = T("Biegewiderstand, {seite}", seite=seite.beschriftung)
        if not self.eine:
            p.wert(M_Rd, titel=T("{titel}, {wie}, je Baustahl mit seinem f_y",
                                 titel=titel, wie=_WIE[x.klasse]))
            return
        n = normale(seite)
        if x.klasse <= 2:
            W_pl = stahl.plastisch(n, stahl.starr(sw.f).nulllinie(n))[0]
            self.W[seite] = werte.wert(f"W_pl_{kurz}", r"W_{pl}", Groesse.aus_si(W_pl * 1e-9, CM3),
                                       beschreibung=T("Plastisches Widerstandsmoment"))
            vorlage, eingaben = sw.formel(0, "@X")
            p.formel(M_Rd, vorlage, {**eingaben, "X": self.W[seite]}, titel=titel,
                     referenz=REFERENZ_40, name=PLASTISCH)
            return
        if x.klasse == 3:
            I, z, symbol = self.e[f"I_{achse}"], max(stahl.elastisch(n).abstaende), r"W_{el}"
        else:
            g = x.wirksam.biegung[seite]
            I = werte.wert(f"I_eff_{kurz}", r"I_{eff}", Groesse.aus_si(g.I * 1e-12, MIO_MM4),
                           beschreibung=T("Wirksames Trägheitsmoment"))
            z, symbol = g.abstand, r"W_{eff}"
        z_w = werte.laenge(f"z_{kurz}", "z", z * 1e-3, T("Weiteste Faser"))
        self.W[seite] = werte.wert(f"W_{kurz}", symbol,
                                   Groesse.aus_si(I.groesse.si / (z * 1e-3), CM3),
                                   beschreibung=T("Widerstandsmoment"))
        p.formel(self.W[seite], r"\frac{@I}{@z}", {"I": I, "z": z_w},
                 titel=T("Widerstandsmoment, {seite.beschriftung}", seite=seite),
                 name=WIDERSTANDSMOMENT)
        vorlage, eingaben = sw.formel(0, "@W")
        p.formel(M_Rd, vorlage, {**eingaben, "W": self.W[seite]}, titel=titel,
                 referenz=wd.REFERENZ_60 if x.klasse == 4 else wd.REFERENZ_54, name=ELASTISCH)

    # -- Knicken -------------------------------------------------------------------

    def knicken(self, achse: str) -> None:
        p, x, werte, sw = self.p, self.x, self.werte, self.sw
        k = x.knicken[achse]
        if k.gehalten:
            p.text(T("Um {achse}: gehalten, L_K,{achse} = 0 – kein Knicken um {achse}.",
                     achse=achse))
            return
        L = self.L_K[achse] = werte.laenge(f"L_K_{achse}", rf"L_{{K,{achse}}}", k.L_K * 1e-3,
                                           T("Knicklänge"))
        self.N_cr[achse] = werte.kraft(f"N_cr_{achse}", rf"N_{{cr,{achse}}}", k.N_cr,
                                       T("Ideale Knicklast"))
        ganz = T(", am ganzen Querschnitt") if x.klasse == 4 else ""
        p.formel(self.N_cr[achse], r"\frac{\pi^2 \cdot @E \cdot @I}{@L^2}",
                 {"E": sw.wert(0, "E_a"), "I": self.e[f"I_{achse}"], "L": L},
                 titel=T("Knicklast um {achse}{ganz}", achse=achse, ganz=ganz),
                 referenz="SIA 263:2013, 4.5.1.4", name="Knicklast nach Euler")
        lam = werte.zahl(f"lam_K_{achse}", rf"\bar{{\lambda}}_{{K,{achse}}}", k.lam,
                         T("Schlankheit beim Knicken"))
        if self.eine:
            p.formel(lam, r"\sqrt{\frac{@f_y \cdot @A}{@Ncr}}",
                     {"f_y": sw.wert(0, "f_y"), "A": self.A, "Ncr": self.N_cr[achse]},
                     titel=T("Schlankheit um {achse}", achse=achse),
                     referenz=st.REFERENZ_KLASSE_4 if x.klasse == 4 else "SIA 263:2013, 4.5.1.4",
                     name="Schlankheit beim Knicken")
        else:
            N_Rk = werte.kraft("N_Rk", r"N_{Rk}", x.rk.N_druck, "Σ f_y A")
            p.formel(lam, r"\sqrt{\frac{@NRk}{@Ncr}}", {"NRk": N_Rk, "Ncr": self.N_cr[achse]},
                     titel=T("Schlankheit um {achse}, mit Σ f_y A", achse=achse), referenz="SIA 263:2013, 4.5.1.4",
                     name="Schlankheit beim Knicken")
            p.annahme(T("Mit mehreren Baustählen λ̄_K = √(Σ f_y A/N_cr) – nach Vorgabe, nicht "
                        "nachgeschlagen."))
        alpha = werte.zahl(f"alpha_K_{achse}", rf"\alpha_{{K,{achse}}}", st.ALPHA_K[k.kurve],
                           T("Imperfektionsbeiwert der Knickspannungskurve"), stellen=2)
        p.wert(alpha, titel=T("Kurve {k.kurve}: {k.grund}", k=k),
               referenz=f"{st.REFERENZ_KURVE}; Tabelle 8")
        profil = self.stab.profil
        if (self.stab.kurven[achse] is st.Knickkurve.PROFIL and profil is not None
                and profil.form is RUNDROHR):
            p.annahme(T("Das Rundrohr gilt als warmgefertigt, Kurve a – nach Vorgabe, nicht "
                        "nachgeschlagen. Für ein kaltgefertigtes Kurve c wählen."))
        phi = werte.zahl(f"phi_K_{achse}", rf"\Phi_{{K,{achse}}}", k.phi, T("Beiwert beim Knicken"))
        chi = werte.zahl(f"chi_K_{achse}", rf"\chi_{{K,{achse}}}", k.chi,
                         T("Abminderung beim Knicken"))
        protokoll_abminderung(p, phi, chi, alpha, lam, st.LAMBDA_0_KNICKEN, wo=T("um {a}", a=achse),
                              referenz=st.REFERENZ_KNICKEN, name="Beiwert Φ beim Knicken")
        p.formel(werte.kraft(f"N_K_{achse}", rf"N_{{K,{achse},Rd}}", k.N_K_Rd,
                             T("Knickwiderstand")),
                 r"@chi \cdot @NRd", {"chi": chi, "NRd": self.N_Rd},
                 titel=T("Knickwiderstand um {achse}", achse=achse), referenz=st.REFERENZ_KNICKEN,
                 name="Knickwiderstand")
        if k.schlankheit > st.SCHLANKHEIT:
            p.hinweis(T("Schlankheit um {achse}: λ_K = L_K/i = {k.schlankheit:.0f}, über 200. Ein"
                        " Haupttragelement sollte in der Regel nicht so schlank sein, Verbände "
                        "und Nebentragelemente nicht über 250 ({st.REFERENZ_SCHLANKHEIT}).",
                        achse=achse, k=k, st=st))

    # -- Kippen --------------------------------------------------------------------

    def kippen(self) -> None:
        p, x, werte, sw = self.p, self.x, self.werte, self.sw
        k = x.kippen
        s = k.achse
        psi = x.fall.psi(s)
        p.text(T("Kippen um die starke Achse {s}, Kipplänge L_D = {x.fall.L_D:.2f} m. Anhang B "
                 "rechnet mit Gabellagern an den Enden des Felds und einer Last in der Stabachse.",
                 s=s, x=x))
        eta = werte.zahl("eta", r"\eta", k.eta, T("Beiwert der Momentenverteilung beim Kippen"))
        p.formel(eta, r"1.75 - 1.05 \cdot @psi + 0.3 \cdot @psi^2",
                 {"psi": werte.zahl("psi_D", r"\psi", max(psi, st.PSI_ETA_MIN),
                                    T("Verhältnis der Endmomente"), stellen=2)},
                 titel=T("Beiwert der Momentenverteilung"), referenz=st.REFERENZ_ETA,
                 name="Beiwert η der Momentenverteilung beim Kippen")
        if psi < st.PSI_ETA_MIN:
            p.annahme(T("ψ = {psi:.2f} liegt unter −0.5, wo (94) endet: η bleibt beim Wert für "
                        "−0.5 – nach Vorgabe, nicht nachgeschlagen.", psi=psi))
        i_g = self._druckgurt(k.gurt)
        L_D = werte.laenge("L_D", "L_{D}", x.fall.L_D, T("Kipplänge"))
        L_K = werte.laenge("L_K_D", "L_{K}", k.L_K * 1e-3, T("Reduzierte Kipplänge"))
        p.formel(L_K, r"\frac{@LD}{\sqrt{@eta}}", {"LD": L_D, "eta": eta},
                 titel=T("Reduzierte Kipplänge"), referenz="SIA 263:2013, Anhang B.5, (93)")
        # In Klasse 3 steht dasselbe W_el schon beim Biegewiderstand.
        W_el = self.W.get(k.seite) if x.klasse == 3 else None
        if W_el is None:
            W_el = werte.wert("W_el_D", r"W_{el}", Groesse.aus_si(k.W_el * 1e-9, CM3),
                              beschreibung=T("Elastisches Widerstandsmoment, ganzer Querschnitt"))
            p.wert(W_el, titel=T("Elastisches Widerstandsmoment um {s}, ganzer Querschnitt", s=s))
        s_v = werte.spannung("sigma_Dv", r"\sigma_{Dv}", k.sigma_Dv * 1e6,
                             T("Saint-Venant-Anteil der ideellen Kippspannung"), stellen=1)
        if x.klasse == 4:
            p.wert(s_v, titel=T("Ohne den Anteil nach Saint-Venant: der Querschnitt erfüllt "
                                "Klasse 3 nicht"), referenz="SIA 263:2013, Anhang B.4")
        else:
            p.formel(s_v, r"\frac{@eta \cdot \pi}{@LD \cdot @W} \cdot "
                          r"\sqrt{@G \cdot @K \cdot @E \cdot @I}",
                     {"eta": eta, "LD": L_D, "W": W_el, "G": sw.wert(0, "G_a"),
                      "K": self.e["I_T"], "E": sw.wert(0, "E_a"),
                      "I": self.e[f"I_{st.quer(s)}"]},
                     titel=T("Saint-Venant-Anteil, mit K = I_T"),
                     referenz="SIA 263:2013, Anhang B.4, (92)",
                     name="Saint-Venant-Anteil der Kippspannung")
        s_w = werte.spannung("sigma_Dw", r"\sigma_{Dw}", k.sigma_Dw * 1e6,
                             T("Wölbanteil der ideellen Kippspannung"), stellen=1)
        p.formel(s_w, r"\frac{\pi^2 \cdot @E}{\left(@LK / @i\right)^2}",
                 {"E": sw.wert(0, "E_a"), "LK": L_K, "i": i_g},
                 titel=T("Wölbanteil: Knickspannung des Druckgurts nach Euler"),
                 referenz="SIA 263:2013, Anhang B.5, (93)", name="Wölbanteil der Kippspannung")
        s_cr = werte.spannung("sigma_cr_D", r"\sigma_{cr,D}", k.sigma_cr * 1e6,
                              T("Ideelle Kippspannung"), stellen=1)
        p.formel(s_cr, r"\sqrt{@v^2 + @w^2}", {"v": s_v, "w": s_w},
                 titel=T("Ideelle Kippspannung"), referenz="SIA 263:2013, Anhang B.3, (91)")
        M_cr = werte.moment("M_cr", r"M_{cr}", k.M_cr / 1e3, T("Ideelles Kippmoment"))
        p.formel(M_cr, r"@W \cdot @s", {"W": W_el, "s": s_cr}, titel=T("Ideelles Kippmoment"),
                 referenz="SIA 263:2013, Anhang B.1, (90)")
        lam = werte.zahl("lam_D", r"\bar{\lambda}_{D}", k.lam, T("Schlankheit beim Kippen"))
        W = self.W.get(k.seite)
        if W is not None:
            p.formel(lam, r"\sqrt{\frac{@W \cdot @f_y}{@Mcr}}",
                     {"W": W, "f_y": sw.wert(0, "f_y"), "Mcr": M_cr},
                     titel=T("Schlankheit beim Kippen, W nach der Klasse"),
                     referenz=st.REFERENZ_KIPPEN, name="Schlankheit beim Kippen")
        else:
            M_Rk = werte.moment("M_Rk", r"M_{Rk}", k.M_Rk / 1e3, "Σ f_y W")
            p.formel(lam, r"\sqrt{\frac{@MRk}{@Mcr}}", {"MRk": M_Rk, "Mcr": M_cr},
                     titel=T("Schlankheit beim Kippen, mit Σ f_y W"), referenz=st.REFERENZ_KIPPEN,
                     name="Schlankheit beim Kippen")
        alpha = werte.zahl("alpha_D", r"\alpha_{D}", st.ALPHA_D_GEWALZT,
                           T("Imperfektionsbeiwert beim Kippen"), stellen=2)
        p.wert(alpha, titel=T("Imperfektionsbeiwert eines Walzprofils"), referenz=st.REFERENZ_KIPPEN)
        if self.stab.profil is not None and self.stab.profil.form.bauart is Bauart.KASTEN:
            p.annahme(T("Das Rohr kippt mit dem α_D der Walzprofile – nach Vorgabe, nicht "
                        "nachgeschlagen."))
        phi = werte.zahl("phi_D", r"\Phi_{D}", k.phi, T("Beiwert beim Kippen"))
        chi = werte.zahl("chi_D", r"\chi_{D}", k.chi, T("Abminderung beim Kippen"))
        protokoll_abminderung(p, phi, chi, alpha, lam, st.LAMBDA_0_KIPPEN, wo=T("beim Kippen"),
                              referenz=st.REFERENZ_KIPPEN, name="Beiwert Φ beim Kippen")
        self.M_D = werte.moment("M_D_Rd", r"M_{D,Rd}", k.M_D_Rd / 1e3, T("Kippwiderstand"))
        p.formel(self.M_D, r"@chi \cdot @MRd", {"chi": chi, "MRd": self.M_Rd[k.seite]},
                 titel=T("Kippwiderstand"), referenz=st.REFERENZ_KIPPEN, name="Kippwiderstand")
        if x.klasse == 4:
            p.annahme(T("In Klasse 4 zählt der ganze Druckgurt, obwohl Anhang B.5 nur die "
                        "mitwirkenden Teile zulässt: ohne die übrigen wäre sein Trägheitsradius "
                        "grösser – eine Vereinfachung auf der sicheren Seite."))
        m = x.kippen_min
        if m is not None:
            p.text(T("Zweiachsige Biegung: für (51) mit η = 1 – σ_cr,D = {m.sigma_cr:.1f} N/mm², "
                     "λ̄_D = {m.lam:.3f}, χ_D = {m.chi:.3f}.", m=m))
            self.M_D_min = werte.moment("M_D_Rd_min", r"M_{D,Rd,min}", m.M_D_Rd / 1e3,
                                        T("Kippwiderstand für konstantes Moment"))
            p.wert(self.M_D_min, titel=T("Kippwiderstand für konstantes Moment"),
                   referenz=st.REFERENZ_51)

    def _druckgurt(self, gurt: st.Druckgurt) -> Wert:
        """Der Druckgurt nach Figur 40 -- sein Traegheitsradius."""
        p, werte = self.p, self.werte
        stege = T("beider Stege") if gurt.stege == 2 else T("des Stegs")
        p.text(T("Druckgurt: der Flansch {gurt.b:.0f} × {gurt.t_f:.1f} mm und ein Drittel der "
                 "gedrückten Höhe {stege}, {drittel:.1f} × {gurt.t_w:.1f} mm.",
                 gurt=gurt, stege=stege, drittel=gurt.h_c / 3))
        p.annahme(T("Der Druckgurt ohne Ausrundungen, die gedrückte Steghöhe die Hälfte der Höhe "
                    "zwischen den Flanschen; im Rechteckrohr beide Stege – nach Vorgabe, nicht "
                    "nachgeschlagen.") if gurt.stege == 2 else
                  T("Der Druckgurt ohne Ausrundungen, die gedrückte Steghöhe die Hälfte der Höhe "
                    "zwischen den Flanschen – nach Vorgabe, nicht nachgeschlagen."))
        A_g = werte.flaeche("A_g", "A_{g}", gurt.A * 1e-6, T("Fläche des Druckgurts"))
        I_g = werte.wert("I_g", "I_{g}", Groesse.aus_si(gurt.I * 1e-12, MIO_MM4),
                         beschreibung=T("Trägheitsmoment des Druckgurts, quer zum Flansch"))
        p.wert(A_g, referenz=st.REFERENZ_DRUCKGURT)
        p.wert(I_g, referenz=st.REFERENZ_DRUCKGURT)
        i_g = werte.laenge("i_g", "i_{g}", gurt.i * 1e-3, T("Trägheitsradius des Druckgurts"))
        p.formel(i_g, r"\sqrt{\frac{@I}{@A}}", {"I": I_g, "A": A_g},
                 titel=T("Trägheitsradius des Druckgurts"), referenz=st.REFERENZ_DRUCKGURT,
                 name="Trägheitsradius")
        return i_g

    # -- Zusammenwirken -------------------------------------------------------------

    def _omega(self, achse: str) -> Wert:
        """``ω`` um ``achse`` -- beim ersten Mal mit seiner Formel."""
        if achse not in self.omega:
            psi = self.x.fall.psi(achse)
            self.omega[achse] = self.werte.zahl(f"omega_{achse}", rf"\omega_{{{achse}}}",
                                                st.omega(psi), T("Beiwert der Momentenverteilung"),
                                                stellen=2)
            protokoll_omega(self.p, self.omega[achse],
                            self.werte.zahl(f"psi_{achse}", rf"\psi_{{{achse}}}", psi,
                                            T("Verhältnis der Endmomente"), stellen=2), achse)
        return self.omega[achse]

    def gleichung_50(self) -> None:
        p, x = self.p, self.x
        p.ansatz(r"\frac{N_{Ed}}{N_{K,Rd}} + \frac{\omega_y}{1 - N_{Ed}/N_{cr,y}} \cdot "
                 r"\frac{M_{y,Ed}}{M_{y,Rd}} + \frac{\omega_z}{1 - N_{Ed}/N_{cr,z}} \cdot "
                 r"\frac{M_{z,Ed}}{M_{z,Rd}} \le 1",
                 titel=T("Druck und zweiachsige Biegung im Stab – N_K,Rd das kleinere, M_Rd um "
                         "die starke Achse M_D,Rd"), referenz=st.REFERENZ_50,
                 name="Druck und zweiachsige Biegung im Stab")
        if x.klasse == 3:
            p.text(T("Klasse 3: (50) mit den elastischen Widerständen (5.2.9)."))
        n = rf"\frac{{{fest(abs(x.N) / 1e3, 1)}}}{{{fest(x.N_K_Rd / 1e3, 1)}}}"
        if x.alpha_N is not None:
            p.gleichung(rf"{n} = {fest(x.n, 3)} > 1",
                        titel=T("Schon die Normalkraft allein trägt nicht"), referenz=st.REFERENZ_50)
            return
        teile = [n] if x.N else []
        for g in x.glieder:
            self._omega(g.achse)
            rest = "" if g.rest == 1.0 else rf"\frac{{1}}{{{fest(g.rest, 3)}}} \cdot "
            teile.append(rf"{fest(g.omega, 2)} \cdot {rest}\frac{{\lambda \cdot "
                         rf"{fest(abs(g.M_Ed) / 1e6, 1)}}}{{{fest(g.M_Rd / 1e6, 1)}}}")
        p.gleichung(rf"{' + '.join(teile)} = 1 \quad\Rightarrow\quad \lambda = "
                    rf"{fest(x.alpha_50, 3)}", titel=T("(50): wie weit die Momente wachsen dürfen"),
                    referenz=st.REFERENZ_50)
        if any(g.omega < 1.0 for g in x.glieder):
            p.hinweis(T("Mit ω < 1 gilt (50) im Stab; den Querschnitt am Stabende mit dem "
                        "grössten Moment weist die Tragsicherheit nach – dafür einen Lastfall mit"
                        " N_Ed und diesem Moment anlegen."))

    def _zweite_ordnung(self, achse: str) -> Tuple[str, Dict[str, Wert]]:
        """
        Der Faktor 1 − N/N_cr um ``achse`` mit seiner Eingabe -- leer, wo der
        Stab dort gehalten ist: N_cr geht gegen unendlich, der Faktor ist 1.
        """
        if achse not in self.N_cr:
            return "", {}
        return r" \cdot \left(1 - \frac{@N}{@Ncr}\right)", {"Ncr": self.N_cr[achse]}

    def gleichung_51(self) -> None:
        p, x, werte = self.p, self.x, self.werte
        g = x.g51
        s, w = g.s, g.w
        p.ansatz(r"\left(\frac{\omega_y M_{y,Ed}}{M_{y,red,Rd}}\right)^{\beta} + "
                 r"\left(\frac{\omega_z M_{z,Ed}}{M_{z,red,Rd}}\right)^{\beta} \le 1",
                 titel=T("Doppelsymmetrisches I, Knicken aus der Ebene und Kippen nicht "
                         "verhindert – y die starke Achse des Profils"), referenz=st.REFERENZ_51,
                 name="Druck und zweiachsige Biegung im doppelsymmetrischen I-Stab")
        beta = werte.zahl("beta", r"\beta", g.beta, T("Exponent der Interaktion"))
        p.formel(beta, r"\max\left(1;\ 0.4 + \frac{@N}{@NRd} + \frac{@b}{@h - @tf}\right)",
                 {"N": self.N, "NRd": self.N_Rd,
                  "b": werte.laenge("b", "b", g.b * 1e-3, T("Breite des Profils")),
                  "h": werte.laenge("h", "h", g.h * 1e-3, T("Höhe des Profils")),
                  "tf": werte.laenge("t_f", "t_f", g.t_f * 1e-3, T("Dicke des Flanschs"))},
                 titel=T("Exponent der Interaktion"), referenz=st.REFERENZ_51,
                 name="Exponent β der Interaktion")
        M_D = self.M_D if self.M_D is not None else self.M_Rd[st.seite_von(s, x.M[s])]
        faktor_s, ncr_s = self._zweite_ordnung(s)
        faktor_w, ncr_w = self._zweite_ordnung(w)
        N_K_min = werte.kraft("N_K_min", r"N_{K,Rd,min}", x.N_K_Rd, T("Kleinerer Knickwiderstand"))
        p.formel(werte.moment("M_s_red", rf"M_{{{s},red,Rd}}", g.M_s_red / 1e3,
                              T("Abgeminderter Widerstand um die starke Achse")),
                 r"\min\left(@MD \cdot \left(1 - \frac{@N}{@NK}\right)" + faktor_s
                 + r";\ @omega \cdot @MDe\right)",
                 {"MD": self.M_D_min or M_D, "N": self.N, "NK": N_K_min, **ncr_s,
                  "omega": self._omega(s), "MDe": M_D},
                 titel=T("Abgeminderter Widerstand um die starke Achse {s}", s=s),
                 referenz=st.REFERENZ_51, name="Abgeminderter Kippwiderstand im Stab")
        p.formel(werte.moment("M_w_red", rf"M_{{{w},red,Rd}}", g.M_w_red / 1e3,
                              T("Abgeminderter Widerstand um die schwache Achse")),
                 r"@MRd \cdot \left(1 - \frac{@N}{@NK}\right)" + faktor_w,
                 {"MRd": self.M_Rd[st.seite_von(w, x.M[w])], "N": self.N, "NK": N_K_min, **ncr_w},
                 titel=T("Abgeminderter Widerstand um die schwache Achse {w}", w=w),
                 referenz=st.REFERENZ_51,
                 name="Abgeminderter Biegewiderstand um die schwache Achse")
        if g.c:
            self._omega(w)
        teile = [rf"\left(\lambda \cdot {fest(t, 3)}\right)^{{{fest(g.beta, 3)}}}"
                 for t in (g.a, g.c) if t]
        p.gleichung(rf"{' + '.join(teile)} = 1 \quad\Rightarrow\quad \lambda = "
                    rf"{fest(g.alpha, 3)}",
                    titel=T("(51): wie weit die Momente wachsen dürfen – es gilt die günstigere "
                            "von (50) und (51)"), referenz=st.REFERENZ_51)

    def kippen_allein(self) -> None:
        x = self.x
        M = abs(x.M[x.kippen.achse])
        self.p.gleichung(rf"\lambda \cdot {fest(M / 1e6, 1)} = {fest(x.kippen.M_D_Rd / 1e6, 1)} "
                         rf"\quad\Rightarrow\quad \lambda = {fest(x.alpha_9, 3)}",
                         titel=T("Kippen allein nach (9): M_Ed ≤ M_D,Rd"), referenz=st.REFERENZ_KIPPEN)

    def gleichungen_62(self) -> None:
        p, x, werte = self.p, self.x, self.werte
        p.ansatz(r"\frac{N_{Ed}}{A_{eff}} + \frac{1}{1 - N_{Ed}/N_{cr,y}} \cdot "
                 r"\frac{M_{y,Ed} + N_{Ed}\,(e_{z} + w_{0,y})}{W_{y,eff}} + "
                 r"\frac{M_{z,Ed} + N_{Ed}\,(e_{y} + w_{0,z})}{W_{z,eff}} \le "
                 r"\frac{f_y}{\gamma_{M1}}",
                 titel=T("Klasse 4, (62) – in (63) steht der Faktor beim Glied um z"),
                 referenz=st.REFERENZ_62, name="Druck und Biegung am wirksamen Querschnitt im Stab")
        for achse, e_N in zip(("y", "z"), x.versatz):
            if abs(e_N) > st.VERSATZ:
                p.wert(werte.laenge(f"e_N{achse}", f"e_{{N,{achse}}}", e_N * 1e-3,
                                    T("Versatz des wirksamen Schwerpunkts")),
                       titel=T("Verschiebung des wirksamen Schwerpunkts in {achse}, bei Druck",
                               achse=achse))
        for achse in ("y", "z"):
            k = x.knicken[achse]
            if k.gehalten:
                continue
            p.formel(werte.laenge(f"w_0_{achse}", rf"w_{{0,{achse}}}", x.w_0[achse] * 1e-3,
                                  T("Ersatzimperfektion")),
                     r"\frac{@L}{@k}",
                     {"L": self.L_K[achse],
                      "k": werte.zahl(f"k_w0_{achse}", rf"k_{{{achse}}}", st.W0_NENNER[k.kurve],
                                      T("Nenner der Ersatzimperfektion"), stellen=0)},
                     titel=T("Ersatzimperfektion um {achse}, Kurve {k.kurve}, Spalte EE",
                             achse=achse, k=k),
                     referenz="SIA 263:2013, 4.2.3.2, Figur 3", name="Ersatzimperfektion des Stabs")
        p.annahme(T("Die Stablänge in Figur 3 ist die Knicklänge; χ_D mindert in (62) und (63) "
                    "den Widerstand um die starke Achse – nach Vorgabe, nicht nachgeschlagen."))
        n = rf"\frac{{{fest(abs(x.N) / 1e3, 1)}}}{{{fest(x.rd.N_druck / 1e3, 1)}}}"
        for g in x.g62:
            nummer = "(62)" if g.verstaerkt == "y" else "(63)"
            faktor = T("Widerstand um {g.verstaerkt} mal 1 − N_Ed/N_cr,{g.verstaerkt}", g=g)
            if g.alpha is None:
                p.text(T("{nummer}, {faktor}: schon die Normalkraft allein trägt nicht – sie "
                         "dürfte das {g.alpha_N:.3f}-fache sein.",
                         nummer=nummer, faktor=faktor, g=g))
                continue
            links = " + ".join([n] + [t for t in (glied_text(gl, g.alpha if x.mit_moment else 0.0,
                                                             x.mit_moment)
                                                  for gl in g.glieder) if t])
            if x.mit_moment:
                p.gleichung(rf"{links} = 1 \quad\Rightarrow\quad \lambda = {fest(g.alpha, 3)}",
                            titel=T("{nummer}, {faktor}: wie weit die Momente wachsen dürfen",
                                    nummer=nummer, faktor=faktor),
                            referenz=st.REFERENZ_62)
            else:
                p.gleichung(rf"{links} = {fest(wd.nutzung(g.n, g.glieder, 0.0), 3)}",
                            titel=T("{nummer}, {faktor}: ohne Moment – die Normalkraft dürfte das"
                                    " {g.alpha:.3f}-fache sein", nummer=nummer, faktor=faktor, g=g), referenz=st.REFERENZ_62)
