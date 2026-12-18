"""
tests/test_boeschung_halt.py -- Lasten, Wände und Anker einer Böschung (Schritt 15e).

Gegen Handrechnungen: was ein Anker einem Gleitkreis hält (SIA 267:2013,
Gl. (58) bis (60), 10.5.4.2), was eine Wand als Dübel hält -- mit langem
Fuss ein Gelenk, S = √(2 · p · M), kurz als Ganzes gedreht, S = (√2 − 1) · p · L
--, F = Σ R_i / (E − ΔR_d) nach Fellenius und der Lastfall ohne die
veränderlichen Lasten. Dazu die Meldungen an den Teilen, die Herleitung und
die Zeichnung.
"""

import math
import unittest
from dataclasses import replace

from opencivil.bericht.markdown import als_markdown
from opencivil.boeschung.halt import Halt, anker
from opencivil.boeschung.lamellen import Gleitkoerper, gleitkoerper
from opencivil.boeschung.modell import (
    Anker, Boden, Boeschung, Gleitkreis, Last, Lastart, Linie, Schicht, Wand, Wandwiderstand,
)
from opencivil.boeschung.pruefen import teile_pruefen
from opencivil.boeschung.rechner import Rechner
from opencivil.boeschung.verfahren import Lamellenverfahren, Teilfaktoren, sicherheit
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.projekt import Projekt
from opencivil.projekt.beispiele_boeschung import boeschungen
from opencivil.web import dienst
from opencivil.web.boeschungsdaten import katalog
from tests.boeden import boeschungsschicht

BISHOP, FELLENIUS, JANBU = Lamellenverfahren.BISHOP, Lamellenverfahren.FELLENIUS, Lamellenverfahren.JANBU

#: Die Partialfaktoren des Typs 3 nach SIA 267, Tabelle 1, und γ_Q = 1.3.
BEMESSUNG = Teilfaktoren(1.2, 1.5, 1.5, 1.3)

#: Ebenes Gelände, drainiert mit φ' = 30°, und ein Kreis um (5; 10) mit R = 12 m: er tritt bei
#: x = 5 ∓ √(144 − 100) aus.
EBEN = Boeschung((Schicht(Linie("S1", ((-10, 0), (20, 0))), Boden(20.0, 21.0, phi_k=30.0)),))
KREIS = Gleitkreis("G1", (5, 10), 12.0)

#: Ebenes Gelände, undrainiert mit s_u = 35 kPa: unter σ_v = 2 · s_u ist e_a = σ_v − 2 · s_u ≥ 0,
#: p_d = (e_p − e_a) / γ_M = 4 · s_u / 1.4 = 100 kN/m je m Wand, gleichförmig. Der Kreis um
#: (0; 2) mit R = 8 m kreuzt eine Wand bei x = 0 in y = −6 m, wo σ_v = 120 kPa ist.
TON = Boeschung((Schicht(Linie("S1", ((-20, 0), (20, 0))),
                         Boden(20.0, 21.0, verhalten=Verhalten.UNDRAINIERT, s_u=35.0)),))
TONKREIS = Gleitkreis("G1", (0, 2), 8.0)

#: Der Hang des Buchs (Beispiel 17.12) und sein Kreis: der Körper rutscht nach links.
GELAENDE = ((-5, 0), (0, 0), (8, 5), (20, 5))
BUCH = Boeschung((Schicht(Linie("S1", GELAENDE), Boden(19.0, 20.0, phi_k=21.0, c_k=8.0)),))
BUCHKREIS = Gleitkreis("G1", (4, 7), 8.07)


def koerper(b, flaeche):
    """Der Gleitkörper, den die Fläche schneidet."""
    k = gleitkoerper(b, flaeche, 0.0)
    if not isinstance(k, Gleitkoerper):
        raise AssertionError(f"Die Fläche {flaeche} {k}.")
    return k


