"""
Die Böschung, Schritt 15d: Gleitpolygone nach Janbu -- von Hand gezeichnet
und vom Kreis eines Suchrasters aus gesucht.

Janbu prüft das Beispiel des Buchs in Tabelle 14.24 («Bodenmechanik und
Grundbau», 8. Auflage): sieben Lamellen, ab F = 0.87 mit n_α = 1 nach zwei
Schritten F = 0.97. Ein Gleitpolygon aus einer Geraden ist ein Keil: dort
ist Janbu genau dessen Gleichgewicht, F = (c · L + W · cos θ · tan φ) /
(W · sin θ). Der Hang ist der aus Beispiel 17.12 wie in
tests/test_gleitkreis.py: 5 m hoch, 1 : 1.6, φ'_k = 21°, c'_k = 8 kPa.
"""

import math
import unittest
from unittest import mock

from opencivil.bericht.markdown import als_markdown
from opencivil.boeschung import polygonsuche, werk
from opencivil.boeschung.lamellen import (
    KEIN_SCHNITT, MEHRFACH, RAND, UNTER_GELAENDE, Gleitkoerper, Lamelle, Wasserdruck, gleitkoerper,
)
from opencivil.boeschung.modell import Boden, Boeschung, Linie, Schicht
from opencivil.boeschung.nachweis import OHNE_F0
from opencivil.boeschung.polygonsuche import ECKEN, Polygonsuche
from opencivil.boeschung.pruefen import polygon_fehler
from opencivil.boeschung.rechner import Rechner
from opencivil.boeschung.suche import ANTEIL, anteil_in
from opencivil.boeschung.verfahren import (
    CHARAKTERISTISCH, TEILER_MIN, Lamellenverfahren, Teilfaktoren, begrenzte, sicherheit, treibend, ziehende,
)
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt import Projekt
from opencivil.projekt.aufbau.boeschung import boeschung_von
from opencivil.projekt.beispiele_boeschung import boeschungen
from opencivil.projekt.meldung import ProjektFehler
from opencivil.core.einheiten import knapp
from opencivil.web import dienst
from tests.boeden import boeschungsschicht

JANBU = Lamellenverfahren.JANBU

#: Die Partialfaktoren des Typs 3 nach SIA 267, Tabelle 1.
BEMESSUNG = Teilfaktoren(1.2, 1.5, 1.5)

BODEN = Boden(19.0, 20.0, phi_k=21.0, c_k=8.0)
GELAENDE = ((-5, 0), (0, 0), (8, 5), (20, 5))
BUCH = Boeschung((Schicht(Linie("S1", GELAENDE), BODEN),))

#: Eine Gerade vom Fuss bis auf die Krone, beide Enden über dem Gelände.
KEIL = Linie("P1", ((-1, 0.5), (0, 0), (14, 5), (15, 6)))

#: Tabelle 14.24 des Buchs, je Lamelle: Δx in m, α und φ' in Grad, c' in kPa, V* in kN/m.
TABELLE_14_24 = ((2.1, 58, 28, 20, 77), (5, 27, 25, 0, 440), (3, 26, 25, 0, 260), (3, 20, 25, 0, 192),
                 (4, 15, 25, 0, 182), (4, 0, 28, 0, 113), (4, -10, 28, 10, 68))


def koerper(b, zug, gamma_w=0.0):
    """Der Gleitkörper eines Polygonzugs, der einen schneidet."""
    k = gleitkoerper(b, zug, gamma_w)
    if not isinstance(k, Gleitkoerper):
        raise AssertionError(f"Der Zug {zug.punkte} {k}.")
    return k


def keil(c, tan_phi, W, dx, dy):
    """F eines Keils aus seinem Gleichgewicht: Gewicht W, Gleitfläche Δx breit und Δy hoch."""
    L, theta = math.hypot(dx, dy), math.atan2(dy, dx)
    return (c * L + W * math.cos(theta) * tan_phi) / (W * math.sin(theta))


