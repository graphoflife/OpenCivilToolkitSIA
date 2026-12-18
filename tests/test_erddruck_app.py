"""
Die App «Erddruck»: der Eintrag mit seinen Vorgaben, wie die Oberfläche ihn
anlegt, wie er gebaut wird -- unfertig, solange ihm etwas fehlt, rot, wo
sich etwas widerspricht --, seine Bemessungswerte als Kennzahlen, was die
Oberfläche zeichnet, der Katalog und die Beispiele. Die Rechnung selbst
prüft tests/test_erddruck.py.
"""

import json
import unittest

from opencivil.core.einheiten import KN_PRO_M
from opencivil.erddruck.wand import GAMMA_ERDDRUCK, GAMMA_WASSER, KEINE_SCHICHT, MU
from opencivil.erddruck.werk import befund_von
from opencivil.geotechnik import erddruck as regeln
from opencivil.projekt import Projekt
from opencivil.projekt.erddruck import ErddruckEintrag
from opencivil.projekt.lesen import widersprueche
from opencivil.web import dienst, katalogdaten
from opencivil.web.erddruckdaten import OHNE_KEIL_IN_RUHE


def wand(art="aktiv", grundwasser="ohne", **felder):
    """Ein Projekt mit einer Wand von 3 m in Sand, φ'_k = 30°, und das Wasser."""
    p = Projekt(name="Probe")
    p.fluessigkeit()
    sand = p.eigener_boden(phi_k=30.0, c_k=0.0, name="Sand")
    k = p.erddruck("Wand", art=art, grundwasser=grundwasser, **felder)
    k.schicht("Sand", d=3.0, boden=sand.kennung)
    return p, k


def zeichnung(p, k):
    """Was die Anfrage `zeichnung` der Oberfläche zu einer Wand gibt."""
    return dienst.ANFRAGEN["zeichnung"]({"projekt": p.als_dict(), "kennung": k.kennung})["zeichnung"]


def unfertig(p):
    """Je unfertiger Wand, warum, und ob es falsch ist -- wie die Zusammenfassung es zeigt."""
    antwort = dienst.bearbeite("rechnen", {"projekt": p.als_dict()})
    return {k: (u["grund"], u["falsch"]) for k, u in antwort.daten["unfertige"]["erddruecke"].items()}


def gerechnet(p, k):
    """Die Kennzahlen der Wand mit ihrem Wert in kN/m, dazu der Befund des Kerns -- auch er in kN und m."""
    a = p.aufbauen()
    loesung = a.werk.loese(*a.materialziele(), *a.ziele_von(k.kennung))
    teil = a.bauteil(k.kennung)
    werte = {kz.definition.symbol: loesung.wert(kz.definition.id).groesse.in_einheit(KN_PRO_M)
             for kz in teil.kennzahlen}
    return werte, befund_von(loesung, teil.objekt)


class TestEintrag(unittest.TestCase):
    def test_die_vorgaben_kommen_aus_dem_kern(self):
        e = ErddruckEintrag.neu("k1", "Wand")
        self.assertEqual((e.gamma_GQ, e.gamma_W, e.gamma_M, e.mu),
                         (GAMMA_ERDDRUCK, GAMMA_WASSER, regeln.GAMMA_M, MU))
        self.assertEqual([(s.name, s.d) for s in e.schichten], [("Schicht 1", 3.0)])

    def test_neu_mit_dem_ersten_boden_des_projekts(self):
        """Wie «+» und «+ Schicht» der Seite: jede Schicht nimmt den ersten Boden, die Wand das Wasser."""
        p = Projekt.neu()
        d = dienst.ANFRAGEN["eintrag_anlegen"]({"projekt": p.als_dict(), "liste": "erddruecke"})
        d = dienst.ANFRAGEN["schicht_anlegen"]({"projekt": d["projekt"], "kennung": d["kennung"]})
        [k] = d["projekt"]["erddruecke"]
        boden = next(m["kennung"] for m in d["projekt"]["materialien"] if m["art"] == "boden")
        wasser = next(m["kennung"] for m in d["projekt"]["materialien"]
                      if m["art"] == "fluessigkeit")
        self.assertEqual([(s["name"], s["boden"]) for s in k["schichten"]],
                         [("Schicht 1", boden), ("Schicht 2", boden)])
        self.assertEqual(k["wasser"], wasser)

    def test_ohne_keil_weist_schon_das_feld_ab(self):
        """α + β ausserhalb ±90°: rot am Eintrag und unfertig, mit dem Satz des Kerns."""
        p, k = wand(alpha=50.0, beta=45.0)
        grund = ("Mit α = 50.0° und β = 45.0° schliessen Wand und Gelände keinen Keil ein – "
                 "α + β muss zwischen −90° und 90° liegen")
        self.assertEqual([(f.falsch, str(f)) for f in widersprueche(k, "Wand")],
                         [(True, f"Wand: {grund}.")])
        self.assertEqual(unfertig(p), {k.kennung: (grund, True)})


