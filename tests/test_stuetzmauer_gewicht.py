"""
Die Schwergewichtsmauer (opencivil/stuetzmauer/fugen.py, unbewehrt.py): ihre
Form, was in ihren Fugen wirkt -- gegen die Handrechnung und gegen ein
Integral über die Rückseite, auch mit Schichten, Wasser und Hang --, was der
unbewehrte Beton widersteht, und die Nachweise in der App.
"""

import math
import unittest

from opencivil.erddruck.wand import Schicht
from opencivil.projekt.datenfassung import bauart_der_stuetzmauern
from opencivil.projekt.lesen import widersprueche
from opencivil.stuetzmauer import fugen
from opencivil.stuetzmauer.fugen import Fugenflaeche
from opencivil.stuetzmauer.geometrie import Bauart, Gewichtsform
from opencivil.stuetzmauer.kraefte import (
    Gruppe, Kopflast, Mauer, Sohlfall, Wasserstand, rechne,
)
from opencivil.web import dienst

from tests.test_stuetzmauer import SAND, posten
from tests.test_stuetzmauer_app import gerechnet, mauer as eintrag, unfertig, urteile

#: 3 m hoch, oben 0.5 m, vorn 1.1 m und hinten 0.4 m ausladend: 2.0 m breit.
FORM = Gewichtsform(H=3.0, d_o=0.5, a_V=1.1, a_H=0.4)


def schwer(**dazu):
    return Mauer(**{"form": FORM, "t": 0.6, "schichten": (SAND,), "gamma_beton": 24.0,
                    "q_Q": 10.0, **dazu})


def am_hang(**dazu):
    """Zwei Schichten, Wasser hinten und vorn, 10° Hang, Lasten am Kopf, an den Boden gelehnt."""
    return schwer(**{
        "form": Gewichtsform(H=4.0, d_o=1.3, a_V=0.9, a_H=-0.3), "t": 1.0, "beta": 10.0,
        "schichten": (Schicht("Kies", 2.5, 20.0, 21.0, phi_k=34.0),
                      Schicht("Schutt", 9.0, 21.0, 22.0, phi_k=35.0)),
        "kopf": Kopflast(N_G=5.0, H_G=1.0, M_G=2.0, N_Q=3.0, H_Q=1.5, M_Q=1.0),
        "wasser": Wasserstand(2.0, 0.4), **dazu})


class TestForm(unittest.TestCase):

    def test_gewicht_und_schwerpunkt(self):
        """Zwei Dreiecke und ein Rechteck, von Hand: 24·3·(0.55 + 0.5 + 0.2) = 90 kN/m."""
        [k] = FORM.beton(24.0)
        self.assertAlmostEqual(k.G, 90.0, places=9)
        self.assertAlmostEqual(k.x, (0.55 * 1.1 * 2 / 3 + 0.5 * 1.35 + 0.2 * (1.6 + 0.4 / 3)) / 1.25,
                               places=9)
        self.assertAlmostEqual(FORM.B, 2.0)
        self.assertEqual(FORM.l_H, 0.0)

    def test_der_schwerpunkt_gegen_das_integral(self):
        """Auch wo die Rückseite nach vorn läuft: Streifen für Streifen."""
        for form in (FORM, am_hang().form):
            n, A, S = 2000, 0.0, 0.0
            for i in range(n):
                z = (i + 0.5) * form.H / n
                vorn, hinten = form.vorderseite(z), form.druckflaeche(z)
                A += (hinten - vorn) / n * form.H
                S += (hinten ** 2 - vorn ** 2) / 2 / n * form.H
            [k] = form.beton(1.0)
            self.assertAlmostEqual(k.G, A, places=6)
            self.assertAlmostEqual(k.x, S / A, places=6)

    def test_ein_teil_ist_wieder_eine(self):
        """Über der Fuge dieselbe Vorder- und Rückseite, nur ab der neuen Vorderkante gezählt."""
        teil = FORM.bis(1.2)
        rueck = FORM.vorderseite(1.2)
        for z in (0.0, 0.5, 1.2):
            self.assertAlmostEqual(teil.vorderseite(z), FORM.vorderseite(z) - rueck, places=9)
            self.assertAlmostEqual(teil.druckflaeche(z), FORM.druckflaeche(z) - rueck, places=9)
        self.assertAlmostEqual(teil.alpha, FORM.alpha, places=9)

    def test_ohne_breite_unten(self):
        b = rechne(schwer(form=Gewichtsform(3.0, 0.5, 0.2, -0.8)))
        self.assertFalse(b.bereit)
        self.assertIn("keine Breite", str(b.meldungen[0].text))


