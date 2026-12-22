"""
Die Wand aus Mauerwerk, Schritt 14e: im Gebrauch. Der Beiwert k_r der
Rissbreite gegen die Kurven der Figur 12 der SIA 266:2015, die Rissbreite
nach Gl. (21), Stockwerksverschiebung und Randdehnung nach Gl. (22) und
(23) gegen die Handrechnung -- die Randdehnung an Fuss und Kopf --, die
Richtwerte der Tabelle 8, welche
Kombinationen in welche Nachweise gehen und was die Oberfläche davon zeigt.
"""

import math
import unittest

from opencivil.mauerwerk import gebrauch, knicken, uebersicht
from opencivil.mauerwerk.modell import Anforderung, Kombinationsart
from opencivil.mauerwerk.werk import OHNE_GEBRAUCH
from opencivil.projekt import Projekt
from opencivil.projekt.aufbau.faelle import faelle_von
from opencivil.projekt.mauerwerk import MauerwerkEintrag, rechteck
from opencivil.web.mauerwerkdaten import katalog
from tests.test_mauerwerk import befund, zeichnung
from tests.test_mauerwerk_nachweise import urteile

#: Die Kellerwand: Kalksandstein, E_xk = 7000 N/mm², G_k = 2800 N/mm², φ = 1.5 -- in N/m².
E_XK, G_K, PHI = 7000e6, 2800e6, 1.5

#: Ihre Lasten im Gebrauch: N_L = 30 kN/m · 2 m + 0.3 · 10 kN/m · 2 m an der Krone, dazu das
#: Eigengewicht 1800 kg/m³ · 10 m/s² · 0.15 m · 2 m · 2.6 m -- in N.
N_L = 30e3 * 2 + 0.3 * 10e3 * 2
N_FUSS = N_L + 1800 * 10 * 0.15 * 2 * 2.6
N_MITTE = (N_L + N_FUSS) / 2


def kellerwand(p, H=15.0, e=45.0, **felder):
    """
    Eine Kellerwand aus Kalksandstein, 2 × 2.6 m und 150 mm dick, Fuss
    gelenkig mit e_u = 0, mit den Fällen einer frischen Wand: 30 kN/m
    Auflast und 10 kN/m Nutzlast mit der Ausmitte ``e`` in mm, im Lastfall
    «Erddruck» ``H`` in kN an der Krone -- in «GZG quasi-ständig» mit
    1.0 · Eigengewicht + 1.0 · Auflast + 0.3 · Nutzlast + 1.0 · Erddruck.
    """
    p.mauerwerk("MK")
    w = p.wand("Kellerwand", **{"t": 150, "anforderung": "hoch", **felder})
    w.wand(rechteck(0, 0, 2, 2.6))
    gzg = w.frische_faelle()
    _, auflast, nutzlast = w.lastfaelle
    w.linienlast(auflast, (0, 2.6), (2, 2.6), wert=30, e=e)
    w.linienlast(nutzlast, (0, 2.6), (2, 2.6), wert=10, e=e)
    erddruck = w.lastfall("Erddruck")
    w.punktlast(erddruck, (2, 2.6), wert=0, H=H)
    gzg.faktoren[erddruck.kennung] = 1.0
    return w


def mit_tuere(p, H=15.0):
    """
    Die Kellerwand, 4 m breit, mit einer Türe von 1 bis 3 m, 2.1 m hoch: zwei
    Pfeiler, je 1 m breit, tragen mit dem starren Teil darüber als Rahmen.
    Nur 15 kN/m Auflast und ``H`` in kN an der Krone, in «GZG quasi-ständig».
    """
    p.mauerwerk("MK")
    w = p.wand("Kellerwand", t=150, anforderung="hoch")
    w.wand(rechteck(0, 0, 4, 2.6))
    w.oeffnung(rechteck(1, 0, 3, 2.1))
    gzg = w.frische_faelle()
    w.linienlast(w.lastfaelle[1], (0, 2.6), (4, 2.6), wert=15, e=0)
    erddruck = w.lastfall("Erddruck")
    w.punktlast(erddruck, (4, 2.6), wert=0, H=H)
    gzg.faktoren[erddruck.kennung] = 1.0
    return w