def buchkoerper():
    """
    Der Gleitkörper der Tabelle 14.24. Das Buch rechnet mit wirksamen
    Gewichten V* und waagrechten Strömungskräften, zusammen 230 kN/m, dazu
    Δu = 5 kPa in der zweiten Lamelle. Hier G = V*, u = Δu, und die
    Strömungskräfte als ein Druck, der in die Richtung der Bewegung schiebt.
    """
    lamellen, x = [], 0.0
    for i, (dx, alpha, phi, c, v) in enumerate(TABELLE_14_24):
        schicht = Schicht(Linie(f"S{i + 1}", ((0, 0), (1, 0))), Boden(20.0, 20.0, phi_k=phi, c_k=c))
        lamellen.append(Lamelle(x + dx / 2, dx, 0.0, 1.0, math.radians(alpha), v, 0.0,
                                5.0 if i == 1 else 0.0, schicht))
        x += dx
    return Gleitkoerper(Linie("P", ((0, 0), (x, 0))), tuple(lamellen), 1, (0, 0), (x, 0),
                        (Wasserdruck(0.0, 230.0, 0.0, nach=1),))


def projekt():
    p = Projekt(name="Probe")
    p.fluessigkeit()
    return p


def buch(p, *, raster=False, **felder):
    """Der Hang des Buchs im Projekt ``p`` mit dem Keil -- und, wo verlangt, einem Suchraster samt Polygonsuche."""
    b = p.boeschung("Buch 17.12", **felder)
    boeschungsschicht(p, b, GELAENDE, gamma=19.0, gamma_g=20.0, phi_k=21.0, c_k=8.0)
    b.gleitpolygon(KEIL.punkte)
    if raster:
        b.suchraster([(0, 6), (10, 14)])
    return b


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


class TestJanbu(unittest.TestCase):
    """Das vereinfachte Verfahren nach Janbu: das Beispiel des Buchs und der Keil."""

    def test_tabelle_14_24(self):
        """
        Das Buch: Σ Z = 707, Σ N = 812 kN/m, F_0 = 0.87, dann 0.95 und 0.97.
        Hier Σ V* · tan α = 580.9 statt der gerundeten Summe, also E = 810.9.
        """
        s = sicherheit(buchkoerper(), JANBU, CHARAKTERISTISCH)
        self.assertAlmostEqual(s.E, 810.9, delta=0.1)
        self.assertAlmostEqual(s.schritte[0], 0.87, delta=0.005)
        self.assertAlmostEqual(s.schritte[1], 0.95, delta=0.005)
        self.assertAlmostEqual(s.F, 0.97, delta=0.005)
        self.assertTrue(s.gefunden)
        self.assertEqual(begrenzte(s), [])

    def test_die_stroemung_gegen_die_bewegung(self):
        """Schiebt derselbe Druck gegen die Bewegung, zählt er negativ: E sinkt um 2 · 230 kN/m."""
        k = buchkoerper()
        gegen = Gleitkoerper(k.flaeche, k.lamellen, -1, k.ein, k.aus, k.wasserdruecke)
        # Die Lamellen gelten für die Bewegung nach rechts; nur das Wasser wechselt das Vorzeichen.
        self.assertAlmostEqual(treibend(k, JANBU) - treibend(gegen, JANBU), 460.0, places=9)

    def test_ein_keil_ist_im_gleichgewicht(self):
        """Eine gerade Gleitfläche vom Fuss bis auf die Krone: 15 m² Boden, W = 285 kN/m."""
        k = koerper(BUCH, KEIL)
        self.assertEqual((k.ein, k.aus, k.richtung), ((0, 0.0), (14, 5.0), -1))
        self.assertAlmostEqual(sum(l.G for l in k.lamellen), 285.0, places=9)
        for f in (CHARAKTERISTISCH, BEMESSUNG):
            c, tan_phi = 8.0 / f.gamma_c, math.tan(math.radians(21.0)) / f.gamma_phi
            with self.subTest(f=f):
                self.assertAlmostEqual(sicherheit(k, JANBU, f).F, keil(c, tan_phi, 285.0, 14, 5), delta=1e-3)

    def test_gespiegelt_dasselbe(self):
        """Derselbe Hang nach links fallend: dasselbe F, der Körper rutscht nach rechts."""
        b = Boeschung((Schicht(Linie("S1", tuple((-x, y) for x, y in reversed(GELAENDE))), BODEN),))
        k = koerper(b, Linie("P1", tuple((-x, y) for x, y in reversed(KEIL.punkte))))
        self.assertEqual(k.richtung, 1)
        self.assertAlmostEqual(sicherheit(k, JANBU, BEMESSUNG).F,
                               sicherheit(koerper(BUCH, KEIL), JANBU, BEMESSUNG).F, places=9)

    def test_unter_wasser_wie_mit_auftrieb(self):
        """
        Ganz unter Wasser rechnet Janbu genau wie mit der Raumlast unter
        Auftrieb: waagrecht heben sich der Porenwasserdruck an der Sohle und
        das Wasser an den Enden auf.
        """
        nass = Boeschung((Schicht(Linie("S1", GELAENDE), BODEN),), (Linie("W1", ((-5, 12), (20, 12))),))
        trocken = Boeschung((Schicht(Linie("S1", GELAENDE), Boden(10.0, 20.0, phi_k=21.0, c_k=8.0)),))
        k = koerper(nass, KEIL, 10.0)
        self.assertEqual(len(k.wasserdruecke), 2)
        self.assertAlmostEqual(sicherheit(k, JANBU, BEMESSUNG).F,
                               sicherheit(koerper(trocken, KEIL), JANBU, BEMESSUNG).F, places=6)

    def test_wasser_am_fuss_haelt(self):
        """Am Fuss steht 2 m Wasser: es drückt mit 20 kN/m gegen die Bewegung nach links."""
        nass = Boeschung((Schicht(Linie("S1", GELAENDE), BODEN),), (Linie("W1", ((-5, 2), (20, 2))),))
        k = koerper(nass, KEIL, 10.0)
        [w] = k.wasserdruecke
        self.assertEqual((w.x, w.nach, w.kraft), (0, 1, (20.0, 0.0)))
        self.assertAlmostEqual(w.H, 20.0, places=9)
        ohne = sum((l.G + l.V) * math.tan(l.alpha) for l in k.lamellen)
        self.assertAlmostEqual(treibend(k, JANBU), ohne - 20.0, places=9)


