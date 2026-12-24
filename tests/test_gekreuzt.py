"""
Gekreuzte Hölzer gegen Zahlen, die von Hand gerechnet sind (SIA 265:2012).

Eine Zange aus zweimal C24 60 × 200 um eine Stütze C24 120 × 200, mit vier
Bolzen M12 4.6, wie sie die Maske vorgibt: im Stab drückt ein Bolzen längs, in
der Stütze quer zur Faser.
"""

import math
import unittest

from opencivil.material.holz import Holzart
from opencivil.projekt import Projekt
from opencivil.verbindungen.gruppe import Schnittkraefte
from opencivil.verbindungen.mittel.holz_an_holz import Einzellagen, Einzeltrag
from opencivil.verbindungen.mittel.stabduebel import Bolzengroesse, Lochwand, Stift
from tests.test_verbindung_app import gerechnet, masse, staende, unfertig, urteile, zeichnung


def kreuz(stab="C24", zweites="C24", bolzen=None, felder=None, **kraefte):
    """Ein Projekt mit einer Kreuzung und einer Kombination."""
    p = Projekt(name="Probe")
    holz = p.holz(stab).kennung
    anderes = holz if zweites == stab else p.holz(zweites).kennung
    v = p.verbindung("Kreuz", art="gekreuzt", holz=holz, holz_2=anderes,
                     gekreuzt={**(felder or {}), "bolzen": bolzen or {}})
    v.kombination("GZT", **{"V": 0.0, **kraefte})
    return p, v


def hoelzer(v):
    """Je Rolle ihr Baustein."""
    teile = v.form().bausteine(lambda rolle: Holzart.NADELHOLZ).stifte.hoelzer
    return {h.rolle: h for h in teile}


class TestBolzen(unittest.TestCase):

    def test_die_zange(self):
        """
        f_h,1 = 25.26 längs, f_h,2 = 16.51 quer, β = 0.654, k = √(4·β/(1 + β))
        = 1.257. t_1,2 = 1.26·1.629·29.05 = 59.6 ≤ 60, t_2,2 = 70.4 ≤ 120: voll.
        k_red = 2^−0.1·(85/120)^0.25 = 0.856. R = 0.73·0.856·2·1.257·4823 =
        7.58 kN, vier davon gegen 20 kN: 1.516.
        """
        p, v = kreuz(N=20.0)
        self.assertAlmostEqual(urteile(gerechnet(p), v)["Bolzen im Holz"], 1.516, delta=0.006)

    def test_der_stab_in_der_mitte(self):
        """
        Aussen liegt nun das quer gedrückte Holz: β = 1.53, k = 1.555, und 60 mm
        liegen zwischen t_1,1 = 28.1 und t_1,2 = 80.5: k_1 = 1.312. R = 6.39 kN.
        """
        p, v = kreuz(felder={"anordnung": "mitte", "b": 120.0, "b_2": 60.0}, N=20.0)
        self.assertAlmostEqual(urteile(gerechnet(p), v)["Bolzen im Holz"], 1.278, delta=0.006)

    def test_nebeneinander_traegt_ein_bolzen_halb_so_viel(self):
        """Eine Fuge statt zwei, beide Hölzer dick genug: 80 ≥ 59.6 und 120 ≥ 80.5 mm."""
        p, v = kreuz(felder={"anordnung": "einzeln", "b": 80.0}, N=10.0)
        self.assertAlmostEqual(urteile(gerechnet(p), v)["Bolzen im Holz"], 1.516, delta=0.006)

    def test_das_duennere_zaehlt(self):
        """
        M16, beide C24 längs: t_1 = 60 gibt wie beim Stoss k = 1.193; vertauscht
        man die Dicken, bleibt es dabei.
        """
        def k(t_1, t_2):
            wand = Lochwand(16.0, 350.0, False, 1, 0.0, 0.0)
            return Einzeltrag(Stift(Bolzengroesse.M16, 400e6), Einzellagen(t_1, t_2), (wand, wand)).k_summe

        self.assertAlmostEqual(k(0.060, 0.120), 1.193, delta=0.001)
        self.assertAlmostEqual(k(0.120, 0.060), k(0.060, 0.120), delta=1e-9)


