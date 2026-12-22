"""
Grundbruch und Gleiten eines Flachfundaments (opencivil.geotechnik.grundbruch).

Die Faktoren gegen die Tabellen des Kapitels 9.2, das der Benutzer geliefert
hat (9.2.8, 9.2.11, 9.2.13, 9.2.14, 9.2.16, 9.2.17, 9.2.18), und gegen seine
eigene Tabelle der Faktoren; dazu die Lagen des Grundwassers, die
undrainierte Formel, das Gleiten, die Pruefungen der Eingabe und was die
Oberflaeche davon zu sehen bekommt. Seit 2026-12-18 der Streifen, das
oertliche Abscheren, die Ausmitte mit b' und L' und das Kippen -- gegen das
Beispiel 17.14 des Buches und die Tabelle «Statischer_Grundbruch.xlsx» des
Benutzers.
"""

import copy
import math
import unittest
from types import SimpleNamespace

from opencivil.bericht.zusammenfassung import angaben, nachweistabelle, zusammenfassen
from opencivil.core.nachweis import Stand
from opencivil.core.protokoll import HinweisArt, HinweisBlock
from opencivil.geotechnik.grundbruch import gleitkoerper
from opencivil.projekt import GrundbruchEintrag, Projekt, ProjektFehler
from opencivil.projekt.lesen import inhalt_pruefen
from opencivil.web import dienst
from opencivil.web.katalogdaten import katalog
from tests.boeden import grundbruch
from tests.karten import block, saetze
from tests.unfertig import meldung


def feldgrund(**felder):
    """Was ein Feld des Grundbruchs zu diesen Zahlen sagt -- leer, wenn es sie nimmt."""
    alt = grundbruch(probe(), "F").als_dict()
    antwort = dienst.bearbeite("eintrag_pruefen", {"liste": "grundbrueche", "alt": alt,
                                                   "neu": {**alt, **felder}})
    assert antwort.status == 200, antwort.daten
    return antwort.daten["grund"]


def probe():
    """Ein Projekt mit dem Wasser, γ_w = 10 kN/m³ -- ohne es rechnet drainiert kein Grundbruch."""
    p = Projekt(name="Probe")
    p.fluessigkeit()
    return p


def rechnen(kombinationen=(("K", 1000.0, 0.0),), **felder):
    """
    Ein Fundament mit Partialfaktoren 1 und γ_R = 1, wo nicht anders gesagt:
    phi_eff ist dann phi_k, s_u,d ist s_u,k, und die Widerstände sind die des
    Buches.
    """
    p = probe()
    g = grundbruch(p, "F", **{"gamma_phi": 1.0, "gamma_c": 1.0, "gamma_cu": 1.0, "gamma_R": 1.0,
                              **felder})
    # Je Kombination Name, N und T -- dazu, wo sie ausmittig steht, M_b und M_L.
    for name, N, T, *momente in kombinationen:
        g.kombination(name, N_Ed=N, T_Ed=T, **dict(zip(("M_b", "M_L"), momente)))
    aufbau = p.aufbauen()
    loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
    return aufbau, loesung, loesung.befunde[aufbau.feld("grundbruch")["g1"].id]


def zahlen(spalte):
    """Die Faktoren einer Spalte als Zahlen: ``zahlen(c).N`` statt ``c.N.groesse.si``."""
    return SimpleNamespace(**{n: getattr(spalte, n).groesse.si for n in "Nsdgb"})


def faktoren(**felder):
    """Je Spalte der Formel ihre Faktoren als Zahlen."""
    return {kurz: zahlen(s) for kurz, s in rechnen(**felder)[2].spalten.items()}


def urteile(aufbau, loesung, feld):
    """Die Urteile des Nachweises ``feld`` des Grundbruchs g1, in der Folge der Kombinationen."""
    raum = aufbau.feld(feld)["g1"].id
    return [u for u in loesung.urteile if u.raum == raum]


def annahmen(loesung):
    return [b.text for b in loesung.protokoll.bloecke
            if isinstance(b, HinweisBlock) and b.art is HinweisArt.ANNAHME]