class TestGrenzen(unittest.TestCase):
    """Wo Janbu an seine Grenzen stösst -- und was ein Knick der Gleitfläche verlangt."""

    #: Der Hang des Buchs aus Ton, undrainiert: die Kohäsion zählt auch an steilen Stücken voll.
    TON = Boeschung((Schicht(Linie("S1", GELAENDE),
                             Boden(19.0, 20.0, verhalten=Verhalten.UNDRAINIERT, s_u=40.0)),))

    def test_oben_zieht_keine_lamelle(self):
        """
        Endet der Zug 0.2 m neben einem senkrechten Riss, ist seine letzte
        Lamelle 85° steil und 0.12 m breit: rechnerisch zöge sie an der
        Gleitfläche. Sie hält nur, was ihr Gewicht trägt, F · G /
        (sin α · cos α), und F bleibt beim Riss -- ohne die Grenze
        verdoppelte es sich, 6.71 statt 3.30.
        """
        riss = koerper(self.TON, Linie("P", ((-1, 0.5), (0, 0), (12, 3.5), (12, 6))))
        k = koerper(self.TON, Linie("P", ((-1, 0.5), (0, 0), (12, 3.5), (12.2, 6))))
        s, letzte = sicherheit(k, JANBU, BEMESSUNG), k.lamellen[-1]
        self.assertEqual(ziehende(s), [len(k.lamellen)])
        self.assertAlmostEqual(math.degrees(letzte.alpha), 85.4, delta=0.1)
        haelt = s.F * letzte.G / (math.sin(letzte.alpha) * math.cos(letzte.alpha))
        self.assertAlmostEqual(s.anteile[-1].R, haelt, delta=1e-3 * haelt)
        self.assertAlmostEqual(s.F / sicherheit(riss, JANBU, BEMESSUNG).F, 1.0, delta=0.002)

    def test_am_fuss_mindestens_0_2(self):
        """
        Steigt der Zug am Fuss steil an, fiele n_α unter null: es zählt mit
        0.2 wie m_α bei Bishop -- nicht mit 0.2 · cos α, das bei 75° nur
        0.05 wäre und die Lamelle viermal so viel tragen liesse.
        """
        schicht = Schicht(Linie("S1", ((0, 0), (10, 0))), Boden(20.0, 20.0, phi_k=35.0))
        treibt = Lamelle(0.0, 1.0, -1.0, 20.0, math.radians(40), 400.0, 0.0, 0.0, schicht)
        steil = Lamelle(2.0, 1.0, -1.0, 1.0, math.radians(-75), 20.0, 0.0, 0.0, schicht)
        s = sicherheit(Gleitkoerper(Linie("P", ((0, 0), (3, 0))), (treibt, steil), 1, (0, 0), (3, 0)),
                       JANBU, CHARAKTERISTISCH)
        self.assertEqual(begrenzte(s), [2])
        self.assertEqual(s.anteile[1].teiler, TEILER_MIN)
        self.assertAlmostEqual(s.anteile[1].R, 20.0 * math.tan(math.radians(35.0)) / TEILER_MIN, places=9)

    def test_ein_knick_bleibt_eine_grenze(self):
        """
        P1 im Hang des Beispiels knickt bei (8.00; 3.25), 8.5 cm neben der
        Stelle, wo er in den Ton tritt. Beide bleiben Grenzen: keine Lamelle
        bekommt eine Neigung, die der Zug nicht hat -- F = 1.765; mit der
        Sehne über den Knick waren es 1.727. Hebt man den Knick um 2 cm,
        ändert sich F um weniger als ein Promille.
        """
        p = projekt()
        boeschungen(p)
        b, _ = boeschung_von(p.boeschungen[0], p.aufbauen(schnell=True))
        zug = b.polygone[0]
        k = koerper(b, zug, 10.0)
        grenzen = [l.x - l.b / 2.0 for l in k.lamellen] + [k.aus[0]]
        for x, _ in zug.geordnet:
            if k.ein[0] < x < k.aus[0]:
                self.assertLess(min(abs(g - x) for g in grenzen), 1e-9, x)
        F = sicherheit(k, JANBU, BEMESSUNG).F
        self.assertAlmostEqual(F, 1.765, delta=0.001)
        gehoben = Linie("P1", tuple((x, y + 0.02 if x == 8 else y) for x, y in zug.punkte))
        self.assertAlmostEqual(sicherheit(koerper(b, gehoben, 10.0), JANBU, BEMESSUNG).F / F, 1.0, delta=1e-3)


