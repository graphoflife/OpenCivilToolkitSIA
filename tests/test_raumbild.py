"""
Die Verbindungen im Raum: jede Art gibt Körper, und sie sind so gross wie das
ebene Bild. Gezeichnet und gedreht wird in web/js/vb_raum.js.
"""

import math
import unittest

from opencivil.projekt.beispiele import beispiel, pruefprojekt
from opencivil.projekt.verbindung import Verbindungsart
from opencivil.verbindungen.raumbild import Raumbild, zwischen
from opencivil.verbindungen.zeichnung import Rolle

#: Was in beiden Bildern gleich weit reicht. Schrauben haben im Raum runde Köpfe, und
#: Schlitze und verdeckte Linien gibt es dort nicht.
KOERPER = {Rolle.TRAGEND, Rolle.TRAEGER, Rolle.BLECH, Rolle.HOLZ, Rolle.LASCHE, Rolle.BETON, Rolle.MOERTEL}


def ecken(teil):
    """Alle Ecken eines Körpers, bei einem Stift seine zwei Enden."""
    if "von" in teil:
        return [teil["von"], teil["bis"]]
    return [*teil["grund"], *([a + b for a, b in zip(p, teil["weg"])] for p in teil["grund"])]


def spanne(werte):
    werte = list(werte)
    return min(werte), max(werte)


class TestRaumbild(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.formen = [(v.art, v.name, v.form()) for p in (beispiel(), pruefprojekt())
                      for v in p.verbindungen]

    def test_jede_art_steht_im_raum(self):
        self.assertEqual({art for art, *_ in self.formen}, set(Verbindungsart))
        for art, name, form in self.formen:
            with self.subTest(name):
                # Die Anschlüsse eines Knotens kennt nur der Aufbau: sein ganzes Bild prüft test_stahlknoten.
                self.assertGreaterEqual(len(form.raumbild().als_liste()), 1 if art is Verbindungsart.STAHLKNOTEN else 2)

    def test_die_koerper_sind_so_gross_wie_die_ansicht(self):
        """Was die Ansicht zeigt, reicht im Raum gleich hoch und mindestens so weit nach links und rechts."""
        for _, name, form in self.formen:
            sicht, koerper = form.zeichnung()[0], form.raumbild().als_liste()
            for rolle in KOERPER:
                eben = [p for t in sicht.teile if t["rolle"] == rolle.value for p in t.get("flaeche", [])]
                if not eben:
                    continue
                raum = [p for t in koerper if t["rolle"] == rolle.value for p in ecken(t)]
                with self.subTest(name, rolle=rolle.value):
                    (l, r), (u, o) = (spanne(p[i] for p in eben) for i in (0, 1))
                    (l_3, r_3), (u_3, o_3) = (spanne(p[i] for p in raum) for i in (0, 2))
                    self.assertAlmostEqual(u, u_3, delta=0.01)
                    self.assertAlmostEqual(o, o_3, delta=0.01)
                    self.assertLessEqual(l_3, l + 0.01)
                    self.assertGreaterEqual(r_3, r - 0.01)

    def test_jeder_koerper_hat_einen_inhalt(self):
        for _, name, form in self.formen:
            for teil in form.raumbild().als_liste():
                with self.subTest(name, teil=teil):
                    lang = teil["weg"] if "weg" in teil else [b - a for a, b in zip(teil["von"], teil["bis"])]
                    self.assertGreater(math.hypot(*lang), 0.5)

    def test_eine_schraube_klemmt_zwischen_kopf_und_mutter(self):
        r = Raumbild()
        r.schraube((0.0, -5.0, 0.0), (0.0, 15.0, 0.0), 20.0)
        schaft, kopf, mutter = r.als_liste()
        self.assertEqual((schaft["von"][1], schaft["bis"][1], schaft["r"]), (-5.0, 15.0, 10.0))
        self.assertEqual((kopf["von"][1], kopf["bis"][1]), (-19.0, -5.0))
        self.assertEqual((mutter["von"][1], mutter["bis"][1]), (15.0, 29.0))
        self.assertEqual(kopf["ecken"], 6)

    def test_die_ausklinkung_schneidet_das_profil(self):
        quadrat = [(0.0, 0.0), (10.0, 0.0), (10.0, 10.0), (0.0, 10.0)]
        self.assertEqual(spanne(z for _, z in zwischen(quadrat, 2.0, 7.0)), (2.0, 7.0))
        self.assertEqual(spanne(x for x, _ in zwischen(quadrat, 2.0, 7.0)), (0.0, 10.0))


if __name__ == "__main__":
    unittest.main()
