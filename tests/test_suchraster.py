"""
Die Böschung, Schritt 15c: das Suchraster -- je Mittelpunkt jeder Radius,
die Suche vom ungünstigsten Kreis aus, das Farbfeld mit den Linien gleichen
F, und Gleitkreise, die ausschliessen.

Der Hang ist der aus Beispiel 17.12 des Buchs («Bodenmechanik und
Grundbau», 8. Auflage), wie in tests/test_gleitkreis.py: 5 m hoch, 1 : 1.6,
φ'_k = 21°, c'_k = 8 kPa. Sein Kreis um (4, 7) mit R = 8.07 m hat nach
Bishop mit Bemessungswerten F = 1.438; das Raster findet ungünstigere.
"""

import math
import unittest
from unittest import mock

from opencivil.bericht.markdown import als_markdown
from opencivil.boeschung import suche
from opencivil.boeschung.isolinien import isolinien, stufen
from opencivil.boeschung.lamellen import Gleitkoerper, gleitkoerper
from opencivil.boeschung.modell import Boden, Boeschung, Gleitkreis, Linie, Schicht, Suchraster
from opencivil.boeschung.pruefen import raster_fehler
from opencivil.boeschung.rechner import Rechner
from opencivil.boeschung.suche import (
    ANTEIL, FEIN, RAND_GROSS, RAND_MITTE, am_schnittrand, anteil_in, ausschliessend, kleinstes, raster_rechnen,
)
from opencivil.boeschung.verfahren import Lamellenverfahren, Teilfaktoren, sicherheit
from opencivil.projekt import Projekt
from opencivil.projekt.aufbau.boeschung import NUR_AUSSCHLUESSE
from opencivil.projekt.meldung import ProjektFehler
from opencivil.web import dienst, katalogdaten
from opencivil.web.boeschungsdaten import SKALA
from tests.boeden import boeschungsschicht

BISHOP = Lamellenverfahren.BISHOP

#: Die Partialfaktoren des Typs 3 nach SIA 267, Tabelle 1.
BEMESSUNG = Teilfaktoren(1.2, 1.5, 1.5)

GELAENDE = ((-5, 0), (0, 0), (8, 5), (20, 5))
BUCH = Boeschung((Schicht(Linie("S1", GELAENDE), Boden(19.0, 20.0, phi_k=21.0, c_k=8.0)),))


def raster(ecken=((0, 6), (10, 14)), **felder):
    """Ein Rechteck aus zwei Ecken als Suchraster -- 10 × 10 Mittelpunkte, 11 Radien von 5 bis 15 m."""
    (x0, y0), (x1, y1) = ecken
    werte = {"n_x": 10, "n_y": 10, "r_min": 5.0, "r_max": 15.0, "n_r": 11, **felder}
    return Suchraster("R1", ((x0, y0), (x1, y0), (x1, y1), (x0, y1)), **werte)


def rechnen(r, aussen=()):
    """Das Raster ``r`` im Hang des Buchs, nach Bishop mit Bemessungswerten."""
    return raster_rechnen(Rechner(BUCH, 0.0, BEMESSUNG), r, BISHOP, aussen)


def koerper(kreis):
    k = gleitkoerper(BUCH, kreis, 0.0)
    if not isinstance(k, Gleitkoerper):
        raise AssertionError(f"Der Kreis {kreis} {k}.")
    return k


def buch(p, **felder):
    """
    Der Hang des Buchs im Projekt ``p``, mit dem Kreis des Beispiels und
    einem Suchraster -- ohne Polygonsuche, die tests/test_gleitpolygon.py prüft.
    """
    b = p.boeschung("Buch 17.12", **felder)
    boeschungsschicht(p, b, GELAENDE, gamma=19.0, gamma_g=20.0, phi_k=21.0, c_k=8.0)
    b.gleitkreis((4, 7), r=8.07)
    b.suchraster([(0, 6), (10, 14)], polygon=False)
    return b


def projekt():
    p = Projekt(name="Probe")
    p.fluessigkeit()
    return p


def loesen(p, b):
    a = p.aufbauen()
    return a, a.werk.loese(*a.materialziele(), *a.ziele_von(b.kennung))


def befund(p, b):
    a, loesung = loesen(p, b)
    return loesung.befunde[a.boeschungen[b.kennung].rechnung.id]


def urteile(p, b):
    return {u.name: u for u in loesen(p, b)[1].urteile}


