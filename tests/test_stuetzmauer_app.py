"""
Die App «Stützmauer»: der Eintrag mit seinen Vorgaben, wie er gebaut wird --
unfertig, solange ihm etwas fehlt, rot, wo sich etwas widerspricht --, der
Grundbruch und die Setzung, die er bindet, die Zeichnung, der Katalog und
die Beispiele. Die Rechnung selbst prüft tests/test_stuetzmauer.py.
"""

import json
import unittest

from opencivil.projekt import Projekt
from opencivil.projekt.lesen import widersprueche
from opencivil.projekt.stuetzmauer import StuetzmauerEintrag
from opencivil.stuetzmauer.kraefte import Beiwerte, Sohlfall
from opencivil.web import dienst, katalogdaten


def mauer(**felder):
    """Ein Projekt mit einer Mauer der Vorgaben in Kies, φ'_k = 35°, auf demselben Boden."""
    p = Projekt(name="Probe")
    p.beton("C30/37")
    p.stahl()
    p.fluessigkeit()
    kies = p.eigener_boden(name="Kies", gamma=20.0, gamma_g=21.0, phi_k=35.0, M_E=50.0,
                           M_E_strich=150.0)
    z = p.stuetzmauer("Mauer", **felder)
    z.schicht("Kies", d=10.0, boden=kies.kennung)
    p.gebundene_vergeben()
    return p, z


def gerechnet(p):
    antwort = dienst.bearbeite("rechnen", {"projekt": p.als_dict()})
    assert antwort.status == 200, antwort.daten
    return antwort.daten


def unfertig(p):
    return {k: (u["grund"], u["falsch"]) for k, u in gerechnet(p)["unfertige"]["stuetzmauern"].items()}


def urteile(daten, raum):
    """Je Nachweis eines Raums sein Name, ohne seinen Fall, und sein Erfüllungsgrad."""
    return {u["name"].split(" – ")[0]: float(u["erfuellungsgrad"].replace("∞", "inf"))
            for u in daten["urteile"] if u["raum"].startswith(raum)}


class TestEintrag(unittest.TestCase):

    def test_die_vorgaben_kommen_aus_dem_kern(self):
        e, b = StuetzmauerEintrag.neu("z1", "Mauer"), Beiwerte()
        self.assertEqual({n: getattr(e, n) for n in vars(b)}, vars(b))
        self.assertEqual([(s.name, s.d) for s in e.schichten], [("Schicht 1", 10.0)])

    def test_neu_mit_den_materialien_des_projekts(self):
        """Wie «+» der Seite: der erste Beton, das Wasser und der erste Boden -- und sie rechnet."""
        d = dienst.ANFRAGEN["eintrag_anlegen"]({"projekt": Projekt.neu().als_dict(),
                                                "liste": "stuetzmauern"})
        [z] = d["projekt"]["stuetzmauern"]
        art = {m["kennung"]: m["art"] for m in d["projekt"]["materialien"]}
        self.assertEqual([art[z["beton"]], art[z["wasser"]], art[z["schichten"][0]["boden"]]],
                         ["beton", "fluessigkeit", "boden"])
        self.assertTrue(z["grundbruch"] and z["setzung"])

    def test_die_form_weist_schon_das_feld_ab(self):
        for felder, wort in (({"h_F": 4.0}, "bleibt nichts"), ({"d_o": 0.5}, "dicker als unten"),
                             ({"t": 4.5}, "stützte nichts")):
            with self.subTest(wort):
                p, z = mauer(**felder)
                [fehler] = widersprueche(z, "Mauer")
                self.assertTrue(fehler.falsch)
                self.assertIn(wort, str(fehler))
                [(_, falsch)] = unfertig(p).values()
                self.assertTrue(falsch)


