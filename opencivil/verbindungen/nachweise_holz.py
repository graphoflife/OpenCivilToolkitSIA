"""
opencivil/verbindungen/nachweise_holz.py -- die Nachweise am Holz einer Verbindung (SIA 265:2012).

VERANTWORTUNG:
Je Frage ein Nachweis mit einem Erfüllungsgrad je Kombination, wie im
Stahlbau (:mod:`.nachweise`):

- die Stabdübel oder Bolzen, zusammen «Stifte»: je Stift seine Kraft gegen
  seinen Widerstand, (88);
- das Holz im Anschluss: der Restquerschnitt unter N und M, (6), (14), (21)
  und (22), seine Schubspannung, (23), und der Block, der unter Zug ausreisst;
- der Querzug: was die Stifte quer zur Faser abreissen wollen, (140).

Die Bemessungswerte der Norm gelten für die Feuchteklasse 1 ohne stossartige
Einwirkung: jeder Widerstand bekommt η = η_w · η_t.

NACH VORGABE, NICHT NACHGESCHLAGEN:
Die Norm nennt für den Block keine Formel. Er hält mit dem Grösseren aus dem
Zug hinter der hintersten Spalte und dem Abscheren seiner beiden Flanken; die
Flanken zählen mit den Werten von (26) und (27) und erst ab 150 mm Länge.
Das Moment zählt nicht mit. Beim Querzug braucht es ab a/h = 0.7 nichts:
darunter verlangt der Anhang eine Verstärkung, einen Widerstand des Holzes
ohne sie nennt die Ausgabe 2012 nicht.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

import math
from typing import Any, Callable, List, Optional, Sequence, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import CM3, GRAD, Groesse, glatt, groesstes
from opencivil.core.nachweis import NICHT_FUEHRBAR, UNBESCHRAENKT, VERFEHLT, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle, satzanfang
from opencivil.core.wert import Wert
from opencivil.holzbau import gleichungen as gl
from opencivil.material.holz import zugglied_grund
from opencivil.nachweis.qa_holz_werte import beiwert
from opencivil.verbindungen.bausteine import Holzanschluss, Stiftanschluss, kraftrichtung
from opencivil.verbindungen.gruppe import Schnittkraefte, Schraubenkraft
from opencivil.verbindungen.mittel import querdruck
from opencivil.verbindungen.mittel.stabduebel import (
    Lochwand, Stifttrag, Wandwerte, stifttrag_schreiben,
)
from opencivil.verbindungen.nachweise import (
    NICHTS, OHNE, Ausnuetzung, Verbindungsnachweis, massgebend, momentstellen,
    schraubenkraft_schreiben, summe, wirkt,
)

REFERENZ_NETTO = "SIA 265:2012, 6.1.1.8"
REFERENZ_EINSEITIG = "SIA 265:2012, 6.1.1.10"
REFERENZ_FLANKE = {False: "SIA 265:2012, 4.2.6, (26)", True: "SIA 265:2012, 4.2.6, (27)"}
REFERENZ_QUERZUG = "SIA 265:2012, Anhang D.2, (140)"

#: Der Anteil von f_v,d an einer Flanke: Vollholz, Brettschichtholz.
FLANKE = {False: 0.6, True: 0.8}

#: Eine kürzere Flanke zählt nicht, m.
FLANKE_AB = 0.150

#: Ab diesem Verhältnis a/h braucht der Querzug keine Verstärkung.
OHNE_VERSTAERKUNG_AB = 0.7


def stifttrag(stifte: Stiftanschluss, rho_k: Callable[[str], float], k: Schraubenkraft
              ) -> Stifttrag:
    """Was der Stift ``k`` trägt, unter dem Winkel seiner Kraft -- ``rho_k`` je Rolle eines Holzes."""
    return stifte.lagen.trag(stifte.stift, stifte.lagen, tuple(
        Lochwand(stifte.stift.groesse.d, rho_k(h.rolle), h.laubholz, *h.reihe[:2], h.zur_faser(k))
        for h in stifte.hoelzer))


def rohdichte(e: Eingaben) -> Callable[[str], float]:
    """Je Rolle eines Holzes seine charakteristische Rohdichte, kg/m³."""
    return lambda rolle: e.g(f"rho_k_{rolle}").si


class Holznachweis(Verbindungsnachweis):
    """Ein Nachweis am Holz: er liest die Kräfte aller Stifte zusammen."""

    def vorweg(self, e: Eingaben, p: Protokoll, b: Any) -> None:
        """Nichts: das Holz bekommt alles, nicht den Teil eines Blechs."""

    def ein_teil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Any, teil: Any,
                 vorweg: Any) -> Fallausgang:
        s = b.wirkungen[teil.kennung].holz
        if not wirkt(s):
            return OHNE
        return self.in_allen(e, p, w, b.bausteine.stifte, s, teil.stossartig)

    def in_allen(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, stifte: Stiftanschluss,
                 s: Schnittkraefte, stossartig: bool) -> Fallausgang:
        """Jedes Holz für sich; es zählt, wo es am wenigsten aufgeht."""
        heraus = []
        for holz in self.hoelzer(stifte):
            if holz.ort:
                p.titel(satzanfang(holz.ort), ebene=4)
            heraus.append((holz.ort, self.im_holz(
                e, p, Zwischenwerte(f"{w.basis}.{holz.rolle}"), holz, holz.kraefte(s), stossartig)))
        return schlechtester(heraus)

    @staticmethod
    def hoelzer(stifte: Stiftanschluss) -> Sequence[Holzanschluss]:
        """Welche Hölzer er prüft."""
        return stifte.hoelzer

    def im_holz(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss,
                s: Schnittkraefte, stossartig: bool) -> Fallausgang:
        raise NotImplementedError


def schlechtester(je_holz: Sequence[Tuple[str, Fallausgang]]) -> Fallausgang:
    """Von mehreren Hölzern das, wo es am wenigsten aufgeht, mit seinem Ort im Satz."""
    ort, fall = min(je_holz, key=lambda x: _rang(x[1]))
    if not ort or fall.ausgang is UNBESCHRAENKT:
        return fall
    return Fallausgang(ausgang=fall.ausgang,
                       begruendung=T("{wo}: {grund}", wo=satzanfang(ort), grund=fall.begruendung))


def _rang(fall: Fallausgang) -> Tuple[int, float]:
    """Zuerst, was nicht aufgeht, dann was offen bleibt, dann der kleinste Erfüllungsgrad."""
    if isinstance(fall.ausgang, Vergleich):
        return (0 if fall.ausgang.grad < 1.0 else 2), glatt(fall.ausgang.grad)
    return {VERFEHLT: (0, 0.0), NICHT_FUEHRBAR: (1, 0.0)}.get(fall.ausgang, (3, 0.0))


class Stabduebeltrag(Holznachweis):
    """Jeder Stift mit seiner Kraft und dem Widerstand unter ihrem Winkel."""

    THEMA = T("Stabdübel im Holz")
    ART = "Fh"
    FELD = "stabduebel"

    MEISTE = T("Kraft des am stärksten ausgenützten Stifts")
    BEDINGUNG = T("Kraft gegen Widerstand eines Stifts")

    def in_allen(self, e, p, w, stifte, s, stossartig) -> Fallausgang:
        """Ein Stift geht durch alle Hölzer: sie zählen zusammen."""
        belastet = [(k, stifttrag(stifte, rohdichte(e), k)) for k in stifte.bild.kraefte(s)
                    if k.F > NICHTS]
        # Unter gleich ausgenützten der weiter aussen: dort zählen sich N, V und M zusammen.
        k, trag = max(belastet, key=lambda x: (glatt(x[0].F / x[1].R, 9), glatt(x[0].F, 9)))
        if any(t.ohne_formel for _, t in belastet):
            lagen = stifte.lagen
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Für diese Teilung gibt die Norm keine Formel: das Mittelholz ist {v:.1f}-mal so "
                "dick wie das Seitenholz. Es braucht das 2- bis 2.8-Fache – oder überall "
                "mindestens {voll:.0f} mm.", v=lagen.t_2 / lagen.t_1,
                voll=math.ceil(max(t.t_voll for _, t in belastet))))
        F_x, F_z = schraubenkraft_schreiben(p, w, stifte.bild, s, k, referenz="nach Vorgabe")
        F = w.kraft("F_Ed", "F_{Ed}", k.F, stellen=2)
        p.formel(F, r"\sqrt{\left(@x\right)^{2} + \left(@z\right)^{2}}", {"x": F_x, "z": F_z},
                 titel=self.MEISTE,
                 name="Kraft einer Schraube")
        winkel = self._winkel(e, p, w, stifte, k, F_x, F_z)
        eta = beiwert(p, w, e["eta_w"], stossartig)
        R = self.widerstand(e, p, w, trag, eta, [
            Wandwerte(e[f"rho_k_{h.rolle}"], e[h.reihe[2]] if wand.n > 1 else None, h.ort, alpha)
            for h, wand, alpha in zip(stifte.hoelzer, trag.waende, winkel)])
        v = Vergleich(F, R)
        v.bedingung(p, self.BEDINGUNG)
        return Fallausgang(ausgang=v, begruendung=self.grund(trag))

    @staticmethod
    def widerstand(e: Eingaben, p: Protokoll, w: Zwischenwerte, trag: Any, eta: Wert,
                   werte: Sequence[Wandwerte]) -> Wert:
        """Was der Stift trägt, mit seiner Herleitung."""
        return stifttrag_schreiben(p, w, trag, d=e["d"], f_uk=e["f_uk"], eta=eta, werte=werte)

    @staticmethod
    def grund(trag: Any) -> str:
        """Wie er versagt, als Satz."""
        return (T("Der Stift biegt sich, bevor das Holz bricht.") if trag.duktil
                else T("Das Holz ist dünn: es bricht, bevor sich der Stift biegt."))

    @staticmethod
    def _winkel(e: Eingaben, p: Protokoll, w: Zwischenwerte, stifte: Stiftanschluss,
                k: Schraubenkraft, F_x: Wert, F_z: Wert) -> List[Wert]:
        """Je Holz den Winkel der Kraft zu seiner Faser -- in einem, das durchläuft, einen eigenen."""
        kreuzt = any(h.laeuft_durch for h in stifte.hoelzer)
        ende = Holzanschluss.zur_faser(next(h for h in stifte.hoelzer if not h.laeuft_durch), k)
        alpha = w.wert("alpha", r"\alpha_1" if kreuzt else r"\alpha", Groesse(ende, GRAD), 1)
        if 0.0 < ende < 90.0:
            p.formel(alpha, r"\arctan\frac{@z}{@x}", {"z": F_z, "x": F_x},
                     titel=T("Winkel der Kraft zur Faser"), name="Winkel zwischen Kraft und Faser")
        heraus = []
        for h in stifte.hoelzer:
            if not h.laeuft_durch:
                heraus.append(alpha)
                continue
            phi = w.wert("phi", r"\varphi", Groesse(kraftrichtung(k), GRAD), 1)
            p.wert(phi, titel=T("Richtung der Kraft, vom Stab aus nach oben gedreht"))
            zweiter = w.wert("alpha_2", r"\alpha_2", Groesse(h.zur_faser(k), GRAD), 1)
            p.formel(zweiter, r"\min\left(\left|@g - @p\right|;\ 180^{\circ} - \left|@g - @p\right|\right)",
                     {"g": e["gamma"], "p": phi}, titel=T("Ihr Winkel zur Faser des zweiten Holzes"),
                     name="Winkel zwischen Kraft und Faser im zweiten Holz")
            heraus.append(zweiter)
        return heraus


class Bolzentrag(Stabduebeltrag):
    """Dasselbe mit Bolzen: sie tragen wie Stabdübel (SIA 265:2012, 6.3.1.2)."""

    THEMA = T("Bolzen im Holz")


class HolzImAnschluss(Holznachweis):
    """Der Querschnitt ohne Schlitze und Löcher, und der Block, der ausreisst."""

    THEMA = T("Holz im Anschluss")
    ART = "Hn"
    FELD = "holz"

    @staticmethod
    def hoelzer(stifte):
        """Nur, was hier endet: ein durchlaufendes Holz hat eigene Kräfte, die niemand nennt."""
        return [h for h in stifte.hoelzer if not h.laeuft_durch]

    def im_holz(self, e, p, w, holz, s, stossartig) -> Fallausgang:
        verboten = zugglied_grund(self.bauteil.stoffe[holz.rolle]) if s.N > NICHTS else ""
        if verboten:
            p.warnung(verboten)
            return Fallausgang(ausgang=VERFEHLT, begruendung=verboten)
        eta = beiwert(p, w, e["eta_w"], stossartig)
        A = self._querschnitt(e, p, w, holz)
        orte = [self._normalspannung(e, p, w, holz, s, eta, A), self._schub(e, p, w, holz, s, eta, A)]
        if s.N > NICHTS:
            block = self._block(e, p, w, holz, s, eta)
            if block is None:
                return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                    "Bis zum Hirnholz sind es nur {ist:.0f} mm: eine Scherfläche zählt erst ab "
                    "{ab:.0f} mm ({stelle}). Mehr Spalten oder ein grösserer Abstand a_3 helfen.",
                    ist=(holz.a_3 + holz.bild.breite) * 1e3, ab=FLANKE_AB * 1e3,
                    stelle=normstelle(REFERENZ_FLANKE[holz.brettschicht])))
            orte.append(block)
        return massgebend([o for o in orte if o is not None])

    @staticmethod
    def _querschnitt(e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss) -> Wert:
        """Was vom Querschnitt neben Schlitzen und Löchern bleibt."""
        A, t = w.flaeche("A_net", "A_{net}", holz.A_net), HolzImAnschluss._dicke(w, holz)
        if not holz.stift.d_holz:
            p.formel(A, r"@t \cdot @h", {"t": t, "h": e["h"]},
                     titel=T("Querschnitt: Nägel bis 5 mm ohne Vorbohrung schwächen ihn nicht"),
                     referenz=REFERENZ_NETTO, name="Querschnitt eines genagelten Holzes")
            return A
        p.formel(A, r"@t \cdot \left(@h - @n \cdot @d\right)",
                 {"t": t, "h": e["h"], "n": e["reihen"], "d": HolzImAnschluss._loch(e, w, holz)},
                 titel=(T("Restquerschnitt, ohne Schlitze und Löcher")
                        if holz.geschlitzt else
                        T("Restquerschnitt, ohne die Löcher")), referenz=REFERENZ_NETTO,
                 name="Restquerschnitt eines Holzes mit Schlitzblechen")
        return A

    @staticmethod
    def _dicke(w: Zwischenwerte, holz: Holzanschluss) -> Wert:
        return w.laenge("t_h", r"\Sigma t" if holz.geschlitzt else "b", holz.dicke)

    @staticmethod
    def _loch(e: Eingaben, w: Zwischenwerte, holz: Holzanschluss) -> Wert:
        """Der Durchmesser eines Lochs: bei Stabdübeln ihr eigener."""
        d = holz.stift.d_holz
        return e["d"] if d == holz.stift.d else w.laenge("d_0", "d_0", d, stellen=0)

    @staticmethod
    def _normalspannung(e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss,
                        s: Schnittkraefte, eta: Wert, A: Wert) -> Optional[Ausnuetzung]:
        """N und M im Restquerschnitt, an der Spalte, wo sie ihn am meisten ausnützen."""
        f_N = e[f"f_t_0_d_{holz.rolle}" if s.N > 0.0 else f"f_c_0_d_{holz.rolle}"]
        f_m, z_s, W_si = e[f"f_m_d_{holz.rolle}"], holz.schwerpunkt, holz.W_net

        def spannung(k: Schnittkraefte) -> float:
            return (abs(k.N) / (holz.A_net * f_N.groesse.si)
                    + abs(k.M + k.N * z_s) / (W_si * f_m.groesse.si)
                    + abs(k.N) * holz.ausmitte / (holz.W_quer * f_m.groesse.si))

        k = groesstes(holz.schnitte(s), spannung)
        N = w.kraft("N_h", "N_{Ed}", abs(k.N))
        M_si = abs(k.M + k.N * z_s)
        M = w.moment("M_h", "M_{Ed}", M_si, stellen=momentstellen(M_si))
        biegt, zieht = M.groesse.si > 1e-3, N.groesse.si > NICHTS
        if not biegt and not zieht:
            return None
        zug = s.N > 0.0
        gleichung = {(True, False): "(6)" if zug else "(10)", (False, True): "(14)",
                     (True, True): "(21)" if zug else "(22)"}[
                         zieht, biegt or (zieht and holz.ausmitte > 0.0)]
        referenz = gl.REFERENZEN[gleichung]
        paare: List[Tuple[Wert, Wert]] = []
        if zieht:
            N_Rd = w.kraft("N_Rd", "N_{Rd}", eta.groesse.si * f_N.groesse.si * holz.A_net)
            p.formel(N_Rd, r"@e \cdot @f \cdot @A", {"e": eta, "f": f_N, "A": A},
                     titel=(T("Zugwiderstand des Restquerschnitts") if zug
                            else T("Druckwiderstand des Restquerschnitts, ohne Knicken")),
                     referenz=referenz, name="Normalkraftwiderstand eines Restquerschnitts aus Holz")
            paare.append((N, N_Rd))
        if biegt:
            W = w.wert("W_net", "W_{net}", Groesse.aus_si(W_si, CM3), 1)
            p.wert(W, titel=T("Widerstandsmoment des Restquerschnitts, an der weitesten Faser"),
                   referenz=REFERENZ_NETTO)
            p.wert(M, titel=T("Moment im Holz, um den Schwerpunkt des Restquerschnitts"))
            M_Rd = w.moment("M_Rd", "M_{Rd}", eta.groesse.si * f_m.groesse.si * W_si, stellen=2)
            p.formel(M_Rd, r"@e \cdot @f \cdot @W", {"e": eta, "f": f_m, "W": W},
                     titel=T("Biegewiderstand des Restquerschnitts"), referenz=referenz,
                     name="Biegewiderstand eines Restquerschnitts aus Holz")
            paare.append((M, M_Rd))
        if zieht and holz.ausmitte:
            paare.append(HolzImAnschluss._ausmitte(p, w, holz, N, f_m, eta, A))
        ort = T("der Restquerschnitt unter N und M")
        if gleichung != "(22)" or len(paare) > 2 or holz.ausmitte:
            v = summe(p, w, "net", paare)
            return None if v is None else Ausnuetzung(ort, v)
        grad = w.zahl("eta_net", r"\eta_{net}", (N.groesse.si / N_Rd.groesse.si) ** 2
                      + M.groesse.si / M_Rd.groesse.si)
        p.formel(grad, r"\left(\frac{@N}{@R}\right)^{2} + \frac{@M}{@W}",
                 {"N": N, "R": N_Rd, "M": M, "W": M_Rd}, titel=T("Druck und Biegung zusammen"),
                 referenz=referenz, name="Druck und Biegung im Restquerschnitt aus Holz")
        return Ausnuetzung(ort, Vergleich(grad, w.zahl("eins", "1", 1.0, stellen=0)))

    @staticmethod
    def _ausmitte(p: Protokoll, w: Zwischenwerte, holz: Holzanschluss, N: Wert, f_m: Wert,
                  eta: Wert, A: Wert) -> Tuple[Wert, Wert]:
        """Die Stifte drücken an einer Seite auf das Holz, nicht in seiner Achse: das biegt es quer."""
        M = w.moment("M_q", "M_{q,Ed}", N.groesse.si * holz.ausmitte, stellen=2)
        b = HolzImAnschluss._dicke(w, holz)
        p.formel(M, r"@N \cdot \frac{@b}{2}", {"N": N, "b": b},
                 titel=T("Die Kraft greift an der Fuge an: das biegt das Holz quer"),
                 referenz=REFERENZ_EINSEITIG, name="Quermoment in einer Lasche")
        M_Rd = w.moment("M_q_Rd", "M_{q,Rd}", eta.groesse.si * f_m.groesse.si * holz.W_quer, stellen=2)
        p.formel(M_Rd, r"@e \cdot @f \cdot \frac{@b \cdot @A}{6}", {"e": eta, "f": f_m, "b": b, "A": A},
                 titel=T("Biegewiderstand des Restquerschnitts quer"), referenz=REFERENZ_NETTO,
                 name="Biegewiderstand einer Lasche quer")
        return M, M_Rd

    @staticmethod
    def _schub(e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss,
               s: Schnittkraefte, eta: Wert, A: Wert) -> Optional[Ausnuetzung]:
        """Die grösste Querkraft zwischen den Spalten: das Moment macht sie grösser als V."""
        V_si = max(abs(k.V) for k in holz.schnitte(s))
        if V_si <= NICHTS:
            return None
        V, f = w.kraft("V_h", "V_{Ed}", V_si), e[f"f_v_d_{holz.rolle}"]
        p.wert(V, titel=T("Grösste Querkraft im Holz, zwischen den Stiften"))
        V_Rd = w.kraft("V_Rd", "V_{Rd}", eta.groesse.si * f.groesse.si * holz.A_net / 1.5)
        p.formel(V_Rd, r"\frac{@e \cdot @f \cdot @A}{1.5}", {"e": eta, "f": f, "A": A},
                 titel=T("Schubwiderstand des Restquerschnitts"), referenz=gl.REFERENZ_23,
                 name="Schubwiderstand eines Restquerschnitts aus Holz")
        return Ausnuetzung(T("der Restquerschnitt unter V"), Vergleich(V, V_Rd))

    def _block(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, holz: Holzanschluss,
               s: Schnittkraefte, eta: Wert) -> Optional[Ausnuetzung]:
        """Der Block zwischen den äussersten Reihen, bis zum Hirnholz -- ``None``: nichts hält ihn."""
        bild, dicke = holz.bild, self._dicke(w, holz)
        widerstaende = []
        if bild.reihen > 1:
            f = e[f"f_t_0_d_{holz.rolle}"]
            R = w.kraft("R_t", "R_{t,d}", eta.groesse.si * f.groesse.si * holz.dicke
                        * (bild.reihen - 1) * (bild.p_1 - holz.stift.d_holz))
            p.formel(R, r"@e \cdot @f \cdot @t \cdot \left(@n - 1\right) \cdot \left(@a - @d\right)",
                     {"e": eta, "f": f, "t": dicke, "n": e["reihen"], "a": e["a_2"],
                      "d": self._loch(e, w, holz)},
                     titel=T("Der Block hält hinten auf Zug, zwischen den Reihen"),
                     referenz="nach Vorgabe", name="Ausreissen aus dem Holz, auf Zug")
            widerstaende.append(R)
        laenge = holz.a_3 + bild.breite
        if laenge >= FLANKE_AB - 1e-9:
            f, k = e[f"f_v_d_{holz.rolle}"], FLANKE[holz.brettschicht]
            l = w.laenge("l_f", "l", laenge, stellen=0)
            R = w.kraft("R_v", "R_{v,d}",
                        eta.groesse.si * 2.0 * k * f.groesse.si * holz.dicke * laenge)
            p.formel(R, rf"@e \cdot 2 \cdot {k} \cdot @f \cdot @t \cdot @l",
                     {"e": eta, "f": f, "t": dicke, "l": l},
                     titel=T("Oder an seinen beiden Flanken auf Abscheren, bis zum Hirnholz"),
                     referenz=REFERENZ_FLANKE[holz.brettschicht],
                     name=("Ausreissen aus Brettschichtholz, auf Abscheren" if holz.brettschicht
                           else "Ausreissen aus Vollholz, auf Abscheren"))
            widerstaende.append(R)
        if not widerstaende:
            return None
        N = w.kraft("N_b", "N_{Ed}", s.N)
        return Ausnuetzung(T("der Block mit den Stiften, der ausreisst"),
                           Vergleich(N, groesstes(widerstaende, lambda r: r.groesse.si)))


class Querzug(Holznachweis):
    """Was die Stifte quer zur Faser vom Rest des Holzes abreissen wollen."""

    THEMA = T("Querzug im Holz")
    ART = "Ft90"
    FELD = "querzug"

    def im_holz(self, e, p, w, holz, s, stossartig) -> Fallausgang:
        kraefte = holz.stiftkraefte(s)
        oberster, unterster = max(k.z for k in kraefte), min(k.z for k in kraefte)
        oben, unten, hoch = holz.h / 2.0 - oberster, holz.h / 2.0 + unterster, oberster - unterster
        # Drückt der Träger die Stifte nach unten, ziehen sie das Holz nach oben: der obere
        # Rand ist beansprucht, und a reicht von ihm bis zur untersten Reihe.
        return queranschluss(p, w, e[holz.hoehe], [
            (sum(-k.F_z for k in kraefte if k.F_z < 0.0), oben + hoch),
            (sum(k.F_z for k in kraefte if k.F_z > 0.0), unten + hoch)],
            e["R_90"] if holz.verstaerkt else None)


def queranschluss(p: Protokoll, w: Zwischenwerte, h: Wert, richtungen: Sequence[Tuple[float, float]],
                  verstaerkung: Optional[Wert]) -> Fallausgang:
    """
    Der Querzug in einem Holz der Höhe ``h``: je Richtung die Kraft, die das
    Verbindungsmittel quer zur Faser bringt, und a, sein grösster Abstand vom
    beanspruchten Rand -- ``verstaerkung`` der Widerstand quer zur Faser.
    """
    wirksam = [(F, a) for F, a in richtungen if F > NICHTS]
    if not wirksam:
        return OHNE
    h_si = h.groesse.si

    def zug(F: float, a: float) -> float:
        v = a / h_si
        return F * (1.0 - 3.0 * v ** 2 + 2.0 * v ** 3) if v < OHNE_VERSTAERKUNG_AB else 0.0

    F_si, a_si = max(wirksam, key=lambda x: (glatt(zug(*x)), -x[1]))
    a = w.laenge("a", "a", a_si, stellen=0)
    v = w.zahl("a_h", "a/h", a_si / h_si, stellen=3)
    p.wert(a, titel=T("Vom beanspruchten Rand bis zum entferntesten Verbindungsmittel"),
           referenz=REFERENZ_QUERZUG)
    p.formel(v, r"\frac{@a}{@h}", {"a": a, "h": h}, titel=T("Anteil an der Höhe"),
             name="Lage eines Queranschlusses in der Höhe")
    if a_si / h_si >= OHNE_VERSTAERKUNG_AB:
        p.annahme(T("Ab a/h = 0.7 braucht es keine Verstärkung gegen Querzug (nach Vorgabe, aus "
                    "dem Anhang D.2 geschlossen)."))
        return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T(
            "Der Anschluss reicht über {anteil:.0f} % der Höhe: ab 70 % braucht es keine "
            "Verstärkung.", anteil=100.0 * a_si / h_si))
    F = w.kraft("F_90", "F_{90,Ed}", F_si)
    p.wert(F, titel=T("Was der Anschluss quer zur Faser bringt"))
    F_t = w.kraft("F_t", "F_{t,90,Ed}", zug(F_si, a_si), stellen=2)
    p.formel(F_t, r"\left(1 - 3 \cdot \left(@v\right)^{2} + 2 \cdot \left(@v\right)^{3}\right) "
                  r"\cdot @F", {"v": v, "F": F}, titel=T("Davon reisst das Holz auf"),
             referenz=REFERENZ_QUERZUG, name="Querzug an einem Queranschluss")
    if verstaerkung is None:
        return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
            "Der Anschluss reisst das Holz mit {F:.1f} kN quer zur Faser auf. Die SIA 265 von "
            "2012 verlangt hier eine Verstärkung, etwa mit Vollgewindeschrauben.",
            F=F_t.groesse.si / 1e3))
    vergleich = Vergleich(F_t, verstaerkung)
    vergleich.bedingung(p, T("Querzug gegen die Verstärkung"))
    return Fallausgang(ausgang=vergleich, begruendung=T(
        "Die Verstärkung nimmt den Querzug allein auf."))


def kontaktfuge(e: Eingaben, p: Protokoll, w: Zwischenwerte, N: Wert, flaeche: Tuple[float, float],
                rolle: str, stossartig: bool) -> Fallausgang:
    """Der Druck ``N`` einer Stirn auf der ``flaeche`` b × h gegen ein Holz, quer zu dessen Faser."""
    eta = beiwert(p, w, e["eta_w"], stossartig)
    b, h = flaeche
    R = w.kraft("R_90", "R_{c,90,d}", eta.groesse.si * e.g(f"f_c_90_d_{rolle}").si * b * h)
    p.formel(R, r"@e \cdot @f \cdot @b \cdot @l",
             {"e": eta, "f": e[f"f_c_90_d_{rolle}"], "b": w.laenge("b_K", "b_K", b, stellen=0),
              "l": w.laenge("h_K", "h_K", h, stellen=0)},
             titel=T("Was die Kontaktfläche trägt, quer zur Faser gedrückt"),
             referenz=querdruck.REFERENZ_QUER, name="Querdruckwiderstand einer Kontaktfläche")
    v = Vergleich(N, R)
    v.bedingung(p, T("Druck gegen Widerstand"))
    return Fallausgang(ausgang=v)


#: Die Nachweise am Holz mit Stabdübeln, in der Folge ihrer Herleitung.
NACHWEISE = (Stabduebeltrag, HolzImAnschluss, Querzug)

#: Dieselben mit Bolzen.
MIT_BOLZEN = (Bolzentrag, HolzImAnschluss, Querzug)
