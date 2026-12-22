"""
Die Winkelstützmauer im Kern (opencivil/stuetzmauer/): Gewichte, Erddruck,
Wasser und was davon an der Sohle ankommt.

Die Mauer der Vorgaben ist von Hand nachgerechnet, jede Kraft und jeder
Hebel. Die gedachte lotrechte Ebene am Ende der Fussplatte gibt dasselbe wie
die schräge des Buchs (Kap. 9.3.17). Das Gleichgewicht stimmt auch mit
Schichten, Wasser und geneigtem Gelände.
"""

import math
import unittest

from opencivil.erddruck.wand import Schicht
from opencivil.geotechnik import erddruck as regeln
from opencivil.stuetzmauer.geometrie import Winkelform, ohne_boden
from opencivil.stuetzmauer.kraefte import (
    TRAGSICHERHEIT, Beiwerte, Gruppe, Kopflast, Mauer, Mauerdruck, Sohlfall, Wasserstand, rechne,
    zuschlag,
)

#: Die Form der Vorgaben: 4.0 m hoch, die Sohle 0.7 + 0.3 + 2.4 = 3.4 m breit.
FORM = Winkelform(H=4.0, d_o=0.3, d_u=0.3, h_F=0.4, l_V=0.7, l_H=2.4)
SAND = Schicht("Sand", 10.0, 20.0, 21.0, phi_k=30.0)


def mauer(**dazu):
    """Die Mauer der Handrechnung: Sand mit φ = 30°, 10 kN/m² Verkehr, vorn kein Boden auf der Platte."""
    return Mauer(**{"form": FORM, "t": 0.4, "schichten": (SAND,), "gamma_beton": 25.0,
                    "q_Q": 10.0, **dazu})


def posten(sohle, gruppe):
    return [(e, gamma) for e, gamma in sohle.posten if e.gruppe is gruppe]


class TestHandrechnung(unittest.TestCase):

    def setUp(self):
        self.b = rechne(mauer())

    def test_die_gewichte_und_ihre_hebel(self):
        """Wand 25·0.3·3.6, Platte 25·3.4·0.4, Boden 20·2.4·3.6 -- je in ihrer Mitte."""
        self.assertEqual([k.zeichen for k in self.b.koerper], ["G_W", "G_F", "G_B"])
        for k, (G, x) in zip(self.b.koerper, ((27.0, 0.85), (34.0, 1.7), (172.8, 2.2))):
            with self.subTest(k.zeichen):
                self.assertAlmostEqual(k.G, G, places=9)
                self.assertAlmostEqual(k.x, x, places=9)

    def test_der_erddruck(self):
        """K_a = 1/3: 20·4²/2/3 = 53.33 im Drittel, 10·4/3 = 13.33 in halber Höhe."""
        s = self.b.sohlen[Sohlfall.INF]
        (boden, gamma), = posten(s, Gruppe.ERDDRUCK)
        (auflast, gamma_q), = posten(s, Gruppe.ERDDRUCK_Q)
        self.assertEqual((gamma, gamma_q), (1.35, 1.35))
        for e, H, M in ((boden, 160.0 / 3.0, 640.0 / 9.0), (auflast, 40.0 / 3.0, 80.0 / 3.0)):
            self.assertAlmostEqual(e.H, H, places=6)
            self.assertAlmostEqual(e.M, M, places=6)
            self.assertAlmostEqual(e.N, 0.0, places=9)

    def test_die_sohle_je_fall(self):
        """N, T und M aus den Beiwerten, von Hand: M der Gewichte ist 27·0.85 − 172.8·0.5 = −63.45."""
        M_g, M_e, M_q = 27.0 * 0.85 - 172.8 * 0.5, 1.35 * (640.0 / 9.0 + 80.0 / 3.0), -24.0 * 0.5
        for fall, N, H, M in (
                (Sohlfall.SUP, 1.35 * 233.8 + 1.5 * 24.0, 90.0, 1.35 * M_g + 1.5 * M_q + M_e),
                (Sohlfall.INF, 233.8, 90.0, M_g + M_e),
                (Sohlfall.KIPPEN, 0.9 * 233.8, 90.0, 0.9 * M_g + M_e)):
            with self.subTest(fall.value):
                s = self.b.sohlen[fall]
                self.assertAlmostEqual(s.N, N, places=6)
                self.assertAlmostEqual(s.H, H, places=6)
                self.assertAlmostEqual(s.M, M, places=6)
        # Das Kippen: e = 74.9/210.4 = 0.356 gegen B/3 = 1.133, also 3.18.
        kippen = self.b.sohlen[Sohlfall.KIPPEN]
        self.assertAlmostEqual(FORM.B / 3.0 / kippen.e, 3.18, places=2)

    def test_im_gebrauch_der_erhoehte(self):
        """μ = 0.5 zwischen K_a = 1/3 und K_0 = 1 − sin 30° = 0.5: 5/12."""
        s = self.b.sohlen[Sohlfall.KERN]
        self.assertAlmostEqual(s.H, 5.0 / 12.0 * (160.0 + 40.0), places=6)
        self.assertAlmostEqual(s.N, 233.8, places=6)
        setzung = self.b.sohlen[Sohlfall.SETZUNG]
        self.assertAlmostEqual(setzung.N, 233.8 + 24.0, places=6)

    def test_die_pressung(self):
        """Im Kern die Trapezformel."""
        for fall, s in self.b.sohlen.items():
            with self.subTest(fall.value):
                self.assertAlmostEqual(s.pressung.maximum / 1e3,
                                       s.N / FORM.B + 6.0 * abs(s.M) / FORM.B ** 2, places=6)


