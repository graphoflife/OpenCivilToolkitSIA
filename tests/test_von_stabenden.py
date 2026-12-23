"""
Die Kombinationen einer Verbindung aus einem Balkensystem: die Kräfte an den
gewählten Stabenden gegen die Handrechnung, mit ihren Vorzeichen, eben und im
Raum -- was die Verbindung nicht trägt, hält sie rot an, und was fehlt, steht
grau am Ort.
"""

import unittest

from opencivil.projekt import Projekt
from opencivil.projekt.beispiele import beispiel
from opencivil.projekt.datenfassung import verbindungen_vom_stabende
from opencivil.stabwerk.stabende import Endkraefte, Stabende, aeusserste
from opencivil.verbindungen.arten.stuetzenfuss import Querrichtung
from tests.test_verbindung_app import gerechnet, unfertig, urteile, zeichnung


def rahmen(raum=False, gelenk=True, profil=("IPE 300",), **linie):
    """
    Ein Träger von 6 m mit 10 kN/m zwischen zwei gelenkigen Lagern oder, ohne
    ``gelenk``, eingespannt; dazu ein Fahnenblech, noch ohne Stabende.
    """
    p = Projekt(name="Probe")
    stahl = p.baustahl("S235").kennung
    s = p.balkensystem3d("Raum") if raum else p.balkensystem("Eben")
    profil_ = s.stahlprofil("Träger", *profil)
    a, b = ((0, 0, 0), (6, 0, 0)) if raum else ((0, 0), (6, 0))
    l = s.linie(a, b, querschnitt=profil_, material=s.baustahl(stahl), gelenk_anfang=gelenk,
                gelenk_ende=gelenk, **linie)
    s.lager_an(a, "eingespannt")
    s.lager_an(b, "eingespannt")
    last = s.lastfall("Last")
    s.stablast(last, l, wert=10.0)
    s.kombination("GZT", (last, 1.35))
    v = p.verbindung("Knoten", stahl_traeger=stahl, stahl_tragend=stahl, stahl_blech=stahl)
    v.von_stabenden.system = s.kennung
    return p, s, v, last


def kraefte(p, v):
    """Je Name V, N und M in kN und kNm, gerundet."""
    return {name: tuple(round(x / 1e3, 6) + 0.0 for x in (k.V, k.N, k.M))
            for name, k in p.aufbauen().bauteil(v.kennung).aus_system.kraefte}


def hinweise(p, v):
    return p.aufbauen().bauteil(v.kennung).aus_system.hinweise