class TestTabellenDesKapitels(unittest.TestCase):
    """
    Die Zahlenwerte des Kapitels -- auf die Stellen, mit denen sie dort
    stehen. Einige Tabellenwerte weichen um eine Einheit der letzten Stelle
    von ihrer eigenen Formel ab (das Buch rundet nicht einheitlich); dort ist
    die Toleranz eine Stelle weiter und die Abweichung genannt.
    """

    def test_tragfaehigkeitsfaktoren_wie_tabelle_9_2_8(self):
        tabelle = {5.0: (6.5, 1.6, 0.1), 10.0: (8.3, 2.5, 0.5), 25.0: (20.7, 10.6, 8.1),
                   27.5: (24.9, 13.9, 12.1), 30.0: (30.1, 18.4, 18.1),
                   32.5: (37.0, 24.6, 27.0), 35.0: (46.1, 33.3, 40.7),
                   37.5: (58.4, 45.8, 61.9), 40.0: (75.3, 64.2, 95.4),
                   42.5: (99.2, 91.9, 150.0), 45.0: (134.0, 135.0, 241.0)}
        for phi, erwartet in tabelle.items():
            s = faktoren(phi_k=phi)
            for wert, soll in zip((s["c"].N, s["q"].N, s["g"].N), erwartet):
                with self.subTest(phi=phi, soll=soll):
                    # N_q bei 25° ist 10.66 -- die Tabelle schneidet ab: 10.6.
                    self.assertAlmostEqual(wert, soll, delta=max(0.07, 0.005 * soll))

    def test_gleitkoerper_wie_tabelle_9_2_11(self):
        tabelle = {20.0: (2.5, 1.2), 25.0: (3.3, 1.4), 30.0: (4.3, 1.6), 35.0: (5.8, 1.9),
                   40.0: (8.0, 2.4), 45.0: (11.6, 3.0)}
        for phi, (L, H) in tabelle.items():
            befund = rechnen(phi_k=phi, b=2.0, L=2.0)[2]
            with self.subTest(phi=phi):
                self.assertAlmostEqual(befund.L_gl / 2.0, L, delta=0.051)
                # H/b ist bei 25° 1.35 und bei 40° 2.35 -- die Tabelle: 1.4, 2.4.
                self.assertAlmostEqual(befund.H_gl / 2.0, H, delta=0.06)

    def test_formfaktoren_wie_tabelle_9_2_13(self):
        # s_c je b/L und phi = 25, 30, 35, 40, 45°, dazu s_gamma je b/L.
        tabelle = {1.0: ((1.51, 1.61, 1.72, 1.85, 2.01), 0.60),
                   0.5: ((1.25, 1.31, 1.36, 1.43, 1.50), 0.80),
                   0.2: ((1.10, 1.12, 1.14, 1.17, 1.20), 0.92),
                   0.1: ((1.05, 1.06, 1.07, 1.09, 1.10), 0.96)}
        for verhaeltnis, (s_c, s_g) in tabelle.items():
            for phi, soll in zip((25.0, 30.0, 35.0, 40.0, 45.0), s_c):
                s = faktoren(phi_k=phi, b=1.0, L=1.0 / verhaeltnis)
                with self.subTest(b_L=verhaeltnis, phi=phi):
                    # Bei b/L = 1/2 und 25° ist s_c 1.257 -- die Tabelle: 1.25.
                    self.assertAlmostEqual(s["c"].s, soll, delta=0.0081)
                    self.assertAlmostEqual(s["g"].s, s_g, delta=0.0051)

    def test_tiefenfaktoren_wie_tabelle_9_2_14(self):
        # d_c je t/b, dann d_q je t/b und phi = 25, 30, 35, 40, 45°.
        tabelle = {0.4: (1.15, (1.12, 1.12, 1.10, 1.09, 1.07)),
                   0.6: (1.22, (1.17, 1.16, 1.14, 1.12, 1.09)),
                   0.8: (1.27, (1.21, 1.20, 1.17, 1.14, 1.12)),
                   1.0: (1.32, (1.24, 1.23, 1.20, 1.17, 1.14)),
                   2.0: (1.44, (1.35, 1.32, 1.28, 1.24, 1.19)),
                   4.0: (1.52, (1.41, 1.38, 1.34, 1.28, 1.23)),
                   8.0: (1.58, (1.45, 1.42, 1.37, 1.31, 1.25)),
                   15.0: (1.60, (1.47, 1.44, 1.38, 1.32, 1.26))}
        for tiefe, (d_c, d_q) in tabelle.items():
            for phi, soll in zip((25.0, 30.0, 35.0, 40.0, 45.0), d_q):
                s = faktoren(phi_k=phi, b=1.0, L=1.0, t=tiefe, t1=tiefe)
                with self.subTest(t_b=tiefe, phi=phi):
                    # Bei t/b = 4 ist d_c 1.532 -- die Tabelle: 1.52. Bei t/b =
                    # 0.4 ist d_q bei 30° 1.110 und bei 40° 1.082 -- dort 1.12, 1.09.
                    self.assertAlmostEqual(s["c"].d, d_c, delta=0.012)
                    self.assertAlmostEqual(s["q"].d, soll, delta=0.0101)
                    self.assertEqual(s["g"].d, 1.0)

    def test_lastneigung_ohne_kohaesion_wie_tabelle_9_2_16(self):
        # Je delta_R: i_q, dann i_gamma bei alpha = 0, 10, 20°.
        tabelle = {5.0: (0.80, 0.73, 0.74, 0.74), 10.0: (0.63, 0.52, 0.53, 0.54),
                   15.0: (0.49, 0.35, 0.37, 0.38), 20.0: (0.37, 0.23, 0.24, 0.26),
                   25.0: (0.27, 0.14, 0.15, 0.16), 30.0: (0.18, 0.08, 0.08, 0.09)}
        for delta, (i_q, *i_g) in tabelle.items():
            T = 1000.0 * math.tan(math.radians(delta))
            for alpha, soll in zip((0.0, 10.0, 20.0), i_g):
                befund = rechnen(phi_k=30.0, alpha=alpha, kombinationen=(("K", 1000.0, T),))[2]
                fall = befund.ergebnisse[0]
                with self.subTest(delta=delta, alpha=alpha):
                    self.assertAlmostEqual(math.degrees(fall.delta_R), delta, places=9)
                    self.assertAlmostEqual(fall.i["q"], i_q, delta=0.0051)
                    self.assertAlmostEqual(fall.i["g"], soll, delta=0.0051)

    def test_gelaendeneigung_wie_tabelle_9_2_17(self):
        tabelle = {5.0: (0.97, 0.80), 10.0: (0.93, 0.63), 15.0: (0.90, 0.49),
                   20.0: (0.86, 0.37), 25.0: (0.83, 0.27), 30.0: (0.80, 0.18)}
        for beta, (g_c, g_q) in tabelle.items():
            s = faktoren(phi_k=30.0, beta=beta)
            with self.subTest(beta=beta):
                self.assertAlmostEqual(s["c"].g, g_c, delta=0.0051)
                self.assertAlmostEqual(s["q"].g, g_q, delta=0.0051)
                self.assertEqual(s["g"].g, s["q"].g)

    def test_sohlneigung_wie_tabelle_9_2_18(self):
        # Je alpha: b_c, b_q bei phi = 25..45°, b_gamma bei phi = 25..45° --
        # b_gamma mit tan phi, wie die Tabelle es rechnet.
        tabelle = {5.0: (0.97, (0.92, 0.90, 0.88, 0.86, 0.84), (0.90, 0.87, 0.85, 0.82, 0.79)),
                   10.0: (0.93, (0.85, 0.82, 0.78, 0.75, 0.70), (0.80, 0.76, 0.72, 0.67, 0.63)),
                   15.0: (0.90, (0.78, 0.74, 0.69, 0.64, 0.59), (0.72, 0.67, 0.61, 0.55, 0.49)),
                   20.0: (0.86, (0.72, 0.67, 0.61, 0.56, 0.50), (0.65, 0.58, 0.52, 0.45, 0.39)),
                   25.0: (0.83, (0.66, 0.60, 0.54, 0.48, 0.42), (0.58, 0.51, 0.44, 0.37, 0.31))}
        for alpha, (b_c, b_q, b_g) in tabelle.items():
            for phi, q, g in zip((25.0, 30.0, 35.0, 40.0, 45.0), b_q, b_g):
                s = faktoren(phi_k=phi, alpha=alpha)
                with self.subTest(alpha=alpha, phi=phi):
                    self.assertAlmostEqual(s["c"].b, b_c, delta=0.0051)
                    self.assertAlmostEqual(s["q"].b, q, delta=0.0051)
                    self.assertAlmostEqual(s["g"].b, g, delta=0.0051)

    def test_die_tabelle_des_benutzers(self):
        """
        Seine Tabelle der Faktoren (2026-10-16): N_q = 21.10 gibt phi = 31.2°,
        s_gamma = 0.68 gibt b/L = 0.8, d_c = 1.22 und d_q = 1.16 geben t/b =
        0.62; eine Last so schräg, dass i_q und i_gamma null werden -- i_c
        bleibt dann bei -1/(N_q - 1).
        """
        befund = rechnen(phi_k=31.195, b=2.0, L=2.5, t=1.24, t1=1.24,
                         kombinationen=(("K", 100.0, 250.0),))[2]
        c, q, g = (zahlen(befund.spalten[s]) for s in "cqg")
        i = befund.ergebnisse[0].i
        erwartet = {
            "N": ((c.N, 33.19), (q.N, 21.10), (g.N, 21.90)),
            "s": ((c.s, 1.51), (q.s, 1.48), (g.s, 0.68)),
            "d": ((c.d, 1.22), (q.d, 1.16), (g.d, 1.00)),
            "i": ((i["c"], -0.05), (i["q"], 0.00), (i["g"], 0.00)),
            "g": ((c.g, 1.00), (q.g, 1.00), (g.g, 1.00)),
            "b'": ((c.b, 1.00), (q.b, 1.00), (g.b, 1.00)),
        }
        for zeile, paare in erwartet.items():
            for spalte, (wert, soll) in zip("cqg", paare):
                with self.subTest(zeile=zeile, spalte=spalte):
                    self.assertAlmostEqual(wert, soll, delta=0.01)


