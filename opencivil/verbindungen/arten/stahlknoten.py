"""
opencivil/verbindungen/arten/stahlknoten.py -- mehrere Anschlüsse an einer Stütze aus Stahl.

VERANTWORTUNG:
Ein Knoten einer Stütze: an ihren Flanschen und ihrem Steg sitzen Träger und
Streben, jeder an seiner eigenen Verbindung. Diese weisen sich bei sich nach; der
Knoten bringt ihre Kräfte in der Stütze zusammen und weist sie dort nach. Wie,
sagt :mod:`opencivil.verbindungen.stuetzenknoten`.

DIE KRÄFTE:
N, V und M einer Kombination gelten in der Stütze gleich über dem obersten
Anschluss. Was die Anschlüsse bringen, kommt aus ihrer Kombination mit demselben
Namen. Endet die Stütze am Knoten, ist über ihm nichts, und die Kombinationen
sind die der Anschlüsse.

DIE HÖHEN:
Jeder Anschluss sitzt auf seiner Höhe z, ab einem Punkt, den man frei wählt: bei
einem Träger die seiner Achse, bei einer Strebe die, auf der ihre Systemlinie die
Stütze trifft.

EINHEITEN:
SI-Basis; die Masse der Profile kommen in mm.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Mapping, Sequence, Tuple

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import KN
from opencivil.core.latex import Mathe, zahlformel
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.stahlbau import klasse, schub
from opencivil.stahlprofile.lage import Profillage
from opencivil.stahlprofile.tabelle import Profil
from opencivil.verbindungen import nachweise_einleitung as oertlich
from opencivil.verbindungen import nachweise_stahlknoten as pruefungen
from opencivil.verbindungen.arten import stahlknoten_bild
from opencivil.verbindungen.arten.rahmenknoten import Stuetzenende
from opencivil.verbindungen.arten.traegerende import TOLERANZ
from opencivil.verbindungen.bauteil import Kraftspalte, Verbindung, Verbindungsbefund
from opencivil.verbindungen.gruppe import Schnittkraefte
from opencivil.verbindungen.nachweise import REFERENZ_SCHUB
from opencivil.verbindungen.raumbild import Raumbild
from opencivil.verbindungen.stuetzenknoten import (
    Angriff, Blechkraft, Blechstelle, Druckstelle, Knotenanschluss, Knotenbausteine, Knotenwirkung, Schubfeld, Seite,
    Stegpaar, Stuetze, verlauf,
)
from opencivil.verbindungen.zeichnung import Sicht


@dataclass(frozen=True)
class Glied:
    """Eine Verbindung an ihrem Platz an der Stütze."""

    name: str
    seite: Seite
    z: float
    anschluss: Knotenanschluss
    form: Any
    """Ihre eigene Form: aus ihr kommt das Bild."""

    kraefte: Mapping[str, Tuple[float, float, float]]
    """Je Kennung einer Kombination des Knotens V, N und M dieses Anschlusses."""

    @property
    def unten(self) -> float:
        return self.z + self.anschluss.unten

    @property
    def oben(self) -> float:
        return self.z + self.anschluss.oben

    @property
    def hat_blech(self) -> bool:
        """Ob ein Blech längs an die Stütze geschweisst ist."""
        return self.anschluss.blech != (0.0, 0.0)

    def beruehrt(self, anderes: "Glied") -> bool:
        """Ob beide auf derselben Höhe Platz brauchen."""
        return self.unten < anderes.oben - TOLERANZ and anderes.unten < self.oben - TOLERANZ


@dataclass(frozen=True)
class Form:
    """Die Stütze und was an ihr hängt."""

    stuetze: Profil
    endet: bool
    glieder: Tuple[Glied, ...]

    @classmethod
    def aus(cls, wahlen: Mapping[str, Any], zahl: Callable[[str], float]) -> "Form":
        return cls(wahlen["tragend"], wahlen["oben"] is Stuetzenende.ENDET, tuple(wahlen["glieder"]))

    # -- Ob sie geht --------------------------------------------------------

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        saetze = []
        for g in self.glieder:
            if g.anschluss.am_steg is not None and g.anschluss.am_steg is not g.seite.am_steg:
                saetze.append(
                    T("«{name}» ist ein Anschluss am Steg der Stütze: er sitzt vorn oder hinten.", name=g.name)
                    if g.anschluss.am_steg else
                    T("«{name}» ist ein Anschluss am Flansch der Stütze: er sitzt links oder rechts.", name=g.name))
        for i, g in enumerate(self.glieder):
            for anderes in self.glieder[i + 1:]:
                if g.seite is anderes.seite and g.beruehrt(anderes):
                    saetze.append(T("«{einer}» und «{anderer}» überdecken sich auf derselben Seite: sie brauchen "
                                    "mindestens {um:.0f} mm mehr Abstand in der Höhe.", einer=g.name,
                                    anderer=anderes.name,
                                    um=1e3 * (min(g.oben, anderes.oben) - max(g.unten, anderes.unten)) + 0.499))
        return saetze

    def nicht_geprueft(self) -> Sequence[str]:
        """Was diese Verbindung nicht prüft, je ein Satz."""
        geschraubt = any(not g.hat_blech and g.anschluss.z is None for g in self.glieder)
        return (T("Die Anschlüsse selbst: jeder weist sich bei sich nach."),
                T("Das Knicken der Stütze: hier zählen nur ihre Querschnitte am Knoten."),
                *((T("Wie ein geschraubter Anschluss den Flansch oder den Steg der Stütze örtlich biegt."),)
                  if geschraubt else ()),
                T("Ermüdung, Erdbeben und Brand."))

    # -- Für die Nachweise --------------------------------------------------

    def flaeche(self, seite: Seite) -> float:
        """Von der Achse der Stütze bis zur Fläche, an der eine Seite sitzt."""
        return self.stuetze.masse["t_w" if seite.am_steg else "h"] * 1e-3 / 2.0

    def angriffe(self, kombination: str) -> Tuple[Tuple[str, Angriff], ...]:
        return tuple((g.name, a) for g in self.glieder
                     for a in g.anschluss.angriffe(g.seite, self.flaeche(g.seite), g.z, *g.kraefte[kombination]))

    def felder(self) -> Tuple[Schubfeld, ...]:
        return tuple(Schubfeld(g.z - g.anschluss.z / 2.0, g.z + g.anschluss.z / 2.0, g.anschluss.V_bleche)
                     for g in self.glieder if g.anschluss.z is not None)

    @property
    def ende(self) -> float:
        """Wo die Stütze aufhört: über dem obersten Anschluss, oder nirgends."""
        return max((g.oben for g in self.glieder), default=0.0) if self.endet else math.inf

    @property
    def mit_blech(self) -> List[Glied]:
        return [g for g in self.glieder if g.hat_blech]

    def blechstelle(self, g: Glied) -> Blechstelle:
        """Wo das Blech von ``g`` sitzt, und wie weit der Steg darüber hinaus trägt."""
        unten, oben = (g.z + x for x in g.anschluss.blech)
        luecken = [max(a.unten - oben, unten - a.oben) for a in self.glieder if a is not g and a.seite is g.seite]
        ueber = max(0.0, min([5e-3 * self.stuetze.masse["t_f"], self.ende - oben, *(x / 2.0 for x in luecken)]))
        return Blechstelle(g.name, g.seite, unten, oben, g.anschluss.dicke, ueber, self.ende - (unten + oben) / 2.0)

    def druck(self, kombination: str, stellen: Sequence[Blechstelle],
              kraefte: Sequence[Blechkraft]) -> List[Druckstelle]:
        """Was eine Kombination auf die Flansche der Stütze drückt: Flansche von Trägern und Bleche."""
        heraus = [Druckstelle(s.name, s.seite, (s.unten + s.oben) / 2.0, s.l, k.druck(s.b))
                  for s, k in zip(stellen, kraefte) if not s.seite.am_steg and k.druck(s.b) > 0.0]
        for g in self.glieder:
            _, N, M = g.kraefte[kombination]
            heraus += g.anschluss.druckstellen(g.name, g.seite, g.z, N, M)
        return heraus

    def paare(self) -> List[Tuple[Glied, Glied]]:
        """Was von vorn und hinten am selben Stück Steg sitzt."""
        return [(a, b) for a in self.glieder if a.seite is Seite.VORN
                for b in self.glieder if b.seite is Seite.HINTEN and a.beruehrt(b)]

    def stegpaar(self, a: Glied, b: Glied) -> Stegpaar:
        t, vorn, hinten = self.stuetze.masse["t_w"] * 1e-3, a.anschluss, b.anschluss
        if vorn.schrauben and hinten.schrauben:
            gleich = vorn.schrauben.passt_zu(hinten.schrauben, b.z - a.z)
            return Stegpaar((a.name, b.name), t, (vorn.schrauben, hinten.schrauben) if gleich else None)
        hoehen = [x[1] - x[0] for x in (vorn.blech, hinten.blech)]
        return Stegpaar((a.name, b.name), t, hoehe=min(hoehen))

    # -- Das Bild -----------------------------------------------------------

    def zeichnung(self) -> List[Sicht]:
        return stahlknoten_bild.bild(self)

    def raumbild(self) -> Raumbild:
        return stahlknoten_bild.raum(self)


#: Die Hilfe je Kapitel ihrer Maske.
HILFE = {
    "stuetze": {
        "zeilen": [
            [T("Profil"), T("dasselbe wie in den Verbindungen, die an ihr sitzen, und derselbe Stahl")],
            [T("Stütze endet"), T("über dem Knoten ist dann nichts, und die Kombinationen sind die der "
                                  "Anschlüsse")],
        ],
    },
    "anschluesse": {
        "zeilen": [
            [T("Was"), T("Verbindungen aus diesem Projekt: Fahnenblech, kurze Stirnplatte, Winkelanschluss, Stab "
                         "oder Rohr an Knotenblech oder Rahmenknoten. Jede weist sich bei sich nach")],
            [T("Seite"), T("wie in der Ansicht auf den Steg der Stütze: links und rechts sind ihre Flansche, vorn "
                           "und hinten ihr Steg")],
            [T("Höhe z"), T("wo die Achse des Trägers sitzt, bei einer Strebe ihre Systemlinie an der Stütze. "
                            "Null ist, wo man will")],
            [T("Blech am Steg"), T("biegt ihn zwischen den Flanschen: eine Strebe gehört darum an den Flansch, wo "
                                   "es geht")],
            [T("Zweimal dieselbe"), T("geht: etwa derselbe Träger links und rechts")],
        ],
    },
    "kombinationen": {
        "zeilen": [
            [T("Was"), T("je Kombination, was in der Stütze gleich über dem obersten Anschluss wirkt")],
            [T("Name"), T("die Kräfte der Anschlüsse kommen aus ihrer Kombination mit demselben Namen. Aus einem "
                          "Balkensystem zählt der Name, den sie dort hat")],
            ["V", T("nach rechts positiv")],
            ["N", T("Druck negativ")],
            ["M", T("mit Zug am rechten Flansch positiv")],
            [T("Aus dem Balkensystem"), T("den Anfang der Stütze über dem Knoten wählen, von unten nach oben "
                                          "gezeichnet: dann stimmen die Vorzeichen")],
        ],
    },
}


class Stahlknoten(Verbindung):
    """Ein Knoten einer Stütze -- ``stoffe``: ``tragend``, ihr Stahl."""

    WAS = T("Stahlknoten")
    HILFE = HILFE
    FORM = Form
    WAHLEN = ("tragend", "oben", "glieder")
    NACHWEISE = pruefungen.NACHWEISE + oertlich.NACHWEISE
    NIMMT = ("V", "N", "M")
    KRAEFTE = (
        Kraftspalte(T("N oben [kN]"), lambda w: w.oben.N),
        Kraftspalte(T("N unten [kN]"), lambda w: w.unten.N),
        Kraftspalte(T("V unten [kN]"), lambda w: w.unten.V),
        Kraftspalte(T("M unten [kNm]"), lambda w: w.unten.M),
        Kraftspalte(T("Grösster Schub im Steg [kN]"), lambda w: w.V),
    )

    # Die Wahlen (WAHLEN), wie die Grundlage sie setzt.
    tragend: Profil
    oben: Stuetzenende
    glieder: Sequence[Glied]

    def bezuege(self) -> List[Eingabebezug]:
        """Dazu der Elastizitätsmodul der Stütze: ihr Steg kann unter Schub beulen."""
        return [*super().bezuege(), Eingabebezug("E_a_tragend", self.stoffe["tragend"].id_von("E_a"))]

    def _schub(self, e: Eingaben) -> Dict[str, schub.Schubwiderstand]:
        """Der Steg auf Schub unter «z», die Flansche unter «y»."""
        m = self.tragend.masse
        A = 2.0 * m["b"] * m["t_f"] + (m["h"] - 2.0 * m["t_f"]) * m["t_w"] + (4.0 - math.pi) * m["r"] ** 2
        return {r: schub.widerstand(Profillage(self.tragend.name), A, r, f_y=e.g("f_y_tragend").si / 1e6,
                                    tau_y=e.g("tau_y_tragend").si / 1e6, E=e.g("E_a_tragend").si / 1e6)
                for r in ("z", "y")}

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        f: Form = b.form
        gamma, widerstaende = e.g("gamma_M1_tragend").si, self._schub(e)
        stuetze = Stuetze.aus(f.stuetze, self.stoffe["tragend"], f_yd=e.g("f_yd_tragend").si,
                              eps=klasse.epsilon(e.g("f_y_tragend").si / 1e6),
                              V_Rd=widerstaende["z"].V_Rd(gamma), V_y_Rd=widerstaende["y"].V_Rd(gamma))
        paare, felder = f.paare(), f.felder()
        stellen = tuple(map(f.blechstelle, f.mit_blech))
        b.bausteine = Knotenbausteine(stuetze, felder, tuple(f.stegpaar(*paar) for paar in paare), stellen, f.ende)
        for k in self.kombinationen:
            angriffe = f.angriffe(k.kennung)
            bleche = tuple(g.anschluss.blechkraft(g.seite, *g.kraefte[k.kennung]) for g in f.mit_blech)
            b.wirkungen[k.kennung] = Knotenwirkung(
                angriffe, verlauf([a for _, a in angriffe], felder, k.N.si, k.V.si, k.M.si),
                tuple(tuple(self._am_steg(g, k.kennung) for g in paar) for paar in paare),
                bleche, tuple(f.druck(k.kennung, stellen, bleche)))
        b.hinweise = self._hinweise(f)

    @staticmethod
    def _am_steg(g: Glied, kombination: str) -> Schnittkraefte:
        """Was ein Anschluss am Steg überträgt: in seinen Schrauben, sonst an seiner Naht."""
        V, N, M = g.kraefte[kombination]
        if g.anschluss.schrauben:
            return g.anschluss.schrauben.kraefte(V, N, M)
        weg, hoch = g.anschluss.richtung
        return Schnittkraefte(N * weg, V - N * hoch, M)

    @staticmethod
    def _hinweise(f: Form) -> List[str]:
        if not f.endet:
            return []
        oben = max(f.glieder, key=lambda g: g.oben)
        if oben.anschluss.z is None or oben.anschluss.endet:
            return []
        return [T("Die Stütze endet hier, «{name}» rechnet aber mit einer, die über ihm weitergeht: dort «Stütze "
                  "endet» wählen.", name=oben.name)]

    def nachweise(self) -> List[pruefungen.Verbindungsnachweis]:
        """Nur, was es hier gibt: den Steg von beiden Seiten etwa, wo vorn und hinten etwas gleich hoch sitzt."""
        f = Form(self.tragend, False, tuple(self.glieder))
        seiten = {g.seite for g in f.glieder if g.hat_blech or (g.anschluss.z and g.anschluss.dicke)}
        weg = tuple(n for n, da in (
            (pruefungen.Stegbeidseits, f.paare()),
            (oertlich.Blecheinleitung, any(not g.seite.am_steg for g in f.mit_blech)),
            (oertlich.Stegbiegung, any(g.seite.am_steg for g in f.mit_blech)),
            (oertlich.Druckbeidseits, {Seite.LINKS, Seite.RECHTS} <= seiten)) if not da)
        return [n for n in super().nachweise() if not isinstance(n, weg)]

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> None:
        """Was wo an der Stütze sitzt, und was ihr Steg und ihre Flansche auf Schub tragen."""
        f: Form = b.form
        p.text(T("Eine Stütze {stuetze} mit {n} {n:Anschluss|Anschlüssen}.", stuetze=f.stuetze.name,
                 n=len(f.glieder)))
        p.tabelle(kopf=[T("Anschluss"), T("Seite"), Mathe(r"z\ [\mathrm{mm}]")],
                  zeilen=[[g.name, g.seite.beschriftung, Mathe(f"{g.z * 1e3:.0f}")]
                          for g in sorted(f.glieder, key=lambda g: -g.z)],
                  titel=T("Was an der Stütze sitzt"), ausrichtung="llr")
        st: Stuetze = b.bausteine.stuetze
        for richtung, zeichen, V, titel in (
                ("z", "S", st.V_Rd, T("Was der Steg der Stütze auf Schub trägt")),
                ("y", "y", st.V_y_Rd, T("Was die Flansche der Stütze auf Schub tragen"))):
            if richtung == "y" and not any(g.seite.am_steg for g in f.glieder):
                continue
            r = self._schub(e)[richtung]
            A = w.flaeche(f"A_v{richtung}", f"A_{{v,{richtung}}}", r.flaeche * 1e-6)
            p.wert(A, titel=T("Schubfläche der Stütze"), referenz=r.herkunft)
            p.formel(w.kraft(f"V_{zeichen}", f"V_{{{zeichen},Rd}}", V), r"\frac{@t \cdot @A}{@g}",
                     {"t": w.spannung(f"tau_{richtung}", rf"\tau_{richtung}", r.tau * 1e6), "A": A,
                      "g": e["gamma_M1_tragend"]},
                     titel=titel, referenz=REFERENZ_SCHUB, name="Schubwiderstand einer Stütze am Knoten")
        p.annahme(T("N, V und M der Stütze gelten gleich über dem obersten Anschluss, und jeder Anschluss bringt die "
                    "Kräfte seiner Kombination mit demselben Namen."))
        p.annahme(T("Ein Träger ohne Moment drückt neben der Achse der Stütze auf sie: mit seiner Querkraft mal dem "
                    "Abstand bis zu seinem Gelenk biegt er sie."))
        p.annahme(T("Die Kräfte eines Trägers gelten an der Fläche der Stütze. Ein Balkensystem nennt sie in ihrer "
                    "Achse: das Moment in der Stütze weicht dann um die Querkraft mal diesen Abstand vom System ab."))
        if any(s.seite.am_steg for s in b.bausteine.bleche):
            p.annahme(T("Der Steg der Stütze ist weich und dreht mit: die Querkraft eines Fahnenblechs biegt ihn "
                        "nicht. Ihr Moment tragen seine Schrauben, dafür liegt sein Gelenk «An der Naht» oder "
                        "ist «Beides»."))
        if f.felder():
            p.annahme(T("Ein biegesteifer Träger gibt sein Moment als Kräftepaar in seinen Flanschen ab. Zwischen "
                        "ihnen zählt nur der Schub im Steg; das Moment ist darüber und darunter geführt."))

    def legende(self, b: Verbindungsbefund) -> List[str]:
        wirkungen = [b.wirkungen[k.kennung] for k in self.kombinationen]
        if not wirkungen:
            return []
        N, V = min(w.unten.N for w in wirkungen), max(abs(w.V) for w in wirkungen)
        return [T("Unter dem Knoten wirkt in der Stütze {N}, zwischen den Anschlüssen höchstens {V}.",
                  N=zahlformel("N", N, KN, 0), V=zahlformel("V", V, KN, 0))]
