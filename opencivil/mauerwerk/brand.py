"""
opencivil/mauerwerk/brand.py -- der Feuerwiderstand einer Wand nach Tabelle 10.

VERANTWORTUNG:
Ob die Wand dick genug ist für den Feuerwiderstand, den sie braucht
(:class:`Feuerwiderstandsnachweis`), nach SIA 266:2015, 4.6, mit den Werten
der Tabelle 10 (:data:`TABELLE_10`); wo er urteilt (:func:`stellen`) und was
dazu zu sagen ist (:func:`hinweise`).

WELCHE ZEILE (4.6.1.3):
Trägt die Wand ausser ihrem Eigengewicht Lasten
(:attr:`~opencivil.mauerwerk.modell.Wand.tragend`), ist sie tragend:
schliesst sie einen Raum ab, REI, sonst R. Eine unbelastete Wand, die einen
Raum abschliesst, ist EI; eine, die weder trägt noch abschliesst, nennt die
Tabelle nicht. Ein Pfeiler unter 1 m Breite in einer tragenden Wand gilt
als Pfeiler: Zeile R, auch in einer raumabschliessenden Wand, und dazu
Gl. (25) und (26) (4.6.2.5) mit dem t_F, das nach 4.6.2.2 gilt; ein
verputzter gilt als allseitig verputzt -- nach Vorgabe, nicht
nachgeschlagen.

DIE DICKE (4.6.2.1 bis 4.6.2.4):
t_w ≥ t_F nach Gl. (24). Tabelle 10 gilt nur bis h_w ≤ 28 · t_w, für
unbelastete Wände bis 40 · t_w (4.6.2.3): darüber lässt sich der Nachweis
nicht führen. Der Verputz zählt nur mit vollfugigen Stossfugen (4.6.2.4).
Bei tragenden Wänden gelten die Werte bis zu einem Ausnutzungsgrad
E_d/R_d von 0.6; darüber gilt die kleinere Dicke aus der nächsthöheren
Klasse und aus t_F + 25 mm (4.6.2.2). E_d ist die Normalkraft am Fuss des
Pfeilers in einer Kombination des Gebrauchs -- quasi-ständig, dieselben
Lasten wie im Brand nach SIA 260:2013, Gl. (17) --, R_d ihr Widerstand
bei Normaltemperatur nach Gl. (11) oder (17), mit den Ausmitten dieser
Kombination, gerechnet wie im Nachweis der Normalkraft
(:class:`~opencivil.mauerwerk.nachweise.Normalkraft`) -- nach Vorgabe,
nicht nachgeschlagen.

DIE STELLEN:
Eine tragende Wand je Pfeiler und Kombination des Gebrauchs, eine
unbelastete die ganze Wand (:data:`~opencivil.mauerwerk.nachweise.WAND`).
Zweischalenmauerwerk (4.6.2.6) rechnet das Werkzeug nicht.

EINHEITEN:
SI-Basis; die Tabelle in mm, wie in der Norm.
"""

from __future__ import annotations

import math
from typing import TYPE_CHECKING, Dict, List, Optional, Sequence, Tuple

from opencivil.core.nachweis import NICHT_FUEHRBAR, UNBESCHRAENKT, Vergleich
from opencivil.core.protokoll import Protokoll, StillesProtokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle, verbunden
from opencivil.core.wert import Wert
from opencivil.mauerwerk.modell import Kombinationsart, Pfeiler, Raumabschluss, Verputz, Wand
from opencivil.mauerwerk.nachweise import (
    WAND, Bedingung, Normalkraft, Stelle, Stellenausgang, Wandnachweis, pfeiler_von,
)
from opencivil.stabwerk.system import Meldung

if TYPE_CHECKING:
    from opencivil.mauerwerk.werk import Mauerwerkswand, Wandbefund

#: Wo die Regeln stehen.
REFERENZ_BAUTEILE = "SIA 266:2015, 4.6.1.3"
REFERENZ_TABELLE_10 = "SIA 266:2015, 4.6.2.1, Tabelle 10"
REFERENZ_AUSNUTZUNG = "SIA 266:2015, 4.6.2.2"
REFERENZ_SCHLANKHEIT = "SIA 266:2015, 4.6.2.3"
REFERENZ_VERPUTZ = "SIA 266:2015, 4.6.2.4"
REFERENZ_PFEILER = "SIA 266:2015, 4.6.2.5"
REFERENZ_LASTEN = "SIA 260:2013, 4.4.3.5, Gl. (17)"

