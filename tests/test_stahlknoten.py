"""
Mehrere Anschlüsse an einer Stütze gegen Zahlen, die von Hand gerechnet sind:
das Gleichgewicht am Knoten, die Stütze unter N und M (SIA 263:2013, 5.1.6), ihr
Steg im Schubfeld, der Steg, an dem von beiden Seiten etwas sitzt, und wie ein
Anschluss sie örtlich beansprucht (4.6).
"""

import math
import unittest

from opencivil.projekt.aufbau import aufbauen
from opencivil.projekt.projekt import Projekt
from opencivil.verbindungen.stuetzenknoten import (
    Angriff, Blechkraft, Blechstelle, Schubfeld, Seite, stegzuege, verlauf,
)
from tests.test_verbindung_app import gerechnet, staende, unfertig, urteile, zeichnung

STUETZE, SCHUB, STEG = "Stütze am Knoten", "Schub in der Stütze", "Steg von beiden Seiten"

#: S235, N/mm²; eine HEA 200 in mm.
F_YD, TAU_YD = 235.0 / 1.05, 235.0 / math.sqrt(3.0) / 1.05
A, H, B, T_F, T_W, R = 5383.0, 190.0, 200.0, 10.0, 6.5, 18.0


class Knoten:
    """Ein Projekt mit Verbindungen an einer HEA 200 und dem Knoten, der sie zusammenfasst."""

    def __init__(self, **knoten):
        self.p = Projekt("Knoten")
        self.stahl = self.p.baustahl("S235").kennung
        self.knoten = knoten
        self.anschluesse = []

    def dazu(self, seite, z=0.0, kombination="GZT", kraefte=None, **felder):
        v = self.p.verbindung(f"Anschluss {len(self.anschluesse) + 1}", **felder)
        v.kombination(kombination, **(kraefte or {}))
        self.anschluesse.append({"verbindung": v.kennung, "seite": seite, "z": z})
        return v

    def rahmen(self, seite="rechts", z=0.0, V=0.0, N=0.0, M=0.0, **felder):
        return self.dazu(seite, z, kraefte={"V": V, "N": N, "M": M}, art="rahmenknoten", **felder)

    def eintrag(self, tragend="HEA 200", **kombination):
        v = self.p.verbindung("Knoten", art="stahlknoten", tragend=tragend, stahlknoten={
            "anschluesse": self.anschluesse, **self.knoten})
        if kombination:
            v.kombination("GZT", **{"V": 0.0, **kombination})
        return v

    def schnitte(self, v):
        """Die Schnitte der einen Kombination, von oben nach unten."""
        aufbau = aufbauen(self.p)
        return next(iter(aufbau.befund_im_aufbau(aufbau.teile[v.kennung]).wirkungen.values())).schnitte


class TestGleichgewicht(unittest.TestCase):

    def test_nichts_geht_verloren(self):
        """Oben und unten zusammen mit allem, was angreift: N, V und M um einen Punkt geben null."""
        angriffe = [Angriff(0.1, 0.15, 200e3, 0.0), Angriff(0.1, -0.15, -180e3, 0.0), Angriff(0.12, 0.0, 0.0, -90e3),
                    Angriff(-0.1, 0.05, -30e3, 40e3, 5e3)]
        s = verlauf(angriffe, (), -300e3, 12e3, 7e3)
        oben, unten = s[0], s[-1]
        self.assertAlmostEqual(unten.N, oben.N + sum(a.F for a in angriffe))
        self.assertAlmostEqual(unten.V, oben.V + sum(a.H for a in angriffe))
        # Um den untersten Punkt: jede waagrechte Kraft mit ihrem Hebel über ihm.
        M = oben.M - oben.V * (oben.z - unten.z) + sum(
            a.s * a.F + a.C - a.H * (a.z - unten.z) for a in angriffe)
        self.assertAlmostEqual(unten.M, M)

    def test_quer_zum_steg_ist_eine_andere_biegung(self):
        s = verlauf([Angriff(0.1, 0.0, 0.0, -50e3, quer=True)], (), 0.0, 0.0, 0.0)[-1]
        self.assertEqual((s.N, s.V, s.M), (-50e3, 0.0, 0.0))
        self.assertAlmostEqual(s.M_z, -5e3)

    def test_das_schubfeld_gilt_nur_wo_der_abschnitt_ganz_darin_liegt(self):
        feld = Schubfeld(-0.1, 0.1, 0.0)
        s = verlauf([Angriff(0.0, z, 1e3, 0.0) for z in (0.1, 0.0, -0.1, -0.3)], (feld,), 0.0, 0.0, 0.0)
        self.assertEqual([x.feld is feld for x in s], [False, True, True, True, True, False, False, False])


