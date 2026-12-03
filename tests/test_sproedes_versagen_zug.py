"""
Sprödes Versagen unter Zug (SIA 262:2025, 4.3.1.2): der Widerstand A_s·f_yd
gegen die Risskraft mit f_ct,eff nach 4.4.1.3 -- an der Platte je x-Lage mit
der gezogenen Hälfte, am gezeichneten Querschnitt am ganzen Querschnitt. Ein
eigener Schalter, Vorgabe aus (Benutzer, 2026-12-03).
"""

import math
import unittest

from opencivil.core.protokoll import GleichungBlock
from opencivil.projekt import Projekt
from opencivil.projekt.querschnittsanalyse import QuerschnittsanalyseEintrag

#: Die Kennwerte von C30/37 und B500B, B700B, wie das Rechenwerk sie liefert.
F_CTM, F_YK, F_YD, F_YD_700 = 2.9e6, 500e6, 500e6 / 1.15, 700e6 / 1.15

#: ⌀12@150 je Meter.
A_12_150 = math.pi / 4 * 0.012 ** 2 * 1000 / 150


def platte(h=250.0, **felder) -> Projekt:
    """Eine Platte aus C30/37 und B500B, ⌀12@150 in jeder Lage, b = 1 m."""
    p = Projekt(name="Zug")
    p.beton("C30/37")
    p.stahl("B500B")
    p.platte("Platte", h=h, x=(12, 12), y=(12, 12), teilung=150, **felder)
    return p


def rechnen(p: Projekt):
    aufbau = p.aufbauen()
    return aufbau, aufbau.werk.loese(*aufbau.alle_nachweisziele())


def befund(p: Projekt, feld: str):
    aufbau, loesung = rechnen(p)
    return loesung.befund(aufbau.feld(feld)["q1.x"])


def texte(loesung) -> str:
    return " ".join(f"{getattr(b, 'titel', '')} {getattr(b, 'text', '')} "
                    f"{getattr(b, 'referenz', '')}" for b in loesung.protokoll.alle_bloecke())


class TestPlatte(unittest.TestCase):
    def test_von_hand(self):
        """
        Das Beispiel des TODO: h = 250 mm, C30/37.

            k_t      = 1 / (1 + 0.5 · 0.25)  = 0.889
            N_Riss   = 0.125 · 1 · 0.889 · 2.9 = 322.2 kN je Lage
            N_Rd     = 754 mm² · 434.8 N/mm² = 327.8 kN
        """
        ergebnisse = befund(platte(sproede_zug=True), "sproede_zug").ergebnisse
        self.assertEqual([e.lage.nummer for e in ergebnisse], [2, 3])
        N_Riss = 0.125 * F_CTM / (1.0 + 0.5 * 0.25)
        self.assertAlmostEqual(N_Riss / 1e3, 322.2, delta=0.1)
        for erg in ergebnisse:
            self.assertAlmostEqual(erg.ausgang.einwirkung.groesse.si, N_Riss, delta=1.0)
            self.assertAlmostEqual(erg.N_Rd, A_12_150 * F_YD, delta=1.0)
            self.assertAlmostEqual(erg.erfuellungsgrad, A_12_150 * F_YD / N_Riss, places=3)
            self.assertTrue(erg.erfuellt)

    def test_strenger_als_die_zwaengung_um_f_yk_durch_f_yd(self):
        """Dieselbe Risskraft; die Zwängung hält sie bei normaler Anforderung mit f_yk."""
        p = platte(sproede_zug=True, zwaengung=True)
        zug = befund(p, "sproede_zug").ergebnisse[0]
        zwang = befund(p, "rissnormalkraft").ergebnisse[0]
        self.assertAlmostEqual(zwang.erfuellungsgrad / zug.erfuellungsgrad, 1.15, places=6)

    def test_zu_wenig_bewehrung_faellt_durch(self):
        """⌀10@150 = 524 mm²: 228 kN < 322 kN."""
        p = Projekt(name="Zug")
        p.beton("C30/37")
        p.stahl("B500B")
        p.platte("Platte", h=250, x=(10, 10), y=(10, 10), teilung=150, sproede_zug=True)
        erg = befund(p, "sproede_zug").ergebnisse[0]
        self.assertFalse(erg.erfuellt)
        self.assertLess(erg.erfuellungsgrad, 0.75)

    def test_massig_reisst_trotzdem_die_ganze_dicke(self):
        """
        Die Begrenzung auf 500 mm gilt der Rissbreite (4.4.2.3.7): sie ändert
        die Zwängung, nicht den Widerstand gegen sprödes Versagen.
        """
        werte = []
        for begrenzt in (False, True):
            p = platte(h=1200.0, sproede_zug=True, zwaengung_begrenzt=begrenzt)
            werte.append(befund(p, "sproede_zug").ergebnisse[0].ausgang.einwirkung.groesse.si)
        self.assertEqual(werte[0], werte[1])
        self.assertAlmostEqual(werte[0], 0.6 * F_CTM / (1.0 + 0.5 * 1.2), delta=1.0)

    def test_eine_leere_lage_faellt_durch(self):
        """Wie bei der Zwängung: der Querschnitt reisst über die ganze Dicke."""
        p = platte(sproede_zug=True)
        oben = p.querschnitte[0].lagen[2]
        oben.grund.durchmesser = 0.0
        _, loesung = rechnen(p)
        urteil = next(u for u in loesung.gefuehrte_urteile
                      if u.name == "Sprödes Versagen unter Zug x – 3. Lage")
        self.assertFalse(urteil.erfuellt)
        self.assertIn("ohne Bewehrung → kein Nachweis", urteil.hinweis)

    def test_die_herleitung(self):
        _, loesung = rechnen(platte(sproede_zug=True))
        titel = [b.titel for b in loesung.protokoll.alle_bloecke()
                 if isinstance(b, GleichungBlock)]
        for erwartet in ("Rissaktive Plattendicke", "Wirksame Zugfestigkeit",
                         "Risskraft der gezogenen Querschnittshälfte", "Zugwiderstand der Lage"):
            self.assertIn(erwartet, titel)
        self.assertIn("SIA 262:2025, 4.3.1.2", texte(loesung))


