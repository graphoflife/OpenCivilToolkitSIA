"""
Der Beton der Winkelstützmauer (opencivil/stuetzmauer/schnitte.py, beton.py):
was in Wand und Fussplatte wirkt, gegen die Handrechnung und gegen ein
Integral über schmale Streifen -- auch mit Schichten, Wasser, geneigtem
Gelände und klaffender Fuge --, dazu die Nachweise in der App.
"""

import math
import unittest

from opencivil.erddruck.wand import Schicht
from opencivil.projekt import Projekt
from opencivil.projekt.datenfassung import bewehrte_stuetzmauern
from opencivil.stuetzmauer import schnitte
from opencivil.stuetzmauer.geometrie import Winkelform
from opencivil.stuetzmauer.kraefte import (
    Gruppe, Kopflast, Mauer, Mauerdruck, Sohlfall, Wasserstand, rechne,
)
from opencivil.stuetzmauer.schnitte import (
    Bewehrung, Kragarm, Laengslage, Lage, Posten, Schnitt, beton, stellen,
)
from opencivil.web import dienst

from tests.test_stuetzmauer import FORM, mauer
from tests.test_stuetzmauer_app import gerechnet, mauer as eintrag, unfertig

BEWEHRUNG = Bewehrung(phi=dict.fromkeys(Lage, 0.016), s=dict.fromkeys(Lage, 0.15),
                      c=dict.fromkeys(Lage, 0.04), phi_l=0.012, s_l=0.15)


def am_hang(**dazu):
    """Zwei Schichten, Wasser hinten und vorn, 10° Hang, eine geneigte Vorderseite, Lasten am Kopf."""
    return Mauer(**{
        "form": Winkelform(H=5.0, d_o=0.3, d_u=0.5, h_F=0.6, l_V=1.2, l_H=3.0), "t": 1.6,
        "schichten": (Schicht("Kies", 2.5, 20.0, 21.0, phi_k=34.0),
                      Schicht("Schutt", 9.0, 21.0, 22.0, phi_k=35.0, c_k=4.0)),
        "gamma_beton": 25.0, "beta": 10.0, "q_G": 2.0, "q_Q": 5.0,
        "kopf": Kopflast(N_G=5.0, H_G=1.0, M_G=2.0, N_Q=3.0, H_Q=1.5, M_Q=1.0),
        "wasser": Wasserstand(3.0, 0.5), **dazu})


def integral(f, von, bis, n=4000):
    """Mittelpunktsregel."""
    dx = (bis - von) / n
    return sum(f(von + (i + 0.5) * dx) for i in range(n)) * dx


class TestWand(unittest.TestCase):

    def schnitt(self, m, s):
        [q] = schnitte.schnitte(beton(rechne(m), BEWEHRUNG), Kragarm.WAND, s)
        return q

    def test_die_handrechnung(self):
        """Erhöht aktiv, K = 5/12: V = K·(20·z²/2 + 10·z), M = K·(20·z³/6 + 10·z²/2), mal 1.35."""
        for s in (0.0, 1.2):
            z = 3.6 - s
            with self.subTest(s=s):
                q = self.schnitt(mauer(), s)
                self.assertAlmostEqual(q.V / 1e3, 1.35 * 5 / 12 * (10 * z ** 2 + 10 * z), places=6)
                self.assertAlmostEqual(q.M / 1e3, 1.35 * 5 / 12 * (20 * z ** 3 / 6 + 5 * z ** 2),
                                       places=6)
                self.assertIs(q.lage, Lage.WAND_HINTEN)

    def test_schichten_wasser_und_kopf(self):
        """Der Verlauf bis in jede Tiefe, auch mitten in einer Strecke, gegen das Integral."""
        m = am_hang()
        b = beton(rechne(m), BEWEHRUNG)

        def druck(z):
            for s in b.wanddruck.strecken:
                if s.oben <= z <= s.unten:
                    a = (z - s.oben) / s.laenge
                    e = lambda paar: paar[0] + a * (paar[1] - paar[0])
                    return 1.35 * (e(s.e_h) + e(s.e_h_q)) + m.beiwerte.gamma_W * e(s.w)
            raise AssertionError(z)

        for s in (0.0, 1.1, 2.3, 3.7):
            z = m.form.h_W - s
            with self.subTest(s=s):
                [q] = schnitte.schnitte(b, Kragarm.WAND, s)
                H, M = 1.35 * 1.0 + 1.5 * 1.5, 1.35 * 2.0 + 1.5 * 1.0
                self.assertAlmostEqual(q.V / 1e3, integral(druck, 0.0, z) + H, places=2)
                self.assertAlmostEqual(q.M / 1e3, integral(lambda t: druck(t) * (z - t), 0.0, z)
                                       + H * z + M, places=2)

    def test_die_dicke_nimmt_nach_oben_ab(self):
        form = am_hang().form
        self.assertAlmostEqual(Kragarm.WAND.dicke(form, 0.0), 0.5)
        self.assertAlmostEqual(Kragarm.WAND.dicke(form, form.h_W), 0.3)