class TestAnDerSohle(unittest.TestCase):

    def test_der_erddruck_auf_die_geneigte_rueckseite(self):
        """
        Coulomb von Hand, δ = 2/3·φ: E steht um δ gegen die Senkrechte auf die
        Rückseite, die um atan(0.4/3) = 7.6° nach hinten ausläuft; das Lot greift
        auf der Rückseite im Drittel an.
        """
        b = rechne(schwer(q_Q=0.0))
        (e, _), = posten(b.sohlen[Sohlfall.INF], Gruppe.ERDDRUCK)
        phi, delta = math.radians(30.0), math.radians(20.0)
        # θ zählt ab der Lotrechten, die Rückseite steigt zum Boden hin.
        th = math.atan2(0.4, 3.0)
        K = math.cos(phi - th) ** 2 / (math.cos(th) ** 2 * math.cos(delta + th) * (
            1 + math.sqrt(math.sin(phi + delta) * math.sin(phi)
                          / (math.cos(delta + th) * math.cos(th)))) ** 2)
        E = K * 20.0 * 9.0 / 2.0
        self.assertAlmostEqual(e.H, E * math.cos(delta + th), places=6)
        self.assertAlmostEqual(e.N, E * math.sin(delta + th), places=6)
        x = 1.6 + 0.4 * 2.0 / 3.0
        self.assertAlmostEqual(e.M, e.H * 1.0 + e.N * (1.0 - x), places=6)

    def test_ruhendes_wasser_hebt_nur_um_den_verdraengten_beton(self):
        """
        Gleich hoch vorn und hinten: was das Wasser an Rückseite, Sohle und --
        im Gewicht des gesättigten Bodens -- auf der Vorderseite tut, ist der
        Auftrieb der Mauer darunter, in ihrem Schwerpunkt.
        """
        form, h = am_hang().form, 0.8
        m = am_hang(wasser=Wasserstand(4.0 - h, 1.0 - h), beta=0.0)
        s = rechne(m).sohlen[Sohlfall.SETZUNG]
        teile = [e for e, _ in s.posten if e.gruppe in (Gruppe.WASSER, Gruppe.AUFTRIEB)]
        # Das Wasser über der Vorderseite: ein Dreieck, h hoch.
        b_v = form.vorderseite(4.0 - h)
        vorn = 10.0 * b_v * h / 2.0
        N = sum(e.N for e in teile) + vorn
        M = sum(e.M for e in teile) + vorn * (form.B / 2.0 - b_v / 3.0)
        n, A, S = 2000, 0.0, 0.0
        for i in range(n):
            z = 4.0 - h + (i + 0.5) * h / n
            v, r = form.vorderseite(z), form.druckflaeche(z)
            A += (r - v) * h / n
            S += (r ** 2 - v ** 2) / 2.0 * h / n
        self.assertAlmostEqual(sum(e.H for e in teile), 0.0, places=9)
        self.assertAlmostEqual(N, -10.0 * A, places=4)
        self.assertAlmostEqual(M, -10.0 * (A * form.B / 2.0 - S), places=4)