class TestSchalter(unittest.TestCase):
    def test_vorgabe_aus(self):
        p = platte()
        self.assertFalse(p.querschnitte[0].sproede_zug)
        _, loesung = rechnen(p)
        namen = [u.name for u in loesung.gefuehrte_urteile]
        self.assertFalse(any(n.startswith("Sprödes Versagen unter Zug") for n in namen))

    def test_eingeschaltet_in_der_zusammenfassung(self):
        """Die ungünstigere Lage steht da, wie bei der Zwängung."""
        _, loesung = rechnen(platte(sproede_zug=True))
        namen = [u.name for u in loesung.gefuehrte_urteile
                 if u.name.startswith("Sprödes Versagen unter Zug")]
        self.assertEqual(len(namen), 1)

    def test_ausgeschaltet_rechnet_er_still_weiter(self):
        """Wie jeder ausgeschaltete Nachweis: geht er nicht auf, steht er unter den stillen Mängeln."""
        p = Projekt(name="Zug")
        p.beton("C30/37")
        p.stahl("B500B")
        p.platte("Platte", h=250, x=(10, 10), y=(10, 10), teilung=150)
        aufbau, loesung = rechnen(p)
        self.assertTrue(aufbau.feld("sproede_zug")["q1.x"].still)
        self.assertTrue(any(u.name.startswith("Sprödes Versagen unter Zug")
                            for u in loesung.stille_maengel))


def rechteck(*, unten=((50, 16, 3, "s1"),), oben=((50, 12, 2, "s1"),), b=300, h=500,
             staehle=("B500B",), **felder):
    """Ein Rechteck b × h aus C30/37, je Lage (Abstand vom Rand, ⌀, Anzahl, Stahl)."""
    p = Projekt(name="Zug")
    p.beton("C30/37")
    for stahl in staehle:
        p.stahl(stahl)
    a = QuerschnittsanalyseEintrag(kennung=p.freie_kennung("a"), name="Balken", **felder)
    a.polygon([[0, 0], [b, 0], [b, h], [0, h]], material="b1")
    for z, d, n, s in unten:
        a.stablinie([50, z], [b - 50, z], art="anzahl", anzahl=n, durchmesser=d, stahl=s)
    for z, d, n, s in oben:
        a.stablinie([50, h - z], [b - 50, h - z], art="anzahl", anzahl=n, durchmesser=d, stahl=s)
    p.querschnittsanalysen.append(a)
    return p


