"""
Die Böschung, Schritt 15b: ein Gleitkreis von Hand -- sein Gleitkörper in
Lamellen, F nach Bishop und nach Fellenius, der Nachweis des Geländebruchs
nach SIA 267 und was die Oberfläche davon bekommt.

Die Zahlen des Buchs stammen aus Beispiel 17.12 («Bodenmechanik und
Grundbau», 8. Auflage): ein Hang 5 m hoch und 1 : 1.6 geneigt, φ'_k = 21°,
c'_k = 8 kPa, γ = 19 kN/m³, der Kreis um (4, 7) mit R = 8.07 m vom Fuss aus.
"""

import math
import unittest
from unittest import mock

from opencivil.bericht.markdown import als_markdown
from opencivil.boeschung import lamellen
from opencivil.boeschung.lamellen import (
    KEIN_SCHNITT, MEHRFACH, OFFEN, RAND, Gleitkoerper, Lamelle, gleitkoerper,
)
from opencivil.boeschung.modell import Boden, Boeschung, Gleitkreis, Linie, Schicht
from opencivil.boeschung.verfahren import (
    CHARAKTERISTISCH, GENAUIGKEIT, TEILER_MIN, Lamellenverfahren, Teilfaktoren, begrenzte, ohne_reibung,
    sicherheit, treibend,
)
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt import Projekt
from opencivil.projekt.aufbau.boeschung import OHNE_KREIS
from opencivil.projekt.beispiele_boeschung import boeschungen
from opencivil.web import dienst, katalogdaten
from opencivil.web.boeschungsdaten import BOGENSTUECKE
from tests.boeden import boeschungsschicht

BISHOP, FELLENIUS = Lamellenverfahren.BISHOP, Lamellenverfahren.FELLENIUS

#: Die Partialfaktoren des Typs 3 nach SIA 267, Tabelle 1: tan φ' durch 1.2, c' und s_u durch 1.5.
BEMESSUNG = Teilfaktoren(1.2, 1.5, 1.5)

BODEN = Boden(19.0, 20.0, phi_k=21.0, c_k=8.0)
GELAENDE = ((-5, 0), (0, 0), (8, 5), (20, 5))
BUCH = Boeschung((Schicht(Linie("S1", GELAENDE), BODEN),))
KREIS = Gleitkreis("G1", (4, 7), 8.07)


def koerper(b, kreis, gamma_w=0.0):
    """Der Gleitkörper eines Kreises, der einen schneidet."""
    k = gleitkoerper(b, kreis, gamma_w)
    if not isinstance(k, Gleitkoerper):
        raise AssertionError(f"Der Kreis {kreis} {k}.")
    return k


def F(k, verfahren, f=CHARAKTERISTISCH):
    """Die Sicherheit des Gleitkörpers ``k`` nach ``verfahren``."""
    return sicherheit(k, verfahren, f).F


def buch(p, **felder):
    """Der Hang des Buchs als Böschung im Projekt ``p``, mit dem Kreis des Beispiels."""
    b = p.boeschung("Buch 17.12", **felder)
    boeschungsschicht(p, b, GELAENDE, gamma=19.0, gamma_g=20.0, phi_k=21.0, c_k=8.0)
    b.gleitkreis(KREIS.mitte, r=KREIS.r)
    return b


def projekt():
    """Ein Projekt mit Wasser: das braucht eine Böschung, sobald sie einen Grundwasserspiegel hat."""
    p = Projekt(name="Probe")
    p.fluessigkeit()
    return p


def rechnen(p, b):
    """Aufbau und Lösung der Böschung ``b``, mit Herleitung."""
    a = p.aufbauen()
    return a, a.werk.loese(*a.materialziele(), *a.ziele_von(b.kennung))


def befund(p, b):
    a, loesung = rechnen(p, b)
    return loesung.befunde[a.boeschungen[b.kennung].rechnung.id]


def urteile(p, b):
    """Je Urteil der Böschung, nach seinem Namen: «Geländebruch – G1»."""
    return {u.name: u for u in rechnen(p, b)[1].urteile}