class TestGrundwasser(unittest.TestCase):
    """Bild 9.2.10: wo das Wasser steht, entscheidet über sigma_v0 und gamma_G."""

    #: γ_w ist die Raumlast des Wassers im Projekt (:func:`probe`).
    GAMMA, GAMMA_W, Q = 21.0, 10.0, 5.0

    def bruchspannung(self, t, t1, **felder):
        """sigma_f von Hand aus dem Befund: c = 0, alpha = beta = 0, ohne T -- i = 1."""
        aufbau, loesung, befund = rechnen(phi_k=30.0, b=2.0, L=3.0, t=t, t1=t1, q_Ed=self.Q,
                                          gamma=self.GAMMA, **felder)
        return befund, befund.ergebnisse[0].sigma_f / 1e3, loesung

    def anteile(self, befund, sigma0, gamma_G):
        q, g = zahlen(befund.spalten["q"]), zahlen(befund.spalten["g"])
        return (sigma0 * q.N * q.s * q.d * q.g * q.b
                + 0.5 * gamma_G * 2.0 * g.N * g.s * g.d * g.g * g.b)

    def test_lage_1_ueber_der_sohle(self):
        befund, sigma_f, _ = self.bruchspannung(t=1.5, t1=0.5)
        self.assertTrue(befund.grundwasser.startswith("Lage 1"))
        sigma0 = self.GAMMA * 0.5 + (self.GAMMA - self.GAMMA_W) * 1.0 + self.Q
        self.assertAlmostEqual(sigma_f, self.anteile(befund, sigma0, 11.0), places=6)

    def test_lage_2_auf_der_sohle(self):
        befund, sigma_f, _ = self.bruchspannung(t=1.0, t1=1.0)
        self.assertTrue(befund.grundwasser.startswith("Lage 2"))
        self.assertAlmostEqual(sigma_f, self.anteile(befund, 21.0 + self.Q, 11.0), places=6)

    def test_lage_3_tiefer_als_der_gleitkoerper(self):
        befund, sigma_f, _ = self.bruchspannung(t=1.0, t1=10.0)
        self.assertGreater(10.0 - 1.0, befund.H_gl)
        self.assertTrue(befund.grundwasser.startswith("Lage 3"))
        self.assertAlmostEqual(sigma_f, self.anteile(befund, 21.0 + self.Q, 21.0), places=6)

    def test_im_gleitkoerper_rechnet_wie_auf_der_sohle(self):
        befund, sigma_f, loesung = self.bruchspannung(t=1.0, t1=2.0)
        self.assertLess(2.0 - 1.0, befund.H_gl)
        self.assertEqual(befund.grundwasser, "Grundwasser im Gleitkörper, unter der Sohle")
        self.assertAlmostEqual(sigma_f, self.anteile(befund, 21.0 + self.Q, 11.0), places=6)
        self.assertTrue(any("Stabilitätsberechnung" in a for a in annahmen(loesung)))


class TestDasWasser(unittest.TestCase):
    """
    γ_w ist seit 2026-11-27 die Raumlast einer Flüssigkeit des Projekts, nicht
    mehr eine Zahl am Grundbruch.
    """

    def loesen(self, p):
        aufbau = p.aufbauen()
        self.assertEqual(dict(aufbau.unfertige), {})
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        f = aufbau.grundbrueche["g1"]
        return loesung, (lambda kurz: loesung.werte[f.id_von(kurz)].groesse.si / 1e3)

    def test_eine_eigene_fluessigkeit_mit_ihrer_dichte(self):
        """
        ρ = 1100 kg/m³: γ_w = 11 kN/m³ und γ' = 21 − 11 = 10 kN/m³. Die
        Herleitung sagt, aus welcher Flüssigkeit γ_w kommt.
        """
        p = Projekt(name="Probe")
        sole = p.eigene_fluessigkeit()
        sole.abweichungen["rho_fl"] = 1100.0
        grundbruch(p, "F", wasser=sole.kennung, gamma=21.0).kombination("K", N_Ed=500.0)
        loesung, wert = self.loesen(p)
        self.assertAlmostEqual(wert("gamma_w"), 11.0)
        self.assertAlmostEqual(wert("gamma_auftrieb"), 10.0)
        zeile = next(b for b in loesung.protokoll.alle_bloecke()
                     if getattr(b, "titel", "") == "Raumlast des Grundwassers, «FL1»")
        self.assertEqual(zeile.latex, r"\gamma_w = \gamma_{fl} = 11\,\mathrm{kN}/\mathrm{m}^{3}")

    def test_ein_ueberschriebenes_gamma_fl_gilt_auch_hier(self):
        """Wer γ_fl überschreibt, rechnet im Grundbruch damit -- auch die Prüfung des Bodens."""
        p = Projekt(name="Probe")
        eigen = p.eigene_fluessigkeit()
        eigen.ueberschreibungen["gamma_fl"] = 12.0
        grundbruch(p, "F", wasser=eigen.kennung, gamma=11.0).kombination("K", N_Ed=500.0)
        self.assertEqual(meldung(p), "Grundbruch 'F': der Boden «BO1» ist gesättigt mit "
                                     "γ_g = 11 kN/m³ nicht schwerer als das Wasser «FL1» mit "
                                     "γ_w = 12 kN/m³ – unter dem Grundwasser trüge er nichts.")
        eigen.ueberschreibungen["gamma_fl"] = 10.5
        _, wert = self.loesen(p)
        self.assertAlmostEqual(wert("gamma_auftrieb"), 0.5)

    def test_ohne_wasser_sagt_es_das_feld(self):
        """Drainiert ohne Flüssigkeit fehlt sie nur; ein Beton dort ist die falsche Art."""
        p = Projekt(name="Probe")
        g = grundbruch(p, "F")
        g.kombination("K", N_Ed=100.0)
        self.assertEqual(g.wasser, "")
        aufbau = p.aufbauen()
        self.assertEqual(aufbau.unfertige["g1"].meldung,
                         "Grundbruch 'F': Wasser: noch kein Material gewählt.")
        g.wasser = p.beton("C30/37").kennung
        aufbau = p.aufbauen()
        self.assertEqual(aufbau.unfertige["g1"].meldung,
                         "Grundbruch 'F': Wasser: «C30/37» ist keine Flüssigkeit.")

    def test_das_wasser_laesst_sich_nicht_loeschen(self):
        """Solange ein drainierter Grundbruch es wählt, braucht er es -- undrainiert nicht; den Boden immer."""
        p = probe()
        g = grundbruch(p, "F")
        self.assertEqual(g.materialien(), ["bo1", "fl1"])
        g.verhalten = "undrainiert"
        self.assertEqual(g.materialien(), ["bo1"])


class TestLastneigung(unittest.TestCase):
    def test_klammer_unter_null_gilt_null_und_steht_als_annahme(self):
        _, loesung, befund = rechnen(phi_k=30.0, kombinationen=(("Steil", 100.0, 300.0),))
        fall = befund.ergebnisse[0]
        self.assertEqual(fall.i["q"], 0.0)
        self.assertEqual(fall.i["g"], 0.0)
        self.assertAlmostEqual(fall.i["c"], -1.0 / (zahlen(befund.spalten["q"]).N - 1.0))
        self.assertTrue(any("kleiner als null" in a for a in annahmen(loesung)))

    def test_ein_negatives_sigma_f_gibt_keinen_widerstand(self):
        """
        Der Hang aus «Jeder Nachweis einmal», Fall «Steil»: σ_f ist negativ, N_Rd
        null -- und die Formel sagt warum, mit max[0; σ_f] (Benutzer, 2026-11-19).
        Bis dahin stand da −9 kPa · 1.6 m · 4 m = 0 kN.
        """
        _, loesung, befund = rechnen(phi_k=33.0, c_k=6.0, b=1.6, L=4.0, t=0.8, t1=2.0,
                                     alpha=5.0, beta=15.0, q_Ed=10.0,
                                     kombinationen=(("Steil", 150.0, 300.0),))
        fall = befund.ergebnisse[0]
        self.assertLess(fall.sigma_f, 0.0)
        self.assertEqual(fall.N_Rd, 0.0)
        zeile = next(b for b in loesung.protokoll.bloecke
                     if getattr(b, "titel", "") == "Grundbruchwiderstand")
        self.assertIn(r"\max\left[0;\ -10.7\,\mathrm{kPa}\right] \cdot 1.6", zeile.latex)
        self.assertTrue(zeile.latex.endswith(r"= 0\,\mathrm{kN}"))

    def test_kohaesion_macht_die_last_weniger_schraeg(self):
        ohne = rechnen(phi_k=30.0, kombinationen=(("K", 500.0, 100.0),))[2].ergebnisse[0]
        mit = rechnen(phi_k=30.0, c_k=10.0, kombinationen=(("K", 500.0, 100.0),))[2].ergebnisse[0]
        nenner = 500.0 + 1.0 * 1.0 * 10.0 / math.tan(math.radians(30.0))
        self.assertAlmostEqual(mit.i["q"], (1.0 - 0.5 * 100.0 / nenner) ** 5)
        self.assertGreater(mit.i["q"], ohne.i["q"])

    def test_widerstand_und_urteil(self):
        _, loesung, befund = rechnen(phi_k=35.0, b=2.0, L=2.0, t=1.0, t1=10.0,
                                     kombinationen=(("A", 800.0, 50.0), ("B", 20000.0, 0.0)))
        a, b = befund.ergebnisse
        self.assertAlmostEqual(a.N_Rd, a.sigma_f * 4.0)
        self.assertTrue(a.erfuellt)
        self.assertAlmostEqual(a.erfuellungsgrad, a.N_Rd / 800e3)
        self.assertFalse(b.erfuellt)
        urteile = {u.fall: u for u in loesung.urteile if u.art == "GB"}
        self.assertEqual(set(urteile), {"A", "B"})
        self.assertEqual(urteile["A"].widerstand.groesse.si, a.N_Rd)
        self.assertEqual(urteile["A"].einwirkung.groesse.si, 800e3)