def zeichnung(p, b):
    return dienst.ANFRAGEN["zeichnung"]({"projekt": p.als_dict(), "kennung": b.kennung})["zeichnung"]


class TestDasRaster(unittest.TestCase):
    """Die Mittelpunkte im Viereck und die Radien."""

    def test_ein_rechteck(self):
        r = raster(n_x=3, n_y=2)
        self.assertEqual(r.mittelpunkte(), [[(0, 6), (5, 6), (10, 6)], [(0, 14), (5, 14), (10, 14)]])
        self.assertEqual(r.radien(), [5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0, 15.0])

    def test_eins_heisst_die_mitte(self):
        r = raster(n_x=1, n_y=1, n_r=1)
        self.assertEqual((r.mittelpunkte(), r.radien()), ([[(5.0, 10.0)]], [10.0]))

    def test_i_laeuft_laengs_der_flacheren_seite(self):
        """Beginnen die Ecken mit einer senkrechten Seite, läuft i trotzdem in x."""
        r = Suchraster("R1", ((0, 0), (0, 8), (10, 8), (10, 0)), 3, 2, 5.0, 15.0, 11)
        self.assertEqual([x for x, _ in r.mittelpunkte()[0]], [0, 5, 10])

    def test_ein_schiefes_viereck_bilinear(self):
        r = Suchraster("R1", ((0, 0), (10, 2), (12, 12), (2, 10)), 3, 3, 5.0, 15.0, 11)
        self.assertEqual(r.mittelpunkte()[1][1], (6.0, 6.0))

    def test_ein_viereck_taugt(self):
        self.assertIsNone(raster_fehler(raster()))

    def test_drei_ecken(self):
        r = Suchraster("R1", ((0, 0), (10, 0), (10, 8)), 10, 10, 5.0, 15.0, 11)
        self.assertEqual(raster_fehler(r), "Das Suchraster R1 hat 3 Ecken – ein Raster ist ein Viereck.")

    def test_ueber_kreuz(self):
        r = Suchraster("R1", ((0, 0), (10, 8), (10, 0), (0, 8)), 10, 10, 5.0, 15.0, 11)
        self.assertIn("einspringende Ecke oder keine Fläche", raster_fehler(r))


class TestStufenUndIsolinien(unittest.TestCase):
    """Die Linien gleichen F über dem Raster, je auf einer runden Stufe."""

    def test_runde_stufen(self):
        self.assertEqual(stufen(1.147, 2.294), [1.2, 1.4, 1.6, 1.8, 2.0, 2.2])
        self.assertEqual(stufen(2.0, 40.0), [5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 35.0])
        self.assertEqual(stufen(0.8, 0.95), [0.82, 0.84, 0.86, 0.88, 0.9, 0.92, 0.94])

    def test_ohne_spanne_keine_stufe(self):
        self.assertEqual((stufen(1.2, 1.2), stufen(1.2, math.inf)), ([], []))

    def test_ein_kegel_gibt_einen_ring(self):
        punkte = [[(x / 4, y / 4) for x in range(-8, 9)] for y in range(-8, 9)]
        werte = [[math.hypot(x, y) for x, y in reihe] for reihe in punkte]
        [ring] = isolinien(punkte, werte, 1.0)
        self.assertEqual(ring[0], ring[-1])
        self.assertTrue(all(abs(math.hypot(x, y) - 1.0) < 0.02 for x, y in ring))

    def test_eine_ecke_ohne_wert_laesst_die_zelle_leer(self):
        punkte = [[(0, 0), (1, 0)], [(0, 1), (1, 1)]]
        self.assertEqual(len(isolinien(punkte, [[0.0, 2.0], [0.0, 2.0]], 1.0)), 1)
        self.assertEqual(isolinien(punkte, [[0.0, 2.0], [None, 2.0]], 1.0), [])


