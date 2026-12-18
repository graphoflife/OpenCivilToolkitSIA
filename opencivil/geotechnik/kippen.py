"""
opencivil/geotechnik/kippen.py -- das Kippen eines Flachfundaments auf seinem Baugrund.

VERANTWORTUNG:
Der Nachweis :class:`Kippen`: je Kombination die Ausmitte der Last an der
Sohle gegen die Grenzausmitte, als Grenzzustand Typ 1 (SIA 267:2013,
8.5.3.6, (38), (39)). Die Regel steht in
:mod:`~opencivil.geotechnik.ausmitte`, wie für das Fundament aus Stahlbeton:
am Streifen |e_b| ≤ b/3, am Rechteck (e_b/b)² + (e_L/L)² ≤ 1/9. Ohne
Moment steht die Last mittig, und es gibt nichts nachzuweisen.

Die Kombination ist dieselbe wie für Grundbruch und Gleiten. Fürs Kippen
gehört sie nach Typ 1 gebildet (SIA 260:2013, Tabelle 1): das sagt die
Herleitung als Annahme. Seit 2026-12-18; vorher prüfte der Grundbruch das
Kippen nicht.

EINHEITEN:
SI-Basis; am Streifen je Meter.
"""

from __future__ import annotations

from opencivil.core.berechnung import Ausfuehrung, Eingaben
from opencivil.core.einheiten import M
from opencivil.core.nachweis import UNBESCHRAENKT, Fallausgang
from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T, normstelle
from opencivil.geotechnik import ausmitte
from opencivil.geotechnik.fundament import Fundamentnachweis, Kombination

#: Der Satz, wo eine Kombination kein Moment hat: ihre Last steht mittig.
OHNE_MOMENT = T("Ohne Moment steht die Last mittig → kein Nachweis.")


class Kippen(Fundamentnachweis):
    """
    Die Ausmitte der Last an der Sohle je Kombination, höchstens die
    Grenzausmitte (SIA 267:2013, 8.5.3.6): die Fuge klafft dann höchstens
    bis zur Achse des Fundaments. Er liest nur die Masse, nicht den Boden.
    """

    THEMA = T("Kippen", zusammenhang="fundament")
    LANGNAME = T("Kippen des Fundaments")
    ART = "KF"
    FELD = "kippen"
    MASSE = ("b", "L")

    def pruefe(self, e: Eingaben, p: Protokoll) -> Ausfuehrung:
        p.titel(T("Kippen des Fundaments"))
        p.erklaerung(
            T("Kippen ist ein Grenzzustand Typ 1: die Last muss so nahe bei der Mitte der Sohle "
              "stehen, dass die Fuge höchstens bis zur Achse des Fundaments klafft. Ihre "
              "Ausmitte ist darum höchstens die Grenzausmitte, die doppelte Kernweite.")
        )
        p.annahme(T("Die Kombination gilt für Grundbruch, Gleiten und Kippen zugleich. Fürs "
                    "Kippen gehört sie nach Typ 1 gebildet ({stelle}): mit Werten nach Typ 2, "
                    "etwa N mit 1.35·G, wäre die haltende Normalkraft zu gross.",
                    stelle=normstelle(ausmitte.REFERENZ_TYP_1)))

        def ein_teil(k: Kombination) -> Fallausgang:
            zw = Zwischenwerte(f"{self.id}.{k.kennung}")
            p.titel(T("Kippen – {k.name}", k=k), ebene=3)
            if not k.ausmittig:
                p.text(OHNE_MOMENT)
                return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=OHNE_MOMENT)
            N = zw.wert("N_Ed", "N_{Ed}", k.N_Ed, 1, T("Einwirkung normal zur Sohle"))
            p.wert(N, titel=T("Einwirkung normal zur Sohle"))
            e_b, e_L = self.ausmitten_schreiben(p, zw, k, N)
            if e_L is None:
                v = ausmitte.kippen_schreiben(p, zw, e_x=e_b, B_x=e["b"], einheit=M, stellen=3)
            else:
                v = ausmitte.kippen_schreiben(p, zw, e_x=e_b, B_x=e["b"], e_y=e_L, B_y=e["L"])
            v.zeile(p, self.d_ausnutzung[k.name])
            return Fallausgang(ausgang=v,
                               begruendung=T("Ausmitte der Resultierenden an der Sohle."))

        return self.je_teil(p, self.kombinationen, ein_teil)