def ein_anker(kopf=(2, 0), ende=(12, -5), **felder):
    """Ein Anker mit P_0 = 300 kN, γ_A = 1.0, R_k = 600 kN, γ_M = 1.35, s = 2 m und l_v = 5 m."""
    werte = {"P_0": 300.0, "gamma_A": 1.0, "R_k": 600.0, "gamma_M": 1.35, "abstand": 2.0, "l_v": 5.0, **felder}
    return Anker("A1", kopf, ende, **werte)


class TestAnker(unittest.TestCase):
    """Der Anker von (2; 0) nach (12; −5) im Kreis um (5; 10), R = 12 m."""

    #: Seine Richtung und wo der Kreis ihn kreuzt: c² + 2 · ((P − M) · d) · c + |P − M|² − R² = 0.
    D = (10 / math.sqrt(125), -5 / math.sqrt(125))
    HALB = -3 * D[0] - 10 * D[1]
    C = -HALB + math.sqrt(HALB ** 2 + 35.0)

    def moment(self, T):
        """Das Moment der Kraft T · d am Kopf um den Mittelpunkt, durch R, positiv im Gegenuhrzeigersinn."""
        kx, ky = T * self.D[0], T * self.D[1]
        return ((2 - 5) * ky - (0 - 10) * kx) / 12.0

    def test_vor_dem_verankerungskoerper_zaehlt_die_ganze_kraft(self):
        """R_d = γ_A · P_0 = 300 kN, je Meter 150 kN/m; c = 4.39 m < 11.18 − 5 m: ganz."""
        k = koerper(EBEN, KREIS)
        self.assertAlmostEqual(self.C, 4.392, places=3)
        for richtung in (1, -1):
            h = anker(replace(k, richtung=richtung), ein_anker())
            self.assertEqual(h.grund, "")
            self.assertAlmostEqual(h.c, self.C, places=9)
            self.assertEqual(h.anteil, 1.0)
            self.assertAlmostEqual(h.T, 150.0, places=9)
            # Rutscht der Körper nach links, dreht er im Uhrzeigersinn, und der Anker hält mit
            # 0.857 · T; nach rechts treibt er ihn ebenso stark.
            self.assertAlmostEqual(h.delta_R, -richtung * self.moment(150.0), places=9)
        self.assertAlmostEqual(anker(replace(k, richtung=-1), ein_anker()).delta_R, 128.574, places=3)

    def test_im_verankerungskoerper_linear_weniger(self):
        """l_v = 8 m: frei sind nur 3.18 m, c liegt im Verankerungskörper -- (L − c) / l_v zählt."""
        h = anker(replace(koerper(EBEN, KREIS), richtung=-1), ein_anker(l_v=8.0))
        anteil = (math.sqrt(125) - self.C) / 8.0
        self.assertAlmostEqual(h.anteil, anteil, places=9)
        self.assertAlmostEqual(h.T, 150.0 * anteil, places=9)
        self.assertAlmostEqual(h.delta_R, self.moment(150.0 * anteil), places=9)

    def test_ganz_im_gleitkoerper_haelt_er_nichts(self):
        """Ein Anker, kürzer als c, endet im Gleitkörper."""
        h = anker(koerper(EBEN, KREIS), ein_anker(ende=(4, -1), l_v=1.0))
        self.assertEqual((h.grund, h.delta_R), ("er liegt ganz im Gleitkörper", 0.0))

    def test_ein_kopf_neben_dem_gleitkoerper_haelt_nichts(self):
        """Der Körper reicht bis x = 11.63 m; ein Kopf bei x = 15 m liegt nicht an ihm."""
        h = anker(koerper(EBEN, KREIS), ein_anker(kopf=(15, 0), ende=(25, -5), l_v=1.0))
        self.assertEqual((h.grund, h.delta_R), ("sein Kopf liegt nicht am Gleitkörper", 0.0))

    def test_staerker_festgesetzt_als_er_traegt(self):
        """γ_A · P_0 = 1.1 · 500 = 550 kN > R_k / γ_M = 444.4 kN: Gl. (60) verletzt, er zählt mit 444.4 kN."""
        a = ein_anker(P_0=500.0, gamma_A=1.1)
        self.assertTrue(a.ueberlastet)
        self.assertAlmostEqual(a.R_d, 600.0 / 1.35, places=9)
        self.assertAlmostEqual(anker(koerper(EBEN, KREIS), a).T, 600.0 / 1.35 / 2.0, places=9)
        b, meldungen = teile_pruefen(replace(EBEN, anker=(a,)))
        self.assertEqual(b.anker, (a,))
        self.assertEqual([m.text for m in meldungen], [
            "Der Anker A1 ist stärker festgesetzt, als er trägt: γ_A · P_0 = 550.0 kN ist mehr als "
            "R_k / γ_M = 444.4 kN (SIA 267:2013, Gl. (60)). Er zählt mit R_k / γ_M."])


