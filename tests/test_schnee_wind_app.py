"""
Die App «Schnee und Wind»: der Eintrag, wie er gebaut wird, seine Lasten als
Kennzahlen, was die Oberfläche zeichnet, und der Katalog. Die Schneelast
selbst prüft tests/test_schnee.py.
"""

import json
import unittest

from opencivil.projekt import Projekt
from opencivil.projekt.schnee_wind import SchneeWindEintrag
from opencivil.web import dienst, katalogdaten


def gebaeude(**felder):
    p = Projekt(name="Probe")
    return p, p.lastgebaeude("Halle", **{"H_M": 600.0, "b": 30.0, "d": 15.0, **felder})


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

    def test_dreieck_und_ueberhang_nur_wo_es_sie_gibt(self):
        p, v = gebaeude(H_M=1000.0, dachform="flach", hoehensprung="mit", delta_h=4.0)
        self.assertEqual(list(kennzahlen(p, v))[:5],
                         ["s_k", "q_k", r"q_{k,\max}", "l_s", r"Q_{k,\mathrm{U}}"])

    def test_die_herleitung_schreibt_jede_kennzahl(self):
        """Von jeder Kennzahl führt die Zusammenfassung zu ihrer Zeile."""
        p, v = gebaeude(H_M=1000.0, hoehensprung="mit")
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

    def test_neu_wie_die_oberflaeche(self):
        d = dienst.ANFRAGEN["eintrag_anlegen"]({"projekt": Projekt.neu().als_dict(),
                                                "liste": "schnee_wind"})
        [v] = [e for e in d["projekt"]["schnee_wind"] if e["kennung"] == d["kennung"]]
        self.assertEqual((v["name"], v["H_M"], v["dachform"]), ("Gebäude 1", 500.0, "sattel"))

    def test_hin_und_zurueck(self):
        p, v = gebaeude(zuschlag="+500", windlage="ausgesetzt", schneefang="mit")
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
        self.assertEqual(list(katalog["hilfe"]), ["ort", "gebaeude", "dach", "hoehensprung"])


if __name__ == "__main__":
    unittest.main()