def randdehnung(N, M, l):
    """
    ε_x,max nach Gl. (23) in der Kellerwand, 150 mm dick: (1 + φ) · (6 · |M| /
    (E_xk · l² · t_w) − N / (E_xk · l · t_w)) -- in N, N·m und m.
    """
    return (1 + PHI) * (6 * abs(M) / (E_XK * l * l * 0.15) - N / (E_XK * l * 0.15))


def k_r_bei(x, e_u, e_o, ht=15.0):
    """
    k_r der verformten Wand mit h_w/h_E = ``x`` -- aus h_E = π · √(E · l_w ·
    t_w³/(12 · N)) wird n_E = N/(E · l_w · t_w) = π² · x²/(12 · (h_w/t_w)²).
    """
    z = knicken.gebrauch(ht, e_u, e_o, math.pi ** 2 * x * x / (12.0 * ht * ht))
    return math.inf if z is None else gebrauch.k_r(z.e_max)


def wo_k_r_10(e_u, e_o):
    """Bei welchem h_w/h_E k_r die 10 erreicht, oben am Rand der Figur 12 -- durch Halbieren."""
    unten, oben = 0.0, 1.0
    for _ in range(30):
        mitte = (unten + oben) / 2.0
        if k_r_bei(mitte, e_u, e_o) >= 10.0:
            oben = mitte
        else:
            unten = mitte
    return (unten + oben) / 2.0


class TestBeiwert(unittest.TestCase):
    """k_r aus Figur 3 und dem Rand der Druckzone, gegen die oberen Bilder der Figur 12."""

    def test_ohne_verformung_die_enden_der_kurven(self):
        """Bei h_w/h_E → 0, abgelesen: 7.0, 3.1, 1.25, 0.3 und 0 für e/t = 0.35 … 1/6."""
        for u, abgelesen in ((0.35, 7.0), (0.30, 3.1), (0.25, 1.25), (0.20, 0.3), (1 / 6, 0.0)):
            with self.subTest(u=u):
                self.assertAlmostEqual(gebrauch.k_r(u), abgelesen, delta=0.15)

    def test_im_kern_kein_riss(self):
        self.assertEqual(gebrauch.k_r(0.1), 0.0)
        self.assertEqual(gebrauch.k_r(-0.3), gebrauch.k_r(0.3))

    def test_beide_enden_gleich_ausmittig(self):
        """Das Bild oben links: wo die Kurven k_r = 10 erreichen, abgelesen auf ±0.02."""
        for u, abgelesen in ((0.35, 0.11), (0.30, 0.22), (0.25, 0.30), (0.20, 0.38),
                             (0.15, 0.48), (0.10, 0.60), (0.05, 0.75)):
            with self.subTest(u=u):
                self.assertAlmostEqual(wo_k_r_10(u, u), abgelesen, delta=0.02)

    def test_nur_oben_ausmittig(self):
        """Das Bild oben rechts, der Fuss mittig: ebenso."""
        for u, abgelesen in ((0.35, 0.36), (0.30, 0.43), (0.25, 0.50), (0.20, 0.57),
                             (0.15, 0.65), (0.10, 0.73)):
            with self.subTest(u=u):
                self.assertAlmostEqual(wo_k_r_10(0.0, u), abgelesen, delta=0.02)

    def test_gedrungen_fast_die_ausmitte_der_last(self):
        z = knicken.gebrauch(15.0, 0.3, 0.3, 1e-8)
        self.assertAlmostEqual(z.e_max, 0.3, places=4)