#: Die Spalten der Tabelle 10: die Dauer in Minuten.
DAUERN = (30, 60, 90, 120, 180, 240)

#: Je Bauteil und Zeile der Sorten die Mindestdicke t_F in mm, je Dauer -- ohne und mit
#: Verputz (SIA 266:2015, Tabelle 10).
TABELLE_10: Dict[Tuple[str, str], Tuple[Tuple[int, ...], Tuple[int, ...]]] = {
    ("R", "MB"): ((115, 125, 175, 250, 300, 350), (115, 115, 125, 150, 200, 250)),
    ("R", "MC"): ((150, 175, 200, 225, 250, 300), (125, 150, 175, 200, 225, 275)),
    ("R", "MK"): ((115, 125, 150, 175, 225, 275), (115, 115, 125, 150, 200, 250)),
    ("R", "MP"): ((115, 125, 150, 175, 200, 250), (115, 115, 125, 150, 175, 200)),
    ("REI", "MB"): ((115, 115, 150, 175, 225, 275), (115, 115, 115, 125, 175, 225)),
    ("REI", "MC"): ((125, 150, 150, 175, 200, 250), (115, 115, 125, 150, 175, 225)),
    ("REI", "MK"): ((115, 115, 125, 150, 200, 250), (115, 115, 115, 125, 175, 225)),
    ("REI", "MP"): ((115, 115, 125, 150, 175, 225), (115, 115, 115, 125, 150, 200)),
    ("EI", "MB"): ((60, 100, 115, 125, 175, 200), (50, 60, 75, 100, 150, 175)),
    ("EI", "MC"): ((75, 75, 100, 115, 150, 175), (50, 50, 75, 100, 115, 150)),
    ("EI", "MK"): ((75, 100, 125, 150, 175, 200), (50, 75, 100, 125, 150, 175)),
    ("EI", "MP"): ((75, 75, 100, 115, 125, 150), (50, 50, 75, 100, 115, 125)),
}

#: In welcher Zeile der Tabelle 10 eine Sorte steht: die Leichtsteine bei ihren Steinen.
ZEILE = {"MB": "MB", "MBL": "MB", "MC": "MC", "MCL": "MC", "MK": "MK", "MP": "MP",
         "MPL": "MP"}

#: Wie die Zeilen der Sorten in der Tabelle heissen.
ZEILENNAME = {"MB": "MB, MBL", "MC": "MC, MCL", "MK": "MK", "MP": "MP, MPL"}

#: Bis unter diesen Ausnutzungsgrad gelten die Werte tragender Bauteile (4.6.2.2).
AUSNUTZUNG = 0.6

#: Um so viel wächst t_F darüber, in m, wenn die nächste Klasse mehr verlangt (4.6.2.2).
ZUSCHLAG = 0.025

#: Unter dieser Breite in m gilt ein tragender Pfeiler als Pfeiler (4.6.2.5).
PFEILERBREITE = 1.0

#: Gl. (25): so viele t_F breit ist ein Pfeiler mindestens.
BREITE_IN_T_F = 2.5

#: Bis zu so vielen Dicken Höhe gilt Tabelle 10 -- tragend oder unbelastet (4.6.2.3).
SCHLANKHEIT = {True: 28.0, False: 40.0}

#: Was eine tragende Wand braucht, solange keine Kombination dem Gebrauch gilt.
OHNE_LASTEN = (T("Noch keine Kombination des Gebrauchs – sie gibt die Lasten im Brand. Unter "
                 "«Lastkombinationen» bei einer die Art «Gebrauch» wählen."))


def bauteil(wand: Wand) -> Optional[str]:
    """«R», «REI» oder «EI» nach 4.6.1.3 -- ``None``, wo die Wand weder trägt noch abschliesst."""
    abschliessend = wand.raumabschluss is Raumabschluss.JA
    if wand.tragend:
        return "REI" if abschliessend else "R"
    return "EI" if abschliessend else None


def klasse(wand: Wand) -> str:
    """«REI 60» -- leer ohne Anforderung oder ohne Zeile der Tabelle."""
    minuten, b = wand.feuerwiderstand.minuten, bauteil(wand)
    return f"{b} {minuten}" if minuten is not None and b is not None else ""