class TestAufbau(unittest.TestCase):

    def test_die_beiden_gebundenen_hinter_der_mauer(self):
        p, z = mauer()
        aufbau = p.aufbauen()
        self.assertEqual([t.kennung for t in aufbau.bauteile()], [z.kennung, z.grundbruch, z.setzung])
        self.assertEqual(set(aufbau.gebunden), {z.grundbruch, z.setzung})

    def test_die_kennungen_bleiben(self):
        p, z = mauer()
        vorher = (z.grundbruch, z.setzung)
        p.gebundene_vergeben()
        self.assertEqual((z.grundbruch, z.setzung), vorher)
        self.assertEqual(len({*vorher, z.kennung}), 3)

    def test_der_grundbruch_wie_ein_freier(self):
        """Ein freier Grundbruch mit N, T und M der Sohle gibt dieselben Widerstände."""
        p, z = mauer()
        aufbau = p.aufbauen()
        befund = aufbau.werk.loese(*aufbau.alle_ziele()).befunde[
            aufbau.bauteil(z.kennung).objekt.rechnung.id]
        frei = p.grundbruch("Frei", boden=z.schichten[0].boden, form="streifen", b=3.4, t=z.t, t1=z.t)
        for fall in (Sohlfall.SUP, Sohlfall.INF):
            s = befund.sohlen[fall]
            frei.kombination(str(fall.beschriftung), N_Ed=s.N, T_Ed=s.H, M_b=s.M)
        daten = gerechnet(p)
        gebunden, eigen = (urteile(daten, f"grundbruch.{k}.") for k in (z.grundbruch, frei.kennung))
        self.assertEqual(gebunden, {n: eigen[n] for n in ("Grundbruch", "Gleiten")})

    def test_ohne_schicht_fehlt_sie_nur(self):
        p = Projekt(name="Probe")
        p.beton("C30/37")
        p.fluessigkeit()
        z = p.stuetzmauer("Leer")
        [(grund, falsch)] = unfertig(p).values()
        self.assertIn("noch keine Schicht", grund)
        self.assertFalse(falsch)
        self.assertEqual(list(unfertig(p)), [z.kennung])

    def test_schichten_nicht_bis_unter_die_sohle(self):
        p, z = mauer()
        z.schichten[0].d = 3.0
        [(grund, falsch)] = unfertig(p).values()
        self.assertIn("die Schichten enden 3.00 m unter der Oberkante", grund)
        self.assertFalse(falsch)

    def test_ein_gelaende_steiler_als_der_boden_ist_falsch(self):
        p, _ = mauer(beta=36.0)
        [(_, falsch)] = unfertig(p).values()
        self.assertTrue(falsch)

    def test_die_schichten_vorn_beginnen_am_gelaende_vorn(self):
        """Die Hinterfüllung über dem Gelände vorn trägt in Grundbruch und Setzung nicht."""
        p, z = mauer()
        ton = p.eigener_boden(name="Ton", gamma=20.0, gamma_g=21.0, phi_k=30.0, M_E=20.0)
        z.schichten[0].d = 5.0
        z.schicht("Ton", d=6.0, boden=ton.kennung)
        aufbau = p.aufbauen()
        setzung = aufbau.gebunden[z.setzung].eintrag
        # Die Sohle liegt 4 m tief: 1 m Kies bleibt, darunter der Ton.
        self.assertEqual([(s.name, round(s.d, 9)) for s in setzung.schichten],
                         [("Kies", 1.0), ("Ton", 6.0)])
        self.assertEqual(aufbau.gebunden[z.grundbruch].eintrag.t, z.t)