class TestRissbreite(unittest.TestCase):
    """SIA 266:2015, Gl. (21), mit (1 + φ) für die Dauer (4.2.2.1)."""

    def test_die_handrechnung(self):
        """
        h_w/h_E = 0.11: die Wand weicht kaum aus, e_z = 45 mm an der Krone,
        k_r = k_r(0.3) = 3.09; r = 2.5 · 3.09 · 73.0 kN · 200 mm/(7000 N/mm² ·
        2000 mm · 150 mm) = 0.054 mm gegen 0.05 mm, hohe Anforderung.
        """
        p = Projekt("Gebrauch")
        w = kellerwand(p)
        r = (1 + PHI) * gebrauch.k_r(0.3) * N_MITTE * 0.2 / (E_XK * 2 * 0.15)
        u = urteile(p, w)["Rissbreite – P1 – GZG quasi-ständig"]
        self.assertAlmostEqual(u.erfuellungsgrad.si, 0.05e-3 / r, places=3)
        self.assertEqual(u.stand, "verfehlt")

    def test_die_normale_anforderung(self):
        p = Projekt("Gebrauch")
        w = kellerwand(p, anforderung="normal")
        r = (1 + PHI) * gebrauch.k_r(0.3) * N_MITTE * 0.2 / (E_XK * 2 * 0.15)
        u = urteile(p, w)["Rissbreite – P1 – GZG quasi-ständig"]
        self.assertAlmostEqual(u.erfuellungsgrad.si, 0.20e-3 / r, places=3)

    def test_die_schichthoehe(self):
        """Die Rissbreite wächst mit h_0: halb so hohe Lagen, halb so breite Risse."""
        p = Projekt("Gebrauch")
        w = kellerwand(p, h_0=100)
        r = (1 + PHI) * gebrauch.k_r(0.3) * N_MITTE * 0.1 / (E_XK * 2 * 0.15)
        u = urteile(p, w)["Rissbreite – P1 – GZG quasi-ständig"]
        self.assertAlmostEqual(u.erfuellungsgrad.si, 0.05e-3 / r, places=3)

    def test_im_kern_kein_riss(self):
        p = Projekt("Gebrauch")
        w = kellerwand(p, e=20.0)
        u = urteile(p, w)["Rissbreite – P1 – GZG quasi-ständig"]
        self.assertTrue(math.isinf(u.erfuellungsgrad.si))
        self.assertTrue(u.erfuellt)

    def test_mit_der_querlast_der_kombination(self):
        """
        Mit 20 mm Ausmitte bleibt die Fuge zu (oben); 1 kN/m² quer zur Wand,
        zur Seite der Ausmitte, gibt in halber Höhe 23 mm dazu: ein Riss. In
        die andere Richtung hebt sie die Ausmitte auf.
        """
        for wert, riss in ((1.0, True), (-1.0, False)):
            with self.subTest(wert=wert):
                p = Projekt("Gebrauch")
                w = kellerwand(p, e=20.0)
                quer = w.lastfall("Erddruck quer")
                w.querlast(quer, wert=wert)
                w.kombinationen[-1].faktoren[quer.kennung] = 1.0
                u = urteile(p, w)["Rissbreite – P1 – GZG quasi-ständig"]
                self.assertEqual(math.isfinite(u.erfuellungsgrad.si), riss)
                self.assertTrue(u.erfuellt)

    def test_ueber_figur_3_nicht_fuehrbar(self):
        """60 mm sind 0.4 · t_w, über 0.375 · t_w."""
        p = Projekt("Gebrauch")
        w = kellerwand(p, e=60.0)
        self.assertEqual(urteile(p, w)["Rissbreite – P1 – GZG quasi-ständig"].stand, "offen")