class TestEben(unittest.TestCase):

    def test_beide_enden_drueckt_die_last_gleich(self):
        """1.35 · 10 · 6/2 = 40.5 kN, an beiden Enden positiv."""
        p, s, v, _ = rahmen()
        v.von_stabenden.anfaenge = v.von_stabenden.enden = ["L1"]
        self.assertEqual(kraefte(p, v), {"GZT, L1 am Anfang": (40.5, 0.0, 0.0),
                                         "GZT, L1 am Ende": (40.5, 0.0, 0.0)})

    def test_wie_von_hand_eingegeben(self):
        p, s, v, _ = rahmen()
        v.von_stabenden.enden = ["L1"]
        aus = urteile(gerechnet(p), v)
        v.von_stabenden.system = ""
        v.kombination("GZT", V=40.5)
        self.assertEqual(aus, urteile(gerechnet(p), v))
        self.assertIn("Abscheren der Schrauben", aus)

    def test_neben_denen_von_hand(self):
        """Ein Name, den es von Hand schon gibt, bekommt eine Nummer: beide zählen."""
        p, s, v, _ = rahmen()
        v.kombination("GZT, L1 am Anfang", V=60.0)
        v.von_stabenden.anfaenge = ["L1"]
        self.assertEqual(list(kraefte(p, v)), ["GZT, L1 am Anfang (2)"])
        self.assertEqual([k.name for k in p.aufbauen().bauteil(v.kennung).objekt.kombinationen],
                         ["GZT, L1 am Anfang", "GZT, L1 am Anfang (2)"])
        self.assertEqual(len(v.kombinationen), 1)

    def test_ein_moment_haelt_sie_rot_an(self):
        """Eingespannt 13.5 · 6²/12 = 40.5 kNm: ein Fahnenblech nimmt es nicht auf."""
        p, s, v, _ = rahmen(gelenk=False)
        v.von_stabenden.anfaenge = ["L1"]
        grund, falsch = unfertig(p)[v.kennung]
        self.assertTrue(falsch)
        self.assertIn("in «GZT» wirkt M_y = -40.50 kNm (L1 am Anfang)", grund)

    def test_das_schlitzblech_nimmt_das_moment(self):
        """Am Anfang wie am Ende zieht die Einspannung oben, und V gibt Zug unten in den Stab hinein."""
        p, s, v, _ = rahmen(gelenk=False)
        holz = p.holz("GL24h").kennung
        w = p.verbindung("Holz", art="schlitzblech", holz=holz, stahl_blech=v.stahl_blech)
        w.von_stabenden.system = s.kennung
        w.von_stabenden.anfaenge = w.von_stabenden.enden = ["L1"]
        self.assertEqual(set(kraefte(p, w).values()), {(40.5, 0.0, -40.5)})

    def test_zug_bleibt_an_beiden_enden_zug(self):
        p, s, v, last = rahmen()
        s.lager.clear()
        s.lager_an((0, 0), "eingespannt")
        s.lager_an((6, 0), "verschieblich")
        s.knotenlast(last, (6, 0), wert=20.0, richtung="waagrecht")
        v.von_stabenden.anfaenge = ["L1"]
        (V, N, M), = kraefte(p, v).values()
        self.assertEqual((V, abs(N), M), (40.5, 27.0, 0.0))

    def test_quer_zum_steg_nimmt_ein_fahnenblech_nichts(self):
        """Biegt sich das Profil um seine schwache Achse, wirkt V längs der Flansche."""
        p, s, v, _ = rahmen(profil=("IPE 300", "z"))
        v.von_stabenden.anfaenge = ["L1"]
        grund, falsch = unfertig(p)[v.kennung]
        self.assertTrue(falsch)
        self.assertIn("V_z = 40.50 kN", grund)

    def test_nur_die_tragsicherheit(self):
        p, s, v, last = rahmen()
        v.von_stabenden.anfaenge = ["L1"]
        s.kombination("GZG", (last, 1.0), art="selten")
        self.assertEqual(list(kraefte(p, v)), ["GZT, L1 am Anfang"])
        del s.kombinationen[0]
        self.assertEqual(hinweise(p, v), ["Das Balkensystem «Eben» hat noch keine Kombination "
                                          "der Tragsicherheit."])


class TestRaum(unittest.TestCase):

    def test_wie_in_der_ebene(self):
        p, s, v, _ = rahmen(raum=True)
        v.von_stabenden.anfaenge = v.von_stabenden.enden = ["L1"]
        self.assertEqual(set(kraefte(p, v).values()), {(40.5, 0.0, 0.0)})

    def test_um_90_grad_gedreht_quer_zum_steg(self):
        p, s, v, _ = rahmen(raum=True, drehung=90.0)
        v.von_stabenden.anfaenge = ["L1"]
        self.assertIn("V_y = ", unfertig(p)[v.kennung][0])

    def test_ein_stuetzenfuss_laengs_der_flansche(self):
        """Er nimmt die Querkraft längs der Flansche, wenn er so steht -- sonst hält sie ihn an."""
        p, s, v, _ = rahmen(raum=True, drehung=90.0)
        fuss = p.verbindung("Fuss", art="stuetzenfuss", stahl_stuetze=v.stahl_blech,
                            stahl_blech=v.stahl_blech, beton=p.beton("C30/37").kennung,
                            stuetzenfuss={"richtung": "flansch", "stuetze": "IPE 300",
                                          "h_p": 400.0, "b_p": 250.0})
        fuss.von_stabenden.system = s.kennung
        fuss.von_stabenden.anfaenge = ["L1"]
        (V, N, M), = kraefte(p, fuss).values()
        self.assertEqual((abs(V), N, M), (40.5, 0.0, 0.0))
        fuss.stuetzenfuss.richtung = Querrichtung.STEG
        self.assertIn("V_y = ", unfertig(p)[fuss.kennung][0])


