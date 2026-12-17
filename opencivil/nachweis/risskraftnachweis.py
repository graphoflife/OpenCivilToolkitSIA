"""
opencivil/nachweis/risskraftnachweis.py -- der ganze gezeichnete Querschnitt reisst unter Zug.

VERANTWORTUNG:
Die Schablone (:class:`Risskraftnachweis`) der beiden Nachweise, in denen
der ganze gezeichnete Querschnitt unter Zug reisst und alle Staebe zusammen
seine Risskraft uebernehmen: die Zwaengung auf Normalkraft
(:class:`~opencivil.nachweis.qa_gebrauch.ZwaengungNormalkraftQA`) und das
sproede Versagen unter Zug
(:class:`~opencivil.nachweis.sproedes_versagen_zug.SproedesVersagenZugQA`).

Hier steht einmal, was sie teilen: die Risskraft
(:func:`~opencivil.nachweis.rissgroessen.protokoll_risskraft_querschnitt`),
der Querschnitt ohne Betonstahl, die Summe der Glieder gegen die Risskraft
und das Urteil. Was je Nachweis anders ist, geben seine Glieder
(:meth:`Risskraftnachweis.glieder`) -- Flaeche und ``f_yd`` je Stahl, oder
Flaeche und zulaessige Spannung je Gruppe von Staeben -- und seine Woerter.

Bis 2026-12-10 schrieb das sproede Versagen die Zwaengung Zeile fuer Zeile
ab, und die Risskraft holte es aus deren Modul. Bei der Platte teilten die
beiden den Ablauf schon (:class:`~opencivil.nachweis.lagennachweis.Lagennachweis`).

EINHEITEN:
Alles in SI-Basis.
"""

from __future__ import annotations

from abc import abstractmethod
from typing import List, Sequence, Tuple

from opencivil.core.berechnung import Ausfuehrung, Eingaben
from opencivil.core.latex import angabe, vergleich
from opencivil.core.nachweis import NICHT_FUEHRBAR, Ausgang, Nachweis, Vergleich, grad_def
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden
from opencivil.core.wert import Wert
from opencivil.nachweis.rissgroessen import protokoll_risskraft_querschnitt
from opencivil.nachweis.spannungsbegrenzung import VORGABE
from opencivil.nachweis.stabgrenzen import Stabangabe, stabangaben
from opencivil.querschnitt.analyse import Querschnittsanalyse

#: Wie dick der gezeichnete Querschnitt unter Zug reisst -- im Bericht.
RISSAKTIVE_DICKE = (
    T("Die rissaktive Dicke t ist die kleinere Abmessung des umschreibenden Rechtecks. Die Norm "
      "nimmt die kleinste Abmessung des gezogenen Teils: bei einem Rechteck dasselbe, bei anderen"
      " Formen ist es eine Annahme."))

#: Ohne Stab kein Widerstand -- im Bericht und als Begruendung.
OHNE_BETONSTAHL = T("Ohne Betonstahl → kein Nachweis.")


class Risskraftnachweis(Nachweis):
    """Der ganze gezeichnete Querschnitt reisst unter Zug -- siehe Dateikopf."""

    KUERZEL: str = ""
    """Im Zeichen des Grads: α_eff,SZ -- «SZ»."""

    BENENNUNG: str = ""
    """Im Text des Grads: «Erfüllungsgrad Rissnormalkraft – ganzer Querschnitt»."""

    REFERENZ: str = ""
    """Die Stelle des Nachweises -- auch an der Risskraft."""

    AM_QUERSCHNITT: str = ""
    """Wie die Staebe die Risskraft uebernehmen -- im Bericht vor der rissaktiven Dicke."""

    SPANNGLIEDER: str = ""
    """Was mit den Spanngliedern ist -- im Hinweis hinter ihren Namen."""

    WIDERSTAND: Tuple[str, str, str] = ("", "", "")
    """Der Widerstand: seine Kennung, sein Zeichen in LaTeX und im Text der Begruendung."""

    TITEL_WIDERSTAND: str = ""
    """Titel und Name der Formel des Widerstands."""

    REFERENZ_WIDERSTAND: str = ""

    def __init__(self, analyse: Querschnittsanalyse, kennung: str, *,
                 begrenzt: bool = False) -> None:
        """
        ``kennung`` steht in den Kennungen des Nachweises; ``begrenzt`` laesst
        bei massigen Bauteilen nur den Beton am Rand mitwirken.
        """
        self.analyse = analyse
        self.begrenzt = begrenzt
        basis = f"{analyse.id}.nachweis.{kennung}"
        self.d_grad = grad_def(f"{basis}.erfuellungsgrad", rf"\alpha_{{eff,{self.KUERZEL}}}",
                               T("Erfüllungsgrad {self.BENENNUNG} – ganzer Querschnitt", self=self),
                               self.REFERENZ)
        super().__init__(basis, ausgaben=[self.d_grad], bezuege=analyse.grundbezuege(),
                         titel=verbunden((self.THEMA, analyse.name), " – "),
                         referenz=self.REFERENZ, abschnitt=analyse.abschnitt)

    @abstractmethod
    def glieder(self, e: Eingaben, p: Protokoll, werte: Zwischenwerte,
                staebe: Sequence[Stabangabe]) -> List[Tuple[Wert, Wert]]:
        """Die Glieder des Widerstands, je eine Flaeche und ihre Spannung -- hergeleitet."""

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        a = self.analyse
        werte = Zwischenwerte(self.id)
        p.titel(self.THEMA)
        p.erklaerung(self.EINLEITUNG)
        p.erklaerung(verbunden((self.AM_QUERSCHNITT, RISSAKTIVE_DICKE)))
        if a.spannglieder:
            p.hinweis(verbunden((verbunden([g.name for g in a.spannglieder], ", "),
                                  self.SPANNGLIEDER), ": "))
        N_Riss = protokoll_risskraft_querschnitt(p, e, werte, a, begrenzt=self.begrenzt,
                                                 referenz=self.REFERENZ)

        q, herkunft, _ = a.querschnitt(e.si_nach_id(), VORGABE)
        staebe = stabangaben(a, q, herkunft)
        if not staebe:
            p.text(OHNE_BETONSTAHL)
            return self._ergebnis(NICHT_FUEHRBAR, OHNE_BETONSTAHL)
        glieder = self.glieder(e, p, werte, staebe)
        kennung, zeichen, text = self.WIDERSTAND
        R = werte.kraft(kennung, zeichen, sum(A.groesse.si * s.groesse.si for A, s in glieder),
                        T("Widerstand"))
        v = Vergleich(N_Riss, R)
        p.formel(R, " + ".join(f"@A{i} \\cdot @s{i}" for i in range(len(glieder))),
                 {**{f"A{i}": A for i, (A, _) in enumerate(glieder)},
                  **{f"s{i}": s for i, (_, s) in enumerate(glieder)}},
                 titel=self.TITEL_WIDERSTAND, name=self.TITEL_WIDERSTAND,
                 referenz=self.REFERENZ_WIDERSTAND,
                 nachsatz=vergleich(r"\ge", angabe(N_Riss), v.erfuellt))
        v.zeile(p, self.d_grad)
        return self._ergebnis(
            v, f"{text} = {R.groesse.si / 1e3:.1f} kN {'≥' if v.erfuellt else '<'} "
               f"N_Riss = {N_Riss.groesse.si / 1e3:.1f} kN.")

    def _ergebnis(self, ausgang: Ausgang, begruendung: str) -> Ausfuehrung:
        return Ausfuehrung({}, [self.urteil(self.d_grad, T("ganzer Querschnitt"), ausgang,
                                            begruendung)])
