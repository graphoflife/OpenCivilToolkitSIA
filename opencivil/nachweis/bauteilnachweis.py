"""
opencivil/nachweis/bauteilnachweis.py -- ein Nachweis an einem Bauteil, das seine Rechnung selbst führt.

VERANTWORTUNG:
Fundament, Stützmauer und Verbindung rechnen in einer Prozedur
(``bauteil.rechnung``) und legen dort einen Befund ab; ihre Nachweise lesen
ihn. Was sie dabei gemeinsam haben, steht hier: Kennung, Erfüllungsgrad,
Eingänge -- alle Vorgaben, die Kennwerte und der Befund --, Titel und
Abschnitt. Mit einem Grad (:class:`Einzelnachweis`) oder einem je Teil
(:class:`Bauteilnachweis`). Bis 2026-12-22 stand der eine bei der Stützmauer,
der andere beim Fundament.
"""

from __future__ import annotations

from typing import Any, Optional, Sequence

from opencivil.core.berechnung import Ausfuehrung, Befundbezug, Eingaben
from opencivil.core.nachweis import (
    NICHT_FUEHRBAR, Fallausgang, Fallbefund, Nachweis, Teilnachweis, grad_def, grade_je_fall,
)
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, verbunden


class Einzelnachweis(Nachweis):
    """Ein Nachweis mit einem Grad."""

    FELD: str
    REFERENZ = ""

    def __init__(self, bauteil: Any) -> None:
        self.bauteil = bauteil
        basis = f"{bauteil.id}.nachweis.{self.FELD}"
        self.d_ausnutzung = grad_def(f"{basis}.erfuellungsgrad", rf"\alpha_{{eff,{self.ART}}}",
                                     T("Erfüllungsgrad {thema}", thema=self.THEMA),
                                     self.REFERENZ)
        super().__init__(basis, ausgaben=[self.d_ausnutzung], bezuege=bauteil.bezuege(),
                         befunde=[Befundbezug("bauteil", bauteil.rechnung.id)],
                         titel=verbunden((self.THEMA, bauteil.name), " – "),
                         abschnitt=bauteil.abschnitt)

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        p.titel(self.THEMA)
        erg = self.ergebnis(e, p, Zwischenwerte(self.id), e.befund("bauteil"))
        erg.schluss(p, self.d_ausnutzung)
        return Ausfuehrung({}, [self.urteil(self.d_ausnutzung, "", erg.ausgang,
                                            erg.begruendung)])

    def ergebnis(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Any) -> Fallausgang:
        raise NotImplementedError


class Bauteilnachweis(Teilnachweis):
    """Ein Nachweis mit einem Grad je Teil -- je Kombination, je Richtung, je Lage."""

    FELD: str = ""

    UNBEREIT: str = ""
    """Der Satz, wo der Befund nicht bereit ist und darum kein Teil rechnet."""

    def __init__(self, bauteil: Any, teile: Sequence[Any]) -> None:
        self.bauteil = bauteil
        self.teile = list(teile)
        basis = f"{bauteil.id}.nachweis.{self.FELD}"
        self.d_ausnutzung = grade_je_fall(basis, self.teile, self.ART,
                                          T("Erfüllungsgrad {thema}", thema=self.THEMA))
        super().__init__(basis, ausgaben=list(self.d_ausnutzung.values()),
                         bezuege=bauteil.bezuege(),
                         befunde=[Befundbezug("bauteil", bauteil.rechnung.id)],
                         titel=verbunden((self.THEMA, bauteil.name), " – "),
                         abschnitt=bauteil.abschnitt)

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        b = e.befund("bauteil")
        p.titel(self.THEMA)
        if not b.bereit:
            return self.je_teil(p, self.teile, lambda teil: Fallausgang(
                ausgang=NICHT_FUEHRBAR, begruendung=self.UNBEREIT))
        vorweg = self.vorweg(e, p, b)

        def ein_teil(teil: Any) -> Optional[Fallausgang]:
            with p.fall(teil.name):
                p.titel(verbunden((self.THEMA, teil.name), " – "), ebene=3)
                w = Zwischenwerte(f"{self.id}.{teil.kennung}")
                erg = self.ein_teil(e, p, w, b, teil, vorweg)
                if erg is not None:
                    erg.schluss(p, self.grad_des_teils(teil))
            return erg

        return self.je_teil(p, self.teile, ein_teil, befund=Fallbefund())

    def vorweg(self, e: Eingaben, p: Protokoll, b: Any) -> Any:
        """Was vor den Teilen für alle gilt."""
        return None

    def frage_des_teils(self, teil: Any) -> str:
        """Eine Frage: die Zusammenfassung zeigt nur den Teil, der entscheidet. Gerechnet wird jeder."""
        return ""

    def ein_teil(self, e: Eingaben, p: Protokoll, w: Zwischenwerte, b: Any, teil: Any,
                 vorweg: Any) -> Optional[Fallausgang]:
        """
        Ein Teil, mit seiner Herleitung. ``None``: in diesem Befund stellt sich
        seine Frage nicht -- die obere Bewehrung, wo die Fuge nicht klafft --,
        und die Zusammenfassung zeigt keine Zeile; die Herleitung sagt warum.
        """
        raise NotImplementedError