def zeichnung(p, b):
    """Was die Anfrage `zeichnung` der Oberfläche zu einer Böschung gibt."""
    return dienst.ANFRAGEN["zeichnung"]({"projekt": p.als_dict(), "kennung": b.kennung})["zeichnung"]


class TestGleitkoerper(unittest.TestCase):
    """Wo ein Kreis den Boden schneidet, in welche Richtung der Körper rutscht, und seine Lamellen."""

    def test_der_kreis_des_buchs(self):
        """Er tritt am Fuss aus und oben auf der Krone ein; der Hang steigt nach rechts, er rutscht nach links."""
        k = koerper(BUCH, KREIS)
        self.assertAlmostEqual(k.ein[0], 4 - math.sqrt(8.07 ** 2 - 49), places=9)
        self.assertAlmostEqual(k.ein[1], 0.0, places=9)
        self.assertAlmostEqual(k.aus[0], 4 + math.sqrt(8.07 ** 2 - 4), places=9)
        self.assertAlmostEqual(k.aus[1], 5.0, places=9)
        self.assertEqual(k.richtung, -1)

    def test_die_lamellen_fuellen_den_koerper(self):
        """Keine breiter als ein Zwanzigstel, eine Grenze an der Krone, G aus der Höhe in der Mitte."""
        k = koerper(BUCH, KREIS)
        breite = k.aus[0] - k.ein[0]
        self.assertGreaterEqual(len(k.lamellen), 20)
        self.assertAlmostEqual(sum(l.b for l in k.lamellen), breite, places=9)
        self.assertTrue(all(l.b <= breite / 20 + 1e-9 for l in k.lamellen))
        self.assertTrue(any(abs(l.x - l.b / 2 - 8.0) < 1e-9 for l in k.lamellen))
        for l in k.lamellen:
            self.assertAlmostEqual(l.h, BUCH.gelaende(l.x) - KREIS.hoehe(l.x), places=9)
            self.assertAlmostEqual(l.G, 19.0 * l.h * l.b, places=9)
            self.assertEqual((l.V, l.u), (0.0, 0.0))

    def test_gespiegelt_dasselbe(self):
        """
        Derselbe Hang nach links fallend: dieselbe Sicherheit, der Körper
        rutscht nach rechts -- auch nach Janbu, das jeden Gleitkörper rechnet.
        """
        b = Boeschung((Schicht(Linie("S1", tuple((-x, y) for x, y in reversed(GELAENDE))), BODEN),))
        k = koerper(b, Gleitkreis("G1", (-4, 7), 8.07))
        self.assertEqual(k.richtung, 1)
        for verfahren in Lamellenverfahren:
            self.assertAlmostEqual(treibend(k, verfahren), treibend(koerper(BUCH, KREIS), verfahren), places=9)
            self.assertAlmostEqual(F(k, verfahren), F(koerper(BUCH, KREIS), verfahren), places=9)

    def test_kreise_ohne_gleitkoerper(self):
        """Zu hoch, zu tief, über den Rand hinaus -- und durch eine Mulde zweimal."""
        mulde = Boeschung((Schicht(Linie("S1", ((-10, 5), (-2, 5), (0, 0), (2, 5), (10, 5))), BODEN),))
        for b, mitte, r, grund in ((BUCH, (4, 20), 3, KEIN_SCHNITT), (BUCH, (4, -3), 3, OFFEN),
                                   (BUCH, (4, 1), 8, OFFEN), (BUCH, (-4, 7), 12, RAND),
                                   (mulde, (0, 6), 3, MEHRFACH)):
            with self.subTest(mitte=mitte, r=r):
                self.assertEqual(gleitkoerper(b, Gleitkreis("G", mitte, r)), grund)