class TestGleitkoerper(unittest.TestCase):
    """Wo ein Polygonzug einen Gleitkörper schneidet -- und wo nicht."""

    def test_ohne_gleitkoerper(self):
        mulde = Boeschung((Schicht(Linie("S1", ((-10, 5), (-2, 5), (0, 0), (2, 5), (10, 5))), BODEN),))
        for b, punkte, grund in ((BUCH, ((-5, 10), (20, 10)), KEIN_SCHNITT),
                                 (mulde, ((-10, 6), (-5, 4), (5, 4), (10, 6)), MEHRFACH),
                                 (BUCH, ((0, -1), (14, 5)), UNTER_GELAENDE),
                                 (BUCH, ((-8, -3), (14, 5)), RAND)):
            with self.subTest(punkte=punkte):
                self.assertEqual(gleitkoerper(b, Linie("P1", punkte)), grund)

    def test_ein_riss_hinter_der_krone(self):
        """
        Ein senkrechtes Stück am Ende ist ein Riss: der Körper endet unten an
        ihm, und der Riss trägt nichts. Die Sohle ist gerade -- ein Keil mit
        19 m² Boden.
        """
        k = koerper(BUCH, Linie("P1", ((-1, 0.5), (0, 0), (12, 3.5), (12, 6))))
        self.assertEqual((k.ein, k.aus, k.richtung), ((0, 0.0), (12, 3.5), -1))
        self.assertAlmostEqual(sum(l.G for l in k.lamellen), 19.0 * 19.0, places=9)
        self.assertAlmostEqual(sicherheit(k, JANBU, CHARAKTERISTISCH).F,
                               keil(8.0, math.tan(math.radians(21.0)), 361.0, 12, 3.5), delta=1e-3)

    def test_zeichnen_pruefen(self):
        self.assertEqual(polygon_fehler(Linie("P1", ((0, 0),))), "hat nur einen Punkt – ein Polygonzug braucht zwei")
        self.assertTrue(polygon_fehler(Linie("P1", ((0, 0), (5, -1), (3, -2), (8, 5)))).startswith(
            "läuft bei x = 5.00 m zurück"))
        self.assertIsNone(polygon_fehler(Linie("P1", ((0, 0), (0, -1), (8, 5)))))


