"""
Die Flüssigkeit, eine Materialart seit 2026-11-27 (opencivil.material.fluessigkeit):
das Wasser und eigene, ihre Raumlast, wie Sätze die Art nennen, das Wasser
des Pfahls -- und wie eine Datei von früher mit der Zahl γ_w gelesen wird
(opencivil.projekt.frueher). Der Grundbruch mit seinem Wasser steht in
test_grundbruch.
"""

import unittest

from opencivil.core.einheiten import KG_PRO_M3, KN_PRO_M3
from opencivil.material.arten import MATERIALARTEN, keines
from opencivil.projekt import Projekt
from opencivil.projekt.aufbau.kern import kennwert
from tests.unfertig import meldung
from tests.boeden import pfahlschicht


def raumlast(projekt, kennung):
    """γ_fl des Materials ``kennung`` in kN/m³, wie das Projekt es rechnet."""
    aufbau = projekt.aufbauen()
    return kennwert(aufbau, aufbau.baustoffe[kennung], "gamma_fl").in_einheit(KN_PRO_M3)


class TestDasWasser(unittest.TestCase):

    def test_1000_kg_pro_m3_wiegen_10_kn_pro_m3(self):
        """Mit g = 10 m/s² wie beim Eigengewicht -- die Vorgabe des Feldes γ_w von früher."""
        p = Projekt(name="Probe")
        wasser = p.fluessigkeit()
        self.assertEqual((wasser.kennung, wasser.anzeigename, wasser.ist_normsorte),
                         ("fl1", "Wasser", True))
        aufbau = p.aufbauen()
        stoff = aufbau.baustoffe["fl1"]
        self.assertAlmostEqual(kennwert(aufbau, stoff, "rho_fl").in_einheit(KG_PRO_M3), 1000.0)
        self.assertAlmostEqual(raumlast(p, "fl1"), 10.0)

    def test_eine_eigene_mit_ihrer_dichte(self):
        p = Projekt(name="Probe")
        eigen = p.eigene_fluessigkeit()
        eigen.abweichungen["rho_fl"] = 1200.0
        self.assertEqual((eigen.anzeigename, eigen.sorte), ("FL1", "Wasser"))
        self.assertAlmostEqual(raumlast(p, eigen.kennung), 12.0)

    def test_das_wasser_bleibt_wie_es_ist(self):
        """Eine feste Sorte wie eine Normsorte: wer eine andere Dichte will, legt eine eigene an."""
        p = Projekt(name="Probe")
        p.fluessigkeit().abweichungen["rho_fl"] = 1100.0
        self.assertIn("eine Normsorte darf keine abweichenden Kennwerte haben", meldung(p))


class TestDieArt(unittest.TestCase):

    def test_ohne_wertesatz_und_aus_keiner_norm(self):
        """Eine Flüssigkeit trägt nichts, und das Wasser steht in keiner Norm."""
        art = MATERIALARTEN["fluessigkeit"]
        self.assertEqual((art.mit_satz, art.aus_norm), (False, False))
        self.assertEqual({a for a, m in MATERIALARTEN.items() if not m.mit_satz},
                         {"holz", "fluessigkeit", "mauerwerk", "boden"})
        self.assertEqual({a for a, m in MATERIALARTEN.items() if not m.aus_norm},
                         {"fluessigkeit", "boden"})

    def test_die_woerter_nach_dem_geschlecht(self):
        art = MATERIALARTEN["fluessigkeit"]
        self.assertEqual((art.neu, art.eigen, art.einen, art.keinen, art.kein),
                         ("Neue Flüssigkeit", "Eigene Flüssigkeit", "eine Flüssigkeit",
                          "keine Flüssigkeit", "keine Flüssigkeit"))
        holz = MATERIALARTEN["holz"]
        self.assertEqual((holz.neu, holz.einen, holz.keinen),
                         ("Neues Holz", "ein Holz", "kein Holz"))

    def test_keines_auch_fuer_mehrere(self):
        """Verschiedene Geschlechter je mit dem eigenen Wort; bis 2026-11-27 «kein Flüssigkeit»."""
        self.assertEqual(keines(["fluessigkeit"]), "keine Flüssigkeit")
        self.assertEqual(keines(["beton", "baustahl", "holz"]), "kein Beton, Baustahl oder Holz")
        self.assertEqual(keines(["beton", "fluessigkeit"]), "kein Beton oder keine Flüssigkeit")

    def test_ein_neues_bauteil_nimmt_das_erste_wasser(self):
        """Wie «+» in der Oberfläche: Grundbruch und Pfahl beginnen mit dem Wasser des Projekts."""
        p = Projekt.neu()
        self.assertEqual(p.eintrag_anlegen("grundbrueche").wasser, "fl1")
        self.assertEqual(p.eintrag_anlegen("pfaehle").wasser, "fl1")


class TestDerPfahl(unittest.TestCase):

    def projekt(self, **felder):
        p = Projekt(name="Probe")
        p.beton("C30/37")
        p.stahl("B500B")
        p.fluessigkeit()
        return p, p.pfahl("P", stahl="s1", beton="b1", **felder)

    def test_eine_schicht_leichter_als_das_wasser(self):
        p, t = self.projekt()
        pfahlschicht(p, t, "Kies", d=3.0, gamma=20.0, phi_k=35.0)
        pfahlschicht(p, t, "Torf", d=20.0, gamma=10.0, phi_k=20.0)
        t.kombination("K", N_Ed=100.0)
        self.assertEqual(meldung(p), "Pfahl 'P': Schicht 2: der Boden «BO2» ist gesättigt mit "
                                     "γ_g = 10 kN/m³ nicht schwerer als das Wasser «Wasser» mit "
                                     "γ_w = 10 kN/m³ – unter dem Grundwasser trüge er nichts.")

    def test_aus_dem_versuch_zaehlt_das_gewicht_der_schichten_nicht(self):
        """Ohne Querlast gehen die Schichten in keine Rechnung ein, ihr Gewicht hält nichts an."""
        p, t = self.projekt(grundlage="statisch", R_ak=1000.0)
        pfahlschicht(p, t, "Torf", d=20.0, gamma=10.0, phi_k=20.0)
        t.kombination("K", N_Ed=100.0)
        self.assertEqual(dict(p.aufbauen().unfertige), {})

    def test_ohne_wasser_fehlt_es_nur(self):
        p = Projekt(name="Probe")
        t = p.pfahl("P", stahl=p.stahl("B500B").kennung, beton=p.beton("C30/37").kennung)
        pfahlschicht(p, t, "Kies", d=20.0)
        t.kombination("K", N_Ed=100.0)
        self.assertEqual(t.wasser, "")
        self.assertEqual(meldung(p), "Pfahl 'P': Wasser: noch kein Material gewählt.")

    def test_das_wasser_steht_in_der_herleitung(self):
        p, t = self.projekt(t_w=3.0)
        pfahlschicht(p, t, "Kies", d=20.0)
        t.kombination("K", N_Ed=100.0)
        aufbau = p.aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        pfahl = aufbau.bauteil("t1").objekt
        self.assertAlmostEqual(loesung.werte[pfahl.id_von("gamma_w")].groesse.si, 10e3)
        titel = [getattr(b, "titel", "") for b in loesung.protokoll.alle_bloecke()]
        self.assertIn("Raumlast des Grundwassers, «Wasser»", titel)


if __name__ == "__main__":
    unittest.main()