class TestDieSuche(unittest.TestCase):
    """Das Raster, sein ungünstigster Kreis und die Suche von ihm aus."""

    def test_das_raster_findet_einen_ungünstigeren_kreis_als_das_buch(self):
        e = rechnen(raster())
        self.assertEqual((e.anzahl, e.zaehlen, e.ohne_koerper), (1100, 611, 489))
        self.assertAlmostEqual(e.F_raster, 1.1855, delta=1e-4)
        self.assertLess(e.F_raster, sicherheit(koerper(Gleitkreis("G1", (4, 7), 8.07)), BISHOP, BEMESSUNG).F)

    def test_die_suche_nicht_schlechter_als_das_raster(self):
        e = rechnen(raster())
        self.assertAlmostEqual(e.F, 1.147, delta=1e-3)
        self.assertLess(e.F, e.F_raster)
        self.assertGreater(e.gerechnet, 1)
        self.assertAlmostEqual(sicherheit(koerper(e.gefunden), BISHOP, BEMESSUNG).F, e.F, places=9)

    def test_ueber_den_knick_am_fuss(self):
        """
        Der gefundene Kreis geht durch den Fuss, wo F einen Knick hat: ein
        Schritt in x, y oder r allein verliesse ihn -- der Simplex findet ihn
        aus einem anderen Raster ebenso.
        """
        e = rechnen(raster())
        self.assertLess(abs(koerper(e.gefunden).ein[0]), 1e-3)
        anders = rechnen(raster(((-2, 4), (6, 12)), n_x=4, n_y=4, n_r=5))
        self.assertAlmostEqual(anders.F, e.F, delta=1e-3)

    def test_ohne_suche_der_kreis_des_rasters(self):
        e = rechnen(raster(suchen=False))
        self.assertEqual((e.gefunden, e.F, e.gerechnet), (e.bester, e.F_raster, 0))

    def test_am_rand(self):
        """Nur Radien bis 6 m: der ungünstigste will grösser sein und liegt unten am Raster."""
        e = rechnen(raster(r_max=6.0))
        self.assertEqual(e.am_rand, (RAND_MITTE, RAND_GROSS))
        self.assertLess(e.F, e.F_raster)

    def test_mitten_im_raster_nicht_am_rand(self):
        self.assertEqual(rechnen(raster()).am_rand, ())

    def test_t_min(self):
        e = rechnen(raster(t_min=0.5))
        self.assertEqual((e.zaehlen, e.zu_flach), (583, 28))
        e = rechnen(raster(t_min=100.0))
        self.assertEqual((e.zaehlen, e.gefunden, e.F), (0, None, math.inf))

    def test_ueber_dem_gelaende_zaehlt_keiner(self):
        e = rechnen(raster(((0, 60), (10, 70)), r_min=1.0, r_max=2.0, n_r=2))
        self.assertEqual((e.anzahl, e.ohne_koerper, e.gefunden), (200, 200, None))
        self.assertTrue(all(w is None for reihe in e.werte for w in reihe))

    def test_kleinstes_auf_einer_mulde(self):
        def f(p):
            return (p[0] - 1.0) ** 2 + (p[1] + 2.0) ** 2 + 3.0

        punkt, wert, gerechnet = kleinstes(f, (0.0, 0.0), f((0.0, 0.0)), (1.0, 1.0))
        self.assertLess(math.dist(punkt, (1.0, -2.0)), FEIN)
        self.assertAlmostEqual(wert, 3.0, places=4)
        self.assertLess(gerechnet, 400)

    def test_kleinstes_meidet_stellen_ohne_wert(self):
        """Wo f nicht gilt (None), geht die Suche nicht hin."""
        punkt, _, _ = kleinstes(lambda p: None if p[0] < 0.5 else p[0], (2.0,), 2.0, (1.0,))
        self.assertGreaterEqual(punkt[0], 0.5)

    def test_kleinstes_in_einem_schiefen_tal(self):
        """Ein Tal schräg zu den Achsen: Mittelpunkt und Radius müssen gemeinsam wandern."""
        def f(p):
            return abs(p[0] - p[1]) * 10.0 + (p[0] + p[1] - 4.0) ** 2

        punkt, wert, gerechnet = kleinstes(f, (0.0, 0.0), f((0.0, 0.0)), (1.0, 1.0))
        self.assertLess(math.dist(punkt, (2.0, 2.0)), 0.01)
        self.assertLess(wert, 1e-3)

    def test_kleinstes_hoechstens(self):
        punkt, wert, gerechnet = kleinstes(lambda p: -p[0], (0.0,), 0.0, (1.0,), hoechstens=20)
        self.assertLessEqual(gerechnet, 20)