class TestImProjekt(unittest.TestCase):
    """Ein Gleitpolygon von Hand im Nachweis: nach Janbu, mit Herleitung und Zeichnung."""

    def test_der_nachweis(self):
        p = projekt()
        b = buch(p)
        self.assertEqual(b.polygone[0].kennung, "P1")
        u = urteile(p, b)
        self.assertEqual(list(u), ["Geländebruch – P1"])
        self.assertAlmostEqual(u["Geländebruch – P1"].erfuellungsgrad.si,
                               sicherheit(koerper(BUCH, KEIL), JANBU, BEMESSUNG).F, places=6)

    def test_die_herleitung(self):
        p = projekt()
        b = buch(p)
        a, loesung = loesen(p, b)
        md = als_markdown(loesung, aufbau=a)
        self.assertIn("**Gleitpolygone von Hand**", md)
        self.assertIn("| P1 | (−1.00; 0.50), (0.00; 0.00), (14.00; 5.00) und (15.00; 6.00) |", md)
        self.assertIn("**Vereinfachtes Verfahren nach Janbu**", md)
        self.assertNotIn("Bishop", md)
        self.assertIn(OHNE_F0.replace("_", "\\_"), md)
        self.assertIn("Der Gleitkörper reicht von x = 0.00 bis 14.00 m und rutscht nach links", md)
        self.assertIn("**Lamellen von P1, Janbu**", md)
        self.assertIn("Janbu beginnt mit n\\_α = 1, F = ", md)
        self.assertIn("\\text{Janbu, Festigkeit mit Bemessungswerten}", md)
        self.assertIn("| P1 | – | – | – | Janbu |", md)

    def test_ein_polygon_ohne_gleitkoerper(self):
        """Rot an ihm selbst; mit einem Kreis daneben urteilt nur der."""
        p = projekt()
        b = buch(p)
        b.gleitpolygon([(-5, 10), (20, 10)])
        b.gleitkreis((4, 7), r=8.07)
        self.assertEqual(list(urteile(p, b)), ["Geländebruch – G1", "Geländebruch – P1"])
        self.assertEqual([(m.text, m.elemente, m.fehler) for m in befund(p, b).zu_teilen],
                         [(f"Das Gleitpolygon P2 {KEIN_SCHNITT}.", ("P2",), True)])

    def test_ein_polygon_ohne_punkt(self):
        """Ohne Punkt rot an ihm selbst, statt dass die ganze Böschung ausfällt; der Keil daneben urteilt."""
        p = projekt()
        b = buch(p)
        b.gleitpolygon([])
        self.assertEqual(list(urteile(p, b)), ["Geländebruch – P1"])
        self.assertEqual([(m.text, m.elemente, m.fehler) for m in befund(p, b).zu_teilen],
                         [("Das Gleitpolygon P2 hat keinen Punkt – ein Polygonzug braucht zwei.", ("P2",), True)])
        self.assertEqual([k["name"] for k in zeichnung(p, b)["koerper"]], ["P1"])

    def test_wasser_in_einem_riss(self):
        """Endet der Zug in einem Riss und steht das Grundwasser darin, sagt die Herleitung, dass es im Riss steht."""
        p = projekt()
        b = p.boeschung("Riss")
        boeschungsschicht(p, b, GELAENDE, gamma=19.0, gamma_g=20.0, phi_k=21.0, c_k=8.0)
        b.grundwasserspiegel([(-5, 0), (0, 0), (8, 4.5), (20, 4.5)])
        b.gleitpolygon([(-1, 0.5), (0, 0), (12, 3.5), (12, 6)])
        a, loesung = loesen(p, b)
        self.assertIn("Am rechten Ende steht Wasser in einem Riss, 1.00 m hoch über der Gleitfläche, und drückt "
                      "waagrecht mit H = 5.0 kN/m", als_markdown(loesung, aufbau=a))

    def test_ein_polygon_das_zuruecklaeuft(self):
        p = projekt()
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, GELAENDE)
        b.gleitpolygon([(0, 0), (5, -1), (3, -2), (8, 5)])
        u = urteile(p, b)["Geländebruch – P1"]
        self.assertEqual(u.stand, "offen")
        self.assertTrue(u.begruendung.startswith("Das Gleitpolygon P1 läuft bei x = 5.00 m zurück"))

    def test_ein_polygon_auf_einen_knoten_der_fehlt(self):
        p = projekt()
        b = buch(p)
        b.polygone[0].knoten[1] = "K99"
        self.assertEqual([m.text for m in befund(p, b).meldungen],
                         ["P1 zeigt auf K99 – einen solchen Knoten gibt es nicht."])

    def test_janbu_ist_keine_wahl_fuer_kreise(self):
        p = projekt()
        with self.assertRaises(ProjektFehler) as fehler:
            p.boeschung("Hang", verfahren="janbu")
        self.assertIn("Möglich sind: bishop, fellenius.", str(fehler.exception))

    def test_die_zeichnung(self):
        """Ohne Mittelpunkt und Radius; die Gleitfläche mit jedem Knick, die Lamellen bis zum Gelände."""
        p = projekt()
        [k] = zeichnung(p, buch(p))["koerper"]
        self.assertEqual((k["name"], k["mitte"], k["r"]), ("P1", None, None))
        self.assertEqual(k["linie"], [[0, 0.0], [14, 5.0]])
        self.assertTrue(all(unten < oben for _, unten, oben in k["lamellen"]))
        self.assertEqual(k["wert"], f"F = {knapp(sicherheit(koerper(BUCH, KEIL), JANBU, BEMESSUNG).F, 2)}")