class TestFugen(unittest.TestCase):

    def test_die_unterste_ist_die_sohle(self):
        for m in (schwer(), am_hang()):
            letzte = fugen.fugen(m)[-1]
            s = rechne(m).sohlen[Sohlfall.KERN]
            for name in ("N", "H", "M", "e"):
                self.assertAlmostEqual(getattr(letzte.kern, name), getattr(s, name), places=9)

    def test_von_hand_auf_halber_hoehe(self):
        """Ohne Auflast, im Gebrauch: Gewicht und Erddruck der oberen 1.5 m."""
        fuge = fugen.fugen(schwer(q_Q=0.0))[4]
        self.assertAlmostEqual(fuge.z, 1.5)
        self.assertAlmostEqual(fuge.d, 1.25)
        [k] = fuge.mauer.form.beton(24.0)
        self.assertAlmostEqual(k.G, 24.0 * 1.5 * (0.5 + 1.25) / 2.0, places=9)
        ganz = rechne(schwer(q_Q=0.0)).erddruck_gebrauch.charakteristisch.boden
        self.assertAlmostEqual(fuge.kern.H, ganz.h / 4.0, places=6)
        self.assertAlmostEqual(fuge.kern.N, k.G + ganz.v / 4.0, places=6)

    def test_gegen_das_integral(self):
        """
        Je Fuge in jedem Fall: H und M aus dem Druck auf die ganze Rückseite,
        den Lasten am Kopf und dem Wasser in der Fuge, Streifen für Streifen.
        """
        m = am_hang()
        g = m.beiwerte
        strecken = rechne(m).erddruck_gebrauch.strecken

        def druck(z, was):
            for s in strecken:
                if s.oben <= z <= s.unten:
                    a = (z - s.oben) / (s.unten - s.oben)
                    paar = getattr(s, was)
                    return paar[0] + a * (paar[1] - paar[0])
            raise AssertionError(z)

        for fuge in fugen.fugen(m)[2::3]:
            zF, n = fuge.z, 3000
            vorn = m.form.vorderseite(zF)
            mitte = vorn + fuge.d / 2.0
            for fall in fuge.faelle:
                with self.subTest(z=zF, fall=fall.name):
                    H = M = 0.0
                    for i in range(n):
                        z = (i + 0.5) * zF / n
                        h = (g.gamma_GQ * (druck(z, "e_h") + druck(z, "e_h_q"))
                             + g.gamma_W * druck(z, "w")) * zF / n
                        v = (g.gamma_GQ * (druck(z, "e_v") + druck(z, "e_v_q"))
                             + g.gamma_W * druck(z, "w") * m.form.a_H / m.form.H) * zF / n
                        H += h
                        M += h * (zF - z) + v * (mitte - m.form.druckflaeche(z))
                    erd = [(e, y) for e, y in fall.sohle.posten
                           if e.gruppe in (Gruppe.ERDDRUCK, Gruppe.ERDDRUCK_Q)
                           or e.gruppe is Gruppe.WASSER and e.H > 0.0]
                    self.assertAlmostEqual(sum(e.H * y for e, y in erd), H, places=3)
                    self.assertAlmostEqual(sum(e.M * y for e, y in erd), M, places=3)

    def test_ueber_dem_gelaende_vorn_kein_boden(self):
        """Dort steht vorn nichts, und in der Fuge drückt nur das Wasser von hinten."""
        fuge = fugen.fugen(am_hang())[5]
        self.assertAlmostEqual(fuge.z, 2.4)
        self.assertFalse([e for e, _ in fuge.kern.posten if e.gruppe is Gruppe.WASSER and e.H < 0])
        (auftrieb, _), = posten(fuge.kern, Gruppe.AUFTRIEB)
        self.assertAlmostEqual(auftrieb.N, -10.0 * fuge.d * 0.4 / 2.0, places=9)

    def test_der_erdwiderstand_zaehlt_nicht(self):
        mit, ohne = (fugen.fugen(schwer(erdwiderstand=w))[-1] for w in (True, False))
        self.assertEqual(mit.kern.H, ohne.kern.H)
        self.assertFalse([1 for f in mit.faelle for e, _ in f.sohle.posten
                          if e.gruppe is Gruppe.WIDERSTAND])


class TestWiderstand(unittest.TestCase):

    F_CD, TAU_CD = 20.0e6, 1.1e6

    def setUp(self):
        self.alle = fugen.fugen(schwer())

    def test_die_grenze_der_ausmitte_ist_das_gleichgewicht(self):
        """Mit e_Rd füllt N den Block d − 2·e genau mit 0.8·f_cd."""
        s = fugen.druck(self.alle, self.F_CD)
        block = s.fuge.d - 2.0 * s.widerstand
        self.assertAlmostEqual(block * 0.8 * self.F_CD, 1e3 * s.sohle.N, places=3)
        self.assertAlmostEqual(s.grad, s.widerstand / abs(s.sohle.e), places=9)
        self.assertEqual(s.grad, min(
            (f.d / 2 * (1 - 1e3 * x.sohle.N / (f.d * 0.8 * self.F_CD))) / abs(x.sohle.e)
            for f in self.alle for x in f.faelle))

    def test_das_klaffen(self):
        """|e| = d/3: die Pressung reicht als Dreieck 3·(d/2 − d/3) = d/2 weit, bis zur Mitte."""
        s = fugen.klaffen(self.alle)
        self.assertAlmostEqual(3.0 * (s.fuge.d / 2.0 - s.widerstand), s.fuge.d / 2.0, places=9)

    def test_der_schub(self):
        """Glatt: 0.27·1.1 + 0.6·σ; unter hohem Druck gilt 0.30·0.5·20 = 3 N/mm²."""
        def tau(flaeche, sigma):
            return fugen.schubfestigkeit(flaeche, sigma, tau_cd=self.TAU_CD, f_cd=self.F_CD) / 1e6
        self.assertAlmostEqual(tau(Fugenflaeche.GLATT, 0.5e6), 0.597, places=9)
        self.assertAlmostEqual(tau(Fugenflaeche.SEHR_GLATT, 0.0), 0.0363, places=9)
        self.assertAlmostEqual(tau(Fugenflaeche.RAU, 9e6), 3.0, places=9)
        reihe = [tau(f, 0.5e6) for f in Fugenflaeche]
        self.assertEqual(reihe, sorted(reihe))

    def test_ohne_druck_kein_widerstand(self):
        """Ein Wasserdruck, der die Mauer hebt: nichts hält, und es ist kein Fehler des Programms."""
        m = schwer(gamma_beton=4.0, schichten=(Schicht("x", 9.0, 11.0, 11.0, phi_k=30.0),),
                   wasser=Wasserstand(0.0, 0.0), q_Q=0.0, t=0.1)
        alle = fugen.fugen(m)
        for s in (fugen.druck(alle, self.F_CD),
                  fugen.abscheren(alle, Fugenflaeche.GLATT, tau_cd=self.TAU_CD, f_cd=self.F_CD)):
            self.assertEqual(s.grad, 0.0)


