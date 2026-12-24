"""
opencivil/verbindungen/arten/druck.py -- was Verbindungen teilen, in denen Holz auf Holz drückt.

VERANTWORTUNG:
Eine Stütze auf einer Schwelle (:mod:`.schwelle`) und ein Träger auf seinem
Auflager (:mod:`.holzauflager`) übertragen eine Kraft über eine Fuge, ohne
Stifte. Hier steht, wie der Querdruck gerechnet wird, was der Nachweis davon
bekommt (:class:`Druckform`) und wie das Bauteil es füllt
(:class:`Druckverbindung`).

DIE KONTAKTFLÄCHE:
Nur wo beide Hölzer liegen, drückt es: quer zur Faser zählt die kleinere der
beiden Breiten.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any, Callable, Dict, List, Mapping, Sequence, Tuple, Union

from opencivil.core.berechnung import Eingabebezug, Eingaben
from opencivil.core.einheiten import EINHEITSLOS, MM, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.vorgaben import Feld
from opencivil.material.holz import HOLZSORTEN, TABELLE_4, Feuchteklasse
from opencivil.verbindungen.bauteil import Verbindung, Verbindungsbefund, Verbindungskombination
from opencivil.verbindungen.druckstoss import Druckstoss, Druckwirkung
from opencivil.verbindungen.mittel.kerbe import Kerbe
from opencivil.verbindungen.mittel.querdruck import (
    Druckflaeche, Eindrueckung, Stirnflaeche, Verfahren,
)
from opencivil.verbindungen.zeichnung import Sicht

#: Unter diesem Abstand gelten zwei Masse als gleich, m.
TOLERANZ = 1e-9


def feld_mm(kurz: str, zeichen: str, beschreibung: str, beschriftung: str, schritt: float = 20,
            hinweis: str = "") -> Feld:
    """Ein Mass in ganzen mm."""
    return Feld(kurz, zeichen, MM, beschreibung, 0, beschriftung=beschriftung, schritt=schritt,
                hinweis=hinweis)


@dataclass(frozen=True)
class Druckform:
    """Was die Formen gemeinsam haben: wie gerechnet wird."""

    anhang_c: bool
    groesser: bool

    ABHEBEN = ""
    """Was gilt, wenn die Kraft abhebt, ein Satz."""

    @staticmethod
    def gemeinsam(w: SimpleNamespace) -> Dict[str, Any]:
        return {"anhang_c": w.verfahren is Verfahren.ANHANG_C,
                "groesser": w.eindrueckung is Eindrueckung.GROESSER}

    @property
    def kerbe(self) -> Union[Kerbe, None]:
        return None

    def flaechen(self) -> Tuple[Union[Druckflaeche, Stirnflaeche], ...]:
        """Die Kontaktfläche, je Holz, wie es sie spürt."""
        raise NotImplementedError

    def bausteine(self) -> Druckstoss:
        return Druckstoss(self.flaechen(), self.anhang_c, self.groesser, self.ABHEBEN, self.kerbe)

    def pruefen(self) -> List[str]:
        """Was nicht zusammenpasst, je ein Satz."""
        return []

    def zu_klein(self) -> Dict[str, float]:
        """Kein Abstand hat hier einen kleinsten Wert, ohne den es nicht geht."""
        return {}

    def nicht_geprueft(self) -> Sequence[str]:
        raise NotImplementedError

    def zeichnung(self) -> List[Sicht]:
        raise NotImplementedError


class Druckverbindung(Verbindung):
    """Holz auf Holz, ohne Stifte -- ``stoffe`` je Rolle: ``holz`` und ``holz_2``."""

    WAHLEN = ("verfahren", "eindrueckung")
    STOSSARTIG = True

    verfahren: Verfahren
    eindrueckung: Eindrueckung
    feuchteklasse: Feuchteklasse

    def beiwerte_anmelden(self) -> None:
        feld = Feld("eta_w", r"\eta_w", EINHEITSLOS, T("Beiwert der Holzfeuchte"), 2, TABELLE_4)
        self.anmelden(feld.kurz, *feld.vorgabe(self.id, self.abschnitt, T("Beiwerte"),
                                               Groesse(self.feuchteklasse.eta_w, feld.einheit)))

    def bezuege(self) -> List[Eingabebezug]:
        """Dazu die Festigkeit quer zur Faser: nur hier zählt sie."""
        return [*super().bezuege(), *(Eingabebezug(f"f_c_90_d_{rolle}", stoff.id_von("f_c_90_d"))
                                      for rolle, stoff in self.stoffe.items())]

    def kraft(self, k: Verbindungskombination) -> float:
        """Was eine Kombination auf die Fuge drückt, N -- negativ, wo sie abhebt."""
        raise NotImplementedError

    def fuellen(self, b: Verbindungsbefund, e: Eingaben) -> None:
        b.bausteine = b.form.bausteine()
        b.wirkungen = {k.kennung: Druckwirkung(self.kraft(k)) for k in self.kombinationen}
        b.hinweise = self.hinweise(b.form, e)

    def hinweise(self, f: Druckform, e: Eingaben) -> List[str]:
        """Was auffällt, ohne ein Nachweis zu sein."""
        saetze = []
        for flaeche in f.flaechen():
            if isinstance(flaeche, Stirnflaeche):
                continue
            stoff = self.stoffe[flaeche.rolle]
            tafel, ist = HOLZSORTEN[stoff.sorte].f_c_90_d, e.g(f"f_c_90_d_{flaeche.rolle}").si / 1e6
            zaehlt = not f.anhang_c and flaeche.tafelwert(stoff.sorte, f.groesser) is None
            if abs(ist - tafel) > TOLERANZ and not zaehlt:
                saetze.append(T(
                    "Am Material «{name}» ist f_c,90,d auf {ist:.2f} N/mm² geändert. Das zählt hier "
                    "nicht: für diese Lage gilt der Wert der Norm für {sorte}.", name=stoff.name,
                    ist=ist, sorte=stoff.sorte))
        return saetze

    def form_schreiben(self, b: Verbindungsbefund, e: Eingaben, p: Protokoll,
                       w: Zwischenwerte) -> None:
        self.lage_schreiben(b.form, p)
        if self.eindrueckung is Eindrueckung.GROESSER:
            p.annahme(T("Grössere Eindrückungen des Holzes schaden dem Tragwerk nicht: das ist "
                        "nachgewiesen."))

    def lage_schreiben(self, f: Any, p: Protokoll) -> None:
        """Was worauf liegt."""
        raise NotImplementedError


Zahl = Callable[[str], float]
Wahlen = Mapping[str, Any]