class TestWiderstandsbeiwert(unittest.TestCase):
    """
    γ_R teilt Grundbruch- und Gleitwiderstand (SIA 267:2013, 8.5.2.1, (29) bis
    (32)), ein Feld mit der Vorgabe 1.2 (Benutzer, 2026-12-03).
    """

    def test_die_vorgabe_ist_1_2(self):
        self.assertEqual(GrundbruchEintrag.neu("g1", "F").gamma_R, 1.2)
        self.assertEqual(grundbruch(probe(), "F").gamma_R, 1.2)

    def test_beide_widerstaende_geteilt(self):
        """Mit 1.2 sind N_Rd und T_Rd je 1/1.2 von dem mit 1.0, drainiert wie undrainiert."""
        for felder in ({"phi_k": 32.0, "b": 2.0, "L": 2.5, "t": 1.0, "t1": 5.0},
                       {"verhalten": "undrainiert", "s_u": 50.0, "b": 2.0, "L": 3.0}):
            kombination = (("K", 600.0, 40.0),)
            eins = rechnen(kombinationen=kombination, **felder)[1]
            gross = rechnen(kombinationen=kombination, gamma_R=1.2, **felder)[1]
            for art in ("GB", "GL"):
                with self.subTest(felder=felder, art=art):
                    r_1, r_12 = (next(u for u in l.urteile if u.art == art).widerstand.groesse.si
                                 for l in (eins, gross))
                    self.assertGreater(r_1, 0.0)
                    self.assertAlmostEqual(r_12, r_1 / 1.2, delta=1e-6 * r_1)

    def test_die_herleitung_teilt_sichtbar(self):
        """γ_R steht in der Formel des Widerstands und als Kasten «Nachweis»."""
        aufbau, loesung, _ = rechnen(phi_k=30.0, gamma_R=1.2, kombinationen=(("K", 600.0, 40.0),))
        werte = aufbau.grundbrueche["g1"].definitionen
        self.assertIn("gamma_R", werte)
        self.assertAlmostEqual(loesung.werte[werte["gamma_R"].id].groesse.si, 1.2)
        self.assertFalse(any("γ_R = 1.0" in a for a in annahmen(loesung)))

    def test_mit_eins_sagt_es_die_herleitung(self):
        """γ_R = 1.0 lässt die Norm nur bei bewährten Verfahren zu -- das steht als Annahme."""
        _, loesung, _ = rechnen(phi_k=30.0)
        self.assertTrue(any(a.startswith("γ_R = 1.0") for a in annahmen(loesung)))

    def test_unter_eins_weist_das_feld_ab(self):
        """Das Feld nimmt nichts unter 1.0; wer es doch angibt, hält das Rechnen an."""
        self.assertEqual(katalog()["felder"]["grundbruch"]["gamma_R"]["ab"], 1.0)
        p = probe()
        grundbruch(p, "F", gamma_R=0.9).kombination("K", N_Ed=100.0)
        self.assertIn(feldgrund(gamma_R=0.9), meldung(p))


class TestUndrainiert(unittest.TestCase):
    """Kap. 9.2.17: undrainiert mit s_u, die Korrekturen als Summanden."""

    def test_der_schalter_waehlt_die_festigkeit(self):
        """
        Drainiert φ_k und c_k, undrainiert s_u,k und γ_cu – was nicht gilt,
        steht nicht in der Herleitung, auch γ_w nicht: es wirkt nur über γ'.
        Bis 2026-11-19 hiess φ = 0 undrainiert, und c galt dann als s_u
        (Benutzer: ein Schalter wie beim Pfahl).
        """
        drainiert = {"phi_k", "gamma_phi", "c_k", "gamma_c", "phi_eff", "c_eff",
                     "gamma_w", "gamma_auftrieb", "delta_faktor"}
        undrainiert = {"s_u", "gamma_cu", "s_u_d"}
        for verhalten, da, weg in (("drainiert", drainiert, undrainiert),
                                   ("undrainiert", undrainiert, drainiert)):
            aufbau, _, befund = rechnen(verhalten=verhalten, phi_k=30.0, s_u=40.0)
            namen = set(aufbau.grundbrueche["g1"].definitionen)
            with self.subTest(verhalten=verhalten):
                self.assertEqual(befund.undrainiert, verhalten == "undrainiert")
                self.assertLessEqual(da, namen)
                self.assertFalse(weg & namen)

    def test_undrainiert_haelt_das_wasser_nicht_an(self):
        """
        γ ≤ γ_w hiesse ein γ' unter null -- undrainiert gibt es keines, und die
        Wahl des Wassers ist ausgeblendet: es hält die Rechnung nicht an.
        """
        aufbau, _, befund = rechnen(verhalten="undrainiert", s_u=40.0, gamma=10.0)
        self.assertEqual(dict(aufbau.unfertige), {})
        self.assertTrue(befund.undrainiert)

    def test_undrainiert_braucht_kein_wasser(self):
        """Ohne Flüssigkeit im Projekt rechnet ein undrainierter Grundbruch trotzdem."""
        p = Projekt(name="Probe")
        g = grundbruch(p, "F", verhalten="undrainiert", s_u=40.0)
        g.kombination("K", N_Ed=100.0)
        self.assertEqual(g.wasser, "")
        self.assertEqual(g.materialien(), ["bo1"])
        aufbau = p.aufbauen()
        self.assertEqual(dict(aufbau.unfertige), {})
        self.assertIn("g1", aufbau.feld("grundbruch"))

    def test_flach_eingebunden(self):
        s_u, b, L, t, T = 40.0, 2.0, 4.0, 1.0, 100.0
        _, _, befund = rechnen(verhalten="undrainiert", s_u=s_u, b=b, L=L, t=t, beta=10.0,
                               alpha=5.0, q_Ed=3.0, kombinationen=(("K", 600.0, T),))
        self.assertTrue(befund.undrainiert)
        self.assertEqual(set(befund.spalten), {"c"})
        c = zahlen(befund.spalten["c"])
        self.assertEqual(c.N, 5.1)
        self.assertAlmostEqual(c.s, 0.2 * b / L)
        self.assertAlmostEqual(c.d, 0.4 * t / b)
        self.assertAlmostEqual(c.g, 10.0 / 147.0)
        self.assertAlmostEqual(c.b, 5.0 / 147.0)
        fall = befund.ergebnisse[0]
        i_c = 0.5 - 0.5 * math.sqrt(1.0 - T / (s_u * b * L))
        self.assertAlmostEqual(fall.i["c"], i_c)
        sigma_f = 5.1 * s_u * (1.0 + c.s + c.d - i_c - c.b - c.g) + 21.0 * t + 3.0
        self.assertAlmostEqual(fall.sigma_f / 1e3, sigma_f, places=6)
        self.assertAlmostEqual(fall.N_Rd / 1e3, sigma_f * b * L, places=6)

    def test_tief_eingebunden(self):
        c = zahlen(rechnen(verhalten="undrainiert", s_u=50.0, b=1.0, L=1.0, t=2.0)[2].spalten["c"])
        self.assertAlmostEqual(c.d, 0.007 * math.degrees(math.atan(2.0)))

    def test_zu_schraeg_gibt_keinen_widerstand(self):
        _, loesung, befund = rechnen(verhalten="undrainiert", s_u=20.0, b=1.0, L=1.0,
                                     kombinationen=(("K", 100.0, 25.0),))
        fall = befund.ergebnisse[0]
        self.assertIsNone(fall.i["c"])
        self.assertFalse(fall.erfuellt)
        self.assertEqual(fall.N_Rd, 0.0)
        self.assertIn("kein Grundbruchwiderstand", fall.begruendung)
        urteil = next(u for u in loesung.urteile if u.art == "GB")
        self.assertFalse(urteil.erfuellt)
        # Nicht fuehrbar: der Grund steht als Hinweis da, statt eines Widerstands null.
        self.assertEqual(urteil.hinweis, fall.begruendung)
        self.assertIsNone(urteil.widerstand)