class TestApp(unittest.TestCase):

    def test_die_neue_haelt(self):
        """Umgestellt ohne eine weitere Eingabe: jeder Nachweis ist erfüllt."""
        p, z = eintrag(bauart="gewicht")
        d = gerechnet(p)
        grade = urteile(d, f"stuetzmauer.{z.kennung}.")
        self.assertEqual(set(grade), {
            "Kippen der Mauer", "Resultierende im Kern", "Exzentrischer Druck in der Mauer",
            "Klaffende Fuge in der Mauer", "Abscheren in der Mauer"})
        self.assertGreaterEqual(min(grade.values()), 1.0)
        for kennung in (z.grundbruch, z.setzung):
            [*werte] = [float(u["erfuellungsgrad"]) for u in d["urteile"]
                        if f".{kennung}." in u["raum"] + "."]
            self.assertTrue(werte and min(werte) >= 1.0, kennung)

    def test_ohne_betonstahl_rechnet_sie(self):
        """Den Stahl braucht nur die Winkelstützmauer."""
        p, z = eintrag(bauart="gewicht")
        z.stahl = ""
        self.assertEqual(unfertig(p), {})
        z.bauart = Bauart.WINKEL
        self.assertEqual(len(unfertig(p)), 1)

    def test_die_raue_fuge_traegt_mehr(self):
        name = "Abscheren in der Mauer"
        glatt, rau = (urteile(gerechnet(p), "stuetzmauer.")[name] for p, _ in (
            eintrag(bauart="gewicht", fuge=f) for f in ("glatt", "rau")))
        self.assertGreater(rau, glatt)

    def test_die_form_weist_das_feld_ab(self):
        p, z = eintrag(bauart="gewicht", a_V=0.0, a_H=-0.5)
        [fehler] = widersprueche(z, "Mauer")
        self.assertTrue(fehler.falsch)
        self.assertIn("keine Breite", str(fehler))
        # Was nur die andere Bauart betrifft, stört hier nicht.
        fremd = eintrag(bauart="gewicht", d_o=0.9, h_F=9.0)[1]
        self.assertEqual(list(widersprueche(fremd, "Mauer")), [])

    def test_die_zeichnung(self):
        p, z = eintrag(bauart="gewicht")
        d = gerechnet(p)["zeichendaten"][z.kennung]
        self.assertTrue(d["gerechnet"])
        self.assertEqual(d["bewehrung"], [])
        self.assertEqual({k["zeichen"] for k in d["koerper"]}, {"G_M", "G_V"})
        self.assertIn("Unbewehrter Beton", str(d["legende"]))

    def test_verlaesst_die_resultierende_die_sohle(self):
        p, z = eintrag(bauart="gewicht", a_V=0.0, a_H=0.0)
        grade = urteile(gerechnet(p), f"stuetzmauer.{z.kennung}.")
        self.assertLess(max(grade.values()), 1.0)

    def test_die_masse_der_gewaehlten_bauart(self):
        """Die Seite fragt je Bauart nur nach ihren Feldern."""
        v = dienst.ANFRAGEN["katalog"]({})["vorgaben"]["stuetzmauer"]
        form = next(g for g in v if any(f["feld"] == "a_V" for f in g["felder"].get("gewicht", [])))
        self.assertEqual([f["feld"] for f in form["felder"]["gewicht"]], ["H", "d_o", "a_V", "a_H"])
        self.assertNotIn("a_V", [f["feld"] for f in form["felder"]["winkel"]])


class TestUebergang(unittest.TestCase):

    def test_eine_alte_ist_eine_winkelstuetzmauer(self):
        roh = eintrag()[0].als_dict()
        neu = ("bauart", "a_V", "a_H", "fuge")
        alt = {k: v for k, v in roh["stuetzmauern"][0].items() if k not in neu}
        gebracht, saetze = bauart_der_stuetzmauern(
            {"projekte": [{**roh, "stuetzmauern": [alt]}, {"name": "leer"}]})
        self.assertEqual(gebracht["projekte"][0]["stuetzmauern"][0], roh["stuetzmauern"][0])
        self.assertEqual(saetze, [])


if __name__ == "__main__":
    unittest.main()