def verputzt(wand: Wand) -> bool:
    """Ob der Verputz im Brand zählt: beidseitig und mit vollfugigen Stossfugen (4.6.2.4)."""
    return wand.verputz is Verputz.BEIDSEITIG and wand.vollfugig


def t_F(zeile: str, sorte: str, mit_verputz: bool, minuten: int) -> float:
    """Die Mindestdicke der Tabelle 10, in m."""
    return TABELLE_10[(zeile, ZEILE[sorte])][int(mit_verputz)][DAUERN.index(minuten)] / 1e3


def b_F(sorte: str, mit_verputz: bool) -> float:
    """Die Bezugsbreite eines Pfeilers in Gl. (26), in m (4.6.2.5)."""
    return 0.5 if mit_verputz or ZEILE[sorte] == "MK" else 0.6


def ist_pfeiler(pf: Pfeiler) -> bool:
    """Ob ein Pfeiler einer tragenden Wand schmaler ist als 1 m: dann gilt 4.6.2.5."""
    return pf.b < PFEILERBREITE - 1e-9


def stellen(wand: Wand, pfeiler: Sequence[Pfeiler]) -> List[Stelle]:
    """
    Wo der Feuerwiderstand urteilt: tragend je Pfeiler und Kombination des
    Gebrauchs, unbelastet an der ganzen Wand -- ohne Anforderung oder ohne
    Zeile der Tabelle nirgends.
    """
    if not klasse(wand):
        return []
    if wand.tragend:
        return [Stelle(pf.name, k) for pf in pfeiler for k in wand.namen(Kombinationsart.GEBRAUCH)]
    return [Stelle(WAND)]


def hinweise(wand: Wand) -> List[Meldung]:
    """
    Was die Kachel «Brand» sagt: welche Zeile der Tabelle gilt und warum,
    dass der Verputz nicht zählt, dass einer tragenden Wand die Lasten im
    Brand fehlen -- grau, und dieser letzte unfertig.
    """
    minuten = wand.feuerwiderstand.minuten
    if minuten is None:
        return []
    b = bauteil(wand)
    tragend = T("trägt Lasten") if wand.tragend else T("trägt ausser ihrem Eigengewicht nichts")
    if b is None:
        return [Meldung(T("Die Wand {tragend} und schliesst keinen Raum ab: für sie nennt Tabelle"
                          " 10 keine Dicke – kein Nachweis.", tragend=tragend), fehler=False)]
    abschluss = T(" und schliesst einen Raum ab") if b != "R" else ""
    meldungen = [Meldung(T("Die Wand {tragend}{abschluss}: {b} {minuten} nach Tabelle 10.",
                           tragend=tragend, abschluss=abschluss, b=b, minuten=minuten),
                         fehler=False)]
    if wand.verputz is Verputz.BEIDSEITIG and not verputzt(wand):
        meldungen.append(Meldung(T("Der Verputz zählt nicht, denn die Stossfugen sind nicht "
                                   "vollfugig (4.6.2.4): Tabelle 10 ohne Verputz."), fehler=False))
    if wand.tragend and not wand.namen(Kombinationsart.GEBRAUCH):
        meldungen.append(Meldung(OHNE_LASTEN, fehler=False, unfertig=True))
    return meldungen


