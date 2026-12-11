"""
Was hinter dem Fragezeichen eines Kapitels steht, nennt die Zahlen und
Vorgaben, mit denen der Kern rechnet (seit 2026-12-11): beim Knicken, bei
den Stahlspannungen und beim Pfahl. Bis dahin stand die Hilfe in der Seite
und schrieb sie ab -- änderte sich eine Konstante, sagte die Hilfe das Alte.
"""

import importlib
import unittest
from unittest import mock

from opencivil.nachweis import knicken, spannungsbegrenzung
from opencivil.pfahl import aussen, buch, hilfe, innen_quer, pfahl, quer, steifigkeit
from opencivil.querschnitt import fachwerk
from opencivil.web.katalogdaten import katalog


def zeile(tafel: dict, zeichen: str) -> str:
    """Der Satz neben ``zeichen``."""
    return dict(tafel["zeilen"])[zeichen]


class TestNachweise(unittest.TestCase):
    def test_knicken_nennt_die_vorgaben_seiner_wahlen(self):
        tafel = knicken.HILFE
        self.assertIn(f"Vorgabe {knicken.VERFORMUNG.saetze.vorgabe.mit_kennwerten}",
                      zeile(tafel, "Verformung"))
        self.assertIn(f"Vorgabe {knicken.WIDERSTAND.arten.vorgabe.kurz}, "
                      f"{knicken.WIDERSTAND.saetze.vorgabe.kurz}", zeile(tafel, "Widerstand"))

    def test_die_stahlspannung_nennt_ihre_vorgabe_und_ihre_grenze(self):
        for art in ("quasistaendig", "haeufig"):
            with self.subTest(art):
                tafel = spannungsbegrenzung.HILFE[art]
                vorgabe = spannungsbegrenzung.VORGABE
                self.assertIn(f"Vorgabe {vorgabe.saetze.vorgabe.mit_kennwerten}, "
                              f"{vorgabe.arten.vorgabe.kurz}", zeile(tafel, "Werte"))
        self.assertEqual(spannungsbegrenzung.HILFE["haeufig"]["formel"],
                         "σ_s ≤ f_yd − 80 N/mm²")

    def test_die_seite_bekommt_dieselben_tafeln(self):
        self.assertEqual(katalog()["knicken"]["hilfe"], knicken.HILFE)
        self.assertEqual(katalog()["stahlspannung"]["hilfe"], spannungsbegrenzung.HILFE)


class TestPfahl(unittest.TestCase):
    def test_die_hilfe_folgt_ihren_konstanten(self):
        """Andere Zahlen im Kern, und die Hilfe nennt sie -- keine steht darin fest."""
        try:
            with mock.patch.multiple(buch, CASSAN_MANTEL=0.37, CASSAN_FUSS=5.25,
                                     BREITE_SCHMAL=2.5, ABSCHEREN=3 / 4), \
                    mock.patch.multiple(pfahl, ETA_I_REGEL=0.6, ETA_I_HOECHSTENS=0.7), \
                    mock.patch.object(aussen, "GAMMA_M", {True: (1.2, ""), False: (1.7, "")}), \
                    mock.patch.object(steifigkeit, "GAMMA_E", 1.6), \
                    mock.patch.object(quer, "GAMMA_M_QUER", 1.7), \
                    mock.patch.multiple(innen_quer, HEBELARM=0.8, WENDEL=0.65), \
                    mock.patch.multiple(fachwerk, ALPHA_MIN=25, ALPHA_MAX=50, ALPHA_ZUG=35):
                tafel = importlib.reload(hilfe).HILFE
        finally:
            importlib.reload(hilfe)
        erwartet = {
            ("schichten", "E_s,k"): ("0.37·E_s,k", "5.25·E_s,k", "E_s,k/1.6"),
            ("schichten", "quer"): ("Breite 2.5·D",),
            ("fuss", "Fuss"): ("mit 3/4 von φ'_k",),
            ("querschnitt", "η_i"): ("höchstens 0.6", "bis 0.7"),
            ("querschnitt", "V im Pfahl"): ("z = 0.8·d", "zu 65 %", "α 25° bis 50°", "ab 35°"),
            ("aussen", "γ_M,a"): ("1.2 auf Druck", "1.7 auf Zug"),
            ("querlast", "γ_M,a quer"): ("1.7,",),
            ("querlast", "Bettung"): ("p_E,k/1.7 ",),
        }
        for (kapitel, zeichen), teile in erwartet.items():
            for teil in teile:
                with self.subTest(kapitel=kapitel, zeichen=zeichen, teil=teil):
                    self.assertIn(teil, zeile(tafel[kapitel], zeichen))

    def test_wie_sie_heute_rechnet(self):
        """Die Zahlen von heute, wie sie bis 2026-12-11 in der Seite standen."""
        tafel = hilfe.HILFE
        self.assertIn("am Mantel die Feder 0.42·E_s,k, am Fuss 4.5·E_s,k",
                      zeile(tafel["schichten"], "E_s,k"))
        self.assertIn("höchstens 0.7 aus einer Berechnung, 0.9 aus Erfahrung",
                      zeile(tafel["aussen"], "η_a"))
        self.assertIn("1.0 aus einem statischen Versuch", zeile(tafel["aussen"], "η_a"))
        self.assertIn("beim Wasser 10 kN/m³", zeile(tafel["grundwasser"], "Wasser"))
        self.assertIn("N_c ≤ 9 ", zeile(tafel["fuss"], "Fuss"))
        self.assertIn("2/3 von φ'_k", zeile(tafel["fuss"], "Fuss"))

    def test_die_adhaesion_steht_einmal(self):
        """Am Feld der Schicht und in der Hilfe derselbe Satz."""
        self.assertIn(pfahl.ADHAESION, zeile(hilfe.HILFE["schichten"], "undrainiert"))

    def test_die_seite_bekommt_sie_aus_dem_katalog(self):
        self.assertEqual(katalog()["pfahl"]["hilfe"], hilfe.HILFE)


if __name__ == "__main__":
    unittest.main()