class TestGleiten(unittest.TestCase):
    def test_reibung_nach_sia_267(self):
        """delta_k = k · phi_k, dann tan delta_d = tan delta_k / gamma_phi (8.4.1.1, 8.5.2.2)."""
        _, loesung, _ = rechnen(phi_k=30.0, gamma_phi=1.25, delta_faktor=2.0 / 3.0,
                                kombinationen=(("K", 1000.0, 150.0),))
        urteil = next(u for u in loesung.urteile if u.art == "GL")
        T_Rd = 1000e3 * math.tan(math.radians(20.0)) / 1.25
        self.assertAlmostEqual(urteil.widerstand.groesse.si, T_Rd, delta=1e-6)
        self.assertAlmostEqual(urteil.erfuellungsgrad.si, T_Rd / 150e3)
        self.assertTrue(urteil.erfuellt)

    def test_hoechstens_35_grad(self):
        """Auch ein steifer Boden reibt in der Sohle höchstens mit delta_k = 35° (8.4.1.1)."""
        _, loesung, _ = rechnen(phi_k=40.0, gamma_phi=1.2, kombinationen=(("K", 1000.0, 100.0),))
        urteil = next(u for u in loesung.urteile if u.art == "GL")
        self.assertAlmostEqual(urteil.widerstand.groesse.si,
                               1000e3 * math.tan(math.radians(35.0)) / 1.2, delta=1e-6)

    def test_ohne_T_ist_es_unendlich_erfuellt(self):
        _, loesung, _ = rechnen(phi_k=30.0)
        urteil = next(u for u in loesung.urteile if u.art == "GL")
        self.assertTrue(urteil.erfuellt)
        self.assertEqual(urteil.erfuellungsgrad.si, math.inf)

    def test_undrainiert_aus_der_scherfestigkeit(self):
        """
        Undrainiert trägt die Sohlfläche mit s_u,d = s_u,k / γ_cu: T_Rd = b · L ·
        s_u,d (8.5.2.2, (32)). γ_cu nach 5.3.2.2, Tabelle 1 -- γ_c, hier 1, gilt
        dafür nicht mehr.
        """
        _, loesung, _ = rechnen(verhalten="undrainiert", s_u=50.0, gamma_cu=1.5, b=2.0,
                                L=3.0, kombinationen=(("K", 300.0, 10.0),))
        urteil = next(u for u in loesung.urteile if u.art == "GL")
        self.assertAlmostEqual(urteil.widerstand.groesse.si, 2.0 * 3.0 * 50e3 / 1.5, delta=1e-6)
        self.assertTrue(urteil.erfuellt)


class TestGleitkoerper(unittest.TestCase):
    def test_umriss_trifft_L_und_H(self):
        for phi in (20.0, 30.0, 40.0):
            befund = rechnen(phi_k=phi, b=1.5, L=2.0)[2]
            zug = gleitkoerper(1.5, math.radians(phi), schritte=600)
            with self.subTest(phi=phi):
                self.assertEqual(zug[0], (-1.5, 0.0))
                self.assertAlmostEqual(zug[-1][0], befund.L_gl, places=9)
                self.assertEqual(zug[-1][1], 0.0)
                self.assertAlmostEqual(max(z for _, z in zug), befund.H_gl, places=5)


class TestEinheitenAmFeld(unittest.TestCase):
    """
    Die Einheit einer Eingabe steht an ihrem Feld: die Rechnung nimmt sie
    dort, der Katalog gibt sie der Maske. Bis 2026-10-18 stand sie dreimal da.
    """

    def test_der_katalog_nennt_einheit_und_grenzen(self):
        """Die Zahlen des Bodens stehen seit 2026-12-18 am Material, nicht mehr hier."""
        felder = katalog()["felder"]
        self.assertFalse({"gamma", "phi_k", "c_k", "s_u"} & set(felder["grundbruch"]))
        self.assertEqual(felder["grundbruch"]["t"], {
            "einheit": "m", "ab": 0.0, "heisst": "Tiefe t"})
        self.assertEqual(felder["grundbruch"]["gamma_phi"], {
            "ueber": 0.0, "heisst": "Partialfaktor γ_φ"})
        self.assertEqual(felder["grundbruchkombination"]["N_Ed"], {
            "einheit": "kN", "ueber": 0.0,
            "heisst": "Druckkraft N_Ed"})

    def test_das_feld_sagt_was_das_rechnen_sagte(self):
        """
        Das Zahlenfeld weist eine Zahl ausserhalb ab, mit dem Satz des Kerns
        (``eintrag_pruefen``) -- demselben, den das Bauteil beim Rechnen sagt.
        """
        p = probe()
        grundbruch(p, "F", t=-0.5).kombination("K", N_Ed=100.0)
        grund = feldgrund(t=-0.5)
        self.assertEqual(grund, "Tiefe t kann nicht negativ sein, angegeben ist -0.5 m")
        self.assertIn(grund, meldung(p))

    def test_eine_neigung_ist_ganz(self):
        """
        Die Maske nimmt dort keine Kommazahl an, statt sie still zu runden
        (2026-10-18), und keine kleinste über der grössten (2026-11-19) --
        an beiden Feldern, mit dem Satz des Kerns (2026-12-11).
        """
        felder = katalog()["felder"]
        for art in ("querkraftbewehrung", "querschnittsanalyse"):
            for feld in ("alpha_min", "alpha_max"):
                with self.subTest(art=art, feld=feld):
                    self.assertEqual(felder[art][feld], {
                        "einheit": "°", "klebt": True, "ab": 25, "bis": 45, "ganz": True,
                        "heisst": feld.replace("alpha_", "α_")})
        p = Projekt.beispiel()
        alt = p.querschnitte[0].als_dict()
        for feld, zahl, zahlen in (("alpha_min", 44, "44° und 42°"),
                                   ("alpha_max", 25, "30° und 25°")):
            with self.subTest(feld=feld):
                neu = copy.deepcopy(alt)
                neu["querkraftbewehrung"].update({"alpha_min": 30, "alpha_max": 42, feld: zahl})
                grund = dienst.bearbeite("eintrag_pruefen", {
                    "liste": "querschnitte", "alt": alt, "neu": neu}).daten["grund"]
                self.assertEqual(grund, "Bügel: α_min darf nicht grösser sein als α_max, "
                                        f"angegeben sind {zahlen}")

    def test_die_rechnung_nimmt_die_einheit_des_feldes(self):
        """Jede Zahl der Maske kommt in der Einheit ihres Feldes in die Rechnung."""
        aufbau, loesung, _ = rechnen(c_k=5.0, q_Ed=10.0, b=1.6, L=4.0, alpha=5.0)
        g = aufbau.grundbrueche["g1"]
        for feld, zahl in (("q_Ed", 10.0), ("b", 1.6), ("alpha", 5.0)):
            with self.subTest(feld=feld):
                wert = loesung.werte[g.id_von(feld)]
                einheit = katalog()["felder"]["grundbruch"][feld]["einheit"]
                self.assertEqual(wert.einheit.beschriftung, einheit)
                self.assertAlmostEqual(wert.groesse.in_einheit(wert.einheit), zahl)


