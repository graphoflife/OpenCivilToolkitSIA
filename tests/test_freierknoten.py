"""
Der freie Knoten gegen Zahlen, die von Hand gerechnet sind, und gegen die fertigen
Arten: wo seine Teile sich berühren, wie sich eine Kraft im Raum auf Schrauben und
Nähte verteilt, was das Gleichgewicht allein sagt, und was fehlt oder falsch ist.
"""

import math
import unittest

from opencivil.projekt.aufbau import aufbauen
from opencivil.projekt.projekt import Projekt
from opencivil.projekt.verbindung_frei import startknoten
from opencivil.verbindungen.frei.fugen import Bohrung, bis_rand, naht, schraubengruppe
from opencivil.verbindungen.frei.kraftweg import Netz, kraefte
from opencivil.verbindungen.frei.raum import Achsen, Kraft, Strecke, Verteilung, betrag, kreuz, minus, plus
from opencivil.verbindungen.frei.teile import Kante, Loch, Schnittgroessen, Teil, Teilende
from opencivil.verbindungen.mittel.schraube import Festigkeitsklasse, Schraube, Schraubengroesse
from tests.test_verbindung_app import gerechnet, staende, unfertig, urteile

SCHRAUBE, LOCHRAND, RISS, NAHT, TEIL, KNICKEN, WAND = (
    "Schrauben", "Lochleibung", "Riss und Fliessen neben den Fugen", "Kehlnähte", "Schnitte der Teile",
    "Knicken der Bleche", "Wand hinter einem Blech")

STUETZE = {"kennung": "T1", "name": "Stütze", "profil": "HEA 200", "l": 1000.0, "neigung": 90.0}
BLECH = {"kennung": "T2", "name": "Blech", "art": "blech", "b": 120.0, "t": 10.0, "l": 260.0, "x": 95.0, "z": 500.0}
STAB = {"kennung": "T3", "name": "Stab", "art": "blech", "b": 80.0, "t": 10.0, "l": 400.0, "x": 155.0, "y": 10.0,
        "z": 500.0}
AM_FLANSCH = {"teil": "T2", "an": "T1", "a": 4.0}
DREI = {"art": "schrauben", "teil": "T3", "an": "T2", "x": 100.0, "reihen": 3}


def blech(b, t, l, x=0.0, y=0.0, z=0.0, neigung=0.0, drehung=0.0, rolle=0.0, name="Blech"):
    """Ein Blech, Masse in mm."""
    return Teil(name, name, Achsen.aus((x / 1e3, y / 1e3, z / 1e3), neigung, drehung, rolle), l / 1e3, None, b / 1e3,
                t / 1e3)


class Knoten:
    """Ein Projekt mit einem freien Knoten: Stütze, Blech und Stab, wenn nichts anderes dasteht."""

    def __init__(self, teile=(STUETZE, BLECH, STAB), fugen=(AM_FLANSCH, DREI), last="T3", halt="T1", weg=0.0, **mehr):
        self.p = Projekt("Knoten")
        self.stahl = self.p.baustahl("S235").kennung
        self.v = self.p.verbindung("Knoten", art="freierknoten", freierknoten={
            "teile": list(teile), "fugen": list(fugen), "gehalten": {"teil": halt} if halt else {},
            "last": {"teil": last, "weg": weg} if last else {}, **mehr})

    def last(self, V=0.0, N=0.0, M=0.0, name="GZT"):
        self.v.kombination(name, V=V, N=N, M=M)
        return self

    def grade(self):
        return urteile(gerechnet(self.p), self.v)

    def staende(self):
        return staende(gerechnet(self.p), self.v)

    def grund(self):
        """Was fehlt oder falsch ist, und ob es falsch ist."""
        return next(iter(unfertig(self.p).values()))