class TestVerformungen(unittest.TestCase):
    """
    SIA 266:2015, Gl. (22) und (23): ohne Öffnung ist der Pfeiler ein
    Kragarm, M_z1 = 0 -- mit einer Türe tragen zwei Pfeiler als Rahmen.
    """

    def test_die_stockwerksverschiebung(self):
        """
        v = 2.5 · [4 · 15 kN · (2.6 m)³/(E_xk · (2 m)³ · 0.15 m) + 6 · 15 kN ·
        2.6 m/(5 · G_k · 2 m · 0.15 m)] = 0.45 mm gegen 0.0003 · 2.6 m = 0.78 mm.
        """
        p = Projekt("Gebrauch")
        w = kellerwand(p)
        V, h, l, t = 15e3, 2.6, 2.0, 0.15
        v = (1 + PHI) * (4 * V * h ** 3 / (E_XK * l ** 3 * t) + 6 * V * h / (5 * G_K * l * t))
        u = urteile(p, w)["Stockwerksverschiebung – P1 – GZG quasi-ständig"]
        self.assertAlmostEqual(u.erfuellungsgrad.si, 0.0003 * 2.6 / v, places=3)

    def test_die_randdehnung(self):
        """
        ε = 2.5 · [6 · 39 kNm/(E_xk · (2 m)² · 0.15 m) − 80.0 kN/(E_xk · 2 m ·
        0.15 m)]. Am Kopf greift H an, ohne Moment: der Rand bleibt dort
        gedrückt, und der Fuss urteilt.
        """
        p = Projekt("Gebrauch")
        w = kellerwand(p)
        u = urteile(p, w)["Randdehnung – P1 – GZG quasi-ständig"]
        self.assertAlmostEqual(u.erfuellungsgrad.si, 0.1e-3 / randdehnung(N_FUSS, 15e3 * 2.6, 2),
                               places=3)
        self.assertTrue(u.begruendung.startswith("Am Fuss: ε_zul = 0.1 ‰ ≥ "), u.begruendung)

    def test_die_randdehnung_am_kopf(self):
        """
        Der Rahmen gibt jedem Pfeiler V = 7.5 kN, am Fuss M_z = 8.29 kNm, am
        Kopf M_z1 = −7.46 kNm; dort fehlt der Normalkraft das Gewicht des
        Pfeilers, 18 kN/m³ · 1 m · 0.15 m · 2.1 m = 5.67 kN. P1, auf der Seite,
        die der Rahmen entlastet: am Fuss ε = 2.5 · (6 · 8.29 kNm − 30.90 kN ·
        1 m)/(E_xk · (1 m)² · 0.15 m) = 0.045 ‰, am Kopf 2.5 · (6 · 7.46 −
        25.23)/(…) = 0.047 ‰ -- der Kopf urteilt, mit dem Grad 0.1/0.047 = 2.15.
        """
        p = Projekt("Gebrauch")
        w = mit_tuere(p)
        a = befund(p, w).kombinationen["GZG quasi-ständig"]
        u = urteile(p, w)
        self.assertAlmostEqual(a.M_z["P1"], 8.29e3, delta=5)
        self.assertAlmostEqual(a.M_zo["P1"], -7.46e3, delta=5)
        for pf in ("P1", "P2"):
            with self.subTest(pfeiler=pf):
                self.assertAlmostEqual(a.N[pf] - a.N_o[pf], 5.67e3, delta=0.1)
                fuss = randdehnung(a.N[pf], a.M_z[pf], 1)
                kopf = randdehnung(a.N_o[pf], a.M_zo[pf], 1)
                self.assertGreater(kopf, fuss)
                urteil = u[f"Randdehnung – {pf} – GZG quasi-ständig"]
                self.assertAlmostEqual(urteil.erfuellungsgrad.si, 0.1e-3 / kopf, places=3)
                self.assertTrue(urteil.begruendung.startswith("Am Kopf: ε_zul = 0.1 ‰ ≥ "),
                                urteil.begruendung)
        self.assertAlmostEqual(u["Randdehnung – P1 – GZG quasi-ständig"].erfuellungsgrad.si,
                               2.15, delta=0.005)

    def test_gedrueckt_keine_zugdehnung(self):
        """Wenig Schub, viel Auflast: der Rand bleibt gedrückt, an beiden Enden."""
        p = Projekt("Gebrauch")
        w = kellerwand(p, H=2.0)
        u = urteile(p, w)["Randdehnung – P1 – GZG quasi-ständig"]
        self.assertTrue(math.isinf(u.erfuellungsgrad.si))
        self.assertEqual(u.begruendung,
                         "Der Rand bleibt an beiden Enden gedrückt, keine Zugdehnung.")


