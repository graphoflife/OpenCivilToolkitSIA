"""
Ein Stützenfuss, der seine Kräfte von einem Stahlknoten nimmt: was unter zwei Streben
in der Stütze bleibt, von Hand gerechnet, und was der Fuss sagt, wo nichts kommt oder
etwas nicht zusammenpasst (:mod:`opencivil.projekt.aufbau.vom_knoten`).
"""

import math
import unittest

from opencivil.projekt.aufbau import aufbauen
from opencivil.projekt.beispiele import beispiel
from opencivil.projekt.projekt import Projekt
from tests.test_verbindung_app import gerechnet, unfertig, urteile, zeichnung

COS = math.sqrt(0.5)

#: Die halbe Höhe einer HEB 200 in m: so weit neben ihrer Achse greift eine Strebe am Flansch an.
S = 0.1


class Fuss:
    """Eine HEB 200 mit einer Strebe links und einer rechts, unter 45°, und ihr Fuss."""

    def __init__(self, art="einspannung", N=-300.0, links=50.0, rechts=-30.0, z=-200.0, **fuss):
        self.p = Projekt("Fuss")
        self.p.baustahl("S235"), self.p.beton("C30/37"), self.p.stahl("B500B")
        self.streben = []
        for seite, kraft in (("links", links), ("rechts", rechts)):
            v = self.p.verbindung(f"Strebe {seite}", art="knotenblech", tragend="HEB 200")
            v.kombination("Wind", V=0.0, N=kraft)
            self.streben.append({"verbindung": v.kennung, "seite": seite})
        self.knoten = self.p.verbindung("Knoten", art="stahlknoten", tragend="HEB 200",
                                        stahlknoten={"anschluesse": self.streben})
        self.knoten.kombination("Wind", V=0.0, N=N)
        self.fuss = self.p.verbindung("Fuss", art=art, **{art: {
            **fuss, "vom_knoten": {"knoten": self.knoten.kennung, "z": z}}})

    def nahm(self):
        return aufbauen(self.p).bauteil(self.fuss.kennung).aus_system

    def kraefte(self):
        """Je Kombination aus dem Knoten N, V und M in kN und kNm."""
        return {name: tuple(x / 1e3 for x in (k.N, k.V, k.M)) for name, k in self.nahm().kraefte}


class TestKraefte(unittest.TestCase):

    def test_zwei_streben_von_hand(self):
        """
        Links zieht die Strebe mit 50, rechts drückt sie mit 30: beide schieben nach links. Senkrecht
        bleiben 20·cos 45° nach oben, mit dem Hebel ±100 mm ein Moment; dazu V mal 200 mm bis zur Platte.
        """
        (N, V, M), = Fuss().kraefte().values()
        self.assertAlmostEqual(N, -300.0 + 20.0 * COS, places=3)
        self.assertAlmostEqual(V, -80.0 * COS, places=3)
        self.assertAlmostEqual(M, -80.0 * COS * S + 80.0 * COS * 0.2, places=3)

    def test_tiefer_waechst_das_moment_mit_der_querkraft(self):
        (_, V, M), = Fuss().kraefte().values()
        (_, V_t, M_t), = Fuss(z=-500.0).kraefte().values()
        self.assertEqual(V, V_t)
        self.assertAlmostEqual(M_t - M, -0.3 * V, places=3)

    def test_wie_von_hand_eingegeben(self):
        """Derselbe Fuss mit denselben Zahlen von Hand: dieselben Nachweise."""
        f = Fuss(z=-1500.0)
        (N, V, M), = f.kraefte().values()
        # Mit Zug in den Ankern: sonst hätten zwei Nachweise nichts zu prüfen.
        hand = f.p.verbindung("Von Hand", art="einspannung")
        hand.kombination("Wind", N=N, V=V, M=M)
        daten = gerechnet(f.p)
        self.assertEqual(urteile(daten, f.fuss), urteile(daten, hand))

    def test_neben_denen_von_hand(self):
        """Heisst eine von Hand gleich, bekommt die aus dem Knoten eine Nummer."""
        f = Fuss()
        f.fuss.kombination("Wind", N=-100.0)
        self.assertEqual(list(f.kraefte()), ["Wind (2)"])
        teil = aufbauen(f.p).bauteil(f.fuss.kennung)
        self.assertEqual([k.name for k in teil.objekt.kombinationen], ["Wind", "Wind (2)"])

    def test_gleiche_streben_lassen_dem_gelenkigen_fuss_kein_moment(self):
        """Ziehen beide gleich, heben sich V und M auf: der gelenkige Fuss nimmt, was bleibt."""
        (N, V, M), = Fuss("stuetzenfuss", links=40.0, rechts=40.0).kraefte().values()
        self.assertAlmostEqual(N, -300.0 + 80.0 * COS, places=3)
        self.assertEqual((V, M), (0.0, 0.0))

    def test_was_die_seite_zeigt(self):
        f = Fuss()
        d = zeichnung(f.p, f.fuss)
        self.assertIsNone(d["aus_system"])
        self.assertEqual(d["vom_knoten"]["wahl"], f.fuss.einspannung.vom_knoten.als_dict())
        self.assertEqual((d["vom_knoten"]["anzahl"], d["vom_knoten"]["nimmt"]), (1, ["V", "N", "M"]))
        self.assertIsNone(zeichnung(f.p, f.knoten)["vom_knoten"])