class TestAufbau(unittest.TestCase):
    def test_ohne_schicht_fehlt_sie_nur(self):
        p = Projekt(name="Probe")
        k = p.erddruck("Wand")
        self.assertEqual(unfertig(p), {k.kennung: (KEINE_SCHICHT.rstrip("."), False)})

    def test_ein_boden_ohne_festigkeit_ist_falsch(self):
        """Der Boden ist gewählt, trägt aber nicht so: das ist zu ändern, nicht zu ergänzen."""
        p = Projekt(name="Probe")
        boden = p.eigener_boden(phi_k=0.0, c_k=0.0, name="Brei")
        k = p.erddruck("Wand")
        k.schicht("Oben", d=3.0, boden=boden.kennung)
        [(grund, falsch)] = unfertig(p).values()
        self.assertTrue(falsch)
        self.assertIn("«Brei»", grund)

    def test_der_rest_rechnet_weiter(self):
        p, k = wand()
        p.erddruck("Leer")
        self.assertEqual(list(unfertig(p).values()), [(KEINE_SCHICHT.rstrip("."), False)])
        werte, befund = gerechnet(p, k)
        self.assertTrue(befund.gerechnet)

    def test_die_bemessungswerte(self):
        """Aktiv ohne Wasser zwei Kennzahlen, mit Wasser drei; je der Wert des Kerns mal γ."""
        p, k = wand()
        werte, befund = gerechnet(p, k)
        e = befund.charakteristisch.erddruck
        self.assertEqual(list(werte), ["E_{h,d}", "E_{v,d}"])
        self.assertAlmostEqual(werte["E_{h,d}"], GAMMA_ERDDRUCK * e.h)
        self.assertAlmostEqual(werte["E_{v,d}"], GAMMA_ERDDRUCK * e.v)
        p, k = wand(grundwasser="mit", t_w=1.0)
        werte, befund = gerechnet(p, k)
        self.assertEqual(list(werte), ["E_{h,d}", "E_{v,d}", "W_{h,d}"])
        # Das Wasser von 1 m bis 3 m: 10 · 2² / 2 = 20 kN/m, mal γ_W.
        self.assertAlmostEqual(werte["W_{h,d}"], GAMMA_WASSER * 20.0)

    def test_der_erdwiderstand(self):
        """Passiv heissen sie R: ein Widerstand, durch γ_M geteilt."""
        p, k = wand("passiv")
        werte, befund = gerechnet(p, k)
        self.assertEqual(list(werte), ["R_{h,d}", "R_{v,d}"])
        self.assertAlmostEqual(werte["R_{h,d}"],
                               befund.charakteristisch.erddruck.h / regeln.GAMMA_M)

    def test_ohne_wasser_am_spiegel_unter_dem_fuss(self):
        """Ein Spiegel unter dem Fuss drückt nicht auf die Wand: keine Kennzahl für ihn."""
        p, k = wand(grundwasser="mit", t_w=5.0)
        werte, _ = gerechnet(p, k)
        self.assertEqual(list(werte), ["E_{h,d}", "E_{v,d}"])