class TestKombinationen(unittest.TestCase):
    """Jede Kombination hat ihre Art: die Nachweise der Tragsicherheit und die des Gebrauchs."""

    def test_die_frische_wand(self):
        w = MauerwerkEintrag.neu("MW1", "Wand")
        self.assertEqual((w.automatisch, w.kombinationen), (True, []))
        kombinationen = faelle_von(w, {}).kombinationen
        gzg = kombinationen[-1]
        self.assertEqual([k.art for k in kombinationen],
                         [Kombinationsart.TRAGSICHERHEIT] * 4 + [Kombinationsart.GEBRAUCH] * 2)
        self.assertEqual((gzg.name, list(gzg.faktoren.values())),
                         ("GZG quasi-ständig: Nutzlast", [1.0, 1.0, 0.3]))

    def test_jede_kombination_in_ihre_nachweise(self):
        p = Projekt("Gebrauch")
        w = kellerwand(p)
        namen = set(urteile(p, w))
        self.assertIn("Normalkraft – P1 – GZT", namen)
        self.assertNotIn("Normalkraft – P1 – GZG quasi-ständig", namen)
        self.assertNotIn("Rissbreite – P1 – GZT", namen)
        self.assertNotIn("Stockwerksverschiebung – P1 – GZT", namen)

    def test_verformungen_nur_wo_der_gebrauch_schiebt(self):
        p = Projekt("Gebrauch")
        w = kellerwand(p, H=0.0)
        namen = set(urteile(p, w))
        self.assertIn("Rissbreite – P1 – GZG quasi-ständig", namen)
        self.assertNotIn("Stockwerksverschiebung – P1 – GZG quasi-ständig", namen)
        self.assertNotIn("Randdehnung – P1 – GZG quasi-ständig", namen)

    def test_die_art_bleibt_beim_speichern(self):
        p = Projekt("Gebrauch")
        kellerwand(p)
        wieder = Projekt.aus_dict(p.als_dict())
        self.assertEqual(wieder.mauerwerke[0].kombinationen[-1].art, Kombinationsart.GEBRAUCH)

    def test_ohne_kombination_des_gebrauchs_ein_hinweis(self):
        p = Projekt("Gebrauch")
        p.mauerwerk("MK")
        w = p.wand("Wand", t=150)
        w.wand(rechteck(0, 0, 2, 2.6))
        w.standardfaelle()
        self.assertEqual([m.text for m in befund(p, w).zum_gebrauch], [OHNE_GEBRAUCH])
        self.assertEqual([m["text"] for m in zeichnung(p, w)["zum_gebrauch"]], [OHNE_GEBRAUCH])
        self.assertTrue(all(m.fehler is False for m in befund(p, w).zum_gebrauch))

    def test_mit_kombination_des_gebrauchs_keiner(self):
        p = Projekt("Gebrauch")
        w = kellerwand(p)
        self.assertEqual(zeichnung(p, w)["zum_gebrauch"], [])

    def test_die_werte_des_gebrauchs_ueber_den_nachweisen(self):
        """
        Wie in der Herleitung: rechnet die Wand im Gebrauch, zeigt die Tabelle
        über ihren Nachweisen auch E_xk, G_k und φ -- im Verband die Moduln
        mal 0.85, φ nicht. Ohne Kombination des Gebrauchs nur die
        Bemessungswerte.
        """
        def tabelle(p, w):
            t = uebersicht.wertetabelle(p.aufbauen().mauerwerke[w.kennung], befund(p, w))
            return t.titel, [(z[1].latex, z[2], z[3]) for z in t.zeilen]

        p = Projekt("Gebrauch")
        w = kellerwand(p, mauerung="verband")
        titel, zeilen = tabelle(p, w)
        self.assertIn("für den Gebrauch", titel)
        self.assertEqual(zeilen[-3:], [("E_{xk}", "7000", "5950"), ("G_k", "2800", "2380"),
                                       (r"\varphi", "1.5", "1.5")])
        w.kombinationen = [k for k in w.kombinationen if k.art is not Kombinationsart.GEBRAUCH]
        titel, zeilen = tabelle(p, w)
        self.assertEqual((titel, len(zeilen)), ("Bemessungswerte", 5))


class TestTabelle8(unittest.TestCase):
    """Die Richtwerte, je Anforderung, und was die Oberfläche zur Wahl stellt."""

    def test_die_richtwerte(self):
        self.assertEqual((Anforderung.NORMAL.r, Anforderung.NORMAL.v, Anforderung.NORMAL.epsilon),
                         (0.20e-3, 0.001, 1.0e-3))
        self.assertEqual((Anforderung.HOCH.r, Anforderung.HOCH.v, Anforderung.HOCH.epsilon),
                         (0.05e-3, 0.0003, 0.1e-3))

    def test_die_schalter(self):
        k = katalog()
        self.assertEqual([s["wert"] for s in k["anforderung"]], ["normal", "hoch"])
        self.assertEqual([s["wert"] for s in k["kombinationsarten"]],
                         ["tragsicherheit", "gebrauch"])
        self.assertIn("0.05 mm", k["anforderung"][1]["titel"])


if __name__ == "__main__":
    unittest.main()