class TestGedachteEbene(unittest.TestCase):

    @staticmethod
    def neigung(phi, beta):
        """
        ϑ' der schrägen Ebene, vom Ende der Fussplatte aus gegen die Waagrechte:
        45° + φ/2 + (ε − β)/2 mit sin ε = sin β / sin φ.
        """
        eps = math.degrees(math.asin(min(1.0, math.sin(math.radians(beta))
                                         / math.sin(math.radians(phi)))))
        return 45.0 + phi / 2.0 + (eps - beta) / 2.0

    def test_ihre_neigung_wie_in_der_tabelle(self):
        """Tabelle 9.3.24, φ = 20/30/40°, bei β/φ = 0, 0.2 und 1."""
        for teil, zeile in ((0.0, (55.0, 60.0, 65.0)), (0.2, (58.9, 63.0, 67.3)),
                            (1.0, (90.0, 90.0, 90.0))):
            for phi, soll in zip((20.0, 30.0, 40.0), zeile):
                with self.subTest(phi=phi, teil=teil):
                    self.assertAlmostEqual(self.neigung(phi, teil * phi), soll, delta=0.06)

    def test_lotrecht_wie_schraeg(self):
        """
        Reicht die schräge Ebene bis ins Gelände, gibt sie dieselben Kräfte wie
        die lotrechte und der Boden zwischen beiden als Gewicht.
        """
        for beta in (0.0, 10.0, 20.0):
            with self.subTest(beta=beta):
                hoch = 4.0 + FORM.l_H * math.tan(math.radians(beta))
                b = rechne(mauer(beta=beta, q_Q=0.0))
                lotrecht = b.erddruck.charakteristisch.boden
                winkel = math.radians(self.neigung(30.0, beta))
                h = hoch / (1.0 + math.tan(math.radians(beta)) / math.tan(winkel))
                breit = h / math.tan(winkel)
                self.assertLess(breit, FORM.l_H + 1e-9)
                # Der Kopf der schrägen Ebene liegt über dem Boden auf der Platte:
                # In der Vorzeichenregel der Wand α < 0; an ihr reibt Boden auf Boden, δ = φ.
                alpha, phi = math.pi / 2.0 - winkel, math.radians(30.0)
                E = regeln.aktiv(phi, phi, -alpha, math.radians(beta)) * 0.5 * 20.0 * h ** 2
                E_h, E_v = E * math.cos(phi + alpha), E * math.sin(phi + alpha)
                self.assertAlmostEqual(E_h, lotrecht.h, delta=1e-3 * lotrecht.h)
                self.assertAlmostEqual(E_v, lotrecht.v + 20.0 * hoch * breit / 2.0,
                                       delta=1e-3 * E_v)

    def test_parallel_zum_gelaende(self):
        """Die Kraft auf die lotrechte Ebene läuft parallel zum Gelände (Rankine)."""
        r = rechne(mauer(beta=15.0, q_Q=0.0)).erddruck.charakteristisch.boden
        self.assertAlmostEqual(r.v / r.h, math.tan(math.radians(15.0)), places=6)


