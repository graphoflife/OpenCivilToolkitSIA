"""
tests/test_umhuellende.py -- der kleinste und der grösste Wert über mehrere Kombinationen.

Geprüft gegen das Naheliegende: jede Kombination für sich, an jeder Stelle.
"""

import unittest

from opencivil.projekt import Projekt
from opencivil.stabwerk import umhuellende as uh
from opencivil.stabwerk.umhuellende import Umfang
from opencivil.web import dienst


def zweifeldtraeger(raum=False):
    """
    Zwei Felder zu 6 m, ständig 5 kN/m, in jedem Feld eine Nutzlast Büro von
    10 kN/m, der Schnee als Einzellast im ersten: dort springt die Querkraft.
    Dazu eine Kombination von Hand.
    """
    p = Projekt.neu()
    s = (p.balkensystem3d if raum else p.balkensystem)("Träger")
    q = s.querschnitt("Q", "rechteck", b=300.0, h=500.0)
    beton = s.beton(p.beton("C30/37"))
    orte = [(x, 0, 0) if raum else (x, 0) for x in (0, 6, 12)]
    felder = [s.linie(a, b, querschnitt=q, material=beton) for a, b in zip(orte, orte[1:])]
    for ort, art in zip(orte, ("eingespannt", "verschieblich", "verschieblich")):
        s.lager_an(ort, art)
    s.automatisch = True
    g = s.lastfall("g", einwirkung="staendig")
    links = s.lastfall("links", einwirkung="nutzlast", kategorie="B")
    rechts = s.lastfall("rechts", einwirkung="nutzlast", kategorie="C")
    schnee = s.lastfall("s", einwirkung="schnee")
    for feld in felder:
        s.stablast(g, feld, wert=5.0)
    s.stablast(links, felder[0], wert=10.0)
    s.stablast(rechts, felder[1], wert=10.0)
    s.stablast(schnee, felder[0], "einzellast", 12.0, stelle=25.0)
    s.kombination("Hand", (g, 1.35), (links, 2.0), art="tragsicherheit")
    return p, s


def befund_von(p, s):
    ergebnis = p.rechnen()
    return ergebnis.loesung.befunde[ergebnis.aufbau.bauteil(s.kennung).objekt.rechnung.id]