class TestEintrag(unittest.TestCase):
    def test_vorgaben_des_benutzers(self):
        g = GrundbruchEintrag.neu("g1", "Fundament 1")
        self.assertEqual(
            (g.boden, g.gamma_phi, g.gamma_c, g.q_Ed, g.b, g.L, g.t1, g.t, g.alpha, g.beta),
            ("", 1.2, 1.5, 0.0, 1.0, 1.0, 0.0, 0.0, 0.0, 0.0))
        self.assertEqual([(k.name, k.N_Ed, k.T_Ed) for k in g.kombinationen],
                         [("Kombination 1", 1000.0, 200.0)])

    def test_hin_und_zurueck(self):
        p = probe()
        g = grundbruch(p, "Hang", phi_k=33.0, c_k=5.0, b=1.6, L=4.0, t=0.8, t1=2.0,
                         alpha=5.0, beta=15.0, q_Ed=10.0, delta_faktor=0.67,
                         beschreibung="am Bach")
        g.kombination("A", N_Ed=900.0, T_Ed=120.0)
        g.kombination("B", N_Ed=300.0).aktiv = False
        wieder = Projekt.aus_dict(p.als_dict())
        self.assertEqual(wieder.grundbrueche, p.grundbrueche)
        self.assertEqual(wieder.grundbrueche[0].kennung, "g1")
        self.assertEqual(grundbruch(p, "Zweiter").kennung, "g2")

    def test_ohne_eingeschaltete_kombination_kein_nachweis(self):
        p = probe()
        g = grundbruch(p, "F")
        g.kombination("A", N_Ed=500.0).aktiv = False
        aufbau = p.aufbauen()
        self.assertEqual(aufbau.feld("grundbruch"), {})
        self.assertEqual(aufbau.feld("gleiten"), {})
        self.assertIn((f"grundbruch.{g.kennung}",
                       "Grundbruch 'F': jede Kombination ist ausgeschaltet → kein Nachweis."),
                      aufbau.warnungen)
        # Die Zusammenfassung sagt es an seiner Stelle.
        def leersatz() -> list:
            antwort = dienst.bearbeite("rechnen", {"projekt": p.als_dict()})
            return saetze(antwort.daten["zusammenfassungen"]["g1"], "nachweise", "leer")

        self.assertEqual(leersatz(), ["Kein Nachweis: jede Kombination ist ausgeschaltet."])
        g.kombinationen.clear()
        self.assertEqual(leersatz(), ["Kein Nachweis: noch keine Kombination – unter "
                                      "«Einwirkungen» eine anlegen."])

    def test_namen_eindeutig(self):
        for namen in (("A", "A"), ("Feld A", "Feld-A")):
            g = GrundbruchEintrag.neu("g1", "F")
            g.kombinationen = []
            for name in namen:
                g.kombination(name, N_Ed=100.0)
            GrundbruchEintrag.aus_dict(g.als_dict())  # Öffnen geht -- gemeldet wird vor dem Rechnen.
            with self.subTest(namen=namen), self.assertRaises(ProjektFehler):
                inhalt_pruefen(g, "Grundbruch 'F'")

    def test_unmoegliche_zahlen(self):
        faelle = {
            "Breite b": {"b": 0.0},
            "kürzere Seite": {"b": 2.0, "L": 1.0},
            "der Boden «BO1» ist gesättigt mit γ_g = 10 kN/m³ nicht schwerer als das Wasser "
            "«Wasser»": {"gamma": 10.0},
            "Reibungswinkel φ'_k": {"phi_k": 90.0},
            "α": {"alpha": -1.0},
            "β": {"beta": 95.0},
            "der Boden «BO1» hat keinen Reibungswinkel φ'_k; ohne Reibung undrainiert rechnen":
                {"phi_k": 0.0},
            "der Boden «BO1» hat keine undrainierte Scherfestigkeit s_u,k":
                {"verhalten": "undrainiert", "s_u": 0.0},
            "Tiefe t": {"t": -0.5},
            "δ_k/φ'_k": {"delta_faktor": 0.0},
        }
        for wort, felder in faelle.items():
            p = probe()
            grundbruch(p, "F", **felder).kombination("K", N_Ed=100.0)
            with self.subTest(wort=wort):
                self.assertIn(wort, meldung(p))
        for N, T, satz in (
                (0.0, 0.0, "Druckkraft N_Ed muss grösser als null sein, angegeben ist 0 kN"),
                (100.0, -1.0, "T_Ed, in Richtung von Bild 9.2.15, kann nicht negativ sein")):
            p = probe()
            grundbruch(p, "F").kombination("K", N_Ed=N, T_Ed=T)
            with self.subTest(N=N, T=T):
                self.assertIn(f"Kombination 'K': {satz}", meldung(p))

    def test_ein_bereich_nennt_seine_einheit(self):
        """
        Der Bereich steht am Feld, mit der Einheit, in der das Feld zählt --
        eine Zahl des Bodens an ihm, dem Material.
        """
        for felder, text in (
                ({"phi_k": 95.0}, "Material 'BO1': Reibungswinkel φ'_k muss mindestens null und "
                                  "kleiner als 90° sein, angegeben ist 95°."),
                ({"c_k": -5.0}, "Material 'BO1': Kohäsion c'_k kann nicht negativ sein, angegeben "
                                "ist -5 kPa."),
                ({"t": -0.5}, "Grundbruch 'F': Tiefe t kann nicht negativ sein, angegeben ist "
                              "-0.5 m.")):
            p = probe()
            grundbruch(p, "F", **felder).kombination("K", N_Ed=100.0)
            with self.subTest(text=text):
                self.assertEqual(meldung(p), text)