class TestFussplatte(unittest.TestCase):

    def test_die_handrechnung_hinten(self):
        """Gewicht günstig, ohne Verkehr: 82 kN/m² von oben über 2.4 m, dagegen die Pressung."""
        b = beton(rechne(mauer()), BEWEHRUNG)
        [fall] = [f for f in b.faelle if f.sohle.fall is Sohlfall.INF and not f.dazu]
        N = 233.8
        M = 27.0 * 0.85 - 172.8 * 0.5 + 1.35 * 5 / 12 * (640.0 / 3.0 + 80.0)
        self.assertAlmostEqual(fall.sohle.N, N, places=6)
        self.assertAlmostEqual(fall.sohle.M, M, places=6)
        [q] = [q for q in schnitte.schnitte(b, Kragarm.HINTEN, 0.0) if q.fall is fall]
        # Die Resultierende steht im Kern: die Pressung ist ein Trapez, der Schnitt 0.7 m vor der Mitte.
        self.assertLess(M / N, 3.4 / 6.0)
        hinten = N / 3.4 - 6.0 * M / 3.4 ** 2
        schnitt = N / 3.4 + 12.0 * M * 0.7 / 3.4 ** 3
        self.assertAlmostEqual(q.V / 1e3, 82.0 * 2.4 - (hinten + schnitt) / 2.0 * 2.4, places=5)
        self.assertAlmostEqual(q.M / 1e3, 82.0 * 2.4 ** 2 / 2.0
                               - 2.4 ** 2 * (2.0 * hinten + schnitt) / 6.0, places=5)
        self.assertIs(q.lage, Lage.PLATTE_OBEN)

    def test_gegen_das_integral(self):
        """Je Fall, vorn und hinten, an zwei Schnitten: die Lasten in schmalen Streifen aufsummiert."""
        for m in (am_hang(), am_hang(beta=0.0, wasser=None), mauer()):
            b = beton(rechne(m), BEWEHRUNG)
            form, tan_b = m.form, math.tan(math.radians(m.beta))

            def boden(oben, spiegel):
                """Was zwischen ``oben`` und der Oberseite der Platte je m² liegt, in kN/m²."""
                last, z = 0.0, 0.0
                for s in m.schichten:
                    a, u = max(z, oben), min(z + s.dicke, form.h_W)
                    z += s.dicke
                    if u > a:
                        w = min(max(spiegel, a), u)
                        last += s.gamma * (w - a) + s.gamma_g * (u - w)
                return last

            for fall in b.faelle:
                gamma = fall.gamma(Gruppe.GEWICHT)
                verkehr = m.beiwerte.gamma_Q if any("Auflast" in n for n in fall.dazu) else 0.0

                def unten(x):
                    p = fall.sohle.pressung.sigma(form.B / 2.0 - x) / 1e3
                    if m.wasser is None:
                        return p
                    h_v, h_h = (form.H - t for t in (m.spiegel_vorn, m.spiegel_hinten))
                    return p + fall.gamma(Gruppe.AUFTRIEB) * m.wasser.gamma_w * (
                        h_v + (h_h - h_v) * x / form.B)

                def oben(x):
                    if x < form.l_V:
                        return gamma * (25.0 * form.h_F + boden(form.H - m.t, m.spiegel_vorn))
                    return (gamma * (25.0 * form.h_F + boden(0.0, m.spiegel_hinten) + m.q_G
                                     + m.schichten[0].gamma * (x - form.x_R) * tan_b)
                            + verkehr * m.q_Q)

                for s in (0.0, 0.4):
                    with self.subTest(beta=m.beta, fall=str(fall.name), s=s):
                        [q] = [q for q in schnitte.schnitte(b, Kragarm.VORN, s) if q.fall is fall]
                        x0 = form.l_V - s
                        V = integral(lambda x: unten(x) - oben(x), 0.0, x0)
                        M = integral(lambda x: (unten(x) - oben(x)) * (x0 - x), 0.0, x0)
                        self.assertAlmostEqual(q.V / 1e3, abs(V), places=2)
                        self.assertAlmostEqual(q.M_mit_vorzeichen / 1e3, M, places=2)
                        [q] = [q for q in schnitte.schnitte(b, Kragarm.HINTEN, s) if q.fall is fall]
                        x0, E = form.x_R + s, 1.35 * b.E_v
                        V = integral(lambda x: oben(x) - unten(x), x0, form.B) + E
                        M = integral(lambda x: (oben(x) - unten(x)) * (x - x0), x0, form.B)
                        self.assertAlmostEqual(q.V / 1e3, abs(V), places=2)
                        self.assertAlmostEqual(q.M_mit_vorzeichen / 1e3, M + E * (form.B - x0),
                                               places=2)

    def test_jede_auswahl_mit_beiden_gewichten(self):
        """Zwei veränderliche lotrechte Lasten, zwei Gewichte: acht Fälle, jeder anders."""
        b = beton(rechne(am_hang(erdwiderstand=True)), BEWEHRUNG)
        self.assertEqual(len({(f.sohle.fall, f.dazu) for f in b.faelle}), 8)
        self.assertFalse([e for f in b.faelle for e, _ in f.sohle.posten
                          if e.gruppe is Gruppe.WIDERSTAND])

    def test_dreht_das_moment_zieht_die_andere_lage(self):
        for arm, lage in ((Kragarm.WAND, Lage.WAND_VORN), (Kragarm.VORN, Lage.PLATTE_OBEN),
                          (Kragarm.HINTEN, Lage.PLATTE_UNTEN)):
            q = Schnitt(arm, 0.0, 0.4, (Posten("x", 1.0, -2.0, 1.5),), None)
            self.assertIs(q.lage, lage)
            self.assertEqual(q.M, 3000.0)

    def test_ohne_platte_kein_schnitt(self):
        ohne = Winkelform(H=4.0, d_o=0.3, d_u=0.3, h_F=0.4, l_V=0.0, l_H=2.4)
        self.assertEqual(stellen(Kragarm.VORN, ohne), [])
        self.assertEqual(len(stellen(Kragarm.HINTEN, ohne)), 1 + schnitte.WEITERE)
        self.assertEqual(stellen(Kragarm.VORN, FORM, 0.8), [])