class TestGegenJedeEinzeln(unittest.TestCase):
    def pruefen(self, raum, groessen):
        p, s = zweifeldtraeger(raum)
        befund = befund_von(p, s)
        faelle = uh.kombinationen_im(Umfang.TRAGSICHERHEIT, befund.gerechnet.kombinationen)
        self.assertEqual(faelle[0], "Hand")
        self.assertGreater(len(faelle), 10)
        for groesse in groessen:
            extreme = uh.extremwerte_je_stab(befund, faelle, groesse)
            for stab, stellen in uh.linien(befund, faelle, groesse, 24).items():
                verlaeufe = {f: befund.verlaeufe(f)[stab] for f in faelle}
                self.assertGreaterEqual(len(stellen), 25)
                for i, h in enumerate(stellen):
                    links = i + 1 < len(stellen) and stellen[i + 1].x == h.x
                    werte = {f: v.bei(h.x, links=links)[groesse] for f, v in verlaeufe.items()}
                    for (wert, fall), soll in ((h.kleinst, min(werte.values())),
                                               (h.groesst, max(werte.values()))):
                        self.assertAlmostEqual(wert, soll, places=5)
                        self.assertAlmostEqual(werte[fall], soll, places=5)
                # Genau: aus den Extremwerten jedes Falls, nicht aus den Stellen.
                e = extreme[stab]
                self.assertAlmostEqual(e.kleinst.wert, min(v.extrem(groesse).kleinst[1]
                                                           for v in verlaeufe.values()), places=6)
                self.assertAlmostEqual(e.groesst.wert, max(v.extrem(groesse).groesst[1]
                                                           for v in verlaeufe.values()), places=6)
                self.assertTrue(any(abs(h.x - e.groesst.x) < 1e-9 for h in stellen))

    def test_in_der_ebene(self):
        self.pruefen(False, ("M_y", "V_z", "N", "f_z"))

    def test_im_raum(self):
        self.pruefen(True, ("M_y", "M_z", "V_z", "f_y", "f_z"))

    def test_die_lager(self):
        p, s = zweifeldtraeger()
        befund = befund_von(p, s)
        faelle = uh.kombinationen_im(Umfang.TRAGSICHERHEIT, befund.gerechnet.kombinationen)
        kraefte = {f: {k.wo: k.werte for k in befund.lagerkraefte(befund.ergebnis.fall(f))} for f in faelle}
        lager = uh.lager(befund, faelle)
        self.assertEqual(len(lager), 3)
        for h in lager:
            for i, ((w0, f0), (w1, f1)) in enumerate(zip(h.kleinst, h.groesst)):
                werte = [k[h.lager.wo][i] for k in kraefte.values()]
                self.assertAlmostEqual(w0, min(werte), places=6)
                self.assertAlmostEqual(w1, max(werte), places=6)
                self.assertAlmostEqual(kraefte[f1][h.lager.wo][i], w1, places=6)
                self.assertAlmostEqual(kraefte[f0][h.lager.wo][i], w0, places=6)

    def test_die_strengste_durchbiegung(self):
        p, s = zweifeldtraeger()
        befund = befund_von(p, s)
        faelle = uh.kombinationen_im(Umfang.SELTEN, befund.gerechnet.kombinationen)
        felder = uh.strengste_felder(befund, faelle, ["f_z"])
        self.assertEqual({f.feld.name for f, _ in felder}, {"L1", "L2"})
        for f, fall in felder:
            einzeln = [max(abs(w) for _, w in (e.kleinst, e.groesst))
                       for e in (befund.extreme(x, "f_z")[f.stab] for x in faelle)]
            self.assertAlmostEqual(abs(f.wert), max(einzeln), places=9)
            self.assertIn("GZG selten", fall)


class TestWelcheZaehlen(unittest.TestCase):
    def setUp(self):
        self.p, self.s = zweifeldtraeger()
        self.kombinationen = befund_von(self.p, self.s).gerechnet.kombinationen

    def test_je_umfang_seine_arten(self):
        im = {u: uh.kombinationen_im(u, self.kombinationen) for u in Umfang}
        self.assertEqual(set(im[Umfang.GEBRAUCH]),
                         {*im[Umfang.SELTEN], *im[Umfang.HAEUFIG], *im[Umfang.QUASISTAENDIG]})
        self.assertEqual(len(im[Umfang.TRAGSICHERHEIT]) + len(im[Umfang.GEBRAUCH]),
                         len(self.kombinationen))
        self.assertEqual(im[Umfang.EIGEN], [])

    def test_die_eigene_wahl(self):
        namen = ["GZT: links", "Hand", "gibt es nicht"]
        self.assertEqual(uh.kombinationen_im(Umfang.EIGEN, self.kombinationen, namen),
                         ["Hand", "GZT: links"])


class TestBericht(unittest.TestCase):
    def test_nur_massgebende_sind_ausgeschrieben(self):
        p, s = zweifeldtraeger()
        befund = befund_von(p, s)
        text = p.rechnen().markdown()
        bestimmt = uh.massgebende(befund, befund.gerechnet.kombinationen, ["N", "V_z", "M_y"], ["f_z"])
        for k in befund.gerechnet.kombinationen:
            titel = f"Kombination «{k.name}»\n"
            self.assertEqual(titel in text, k.name in bestimmt or k.name == "Hand", k.name)
        self.assertIn("Umhüllende GZT", text)
        self.assertIn("Ausgeschrieben sind die Lastfälle", text)

    def test_eine_einzige_von_hand_hat_keine(self):
        p, s = zweifeldtraeger()
        s.automatisch = False
        text = p.rechnen().markdown()
        self.assertNotIn("Umhüllende", text)
        self.assertIn("Kombination «Hand»", text)