class TestZweiFasern(unittest.TestCase):

    def test_quer_zum_einen_ist_laengs_zum_anderen(self):
        _, v = kreuz(N=20.0)
        teile = hoelzer(v)
        s = Schnittkraefte(20e3, 0.0, 0.0)
        [k, *_] = v.form().bild.kraefte(s)
        self.assertAlmostEqual(teile["holz"].zur_faser(k), 0.0)
        self.assertAlmostEqual(teile["holz_2"].zur_faser(k), 90.0)

    def test_der_winkel_unter_45_grad(self):
        """Eine Kraft längs des Stabs liegt unter 45°, eine unter 45° längs des zweiten Holzes."""
        for gamma, V, soll in ((45.0, 0.0, 45.0), (135.0, 0.0, 45.0), (135.0, 20.0, 0.0),
                               (45.0, 20.0, 90.0)):
            with self.subTest(gamma=gamma, V=V):
                _, v = kreuz(felder={"gamma": gamma, "h_2": 300.0}, N=20.0, V=V)
                k = v.form().bild.kraefte(Schnittkraefte(20e3, V * 1e3, 0.0))[0]
                self.assertAlmostEqual(hoelzer(v)["holz_2"].zur_faser(k), soll, delta=1e-9)

    def test_das_zweite_holz_haelt_dagegen(self):
        """Was der Stab auf die Bolzen bringt, nimmt das zweite Holz wieder ab, in seinen Achsen."""
        _, v = kreuz(felder={"gamma": 60.0, "h_2": 300.0}, N=20.0)
        s = Schnittkraefte(20e3, 5e3, 800.0)
        teile = hoelzer(v)
        c, q = math.cos(math.radians(60.0)), math.sin(math.radians(60.0))
        for eine, andere in zip(teile["holz"].stiftkraefte(s), teile["holz_2"].stiftkraefte(s)):
            self.assertAlmostEqual(andere.F_x * c - andere.F_z * q, -eine.F_x, delta=1e-6)
            self.assertAlmostEqual(andere.F_x * q + andere.F_z * c, -eine.F_z, delta=1e-6)
            self.assertAlmostEqual(andere.x * c - andere.z * q, eine.x, delta=1e-9)


class TestQuerzug(unittest.TestCase):

    def test_in_der_mitte_eines_hohen_riegels(self):
        """
        Ein Bolzen in halber Höhe: a/h = 0.5, davon reisst die Hälfte auf. 10 kN
        geben 5 kN gegen 8 kN der Verstärkung: 1.6.
        """
        p, v = kreuz(felder={"verstaerkung": "eigene", "R_90": 8.0},
                     bolzen={"groesse": "M16", "reihen": 1, "spalten": 1, "abstaende": "eigene",
                             "a_3": 160.0}, N=10.0)
        self.assertAlmostEqual(urteile(gerechnet(p), v)["Querzug im Holz"], 1.6, delta=1e-6)

    def test_ohne_verstaerkung_offen_im_niedrigen_unnoetig(self):
        """200 mm hoch reichen die Bolzen vom gezogenen Rand über 71 % der Höhe, 400 mm hoch über 61 %."""
        for h_2, soll in ((200.0, "ohne"), (400.0, "offen")):
            with self.subTest(h_2=h_2):
                p, v = kreuz(felder={"h_2": h_2}, N=20.0)
                self.assertEqual(staende(gerechnet(p), v)["Querzug im Holz"], soll)


class TestEintrag(unittest.TestCase):

    def test_was_nicht_geht_steht_rot(self):
        for felder, bolzen, kraefte, satz in (
                ({"h_2": 160.0}, {}, {"N": 5.0}, "Im zweiten Holz ist ein Bolzen zu nah am Rand"),
                ({}, {"abstaende": "eigene", "a_2": 50.0}, {"N": 5.0},
                 "Im zweiten Holz sind zwei Bolzen zu nah beieinander"),
                ({}, {"reihen": 1, "spalten": 1}, {"N": 5.0, "M": 1.0}, "trägt kein Moment"),
                ({"h": 160.0}, {}, {"V": 5.0}, "zu nah am Rand des Holzes")):
            with self.subTest(satz=satz):
                p, _ = kreuz(felder=felder, bolzen=bolzen, **kraefte)
                [(grund, falsch)] = unfertig(p).values()
                self.assertTrue(falsch)
                self.assertIn(satz, str(grund))

    def test_die_regelabstaende_gehen_unter_jedem_winkel(self):
        for gamma in range(30, 151, 5):
            with self.subTest(gamma=gamma):
                p, _ = kreuz(felder={"gamma": float(gamma), "h_2": 400.0}, N=1.0)
                self.assertEqual(unfertig(p), {})

    def test_die_steifigkeit(self):
        """Quer zur Faser halb so steif: 4 Bolzen, 2 Fugen, 0.5·3·√350·12^1.7 = 1917 N/mm je Fuge."""
        p, v = kreuz(N=20.0)
        text = str(gerechnet(p)["protokoll"])
        self.assertIn("15.3", text)

    def test_das_bild(self):
        p, v = kreuz(N=20.0)
        z = zeichnung(p, v)
        self.assertEqual([s["titel"] for s in z["sichten"]],
                         ["Ansicht", "Schnitt durch die Bolzen"])
        h_2 = masse(z)["h_2"]
        self.assertEqual(abs(h_2["bis"] - h_2["von"]), 200.0)


if __name__ == "__main__":
    unittest.main()