class TestBewehrung(unittest.TestCase):

    def test_die_statische_hoehe(self):
        """Aussen nehmen die Längseisen ihren Durchmesser weg."""
        self.assertAlmostEqual(BEWEHRUNG.d(Lage.WAND_HINTEN, 0.3), 0.252)
        aussen = Bewehrung(**{**vars(BEWEHRUNG), "laengs": Laengslage.AUSSEN})
        self.assertAlmostEqual(aussen.d(Lage.WAND_HINTEN, 0.3), 0.240)

    def test_die_regeln(self):
        """Zu weit geteilt und zu wenig längs: je ein Hinweis; sonst keiner."""
        befund = rechne(mauer())
        self.assertEqual(schnitte.regeln(beton(befund, BEWEHRUNG)), [])
        weit = Bewehrung(**{**vars(BEWEHRUNG), "s": {**BEWEHRUNG.s, Lage.WAND_VORN: 0.35},
                            "phi_l": 0.006})
        [abstand, laengs] = schnitte.regeln(beton(befund, weit))
        self.assertIn("Wand vorn: die Stäbe liegen 350 mm auseinander", abstand)
        self.assertIn("höchstens 300 mm", abstand)
        self.assertIn("weniger als 20 %", laengs)


def beton_urteile(p, z):
    return {u["name"]: float(u["erfuellungsgrad"].replace("∞", "inf"))
            for u in gerechnet(p)["urteile"] if u["raum"].startswith(f"stuetzmauer.{z.kennung}.")}