class TestAmDienst(unittest.TestCase):
    def fragen(self, p, s, **felder):
        return dienst.bearbeite("umhuellende", {"projekt": p.als_dict(), "kennung": s.kennung, **felder})

    def test_das_bild(self):
        p, s = zweifeldtraeger()
        a = self.fragen(p, s, umfang="umhuellende:tragsicherheit", groessen=["M"])
        self.assertEqual(a.status, 200, a.daten)
        h = a.daten["huelle"]
        linie = h["staebe"]["L1"]["linien"]["M"]
        x, klein, k, gross, g = linie["stellen"][0]
        self.assertEqual(x, 0.0)
        self.assertLessEqual(klein, gross)
        self.assertLess(max(k, g), len(h["faelle"]))
        self.assertAlmostEqual(h["grenzen"]["M"]["groesst"]["wert"],
                               max(s["linien"]["M"]["groesst"][1] for s in h["staebe"].values()))
        self.assertEqual({l["wo"] for l in h["lagerkraefte"]}, {"A1 (K1)", "A2 (K2)", "A3 (K3)"})
        lager = h["lagerkraefte"][1]
        self.assertEqual(lager["massgebend"]["R_z"], lager["groesst"]["R_z"])

    def test_eigene_wahl_und_keine(self):
        p, s = zweifeldtraeger()
        a = self.fragen(p, s, umfang="umhuellende:eigen", groessen=["M"], auswahl=["Hand"])
        self.assertEqual(a.daten["huelle"]["faelle"], ["Hand"])
        a = self.fragen(p, s, umfang="umhuellende:eigen", groessen=["M"])
        self.assertEqual((a.daten["huelle"]["faelle"], a.daten["huelle"]["staebe"]), ([], {}))

    def test_falsche_fragen(self):
        p, s = zweifeldtraeger()
        a = self.fragen(p, s, umfang="umhuellende:tragsicherheit", groessen=["M_z"])
        self.assertEqual(a.status, 400)
        self.assertIn("«M_z»", a.daten["fehler"])
        decke = p.decke("D")
        a = dienst.bearbeite("umhuellende", {"projekt": p.als_dict(), "kennung": decke.kennung,
                                             "umfang": "umhuellende:selten"})
        self.assertEqual(a.status, 400)
        self.assertIn("Balkensystem", a.daten["fehler"])

    def test_die_uebersicht_fasst_zusammen(self):
        p, s = zweifeldtraeger()
        u = dienst.bearbeite("rechnen", {"projekt": p.als_dict()}).daten["zeichendaten"][s.kennung]["uebersicht"]
        self.assertEqual([f["name"] for f in u["faelle"]], ["g", "links", "rechts", "s", "Hand"])
        self.assertEqual([h["name"] for h in u["huellen"]],
                         ["Umhüllende GZT", "Umhüllende GZG selten", "Umhüllende GZG häufig",
                          "Umhüllende GZG quasi-ständig"])
        self.assertEqual(u["huellen"][0]["felder"], [])
        self.assertTrue(u["huellen"][1]["felder"][0]["fall"].startswith("GZG selten"))
        # Eine gebildete für sich: ihr Bild bringt die Werte mit.
        a = dienst.bearbeite("zeichnung", {"projekt": p.als_dict(), "kennung": s.kennung,
                                           "fall": "GZT: links"}).daten["im_fall"]
        self.assertEqual(a["werte"]["name"], "GZT: links")
        self.assertIn("L1", a["werte"]["staebe"])

    def test_die_wahl_bleibt_beim_speichern(self):
        p, s = zweifeldtraeger()
        s.diagramm(Umfang.EIGEN.value, "M", auswahl=["LK1"])
        self.assertEqual(Projekt.aus_dict(p.als_dict()).balkensysteme[0], s)


if __name__ == "__main__":
    unittest.main()
