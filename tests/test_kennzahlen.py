"""
Die Kennzahlen einer Platte (opencivil.nachweis.kennzahlen): was sie in x
aufnimmt, auch ohne Einwirkung -- Eckwerte der Handrechnung, x/d, der
Querkraftwiderstand bei N_Ed = 0 und die Vergroesserungsfaktoren.
"""

import math
import unittest

from opencivil.bericht.konsole import als_text
from opencivil.bericht.zusammenfassung import kennzahlen
from opencivil.nachweis import linie as geo
from opencivil.nachweis.querkraft_buegel import buegelwiderstand
from opencivil.querschnitt.fachwerk import beste_neigung
from opencivil.projekt import Projekt, RechenwahlEintrag
from opencivil.projekt.querschnittsanalyse import QuerschnittsanalyseEintrag
from opencivil.web import dienst
from tests.karten import arten, block, zeilen


def rechnen(projekt):
    aufbau = projekt.aufbauen()
    return aufbau, aufbau.werk.loese(*aufbau.alle_ziele())


def wert(aufbau, loesung, kurz, kennung="q1"):
    w = loesung.werte.get(aufbau.kennzahlen[kennung].d[kurz].id)
    return None if w is None else w.groesse.si


class TestHandrechnung(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.aufbau, cls.loesung = rechnen(Projekt.beispiel())

    def test_die_eckwerte_der_tragsicherheit(self):
        """Dieselbe Linie wie die Tragsicherheit -- ihr Befund, nicht noch einmal."""
        mn = self.aufbau.feld("nachweise")["q1.x"]
        linie = self.loesung.befunde[mn.id].massgebend
        eck = linie.eckwerte()
        self.assertAlmostEqual(wert(self.aufbau, self.loesung, "M_Rd_pos"), eck["M_Rd_N0_pos"])
        self.assertAlmostEqual(wert(self.aufbau, self.loesung, "M_Rd_neg"), eck["M_Rd_N0_neg"])
        self.assertAlmostEqual(wert(self.aufbau, self.loesung, "N_Rd_druck"), eck["N_Rd_druck"])
        zug = linie.kante(geo.NORMALKRAFT, 0.0, positiv=True).wert
        self.assertAlmostEqual(wert(self.aufbau, self.loesung, "N_Rd_zug"), zug)
        self.assertFalse(self.aufbau.kennzahlen["q1"].linienquelle.eigen)

    def test_zugwiderstand_bei_null_moment_von_hand(self):
        """Zwischen grösster Zugkraft (N_t, M_t) und M_Rd- bei N = 0 auf M = 0 interpoliert."""
        f_yd = 500e6 / 1.15
        a_u = math.pi * (18e-3 ** 2 + 12e-3 ** 2) / 4 / 0.15
        a_o = math.pi * 12e-3 ** 2 / 4 / 0.15
        z_u = (math.pi * 18e-3 ** 2 / 4 * 0.244 + math.pi * 12e-3 ** 2 / 4 * 0.241) \
            / (math.pi * (18e-3 ** 2 + 12e-3 ** 2) / 4)
        N_t = (a_u + a_o) * f_yd
        M_t = a_u * f_yd * (z_u - 0.15) + a_o * f_yd * (0.053 - 0.15)
        M_neg = wert(self.aufbau, self.loesung, "M_Rd_neg")
        erwartet = N_t + (0.0 - M_t) / (M_neg - M_t) * (0.0 - N_t)
        self.assertAlmostEqual(wert(self.aufbau, self.loesung, "N_Rd_zug"), erwartet, delta=1.0)

    def test_x_durch_d(self):
        """x = A_s f_yd / (0.85 b f_cd), d bis zum Schwerpunkt der gezogenen Lage."""
        f_yd, f_cd = 500e6 / 1.15, 20e6
        a_u = math.pi * (18e-3 ** 2 + 12e-3 ** 2) / 4 / 0.15
        z_u = (math.pi * 18e-3 ** 2 / 4 * 0.244 + math.pi * 12e-3 ** 2 / 4 * 0.241) \
            / (math.pi * (18e-3 ** 2 + 12e-3 ** 2) / 4)
        x = a_u * f_yd / (0.85 * 1.0 * f_cd)
        self.assertAlmostEqual(wert(self.aufbau, self.loesung, "x_d_pos"), x / z_u, places=9)

    def test_mit_anderer_rechenwahl_eine_eigene_handrechnung(self):
        """Präzise in der Tragsicherheit -- die Kennzahlen bleiben die der Handrechnung."""
        projekt = Projekt.beispiel()
        projekt.querschnitte[0].tragsicherheit_wahl = RechenwahlEintrag(
            rechenarten={"b1": "parabel"})
        aufbau, loesung = rechnen(projekt)
        self.assertTrue(aufbau.kennzahlen["q1"].linienquelle.eigen)
        for kurz in ("M_Rd_pos", "M_Rd_neg", "N_Rd_zug", "N_Rd_druck", "x_d_pos", "x_d_neg"):
            with self.subTest(kurz=kurz):
                self.assertAlmostEqual(wert(aufbau, loesung, kurz),
                                       wert(self.aufbau, self.loesung, kurz), places=6)
        titel = [getattr(b, "text", "") for b in loesung.protokoll.alle_bloecke()]
        self.assertTrue(any(t.startswith("Kennzahlen: Resistenzlinie") for t in titel))


#: Statische Höhe unten im Beispiel: ⌀18 auf 244 mm, ⌀12 auf 241 mm.
D_UNTEN = 0.244 - 0.003 * 12 ** 2 / (18 ** 2 + 12 ** 2)


class TestQuerkraft(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.aufbau, cls.loesung = rechnen(Projekt.beispiel())

    def test_ohne_buegel_das_kleinere_beider_seiten(self):
        """
        M = 0: tau_cd d_v; M = M_Rd: k_d = 1/(1 + f_yd/E_s · d · k_g). Unten
        reicht d bis zum Schwerpunkt von ⌀18 und der Zulage ⌀12, 3 mm weiter
        innen (SIA 262:2025, 4.3.3.2.2).
        """
        tau = self.loesung.werte["beton.b1.tau_cd"].groesse.si
        k_g, eps = 1.2, (500 / 1.15) / 200000
        d_u, d_o = D_UNTEN, 0.300 - 0.053
        null = [tau * d for d in (d_u, d_o)]
        voll = [tau * d / (1.0 + eps * d * 1e3 * k_g) for d in (d_u, d_o)]
        self.assertAlmostEqual(wert(self.aufbau, self.loesung, "V_Rd_max"), min(null), places=6)
        self.assertAlmostEqual(wert(self.aufbau, self.loesung, "V_Rd_min"), min(voll), places=6)
        self.assertNotIn("V_Rd_buegel", self.aufbau.kennzahlen["q1"].d)

    def test_mit_buegeln_bei_der_guenstigsten_neigung(self):
        projekt = Projekt.beispiel()
        b = projekt.querschnitte[0].querkraftbewehrung
        b.durchmesser, b.abstand_x, b.abstand_y = 10.0, 200.0, 200.0
        aufbau, loesung = rechnen(projekt)
        kz = aufbau.kennzahlen["q1"]
        self.assertNotIn("V_Rd_max", kz.d)
        f_yd = loesung.werte["betonstahl.s1.f_yd"].groesse.si
        f_cd = loesung.werte["beton.b1.f_cd"].groesse.si
        a_s = math.pi * 0.010 ** 2 / 4
        erwartet = min(
            beste_neigung([buegelwiderstand(alpha=a, a_s=a_s, s_x=0.2, s_y=0.2, d=d,
                                            f_yd=f_yd, f_cd=f_cd, k_c=0.55)
                           for a in range(b.alpha_min, b.alpha_max + 1)]).V_Rd
            for d in (D_UNTEN, 0.247))
        self.assertAlmostEqual(wert(aufbau, loesung, "V_Rd_buegel"), erwartet, places=6)


class TestImmer(unittest.TestCase):
    def test_auch_ohne_einwirkung(self):
        projekt = Projekt.beispiel()
        platte = projekt.querschnitte[0]
        platte.kombinationen = []
        platte.verformung.faelle = []
        antwort = dienst.rechnen({"projekt": projekt.als_dict()})
        namen = [z["bezeichnung"] for z in zeilen(antwort["zusammenfassungen"]["q1"], "kennzahlen")]
        self.assertEqual(namen, [
            "Bewehrungsmass", "Höhe der Distanzhalter",
            "Vergrösserungsfaktor, Zug unten", "Vergrösserungsfaktor, Zug oben",
            "Momentenwiderstand, Zug unten", "Momentenwiderstand, Zug oben",
            "Zugwiderstand", "Druckwiderstand",
            "Bezogene Druckzonenhöhe, Zug unten", "Bezogene Druckzonenhöhe, Zug oben",
            "Querkraftwiderstand ohne Bügel, grösster",
            "Querkraftwiderstand ohne Bügel, kleinster bei elastischer Bewehrung"])
        faktor = next(z for z in zeilen(antwort["zusammenfassungen"]["q1"], "kennzahlen")
                      if z["zellen"][1] == {"mathe": r"\omega_w"})
        self.assertEqual(faktor["zellen"][2], {"mathe": "4.18"})

    def test_als_tabelle_mit_auge_und_kopierknoepfen(self):
        """
        Die Kennzahlen kommen als Tabelle wie die Nachweise (Benutzer,
        2026-11-25): LaTeX und Markdown für Word, TeX und MD, je Zeile ihr
        Wert als Ziel des Auges -- und die Rückverfolgung findet ihn.
        """
        projekt = Projekt.beispiel()
        antwort = dienst.rechnen({"projekt": projekt.als_dict()})
        karten = antwort["zusammenfassungen"]["q1"]
        tabelle = block(karten, "kennzahlen")
        self.assertTrue(tabelle["latex"].startswith(r"\begin{tabular}"))
        self.assertIn("Bewehrungsmass", tabelle["markdown"])
        self.assertEqual([z["text"] for z in tabelle["kopf"]], ["Kennzahl", "Zeichen", "Wert"])
        zeile = zeilen(karten, "kennzahlen")[0]
        self.assertEqual(zeile["bezeichnung"], "Bewehrungsmass")
        self.assertEqual(len(zeile["zellen"]), 3)
        self.assertTrue(zeile["erklaerung"])
        verfolgt = dienst.rechnen({"projekt": projekt.als_dict(), "ziele": [zeile["ziel"]]})
        self.assertIn(zeile["ziel"], verfolgt["werte"])

    def test_ohne_kennzahlen_keine_tabelle(self):
        """
        Ein Bauteil ohne Kennzahlen hat keine Karte dafuer, statt einer leeren:
        im Beispiel haben Platte, Analysen, Pfahl, die Wände im Erddruck und
        die Halle unter Schnee welche, der Grundbruch nicht.
        """
        projekt = Projekt.beispiel()
        antwort = dienst.rechnen({"projekt": projekt.als_dict()})
        mit = {k for k, karten in antwort["zusammenfassungen"].items()
               if "kennzahlen" in arten(karten)}
        self.assertEqual(mit, {"q1", "a1", "a2", "t1", "k1", "k2", "v1"})
        self.assertTrue(all(zeilen(antwort["zusammenfassungen"][k], "kennzahlen") for k in mit))

    def test_ohne_nachweis_im_bericht(self):
        """
        Eine Analyse aus Stahl ohne Lastfall hat keinen Nachweis, aber
        Kennzahlen: wie auf dem Bildschirm stehen sie auch im Bericht, unter
        «Kein Nachweis geführt.». Bis 2026-11-27 fehlte sie dort ganz.
        """
        projekt = Projekt(name="Probe")
        projekt.baustahl("S355")
        traeger = QuerschnittsanalyseEintrag.neu(kennung="a1", name="Träger")
        traeger.profil(0, 0, "IPE 300", stahl="st1")
        projekt.querschnittsanalysen.append(traeger)
        aufbau, loesung = rechnen(projekt)
        self.assertFalse(aufbau.teile["a1"].nachweise)
        text = " ".join(als_text(loesung, aufbau=aufbau).split())
        self.assertIn("Träger ------ Kein Nachweis geführt.", text)
        for kennzahl, _ in kennzahlen(aufbau, "a1", loesung):
            self.assertIn(kennzahl.beschriftung, text)

    def test_ohne_x_bewehrung_nur_was_es_gibt(self):
        projekt = Projekt(name="Probe")
        projekt.beton("C30/37")
        projekt.stahl("B500B")
        projekt.platte("Ohne x", h=250, x=[0, 0], y=[12, 12])
        aufbau, loesung = rechnen(projekt)
        self.assertEqual([k.beschriftung for k, _ in kennzahlen(aufbau, "q1", loesung)],
                         ["Bewehrungsmass", "Höhe der Distanzhalter"])

    def test_im_bericht(self):
        projekt = Projekt.beispiel()
        text = projekt.rechnen().bericht()
        teil = text[text.index("Decke über EG\n-"):]
        self.assertIn("Kennzahlen", teil)
        self.assertIn("Querkraftwiderstand ohne Bügel, kleinster bei elastischer Bewehrung", teil)


class TestEinseitigBewehrt(unittest.TestCase):
    """
    Nur eine Seite bewehrt: die Linie liegt ganz bei M >= 0 oder M <= 0 und
    berührt M = 0 nur, entlang der Kante vom reinen Druck bis N = 0. Bis
    2026-10-18 fand die Schnittsuche dort nichts, und nur oben bewehrt stand
    als Druckwiderstand 0 statt -5000 kN.
    """

    def test_der_druckwiderstand_auf_beiden_seiten_gleich(self):
        for x in ([12, 0], [0, 12]):
            with self.subTest(x=x):
                projekt = Projekt(name="Probe")
                projekt.beton("C30/37")
                projekt.stahl("B500B")
                projekt.platte("Probe", h=250, x=x, y=[10, 10])
                aufbau, loesung = rechnen(projekt)
                self.assertAlmostEqual(wert(aufbau, loesung, "N_Rd_druck"), -5.0e6, delta=1.0)

    def test_nur_unten_bewehrt_fehlt_was_oben_waere(self):
        """
        Ohne obere x-Lage gibt es für Zug oben weder x/d noch omega_w' -- sie
        fehlen, statt 0 zu zeigen. M_Rd- ist dagegen wirklich null: ohne obere
        Bewehrung trägt die Platte kein negatives Moment.
        """
        projekt = Projekt(name="Probe")
        projekt.beton("C30/37")
        projekt.stahl("B500B")
        projekt.platte("Probe", h=250, x=[12, 0], y=[10, 10])
        aufbau, loesung = rechnen(projekt)
        self.assertEqual([k.beschriftung for k, _ in kennzahlen(aufbau, "q1", loesung)], [
            "Bewehrungsmass", "Höhe der Distanzhalter", "Vergrösserungsfaktor, Zug unten",
            "Momentenwiderstand, Zug unten", "Momentenwiderstand, Zug oben",
            "Zugwiderstand", "Druckwiderstand", "Bezogene Druckzonenhöhe, Zug unten",
            "Querkraftwiderstand ohne Bügel, grösster",
            "Querkraftwiderstand ohne Bügel, kleinster bei elastischer Bewehrung"])
        self.assertEqual(wert(aufbau, loesung, "M_Rd_neg"), 0.0)
        self.assertGreater(wert(aufbau, loesung, "x_d_pos"), 0.0)
        texte = [getattr(b, "text", "") for b in loesung.protokoll.alle_bloecke()]
        self.assertIn("Zug oben ohne x-Bewehrung → kein d, kein x/d dieser Seite.", texte)

    def test_die_kante_findet_den_beruehrten_eckpunkt(self):
        linie = [geo.Stelle(N=-5000.0, M=0.0), geo.Stelle(N=0.0, M=0.0),
                 geo.Stelle(N=300.0, M=-25.0), geo.Stelle(N=0.0, M=-64.0)]
        self.assertEqual(geo.kante(linie, geo.NORMALKRAFT, 0.0, positiv=False)[0], -5000.0)
        self.assertEqual(geo.kante(linie, geo.NORMALKRAFT, 0.0, positiv=True)[0], 0.0)


if __name__ == "__main__":
    unittest.main()