class TestWand(unittest.TestCase):
    """Eine Wand bei x = 0 im Ton: der Kreis kreuzt sie 6 m tief, p_d = 100 kN/m darunter."""

    def halt(self, **felder):
        """Was die Wand vom Kopf (0; 0) bis zum Fuss (0; −12 m) dem Gleitkörper hält."""
        werte = {"fuss": (0, -12), "M_Rd": 200.0, "V_Rd": 500.0, **felder}
        return Halt(TON, 0.0).wand(koerper(TON, TONKREIS), Wand("W1", (0, 0), **werte))

    def test_mit_langem_fuss_ein_gelenk(self):
        """S = √(2 · p · M) = √(2 · 100 · 200) = 200 kN/m, das Gelenk S / p = 2 m unter der Gleitfläche."""
        h = self.halt()
        self.assertEqual(h.kreuzung, (0.0, -6.0))
        self.assertAlmostEqual(h.einbindung, 6.0, places=9)
        self.assertAlmostEqual(h.delta_R, 200.0, places=6)
        self.assertEqual(h.duebel.art, "knickt in einem Gelenk 2.00 m unter der Gleitfläche")

    def test_hoechstens_ihr_querkraftwiderstand(self):
        """V_Rd = 150 kN/m < S_d = 200 kN/m: der kleinere zählt (5.3.5.8)."""
        self.assertEqual(self.halt(V_Rd=150.0).delta_R, 150.0)

    def test_kurz_dreht_sie_sich_als_ganzes(self):
        """1 m unter der Gleitfläche: S = (√2 − 1) · p · L = 41.4 kN/m, um einen Punkt L / √2 tief."""
        h = self.halt(fuss=(0, -7))
        self.assertAlmostEqual(h.delta_R, (math.sqrt(2.0) - 1.0) * 100.0, delta=0.01)
        self.assertEqual(h.duebel.art, "dreht sich unter der Gleitfläche als Ganzes, um einen Punkt 0.70 m unter ihr")

    def test_von_hand(self):
        """Von Hand hält sie R_d, ohne Dübel."""
        h = self.halt(widerstand=Wandwiderstand.VON_HAND, R_d=80.0)
        self.assertEqual((h.delta_R, h.duebel), (80.0, None))

    def test_ueber_der_gleitflaeche_haelt_sie_nichts(self):
        """Ihr Fuss 5 m tief, die Gleitfläche 6 m: sie kreuzt sie nicht."""
        h = self.halt(fuss=(0, -5))
        self.assertEqual((h.grund, h.delta_R), ("die Gleitfläche kreuzt sie nicht", 0.0))


