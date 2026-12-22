"""
Die App «Schnee und Wind»: der Eintrag, wie er gebaut wird, seine Lasten als
Kennzahlen, was die Oberfläche zeichnet, und der Katalog. Die Schneelast
selbst prüft tests/test_schnee.py, die Windlast tests/test_wind.py.
"""

import json
import unittest

from opencivil.projekt import Projekt
from opencivil.projekt.schnee_wind import SchneeWindEintrag
from opencivil.web import dienst, katalogdaten


def gebaeude(**felder):
    p = Projekt(name="Probe")
    return p, p.lastgebaeude("Halle", **{"H_M": 600.0, "b": 30.0, "d": 15.0, "h": 10.0, "wind": "ohne",
                                          **felder})


def zeichnung(p, v):
    return dienst.ANFRAGEN["zeichnung"]({"projekt": p.als_dict(), "kennung": v.kennung})["zeichnung"]


def kennzahlen(p, v):
    """Je Kennzahl ihr Zeichen und ihr Wert in ihrer Einheit, auf drei Stellen."""
    a = p.aufbauen()
    loesung = a.werk.loese(*a.materialziele(), *a.ziele_von(v.kennung))
    return {k.definition.symbol: round(
        loesung.wert(k.definition.id).groesse.in_einheit(k.definition.einheit), 3)
        for k in a.bauteil(v.kennung).kennzahlen}


class TestKennzahlen(unittest.TestCase):
    def test_satteldach(self):
        p, v = gebaeude(alpha_2=45.0)
        self.assertEqual(kennzahlen(p, v), {
            "s_k": 1.576, "q_{k,1}": 1.26, "q_{k,2}": 0.63,
            r"\psi_0": 0.9, r"\psi_1": 0.583, r"\psi_2": 0.0})

    def test_mit_wind(self):
        p, v = gebaeude(alpha_2=45.0, wind="mit")
        self.assertEqual(list(kennzahlen(p, v).items())[-4:], [
            ("q_p", 0.902), ("Q_{k,1}", 194.902), ("Q_{k,2}", 83.715), ("Q_{k,3}", -174.622)])

    def test_dreieck_und_ueberhang_nur_wo_es_sie_gibt(self):
        p, v = gebaeude(H_M=1000.0, dachform="flach", hoehensprung="mit", delta_h=4.0)
        self.assertEqual(list(kennzahlen(p, v))[:5],
                         ["s_k", "q_k", r"q_{k,\max}", "l_s", r"Q_{k,\mathrm{U}}"])

    def test_die_herleitung_schreibt_jede_kennzahl(self):
        """Von jeder Kennzahl führt die Zusammenfassung zu ihrer Zeile."""
        p, v = gebaeude(H_M=1000.0, hoehensprung="mit", wind="mit")
        a = p.aufbauen()
        loesung = a.werk.loese(*a.materialziele(), *a.ziele_von(v.kennung))
        geschrieben = {g.wert_id for g in loesung.protokoll.gleichungen()}
        for k in a.bauteil(v.kennung).kennzahlen:
            self.assertIn(k.definition.id, geschrieben)