class TestApp(unittest.TestCase):

    def test_die_neue_mauer_haelt(self):
        """Die Vorgaben bewehren die Mauer der Vorgaben: jeder Nachweis im Beton ist erfüllt."""
        grade = beton_urteile(*eintrag())
        self.assertEqual({n.split(" – ")[0] for n in grade},
                         {"Kippen der Mauer", "Resultierende im Kern", "Biegung", "Querkraft",
                          "Druckzonenhöhe", "Sprödes Versagen", "Mindestbewehrung gegen Risse"})
        self.assertGreaterEqual(min(grade.values()), 1.0)

    def test_zu_duenn_ist_falsch(self):
        for felder, wort in (({"d_o": 0.05}, "Die Wand ist mit d_o = 0.05 m zu dünn"),
                             ({"h_F": 0.05}, "Die Fussplatte ist mit h_F = 0.05 m zu dünn")):
            with self.subTest(wort):
                [(grund, falsch)] = unfertig(eintrag(**felder)[0]).values()
                self.assertIn(wort, grund)
                self.assertTrue(falsch)

    def test_mehr_stahl_mehr_widerstand(self):
        wenig, viel = (beton_urteile(*eintrag(phi_wh=phi))["Biegung – Wand"] for phi in (12.0, 16.0))
        self.assertGreater(viel, wenig)

    def test_verlaesst_die_resultierende_die_sohle(self):
        """Dann ist die Fussplatte nicht nachgewiesen; die Wand rechnet weiter."""
        p, z = eintrag(l_H=0.5, l_V=0.3)
        daten = gerechnet(p)
        [biegung] = [u for u in daten["urteile"] if u["name"].startswith("Biegung – Fussplatte")]
        self.assertIn("Die Resultierende verlässt die Sohle", biegung["begruendung"])
        self.assertEqual(daten["unfertige"].get("stuetzmauern"), {} if "stuetzmauern"
                         in daten["unfertige"] else None)

    def test_die_staebe_liegen_im_beton(self):
        p, z = eintrag(d_u=0.5, laengs="aussen")
        d = dienst.ANFRAGEN["zeichnung"]({"projekt": p.als_dict(),
                                          "kennung": z.kennung})["zeichnung"]
        form = z.form()
        self.assertEqual(len(d["bewehrung"]), 8)
        for lage in d["bewehrung"]:
            r = lage["phi"] / 2.0
            for x, y in lage.get("linie", lage.get("punkte")):
                with self.subTest(x=x, y=y):
                    in_wand = (form.vorderseite(min(y, form.h_W)) + r < x < form.x_R - r and y > r)
                    in_platte = r < x < form.B - r and form.h_W + r < y < form.H - r
                    self.assertTrue(in_wand or in_platte)


class TestUebergang(unittest.TestCase):

    def test_eine_mauer_ohne_bewehrung_bekommt_die_vorgaben(self):
        p, z = eintrag()
        stahl = z.stahl
        roh = p.als_dict()
        neu = ("stahl", "c_W", "c_o", "c_u", "laengs", "rissanforderung", "D_max")
        alt = {k: v for k, v in roh["stuetzmauern"][0].items()
               if k not in neu and not k.startswith(("phi_", "s_")) or k == "s_zul"}
        gebracht, [satz] = bewehrte_stuetzmauern(
            {"projekte": [{**roh, "stuetzmauern": [alt]}, {"name": "leer"}]})
        self.assertEqual(gebracht["projekte"][0]["stuetzmauern"][0], roh["stuetzmauern"][0])
        self.assertEqual(gebracht["projekte"][0]["stuetzmauern"][0]["stahl"], stahl)
        self.assertIn("'Mauer'", satz)
        self.assertEqual(bewehrte_stuetzmauern({"projekte": [{"name": "leer"}]})[1], [])


if __name__ == "__main__":
    unittest.main()