class TestNachweis(unittest.TestCase):
    """Wie Wände, Anker und Lasten in F eingehen."""

    def test_fellenius_zieht_den_halt_vom_treiben_ab(self):
        """Eine Wand von Hand mit 50 kN/m: F = Σ R_i / (E − 50) -- R_i hängt bei Fellenius nicht von F ab."""
        k = koerper(BUCH, BUCHKREIS)
        wand = Wand("W1", (2, 1.25), (2, -6), widerstand=Wandwiderstand.VON_HAND, R_d=50.0)
        ohne = sicherheit(k, FELLENIUS, BEMESSUNG)
        mit = Rechner(replace(BUCH, waende=(wand,)), 0.0, BEMESSUNG).sicherheit(k, FELLENIUS)
        self.assertEqual(mit.halt, 50.0)
        self.assertAlmostEqual(mit.F, ohne.R / (ohne.E - 50.0), places=9)
        self.assertGreater(Rechner(replace(BUCH, waende=(wand,)), 0.0, BEMESSUNG).sicherheit(k, BISHOP).F,
                          sicherheit(k, BISHOP, BEMESSUNG).F)

    def test_halten_sie_allein_ist_f_unbeschraenkt(self):
        """ΔR_d = 500 kN/m ist mehr, als den Körper treibt: F = ∞, ohne Schritte."""
        wand = Wand("W1", (2, 1.25), (2, -6), widerstand=Wandwiderstand.VON_HAND, R_d=500.0)
        s = Rechner(replace(BUCH, waende=(wand,)), 0.0, BEMESSUNG).sicherheit(koerper(BUCH, BUCHKREIS), BISHOP)
        self.assertTrue(s.gehalten)
        self.assertEqual((s.F, s.schritte), (math.inf, ()))

    def test_eine_veraenderliche_last_am_fuss_zaehlt_ohne_sie(self):
        """Links vom Mittelpunkt hält eine Last den Körper, der nach links rutscht: ohne sie ist er ungünstiger."""
        k = koerper(BUCH, BUCHKREIS)
        b = replace(BUCH, lasten=(Last("L1", 0.0, 3.0, 30.0),))
        r = Rechner(b, 0.0, BEMESSUNG)
        mit, ohne = r.lastfaelle(r.koerper(BUCHKREIS), BISHOP)
        self.assertEqual((mit.faktoren.gamma_Q, ohne.faktoren.gamma_Q), (1.3, 0.0))
        self.assertLess(ohne.F, mit.F)
        # Ohne sie wie ohne Last -- bis auf die Lamellen, die an ihren Enden neu geteilt sind.
        self.assertAlmostEqual(ohne.F, sicherheit(k, BISHOP, BEMESSUNG).F, delta=0.001)
        s = r.sicherheit(r.koerper(BUCHKREIS), BISHOP)
        self.assertEqual((s.F, s.faktoren), (ohne.F, ohne.faktoren))

    def test_auf_der_krone_zaehlt_sie_mit_gamma_q(self):
        """Rechts vom Mittelpunkt treibt sie: der Fall mit ihr, 1.3-fach, ist ungünstiger."""
        b = replace(BUCH, lasten=(Last("L1", 10.0, 16.0, 20.0),))
        r = Rechner(b, 0.0, BEMESSUNG)
        s = r.sicherheit(r.koerper(BUCHKREIS), BISHOP)
        self.assertEqual(s.faktoren.gamma_Q, 1.3)
        self.assertLess(s.F, sicherheit(koerper(BUCH, BUCHKREIS), BISHOP, BEMESSUNG).F)

    def test_eine_staendige_last_kennt_keinen_zweiten_lastfall(self):
        """Ständig zählt sie 1.0-fach wie der Boden, in einem Lastfall."""
        b = replace(BUCH, lasten=(Last("L1", 10.0, 16.0, 20.0, Lastart.STAENDIG),))
        r = Rechner(b, 0.0, BEMESSUNG)
        self.assertEqual(len(r.faelle), 1)
        k = r.koerper(BUCHKREIS)
        self.assertAlmostEqual(sum(l.V for l in k.lamellen), 20.0 * (k.aus[0] - 10.0), places=9)

    def test_janbu_zaehlt_die_waagrechte_kraft(self):
        """Unter dem Kopf ist das Polygon waagrecht, α = 0: ΔR = richtung · T_x -- hier nach links, T_x < 0."""
        polygon = Linie("P1", ((-2, 0), (0, -4), (8, -4), (10, 0)))
        k = koerper(EBEN, polygon)
        a = ein_anker(kopf=(5, 0), ende=(-5, -5))
        h = anker(k, a)
        self.assertEqual(k.lamelle_bei(5.0).alpha, 0.0)
        self.assertAlmostEqual(h.delta_R, -k.richtung * h.T * (-10 / math.sqrt(125)), places=9)