class TestVerfahren(unittest.TestCase):
    """Fellenius und Bishop am Beispiel des Buchs, undrainiert, unter Wasser und an ihren Grenzen."""

    def test_fellenius_wie_im_buch(self):
        """
        Das Buch findet F = 1.66 mit gerundeten Summen. Mit mehr Lamellen
        nähert sich F 1.650.
        """
        self.assertAlmostEqual(F(koerper(BUCH, KREIS), FELLENIUS), 1.66, delta=0.02)
        with mock.patch.object(lamellen, "LAMELLEN", 200):
            self.assertAlmostEqual(F(koerper(BUCH, KREIS), FELLENIUS), 1.650, delta=0.002)

    def test_bishop_genuegt_seiner_gleichung(self):
        """
        Bishops F steht auf beiden Seiten seiner Gleichung: mit den m_α
        des letzten Schritts ist Σ R_i / E wieder F. Grösser als nach
        Fellenius, wie meist -- 1.831, mit mehr Lamellen 1.833.
        """
        k = koerper(BUCH, KREIS)
        s = sicherheit(k, BISHOP, CHARAKTERISTISCH)
        self.assertTrue(s.gefunden)
        self.assertAlmostEqual(sum(a.R for a in s.anteile) / s.E, s.F, delta=GENAUIGKEIT)
        self.assertAlmostEqual(s.F, 1.831, delta=0.001)
        self.assertGreater(s.F, F(k, FELLENIUS))
        with mock.patch.object(lamellen, "LAMELLEN", 200):
            self.assertAlmostEqual(F(koerper(BUCH, KREIS), BISHOP), 1.833, delta=0.001)

    def test_mit_bemessungswerten(self):
        """Die Festigkeit geteilt, das Gewicht nicht: E bleibt, F wird kleiner."""
        k = koerper(BUCH, KREIS)
        self.assertAlmostEqual(sicherheit(k, BISHOP, BEMESSUNG).E, 221.07, delta=0.01)
        self.assertAlmostEqual(F(k, BISHOP, BEMESSUNG), 1.438, delta=0.001)
        self.assertAlmostEqual(F(k, FELLENIUS, BEMESSUNG), 1.281, delta=0.001)

    def test_undrainiert_beide_gleich(self):
        """
        Mit φ = 0 ist m_α = cos α: Bishop rechnet wie Fellenius. Beide
        treffen das Integral über den Bogen, F = s_u · R² · θ / M, auf 1 %.
        """
        b = Boeschung((Schicht(Linie("S1", ((-10, 0), (0, 0), (10, 10), (30, 10))),
                               Boden(20.0, 20.0, Verhalten.UNDRAINIERT, s_u=50.0)),))
        kreis = Gleitkreis("G", (3, 14), 15)
        k = koerper(b, kreis)
        self.assertAlmostEqual(F(k, BISHOP), F(k, FELLENIUS), places=9)
        (xa, _), (xb, _), (xm, _) = k.ein, k.aus, kreis.mitte
        n = 4000
        dx = (xb - xa) / n
        moment = sum(20.0 * (b.gelaende(x) - kreis.hoehe(x)) * (x - xm) * dx
                     for x in (xa + (i + 0.5) * dx for i in range(n)))
        winkel = abs(math.acos((xb - xm) / 15) - math.acos((xa - xm) / 15))
        self.assertAlmostEqual(F(k, BISHOP) / (50.0 * 15 ** 2 * winkel / abs(moment)), 1.0, delta=0.01)

    def test_unter_wasser_wie_mit_auftrieb(self):
        """
        Ganz unter Wasser rechnet Bishop wie mit der Raumlast unter Auftrieb,
        γ' = γ_g − γ_w, ohne Wasser: der Porenwasserdruck auf den Kreis geht
        durch den Mittelpunkt, und das Wasser über dem Gelände und an den
        Enden hält sich die Waage.
        """
        nass = Boeschung((Schicht(Linie("S1", GELAENDE), BODEN),), (Linie("W1", ((-5, 12), (20, 12))),))
        trocken = Boeschung((Schicht(Linie("S1", GELAENDE), Boden(10.0, 20.0, phi_k=21.0, c_k=8.0)),))
        k = koerper(nass, KREIS, 10.0)
        self.assertEqual(len(k.wasserdruecke), 2)
        self.assertAlmostEqual(F(k, BISHOP) / F(koerper(trocken, KREIS), BISHOP), 1.0, delta=0.01)

    def test_fellenius_unter_wasser_ohne_reibung(self):
        """
        Fellenius zieht u · Δl von (G + V) · cos α ab: an steilen Lamellen
        unter Wasser bleibt nichts, und dort gilt keine Reibung. Bishop zieht
        u · Δx von G + V ab -- das bleibt positiv.
        """
        nass = Boeschung((Schicht(Linie("S1", GELAENDE), BODEN),), (Linie("W1", ((-5, 12), (20, 12))),))
        k = koerper(nass, KREIS, 10.0)
        self.assertTrue(ohne_reibung(sicherheit(k, FELLENIUS, CHARAKTERISTISCH)))
        self.assertEqual(ohne_reibung(sicherheit(k, BISHOP, CHARAKTERISTISCH)), [])

    def test_m_alpha_begrenzt(self):
        """
        Wo die Gleitfläche steil ansteigt, fiele m_α unter null: es zählt
        mindestens mit 0.2.
        """
        schicht = Schicht(Linie("S1", ((0, 0), (10, 0))), Boden(20.0, 20.0, phi_k=35.0))
        treibt = Lamelle(0.0, 1.0, -1.0, 20.0, math.radians(40), 400.0, 0.0, 0.0, schicht)
        steil = Lamelle(2.0, 1.0, -1.0, 1.0, math.radians(-75), 20.0, 0.0, 0.0, schicht)
        k = Gleitkoerper(Gleitkreis("G", (0, 5), 5), (treibt, steil), -1, (0, 0), (3, 0))
        s = sicherheit(k, BISHOP, CHARAKTERISTISCH)
        self.assertEqual(begrenzte(s), [2])
        self.assertEqual(s.anteile[1].teiler, TEILER_MIN)
        self.assertLess(math.cos(steil.alpha) + math.sin(steil.alpha) * math.tan(math.radians(35)) / s.F,
                        TEILER_MIN)