class TestStuetze(unittest.TestCase):

    def test_rahmenknoten_von_hand(self):
        """
        IPE 300, V = 100, M = −60; oben N = −300, V = −20. z = 289.3 mm: die Flansche ziehen und
        drücken mit 207.4 kN. Unten M = 40 · 0.1447 ... von Hand −63.7 kNm, N = −400 kN.
        """
        k = Knoten()
        k.rahmen(V=100.0, M=-60.0)
        v = k.eintrag(V=-20.0, N=-300.0)
        z = (300.0 - 10.7) / 1e3
        F = 60.0 / z
        M_u = -(F - 20.0) * z - 100.0 * H / 2e3
        s = k.schnitte(v)
        self.assertAlmostEqual(s[-1].M / 1e3, M_u, places=2)
        self.assertAlmostEqual(s[-1].N / 1e3, -400.0)
        self.assertAlmostEqual(max(abs(x.V) for x in s) / 1e3, F - 20.0, places=2)
        # (45) mit dem Anteil des Stegs a und der bezogenen Normalkraft n.
        n = 400e3 / (A * F_YD)
        a = (A - 2.0 * B * T_F) / A
        W_pl = 429.5e3
        M_N = W_pl * F_YD / 1e6 * (1.0 - n) / (1.0 - 0.5 * a)
        grade = urteile(gerechnet(k.p), v)
        self.assertAlmostEqual(grade[STUETZE], M_N / abs(M_u), delta=0.011)
        A_v = A - 2.0 * B * T_F + (T_W + 2.0 * R) * T_F
        self.assertAlmostEqual(grade[SCHUB], A_v * TAU_YD / 1e3 / (F - 20.0), delta=0.011)

    def test_gleiche_traeger_heben_sich_auf(self):
        """Links und rechts dasselbe: die Stütze bekommt nur N, und kein Moment."""
        k = Knoten()
        v1 = k.rahmen("rechts", V=80.0, M=-50.0)
        k.anschluesse.append({"verbindung": v1.kennung, "seite": "links"})
        s = k.schnitte(k.eintrag(N=-100.0))
        self.assertAlmostEqual(s[-1].N / 1e3, -260.0)
        for x in s:
            self.assertAlmostEqual(x.M / 1e3, 0.0)
            self.assertAlmostEqual(x.V / 1e3, 0.0)

    def test_gelenkiger_traeger_biegt_mit_seinem_abstand(self):
        """Das Gelenk der Vorgabe liegt auch in den Schrauben: V · (h/2 + z) biegt die Stütze."""
        k = Knoten()
        v1 = k.dazu("links", kraefte={"V": 100.0})
        k.dazu("rechts", kraefte={"V": 100.0}, fahnenblech={"gelenk": "naht"})
        v = k.eintrag(N=-100.0)
        aufbau = aufbauen(k.p)
        hebel = aufbau.befund_im_aufbau(aufbau.teile[v1.kennung]).form.z
        self.assertGreater(hebel, 0.04)
        self.assertAlmostEqual(k.schnitte(v)[-1].M / 1e3, 100.0 * hebel, places=3)

    def test_strebe_gibt_beide_anteile(self):
        """Unter 45° nach oben: die Hälfte im Quadrat waagrecht, die andere lotrecht."""
        k = Knoten()
        k.dazu("rechts", kraefte={"V": 0.0, "N": 100.0}, art="knotenblech")
        s = k.schnitte(k.eintrag(N=-200.0))[-1]
        self.assertAlmostEqual(s.V / 1e3, 100.0 / math.sqrt(2.0), places=3)
        self.assertAlmostEqual(s.N / 1e3, -200.0 + 100.0 / math.sqrt(2.0), places=3)

    def test_am_steg_um_die_schwache_achse(self):
        """Ein Träger am Steg biegt die Stütze quer: die Rechnung zählt linear zusammen."""
        k = Knoten()
        k.dazu("vorn", kraefte={"V": 60.0}, traeger="IPE 160", art="stirnplatte", stirnplatte={
            "anschluss": "stuetzensteg", "schrauben": {"groesse": "M12", "reihen": 2, "abstaende": "eigene",
                                                       "w": 70.0, "p_1": 50.0, "e_1": 30.0, "e_2": 25.0}})
        v = k.eintrag(N=-300.0)
        s = k.schnitte(v)[-1]
        self.assertAlmostEqual(s.M, 0.0)
        self.assertAlmostEqual(abs(s.M_z) / 1e3, 60.0 * (T_W / 2.0 + 10.0) / 1e3, places=3)
        M_z = 203.8e3 * F_YD / 1e6
        self.assertAlmostEqual(urteile(gerechnet(k.p), v)[STUETZE],
                               1.0 / (360e3 / (A * F_YD) + abs(s.M_z) / 1e3 / M_z), delta=0.011)