class Feuerwiderstandsnachweis(Wandnachweis):
    """Siehe Dateikopf."""

    LANGNAME = T("Feuerwiderstand")
    ART = "F"
    FELD = "feuerwiderstand"

    def __init__(self, wand: "Mauerwerkswand", stellen_: Sequence[Stelle]) -> None:
        super().__init__(wand, stellen_)
        tragend = [s for s in self.stellen if s.kombination]
        self.normalkraft = Normalkraft(wand, tragend) if tragend else None
        """
        Rechnet E_d und R_d einer Stelle, still: die Regeln der Normalkraft
        stehen nur dort.
        """

    def ansatz(self, p: Protokoll, befund: "Wandbefund") -> None:
        w = befund.wand
        p.erklaerung(
            T("Im Brand erwärmt sich die Wand von einer Seite oder von beiden. Wie dick sie sein "
              "muss, damit sie die geforderte Zeit trägt oder Flammen und Hitze zurückhält, nennt"
              " Tabelle 10 je Art der Steine, mit und ohne Verputz."))
        zeile = ZEILENNAME[ZEILE[befund.sorte]]
        wo = "" if zeile == befund.mauerwerk else T(", Zeile {zeile}", zeile=zeile)
        p.text(T("Gefordert: {klasse}, nach der Zeile «{bauteil}» ({REFERENZ_BAUTEILE}). "
                 "Mauerwerk {befund.mauerwerk}{wo}, {verputz}.",
                 klasse=klasse(w), bauteil=_bauteilname(bauteil(w)),
                 REFERENZ_BAUTEILE=normstelle(REFERENZ_BAUTEILE), befund=befund, wo=wo,
                 verputz=_verputztext(w)))
        if w.tragend:
            p.annahme(
                T("Die Lasten im Brand sind die einer Kombination des Gebrauchs: quasi-ständig, "
                  "wie im Brand nach {REFERENZ_LASTEN}, ohne den Brand selbst. R_d ist der "
                  "Widerstand bei Normaltemperatur, gerechnet wie im Nachweis der Normalkraft mit"
                  " den Ausmitten dieser Kombination. Ein Pfeiler unter 1 m Breite gilt als "
                  "Pfeiler nach 4.6.1.3 – Zeile R, auch in einer raumabschliessenden Wand –, und "
                  "Gl. (25) und (26) gelten mit dem t_F, das nach 4.6.2.2 gilt; ein verputzter "
                  "Pfeiler gilt als allseitig verputzt – nach Vorgabe, nicht nachgeschlagen.",
                  REFERENZ_LASTEN=normstelle(REFERENZ_LASTEN)))

    def stelle(self, p: Protokoll, befund: "Wandbefund", s: Stelle) -> Stellenausgang:
        w = befund.wand
        zw = Zwischenwerte(f"{self.id}.{s.kennung}")
        p.titel(verbunden((self.LANGNAME, s.name), " – "), ebene=3)
        h, t = w.flaeche.hoehe, befund.t
        grenze = SCHLANKHEIT[w.tragend]
        if h > grenze * t + 1e-9:
            grund = (T("h_w = {h:.2f} m > {grenze:g} · t_w = {grenze_t:.2f} m: für so schlanke "
                       "Wände gilt Tabelle 10 nicht ({REFERENZ_SCHLANKHEIT}) – der "
                       "Feuerwiderstand ist anders nachzuweisen, etwa mit einer Prüfung.",
                       h=h, grenze=grenze, grenze_t=grenze * t,
                       REFERENZ_SCHLANKHEIT=normstelle(REFERENZ_SCHLANKHEIT)))
            p.warnung(grund)
            return Stellenausgang(stelle=s, ausgang=NICHT_FUEHRBAR, begruendung=grund)
        pf = pfeiler_von(befund, s.ort) if s.kombination else None
        schmal = pf is not None and ist_pfeiler(pf)
        zeile = "R" if schmal else bauteil(w)
        minuten = w.feuerwiderstand.minuten
        if schmal:
            p.text(T("{pf.name} ist {pf_b:.0f} mm breit, schmaler als 1 m: ein Pfeiler, Zeile R "
                     "({REFERENZ_PFEILER}).",
                     pf=pf, pf_b=pf.b * 1000.0, REFERENZ_PFEILER=normstelle(REFERENZ_PFEILER)))
        t_w = zw.laenge("t_w", "t_w", t, T("Dicke der Wand"), stellen=0)
        dicke = zw.laenge("t_F", "t_F", t_F(zeile, befund.sorte, verputzt(w), minuten),
                          T("Mindestdicke im Brand"), stellen=0)
        p.wert(dicke, titel=T("Mindestdicke für {zeile} {minuten}, Zeile {tabellenzeile}, "
                              "{verputz}", zeile=zeile, minuten=minuten,
                              tabellenzeile=ZEILENNAME[ZEILE[befund.sorte]],
                              verputz=_verputztext(w)),
               referenz=REFERENZ_TABELLE_10)
        if s.kombination:
            dicke = self._ausgenutzt(p, zw, befund, s, zeile, dicke)
        bedingungen = [Bedingung(T("Dicke der Wand, Gl. (24)"),
                                 Vergleich(dicke, t_w), ("t_F", "t_w"))]
        if schmal:
            bedingungen += _pfeiler(p, zw, befund, pf, dicke, t_w)
        return self.strengste(p, s, bedingungen)

    def _ausgenutzt(self, p: Protokoll, zw: Zwischenwerte, befund: "Wandbefund", s: Stelle,
                    zeile: str, dicke: Wert) -> Wert:
        """
        Der Ausnutzungsgrad E_d/R_d der Stelle, und ab 0.6 die grössere
        Mindestdicke nach 4.6.2.2 -- sonst ``dicke`` selbst.
        """
        eta = self.ausnutzung(p, zw, befund, s)
        if eta < AUSNUTZUNG:
            p.text(T("E_d/R_d < {AUSNUTZUNG}: t_F gilt, wie es in der Tabelle steht.",
                     AUSNUTZUNG=AUSNUTZUNG))
            return dicke
        w, minuten = befund.wand, befund.wand.feuerwiderstand.minuten
        zuschlag = zw.laenge("Delta_t", r"\Delta t", ZUSCHLAG, T("Zuschlag zur Dicke"), stellen=0)
        i = DAUERN.index(minuten)
        if i + 1 == len(DAUERN):
            p.text(T("E_d/R_d ≥ {AUSNUTZUNG} und keine höhere Klasse: t_F + 25 mm.",
                     AUSNUTZUNG=AUSNUTZUNG))
            erf = zw.laenge("t_F_erf", r"t_{F,erf}", dicke.groesse.si + ZUSCHLAG,
                            T("Mindestdicke im Brand, ausgenutzt"), stellen=0)
            p.formel(erf, r"@t + @z", {"t": dicke, "z": zuschlag}, referenz=REFERENZ_AUSNUTZUNG)
            return erf
        naechste = DAUERN[i + 1]
        n = zw.laenge("t_F_n", rf"t_{{F,{naechste}}}",
                      t_F(zeile, befund.sorte, verputzt(w), naechste),
                      T("Mindestdicke der nächsthöheren Klasse"), stellen=0)
        p.wert(n, titel=T("Mindestdicke für {zeile} {naechste}, die nächsthöhere Klasse",
                          zeile=zeile, naechste=naechste),
               referenz=REFERENZ_TABELLE_10)
        erf = zw.laenge("t_F_erf", r"t_{F,erf}", min(n.groesse.si, dicke.groesse.si + ZUSCHLAG),
                        T("Mindestdicke im Brand, ausgenutzt"), stellen=0)
        p.formel(erf, r"\min\left[@n;\ @t + @z\right]", {"n": n, "t": dicke, "z": zuschlag},
                 titel=T("E_d/R_d ≥ {AUSNUTZUNG}: die nächsthöhere Klasse oder 25 mm mehr – das "
                         "Kleinere genügt", AUSNUTZUNG=AUSNUTZUNG),
                 referenz=REFERENZ_AUSNUTZUNG, name="Mindestdicke einer ausgenutzten Wand im Brand")
        return erf

    def ausnutzung(self, p: Protokoll, zw: Zwischenwerte, befund: "Wandbefund",
                    s: Stelle) -> float:
        """E_d/R_d der Stelle, aus der stillen Rechnung der Normalkraft -- siehe Dateikopf."""
        aus = self.normalkraft.stelle(StillesProtokoll(), befund, s)
        v = aus.ausgang
        if v is UNBESCHRAENKT:
            p.text(T("Am Fuss des Pfeilers wirkt keine Normalkraft: E_d/R_d = 0."))
            return 0.0
        if not isinstance(v, Vergleich):
            p.text(T("E_d/R_d lässt sich nicht bestimmen – {aus.begruendung} Das Werkzeug nimmt "
                     "an, der Grad liege nicht unter {AUSNUTZUNG}.", aus=aus, AUSNUTZUNG=AUSNUTZUNG))
            return math.inf
        E_d = zw.kraft("E_d", "E_d", v.einwirkung.groesse.si,
                       T("Normalkraft im Brand am Fuss des Pfeilers"))
        p.wert(E_d, titel=T("Normalkraft am Fuss des Pfeilers in dieser Kombination, aus dem "
                            "Lastabtrag"), referenz=REFERENZ_LASTEN)
        R_d = zw.kraft("R_d", "R_d", v.widerstand.groesse.si, T("Normalkraftwiderstand des "
                                                                "Pfeilers"))
        p.wert(R_d, titel=T("Ihr Widerstand, gerechnet wie im Nachweis der Normalkraft, mit den "
                            "Ausmitten dieser Kombination"))
        if R_d.groesse.si <= 0.0:
            p.text(T("R_d = 0: der Pfeiler trägt diese Last nicht – E_d/R_d liegt über "
                     "{AUSNUTZUNG}.", AUSNUTZUNG=AUSNUTZUNG))
            return math.inf
        eta = zw.zahl("eta_fi", r"\eta_{fi}", E_d.groesse.si / R_d.groesse.si,
                      T("Ausnutzungsgrad im Brand"), stellen=2)
        p.formel(eta, r"\frac{@E}{@R}", {"E": E_d, "R": R_d}, referenz=REFERENZ_AUSNUTZUNG,
                 name="Ausnutzungsgrad einer Wand aus Mauerwerk im Brand")
        return eta.groesse.si


