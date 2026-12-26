"""
opencivil/verbindungen/nachweise_knotenblech.py -- ein Knotenblech unter Druck.

VERANTWORTUNG:
Zwischen seiner Naht und dem Anfang des Stabs steht ein Knotenblech frei. Unter
Druck knickt dort der Streifen, auf den sich die Kraft ausbreitet (``b_eff``).

NACH VORGABE, NICHT NACHGESCHLAGEN:
Die SIA 263 nennt für ein Knotenblech keine Knicklänge. Hier ist es das
1.2-Fache des freien Stücks in der Achse des Stabs: das Blech hängt nur an einem
Rand, und das Ende des Stabs kann quer ausweichen. Den Beiwert und den Streifen
gibt der Vergleich mit Versuchen bei Dowswell, «Effective Length Factors for
Gusset Plate Buckling», Engineering Journal 43 (2006), S. 91–102: für ein Blech
an einem Rand trägt er im Mittel das 2.4-Fache des Gerechneten.

Der Vergleich gilt nur für mittige Stäbe. Liegt der Stab auf einer Seite des
Blechs, biegt er es quer: dann bleibt der Nachweis offen.

EINHEITEN:
SI-Basis.
"""

from __future__ import annotations

from opencivil.core.nachweis import NICHT_FUEHRBAR, UNBESCHRAENKT, Fallausgang, Vergleich
from opencivil.core.sprache import T
from opencivil.verbindungen.mittel.blechknicken import knickspannung_schreiben
from opencivil.verbindungen.nachweise import NICHTS, OHNE, Verbindungsnachweis, wirkt

#: Die Knicklänge als Vielfaches des freien Stücks -- siehe Dateikopf.
KNICKBEIWERT = 1.2


class Blechknicken(Verbindungsnachweis):
    """Der Streifen des Blechs zwischen Naht und Stab, wenn der Stab drückt."""

    THEMA = T("Knicken des Knotenblechs")
    ART = "Kn"
    FELD = "blechknicken"

    def fall(self, e, p, w, b, wirkung) -> Fallausgang:
        s, streifen = wirkung.schrauben[0], b.bausteine.knickstreifen
        if not wirkt(s):
            return OHNE
        if s.N > -NICHTS:
            return Fallausgang(ausgang=UNBESCHRAENKT, begruendung=T("Das Blech ist nicht gedrückt."))
        if not streifen.mittig:
            return Fallausgang(ausgang=NICHT_FUEHRBAR, begruendung=T(
                "Der Stab liegt nur auf einer Seite des Blechs und biegt es unter Druck quer – das ist hier nicht "
                "geprüft. Mit einem Stab auf beiden Seiten geht der Nachweis."))
        t, b_eff = w.laenge("t", "t", streifen.t), w.laenge("b_eff", "b_{eff}", streifen.b)
        sigma = w.spannung("sigma_K", r"\sigma_{K,Ed}", abs(s.N) / (streifen.t * streifen.b), stellen=1)
        p.formel(sigma, r"\frac{@N}{@t \cdot @b}", {"N": w.kraft("N_Ed", "N_{Ed}", abs(s.N)), "t": t, "b": b_eff},
                 titel=T("Druckspannung im Streifen am Anfang des Stabs"), name="Druckspannung in einem Knotenblech")
        frei = w.laenge("l_frei", "l_{frei}", streifen.frei)
        p.wert(frei, titel=T("Freies Blech zwischen der Naht und dem Stab, in seiner Achse"))
        L_K = w.laenge("L_K", "L_K", KNICKBEIWERT * streifen.frei)
        p.formel(L_K, r"1.2 \cdot @l", {"l": frei}, titel=T("Knicklänge: das Ende des Stabs kann quer ausweichen"),
                 referenz="nach Vorgabe", name="Knicklänge eines Knotenblechs")
        v = Vergleich(sigma, knickspannung_schreiben(
            p, w, L_K=L_K, t=t, f_y=e["f_y_blech"], E=e["E_a_blech"], f_yd=e["f_yd_blech"], kurz="K"))
        v.bedingung(p, T("Druckspannung gegen Knickspannung"))
        return Fallausgang(ausgang=v)