class TestPolygonsuche(unittest.TestCase):
    """Vom Kreis eines Suchrasters aus ein ungünstigeres Gleitpolygon."""

    def test_sie_findet_ein_ungunstigeres(self):
        p = projekt()
        b = buch(p, raster=True)
        bf = befund(p, b)
        [r] = bf.raster
        s = r.polygon.suche
        self.assertEqual(len(s.start.punkte), ECKEN + 2)
        for punkt, ende in ((s.start.punkte[0], r.kreis.koerper.ein), (s.start.punkte[-1], r.kreis.koerper.aus)):
            self.assertAlmostEqual(math.dist(punkt, ende), 0.0, places=9)
        self.assertLess(s.F, s.F_start)
        self.assertAlmostEqual(r.polygon.polygon.bemessung.F, s.F, places=9)
        self.assertTrue(polygonsuche._gewoelbt(s.gefunden))
        u = urteile(p, b)
        self.assertEqual(list(u), ["Geländebruch – P1", "Geländebruch – R1", "Geländebruch – R1, Polygon"])
        self.assertAlmostEqual(u["Geländebruch – R1, Polygon"].erfuellungsgrad.si, s.F, places=6)
        self.assertLess(s.F, u["Geländebruch – R1"].erfuellungsgrad.si)

    def test_die_herleitung(self):
        p = projekt()
        b = buch(p, raster=True)
        a, loesung = loesen(p, b)
        md = als_markdown(loesung, aufbau=a)
        self.assertIn("#### Geländebruch – R1, Polygon", md)
        self.assertIn("Vom Kreis aus, den das Suchraster R1 fand – nach Bishop F = 1.15 –, beginnt ein Polygonzug "
                      f"durch seine Enden im Gelände und {ECKEN} Punkte auf seinem Bogen", md)
        self.assertIn("Polygonzüge und fand F = ", md)
        self.assertIn("| R1, Polygon | – | – | – | Janbu |", md)

    def test_beim_hoechstwert_ein_hinweis(self):
        p = projekt()
        b = buch(p, raster=True)
        with mock.patch.object(polygonsuche, "HOECHSTENS", 20):
            a, loesung = loesen(p, b)
            bf = loesung.befunde[a.boeschungen[b.kennung].rechnung.id]
            self.assertTrue(bf.raster[0].polygon.suche.angehalten)
            n = bf.raster[0].polygon.suche.gerechnet
            text = f"Die Suche des Suchrasters R1 hielt nach {n} Polygonzügen an, beim Höchstwert"
            self.assertIn(text, als_markdown(loesung, aufbau=a))
            self.assertIn(text, " ".join(m.text for m in bf.zu_teilen if not m.fehler))

    def test_ausgeschaltet(self):
        p = projekt()
        b = buch(p, raster=True)
        b.raster[0].polygon = False
        self.assertEqual(list(urteile(p, b)), ["Geländebruch – P1", "Geländebruch – R1"])
        self.assertIsNone(befund(p, b).raster[0].polygon)

    def test_mindestens_t_min_tief(self):
        p = projekt()
        b = buch(p, raster=True)
        b.raster[0].t_min = 2.5
        r = befund(p, b).raster[0]
        self.assertGreaterEqual(max(l.h for l in r.polygon.polygon.koerper.lamellen), 2.5)

    def test_ein_start_der_nicht_zaehlt(self):
        """
        Reicht der Zug durch den Kreis weniger tief als t_min, sagt die
        Herleitung, warum er nicht zählt -- statt «F = ∞», das heisst, dass
        nichts treibt.
        """
        p = projekt()
        b = buch(p, raster=True)
        r = befund(p, b).raster[0]
        start = koerper(BUCH, r.polygon.suche.start)
        t_min = (max(l.h for l in r.kreis.koerper.lamellen) + max(l.h for l in start.lamellen)) / 2.0
        s = polygonsuche.polygon_suchen(Rechner(BUCH, 0.0, BEMESSUNG), r.kreis.koerper, "R1, Polygon", t_min, ())
        self.assertIsNone(s.F_start)
        self.assertEqual(s.grund_start, f"denn er reicht nicht t_min = {t_min:.2f} m tief")
        b.raster[0].t_min = t_min
        a, loesung = loesen(p, b)
        self.assertIn(f"gleich weit auseinander: er zählt nicht, denn er reicht nicht t\\_min = {t_min:.2f} m tief.",
                      als_markdown(loesung, aufbau=a))

    def test_nicht_in_einem_ausgeschlossenen(self):
        """Der Kreis, den das Raster sonst findet, schliesst aus: das Polygon liegt weniger als zur Hälfte in ihm."""
        p = projekt()
        b = buch(p, raster=True)
        b.gleitkreis((1.03, 9.43), r=9.48, ausschliessen=True)
        bf = befund(p, b)
        [aus] = bf.ausgeschlossen
        self.assertLess(anteil_in(bf.raster[0].polygon.polygon.koerper, aus.koerper), ANTEIL)

    def test_ohne_kreis_ohne_polygon(self):
        """Findet das Raster keinen Kreis, urteilt auch seine Polygonsuche nicht -- rot steht nur das Raster."""
        p = projekt()
        b = buch(p)
        b.suchraster([(0, 60), (10, 70)], r_min=1.0, r_max=2.0)
        self.assertEqual(list(urteile(p, b)), ["Geländebruch – P1"])
        bf = befund(p, b)
        self.assertEqual(bf.raster[0].polygon.grund, "Ohne Kreis aus dem Suchraster R1 sucht es kein Gleitpolygon.")
        self.assertEqual([m.elemente for m in bf.zu_teilen], [("R1",)])

    def test_findet_sie_keines_grau(self):
        """Zählt kein Polygonzug der Suche, sagt es ein grauer Hinweis am Raster; der Kreis urteilt."""
        leer = Polygonsuche(KEIL, None, "denn er schneidet keinen Gleitkörper aus", KEIL, math.inf, 1, zaehlt=False)
        p = projekt()
        b = buch(p, raster=True)
        with mock.patch.object(werk, "polygon_suchen", return_value=leer):
            bf = befund(p, b)
            u = urteile(p, b)
        text = "Vom Kreis aus, den das Suchraster R1 fand, fand die Suche kein Gleitpolygon, das zählt."
        self.assertEqual([(m.text, m.fehler) for m in bf.zu_teilen], [(text, False)])
        self.assertEqual(list(u), ["Geländebruch – P1", "Geländebruch – R1"])

    def test_die_zeichnung(self):
        p = projekt()
        [r] = zeichnung(p, buch(p, raster=True))["raster"]
        self.assertEqual(r["polygon"]["name"], "R1, Polygon")
        self.assertIsNone(r["polygon"]["mitte"])
        self.assertEqual(len(r["polygon"]["linie"]), ECKEN + 2)

    def test_der_hang_des_beispiels(self):
        """Im geschichteten Hang gleitet das gefundene Polygon tiefer im Ton als der Kreis: F = 1.19 statt 1.49."""
        p = projekt()
        boeschungen(p)
        u = urteile(p, p.boeschungen[0])
        self.assertAlmostEqual(u["Geländebruch – R1, Polygon"].erfuellungsgrad.si, 1.19, delta=0.005)
        self.assertAlmostEqual(u["Geländebruch – P1"].erfuellungsgrad.si, 1.765, delta=0.001)
        self.assertNotIn("Geländebruch – R1, Polygon", urteile(p, p.boeschungen[1]))


if __name__ == "__main__":
    unittest.main()