class TestNachweis(unittest.TestCase):
    """Der Geländebruch im Projekt: je Gleitkreis E_d ≤ R_d, R_d / E_d = F(X_d) / γ_R."""

    def test_der_hang_des_beispiels(self):
        p = projekt()
        boeschungen(p)
        b = p.boeschungen[0]
        self.assertAlmostEqual(urteile(p, b)["Geländebruch – G1"].erfuellungsgrad.si, 1.687, delta=0.001)
        a, loesung = rechnen(p, b)
        md = als_markdown(loesung, aufbau=a)
        self.assertIn("**Lamellen von G1, Bishop**", md)
        self.assertIn("Der Gleitkörper reicht von x = 4.54 bis 23.50 m und rutscht nach rechts; 23 Lamellen.", md)
        self.assertIn("Bishop beginnt mit F = 1.4466 nach Fellenius", md)
        self.assertIn("Zur Auskunft: mit charakteristischen Werten der Festigkeit F = 2.25 (Bishop); "
                      "mit Bemessungswerten nach Fellenius F = 1.45.", md)
        self.assertIn("| G1 | 16.00 | 15.00 | 12.50 | Bishop | 1.69 | 1.45 | 2.25 |", md)

    def test_das_beispiel_des_buchs(self):
        """Nach Fellenius: zur Auskunft F = 1.64 mit charakteristischen Werten -- im Buch 1.66."""
        p = projekt()
        boeschungen(p)
        a, loesung = rechnen(p, p.boeschungen[1])
        self.assertIn("Zur Auskunft: mit charakteristischen Werten der Festigkeit F = 1.64 (Fellenius); "
                      "mit Bemessungswerten nach Bishop F = 1.44.", als_markdown(loesung, aufbau=a))

    def test_gamma_R_teilt_f(self):
        """γ_R = 1.5: der Erfüllungsgrad ist F(X_d) / 1.5 -- 1.438 / 1.5 < 1."""
        p = projekt()
        b = buch(p, gamma_R=1.5)
        u = urteile(p, b)["Geländebruch – G1"]
        self.assertAlmostEqual(u.erfuellungsgrad.si, F(koerper(BUCH, KREIS), BISHOP, BEMESSUNG) / 1.5, places=6)
        self.assertEqual(u.stand, "verfehlt")

    def test_nach_fellenius(self):
        p = projekt()
        b = buch(p, verfahren="fellenius")
        self.assertAlmostEqual(urteile(p, b)["Geländebruch – G1"].erfuellungsgrad.si,
                               F(koerper(BUCH, KREIS), FELLENIUS, BEMESSUNG), places=6)

    def test_ein_kreis_ohne_gleitkoerper_urteilt_nicht(self):
        """Er steht rot an sich selbst; massgebend ist der andere."""
        p = projekt()
        b = buch(p)
        b.gleitkreis((4, 20), r=3)
        self.assertEqual(list(urteile(p, b)), ["Geländebruch – G1"])
        self.assertEqual([(m.text, m.elemente, m.fehler) for m in befund(p, b).zu_teilen],
                         [("Der Gleitkreis G2 schneidet das Gelände nicht.", ("G2",), True)])

    def test_im_bericht_nur_bei_seinem_nachweis(self):
        """
        Rot und nur einmal, bei seinem Nachweis -- bis 2026-12-03 stand er
        rot bei den Eingaben und noch einmal grau beim Nachweis.
        """
        p = projekt()
        b = buch(p)
        b.gleitkreis((4, 20), r=3)
        a = p.aufbauen()
        md = als_markdown(a.werk.loese(*a.materialziele(), *a.ziele_von(b.kennung)), aufbau=a)
        satz = "Der Gleitkreis G2 schneidet das Gelände nicht."
        self.assertEqual(md.count(satz), 1)
        self.assertGreater(md.index(satz), md.index("#### Geländebruch – G2"))
        self.assertIn(f"> **Warnung:** {satz}", md)

    def test_nur_kreise_ohne_gleitkoerper(self):
        """Schneidet keiner einen Gleitkörper, sagt der Nachweis warum -- und urteilt nicht."""
        p = projekt()
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, GELAENDE)
        b.gleitkreis((4, 20), r=3)
        u = urteile(p, b)["Geländebruch – G1"]
        self.assertEqual(u.stand, "offen")
        self.assertEqual(u.begruendung, "Der Gleitkreis G1 schneidet das Gelände nicht.")

    def test_ohne_einwirkung(self):
        """Ebenes Gelände, der Kreis in der Mitte: nichts treibt."""
        p = projekt()
        b = p.boeschung("Eben")
        boeschungsschicht(p, b, [(-10, 0), (10, 0)])
        b.gleitkreis((0, 3), r=5)
        u = urteile(p, b)["Geländebruch – G1"]
        self.assertEqual(u.begruendung, "Keine Einwirkung → kein Nachweis.")
        self.assertNotEqual(u.stand, "verfehlt")

    def test_ohne_kreis_kein_nachweis(self):
        p = projekt()
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, GELAENDE)
        a, loesung = rechnen(p, b)
        self.assertIn(OHNE_KREIS, a.teile[b.kennung].ohne_nachweis)
        self.assertIn(f"Böschung 'Hang': {OHNE_KREIS} → kein Nachweis.", als_markdown(loesung, aufbau=a))

    def test_eine_schicht_nicht_schwerer_als_wasser(self):
        """Unter dem Spiegel trüge sie nichts: rot, und die Böschung rechnet nicht."""
        p = projekt()
        b = p.boeschung("Hang")
        boeschungsschicht(p, b, GELAENDE, gamma=10.0, gamma_g=10.0)
        b.grundwasserspiegel([(-5, 1), (20, 1)])
        b.gleitkreis(KREIS.mitte, r=KREIS.r)
        bf = befund(p, b)
        self.assertFalse(bf.bereit)
        self.assertEqual([(m.text, m.fehler) for m in bf.meldungen], [(
            "Die Schicht S1 ist gesättigt mit γ_g = 10.0 kN/m³ nicht schwerer als das Wasser mit "
            "γ_w = 10.0 kN/m³ – unter dem Grundwasserspiegel trüge sie nichts.", True)])

    def test_ein_kreis_auf_einen_knoten_der_fehlt(self):
        p = projekt()
        b = buch(p)
        b.gleitkreise[0].knoten = "K99"
        self.assertEqual([m.text for m in befund(p, b).meldungen],
                         ["G1 zeigt auf K99 – einen solchen Knoten gibt es nicht."])