def qa_urteil(p: Projekt):
    aufbau, loesung = rechnen(p)
    nachweis = aufbau.feld("qa_sproede_zug")["a1"]
    [urteil] = [u for u in loesung.urteile if u.ziel.startswith(nachweis.id)]
    return urteil, loesung


class TestGezeichneterQuerschnitt(unittest.TestCase):
    def test_von_hand(self):
        """
        300 × 500 mm, t = 300 mm:

            N_Riss = 0.3 · 0.5 · 2.9 / (1 + 0.5 · 0.3) = 378.3 kN
            N_Rd   = (3 · 201 + 2 · 113) mm² · 434.8 N/mm² = 360.6 kN
        """
        urteil, _ = qa_urteil(rechteck(sproede_zug=True))
        N_Riss = 0.3 * 0.5 * F_CTM / (1.0 + 0.5 * 0.3)
        A_s = math.pi / 4 * (3 * 0.016 ** 2 + 2 * 0.012 ** 2)
        self.assertAlmostEqual(urteil.einwirkung.groesse.si, N_Riss, delta=10.0)
        self.assertAlmostEqual(urteil.widerstand.groesse.si, A_s * F_YD, delta=10.0)
        self.assertFalse(urteil.erfuellt)
        self.assertAlmostEqual(urteil.erfuellungsgrad.si, A_s * F_YD / N_Riss, places=3)

    def test_jeder_stahl_mit_seinem_f_yd(self):
        urteil, loesung = qa_urteil(rechteck(oben=((50, 12, 2, "s2"),),
                                             staehle=("B500B", "B700B"), sproede_zug=True))
        A_16, A_12 = (math.pi / 4 * 3 * 0.016 ** 2, math.pi / 4 * 2 * 0.012 ** 2)
        self.assertAlmostEqual(urteil.widerstand.groesse.si,
                               A_16 * F_YD + A_12 * F_YD_700, delta=10.0)

    def test_massig_reisst_der_ganze_beton(self):
        """Ohne die Randzone der Zwängung: 800 × 600 mm zählt ganz, k_t für 600 mm."""
        urteil, _ = qa_urteil(rechteck(b=800, h=600, sproede_zug=True,
                                       zwaengung_begrenzt=True))
        self.assertAlmostEqual(urteil.einwirkung.groesse.si,
                               0.8 * 0.6 * F_CTM / (1.0 + 0.5 * 0.6), delta=10.0)

    def test_spannglieder_zaehlen_nicht_mit(self):
        """Weder ihre Vorspannung in N_Riss noch ihr Widerstand -- ein Hinweis sagt es."""
        ohne, _ = qa_urteil(rechteck(sproede_zug=True))
        p = rechteck(sproede_zug=True)
        p.spannstahl("Y1860")
        p.querschnittsanalysen[0].spannglied(150, 250, stahl="sp1", durchmesser=15.7, anzahl=4)
        mit, loesung = qa_urteil(p)
        self.assertEqual(mit.einwirkung.groesse.si, ohne.einwirkung.groesse.si)
        self.assertEqual(mit.widerstand.groesse.si, ohne.widerstand.groesse.si)
        self.assertIn("nicht mitgezählt, weder ihre Vorspannung in N_Riss noch ihr Widerstand",
                      texte(loesung))

    def test_vorgabe_aus(self):
        p = rechteck()
        self.assertFalse(p.querschnittsanalysen[0].sproede_zug)
        urteil, _ = qa_urteil(p)
        self.assertTrue(urteil.still)

    def test_die_herleitung(self):
        _, loesung = qa_urteil(rechteck(sproede_zug=True))
        self.assertIn("Risskraft des ganzen Querschnitts", texte(loesung))
        self.assertIn("Zugwiderstand der Bewehrung", texte(loesung))
        self.assertIn("SIA 262:2025, 4.3.1.2", texte(loesung))


if __name__ == "__main__":
    unittest.main()