def _pfeiler(p: Protokoll, zw: Zwischenwerte, befund: "Wandbefund", pf: Pfeiler, dicke: Wert,
             t_w: Wert) -> List[Bedingung]:
    """Gl. (25) und (26) für einen Pfeiler unter 1 m Breite (4.6.2.5)."""
    b = zw.laenge("b", "b", pf.b, T("Breite des Pfeilers"), stellen=0)
    b_min = zw.laenge("b_min", r"b_{min}", BREITE_IN_T_F * dicke.groesse.si,
                      T("Mindestbreite des Pfeilers im Brand"), stellen=0)
    p.formel(b_min, r"2.5 \cdot @t", {"t": dicke}, referenz=f"{REFERENZ_PFEILER}, Gl. (25)",
             name="Mindestbreite eines Pfeilers aus Mauerwerk im Brand")
    mit_verputz = verputzt(befund.wand)
    bezug = zw.laenge("b_F", "b_F", b_F(befund.sorte, mit_verputz), T("Bezugsbreite im Brand"),
                      stellen=0)
    p.wert(bezug, titel=(T("Bezugsbreite eines Pfeilers aus {befund.sorte}, allseitig verputzt",
                           befund=befund) if mit_verputz
                         else T("Bezugsbreite eines Pfeilers aus {befund.sorte}, unverputzt",
                                befund=befund)),
           referenz=REFERENZ_PFEILER)
    A = zw.flaeche("A", "A", pf.b * befund.t, T("Fläche des Pfeilers"))
    p.formel(A, r"@b \cdot @t", {"b": b, "t": t_w}, titel=T("Fläche des Pfeilers"),
             name="Fläche eines Pfeilers aus Mauerwerk")
    A_F = zw.flaeche("A_F", "A_F", bezug.groesse.si * dicke.groesse.si,
                     T("Mindestfläche des Pfeilers im Brand"))
    p.formel(A_F, r"@b \cdot @t", {"b": bezug, "t": dicke},
             referenz=f"{REFERENZ_PFEILER}, Gl. (26)", name="Fläche eines Pfeilers aus Mauerwerk")
    return [Bedingung(T("Breite des Pfeilers, Gl. (25)"), Vergleich(b_min, b), ("b_min", "b")),
            Bedingung(T("Fläche des Pfeilers, Gl. (26)"), Vergleich(A_F, A), ("A_F", "A"), "mm²")]


def _bauteilname(b: Optional[str]) -> str:
    """Wie die Zeile der Tabelle heisst: «tragend, raumabschliessend»."""
    return {"R": T("tragend, nicht raumabschliessend"), "REI": T("tragend, raumabschliessend"),
            "EI": T("unbelastet, raumabschliessend")}.get(b or "", "")


def _verputztext(w: Wand) -> str:
    """«mit Verputz» -- oder warum ohne."""
    if verputzt(w):
        return T("mit Verputz")
    if w.verputz is Verputz.BEIDSEITIG:
        return T("ohne Verputz – er zählt nur mit vollfugigen Stossfugen ({REFERENZ_VERPUTZ})",
                 REFERENZ_VERPUTZ=normstelle(REFERENZ_VERPUTZ))
    return T("ohne Verputz")
