"""
opencivil/verbindungen/arten/genagelt.py -- was genagelte Verbindungen gemeinsam haben.

VERANTWORTUNG:
Ein Holz, von beiden Seiten durch ein Blech oder eine Lasche genagelt: die
Felder der Nägel, ihre Abstände, ob sie tief genug stecken und sich in der
Mitte nicht zu nahe kommen, und wie steif sie sind. Was ein Nagel trägt, steht
in :mod:`..mittel.nagel`.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from typing import List, Optional

from opencivil.core.berechnung import Eingaben
from opencivil.core.einheiten import MM, N_PRO_MM, N_PRO_MM2, Groesse
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.core.vorgaben import Feld
from opencivil.core.wert import Wert
from opencivil.verbindungen.arten.holzende import TOLERANZ, anzahlfelder
from opencivil.verbindungen.gruppe import Schraubenbild
from opencivil.verbindungen.mittel import nagel
from opencivil.verbindungen.mittel.nagel import Bohrung, Nagel
from opencivil.verbindungen.mittel.stabduebel import Holzabstaende


def nagelfelder() -> List[Feld]:
    """Wie lang die Nägel sind, und wie viele."""
    return [Feld("l", "l", MM, T("Länge eines Nagels"), 0, beschriftung=T("Länge"), schritt=10),
            *anzahlfelder()]


class GenagelteForm:
    """Was die Masse dazu sagen -- vor einer Form aus :mod:`.holzende`."""

    stift: Nagel
    bild: Schraubenbild
    b: float
    zug: bool
    quer: bool

    @property
    def eindringung(self) -> Optional[float]:
        """Wie tief ein Nagel im Holz steckt, m."""
        raise NotImplementedError

    @property
    def duennstes(self) -> float:
        """Die Dicke des dünnsten Holzes, m."""
        return self.b

    @property
    def mindest(self) -> Holzabstaende:
        return nagel.mindestabstaende(self.stift.groesse.d, self.stift.bohrung, ende=self.zug,
                                      rand=self.quer, dicke=self.duennstes * 1e3)

    @property
    def abstandstabelle(self) -> str:
        return self.stift.bohrung.abstandstabelle

    def pruefen(self) -> List[str]:
        """Dazu, ob die Nägel ins Holz passen, und die grössten Abstände."""
        mm, d = 1e3, self.stift.d
        saetze = []
        tief, ab = self.eindringung, nagel.TIEFE_AB * d
        if tief < ab - TOLERANZ:
            saetze.append(T("Die Nägel sind zu kurz: sie stecken {ist:.0f} mm im Holz, es braucht "
                            "mindestens {ab:.0f} mm ({stelle}).", ist=max(tief, 0.0) * mm, ab=ab * mm,
                            stelle=normstelle(self.stift.bohrung.widerstand)))
        elif self.b - tief <= nagel.UEBERGRIFF * d + TOLERANZ:
            saetze.append(T("Die Nägel von beiden Seiten kommen sich zu nahe: von der Spitze bis zur "
                            "anderen Seite braucht es mehr als {ab:.0f} mm, da sind {ist:.0f} mm "
                            "({stelle}). Kürzere Nägel oder ein breiteres Holz helfen.",
                            ab=nagel.UEBERGRIFF * d * mm, ist=(self.b - tief) * mm,
                            stelle=normstelle(nagel.REFERENZ_UEBERGRIFF)))
        for kurz, zahl, ist, bis in (("a_1", self.bild.spalten, self.bild.p_2, nagel.ABSTAND_BIS[0]),
                                     ("a_2", self.bild.reihen, self.bild.p_1, nagel.ABSTAND_BIS[1])):
            if zahl > 1 and ist > bis * d + TOLERANZ:
                saetze.append(T("Der Abstand {zeichen} ist zu gross: höchstens {bis:.0f} mm "
                                "({stelle}).", zeichen=kurz, bis=bis * d * mm,
                                stelle=normstelle(nagel.REFERENZ_UEBERGRIFF)))
        return saetze + super().pruefen()


class MitNaegeln:
    """Was das Bauteil dazu sagt -- vor einer :class:`.holzende.Holzverbindung`."""

    bohrung: Bohrung

    def beiwerte_anmelden(self) -> None:
        super().beiwerte_anmelden()
        self.beiwert_anmelden(Feld("f_uk", "f_{u,k}", N_PRO_MM2, T("Zugfestigkeit der Nägel, mindestens"),
                                   0, nagel.REFERENZ_NAGEL), nagel.F_UK)

    @property
    def steifigkeitstabelle(self) -> str:
        return super().steifigkeitstabelle if self.bohrung.vorgebohrt else nagel.TABELLE_25

    def je_fuge_schreiben(self, f: GenagelteForm, e: Eingaben, p: Protokoll, w: Zwischenwerte) -> Wert:
        """Vorgebohrt wie ein Stabdübel (6.4.3.1.4), sonst nach Tabelle 25."""
        if self.bohrung.vorgebohrt:
            return super().je_fuge_schreiben(f, e, p, w)
        blech = f.lagen.bleche > 0
        beiwert = nagel.VERSCHIEBUNG[blech]
        K = w.wert("K_1", "K_{ser,1}", Groesse(nagel.verschiebungsmodul(self.groesse.d, blech), N_PRO_MM), 0)
        p.formel(K, rf"{beiwert:.0f} \cdot \left(@d\right)^{{1.7}}", {"d": e["d"]}, empirisch={"d": MM},
                 titel=T("Verschiebungsmodul je Nagel und Fuge, längs der Faser"),
                 referenz=nagel.TABELLE_25,
                 name=("Verschiebungsmodul eines Nagels, Stahl–Holz" if blech else
                       "Verschiebungsmodul eines Nagels, Holz–Holz"))
        return K