class TestRaum(unittest.TestCase):

    def test_die_achsen_stehen_wie_beschrieben(self):
        """Mit 90° steht eine Stütze, ihr Steg in der Bildebene; ρ legt ein Blech flach."""
        steht = Achsen.aus((0.0, 0.0, 0.0), 90.0, 0.0, 0.0).e
        self.assertEqual([[round(x, 9) + 0.0 for x in e] for e in steht], [[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
        flach = Achsen.aus((0.0, 0.0, 0.0), 0.0, 0.0, 90.0).e
        self.assertEqual([round(abs(x), 9) for x in flach[1]], [0, 0, 1])

    def test_vier_schrauben_in_der_ebene(self):
        """100 × 60 mm, M = 1 kNm um ihre Achse: r = 58.3 mm, Σr² = 13600 mm², Q = M·r/Σr² = 4.29 kN."""
        v = Verteilung(tuple(Strecke(o, o) for o in ((x, 0.0, z) for x in (-0.05, 0.05) for z in (-0.03, 0.03))), True)
        for _, q in v.anteile((0.0, 0.0, 0.0), (0.0, 1e3, 0.0)):
            self.assertAlmostEqual(betrag(q), 1e3 * math.hypot(0.05, 0.03) / 0.0136, places=6)
        self.assertAlmostEqual(betrag(v.anteile((8e3, 0.0, 0.0), (0.0, 0.0, 0.0))[0][1]), 2e3)

    def test_die_anteile_geben_zusammen_die_kraft(self):
        """Schräg im Raum, an zwei ungleichen Nähten: die Summe gibt F und M um die Mitte zurück."""
        v = Verteilung((Strecke((0.0, 0.0, 0.0), (0.2, 0.0, 0.0)), Strecke((0.05, 0.08, 0.0), (0.05, 0.08, 0.12))))
        F, M = (3e3, -5e3, 2e3), (400.0, 150.0, -250.0)
        teile = v.anteile(F, M)
        summe, moment = (0.0,) * 3, (0.0,) * 3
        for s, (p, q_p), (r, q_r) in zip(v.strecken, teile[::2], teile[1::2]):
            # Je Länge gerade verlaufend: zwei Punkte nach Gauss geben das Produkt aus Hebel und Kraft genau.
            for xi in (0.5 - math.sqrt(3.0) / 6.0, 0.5 + math.sqrt(3.0) / 6.0):
                ort = tuple(a + xi * (b - a) for a, b in zip(p, r))
                q = tuple(s.laenge / 2.0 * (a + xi * (b - a)) for a, b in zip(q_p, q_r))
                summe, moment = plus(summe, q), plus(moment, kreuz(minus(ort, v.mitte), q))
        for a, b in zip((*summe, *moment), (*F, *M)):
            self.assertAlmostEqual(a, b, places=6)

    def test_um_die_eigene_linie_traegt_nichts(self):
        reihe = Verteilung(tuple(Strecke((x, 0.0, 0.0), (x, 0.0, 0.0)) for x in (0.0, 0.06)), True)
        self.assertIsNone(reihe.anteile((0.0,) * 3, (10.0, 0.0, 0.0)))
        self.assertIsNotNone(reihe.anteile((0.0,) * 3, (0.0, 10.0, 0.0)))
        einzeln = Verteilung((Strecke((0.0,) * 3, (0.0,) * 3),), True)
        self.assertIsNone(einzeln.anteile((0.0,) * 3, (0.0, 0.0, 1.0)))


class TestFugen(unittest.TestCase):

    M20 = Schraube(Schraubengroesse.M20, Festigkeitsklasse.K8_8, True)

    def gruppe(self, y=10.0, **mehr):
        teile = (blech(80, 10, 400, x=100, y=y, name="Stab"), blech(120, 10, 260, name="Blech"))
        return teile, schraubengruppe(teile, (0, 1), self.M20, Bohrung.QUER, **{
            "x": 0.07, "neben": 0.0, "reihen": 2, "spalten": 1, "p_1": 0.06, "p_2": 0.06, **mehr})

    def test_die_schrauben_sitzen_zwischen_den_blechen(self):
        teile, g = self.gruppe()
        self.assertEqual([[round(x * 1e3, 6) for x in o] for o in g.orte], [[140, 5, 0], [200, 5, 0]])
        self.assertAlmostEqual(g.rand(0, teile[0]), 0.040)
        self.assertAlmostEqual(g.rand(1, teile[1]), 0.060)
        self.assertAlmostEqual(g.abstand(0), 0.060)
        self.assertIsNone(g.abstand(1))

    def test_mit_luft_oder_daneben_gibt_es_keine(self):
        self.assertIn("8.0 mm daneben", self.gruppe(y=18.0)[1])
        self.assertIn("trifft «Blech» nicht", self.gruppe(x=0.2)[1])
        self.assertIn("neben seiner Wand", self.gruppe(neben=0.05)[1])

    def test_eine_naht_laeuft_nur_wo_das_zweite_anliegt(self):
        """Ein Blech von 200 mm auf einem von 120 mm: je Seite 120 mm Naht."""
        teile = (blech(200, 10, 150, x=5, name="Fahne"),
                 blech(120, 10, 300, z=-150, neigung=90, drehung=90, name="Wand"))
        n = naht(teile, (0, 1), (Kante.ANFANG,), 0.004)
        self.assertEqual(sorted(round(x.strecke.laenge * 1e3) for x in n.anlagen), [200, 200])
        kurz = (teile[0], blech(120, 10, 120, z=-60, neigung=90, drehung=90, name="Wand"))
        n = naht(kurz, (0, 1), (Kante.ANFANG,), 0.004)
        self.assertEqual([round(x.strecke.laenge * 1e3) for x in n.anlagen], [121, 121])
        self.assertIn("nicht an «Wand» an", naht(teile, (0, 1), (Kante.ENDE,), 0.004))
        self.assertIn("noch keine Kante", naht(teile, (0, 1), (), 0.004))

    def test_bis_zum_rand(self):
        t = blech(100, 10, 200)
        self.assertAlmostEqual(bis_rand(t, t.waende[0], (0.05, 0.0, 0.02), (0.0, 0.0, 1.0)), 0.03)
        self.assertAlmostEqual(bis_rand(t, t.waende[0], (0.05, 0.0, 0.02), (-0.8, 0.0, 0.6)), 0.05)


class TestKraftweg(unittest.TestCase):

    def netz(self, doppelt=False):
        teile = (blech(200, 10, 400, neigung=90, name="A"), blech(100, 10, 300, y=10, z=200, name="B"))
        g = [schraubengruppe(teile, (1, 0), TestFugen.M20, Bohrung.QUER, x=x, neben=0.0, reihen=1, spalten=1, p_1=0.06,
                             p_2=0.06) for x in ((0.03, 0.09) if doppelt else (0.05,))]
        return teile, Netz(teile, g, (0, Teilende.ANFANG))

    def test_ein_auskragender_stab(self):
        """10 kN nach unten am Ende: an der Schraube 10 kN mal 250 mm, am Halt 10 kN mal 300 mm."""
        teile, netz = self.netz()
        ort = teile[1].achsen.ort((0.3, 0.0, 0.0))
        s = kraefte(netz, netz.schnitte(), [(netz.am_ende(1, Teilende.ENDE), Kraft.am(ort, (0.0, 0.0, -10e3)))])
        fuge = s.fugen[0]
        self.assertAlmostEqual(fuge.F[2], -10e3)
        self.assertAlmostEqual(abs(fuge.um(netz.fugen[0].verteilung.mitte)[1]), 10e3 * 0.25)
        self.assertAlmostEqual(abs(s.halt.M[1]), 10e3 * 0.3)
        self.assertAlmostEqual(s.halt.F[2], -10e3)
        # Vor der Schraube ist der Stab lose: dort wirkt nichts.
        vorn = next(x for x, w in zip(s.stuecke, netz.stuecke) if w.teil == 1 and w.nummer == 0)
        self.assertTrue(all(abs(a) < 1e-6 for g in vorn for a in g))

    def test_zwei_fugen_sind_zwei_wege(self):
        netz = self.netz(doppelt=True)[1]
        self.assertEqual(netz.schnitte().fugen, (None, None))
        self.assertEqual(netz.lose(), [])

    def test_ohne_fuge_ist_ein_teil_lose(self):
        teile = self.netz()[0]
        self.assertEqual(Netz(teile, (), (0, Teilende.ANFANG)).lose(), [1])

    def test_schnittgroessen_hin_und_zurueck(self):
        t = blech(100, 10, 300, x=20, y=30, z=40, neigung=25, drehung=40, rolle=15)
        s = Schnittgroessen(1e3, 2e3, -3e3, 40.0, -50.0, 60.0)
        F, M = t.aeussere(Teilende.ENDE, s)
        for a, b in zip(t.schnittgroessen(t.l, Kraft.am(t.achsen.ort((t.l, 0.0, 0.0)), F, M)), s):
            self.assertAlmostEqual(a, b, places=6)


class TestGegenDieFertigenArten(unittest.TestCase):

    def test_ein_zugstab_am_knotenblech(self):
        """
        Flachstahl 80 × 10 mit 3 M20 8.8 an einem Blech von 120 mm. Gleich wie die fertige Art; von
        Hand: Abscheren 3 · 0.6 · 245 · 800 / 1.25 = 282 kN, netto 0.9 · 360 · (80 − 22) · 10 / 1.25 = 150 kN.
        """
        frei = Knoten().last(N=80.0).grade()
        p = Projekt("Fertig")
        s = p.baustahl("S235").kennung
        v = p.verbindung("Stab", art="knotenblech", tragend="HEA 200", stahl_stab=s, stahl_blech=s, stahl_tragend=s,
                         knotenblech={"stabform": "flachstahl", "b_s": 80.0, "t_s": 10.0, "t": 10.0, "b_K": 120.0,
                                      "alpha": 90.0, "g": 60.0, "l_K": 120.0, "a": 4.0})
        v.kombination("GZT", V=0.0, N=80.0)
        fertig = urteile(gerechnet(p), v)
        self.assertAlmostEqual(80.0 * frei[SCHRAUBE], 3 * 0.6 * 245.0 * 0.8 / 1.25, delta=2.0)
        self.assertAlmostEqual(80.0 * frei[RISS], 0.9 * 360.0 * 58.0 * 10.0 / 1.25 / 1e3, delta=0.5)
        # Die zwei Bleche liegen nebeneinander, 10 mm: das kleine Moment daraus nimmt den Schrauben fast nichts.
        for eigenes, fremdes in ((LOCHRAND, "Lochleibung"), (NAHT, "Kehlnaht")):
            passt = [g for n, g in fertig.items() if fremdes in n]
            self.assertTrue(any(abs(frei[eigenes] / g - 1.0) < 0.01 for g in passt), (eigenes, frei[eigenes], fertig))

    def test_ein_rundum_geschweisster_traeger(self):
        """IPE 300 an HEA 200, a = 5 mm, M = 30 kNm: dieselbe Naht wie am Rahmenknoten."""
        traeger = {"kennung": "T2", "name": "Träger", "profil": "IPE 300", "l": 500.0, "x": 95.0, "z": 500.0}
        k = Knoten((STUETZE, traeger), ({"teil": "T2", "an": "T1", "a": 5.0},), last="T2").last(M=30.0)
        p = Projekt("Fertig")
        s = p.baustahl("S235").kennung
        v = p.verbindung("Rahmen", art="rahmenknoten", stahl_traeger=s, stahl_tragend=s)
        v.kombination("GZT", V=0.0, M=30.0)
        naehte = [g for n, g in urteile(gerechnet(p), v).items() if "ähte" in n or "naht" in n]
        frei = k.grade()[NAHT]
        self.assertTrue(any(abs(frei / g - 1.0) < 0.25 for g in naehte), (frei, naehte))


class TestVonHand(unittest.TestCase):

    def test_ein_blech_unter_querkraft_und_biegung(self):
        """
        Fahne 200 × 10, 150 mm lang, V = 60 kN am Ende: M = 9 kNm, W = 66.7 cm³, σ = 135 N/mm², und
        die Schubfläche ist das ganze Blech, τ = 30 N/mm²: σ_v = 144.7 gegen 223.8 N/mm².
        """
        fahne = {**BLECH, "b": 200.0, "l": 150.0}
        g = Knoten((STUETZE, fahne), (AM_FLANSCH,), last="T2").last(V=60.0).grade()
        sigma, tau = 60e3 * 150.0 / (10.0 * 200.0 ** 2 / 6.0), 60e3 / 2000.0
        self.assertAlmostEqual(g[TEIL], 235.0 / 1.05 / math.hypot(sigma, math.sqrt(3.0) * tau), delta=0.01)

    def test_die_naht_dazu(self):
        """
        Zwei Nähte von 200 mm: längs 60/0.4 = 150 N/mm, quer am Ende 9 kNm / (2 · 200²/6) = 675 N/mm,
        zusammen 691 N/mm.
        """
        fahne = {**BLECH, "b": 200.0, "l": 150.0}
        g = Knoten((STUETZE, fahne), (AM_FLANSCH,), last="T2").last(V=60.0).grade()[NAHT]
        # 4 mm, S235: am Schenkel 0.8 · 235 · 4 · √2 / 1.25 = 851 N/mm, in der Wurzel mehr.
        self.assertAlmostEqual(g, 0.8 * 235.0 * 4.0 * math.sqrt(2.0) / 1.25 / math.hypot(150.0, 675.0), delta=0.01)

    def test_vom_gelenk_aus(self):
        """Greift V an der Naht an, hat sie kein Moment mehr; dafür wächst es bis zum anderen Ende des Blechs."""
        fahne = {**BLECH, "b": 200.0, "l": 150.0}
        am_ende = Knoten((STUETZE, fahne), (AM_FLANSCH,), last="T2").last(V=60.0).grade()
        an_der_naht = Knoten((STUETZE, fahne), (AM_FLANSCH,), last="T2", weg=150.0).last(V=60.0).grade()
        self.assertGreater(an_der_naht[NAHT], 3.0 * am_ende[NAHT])
        self.assertAlmostEqual(an_der_naht[TEIL], am_ende[TEIL], places=2)

    def test_unter_druck_knickt_das_blech(self):
        """Gezogen richten sich zwei Bleche nebeneinander auf, gedrückt biegt sie ihr Versatz."""
        zug, druck = Knoten().last(N=40.0), Knoten().last(N=-40.0)
        self.assertEqual(zug.staende()[KNICKEN], "ohne")
        # W = 80 · 10² / 6 = 1.33 cm³, M = 40 kN · 10 mm: σ = 300 + 50 N/mm², ohne die Löcher mehr.
        self.assertLess(druck.grade()[TEIL], 235.0 / 1.05 / 350.0 * 1.3)
        self.assertGreater(zug.grade()[TEIL], 2.0)
        self.assertLess(druck.grade()[KNICKEN], 1.0)

    def test_an_einem_rohr_biegt_sich_die_wand(self):
        """RRW 200 × 200 × 10, Fahne 200 × 10, Zug 40 kN: F_Rd = 2 · m · (l/a + 4·√(b/a)) = 95 kN."""
        rohr = {**STUETZE, "profil": "RRW 200 x 200 x 10"}
        fahne = {**BLECH, "b": 200.0, "l": 150.0, "x": 100.0}
        g = Knoten((rohr, fahne), (AM_FLANSCH,), last="T2").last(N=40.0).grade()
        m, a = 10.0 ** 2 * 235.0 / 1.05 / 4.0, (180.0 - 10.0) / 2.0
        self.assertAlmostEqual(40.0 * g[WAND], 2.0 * m * (200.0 / a + 4.0 * math.sqrt(180.0 / a)) / 1e3, delta=2.0)


class TestNichtZuGuenstig(unittest.TestCase):
    """Fälle, die einmal grün waren und es nicht sein dürfen (Durchsicht vom 2026-12-26)."""

    def test_ein_eigenes_moment_ist_kein_versatz(self):
        """N = 60 kN und M_z = 0.3 kNm am Stab 80 × 10: 75 + 225 = 300 N/mm², von welcher Seite es auch biegt."""
        for M_z in (0.3, -0.3):
            k = Knoten(kraefte=[{"kombination": "GZT", "teil": "T3", "ende": "ende", "M_z": M_z}]).last(N=60.0)
            with self.subTest(M_z):
                self.assertLess(k.grade()[TEIL], 235.0 / 1.05 / 300.0 + 0.01)
                self.assertEqual(k.staende()[SCHRAUBE], "offen")

    def test_eine_kraft_quer_durch_ein_blech(self):
        """
        Eine Fahne 160 × 6, unten geschweisst, oben drückt ein Blech von 12 mm mit 55 kN daran: ihr Versatz von
        9 mm gibt 0.5 kNm, σ = 57 + 516 N/mm² im waagrechten Schnitt, durch die zwei Löcher 160/116-mal so viel,
        und zwischen Naht und Schrauben knickt sie.
        """
        traeger = {"kennung": "T1", "name": "Träger", "profil": "HEA 200", "l": 600.0}
        fahne = {"kennung": "T2", "name": "Fahne", "art": "blech", "b": 300.0, "t": 6.0, "l": 160.0, "x": 220.0,
                 "z": 245.0}
        lot = {"kennung": "T3", "name": "Lot", "art": "blech", "b": 120.0, "t": 12.0, "l": 400.0, "x": 300.0, "y": 9.0,
               "z": 270.0, "neigung": 90.0}
        k = Knoten((traeger, fahne, lot), (
            {"teil": "T2", "an": "T1", "a": 4.0, "anfang": False, "unten": True},
            {"art": "schrauben", "teil": "T3", "an": "T2", "x": 60.0, "reihen": 2, "spalten": 2}))
        g = k.last(N=-55.0).grade()
        self.assertAlmostEqual(g[TEIL], 235.0 / 1.05 / (55e3 * 10.0 / (116.0 * 6.0)), delta=0.01)
        self.assertLess(g[KNICKEN], 0.6)

    def test_quer_auf_eine_wand_bleibt_offen(self):
        """Eine Platte liegt flach auf der Wand eines Rohrs, und ein Arm zieht oder drückt sie quer dazu."""
        rohr = {"kennung": "T1", "name": "Rohr", "profil": "RRW 200 x 200 x 6", "l": 400.0, "neigung": 90.0}
        platte = {"kennung": "T2", "name": "Platte", "art": "blech", "b": 150.0, "t": 6.0, "l": 150.0, "x": 103.0,
                  "z": 125.0, "neigung": 90.0, "rolle": 90.0}
        arm = {"kennung": "T3", "name": "Arm", "art": "blech", "b": 150.0, "t": 10.0, "l": 200.0, "x": 106.0,
               "z": 200.0}
        rundum = {"teil": "T2", "an": "T1", "a": 4.0, "anfang": True, "ende": True, "oben": True, "unten": True}
        for N in (100.0, -100.0):
            k = Knoten((rohr, platte, arm), (rundum, {"teil": "T3", "an": "T2", "a": 4.0})).last(N=N)
            self.assertEqual(k.staende()[WAND], "offen", N)

    def test_was_lose_haengt_haelt_nichts(self):
        """Ein Druckblech 100 × 10 von 600 mm knickt gleich, ob in seiner Mitte eine lose Lasche sitzt oder nicht."""
        lang = {**BLECH, "b": 100.0, "l": 600.0}
        lasche = {"kennung": "T3", "name": "Lasche", "art": "blech", "b": 60.0, "t": 5.0, "l": 60.0, "x": 360.0,
                  "y": 7.5, "z": 500.0}
        ohne = Knoten((STUETZE, lang), (AM_FLANSCH,), last="T2").last(N=-30.0).grade()[KNICKEN]
        mit = Knoten((STUETZE, lang, lasche), (AM_FLANSCH, {"teil": "T3", "an": "T2", "a": 3.0}), last="T2").last(
            N=-30.0).grade()[KNICKEN]
        self.assertAlmostEqual(ohne, mit)
        self.assertLess(ohne, 1.0)

    def test_gestossene_bleche_knicken_zusammen(self):
        """Der Stoss zwischen zwei gedrückten Blechen weicht mit aus: der Stab allein trüge mehr."""
        kurz = Knoten().last(N=-20.0).grade()[KNICKEN]
        lang = Knoten((STUETZE, {**BLECH, "l": 460.0}, {**STAB, "x": 355.0})).last(N=-20.0).grade()[KNICKEN]
        self.assertLess(lang, 0.8 * kurz)

    def test_an_einer_kurzen_naht_traegt_nur_ihre_breite(self):
        """300 × 8 stumpf auf dem Ende eines Blechs 100 × 30: 220 kN auf 100 · 8 mm² sind 275 N/mm²."""
        halt = {"kennung": "T1", "name": "Halt", "art": "blech", "b": 100.0, "t": 30.0, "l": 200.0}
        breit = {"kennung": "T2", "name": "Breit", "art": "blech", "b": 300.0, "t": 8.0, "l": 300.0, "x": 200.0}
        g = Knoten((halt, breit), ({"teil": "T2", "an": "T1", "a": 5.6},), last="T2").last(N=220.0).grade()
        self.assertAlmostEqual(g[TEIL], 235.0 / 1.05 / 275.0, delta=0.01)

    def test_ausmittige_loecher_ruecken_die_achse(self):
        """
        120 × 10, ein Loch von 22 mm, 30 mm neben der Achse: sie rückt 6.7 mm. N = 150 kN gibt
        153 N/mm² und dazu 1.01 kNm auf 17.7 cm³, 57 N/mm².
        """
        q = blech(120, 10, 300).querschnitt(None, 0.0, 0.0, 0.0, [Loch(0.0, 0.03, 1, 0.01, 0.022)])
        self.assertAlmostEqual(q.s_z * 1e3, -220.0 * 30.0 / 980.0, places=6)
        g = q.um_die_achse(Schnittgroessen(150e3, 0.0, 0.0, 0.0, 0.0, 0.0))
        self.assertAlmostEqual(q.spannungen(g)[0] / 1e6, 210.0, delta=1.0)

    def test_ein_block_reisst_bis_zum_rand(self):
        """
        Fünf M20 übereinander, 30 mm vom Rand, V = 100 kN durch ihre Mitte: der Block reisst zum Rand hin ab,
        (0.9 · 360 · (30 − 11) + 235/√3 · 270) · 10 / 1.25 = 342 kN, beidseits geschert wären es 586 kN.
        """
        k = Knoten((STUETZE, {**BLECH, "b": 300.0}, {**STAB, "b": 300.0, "l": 300.0}),
                   (AM_FLANSCH, {**DREI, "x": 30.0, "reihen": 1, "spalten": 5}), weg=270.0)
        self.assertAlmostEqual(100.0 * k.last(V=100.0).grade()[RISS],
                               (0.9 * 360.0 * 19.0 + 235.0 / math.sqrt(3.0) * 270.0) * 10.0 / 1.25 / 1e3, delta=1.0)


class TestWasFehlt(unittest.TestCase):

    def test_zwei_wege_bleiben_offen(self):
        k = Knoten(fugen=(AM_FLANSCH, DREI, {"teil": "T3", "an": "T2", "oben": True, "unten": True, "anfang": False}))
        self.assertEqual(set(k.last(N=40.0).staende().values()), {"offen"})

    def test_eine_schraube_traegt_kein_moment(self):
        k = Knoten(fugen=(AM_FLANSCH, {**DREI, "reihen": 1})).last(V=5.0)
        ist = k.staende()
        self.assertEqual((ist[SCHRAUBE], ist[LOCHRAND]), ("offen", "offen"))
        # Unter Zug allein geht es: um sie herum trägt ein Streifen von 3 · d_0, ohne das Loch 44 mm.
        k = Knoten(fugen=(AM_FLANSCH, {**DREI, "reihen": 1})).last(N=30.0)
        self.assertAlmostEqual(30.0 * k.grade()[RISS], 0.9 * 360.0 * 44.0 * 10.0 / 1.25 / 1e3, delta=0.5)

    def test_was_fehlt_ist_grau(self):
        for k in (Knoten(teile=(), fugen=(), last="", halt=""), Knoten(halt=""), Knoten(last=""),
                  Knoten(fugen=(DREI,))):
            k.last(N=40.0)
            aufbau = aufbauen(k.p)
            with self.subTest(hinweise=aufbau.teile[k.v.kennung].hinweise):
                self.assertEqual(k.staende(), {})
                self.assertNotIn(True, [falsch for _, falsch in unfertig(k.p).values()])

    def test_was_falsch_ist_ist_rot(self):
        for k, wort in ((Knoten(fugen=(AM_FLANSCH, {**DREI, "x": 85.0})), "vom Rand"),
                        (Knoten(fugen=(AM_FLANSCH, {**DREI, "p_1": 40.0})), "auseinander"),
                        (Knoten(teile=(STUETZE, BLECH, {**STAB, "y": 15.0})), "liegt dort nicht an"),
                        (Knoten(fugen=(AM_FLANSCH, {**DREI, "an": "T3"})), "mit sich selbst"),
                        (Knoten(weg=500.0), "nur 400 mm lang")):
            with self.subTest(wort):
                grund, falsch = k.last(N=40.0).grund()
                self.assertIn(wort, grund)
                self.assertTrue(falsch)

    def test_der_erste_knoten_ist_gruen(self):
        """«Mit einem Beispiel beginnen» gibt einen Knoten, der mit 100 kN aufgeht."""
        k = Knoten()
        k.v.freierknoten = startknoten()
        self.assertEqual(set(k.last(V=100.0).staende().values()), {"erfuellt"})


if __name__ == "__main__":
    unittest.main()