class TestAusschliessen(unittest.TestCase):
    """Ein Gleitkörper fällt weg, wenn die Hälfte seiner Fläche oder mehr in einem ausgeschlossenen liegt."""

    def test_der_anteil(self):
        k = koerper(Gleitkreis("G1", (4, 7), 8.07))
        self.assertAlmostEqual(anteil_in(k, k), 1.0, places=9)
        gross = koerper(Gleitkreis("G2", (4, 7), 9.0))
        self.assertAlmostEqual(anteil_in(k, gross), 1.0, places=9)
        self.assertLess(anteil_in(gross, k), 1.0)
        daneben = koerper(Gleitkreis("G3", (16, 7), 3.0))
        self.assertEqual(anteil_in(daneben, k), 0.0)

    def test_ausschliessend_auf_den_zentimeter(self):
        e = rechnen(raster())
        k = koerper(e.gefunden)
        aus = ausschliessend(BUCH, k, 0.0)
        self.assertEqual(aus, Gleitkreis("R1", (1.03, 9.43), 9.48))
        self.assertGreater(anteil_in(k, koerper(aus)), 0.99)
        self.assertFalse(am_schnittrand(BUCH, k))

    def test_am_rand_des_schnitts_einen_zentimeter_kleiner(self):
        """Gerundet ragte der Kreis über den Rand des Schnitts hinaus und schnitte keinen Gleitkörper."""
        k = koerper(Gleitkreis("R1", (5.004, 10.004), 14.146))
        self.assertTrue(am_schnittrand(BUCH, k))
        self.assertIsInstance(gleitkoerper(BUCH, Gleitkreis("R1", (5.0, 10.0), 14.15), 0.0), str)
        self.assertEqual(ausschliessend(BUCH, k, 0.0), Gleitkreis("R1", (5.0, 10.0), 14.14))

    def test_ein_zu_kleiner_koerper_hat_keinen(self):
        """4 mm tief unter der Krone: gerundet berührte der Kreis das Gelände nur noch."""
        k = koerper(Gleitkreis("R1", (14.0, 9.996), 5.0))
        self.assertIsNone(ausschliessend(BUCH, k, 0.0))

    def test_der_naechste_unterscheidet_sich(self):
        """Ausgeschlossen der gefundene: der nächste liegt höchstens zur Hälfte in ihm, mit grösserem F."""
        e = rechnen(raster())
        aus = koerper(ausschliessend(BUCH, koerper(e.gefunden), 0.0))
        weiter = rechnen(raster(), aussen=[aus])
        self.assertGreater(weiter.ausgeschlossen, 0)
        self.assertLess(anteil_in(koerper(weiter.gefunden), aus), ANTEIL)
        self.assertGreater(weiter.F, e.F + 0.1)