class TestTeile(unittest.TestCase):
    """Teile, aus denen sich nichts rechnen lässt, fehlen der Rechnung -- rot nur an ihnen."""

    def test_meldungen(self):
        lasten = (Last("L1", 3.0, 3.0, 10.0), Last("L2", 1.0, 4.0, 10.0))
        waende = (Wand("WA1", (0, 0), (0, 0)), Wand("WA2", (0, 0), (5, 0)), Wand("WA3", (0, 0), (0, -5)))
        anker_ = (ein_anker(kopf=(0, 0), ende=(3, 0)), replace(ein_anker(), name="A2"))
        b, meldungen = teile_pruefen(replace(EBEN, lasten=lasten, waende=waende, anker=anker_))
        self.assertEqual(([l.name for l in b.lasten], [w.name for w in b.waende], [a.name for a in b.anker]),
                         (["L2"], ["WA3"], ["A2"]))
        self.assertEqual([(m.text, m.elemente, m.fehler) for m in meldungen], [
            ("Die Last L1 hat keine Breite: sie liegt lotrecht auf dem Gelände zwischen den x ihrer Enden – "
             "die Enden nebeneinander zeichnen, nicht übereinander.", ("L1",), True),
            ("Die Wand WA1 hat keine Länge – sie braucht einen Kopf und einen Fuss.", ("WA1",), True),
            ("Die Wand WA2 liegt waagrecht – sie geht von ihrem Kopf hinunter zum Fuss.", ("WA2",), True),
            ("Der Verankerungskörper des Ankers A1 ist mit l_v = 5.00 m länger als der Anker mit 3.00 m – "
             "l_v kürzer wählen oder den Anker länger zeichnen.", ("A1",), True)])

    def test_eine_last_ueber_den_schnitt_hinaus(self):
        """Sie zählt, so weit Gelände ist; rot sagt es die Meldung an ihr."""
        b, meldungen = teile_pruefen(replace(EBEN, lasten=(Last("L1", 15.0, 25.0, 10.0),)))
        self.assertEqual(len(b.lasten), 1)
        self.assertEqual([(m.text, m.fehler) for m in meldungen], [
            ("Die Last L1 reicht über den Schnitt hinaus, der von x = −10.00 bis 20.00 m geht: daneben liegt "
             "kein Gelände, dort zählt sie nicht.", True)])


def projekt():
    """Der Hang des Buchs mit seinem Kreis, einer veränderlichen Last am Fuss, einer Wand und einem Anker."""
    p = Projekt(name="Probe")
    p.fluessigkeit()
    b = p.boeschung("Buch mit Teilen")
    boeschungsschicht(p, b, GELAENDE, gamma=19.0, gamma_g=20.0, phi_k=21.0, c_k=8.0)
    b.gleitkreis((4, 7), r=8.07)
    b.last((0, 0), (3, 1.875), q=30.0)
    b.last((10, 5), (16, 5), q=10.0, art="staendig")
    b.wand((2, 1.25), (2, -6), widerstand="von_hand", R_d=20.0)
    b.vorgespannter_anker((6, 3.75), (16, -1), l_v=4.0, P_0=100.0)
    return p, b