class TestGleichgewicht(unittest.TestCase):

    def test_mit_schichten_wasser_und_hang(self):
        """
        Das Gewicht im Block zwischen Vorderkante, gedachter Ebene, Sohle und
        Gelände, Lage für Lage von Hand, ist die Summe der Körper; der Auftrieb
        ist γ_w mal das Wasser unter der Geraden zwischen beiden Spiegeln.
        """
        oben = Schicht("Kies", 2.0, 20.0, 22.0, phi_k=34.0)
        unten = Schicht("Silt", 8.0, 19.0, 20.0, phi_k=28.0)
        b = rechne(mauer(schichten=(oben, unten), beta=10.0, t=1.0,
                         wasser=Wasserstand(1.5, 0.5)))
        G = {k.zeichen: k.G for k in b.koerper}
        self.assertAlmostEqual(G["G_B"], 2.4 * (20.0 * 1.5 + 22.0 * 0.5 + 20.0 * 1.6), places=6)
        self.assertAlmostEqual(G["G_K"], 20.0 * 0.5 * 2.4 ** 2 * math.tan(math.radians(10.0)),
                               places=6)
        # Vorn 0.6 m Boden auf der Platte, 0.5 m davon über dem Spiegel.
        self.assertAlmostEqual(G["G_V"], 0.7 * (19.0 * 0.5 + 20.0 * 0.1), places=6)
        s = b.sohlen[Sohlfall.SETZUNG]
        (auftrieb, _), = posten(s, Gruppe.AUFTRIEB)
        self.assertAlmostEqual(auftrieb.N, -10.0 * 3.4 * (2.5 + 0.5) / 2.0, places=6)
        # Sein Schwerpunkt liegt im Trapez näher bei der tieferen Seite, hinten.
        self.assertAlmostEqual(auftrieb.M / auftrieb.N,
                               1.7 - 3.4 * (0.5 + 2 * 2.5) / (3 * 3.0), places=6)
        wasser = [e for e, _ in posten(s, Gruppe.WASSER)]
        self.assertAlmostEqual(sum(e.H for e in wasser), 5.0 * (2.5 ** 2 - 0.5 ** 2), places=6)
        self.assertAlmostEqual(s.N, sum(e.N * gamma for e, gamma in s.posten), places=9)

    def test_ohne_erddruck_wie_ein_streifen(self):
        """
        Ein Boden, der kaum drückt -- es bleiben die mindestens 5 kN/m² auf 4 m --,
        lässt die Last am Kopf und das Gewicht: N und M wie am Streifen.
        """
        fest = Schicht("Fels", 10.0, 20.0, 21.0, phi_k=30.0, c_k=500.0)
        b = rechne(mauer(schichten=(fest,), q_Q=0.0, druck_gebrauch=Mauerdruck.AKTIV,
                         kopf=Kopflast(N_G=100.0, H_G=10.0, M_G=5.0)))
        s = b.sohlen[Sohlfall.SETZUNG]
        self.assertAlmostEqual(s.N, 233.8 + 100.0, places=6)
        self.assertAlmostEqual(s.H, 10.0 + 20.0, places=6)
        self.assertAlmostEqual(s.M, 27.0 * 0.85 - 172.8 * 0.5 + 100.0 * 0.85 + 10.0 * 4.0 + 5.0
                               + 20.0 * 2.0, places=6)

    def test_die_geneigte_vorderseite(self):
        """Die Wand unten dicker: ihr Schwerpunkt aus Rechteck und Dreieck."""
        form = Winkelform(H=4.0, d_o=0.3, d_u=0.6, h_F=0.4, l_V=0.7, l_H=2.1)
        wand = rechne(mauer(form=form)).koerper[0]
        rechteck, dreieck = 25.0 * 0.3 * 3.6, 25.0 * 0.5 * 0.3 * 3.6
        self.assertAlmostEqual(wand.G, rechteck + dreieck, places=9)
        self.assertAlmostEqual(wand.x, (rechteck * 1.15 + dreieck * 0.9) / wand.G, places=9)