class TestImProjekt(unittest.TestCase):
    """Das Suchraster im Projekt: Baukasten, Nachweis, Herleitung und Meldungen."""

    def test_der_baukasten(self):
        p = projekt()
        b = buch(p)
        [r] = b.raster
        self.assertEqual((r.kennung, len(r.knoten), r.n_x, r.n_y, r.r_min, r.r_max, r.n_r, r.t_min, r.suchen),
                         ("R1", 4, 10, 10, 5.0, 15.0, 11, 0.5, True))
        self.assertEqual(Projekt.aus_dict(p.als_dict()), p)

    def grund(self, **felder):
        p = projekt()
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, GELAENDE)
        b.suchraster([(0, 6), (10, 14)], **felder)
        with self.assertRaises(ProjektFehler) as fehler:
            p.aufbauen(schnell=True).ziele_von(b.kennung)
        return str(fehler.exception)

    def test_felder_mit_grenzen(self):
        self.assertIn("Mittelpunkte in x", self.grund(n_x=0))
        self.assertIn("Radien je Mittelpunkt", self.grund(n_r=31))
        self.assertIn("Kleinster Radius r_min", self.grund(r_min=16.0))

    def test_der_nachweis_je_raster(self):
        p = projekt()
        b = buch(p)
        u = urteile(p, b)
        self.assertEqual(list(u), ["Geländebruch – G1", "Geländebruch – R1"])
        self.assertAlmostEqual(u["Geländebruch – R1"].erfuellungsgrad.si, 1.147, delta=1e-3)
        self.assertAlmostEqual(u["Geländebruch – G1"].erfuellungsgrad.si, 1.438, delta=1e-3)

    def test_die_herleitung(self):
        p = projekt()
        b = buch(p)
        a, loesung = loesen(p, b)
        md = als_markdown(loesung, aufbau=a)
        self.assertIn("| R1 | $0.00 \\ldots 10.00$ | $6.00 \\ldots 14.00$ | $10 \\times 10$ | "
                      "$5.00 \\ldots 15.00$ | $11$ | $0.50$ | ja | nein |", md)
        self.assertIn("Suchraster R1: 10 × 10 Mittelpunkte, je 11 Radien von 5.00 bis 15.00 m: 1100 Kreise. "
                      "Es zählen 583; 489 schneiden keinen Gleitkörper, 28 reichen weniger tief", md)
        self.assertIn("Im Raster am ungünstigsten: Mittelpunkt bei x = 2.22 m, y = 7.78 m, Radius R = 8.00 m, "
                      "F = 1.19.", md)
        self.assertIn("Sie rechnete 288 Kreise und fand F = 1.15.", md)
        self.assertIn("**Lamellen von R1, Bishop**", md)
        self.assertIn("| R1, gesucht | 1.03 | 9.43 | 9.48 | Bishop | 1.15 | 1.09 | 1.52 |", md)

    def test_ein_falsches_raster_haelt_nur_sich_an(self):
        """Drei Ecken: rot am Raster, der Kreis von Hand rechnet weiter."""
        p = projekt()
        b = buch(p)
        b.raster[0].knoten.pop()
        u = urteile(p, b)
        self.assertEqual(list(u), ["Geländebruch – G1"])
        self.assertEqual([(m.text, m.elemente, m.fehler) for m in befund(p, b).zu_teilen],
                         [("Das Suchraster R1 hat 3 Ecken – ein Raster ist ein Viereck.", ("R1",), True)])

    def test_am_rand_grau_am_raster(self):
        p = projekt()
        b = buch(p)
        b.raster[0].r_max = 6.0
        [m] = befund(p, b).zu_teilen
        self.assertEqual((m.elemente, m.fehler, m.unfertig), (("R1",), False, False))
        self.assertTrue(m.text.startswith("Im Suchraster R1 liegt der ungünstigste Kreis am Rand: sein Mittelpunkt "
                                          "auf einer Seite des Rasters und sein Radius der grösste."))

    def test_beim_hoechstwert_grau_am_raster(self):
        """Hält die Suche beim Höchstwert an, sagt es ein Hinweis am Raster und in der Herleitung."""
        p = projekt()
        b = buch(p)
        self.assertFalse(befund(p, b).raster[0].suche.angehalten)
        with mock.patch.object(suche, "HOECHSTENS", 10):
            a, loesung = loesen(p, b)
            bf = loesung.befunde[a.boeschungen[b.kennung].rechnung.id]
            self.assertEqual(bf.raster[0].suche.gerechnet, 10)
            [m] = bf.zu_teilen
            self.assertEqual((m.elemente, m.fehler), (("R1",), False))
            self.assertEqual(m.text, "Die Suche des Suchrasters R1 hielt nach 10 Kreisen an, beim Höchstwert, "
                                     "ehe der Simplex sich zusammenzog: ein etwas kleineres F ist möglich.")
            self.assertIn(m.text, als_markdown(loesung, aufbau=a))

    def test_am_rand_des_schnitts_grau_am_raster(self):
        """Ein Kreis, dessen Körper 3 mm vor dem linken Ende der Schicht beginnt."""
        p = projekt()
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, GELAENDE, gamma=19.0, gamma_g=20.0, phi_k=21.0, c_k=8.0)
        b.suchraster([(4.5, 9.5), (5.5, 10.5)], n_x=1, n_y=1, r_min=14.14, r_max=14.14, n_r=1, suchen=False,
                     polygon=False)
        text = ("Der Gleitkörper, den das Suchraster R1 fand, reicht bis an den Rand des Schnitts: dahinter "
                "kann ein ungünstigerer liegen – die Schichten weiter zeichnen.")
        self.assertEqual([(m.text, m.elemente, m.fehler) for m in befund(p, b).zu_teilen], [(text, ("R1",), False)])
        a, loesung = loesen(p, b)
        self.assertIn(text, als_markdown(loesung, aufbau=a))

    def test_ein_raster_ohne_kreis_urteilt_nicht(self):
        p = projekt()
        b = buch(p)
        b.suchraster([(0, 60), (10, 70)], r_min=1.0, r_max=2.0)
        u = urteile(p, b)
        self.assertEqual(list(u), ["Geländebruch – G1", "Geländebruch – R1"])
        texte = [m.text for m in befund(p, b).zu_teilen]
        self.assertEqual(len(texte), 1)
        self.assertTrue(texte[0].startswith("Im Suchraster R2 zählt keiner der 1100 Kreise: 1100 schneiden keinen "
                                            "Gleitkörper"))

    def test_ein_ausgeschlossener_kreis_wird_nicht_nachgewiesen(self):
        p = projekt()
        b = buch(p)
        b.gleitkreis((1.03, 9.43), r=9.48, ausschliessen=True)
        u = urteile(p, b)
        self.assertEqual(list(u), ["Geländebruch – G1", "Geländebruch – R1"])
        self.assertAlmostEqual(u["Geländebruch – R1"].erfuellungsgrad.si, 1.268, delta=1e-3)
        a, loesung = loesen(p, b)
        md = als_markdown(loesung, aufbau=a)
        self.assertIn("**Ausgeschlossene Gleitkreise**", md)
        self.assertIn("| G2 | $1.03$ | $9.43$ | $9.48$ |", md)
        self.assertIn("192 liegen zur Hälfte oder mehr in einem ausgeschlossenen", md)

    def test_ein_ausgeschlossener_ohne_gleitkoerper(self):
        p = projekt()
        b = buch(p)
        b.gleitkreis((4, 30), r=3.0, ausschliessen=True)
        self.assertEqual([(m.text, m.fehler) for m in befund(p, b).zu_teilen],
                         [("Der ausgeschlossene Gleitkreis G2 schneidet das Gelände nicht – er schliesst nichts aus.",
                           True)])

    def test_nur_ausgeschlossene_kein_nachweis(self):
        p = projekt()
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, GELAENDE)
        b.gleitkreis((4, 7), r=8.07, ausschliessen=True)
        a, loesung = loesen(p, b)
        self.assertEqual(loesung.urteile, [])
        self.assertIn(NUR_AUSSCHLUESSE, als_markdown(loesung, aufbau=a))


