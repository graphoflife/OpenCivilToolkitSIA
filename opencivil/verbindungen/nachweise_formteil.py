"""
opencivil/verbindungen/nachweise_formteil.py -- die Nachweise an einem Formteil nach Datenblatt.

VERANTWORTUNG:
- was das Teil je Richtung trägt (:mod:`.mittel.formteil`) -- ohne Quelle oder
  ohne Widerstand für eine Richtung, die wirkt, bleibt es offen;
- der Druck zwischen den Hölzern, der nicht durch das Teil geht;
- der Querzug in beiden Hölzern: ihn deckt das Datenblatt nicht.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from typing import List, Tuple

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import kleinstes
from opencivil.core.nachweis import NICHT_FUEHRBAR, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, satzanfang
from opencivil.core.wert import Wert
from opencivil.nachweis.qa_holz_werte import beiwert
from opencivil.verbindungen.mittel import formteil as regeln
from opencivil.verbindungen.mittel.formteil import Formteilanschluss, Formteilkraefte
from opencivil.verbindungen.nachweise import NICHTS, OHNE, Verbindungsnachweis
from opencivil.verbindungen.nachweise_holz import kontaktfuge, queranschluss, schlechtester


class Formteilnachweis(Verbindungsnachweis):
    """Ein Nachweis an einem Formteil: er liest seine Kräfte und ob sie stossartig sind."""

    def ein_teil(self, e, p, w, b, teil, vorweg) -> Fallausgang:
        return self.am_formteil(e, p, w, b.bausteine, b.wirkungen[teil.kennung], teil.stossartig)

    def am_formteil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, f: Formteilanschluss,
                    k: Formteilkraefte, stossartig: bool) -> Fallausgang:
        raise NotImplementedError


class Formteiltrag(Formteilnachweis):
    """Jede Kraft gegen den Widerstand ihrer Richtung, zwei zusammen linear."""

    THEMA = T("Formteil nach Datenblatt")
    ART = "Rp"
    FELD = "formteil"

    def am_formteil(self, e, p, w, f, k, stossartig) -> Fallausgang:
        if not k.je_richtung:
            return OHNE
        for r, _ in k.je_richtung:
            if e.g(r.feld).si <= NICHTS:
                return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=r.fehlt)
        if not f.quelle:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Zu den Widerständen fehlt noch, woher sie kommen: Produkt und Datenblatt."))
        p.text(T("Widerstände nach: {quelle}.", quelle=f.quelle))
        eta = beiwert(p, w, e["eta_w"], stossartig) if f.kennzeichnend else None
        paare: List[Tuple[Wert, Wert]] = []
        for r, F in k.je_richtung:
            R = e[r.feld]
            if eta is not None:
                R_d = w.kraft(f"{r.feld}_d", R.symbol.replace(",k}", ",d}"),
                              eta.groesse.si * R.groesse.si / regeln.GAMMA, stellen=2)
                p.formel(R_d, rf"\frac{{@e \cdot @R}}{{{regeln.GAMMA}}}", {"e": eta, "R": R},
                         titel=r.titel, referenz=regeln.REFERENZ,
                         name="Bemessungswert eines Widerstands aus dem Datenblatt")
                R = R_d
            if f.anzahl > 1:
                alle = w.kraft(f"{r.feld}_ges", R.symbol.replace("d}", "d,ges}"), f.anzahl * R.groesse.si, stellen=2)
                p.formel(alle, rf"{f.anzahl} \cdot @R", {"R": R}, titel=T("Alle Teile zusammen"),
                         referenz="nach Vorgabe", name="Widerstand gleicher Formteile")
                R = alle
            paare.append((w.kraft(*r.kraft, F), R))
        if len(paare) == 1:
            v = Vergleich(*paare[0])
            v.bedingung(p, T("Kraft gegen Widerstand"))
            return Fallausgang(ausgang=v)
        (A, R_A), (B, R_B) = paare
        summe = w.zahl("n", "n", A.groesse.si / R_A.groesse.si + B.groesse.si / R_B.groesse.si, stellen=2)
        p.formel(summe, r"\frac{@V}{@R} + \frac{@Z}{@S}", {"V": A, "R": R_A, "Z": B, "S": R_B},
                 titel=T("Wie viel vom Widerstand beide Richtungen zusammen brauchen"),
                 referenz="nach Vorgabe", name="Querkraft und Zug an einem Produkt")
        v = Vergleich(summe, w.zahl("eins", "1", 1.0, stellen=0))
        v.bedingung(p, T("Beide Richtungen zusammen"))
        return Fallausgang(ausgang=v)


class Kontaktdruck(Formteilnachweis):
    """Der Druck geht von Holz zu Holz, nicht durch das Teil."""

    THEMA = T("Druck zwischen den Hölzern")
    ART = "Nc"
    FELD = "fugendruck"

    def am_formteil(self, e, p, w, f, k, stossartig) -> Fallausgang:
        if k.druck <= NICHTS:
            return OHNE
        N = w.kraft("N_K", "N_{K,Ed}", k.druck)
        p.wert(N, titel=T("Was die Hölzer aneinander drückt"))
        schwaecher = kleinstes(f.gedrueckt, lambda rolle: e.g(f"f_c_90_d_{rolle}").si)
        return kontaktfuge(e, p, w, N, f.kontakt, schwaecher, stossartig)


class Formteilquerzug(Formteilnachweis):
    """Was die Nägel des Teils in jedem Holz quer zur Faser abreissen wollen."""

    THEMA = T("Querzug im Holz")
    ART = "Ft90"
    FELD = "querzug"

    def am_formteil(self, e, p, w, f, k, stossartig) -> Fallausgang:
        heraus = []
        for q, hebt in zip(f.hoelzer, (k.hebt, -k.hebt)):
            wirksam = [(F, a) for F, a in ((hebt, q.hebt), (-hebt, q.senkt)) if F > NICHTS and a is not None]
            if not wirksam:
                continue
            p.titel(satzanfang(q.ort), ebene=4)
            heraus.append((satzanfang(q.ort), queranschluss(
                p, Zwischenwerte(f"{w.basis}.{q.rolle}"), e[q.hoehe], wirksam,
                e["R_90"] if f.verstaerkt else None)))
        return schlechtester(heraus) if heraus else OHNE


#: Die Nachweise, in der Folge ihrer Herleitung.
NACHWEISE = (Formteiltrag, Kontaktdruck, Formteilquerzug)