class TestStegVonBeidenSeiten(unittest.TestCase):

    PLATTE = {"anschluss": "stuetzensteg", "schrauben": {"groesse": "M12", "reihen": 2, "abstaende": "eigene",
                                                         "w": 70.0, "p_1": 50.0, "e_1": 30.0, "e_2": 25.0}}

    def knoten(self, **hinten):
        k = Knoten()
        for seite, mehr in (("vorn", {}), ("hinten", hinten)):
            k.dazu(seite, kraefte={"V": 60.0}, traeger="IPE 160", art="stirnplatte",
                   stirnplatte={**self.PLATTE, "schrauben": {**self.PLATTE["schrauben"], **mehr}})
        return k, k.eintrag(N=-100.0)

    def test_dieselben_schrauben_druecken_doppelt(self):
        k, v = self.knoten()
        grade = urteile(gerechnet(k.p), v)
        einzeln = urteile(gerechnet(k.p), k.p.verbindungen[0])
        self.assertIn(STEG, grade)
        self.assertLess(grade[STEG], einzeln["Lochleibung"] * 2.0)

    def test_andere_schrauben_sind_offen_mit_grund(self):
        k, v = self.knoten(p_1=60.0)
        d = gerechnet(k.p)
        self.assertEqual(staende(d, v)[STEG], "offen")

    def test_ohne_gegenueber_kein_nachweis(self):
        k = Knoten()
        k.dazu("vorn", kraefte={"V": 60.0}, traeger="IPE 160", art="stirnplatte", stirnplatte=self.PLATTE)
        v = k.eintrag(N=-100.0)
        self.assertNotIn(STEG, urteile(gerechnet(k.p), v))