class TestZeichnung(unittest.TestCase):

    def zeichnung(self, p, z):
        return dienst.ANFRAGEN["zeichnung"]({"projekt": p.als_dict(),
                                             "kennung": z.kennung})["zeichnung"]

    def test_gewichte_faelle_und_druckfigur(self):
        z = self.zeichnung(*mauer())
        self.assertTrue(z["gerechnet"])
        self.assertEqual([k["zeichen"] for k in z["koerper"]], ["G_W", "G_F", "G_B", "G_V"])
        self.assertEqual([f["fall"] for f in z["faelle"]], [f.value for f in Sohlfall])
        for f in z["faelle"]:
            with self.subTest(f["fall"]):
                xs = [x for x, _ in f["verlauf"]]
                self.assertEqual((xs[0], xs[-1]), (0.0, 3.4))
                self.assertAlmostEqual(max(s for _, s in f["verlauf"]), f["groesste"], places=6)
                self.assertEqual((f["strecken"][0]["oben"], f["strecken"][-1]["unten"]), (0.0, 4.0))
        self.assertEqual([f["art"] for f in z["faelle"]],
                         ["aktiv", "aktiv", "aktiv", "erhöht aktiv", "erhöht aktiv"])

    def test_am_hang_beginnt_die_figur_ueber_der_mauer(self):
        z = self.zeichnung(*mauer(beta=10.0))
        self.assertAlmostEqual(z["faelle"][0]["strecken"][0]["oben"], -2.4 * 0.17632698, places=6)

    def test_kippt_sie_ohne_pressung(self):
        """Verlässt die Resultierende die Sohle, sagt es die Legende, und das Kippen ist nicht erfüllt."""
        p, z = mauer(l_H=0.2, l_V=0.0)
        fall = next(f for f in self.zeichnung(p, z)["faelle"] if f["fall"] == "kippen")
        self.assertEqual((fall["verlauf"], fall["groesste"]), ([], None))
        self.assertLess(urteile(gerechnet(p), f"stuetzmauer.{z.kennung}.")["Kippen der Mauer"], 1.0)

    def test_unfertig_nur_die_meldung(self):
        p, z = mauer()
        z.schichten = []
        d = self.zeichnung(p, z)
        self.assertFalse(d["gerechnet"])
        self.assertEqual((d["koerper"], d["faelle"]), ([], []))


class TestKatalog(unittest.TestCase):

    def test_die_wahlen_und_die_hilfe(self):
        k = json.loads(json.dumps(katalogdaten.katalog()["stuetzmauer"], default=str))
        self.assertEqual([d["zeichen"] for d in k["druecke"]],
                         ["erddruckart-aktiv", "erddruckart-erhoeht", "erddruckart-ruhe"])
        self.assertEqual(list(k["hilfe"]), ["form", "form_gewicht", "gelaende", "schichten", "grundwasser",
                                            "kopf", "erddruck", "erddruck_gewicht", "bewehrung",
                                            "beiwerte", "geotechnik"])
        self.assertEqual([b["zeichen"] for b in k["bauarten"]],
                         ["mauerart-winkel", "mauerart-gewicht"])


class TestBeispiele(unittest.TestCase):

    def test_das_beispiel_ist_erfuellt(self):
        """Die beiden Mauern des Startprojekts mit Grundbruch und Setzung: alles grün."""
        p = Projekt.beispiel()
        daten = gerechnet(p)
        for z, im_beton in zip(p.stuetzmauern, (
                ["Biegung", "Querkraft", "Druckzonenhöhe", "Sprödes Versagen",
                 "Mindestbewehrung gegen Risse"],
                ["Exzentrischer Druck in der Mauer", "Klaffende Fuge in der Mauer",
                 "Abscheren in der Mauer"]), strict=True):
            with self.subTest(z.name):
                eigene = urteile(daten, f"stuetzmauer.{z.kennung}.")
                eigene.update(urteile(daten, f"grundbruch.{z.grundbruch}."))
                eigene.update(urteile(daten, f"setzung.{z.setzung}."))
                self.assertEqual(list(eigene), ["Kippen der Mauer", "Resultierende im Kern",
                                                *im_beton, "Grundbruch", "Gleiten", "Setzung"])
                self.assertGreaterEqual(min(eigene.values()), 1.0)

    def test_das_pruefprojekt(self):
        """Mit Hang, Wasser und Erdwiderstand, undrainiert im Ruhedruck, an den Boden gelehnt -- und eine ohne Schicht."""
        p = Projekt.jeder_nachweis()
        hang, ton, lehnt, leer = p.stuetzmauern
        self.assertTrue(hang.erdwiderstand and hang.grundwasser.value == "mit" and hang.beta)
        self.assertEqual((ton.verhalten.value, ton.druck.value), ("undrainiert", "ruhe"))
        self.assertEqual((lehnt.bauart.value, lehnt.a_H < 0.0), ("gewicht", True))
        self.assertEqual(leer.schichten, [])


if __name__ == "__main__":
    unittest.main()