class TestDieZeichnung(unittest.TestCase):
    """Was die Oberfläche je Suchraster und ausgeschlossenem Kreis zeichnet."""

    def test_das_farbfeld(self):
        p = projekt()
        u = zeichnung(p, buch(p))
        [r] = u["raster"]
        self.assertEqual(r["name"], "R1")
        self.assertEqual(r["text"], "10 × 10 Mittelpunkte, je 11 Radien von 5.00 bis 15.00 m: 1100 Kreise; "
                                    "es zählen 583.")
        self.assertEqual((len(r["punkte"]), len(r["punkte"][0]), len(r["werte"])), (10, 10, 10))
        von, bis = u["skala"]
        self.assertAlmostEqual(von, min(w for reihe in r["werte"] for w in reihe if w is not None), places=9)
        self.assertLessEqual(bis, SKALA * von + 1e-9)
        self.assertTrue(all(von < s["F"] < bis and s["linien"] for s in r["isolinien"]))
        self.assertEqual(r["kreis"]["wert"], "F = 1.15")
        self.assertEqual(r["ausschluss"], {"mitte": [1.03, 9.43], "r": 9.48})
        self.assertFalse(r["rand"])

    def test_ohne_kreis_kein_ausschluss(self):
        p = projekt()
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, GELAENDE)
        b.suchraster([(0, 60), (10, 70)], r_min=1.0, r_max=2.0)
        u = zeichnung(p, b)
        [r] = u["raster"]
        self.assertEqual((r["kreis"], r["ausschluss"], r["isolinien"], u["skala"]), (None, None, [], None))

    def test_der_ausgeschlossene_umriss(self):
        p = projekt()
        b = buch(p)
        b.gleitkreis((1.62, 7.83), r=8.01, ausschliessen=True)
        u = zeichnung(p, b)
        [aus] = u["ausgeschlossen"]
        self.assertEqual(aus["name"], "G2")
        self.assertTrue(all(abs(math.hypot(x - 1.62, y - 7.83) - 8.01) < 1e-9 for x, y in aus["umriss"][:49]))
        self.assertEqual([k["name"] for k in u["koerper"]], ["G1"])

    def test_der_katalog(self):
        k = katalogdaten.katalog()
        [raster] = [t for t in k["boeschung"]["teile"] if t["liste"] == "raster"]
        self.assertEqual((raster["vorsilbe"], raster["form"], raster["vorlage"]),
                         ("R", "flaeche", "suchraster"))
        v = k["vorlagen"]["suchraster"]
        self.assertEqual((v["n_x"], v["n_y"], v["r_min"], v["r_max"], v["n_r"], v["t_min"], v["suchen"],
                          v["polygon"]), (10, 10, 5.0, 15.0, 11, 0.5, True, True))
        self.assertFalse(k["vorlagen"]["gleitkreis"]["ausschliessen"])


if __name__ == "__main__":
    unittest.main()