class TestEinleitung(unittest.TestCase):
    """Wie ein Blech oder ein Träger ohne Rippen die HEA 200 örtlich beansprucht."""

    FLANSCH, BIEGUNG, BEIDE = "Steg hinter einem Blech", "Biegung des Stegs", "Druck von beiden Seiten"
    E = 210000.0

    def ausweichen(self, s_s, eta):
        """(15) und (16), N."""
        beta = [min(1.25, (B / 2.0 / 5.0 / T_F) ** 0.25), max(1.0, math.sqrt(60.0 * T_W / (H - T_F))),
                min(1.5, 1.0 + s_s / (H - T_F)), min(1.0, 1.5 - eta)]
        einer = 0.5 * T_W ** 2 * 235.0 * math.sqrt(self.E / 235.0 * T_F / T_W) * math.prod(beta) / 1.05
        beide = (3.0 * T_W ** 2 * 235.0 * math.sqrt(self.E * T_F / 235.0 / (H - T_F))
                 * beta[0] * beta[2] * beta[3] / 1.05)
        return einer, beide

    def test_strebe_am_flansch(self):
        """Ein Knotenblech von 340 mm unter 45°, 200 kN: je 141.4 kN quer und längs."""
        for N in (200.0, -200.0):
            k = Knoten()
            k.dazu("rechts", kraefte={"V": 0.0, "N": N}, art="knotenblech", knotenblech={"l_K": 340.0})
            v = k.eintrag(N=-200.0)
            H_Ed = 200e3 / math.sqrt(2.0)
            grad = F_YD / (2.0 * H_Ed / ((340.0 + 10.0 * T_F) * T_W))   # √(σ² + 3τ²) mit σ = τ ist 2σ
            self.assertAlmostEqual(urteile(gerechnet(k.p), v)[self.FLANSCH], grad, delta=0.011)

    def test_das_ende_der_stuetze_und_ein_nachbar_nehmen_breite(self):
        k = Knoten(stuetzenende="endet")
        for z in (0.0, 380.0):
            k.dazu("rechts", z, kraefte={"V": 0.0, "N": 50.0}, art="knotenblech", knotenblech={"l_K": 340.0})
        v = k.eintrag()
        aufbau = aufbauen(k.p)
        unten, oben = aufbau.befund_im_aufbau(aufbau.teile[v.kennung]).bausteine.bleche
        self.assertAlmostEqual(unten.ueber, 0.020)
        self.assertAlmostEqual(oben.ueber, 0.0)
        self.assertAlmostEqual(oben.vom_ende, 0.170)

    def test_strebe_am_steg_biegt_ihn(self):
        """Fliesslinien um ein Blech von 12 × 200 mm, der Steg 170 mm breit und an den Flanschen gelenkig."""
        k = Knoten()
        k.dazu("vorn", kraefte={"V": 0.0, "N": 30.0}, art="knotenblech", knotenblech={"l_K": 340.0, "t": 12.0})
        v = k.eintrag(N=-200.0)
        s = k.schnitte(v)[0]
        b = H - 2.0 * T_F
        a = (b - 12.0) / 2.0
        n = -s.N / A / F_YD
        m = T_W ** 2 * F_YD / 4.0 * (1.0 - n ** 2)
        R = 2.0 * m * (340.0 / a + 4.0 * math.sqrt(b / a))
        self.assertAlmostEqual(urteile(gerechnet(k.p), v)[self.BIEGUNG], R * math.sqrt(2.0) / 30e3, delta=0.011)

    def test_zwei_streben_am_steg_ziehen_zusammen(self):
        """Nah beieinander und nach derselben Seite: eine Biegung aus beiden, auf der Länge beider."""
        einzeln = Blechstelle("a", Seite.VORN, 0.0, 0.2, 0.012, 0.0, math.inf)
        daneben, weit = einzeln._replace(unten=0.3, oben=0.5), einzeln._replace(unten=1.0, oben=1.2)
        gegenueber = einzeln._replace(seite=Seite.HINTEN)
        zug, druck = Blechkraft(1e4, 0.0, 0.0), Blechkraft(-1e4, 0.0, 0.0)
        for andere, kraft, laengen in ((daneben, zug, [0.4]), (weit, zug, [0.2, 0.2]), (daneben, druck, [0.2, 0.2]),
                                       (gegenueber, druck, [0.2]), (gegenueber, zug, [0.2, 0.2])):
            zuege = stegzuege([(einzeln, zug), (andere, kraft)], 0.17)
            self.assertEqual([round(x.l, 6) for x in zuege], laengen)

    def test_zwei_rahmen_druecken_von_beiden_seiten(self):
        """Links und rechts M = −60 kNm: unten drücken beide mit 207.4 kN, und es gilt (16) statt (15)."""
        k = Knoten()
        rahmen = k.rahmen(M=-60.0)
        k.anschluesse.append({"verbindung": rahmen.kennung, "seite": "links"})
        v = k.eintrag(N=-300.0)
        einer, beide = self.ausweichen(10.7, 300e3 / A / F_YD)
        F = 60e6 / (300.0 - 10.7)
        self.assertLess(beide, 0.8 * einer)
        self.assertAlmostEqual(urteile(gerechnet(k.p), v)[self.BEIDE], beide / F, delta=0.011)

    def test_drueckt_eine_seite_weniger_zaehlt_der_rest_einseitig(self):
        k = Knoten()
        k.rahmen("rechts", M=-60.0)
        k.rahmen("links", M=-20.0)
        v = k.eintrag(N=0.0)
        W = 388.6e3
        einer, beide = self.ausweichen(10.7, min(1.0, 40e6 / W / F_YD))
        F, f = 60e6 / 289.3, 20e6 / 289.3
        self.assertAlmostEqual(urteile(gerechnet(k.p), v)[self.BEIDE], 1.0 / (f / beide + (F - f) / einer), delta=0.011)

    def test_mit_rippen_drueckt_nichts_auf_den_steg(self):
        k = Knoten()
        rahmen = k.rahmen(M=-60.0, rahmenknoten={"rippen": "beide"})
        k.anschluesse.append({"verbindung": rahmen.kennung, "seite": "links"})
        self.assertNotIn(self.BEIDE, urteile(gerechnet(k.p), k.eintrag(N=-300.0)))