class TestDieZeichnung(unittest.TestCase):
    """Was die Oberfläche je Gleitkreis zeichnet: Bogen, Lamellen, F und Urteil."""

    def test_der_kreis_des_beispiels(self):
        p = projekt()
        boeschungen(p)
        k = zeichnung(p, p.boeschungen[0])["koerper"][0]
        self.assertEqual((k["name"], k["mitte"], k["r"]), ("G1", [16, 15], 12.5))
        self.assertEqual(len(k["linie"]), BOGENSTUECKE + 1)
        self.assertTrue(all(abs(math.hypot(x - 16, y - 15) - 12.5) < 1e-9 for x, y in k["linie"]))
        self.assertAlmostEqual(k["linie"][0][0], 4.54, delta=0.01)
        self.assertAlmostEqual(k["linie"][-1][0], 23.50, delta=0.01)
        self.assertEqual(len(k["lamellen"]), 22)
        self.assertTrue(all(unten < oben for _, unten, oben in k["lamellen"]))
        self.assertAlmostEqual(befund(p, p.boeschungen[0]).kreise[0].bemessung.F, 1.687, delta=0.001)
        self.assertEqual((k["wert"], k["zustand"], k["text"]), (
            "F = 1.69", "erfuellt",
            "F = 1.69 mit den Bemessungswerten der Festigkeit, Erfüllungsgrad F / γ_R = 1.69 – erfüllt."))

    def test_ohne_gleitkoerper_nur_die_meldung(self):
        p = projekt()
        b = buch(p)
        b.gleitkreis((4, 20), r=3)
        u = zeichnung(p, b)
        self.assertEqual([k["name"] for k in u["koerper"]], ["G1"])
        self.assertEqual([(m["elemente"], m["fehler"]) for m in u["meldungen"]], [(["G2"], True)])

    def test_ohne_einwirkung_kein_f(self):
        p = projekt()
        b = p.boeschung("Eben")
        boeschungsschicht(p, b, [(-10, 0), (10, 0)])
        b.gleitkreis((0, 3), r=5)
        [k] = zeichnung(p, b)["koerper"]
        self.assertEqual((k["wert"], k["zustand"], k["text"]),
                         ("keine Einwirkung", "ohne", "Keine Einwirkung → kein Nachweis."))

    def test_der_katalog(self):
        k = katalogdaten.katalog()
        self.assertEqual([v["wert"] for v in k["boeschung"]["verfahren"]], ["bishop", "fellenius"])
        nachweis, erdbeben = k["vorgaben"]["boeschung"]
        # Der unendlich lange Hang hat keine Lasten: γ_Q und ψ_2 nur gezeichnet.
        self.assertEqual(nachweis["nach"], ["art"])
        self.assertEqual([f["feld"] for f in nachweis["felder"]["beliebig"]],
                         ["gamma_phi", "gamma_c", "gamma_cu", "gamma_Q", "gamma_R"])
        self.assertEqual([f["feld"] for f in nachweis["felder"]["unendlich"]],
                         ["gamma_phi", "gamma_c", "gamma_cu", "gamma_R"])
        self.assertEqual(erdbeben["nach"], ["erdbeben", "art"])
        self.assertEqual(erdbeben["felder"]["ohne|beliebig"], [])
        self.assertEqual([f["feld"] for f in erdbeben["felder"]["mit|beliebig"]], ["q_h", "psi_2"])
        self.assertEqual([f["feld"] for f in erdbeben["felder"]["mit|unendlich"]], ["q_h"])
        self.assertEqual(k["vorlagen"]["gleitkreis"]["r"], 10.0)


if __name__ == "__main__":
    unittest.main()