class TestBericht(unittest.TestCase):
    """Die Herleitung nennt die Lastfälle und was jede Wand und jeder Anker hält; die Zeichnung zeigt es."""

    def test_herleitung(self):
        p, b = projekt()
        a = p.aufbauen()
        md = als_markdown(a.werk.loese(*a.materialziele(), *a.ziele_von(b.kennung)), aufbau=a)
        self.assertIn("Zwei Lastfälle – mit den veränderlichen Lasten γ\\_Q-fach: F = 2.27; ohne die "
                      "veränderlichen Lasten: F = 1.62. Es zählt der ungünstigere, ohne die veränderlichen "
                      "Lasten; für ihn gelten die Zahlen hier.", md)
        self.assertIn("Die Wand WA1: die Gleitfläche kreuzt sie bei (2.00; −0.82), 5.18 m über ihrem Fuss. "
                      "Ihr Widerstand ist von Hand eingegeben: ΔR\\_d = R\\_d = 20.0 kN/m.", md)
        self.assertIn("Der Anker A1: R\\_d = min(γ\\_A · P\\_0; R\\_k / γ\\_M) = min(100.0; 444.4) = 100.0 kN, "
                      "je Meter R\\_d / s = 50.0 kN/m.", md)
        self.assertIn("E_d - \\Delta R_d = 203.6\\,\\mathrm{kN}/\\mathrm{m} \\quad \\le \\quad "
                      "R_d = 329.7\\,\\mathrm{kN}/\\mathrm{m}", md)
        self.assertIn("| L1 | $0.00 \\ldots 3.00$ | $30.0$ | veränderlich |", md)
        self.assertIn("| WA1 | (2.00; 1.25) | (2.00; −6.00) | von Hand | – | – | $20.0$ |", md)

    def test_zeichnung(self):
        """Die Last liegt auf dem Gelände unter ihr; am Gleitkörper, wer ihn hält, mit ΔR_d."""
        p, b = projekt()
        u = dienst.ANFRAGEN["zeichnung"]({"projekt": p.als_dict(), "kennung": b.kennung})["zeichnung"]
        self.assertEqual(u["lasten"], [{"name": "L1", "linie": [[0.0, 0.0], [3.0, 1.875]]},
                                       {"name": "L2", "linie": [[10.0, 5.0], [16.0, 5.0]]}])
        k = u["koerper"][0]
        self.assertIn("Es zählt der Lastfall ohne die veränderlichen Lasten. Es halten WA1 mit ΔR_d = 20 kN/m, "
                      "A1 mit", k["text"])
        self.assertEqual([h["name"] for h in k["halt"]], ["WA1", "A1"])
        self.assertEqual(k["halt"][0]["delta_R"], 20.0)
        self.assertAlmostEqual(k["halt"][0]["ort"][1], -0.82, places=2)
        self.assertEqual(katalog()["wand"], {"gerechnet": ["M_Rd", "V_Rd"], "von_hand": ["R_d"]})

    def test_die_baugrube_des_pruefprojekts(self):
        """Wand und Anker halten den Kreis G1 mit, F = 2.15; das Raster findet einen knapp unter der Sohle, 1.82."""
        p = Projekt(name="Probe")
        p.fluessigkeit()
        boeschungen(p)
        b = p.boeschungen[2]
        u = dienst.ANFRAGEN["zeichnung"]({"projekt": p.als_dict(), "kennung": b.kennung})["zeichnung"]
        self.assertEqual(u["meldungen"], [])
        g1, r1 = u["koerper"][0], u["raster"][0]["kreis"]
        self.assertEqual((g1["wert"], r1["wert"]), ("F = 2.15", "F = 1.82"))
        self.assertEqual([h["name"] for h in g1["halt"]], ["WA1", "A1"])
        self.assertAlmostEqual(r1["halt"][0]["ort"][1], -6.0, delta=0.01)


if __name__ == "__main__":
    unittest.main()
