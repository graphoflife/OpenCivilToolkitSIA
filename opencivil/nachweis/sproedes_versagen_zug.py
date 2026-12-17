"""
opencivil/nachweis/sproedes_versagen_zug.py -- sproedes Versagen unter Zug.

VERANTWORTUNG:
Prueft, ob die Bewehrung die Kraft uebernehmen kann, die der Beton beim
Reissen unter Zug abgibt -- mit ihrem Widerstand::

    N_Rd = A_s * f_yd  >=  N_Riss

SIA 262:2025, 4.3.1.2 verlangt das fuer jede Rissbeanspruchung, die Risskraft
mit ``f_ct,eff`` nach 4.4.1.3. Gefuehrt wurde bis 2026-12-03 nur das
Rissmoment (:mod:`opencivil.nachweis.sproedes_versagen`); die Risskraft hielt
allein die Zwaengung auf Normalkraft
(:mod:`opencivil.nachweis.mindestbewehrung`), gegen die zulaessige
Stahlspannung -- bei normaler Anforderung ``f_yk``, also 15 % weniger
Bewehrung als hier. Ein eigener Nachweis, nach Vorgabe aus (Benutzer,
2026-12-03): wer die Bewehrung gegen Zug nicht braucht, sieht ihn nicht.

WIE DIE ZWAENGUNG:
Die Risskraft ist dieselbe wie bei der Zwaengung auf Normalkraft
(:mod:`opencivil.nachweis.rissgroessen`), und so wird sie geteilt: die
Platte je Lage der Tragrichtung mit der gezogenen Haelfte, der gezeichnete
Querschnitt am ganzen Querschnitt gegen alle Staebe
(:mod:`opencivil.nachweis.risskraftnachweis`). Anders sind der Widerstand
-- ``f_yd`` statt ``sigma_s,adm`` -- und die Dicke: die Begrenzung massiger
Bauteile auf 500 mm gilt der Rissbreite (4.4.2.3.7), nicht dem Widerstand;
hier reisst immer der ganze Querschnitt.

``f_yd`` und nicht die Werte, mit denen die Tragsicherheit rechnet: der
Nachweis haelt den Widerstand gegen die Rissbeanspruchung, und der
Widerstand ist ein Bemessungswert.

EINHEITEN:
Alles in SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Sequence, Tuple

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.latex import angabe, vergleich
from opencivil.core.nachweis import Fallausgang, Nachweis, Vergleich
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.core.wert import Wert
from opencivil.nachweis.lagennachweis import Lagennachweis
from opencivil.nachweis.rissgroessen import protokoll_risskraft_platte
from opencivil.nachweis.risskraftnachweis import Risskraftnachweis
from opencivil.nachweis.spannungsgrenzen import je_stahl
from opencivil.nachweis.stabgrenzen import Stabangabe
from opencivil.querschnitt.analyse import Querschnittsanalyse
from opencivil.querschnitt.lagenaufbau import protokoll_lage
from opencivil.querschnitt.platte import Bewehrungslage, Richtung


class Zugversagen(Nachweis):
    """
    Was das sproede Versagen unter Zug an der Platte
    (:class:`SproedesVersagenZug`) und am gezeichneten Querschnitt
    (:class:`SproedesVersagenZugQA`) teilt: Name, Thema, Kuerzel, Normstelle
    und den ersten Satz der Herleitung -- wie
    :class:`~opencivil.nachweis.mindestbewehrung.Normalzwang` bei der
    Zwaengung.
    """

    THEMA = T("Sprödes Versagen unter Zug")
    REFERENZ = "SIA 262:2025, 4.3.1.2"
    ART = "SZ"
    #: Im Zeichen des Erfuellungsgrads, und wie er heisst.
    KUERZEL = "SZ"
    BENENNUNG = T("sprödes Versagen unter Zug")

    #: Der erste Satz der Herleitung.
    EINLEITUNG = (
        T("Unter Zug reisst ein zu schwach bewehrter Querschnitt und versagt im selben "
          "Augenblick: die Kraft, die der Beton beim Reissen abgibt, kann die Bewehrung nicht "
          "übernehmen. Nachgewiesen wird darum, dass ihr Widerstand die Risskraft übertrifft – "
          "mit f_yd, nicht mit der zulässigen Spannung der Zwängung. Die Begrenzung massiger "
          "Bauteile auf 500 mm gilt der Rissbreite (SIA 262:2025, 4.4.2.3.7), nicht dem "
          "Widerstand: hier reisst der ganze Querschnitt."))


@dataclass
class Zuglage(Fallausgang):
    """Was der Nachweis fuer eine Lage gefunden hat: A_s·f_yd gegen N_Riss."""

    lage: Bewehrungslage
    a_s: float = 0.0
    f_yd: float = 0.0

    @property
    def N_Rd(self) -> float:
        return self.a_s * self.f_yd


class SproedesVersagenZug(Zugversagen, Lagennachweis):
    """
    Sproedes Versagen unter Zug an der Platte: je Lage der Tragrichtung ihr
    Widerstand gegen die Risskraft ihrer Haelfte
    (:class:`~.lagennachweis.Lagennachweis`). Wie die Zwaengung auf
    Normalkraft jede Lage, auch die leere: der Querschnitt reisst ueber die
    ganze Dicke, und eine Haelfte ohne Stahl versagt.
    """

    NUR_MIT_STAHL = False

    def __init__(self, querschnitt, richtung: Richtung) -> None:
        super().__init__(
            querschnitt, [l for l in querschnitt.lagen if l.richtung is richtung],
            richtung=richtung,
            basis=f"{querschnitt.id}.nachweis.sproede_zug.{richtung.value}",
            titel=verbunden((verbunden((self.THEMA, richtung.beschriftung)), querschnitt.name),
                            " – "),
            bezuege=[
                Eingabebezug("h", querschnitt.id_von("h")),
                Eingabebezug("b", querschnitt.id_breite(richtung)),
                Eingabebezug("f_ctm", querschnitt.beton.id_von("f_ctm")),
            ],
            posten=("a_s",), stahl=("f_yd",))

    # -- Rechnen ------------------------------------------------------------

    def ansatz(self, e: Eingaben, p: Protokoll) -> Wert:
        """Die Risskraft der gezogenen Querschnittshaelfte, ueber die ganze Dicke."""
        p.titel(verbunden((self.THEMA, self.richtung.beschriftung), " – "))
        p.erklaerung(self.EINLEITUNG)
        return protokoll_risskraft_platte(p, e, Zwischenwerte(self.id), begrenzt=False,
                                          referenz=self.REFERENZ)

    def eine_lage(self, e: Eingaben, lage: Bewehrungslage, N_Riss: Wert) -> Zuglage:
        erg = Zuglage(lage=lage)
        erg.a_s = sum(e.g(q.name("a_s")).si for q in self.posten_je_lage[lage.nummer])
        if erg.a_s <= 0.0:
            erg.begruendung = self.ohne_bewehrung(lage.nummer)
            return erg
        erg.f_yd = e.g(lage.stahl.eingabename("f_yd")).si
        erg.ausgang = v = Vergleich(N_Riss, self._n_rd(erg))
        erg.begruendung = (
            f"N_Rd = {erg.a_s * 1e6:.0f} mm² · {erg.f_yd / 1e6:.0f} N/mm² "
            f"= {erg.N_Rd / 1e3:.1f} kN {'≥' if v.erfuellt else '<'} "
            f"N_Riss = {N_Riss.groesse.si / 1e3:.1f} kN.")
        return erg

    def _n_rd(self, erg: Zuglage) -> Wert:
        """Der Widerstand der Lage -- in Tabelle und Herleitung."""
        nummer, r = erg.lage.nummer, self.richtung.value
        return Zwischenwerte(f"{self.id}.lage{nummer}").kraft(
            "N_Rd", rf"N_{{Rd,{nummer},{r}}}", erg.N_Rd, T("Widerstand"))

    # -- Mitschrift ---------------------------------------------------------

    def protokoll_lage(self, p: Protokoll, e: Eingaben, erg: Zuglage, N_Riss: Wert) -> None:
        nummer = erg.lage.nummer
        p.titel(T("{self.THEMA} – {nummer}. Lage {self.richtung.value}", self=self, nummer=nummer),
                ebene=3)
        if not erg.machbar:
            p.text(erg.begruendung)
            return
        werte = Zwischenwerte(f"{self.id}.lage{nummer}")
        a_s, _ = protokoll_lage(p, e, werte, self.posten_je_lage[nummer], a_s=erg.a_s)
        v = erg.ausgang
        p.formel(v.widerstand, r"@A_s \cdot @f_yd",
                 {"A_s": a_s, "f_yd": e[erg.lage.stahl.eingabename("f_yd")]},
                 titel=T("Zugwiderstand der Lage"), referenz=self.REFERENZ,
                 nachsatz=vergleich(r"\ge", angabe(v.einwirkung), v.erfuellt))
        v.zeile(p, self.d_ausnutzung[nummer])


class SproedesVersagenZugQA(Zugversagen, Risskraftnachweis):
    """
    Der ganze Querschnitt reisst unter Zug: seine Risskraft gegen Σ A_s·f_yd
    aller Staebe (:class:`~opencivil.nachweis.risskraftnachweis.Risskraftnachweis`).
    """

    AM_QUERSCHNITT = (T("Am gezeichneten Querschnitt reisst der ganze Beton, und alle Stäbe "
                        "zusammen tragen seine Risskraft, jeder bis zu seinem f_yd."))
    SPANNGLIEDER = (T("nicht mitgezählt, weder ihre Vorspannung in N_Riss noch ihr Widerstand. "
                      "Beides liesse {Zugversagen.REFERENZ} zu; das Werkzeug tut es noch nicht.",
                      Zugversagen=Zugversagen))
    WIDERSTAND = ("N_Rd", "N_{Rd}", "N_Rd")
    TITEL_WIDERSTAND = T("Zugwiderstand der Bewehrung")
    REFERENZ_WIDERSTAND = Zugversagen.REFERENZ

    def __init__(self, analyse: Querschnittsanalyse) -> None:
        super().__init__(analyse, "sproede_zug")

    def glieder(self, e: Eingaben, p: Protokoll, werte: Zwischenwerte,
                staebe: Sequence[Stabangabe]) -> List[Tuple[Wert, Wert]]:
        """Je Stahl seine Flaeche und sein ``f_yd``, in der Folge seines ersten Stabs."""
        summe: Dict[str, List] = {}
        for s in staebe:
            summe.setdefault(s.stahl.id, [s.stahl, 0.0])[1] += s.flaeche
        staehle = [stahl for stahl, _ in summe.values()]
        glieder = []
        for stahl, A in summe.values():
            name, symbol = je_stahl("A_s", "A_s", stahl, staehle)
            glieder.append((werte.flaeche(name, symbol, A, T("Betonstahl {stahl.name}",
                                                             stahl=stahl)),
                            e[stahl.eingabename("f_yd")]))
        return glieder
