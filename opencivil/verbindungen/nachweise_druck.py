"""
opencivil/verbindungen/nachweise_druck.py -- die Nachweise, wo Holz auf Holz drückt (SIA 265:2012).

VERANTWORTUNG:
Zwei Fragen, je mit einem Erfüllungsgrad je Kombination, aus den Bausteinen
eines Druckstosses (:mod:`.druckstoss`):

- ob jedes der Hölzer den Druck trägt: quer zur Faser nach (11) oder nach dem
  Anhang C, an der Stirn einer Stütze mit dem 0.8-Fachen von f_c,0,d;
- ob ein ausgeklinkter Träger am Auflager die Querkraft trägt, (57) und
  Tabelle 12, und ob die Verstärkung hält, (141).

Die Bemessungswerte der Norm gelten für die Feuchteklasse 1 ohne stossartige
Einwirkung: jeder Widerstand bekommt η = η_w · η_t.

WAS OFFEN BLEIBT:
Eine Kraft, die abhebt; eine Ausklinkung ausserhalb der Grenzen der Tabelle 12;
eine auf der Seite des Auflagers in Laubholz ohne Verstärkung, für das die
Tabelle keine Zahl nennt.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from typing import Any, List

from opencivil.core.berechnung import Eingaben
from opencivil.core.nachweis import NICHT_FUEHRBAR, Fallausgang, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle, satzanfang
from opencivil.core.wert import Wert
from opencivil.material.holz import HOLZSORTEN
from opencivil.nachweis.qa_holz_werte import beiwert
from opencivil.verbindungen.druckstoss import Druckstoss
from opencivil.verbindungen.mittel import kerbe as am_ende, querdruck
from opencivil.verbindungen.mittel.kerbe import Kerbe
from opencivil.verbindungen.mittel.querdruck import Druckflaeche, Stirnflaeche
from opencivil.verbindungen.nachweise import (
    NICHTS, OHNE, Ausnuetzung, Verbindungsnachweis, massgebend,
)


class Druckstossnachweis(Verbindungsnachweis):
    """Ein Nachweis in der Fuge: er liest ihre Kraft und ob sie stossartig ist."""

    def ein_teil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Any, teil: Any,
                 vorweg: Any) -> Fallausgang:
        F, stoss = b.wirkungen[teil.kennung].F, b.bausteine
        if F < -NICHTS:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=stoss.abheben)
        return self.unter_druck(e, p, w, stoss, F, teil.stossartig) if F > NICHTS else OHNE

    def unter_druck(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, stoss: Druckstoss, F: float,
                    stossartig: bool) -> Fallausgang:
        raise NotImplementedError

    def sorte(self, rolle: str) -> Any:
        return HOLZSORTEN[self.bauteil.stoffe[rolle].sorte]


class Querdruck(Druckstossnachweis):
    """Der Druck in der Fuge gegen das, was jedes der Hölzer dort trägt."""

    THEMA = T("Druck zwischen den Hölzern")
    ART = "Fc90"
    FELD = "querdruck"

    def unter_druck(self, e, p, w, stoss, F, stossartig) -> Fallausgang:
        kraft = w.kraft("F_Ed", "F_{Ed}", F)
        eta = beiwert(p, w, e["eta_w"], stossartig)
        orte: List[Ausnuetzung] = []
        for f in stoss.flaechen:
            p.titel(satzanfang(f.ort), ebene=4)
            je = Zwischenwerte(f"{w.basis}.{f.rolle}")
            R = (self._stirn(e, p, je, f, eta) if isinstance(f, Stirnflaeche) else
                 self._anhang(p, je, stoss, f, eta) if stoss.anhang_c else
                 self._tabelle(e, p, je, stoss, f, eta))
            v = Vergleich(kraft, R)
            v.bedingung(p, T("Druck gegen Widerstand"))
            orte.append(Ausnuetzung(f.ort, v))
        return massgebend(orte)

    @staticmethod
    def _kontakt(w: Zwischenwerte, b: float, l: float) -> dict:
        return {"b": w.laenge("b_K", "b_K", b, stellen=0), "l": w.laenge("l_K", "l_K", l, stellen=0)}

    def _stirn(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, f: Stirnflaeche, eta: Wert) -> Wert:
        fest = e[f"f_c_0_d_{f.rolle}"]
        R = w.kraft("R_0", "R_{c,0,d}",
                    querdruck.STIRN * eta.groesse.si * fest.groesse.si * f.b * f.l)
        p.formel(R, rf"{querdruck.STIRN} \cdot @e \cdot @f \cdot @b \cdot @l",
                 {"e": eta, "f": fest, **self._kontakt(w, f.b, f.l)},
                 titel=T("Was die Stirn trägt, längs der Faser gedrückt"),
                 referenz=querdruck.REFERENZ_STIRN, name="Druckwiderstand einer Stirn auf Holz")
        return R

    def _tabelle(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, stoss: Druckstoss,
                 f: Druckflaeche, eta: Wert) -> Wert:
        sorte = self.bauteil.stoffe[f.rolle].sorte
        zahl = f.tafelwert(sorte, stoss.groesser)
        if zahl is None:
            fest = e[f"f_c_90_d_{f.rolle}"]
            p.text(T("Neben der Fläche geht das Holz nicht auf beiden Seiten mindestens 100 mm "
                     "weiter: es gilt der allgemeine Wert."))
        else:
            fest = w.spannung("f_90", "f_{c,90,d}", zahl * 1e6, stellen=1)
            p.wert(fest, titel=(
                T("Druckfestigkeit quer zur Faser, mit Vorholz auf beiden Seiten") if f.mit_vorholz
                else T("Druckfestigkeit quer zur Faser, am Ende eines Trägers")),
                referenz=querdruck.tabelle_von(sorte, anhang=False))
        R = w.kraft("R_90", "R_{c,90,d}", eta.groesse.si * fest.groesse.si * f.b * f.l)
        p.formel(R, r"@e \cdot @f \cdot @b \cdot @l", {"e": eta, "f": fest, **self._kontakt(w, f.b, f.l)},
                 titel=T("Was die Kontaktfläche trägt, quer zur Faser gedrückt"),
                 referenz=querdruck.REFERENZ_QUER, name="Querdruckwiderstand einer Kontaktfläche")
        return R

    def _anhang(self, p: Protokoll, w: Zwischenwerte, stoss: Druckstoss, f: Druckflaeche,
                eta: Wert) -> Wert:
        sorte = self.bauteil.stoffe[f.rolle].sorte
        fest = w.spannung("f_90", "f_{c,90,d}", querdruck.TAFEL[sorte].anhang * 1e6, stellen=1)
        p.wert(fest, titel=T("Druckfestigkeit quer zur Faser für dieses Verfahren"),
               referenz=querdruck.tabelle_von(sorte, anhang=True))
        kontakt = self._kontakt(w, f.b, f.l)
        l_1 = w.laenge("l_1", "l_1", f.l_1, stellen=0)
        seiten = {f"v{i}": w.laenge(f"v_{i}", f"v_{i}", v, stellen=0)
                  for i, v in enumerate(f.vorholz, start=1)}
        grenze = r"30\,\mathrm{mm};\ @l;\ \frac{@a}{2}"
        vorlage = " + ".join(["@l", *(rf"\min\left[{grenze};\ @v{i}\right]" if f"v{i}" in seiten
                                      else rf"\min\left[{grenze}\right]" for i in (1, 2))])
        l_ef = w.laenge("l_ef", "l_{ef}", f.l_ef, stellen=0)
        p.formel(l_ef, vorlage, {"l": kontakt["l"], "a": l_1, **seiten},
                 titel=T("Länge in der Faser, die mitträgt"), referenz=querdruck.REFERENZ_LAENGE,
                 name="Wirksame Länge unter Querdruck")
        k = w.zahl("k_c90", "k_{c,90}", f.k_c90(self.sorte(f.rolle).art, stoss.groesser))
        p.wert(k, titel=T("Beiwert für die Lage der Fläche"), referenz=querdruck.REFERENZ_BEIWERT)
        R = w.kraft("R_90", "R_{c,90,d}",
                    eta.groesse.si * k.groesse.si * fest.groesse.si * f.b * f.l_ef)
        p.formel(R, r"@e \cdot @k \cdot @f \cdot @b \cdot @l",
                 {"e": eta, "k": k, "f": fest, "b": kontakt["b"], "l": l_ef},
                 titel=T("Was die wirksame Fläche trägt, quer zur Faser gedrückt"),
                 referenz=querdruck.REFERENZ_ANHANG, name="Querdruckwiderstand nach Anhang C")
        return R


class Kerbschub(Druckstossnachweis):
    """Der ausgeklinkte Träger am Auflager: sein Rest unter Querkraft und seine Verstärkung."""

    THEMA = T("Querkraft an der Ausklinkung")
    ART = "Fv90"
    FELD = "kerbschub"

    def unter_druck(self, e, p, w, stoss, F, stossartig) -> Fallausgang:
        k: Kerbe = stoss.kerbe
        art = self.sorte(k.rolle).art
        if not k.in_der_tabelle:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Die Norm rechnet eine Ausklinkung nur bis zur halben Trägerhöhe und bis zu einem "
                "Abstand c von 0.4 · h ({stelle}): hier c = {c:.0f} mm, erlaubt sind {bis:.0f} mm.",
                stelle=normstelle("SIA 265:2012, Tabelle 12"), c=k.c * 1e3,
                bis=am_ende.ABSTAND_BIS * k.h * 1e3))
        reisst = k.unten and not k.verstaerkt
        if reisst and art not in am_ende.DELTA_H_0:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Für Laubholz nennt die Norm keinen Beiwert ({stelle}): diese Ausklinkung braucht "
                "eine Verstärkung.", stelle=normstelle("SIA 265:2012, Tabelle 12")))
        V = w.kraft("V_Ed", "V_{Ed}", F)
        eta = beiwert(p, w, e["eta_w"], stossartig)
        h_ef = w.laenge("h_ef", "h_{ef}", k.h_ef, stellen=0)
        p.formel(h_ef, "@h - @t", {"h": e["h"], "t": e["dh"]},
                 titel=T("Höhe, die über dem Auflager bleibt"), name="Resthöhe an einer Ausklinkung")
        orte = [Ausnuetzung(T("der Rest des Trägers"), self._schub(
            e, p, w, k, V, eta, h_ef, self._k_red(e, p, w, k, h_ef, am_ende.DELTA_H_0[art])
            if reisst else self._ohne_minderung(p, w, k)))]
        if k.unten and k.verstaerkt:
            orte.append(Ausnuetzung(T("die Verstärkung"), self._verstaerkung(e, p, w, k, V)))
        return massgebend(orte)

    @staticmethod
    def _k_red(e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Kerbe, h_ef: Wert,
               delta: float) -> Wert:
        c = w.laenge("c", "c", k.c, stellen=0)
        p.formel(c, r"\frac{@l}{2} + @s", {"l": e["l"], "s": e["s"]},
                 titel=T("Von der Auflagerkraft bis zur Ecke der Ausklinkung"),
                 name="Abstand der Auflagerkraft zur Ausklinkung")
        d_0 = w.laenge("dh_0", r"\Delta h_0", delta, stellen=0)
        p.wert(d_0, titel=T("Festwert der Holzart"), referenz="SIA 265:2012, Tabelle 12")
        k_red = w.zahl("k_red", "k_{red}", k.k_red(delta))
        p.formel(k_red, r"\min\left[1;\ \frac{\sqrt{\frac{@d}{@h}}}{\sqrt{\frac{@r}{@h} - "
                        r"\left(\frac{@r}{@h}\right)^{2}} + 0.8 \cdot \frac{@c}{@h} \cdot "
                        r"\sqrt{\frac{@h}{@r} - \left(\frac{@r}{@h}\right)^{2}}}\right]",
                 {"d": d_0, "h": e["h"], "r": h_ef, "c": c},
                 titel=T("Minderung, weil die Ecke das Holz quer zur Faser aufreisst"),
                 referenz=am_ende.TABELLE_12, name="Minderung an einer Ausklinkung")
        return k_red

    @staticmethod
    def _ohne_minderung(p: Protokoll, w: Zwischenwerte, k: Kerbe) -> Wert:
        k_red = w.zahl("k_red", "k_{red}", 1.0)
        p.wert(k_red, titel=(
            T("Keine Minderung: die Verstärkung nimmt den Querzug") if k.unten else
            T("Keine Minderung: das Auflager drückt die Ecke zusammen")),
            referenz="SIA 265:2012, Anhang D.3" if k.unten else am_ende.REFERENZ_QUERDRUCK)
        return k_red

    @staticmethod
    def _schub(e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Kerbe, V: Wert, eta: Wert,
               h_ef: Wert, k_red: Wert) -> Vergleich:
        f = e[f"f_v_d_{k.rolle}"]
        R = w.kraft("V_Rd", "V_{Rd}", eta.groesse.si * k_red.groesse.si * f.groesse.si
                    * k.b * k.h_ef / 1.5)
        p.formel(R, r"\frac{@e \cdot @k \cdot @f \cdot @b \cdot @h}{1.5}",
                 {"e": eta, "k": k_red, "f": f, "b": e["b"], "h": h_ef},
                 titel=T("Querkraft, die der Rest des Trägers trägt"),
                 referenz=am_ende.REFERENZ_SCHUB, name="Schubwiderstand an einer Ausklinkung")
        v = Vergleich(V, R)
        v.bedingung(p, T("Querkraft gegen Schubwiderstand"))
        return v

    @staticmethod
    def _verstaerkung(e: Eingaben, p: Protokoll, w: Zwischenwerte, k: Kerbe, V: Wert) -> Vergleich:
        F = w.kraft("F_t", "F_{t,90,Ed}", k.zuganteil * V.groesse.si, stellen=2)
        p.formel(F, r"1.3 \cdot \left[3 \cdot \left(\frac{@t}{@h}\right)^{2} - 2 \cdot "
                    r"\left(\frac{@t}{@h}\right)^{3}\right] \cdot @V",
                 {"t": e["dh"], "h": e["h"], "V": V},
                 titel=T("Was die Verstärkung quer zur Faser halten muss"),
                 referenz=am_ende.REFERENZ_VERSTAERKT, name="Querzug an einer Ausklinkung")
        v = Vergleich(F, e["R_90"])
        v.bedingung(p, T("Querzug gegen Widerstand der Verstärkung"))
        return v


#: Alle Nachweise eines Druckstosses, in der Folge ihrer Herleitung.
NACHWEISE = (Querdruck, Kerbschub)