class TestAufbau(unittest.TestCase):
    def test_ueber_2000_m_unfertig_und_der_rest_rechnet(self):
        p, v = gebaeude(H_M=2400.0)
        w = p.lastgebaeude("Tal")
        antwort = dienst.bearbeite("rechnen", {"projekt": p.als_dict()})
        [(kennung, u)] = antwort.daten["unfertige"]["schnee_wind"].items()
        self.assertEqual((kennung, u["falsch"]), (v.kennung, True))
        self.assertIn("2000 m", u["grund"])
        self.assertTrue(zeichnung(p, w)["gerechnet"])
        z = zeichnung(p, v)
        self.assertFalse(z["gerechnet"])
        self.assertEqual(len(z["meldungen"]), 1)

    def test_niedriger_als_das_dach_ist_falsch(self):
        """Das Dach ist allein 4.0 m hoch; ohne Wind zählt h nicht, und der Schnee steht da."""
        p, v = gebaeude(alpha_2=45.0, wind="mit", h=3.0)
        [u] = p.aufbauen().unfertige.values()
        self.assertTrue(u.falsch)
        self.assertIn("4.00 m", str(u.grund))
        v.wind = "ohne"
        self.assertFalse(p.aufbauen().unfertige)

    def test_der_staudruck_von_hand(self):
        p, v = gebaeude(wind="mit", staudruck="eigen", q_p0=1.8)
        self.assertAlmostEqual(kennzahlen(p, v)["q_p"], 1.805, places=3)

    def test_neu_wie_die_oberflaeche(self):
        d = dienst.ANFRAGEN["eintrag_anlegen"]({"projekt": Projekt.neu().als_dict(),
                                                "liste": "schnee_wind"})
        [v] = [e for e in d["projekt"]["schnee_wind"] if e["kennung"] == d["kennung"]]
        self.assertEqual((v["name"], v["H_M"], v["dachform"]), ("Gebäude 1", 500.0, "sattel"))

    def test_hin_und_zurueck(self):
        p, v = gebaeude(zuschlag="+500", windlage="ausgesetzt", schneefang="mit", wind="mit",
                        gelaende="IIa", undichtheit="C", beiwerte="37")
        self.assertEqual(Projekt.aus_dict(p.als_dict()).schnee_wind, [v])
        self.assertIsInstance(v, SchneeWindEintrag)


class TestZeichnung(unittest.TestCase):
    def test_die_lasten_liegen_ueber_ihren_seiten(self):
        """Der First dort, wo sich 20° und 45° treffen: 15 · 1 / (0.364 + 1) = 11.0 m."""
        p, v = gebaeude(alpha_2=45.0)
        bilder = zeichnung(p, v)["schnee"]
        self.assertEqual(len(bilder), 3)
        links, rechts = bilder[0]["seiten"]
        self.assertAlmostEqual(links["bis"], 10.997, places=3)
        self.assertEqual((links["von"], links["bis"], rechts["bis"]), (0.0, rechts["von"], 15.0))

    def test_je_windrichtung_die_druecke(self):
        p, v = gebaeude(alpha_2=45.0)
        self.assertIsNone(zeichnung(p, v)["wind"])
        v.wind = "mit"
        richtungen = zeichnung(p, v)["wind"]["richtungen"]
        self.assertEqual([r["phi"] for r in richtungen], [0.0, 15.0, 45.0, 90.0, 180.0])
        self.assertEqual([round(q, 3) for q in richtungen[0]["aussen"]["A"]], [0.541, 0.541])
        self.assertEqual([round(q, 3) for q in richtungen[0]["innen"]], [0.09, -0.09])

    def test_ohne_neigung_der_first_in_der_mitte(self):
        p, v = gebaeude(alpha_1=0.0, alpha_2=0.0)
        self.assertEqual(zeichnung(p, v)["schnee"][0]["seiten"][0]["bis"], 7.5)


class TestKatalog(unittest.TestCase):
    def test_schalter_und_hilfe(self):
        katalog = json.loads(json.dumps(katalogdaten.katalog()["schnee_wind"], default=str))
        self.assertEqual([w["beschriftung"] for w in katalog["zuschlaege"]],
                         ["−200 m", "±0 m", "+200 m", "+400 m", "+500 m"])
        self.assertEqual([w["zeichen"] for w in katalog["dachformen"]],
                         ["dachform-flach", "dachform-sattel", "dachform-pult"])
        self.assertEqual(list(katalog["hilfe"]), ["ort", "gebaeude", "dach", "hoehensprung", "wind"])
        self.assertEqual([w["wert"] for w in katalog["gelaende"]], ["II", "IIa", "III", "IV"])
        self.assertEqual(len(katalog["beiwerte"]), 12)


if __name__ == "__main__":
    unittest.main()