class TestZeichnung(unittest.TestCase):
    def test_aktiv(self):
        p, k = wand(q_Q=10.0)
        z = zeichnung(p, k)
        self.assertTrue(z["gerechnet"])
        self.assertEqual([(s["oben"], s["unten"]) for s in z["strecken"]], [(0.0, 3.0)])
        self.assertGreater(z["strecken"][0]["e_q"][0], 0.0)
        self.assertEqual([c["art"] for c in z["kraefte"]], ["erddruck"])
        self.assertFalse(z["keil"]["gestrichelt"])
        # Kopf, Fuss, dann das Gelände: ein Dreieck.
        self.assertEqual(z["keil"]["ecken"][:2], [[0.0, 0.0], [0.0, 3.0]])
        self.assertEqual(len(z["keil"]["ecken"]), 3)
        self.assertEqual(z["ohne_keil"], "")

    def test_erhoeht_aktiv_gestrichelt(self):
        """Der Boden gleitet nicht: der Keil zeigt nur, wo der aktive Erddruck ihn gleiten liesse."""
        p, k = wand("erhoeht")
        self.assertTrue(zeichnung(p, k)["keil"]["gestrichelt"])

    def test_in_ruhe_ohne_keil(self):
        """Statt des Keils der Satz, der am Ort sagt, warum keiner da ist."""
        p, k = wand("ruhe")
        z = zeichnung(p, k)
        self.assertIsNone(z["keil"])
        self.assertEqual(z["ohne_keil"], str(OHNE_KEIL_IN_RUHE))

    def test_mit_wasser(self):
        p, k = wand(grundwasser="mit", t_w=1.0)
        z = zeichnung(p, k)
        self.assertEqual([(s["oben"], s["unten"]) for s in z["strecken"]], [(0.0, 1.0), (1.0, 3.0)])
        self.assertEqual([s["w"] for s in z["strecken"]], [[0.0, 0.0], [0.0, 20.0]])
        [_, w] = z["kraefte"]
        self.assertEqual((w["art"], w["zeichen_h"]), ("wasser", "W_h,k"))
        self.assertAlmostEqual(w["z"], 1.0 + 2.0 * 2.0 / 3.0)

    def test_unfertig_nur_die_meldung(self):
        """Die Wand selbst zeichnet die Seite aus dem Eintrag; vom Kern kommt nur, was fehlt."""
        p = Projekt(name="Probe")
        z = zeichnung(p, p.erddruck("Wand"))
        self.assertFalse(z["gerechnet"])
        self.assertEqual((z["strecken"], z["kraefte"], z["keil"]), ([], [], None))
        self.assertEqual([(m["text"], m["fehler"], m["unfertig"]) for m in z["meldungen"]],
                         [(str(KEINE_SCHICHT), False, True)])


class TestKatalog(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.katalog = json.loads(json.dumps(katalogdaten.katalog()["erddruck"], default=str))

    def test_die_zugzone_nur_mit_aktivem_erddruck(self):
        """Die Seite zeigt den Schalter der Zugzone, wo der Kern sie liest."""
        self.assertEqual({a["wert"]: a["zugzone"] for a in self.katalog["arten"]},
                         {"aktiv": True, "erhoeht": True, "ruhe": False, "passiv": False})

    def test_jede_art_mit_bild(self):
        self.assertEqual([a["zeichen"] for a in self.katalog["arten"]],
                         ["erddruckart-aktiv", "erddruckart-erhoeht", "erddruckart-ruhe",
                          "erddruckart-passiv"])

    def test_die_hilfe_je_kapitel(self):
        self.assertEqual(list(self.katalog["hilfe"]),
                         ["wand", "gelaende", "schichten", "grundwasser", "erddruck", "bemessung"])
        for kapitel, hilfe in self.katalog["hilfe"].items():
            with self.subTest(kapitel=kapitel):
                self.assertTrue(hilfe["zeilen"])
                for zeichen, satz in hilfe["zeilen"]:
                    self.assertTrue(zeichen and satz)
                    self.assertNotIn("--", satz)


class TestBeispiele(unittest.TestCase):
    def test_kellerwand_und_stuetzmauer(self):
        p = Projekt.beispiel().ohne_sandboxen()
        self.assertEqual([(k.name, k.art.value) for k in p.erddruecke],
                         [("Kellerwand", "ruhe"), ("Stützmauer", "passiv")])
        keller, mauer = p.erddruecke
        z = zeichnung(p, keller)
        self.assertEqual([c["art"] for c in z["kraefte"]], ["erddruck", "wasser"])
        self.assertEqual(z["ohne_keil"], str(OHNE_KEIL_IN_RUHE))
        self.assertIsNotNone(zeichnung(p, mauer)["keil"])

    def test_im_pruefprojekt_auch_was_fehlt(self):
        p = Projekt.jeder_nachweis().ohne_sandboxen()
        nur = Projekt(name=p.name, materialien=p.materialien, erddruecke=p.erddruecke)
        self.assertEqual([grund for grund, _ in unfertig(nur).values()],
                         [KEINE_SCHICHT.rstrip(".")])


if __name__ == "__main__":
    unittest.main()
