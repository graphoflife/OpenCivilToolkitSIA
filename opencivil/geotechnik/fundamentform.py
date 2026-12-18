"""
opencivil/geotechnik/fundamentform.py -- ein Flachfundament im Grundriss: Rechteck oder Streifen.

VERANTWORTUNG:
Die Wahl :class:`Fundamentform`, die Grundbruch und Setzung teilen. Ein
Rechteck hat eine Breite und eine Länge; ein Streifen ist so lang, dass
seine Enden nicht zählen: L geht gegen unendlich, und gerechnet wird je
Meter Länge.

- Der Grundbruch (:mod:`~opencivil.geotechnik.grundbruch`) rechnet ihn mit
  den Formfaktoren 1 -- die Spalte b/L = 0 der Tabelle 9.2.13 -- und dem
  Widerstand σ_f · b je Meter (Kap. 9.2.11). Kräfte stehen dann in kN/m,
  Momente in kNm/m (:meth:`Fundamentform.einheit`).
- Die Setzung (:mod:`~opencivil.geotechnik.setzung`) rechnet ihn mit dem
  Grenzwert des Einflussfaktors für eine unendlich lange Rechteckfläche.

Bis 2026-12-18 gab es nur das Rechteck: ein Streifenfundament war ein sehr
langes, mit einer Länge von Hand.

EINHEITEN:
Was eine Zahl am Rechteck in kN oder kNm ist, ist sie am Streifen je Meter.
"""

from __future__ import annotations

from opencivil.core.einheiten import KN, KN_PRO_M, KNM, KNM_PRO_M, Einheit
from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl

#: Was eine Kraft oder ein Moment am Streifen ist: dasselbe je Meter Länge.
JE_METER = {KN: KN_PRO_M, KNM: KNM_PRO_M}


class Fundamentform(Wahl):
    """Rechteck oder Streifen -- siehe Dateikopf."""

    RECHTECK = "rechteck"
    STREIFEN = "streifen"

    @property
    def beschriftung(self) -> str:
        return {Fundamentform.RECHTECK: T("Rechteck"),
                Fundamentform.STREIFEN: T("Streifen", zusammenhang="fundament")}[self]

    @property
    def erklaerung(self) -> str:
        return {Fundamentform.RECHTECK: T("Breite und Länge zählen"),
                Fundamentform.STREIFEN: T("So lang, dass die Enden nicht zählen: L geht gegen "
                                          "unendlich")}[self]

    @property
    def streifen(self) -> bool:
        return self is Fundamentform.STREIFEN

    def einheit(self, einheit: Einheit) -> Einheit:
        """
        Die Einheit einer Kraft oder eines Moments an einem Fundament dieser
        Form, die am Rechteck ``einheit`` ist: am Streifen je Meter, kN/m
        statt kN. Was keine Kraft und kein Moment ist, bleibt.
        """
        return JE_METER.get(einheit, einheit) if self.streifen else einheit