class TestWasNichtGeht(unittest.TestCase):

    def rot(self, f, *worte):
        grund, falsch = unfertig(f.p)[f.fuss.kennung]
        self.assertTrue(falsch, grund)
        for wort in worte:
            self.assertIn(wort, grund)

    def grau(self, f, wort):
        nahm = f.nahm()
        self.assertEqual(nahm.kraefte, [])
        self.assertIn(wort, nahm.hinweise[0])

    def test_ein_moment_am_gelenkigen_fuss(self):
        self.rot(Fuss("stuetzenfuss"), "5.66 kNm", "eingespannte")

    def test_eine_querkraft_laengs_der_flansche(self):
        """Der Fuss prüft V nur längs der Flansche, die Streben ziehen aber längs des Stegs."""
        self.rot(Fuss("stuetzenfuss", richtung="flansch"), "V_z")

    def test_eine_andere_stuetze(self):
        self.rot(Fuss(stuetze="HEB 220"), "HEB 200", "HEB 220")
        f = Fuss()
        f.knoten.stahl_tragend = f.p.baustahl("S355").kennung
        for s in f.streben:
            next(v for v in f.p.verbindungen if v.kennung == s["verbindung"]).stahl_tragend = f.knoten.stahl_tragend
        self.rot(f, "anderen Stahl")

    def test_das_blech_reicht_in_die_platte(self):
        """Das Blech geht bis −130 mm, die Platte ist 30 dick: bei −160 geht es gerade."""
        self.rot(Fuss(z=-159.0), "-160 mm")
        self.assertEqual(len(Fuss(z=-160.0).kraefte()), 1)

    def test_nicht_auch_noch_aus_dem_balkensystem(self):
        f = Fuss()
        f.fuss.von_stabenden.system = "r1"
        self.rot(f, "doppelt")

    def test_kein_stahlknoten(self):
        f = Fuss()
        f.fuss.einspannung.vom_knoten.knoten = f.streben[0]["verbindung"]
        self.rot(f, "kein Stahlknoten")

    def test_was_nur_fehlt_ist_grau(self):
        f = Fuss()
        f.p.verbindungen.remove(f.knoten)
        self.grau(f, "gibt es nicht mehr")
        f = Fuss()
        f.knoten.kombinationen.clear()
        self.grau(f, "rechnet noch nicht")
        f = Fuss()
        f.knoten.stahlknoten.anschluesse[0].verbindung = ""
        self.grau(f, "rechnet noch nicht")

    def test_ein_fuss_vor_seinem_knoten(self):
        """Die Folge in der Liste zählt nicht: gebaut wird zuerst, worauf er zeigt."""
        f = Fuss()
        vorher = f.kraefte()
        f.p.verbindungen.insert(0, f.p.verbindungen.pop())
        self.assertEqual(f.kraefte(), vorher)


class TestBeispiel(unittest.TestCase):

    def test_das_beispiel_geht_auf(self):
        p = beispiel()
        fuss = next(v for v in p.verbindungen if v.art.value == "einspannung" and v.einspannung.vom_knoten.knoten)
        (_, k), = aufbauen(p).bauteil(fuss.kennung).aus_system.kraefte
        self.assertAlmostEqual(k.V / 1e3, 60.0 * COS, places=3)


if __name__ == "__main__":
    unittest.main()