class TestKombinationen(unittest.TestCase):

    def test_die_stuetze_endet(self):
        """Dann sind es die Kombinationen der Anschlüsse, und über dem Knoten ist nichts."""
        k = Knoten(stuetzenende="endet")
        k.rahmen(V=60.0, M=-40.0, rahmenknoten={"stuetzenende": "endet"})
        v = k.eintrag()
        self.assertEqual(set(staende(gerechnet(k.p), v).values()), {"erfuellt"})
        self.assertAlmostEqual(k.schnitte(v)[0].N, 0.0)

    def test_von_oben_auf_ein_ende_ist_rot(self):
        k = Knoten(stuetzenende="endet")
        k.rahmen(V=60.0, M=-40.0, rahmenknoten={"stuetzenende": "endet"})
        v = k.eintrag(N=-100.0)
        grund, falsch = unfertig(k.p)[v.kennung]
        self.assertTrue(falsch)
        self.assertIn("über ihm wirkt nichts", grund)

    def test_eine_fehlende_kombination_ist_offen(self):
        k = Knoten()
        k.dazu("rechts", kombination="Wind", kraefte={"V": 50.0})
        v = k.eintrag(N=-100.0)
        aufbau = aufbauen(k.p)
        teil = aufbau.teile[v.kennung]
        self.assertIn("keine Kombination «GZT»", teil.ohne_nachweis)
        self.assertEqual(aufbau.ziele_von(v.kennung), [])

    def test_was_der_knoten_nicht_rechnet_steht_da(self):
        k = Knoten()
        k.dazu("rechts", kraefte={"V": 50.0}).kombination("Wind", V=20.0)
        v = k.eintrag(N=-100.0)
        self.assertIn("«Anschluss 1» hat noch 1 Kombination, die der Knoten nicht rechnet: Wind.",
                      aufbauen(k.p).teile[v.kennung].hinweise)

    def test_aus_dem_balkensystem_zaehlt_der_name_im_system(self):
        """Riegel und Stütze eines Rahmens: beide heissen dort «GZT», hier mit ihrem Stabende."""
        k = Knoten()
        s = k.p.balkensystem("Rahmen")
        stuetze, profil = s.stahlprofil("HEA 200", "HEA 200"), s.stahlprofil("IPE 300", "IPE 300")
        stahl = s.baustahl(k.stahl)
        unten = s.linie((0, 0), (0, 3), querschnitt=stuetze, material=stahl)
        oben = s.linie((0, 3), (0, 6), querschnitt=stuetze, material=stahl)
        riegel = s.linie((0, 3), (5, 3), querschnitt=profil, material=stahl)
        for ort, lager in (((0, 0), "eingespannt"), ((0, 6), "gelenkig"), ((5, 3), "gelenkig")):
            s.lager_an(ort, lager)
        fall = s.lastfall("Last")
        s.stablast(fall, riegel, wert=20.0)
        s.kombination("GZT", (fall, 1.0))

        def am_stabende(v, **enden):
            v.von_stabenden.system = s.kennung
            for wo, linie in enden.items():
                setattr(v.von_stabenden, wo, [linie.kennung])
            return v

        v1 = am_stabende(k.p.verbindung("Riegel", art="rahmenknoten"), anfaenge=riegel)
        darunter = am_stabende(k.p.verbindung("Unten", art="rahmenknoten"), enden=unten)
        k.anschluesse.append({"verbindung": v1.kennung, "seite": "rechts"})
        v = am_stabende(k.eintrag(), anfaenge=oben)
        self.assertEqual(set(staende(gerechnet(k.p), v)), {STUETZE, SCHUB})
        # Im Stab darunter steht dasselbe wie im System -- bis auf die Hebel, die es nicht kennt: V des
        # Riegels greift an der Fläche an, und geschnitten wird an seinen Flanschen statt in seiner Achse.
        aufbau, d = aufbauen(k.p), (300.0 - 10.7) / 2e3
        N, V, M = (aufbau.teile[darunter.kennung].aus_system.kraefte[0][1].werte[x] for x in ("N", "V_z", "M_y"))
        V_R = aufbau.teile[v1.kennung].aus_system.kraefte[0][1].werte["V_z"]
        schnitte = k.schnitte(v)
        self.assertAlmostEqual(schnitte[-1].N, N, delta=1.0)
        self.assertAlmostEqual(abs(schnitte[-1].V), abs(V), delta=1.0)
        self.assertAlmostEqual(schnitte[-1].M, M - d * (schnitte[0].V + schnitte[-1].V) - V_R * H / 2e3, delta=1.0)