class TestBeiwerte(unittest.TestCase):

    def test_die_auflast_zaehlt_nur_wo_sie_schadet(self):
        b = rechne(mauer())
        stand = {f: gamma for f, s in b.sohlen.items()
                 for _, gamma in posten(s, Gruppe.AUFLAST)}
        self.assertEqual(stand, {Sohlfall.SUP: 1.5, Sohlfall.INF: 0.0, Sohlfall.KIPPEN: 0.0,
                                 Sohlfall.KERN: 0.0, Sohlfall.SETZUNG: 1.0})

    def test_eine_last_vorn_am_kopf_schadet(self):
        """Eine veränderliche Last am Kopf vor der Mitte der Sohle hebt die Ausmitte: sie zählt."""
        b = rechne(mauer(kopf=Kopflast(N_Q=80.0)))
        je = {e.name: gamma for e, gamma in posten(b.sohlen[Sohlfall.KIPPEN], Gruppe.AUFLAST)}
        self.assertEqual(sorted(je.values()), [0.0, 1.5])

    def test_undrainiert_ohne_auftrieb(self):
        """Mit totalen Spannungen hebt das Wasser in Grundbruch und Gleiten nicht -- beim Kippen schon."""
        m = {"wasser": Wasserstand(1.0, 0.0), "t": 1.0}
        ja, nein = rechne(mauer(sohle_undrainiert=True, **m)), rechne(mauer(**m))
        for fall in TRAGSICHERHEIT:
            self.assertGreater(ja.sohlen[fall].N, nein.sohlen[fall].N)
        self.assertEqual(ja.sohlen[Sohlfall.KIPPEN].N, nein.sohlen[Sohlfall.KIPPEN].N)

    def test_der_erdwiderstand(self):
        """Δa = 10 % der Höhe, höchstens 0.5 m; er mindert nur den Schub, höchstens bis null."""
        self.assertEqual((zuschlag(4.0), zuschlag(8.0)), (0.4, 0.5))
        ohne, mit = rechne(mauer(t=1.0)), rechne(mauer(t=1.0, erdwiderstand=True))
        # Glatt, K_p = 3: 0.5·20·0.6²·3/1.4.
        R = 0.5 * 20.0 * 0.6 ** 2 * 3.0 / 1.4
        s, s0 = mit.sohlen[Sohlfall.INF], ohne.sohlen[Sohlfall.INF]
        self.assertAlmostEqual(s0.H - s.H, R, places=6)
        self.assertEqual((s.N, s.M), (s0.N, s0.M))
        self.assertEqual(mit.sohlen[Sohlfall.KIPPEN].H, ohne.sohlen[Sohlfall.KIPPEN].H)
        fest = Schicht("Fest", 10.0, 20.0, 21.0, phi_k=40.0, c_k=100.0)
        gestuetzt = rechne(mauer(t=2.0, schichten=(fest,), erdwiderstand=True,
                                 kopf=Kopflast(H_G=1.0)))
        self.assertAlmostEqual(gestuetzt.sohlen[Sohlfall.INF].H, 0.0, places=9)
        # So flach gegründet nimmt Δa ihn ganz weg.
        self.assertIsNone(rechne(mauer(t=0.4, erdwiderstand=True)).widerstand)

    def test_die_beiwerte_sind_die_der_norm(self):
        b = Beiwerte()
        self.assertEqual((b.gamma_G_sup, b.gamma_G_inf, b.gamma_G_kipp, b.gamma_Q, b.gamma_GQ),
                         (1.35, 1.0, 0.9, 1.5, 1.35))
        self.assertEqual((b.gamma_W, b.gamma_W_inf, b.gamma_W_kipp, b.gamma_M),
                         (1.2, 0.9, 1.05, 1.4))


class TestWasSieAnhaelt(unittest.TestCase):

    def test_die_form(self):
        for dazu, wort in (({"form": Winkelform(4.0, 0.3, 0.3, 4.0, 0.7, 2.4)}, "bleibt nichts"),
                           ({"form": Winkelform(4.0, 0.5, 0.3, 0.4, 0.7, 2.4)}, "dicker als unten"),
                           ({"t": 4.0}, "stützte nichts")):
            with self.subTest(wort):
                b = rechne(mauer(**dazu))
                self.assertFalse(b.bereit)
                self.assertTrue(any(wort in str(m.text) and m.fehler for m in b.meldungen))

    def test_kein_boden_unter_der_sohle_fehlt_nur(self):
        self.assertIn("noch keine Schicht", str(ohne_boden([], 4.0)))
        self.assertIsNone(ohne_boden([3.0, 1.1], 4.0))
        b = rechne(mauer(schichten=(Schicht("Kurz", 3.0, 20.0, 21.0, phi_k=30.0),)))
        self.assertFalse(b.bereit)
        self.assertEqual([m.fehler for m in b.meldungen if m.haelt_an], [False])

    def test_ein_gelaende_steiler_als_der_boden(self):
        self.assertFalse(rechne(mauer(beta=35.0)).bereit)

    def test_das_wasser_vorn_hoeher_sagt_es(self):
        b = rechne(mauer(t=1.0, wasser=Wasserstand(3.8, 0.0)))
        self.assertTrue(b.bereit)
        self.assertTrue(any("vorn höher als hinten" in str(m.text) for m in b.meldungen))


if __name__ == "__main__":
    unittest.main()
