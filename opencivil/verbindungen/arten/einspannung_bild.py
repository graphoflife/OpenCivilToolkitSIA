"""
opencivil/verbindungen/arten/einspannung_bild.py -- Ansicht und Grundriss eines eingespannten Stützenfusses.

VERANTWORTUNG:
Das Bild des Stützenfusses (:mod:`.stuetzenfuss_bild`) mit den Ankern und
ihren Abständen; im Grundriss die zwei Streifen unter den Flanschen statt der
ganzen Fläche. Wie tief ein Anker reicht, zeigt es nicht: er läuft bis an den
unteren Rand des Bilds, sonst wäre daneben nichts mehr zu erkennen.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, List

from opencivil.verbindungen.arten import stuetzenfuss_bild
from opencivil.verbindungen.arten.stuetzenfuss_bild import ansicht, grundriss
from opencivil.verbindungen.raumbild import UEBER_ECK, Raumbild
from opencivil.verbindungen.zeichnung import Mass, Punkt, Rolle, Sicht

if TYPE_CHECKING:
    from opencivil.verbindungen.arten.einspannung import Form

#: Wie breit eine Mutter ist und wie hoch, bezogen auf den Durchmesser.
MUTTER, MUTTERHOEHE = 1.6, 0.8


def bild(f: "Form") -> List[Sicht]:
    """Die Ansicht und darunter der Grundriss."""
    a, mm = f.anker, 1e3
    d, x, e = a.d * mm, f.z_t * mm, a.e * mm
    klein = {k: v * mm for k, v in f.zu_nah().items()}
    oben = (f.t_m + f.t) * mm
    von_der_seite = ansicht(f)
    tief = min(p[1] for t in von_der_seite.teile for p in t.get("flaeche", []))
    for s in (-x, x):
        von_der_seite.rechteck(Rolle.SCHRAUBE, (s - d / 2.0, s + d / 2.0), (tief, oben + 1.5 * d))
        von_der_seite.rechteck(Rolle.SCHRAUBE, (s - MUTTER * d / 2.0, s + MUTTER * d / 2.0),
                               (oben, oben + MUTTERHOEHE * d))
    von_oben = grundriss(f, _streifen)
    reihe = [(i * a.p - a.breite / 2.0) * mm for i in range(a.n)]
    for s in (-x, x):
        for y in reihe:
            von_oben.kreis(Rolle.SCHRAUBE, (s, y), d / 2.0)
    von_oben.masse += [Mass("e_A", x, x + e, False, 1, klein.get("e_A")),
                       Mass("p_A", reihe[0], reihe[1], True, 1, klein.get("p_A"))]
    return [von_der_seite, von_oben]


def _streifen(f: "Form") -> List[List[Punkt]]:
    """Die Streifen unter den zwei Flanschen."""
    a, mm = f.aufstand(f.c), 1e3
    innen, aussen, v = a.l_s / 2.0 * mm, (a.l_s / 2.0 + a.d_f) * mm, a.b_f / 2.0 * mm
    return [[(s * innen, -v), (s * aussen, -v), (s * aussen, v), (s * innen, v)] for s in (-1.0, 1.0)]


def raum(f: "Form") -> Raumbild:
    a, mm = f.anker, 1e3
    d, oben, r = a.d * mm, (f.t_m + f.t) * mm, stuetzenfuss_bild.raum(f)
    tief = min(p[2] for k in r.koerper for p in k.get("grund", []))
    for x in (-f.z_t * mm, f.z_t * mm):
        for y in ((i * a.p - a.breite / 2.0) * mm for i in range(a.n)):
            r.stift((x, y, tief), (x, y, oben + 1.5 * d), d)
            r.stift((x, y, oben), (x, y, oben + MUTTERHOEHE * d), MUTTER * d * UEBER_ECK, 6)
    return r