class TestZusammenfassung(unittest.TestCase):
    def test_faktoren_als_tabelle_und_die_nachweise(self):
        aufbau, loesung, _ = rechnen(phi_k=30.0, b=2.0, L=2.0, t=1.0, t1=10.0,
                                     kombinationen=(("A", 800.0, 50.0), ("B", 900.0, 80.0)))
        kopf, tabelle = angaben(aufbau, "g1", loesung)
        self.assertEqual(kopf.titel, "Angaben zum Fundament")
        self.assertIn(r"\varphi_{eff}", kopf.latex)
        self.assertEqual(tabelle.titel, "Tragfähigkeitsfaktoren")
        self.assertEqual(tabelle.kopf, ["Kohäsion", "", "Seitliche Auflast", "",
                                        "Gewicht Gleitkörper", ""])
        # N, s, d, je Kombination i, g, b'.
        self.assertEqual(len(tabelle.zeilen), 7)
        self.assertEqual([z[0].latex for z in tabelle.zeilen][:3], ["N_{c}", "s_{c}", "d_{c}"])
        self.assertIn("A", tabelle.zeilen[3][0].latex)
        bauteil = next(b for b in zusammenfassen(aufbau, loesung).bauteile if b.kennung == "g1")
        # Ohne Moment steht das Kippen da, aber ohne Nachweis.
        self.assertEqual([(z.nachweis, z.fall) for z in bauteil.zeilen],
                         [("Grundbruch", "A"), ("Grundbruch", "B"),
                          ("Gleiten", "A"), ("Gleiten", "B"),
                          ("Kippen des Fundaments", "A"), ("Kippen des Fundaments", "B")])
        self.assertEqual(len(nachweistabelle(bauteil).zeilen), 6)

    def test_undrainiert_nur_die_kohaesion(self):
        aufbau, loesung, _ = rechnen(verhalten="undrainiert", s_u=40.0)
        kopf, tabelle = angaben(aufbau, "g1", loesung)
        self.assertIn("s_{u,d}", kopf.latex)
        self.assertNotIn(r"\varphi", kopf.latex)
        for zeile in tabelle.zeilen:
            self.assertEqual(zeile[2:], ["–", "–", "–", "–"])

    def test_ohne_kombination_kein_gleitkoerper(self):
        p = probe()
        grundbruch(p, "F")
        s = dienst.rechnen({"projekt": p.als_dict()})["zeichendaten"]["g1"]
        self.assertEqual((s["umriss"], s["faelle"], s["H_gl"], s["massgebend"]),
                         ([], [], None, None))
        # In der Legende nur, was ohne Rechnung gilt: die Länge.
        self.assertEqual(len(s["legende"]), 1)

    def test_der_dienst_liefert_die_situation(self):
        p = probe()
        g = grundbruch(p, "F", phi_k=32.0, b=2.0, L=2.5, t=1.0, t1=0.5)
        g.kombination("Leicht", N_Ed=500.0, T_Ed=20.0)
        g.kombination("Schwer", N_Ed=3000.0, T_Ed=400.0)
        antwort = dienst.rechnen({"projekt": p.als_dict()})
        s = antwort["zeichendaten"]["g1"]
        zeilen = ["".join(z.get("text") or z["mathe"] for z in zeile) for zeile in s["legende"]]
        self.assertTrue(zeilen[0].startswith("Lage 1"), "das Grundwasser, wie eingeordnet")
        self.assertTrue(zeilen[1].startswith("Gleitkörper nach Prandtl"), "drainiert")
        self.assertAlmostEqual(s["umriss"][-1][0], s["L_gl"])
        self.assertEqual([f["name"] for f in s["faelle"]], ["Leicht", "Schwer"])
        # Die Neigung der Last steht in der Zeile ihrer Kombination: atan(400/3000) = 7.59°.
        self.assertIn({"mathe": r"\delta_R = 7.6{}^{\circ}"}, s["faelle"][1]["legende"])
        grade = {f["name"]: min(f["grad_grundbruch"], f["grad_gleiten"]) for f in s["faelle"]}
        self.assertEqual(s["massgebend"], min(grade, key=grade.get))
        zuordnung = antwort["zuordnung"]["grundbrueche"]["g1"]
        self.assertEqual(zuordnung["namensraum"], "grundbruch.g1")
        self.assertIn("phi_eff", zuordnung["werte"])
        faktoren = block(antwort["zusammenfassungen"]["g1"], "uebersicht")
        self.assertEqual(faktoren["titel"], "Tragfähigkeitsfaktoren")


# Beispiel 17.14 des Buches: Gabionen auf einem Streifen, φ = 36°, γ = 22 kN/m³,
# die Auflast γ·t = 22 · 0.5 = 11 kN/m² -- hier als q, mit t = 0, denn das
# Beispiel rechnet ohne Tiefenfaktoren --, das Grundwasser tief, N = 47.1 kN/m
# und T = 13.5 kN/m.
BEISPIEL_17_14 = dict(phi_k=36.0, c_k=0.0, gamma=22.0, t=0.0, t1=20.0, q_Ed=11.0,
                      form="streifen")
LAST_17_14 = (("K", 47.1, 13.5),)


class TestStreifen(unittest.TestCase):
    """Der Streifen: je Meter, L geht gegen unendlich (Kap. 9.2.11, Tabelle 9.2.13)."""

    def test_die_formfaktoren_sind_eins(self):
        for kurz, spalte in faktoren(phi_k=30.0, c_k=5.0, form="streifen").items():
            with self.subTest(spalte=kurz):
                self.assertEqual(spalte.s, 1.0)

    def test_ein_sehr_langes_rechteck_geht_gegen_den_streifen(self):
        # Je Meter dieselbe Last: am Rechteck von 1000 m das Tausendfache.
        felder = dict(phi_k=30.0, c_k=5.0, b=2.0, t=1.0)
        streifen = rechnen((("K", 300.0, 30.0),), form="streifen", **felder)[2].ergebnisse[0]
        rechteck = rechnen((("K", 300.0e3, 30.0e3),), L=1000.0, **felder)[2].ergebnisse[0]
        self.assertAlmostEqual(rechteck.sigma_f / streifen.sigma_f, 1.0, delta=0.002)
        self.assertAlmostEqual(rechteck.N_Rd / 1000.0 / streifen.N_Rd, 1.0, delta=0.002)

    def test_beispiel_17_14(self):
        # Das Buch: σ_f = 310.0 kN/m², mit i_q ≈ 0.46 und i_γ ≈ 0.33 aus der Tabelle 9.2.16
        # abgelesen; gerechnet sind es 308.96.
        r = rechnen(LAST_17_14, b=0.68, **BEISPIEL_17_14)[2].ergebnisse[0]
        self.assertAlmostEqual(r.sigma_f / 1e3, 310.0, delta=1.5)

    def test_beispiel_17_14_oertlich(self):
        # Örtliches Abscheren: 2/3 · 36° = 24°, N_q = 9.6, N_γ = 6.9 -- σ_f = 65.6 kN/m².
        _, _, befund = rechnen(LAST_17_14, b=0.68, abscheren="oertlich", **BEISPIEL_17_14)
        self.assertAlmostEqual(math.degrees(befund.phi_gl), 36.0)
        self.assertAlmostEqual(befund.spalten["q"].N.groesse.si, 9.6, delta=0.05)
        self.assertAlmostEqual(befund.spalten["g"].N.groesse.si, 6.9, delta=0.05)
        self.assertAlmostEqual(befund.ergebnisse[0].sigma_f / 1e3, 65.6, delta=0.05)

    def test_beispiel_17_14_mit_dem_moment(self):
        # Wie im Buch: b = 1.0 m, die Resultierende 0.16 m neben der Mitte -- b' = 0.68 m,
        # und dasselbe σ_f wie mit b = 0.68 m: t = 0, und das Grundwasser liegt tief.
        aufbau, loesung, befund = rechnen((("K", 47.1, 13.5, 0.16 * 47.1),), b=1.0,
                                          **BEISPIEL_17_14)
        r = befund.ergebnisse[0]
        mittig = rechnen(LAST_17_14, b=0.68, **BEISPIEL_17_14)[2].ergebnisse[0]
        self.assertAlmostEqual(r.sohle.masse["b"].groesse.si, 0.68)
        self.assertAlmostEqual(r.sigma_f, mittig.sigma_f, places=6)
        self.assertAlmostEqual(r.N_Rd, mittig.N_Rd, places=6)
        # Je Meter: N_Rd = σ_f · b' in kN/m.
        [grundbruch_k] = urteile(aufbau, loesung, "grundbruch")
        self.assertEqual(grundbruch_k.widerstand.groesse.anzeige.name, "kN/m")
        # Kippen: e = 0.16 m ≤ b/3 = 0.333 m.
        [kippen] = urteile(aufbau, loesung, "kippen")
        self.assertTrue(kippen.erfuellt)
        self.assertAlmostEqual(kippen.erfuellungsgrad.si, (1.0 / 3.0) / 0.16, places=3)

    def test_ohne_laenge(self):
        # Am Streifen zählt L nicht, auch wenn es kürzer als b dasteht.
        aufbau, loesung, befund = rechnen(LAST_17_14, b=0.68, L=0.1, **BEISPIEL_17_14)
        self.assertTrue(urteile(aufbau, loesung, "grundbruch")[0].erfuellt)