class TestPasstNicht(unittest.TestCase):

    def test_eine_andere_stuetze(self):
        k = Knoten()
        k.rahmen(M=-20.0, tragend="HEA 240")
        v = k.eintrag(N=-100.0)
        grund, falsch = unfertig(k.p)[v.kennung]
        self.assertTrue(falsch)
        self.assertIn("HEA 240", grund)

    def test_ein_haupttraeger_ist_keine_stuetze(self):
        k = Knoten()
        k.dazu("vorn", kraefte={"V": 20.0}, tragend="IPE 500", fahnenblech={"anschluss": "traegersteg", "g": 100.0})
        v = k.eintrag(N=-100.0, tragend="IPE 500")
        self.assertIn("sitzt an keiner Stütze", unfertig(k.p)[v.kennung][0])

    def test_ein_flanschanschluss_am_steg(self):
        k = Knoten()
        k.rahmen("vorn", M=-20.0)
        v = k.eintrag(N=-100.0)
        self.assertIn("er sitzt links oder rechts", unfertig(k.p)[v.kennung][0])

    def test_zwei_am_selben_ort_und_doch_ein_bild(self):
        k = Knoten()
        k.rahmen(M=-20.0)
        k.dazu("rechts", z=200.0, kraefte={"V": 0.0, "N": 20.0}, art="knotenblech")
        v = k.eintrag(N=-100.0)
        grund, falsch = unfertig(k.p)[v.kennung]
        self.assertTrue(falsch)
        self.assertIn("überdecken sich", grund)
        self.assertGreater(len(zeichnung(k.p, v)["koerper"]), 5)

    def test_weit_genug_auseinander_geht_es(self):
        k = Knoten()
        k.rahmen(M=-20.0)
        k.dazu("rechts", z=400.0, kraefte={"V": 0.0, "N": 20.0}, art="knotenblech")
        self.assertNotIn(k.eintrag(N=-100.0).kennung, unfertig(k.p))

    def test_was_nur_fehlt_ist_grau(self):
        for anschluesse, satz in (([], "noch kein Anschluss"), ([{}], "noch keine Verbindung gewählt"),
                                  ([{"verbindung": "v99"}], "fehlt")):
            with self.subTest(satz=satz):
                k = Knoten()
                k.anschluesse = anschluesse
                v = k.eintrag(N=-100.0)
                teil = aufbauen(k.p).teile[v.kennung]
                self.assertIn(satz, teil.ohne_nachweis)

    def test_eine_verbindung_die_nicht_rechnet(self):
        k = Knoten()
        k.dazu("rechts", kraefte={"V": 20.0}, fahnenblech={"schrauben": {"abstaende": "eigene", "e_2": 5.0}})
        v = k.eintrag(N=-100.0)
        self.assertIn("«Anschluss 1» rechnet nicht", aufbauen(k.p).teile[v.kennung].ohne_nachweis)