class TestWasFehlt(unittest.TestCase):

    def test_ohne_system_nichts(self):
        p, s, v, _ = rahmen()
        v.von_stabenden.system = ""
        v.kombination("GZT", V=10.0)
        self.assertIsNone(p.aufbauen().bauteil(v.kennung).aus_system)
        self.assertIsNone(zeichnung(p, v)["aus_system"])

    def test_noch_kein_ende(self):
        p, s, v, _ = rahmen()
        self.assertEqual(hinweise(p, v), ["Noch kein Stabende gewählt."])
        self.assertFalse(unfertig(p))

    def test_ein_geloeschter_stab(self):
        p, s, v, _ = rahmen()
        v.von_stabenden.anfaenge, v.von_stabenden.enden = ["L1", "L7"], ["L7"]
        self.assertEqual(hinweise(p, v), ["L7 ist im System kein Stab mehr."])
        self.assertEqual(len(kraefte(p, v)), 1)

    def test_ein_geloeschtes_system(self):
        p, s, v, _ = rahmen()
        p.balkensysteme.clear()
        self.assertEqual(hinweise(p, v), ["Das gewählte Balkensystem gibt es nicht mehr – ein "
                                          "anderes wählen."])

    def test_ein_anderes_profil(self):
        p, s, v, _ = rahmen(profil=("IPE 240",))
        v.von_stabenden.anfaenge = ["L1"]
        self.assertEqual(hinweise(p, v), ["L1 ist im Balkensystem ein IPE 240, hier ist IPE 300 "
                                          "gewählt."])
        # Er steht auch bei den Nachweisen, nicht nur in der Kachel.
        self.assertIn(hinweise(p, v)[0], p.aufbauen().bauteil(v.kennung).hinweise)


class TestAnzeige(unittest.TestCase):

    def test_das_beispiel(self):
        """
        Auflast 8 und Nutzlast 12 kN/m auf 6 m, dazu 42.2 kg/m: V = 3 · (1.35 ·
        8.42 + 1.5 · 12) = 88.1 kN. Jeder Nachweis zeigt nur die massgebende.
        """
        p = beispiel()
        v = next(e for e in p.verbindungen if e.name == "Träger im Stahlrahmen")
        daten = gerechnet(p)
        aus = daten["zeichendaten"][v.kennung]["aus_system"]
        self.assertAlmostEqual(max(k["V"] for k in aus["kraefte"]), 88.1, delta=0.05)
        self.assertGreater(aus["anzahl"], len(aus["kraefte"]))
        namen = [u["name"].split(" – ")[0] for u in daten["urteile"]
                 if u["raum"].startswith(f"verbindung.{v.kennung}.")]
        self.assertEqual(len(namen), len(set(namen)))

    def test_nur_die_massgebende_ist_hergeleitet(self):
        """Mit einer von Hand daneben: sie steht auch da, und die Zusammenfassung zeigt eine."""
        p, s, v, last = rahmen()
        s.kombination("Halb", (last, 0.5))
        v.von_stabenden.anfaenge = v.von_stabenden.enden = ["L1"]
        v.kombination("Von Hand", V=10.0)
        daten = gerechnet(p)
        titel = [b["text"] for b in daten["protokoll"] if b["art"] == "titel"]
        self.assertEqual([t for t in titel if t.startswith("Abscheren der Schrauben – ")],
                         ["Abscheren der Schrauben – Von Hand",
                          "Abscheren der Schrauben – GZT, L1 am Anfang"])
        self.assertIn("Massgebend von 4 Kombinationen aus dem Balkensystem: gerechnet sind alle, "
                      "hergeleitet ist nur diese.",
                      [b["text"] for b in daten["protokoll"] if b["art"] == "text"])
        faelle = [u["name"] for u in daten["urteile"] if u["name"].startswith("Abscheren")]
        self.assertEqual(faelle, ["Abscheren der Schrauben – GZT, L1 am Anfang"])

    def test_die_aeussersten(self):
        def k(N=0.0, V=0.0, M=0.0):
            return Endkraefte("K", Stabende("L1", False),
                              {"N": N, "V_y": 0.0, "V_z": V, "T": 0.0, "M_y": M, "M_z": 0.0})
        alle = [("a", k(1, 1)), ("b", k(-5, 2)), ("c", k(3, -9)), ("d", k(2, 3, -4)), ("e", k(2, 3))]
        self.assertEqual([n for n, _ in aeusserste(alle)], ["b", "c", "d"])
        self.assertEqual(aeusserste([]), [])

    def test_eine_alte_datei_bleibt(self):
        roh = {"verbindungen": [{"kennung": "j1"}]}
        self.assertEqual(verbindungen_vom_stabende(roh), (roh, []))


if __name__ == "__main__":
    unittest.main()