class TestTabelleDesBenutzers(unittest.TestCase):
    """
    Die Tabelle «Statischer_Grundbruch.xlsx» des Benutzers: φ'_k = 36° mit
    γ_φ = 1.2, c = 0, γ = 20 kN/m³, b = 0.8 m, L = 1 m, t = 0.5 m, das
    Grundwasser tief (Lage 3), N = 40 kN und T = 54 kN -- auf die Stelle
    genau, wie sie rechnet.
    """

    def test_wie_die_tabelle(self):
        _, _, befund = rechnen((("K", 40.0, 54.0),), phi_k=36.0, gamma_phi=1.2, c_k=0.0,
                               gamma=20.0, gamma_g=20.0, b=0.8, L=1.0, t=0.5, t1=20.0)
        r = befund.ergebnisse[0]
        for wert, soll in ((befund.spalten["q"].N.groesse.si, 21.0957736919712),
                           (befund.spalten["g"].N.groesse.si, 21.900651330582573),
                           (r.sigma_f / 1e3, 1.3144294804389403),
                           (r.N_Rd / 1e3, 1.0515435843511522)):
            with self.subTest(soll=soll):
                self.assertAlmostEqual(wert / soll, 1.0, places=9)


class TestOertlichesAbscheren(unittest.TestCase):
    def test_zwei_drittel_der_kennwerte(self):
        _, loesung, _ = rechnen(phi_k=36.0, c_k=12.0, abscheren="oertlich")
        wert = lambda name: loesung.werte[f"grundbruch.g1.{name}"].groesse.si  # noqa: E731
        self.assertAlmostEqual(math.degrees(wert("phi_stern")), 24.0)
        self.assertAlmostEqual(wert("c_stern") / 1e3, 8.0)
        self.assertAlmostEqual(math.degrees(wert("phi_eff")), 24.0)

    def test_undrainiert_gilt_es_nicht(self):
        allgemein = rechnen(verhalten="undrainiert", s_u=40.0)[2].ergebnisse[0]
        oertlich = rechnen(verhalten="undrainiert", s_u=40.0, abscheren="oertlich")[2]
        self.assertEqual(oertlich.ergebnisse[0].sigma_f, allgemein.sigma_f)

    def test_allgemein_sagt_was_das_buch_raet(self):
        hinweise = [b.text for b in rechnen()[1].protokoll.bloecke
                    if isinstance(b, HinweisBlock)]
        self.assertTrue(any("örtliches Abscheren anzunehmen" in h for h in hinweise))


class TestAusmitte(unittest.TestCase):
    """Die wirksame Fläche b' · L' (SIA 267:2013, Figur 4; Kap. 9.2.11)."""

    def test_auf_der_wirksamen_flaeche(self):
        # e_b = 100/1000 = 0.1 m, e_L = 300/1000 = 0.3 m: b' = 1.8 m, L' = 2.4 m.
        _, _, befund = rechnen((("K", 1000.0, 0.0, 100.0, 300.0),), phi_k=30.0, b=2.0, L=3.0)
        r = befund.ergebnisse[0]
        self.assertAlmostEqual(r.sohle.masse["b"].groesse.si, 1.8)
        self.assertAlmostEqual(r.sohle.masse["L"].groesse.si, 2.4)
        self.assertAlmostEqual(r.N_Rd, r.sigma_f * 1.8 * 2.4)
        # Die Formfaktoren aus b'/L' = 0.75.
        self.assertAlmostEqual(r.s["q"], 1.0 + 0.75 * math.tan(math.radians(30.0)))
        self.assertAlmostEqual(r.s["g"], 1.0 - 0.4 * 0.75)

    def test_nur_der_betrag_zaehlt(self):
        plus = rechnen((("K", 1000.0, 0.0, 100.0, 300.0),), phi_k=30.0, b=2.0, L=3.0)[2]
        minus = rechnen((("K", 1000.0, 0.0, -100.0, -300.0),), phi_k=30.0, b=2.0, L=3.0)[2]
        self.assertAlmostEqual(plus.ergebnisse[0].N_Rd, minus.ergebnisse[0].N_Rd)

    def test_die_kuerzere_seite_ist_die_breite(self):
        # L' = 2.2 − 2 · 0.5 = 1.2 m ist kürzer als b' = 2 m: b' = 1.2 m, L' = 2 m.
        _, loesung, befund = rechnen((("K", 1000.0, 0.0, 0.0, 500.0),), phi_k=30.0, b=2.0,
                                     L=2.2)
        sohle = befund.ergebnisse[0].sohle
        self.assertTrue(sohle.getauscht)
        self.assertAlmostEqual(sohle.masse["b"].groesse.si, 1.2)
        self.assertAlmostEqual(sohle.masse["L"].groesse.si, 2.0)
        self.assertTrue(any("die kürzere Seite gilt als Breite" in b.text
                            for b in loesung.protokoll.bloecke if hasattr(b, "text")))

    def test_ausserhalb_der_sohle_kein_widerstand(self):
        # e_b = 1.2 m liegt ausserhalb der halben Breite: rot, ohne Widerstand.
        aufbau, loesung, _ = rechnen((("K", 1000.0, 0.0, 1200.0),), phi_k=30.0, b=2.0, L=3.0)
        [grundbruch_k] = urteile(aufbau, loesung, "grundbruch")
        self.assertIs(grundbruch_k.stand, Stand.VERFEHLT)
        self.assertIn("ausserhalb der Sohle", grundbruch_k.begruendung)
        [kippen] = urteile(aufbau, loesung, "kippen")
        self.assertFalse(kippen.erfuellt)

    def test_gleiten_undrainiert_auf_der_wirksamen_flaeche(self):
        # T_Rd = b' · L' · s_u / γ_R = 1.8 · 2.4 · 40 = 172.8 kN.
        aufbau, loesung, _ = rechnen((("K", 1000.0, 100.0, 100.0, 300.0),),
                                     verhalten="undrainiert", s_u=40.0, b=2.0, L=3.0)
        [gleiten] = urteile(aufbau, loesung, "gleiten")
        self.assertAlmostEqual(gleiten.widerstand.groesse.si / 1e3, 172.8)

    def test_die_annahme_zum_tiefenfaktor(self):
        _, loesung, _ = rechnen((("K", 1000.0, 0.0, 100.0),), phi_k=30.0, b=2.0, L=3.0)
        self.assertTrue(any("im Tiefenfaktor" in a for a in annahmen(loesung)))
        self.assertFalse(any("im Tiefenfaktor" in a for a in annahmen(rechnen()[1])))


class TestKippen(unittest.TestCase):
    """e höchstens die Grenzausmitte (SIA 267:2013, 8.5.3.6, (38) und (39))."""

    def test_streifen_bis_zu_einem_drittel(self):
        for M, erfuellt in ((30.0, True), (40.0, False)):
            aufbau, loesung, _ = rechnen((("K", 100.0, 0.0, M),), b=1.0, form="streifen")
            [kippen] = urteile(aufbau, loesung, "kippen")
            with self.subTest(M=M):
                self.assertEqual(kippen.erfuellt, erfuellt)
                self.assertAlmostEqual(kippen.erfuellungsgrad.si, (1.0 / 3.0) / (M / 100.0),
                                       places=3)

    def test_rechteck_nach_39(self):
        # (0.3/2)² + (0.6/3)² = 0.0625 ≤ 1/9: erfüllt; (0.6/2)² + (0.6/3)² = 0.13 > 1/9: nicht.
        for M_b, erfuellt in ((300.0, True), (600.0, False)):
            aufbau, loesung, _ = rechnen((("K", 1000.0, 0.0, M_b, 600.0),), b=2.0, L=3.0)
            [kippen] = urteile(aufbau, loesung, "kippen")
            with self.subTest(M_b=M_b):
                self.assertEqual(kippen.erfuellt, erfuellt)

    def test_ohne_moment_kein_nachweis(self):
        aufbau, loesung, _ = rechnen()
        [kippen] = urteile(aufbau, loesung, "kippen")
        self.assertIs(kippen.stand, Stand.OHNE)
        self.assertIn("kein Nachweis", kippen.begruendung)

    def test_die_kombination_nach_typ_1(self):
        _, loesung, _ = rechnen((("K", 1000.0, 0.0, 100.0),), b=2.0, L=3.0)
        self.assertTrue(any("SIA 260:2013, Tabelle 1" in a for a in annahmen(loesung)))


if __name__ == "__main__":
    unittest.main()