class TestFolge(unittest.TestCase):

    def test_ein_knoten_vor_seinen_anschluessen(self):
        """Gebaut wird er nach ihnen; im Bericht bleibt er, wo er steht."""
        k = Knoten()
        k.rahmen(M=-20.0)
        v = k.eintrag(N=-100.0)
        k.p.verbindungen.reverse()
        self.assertEqual(set(staende(gerechnet(k.p), v).values()), {"erfuellt"})
        self.assertEqual([t for t in aufbauen(k.p).teile], [v.kennung, k.anschluesse[0]["verbindung"]])

    def test_ein_benutzter_anschluss_laesst_sich_nicht_loeschen(self):
        k = Knoten()
        v1 = k.rahmen(M=-20.0)
        v = k.eintrag(N=-100.0)
        self.assertEqual([e.kennung for e in k.p.verweise(v1.kennung)], [v.kennung])


class TestBild(unittest.TestCase):

    def test_eine_stuetze_und_alles_an_seinem_platz(self):
        """Links spiegelt rechts, und die Stütze steht einmal da."""
        k = Knoten()
        v1 = k.rahmen(M=-20.0)
        k.anschluesse.append({"verbindung": v1.kennung, "seite": "links"})
        z = zeichnung(k.p, k.eintrag(N=-100.0))
        self.assertEqual(len(z["sichten"]), 1)
        self.assertEqual(sum(x["rolle"] == "tragend" for x in z["koerper"]), 1)
        xs = [p[0] for t in z["sichten"][0]["teile"] for p in t.get("flaeche", ())]
        self.assertAlmostEqual(min(xs), -max(xs))
        self.assertGreater(max(xs), H / 2.0 + 50.0)

    def test_am_steg_gibt_es_die_ansicht_auf_den_flansch(self):
        k = Knoten()
        k.dazu("vorn", kraefte={"V": 60.0}, traeger="IPE 160", art="stirnplatte",
               stirnplatte=TestStegVonBeidenSeiten.PLATTE)
        z = zeichnung(k.p, k.eintrag(N=-100.0))
        self.assertEqual([s["titel"] for s in z["sichten"]], ["Ansicht auf den Flansch der Stütze"])
        # Vorn ist beim Betrachter: im Raum liegt der Träger vor dem Steg.
        self.assertLess(min(p[1] for x in z["koerper"] if x["rolle"] != "tragend" for p in x.get("grund", ())), -T_W)


if __name__ == "__main__":
    unittest.main()
