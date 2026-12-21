"""
opencivil/geotechnik/tragfaehigkeit.py -- die Tragfähigkeitsfaktoren N_q und N_c, das Abscheren.

VERANTWORTUNG:
N_q und N_c für einen Reibungswinkel phi, nach Kap. 9.2.6 in Lang, Huder,
Amann, Puzrin: Bodenmechanik und Grundbau, 8. Aufl. 2007::

    N_q = e^(pi tan phi) · tan²(45° + phi/2)
    N_c = (N_q - 1) / tan phi

Dazu, wie der Boden bricht (:class:`Abscheren`, Kap. 9.2.7): allgemein, mit
dem ganzen Gleitkörper, oder örtlich -- dann zählen φ'_k und c'_k nur zu
2/3 (:data:`ABSCHEREN`), wie Terzaghi es empfahl. Der Teil gilt für den
Winkel selbst, nicht für seinen Tangens: so rechnet das Buch im Beispiel
17.14, 36° werden 24°.

Unter einem Fundament (:mod:`~opencivil.geotechnik.grundbruch`) und am Fuss
eines Pfahls (:mod:`~opencivil.pfahl.aussen`) dieselben Formeln und dieselbe
Wahl -- darum in einem Modul, das keinem der beiden gehört. Bis 2026-12-18
standen Wahl und Teil beim Pfahl.

EINHEITEN:
SI-Basis; der Winkel in rad.
"""

from __future__ import annotations

import math
from typing import Tuple

from opencivil.core.protokoll import Protokoll, Zwischenwerte
from opencivil.core.sprache import T
from opencivil.core.wahl import Wahl
from opencivil.core.wert import Wert

#: Die Tragfähigkeitsfaktoren im Buch.
KAP_FAKTOREN = "Kap. 9.2.6"

#: Allgemeines und örtliches Abscheren im Buch.
KAP_ABSCHEREN = "Kap. 9.2.7"

#: Örtliches Abscheren: φ'_k und c'_k zählen nur zu diesem Teil (Kap. 9.2.7).
ABSCHEREN = 2.0 / 3.0


class Abscheren(Wahl):
    """
    Wie der Boden bricht, wo er drainiert trägt -- unter einem Fundament
    oder am Fuss eines Pfahls (Dateikopf). Örtlich bricht er schon an der
    Kante, bevor sich der Gleitkörper bis zur Oberfläche ausbildet: in
    weichen Tonen und locker gelagerten Böden, neben einem Graben, am Fuss
    eines Pfahls, wo der volle Spitzendruck erst bei grossen Setzungen
    käme (Kap. 9.2.7, 12.5).
    """

    OERTLICH = ("oertlich", T("örtlich"),
                T("Örtliches Abscheren: 2/3 von φ'_k und c'_k (Kap. 9.2.7, "
                  "12.5)"))
    ALLGEMEIN = "allgemein", T("allgemein"), T("Allgemeines Abscheren: φ'_k und c'_k")


#: Darüber wüchse N_q über jede Zahl: e^(π·tan φ).
HOECHSTENS = math.radians(89.0)


def tragfaehigkeitsfaktoren(p: Protokoll, werte: Zwischenwerte, phi: Wert) -> Tuple[Wert, Wert]:
    """
    N_q und N_c für den Reibungswinkel ``phi`` (Kap. 9.2.6), in die
    Herleitung geschrieben -- unter einem Fundament und am Fuss eines Pfahls
    dieselben Formeln (:mod:`opencivil.pfahl.aussen`). ``phi`` grösser als null.
    """
    if phi.groesse.si > HOECHSTENS:
        raise ValueError(T("Der Reibungswinkel liegt mit {phi}° so nahe bei 90°, dass die "
                           "Formeln keine brauchbare Zahl mehr geben – φ'_k und γ_φ prüfen.",
                           phi=phi.formatiert()))
    tan_phi = math.tan(phi.groesse.si)
    n_q = math.exp(math.pi * tan_phi) * math.tan(math.pi / 4 + phi.groesse.si / 2) ** 2
    N_q = werte.zahl("N_q", "N_q", n_q, T("Tragfähigkeitsfaktor der seitlichen Auflast"),
                     stellen=2)
    p.formel(N_q, r"e^{\pi \tan @phi} \cdot \tan^{2}\left(45^\circ + \frac{@phi}{2}\right)",
             {"phi": phi}, titel=T("Tragfähigkeitsfaktor der seitlichen Auflast"),
             referenz=KAP_FAKTOREN, name="Tragfähigkeitsfaktor N_q")
    N_c = werte.zahl("N_c", "N_c", (n_q - 1.0) / tan_phi,
                     T("Tragfähigkeitsfaktor der Kohäsion"), stellen=2)
    p.formel(N_c, r"\frac{@N_q - 1}{\tan @phi}", {"N_q": N_q, "phi": phi},
             titel=T("Tragfähigkeitsfaktor der Kohäsion"), referenz=KAP_FAKTOREN,
             name="Tragfähigkeitsfaktor N_c")
    return N_q, N_c
