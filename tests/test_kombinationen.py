"""
Kombinationen, die sich aus den Einwirkungen selbst bilden
(opencivil/einwirkungen/kombinationen.py), und die Nutzlasten dazu
(opencivil/einwirkungen/nutzlast.py). Die Zahlen sind von Hand gerechnet
oder an der Seite der Norm gelesen: SIA 260:2013, Tabellen 1 und 2,
SIA 261:2020, Tabelle 8.
"""

import unittest

from opencivil.einwirkungen.kombinationen import (
    HOECHSTENS, Einwirkung, Einwirkungsfall, Grenzzustand, anzahl, bilden, psi_schnee,
)
from opencivil.einwirkungen.nutzlast import Kategorie, Nutzung
from opencivil.einwirkungen.wind import PSI as PSI_WIND
from opencivil.projekt import Projekt, ProjektFehler
from opencivil.projekt.aufbau.faelle import faelle_von
from opencivil.projekt.balkensystem import BalkensystemEintrag
from opencivil.projekt.einwirkungen import EinwirkungsfallEintrag
from opencivil.web import dienst


def fall(kennung, einwirkung, psi=(1.0, 1.0, 1.0), **felder):
    art = Einwirkung(einwirkung)
    return Einwirkungsfall(kennung, kennung, art, psi, gruppe="" if art is Einwirkung.STAENDIG
                           else felder.pop("gruppe", art.value), **felder)


def nutzlast(kennung, kategorie="B"):
    k = Kategorie(kategorie)
    return fall(kennung, "nutzlast", k.psi, gruppe=f"nutzlast {k.value}")


def schnee(kennung, h_0=500.0):
    return fall(kennung, "schnee", psi_schnee(h_0))


def wind(kennung):
    return fall(kennung, "wind", PSI_WIND)


def je_art(faelle):
    heraus = {a: [] for a in Grenzzustand}
    for k in bilden(faelle):
        heraus[k.art].append(k)
    return heraus


class TestBilden(unittest.TestCase):
    #: Der Dachträger aus dem Plan: g = 5, q = 10 (Büro), s = 1.5 kN/m auf 500 m.
    FAELLE = [fall("g", "staendig"), nutzlast("q"), schnee("s")]
    LASTEN = {"g": 5.0, "q": 10.0, "s": 1.5}

    def last(self, k):
        return sum(self.LASTEN[lf] * b for lf, b in k.faktoren.items())

    def test_der_dachtraeger_von_hand(self):
        summen = {k.name: self.last(k) for k in bilden(self.FAELLE)}
        for name, soll in (("GZT: q + s", 1.35 * 5 + 1.5 * 10 + 0.88 * 1.5),
                           ("GZT: s + q", 1.35 * 5 + 1.5 * 1.5 + 0.7 * 10),
                           ("GZG selten: q + s", 5 + 10 + 0.88 * 1.5),
                           ("GZG häufig: q", 5 + 0.5 * 10),
                           ("GZG quasi-ständig: q", 5 + 0.3 * 10)):
            with self.subTest(name):
                self.assertAlmostEqual(summen[name], soll)
        self.assertAlmostEqual(max(summen.values()), 23.07)

    def test_unter_1000_m_ist_der_schnee_nicht_quasi_staendig(self):
        """ψ₂ = 1 − 1000/h₀ wäre auf 500 m negativ: null, der Schnee fehlt dort."""
        for k in je_art(self.FAELLE)[Grenzzustand.QUASISTAENDIG]:
            self.assertNotIn("s", k.faktoren)

    def test_zweiundvierzig(self):
        """
        Zwei ständige, Nutzlast, Schnee, Wind von links und von rechts. Von
        Hand: je Zusammenstellung so viele wie darin führen können. Ohne
        Wind 1 + 1 + 1 + 2 = 5, je Windrichtung 1 + 2 + 2 + 3 = 8, zusammen
        21, und das für 1.35 und für 0.80.
        """
        faelle = [fall("g", "staendig"), fall("a", "staendig"), nutzlast("q"), schnee("s"),
                  wind("wl"), wind("wr")]
        je = je_art(faelle)
        self.assertEqual(len(je[Grenzzustand.TRAGSICHERHEIT]), 42)
        self.assertEqual(len(je[Grenzzustand.SELTEN]), 21)
        for k in bilden(faelle):
            self.assertFalse({"wl", "wr"} <= set(k.faktoren), k.name)
        alle = bilden(faelle)
        self.assertEqual(len({k.name for k in alle}), len(alle))
        self.assertEqual(len({k.kennung for k in alle}), len(alle))

    def test_staendige_alle_gleich(self):
        """Fussnote 1 der Tabelle 1: die ganze ständige Last nimmt den einen oder den anderen."""
        faelle = [fall("g", "staendig"), fall("a", "staendig"), nutzlast("q")]
        self.assertEqual({(k.faktoren["g"], k.faktoren["a"])
                          for k in je_art(faelle)[Grenzzustand.TRAGSICHERHEIT]},
                         {(1.35, 1.35), (0.80, 0.80)})

    def test_dieselbe_kategorie_ist_eine_einwirkung(self):
        """Zwei Felder Büro führen zusammen, beide mit 1.5; ein Laden daneben begleitet mit ψ₀."""
        faelle = [nutzlast("q1"), nutzlast("q2"), nutzlast("laden", "D")]
        gzt = [k.faktoren for k in je_art(faelle)[Grenzzustand.TRAGSICHERHEIT]]
        self.assertIn({"q1": 1.5, "q2": 1.5}, gzt)
        self.assertIn({"q1": 1.5}, gzt)
        self.assertIn({"q1": 1.5, "q2": 1.5, "laden": 0.7}, gzt)
        self.assertNotIn({"q1": 1.5, "q2": 0.7}, gzt)

    def test_eigene_beiwerte(self):
        """Wasserdruck mit γ = 1.2 und ψ = 0.7, neben einer Nutzlast."""
        faelle = [nutzlast("q"), Einwirkungsfall("w", "w", Einwirkung.EIGEN, (0.7, 0.7, 0.7), 1.2)]
        gzt = [k.faktoren for k in je_art(faelle)[Grenzzustand.TRAGSICHERHEIT]]
        self.assertIn({"w": 1.2, "q": 0.7}, gzt)
        self.assertIn({"q": 1.5, "w": 0.7}, gzt)

    def test_nur_die_verlangten_arten(self):
        self.assertEqual({k.art for k in bilden(self.FAELLE, [Grenzzustand.TRAGSICHERHEIT])},
                         {Grenzzustand.TRAGSICHERHEIT})

    def test_die_anzahl_ist_nie_zu_klein(self):
        for faelle in (self.FAELLE, [], [fall("g", "staendig")], [wind("w1"), wind("w2")],
                       [nutzlast(f"q{i}") for i in range(4)] + [schnee("s", 1500.0), wind("w")]):
            with self.subTest([f.name for f in faelle]):
                self.assertGreaterEqual(anzahl(faelle), len(bilden(faelle)))
        self.assertGreater(anzahl([nutzlast(f"q{i}") for i in range(30)]), HOECHSTENS)


class TestNutzlast(unittest.TestCase):
    def test_die_werte_der_tabelle(self):
        """SIA 261:2020, Tabelle 8, an der Seite gelesen: q_k in kN/m² und Q_k in kN."""
        self.assertEqual({n.value: (n.q, n.Q) for n in Nutzung},
                         {"A1": (2.0, 2.0), "A2": (3.0, 2.0), "A3": (4.0, 2.0), "B": (3.0, 2.0),
                          "C1": (3.0, 4.0), "C2": (4.0, 4.0), "C3": (5.0, 4.0), "D": (5.0, 4.0),
                          "F": (2.0, 20.0), "G": (5.0, 90.0), "H": (0.4, 1.0)})

    def test_die_psi_der_tabelle(self):
        """SIA 260:2013, Tabelle 2."""
        self.assertEqual({k.value: tuple(k.psi) for k in Kategorie},
                         {"A": (0.7, 0.5, 0.3), "B": (0.7, 0.5, 0.3), "C": (0.7, 0.7, 0.6),
                          "D": (0.7, 0.7, 0.6), "E": (1.0, 0.9, 0.8), "F": (0.7, 0.7, 0.6),
                          "G": (0.7, 0.5, 0.3), "H": (0.0, 0.0, 0.0)})


def traeger(**nutzung):
    """Ein Balken von 6 m: 5 kN/m ständig von Hand, dazu Büro auf 4 m Breite: 3 · 4 = 12 kN/m."""
    p = Projekt("Kombinationen")
    s = p.balkensystem("Träger")
    g = s.lastfall("g", einwirkung="staendig")
    q = s.lastfall("q", einwirkung="nutzlast", kategorie="B")
    b = s.querschnitt("B1", b=200.0, h=400.0)
    l = s.linie((0, 0), (6, 0), querschnitt=b, material=s.eigenes_material("Holz", E=11000.0))
    s.lager_an((0, 0), "gelenkig")
    s.lager_an((6, 0), "verschieblich")
    s.stablast(g, l, wert=5.0, wert_b=5.0)
    s.stablast(q, l, aus={"quelle": "nutzlast", "nutzung": "B", "breite": 4.0, **nutzung})
    s.automatisch = True
    return p, s


def lagerkraft(p, s, name):
    """Die Summe der Lagerkräfte eines Falls in kN."""
    a = p.aufbauen()
    r = a.bauteil(s.kennung).objekt.rechnung
    e = a.werk.loese(*a.materialziele(), r.id).befunde[r.id].ergebnis
    return sum(w[1] for w in e.fall(name).lagerkraefte.values()) / 1e3


class TestAmBauteil(unittest.TestCase):
    def hinweise(self, p, s):
        return [m.text for m in p.aufbauen().bauteil(s.kennung).objekt.meldungen]

    def test_der_balken_rechnet_sie(self):
        p, s = traeger()
        self.assertAlmostEqual(lagerkraft(p, s, "q"), 12.0 * 6.0)
        self.assertAlmostEqual(lagerkraft(p, s, "GZT: q"), (1.35 * 5.0 + 1.5 * 12.0) * 6.0)
        self.assertAlmostEqual(lagerkraft(p, s, "GZG häufig: q"), (5.0 + 0.5 * 12.0) * 6.0)
        self.assertEqual(self.hinweise(p, s), [])

    def test_von_hand_bleibt_daneben(self):
        """Eigene Kombinationen stehen zuerst und rechnen wie die gebildeten (Benutzer, 2026-12-22)."""
        p, s = traeger()
        s.kombination("Umbau", ("LF1", 1.1), ("LF2", 0.4), art="selten")
        self.assertEqual(faelle_von(s, {}).kombinationen[0].name, "Umbau")
        self.assertAlmostEqual(lagerkraft(p, s, "Umbau"), (1.1 * 5.0 + 0.4 * 12.0) * 6.0)
        self.assertAlmostEqual(lagerkraft(p, s, "GZT: q"), (1.35 * 5.0 + 1.5 * 12.0) * 6.0)

    def test_ausgeschaltet_nur_die_von_hand(self):
        _, s = traeger()
        s.automatisch = False
        s.kombination("Umbau", ("LF1", 1.0))
        faelle = faelle_von(s, {})
        self.assertEqual(([k.name for k in faelle.kombinationen], faelle.gebildet), (["Umbau"], None))

    def test_offen_haelt_sie_an(self):
        """Sonst fehlte die Last in jeder Kombination, ohne dass es jemand sähe."""
        p, s = traeger()
        s.lastfaelle[1].einwirkung = Einwirkung.OFFEN
        self.assertEqual(faelle_von(s, {}).kombinationen, [])
        self.assertTrue(any("«q» noch wählen" in h for h in self.hinweise(p, s)))
        self.assertAlmostEqual(lagerkraft(p, s, "q"), 12.0 * 6.0)
        # Ein leerer Lastfall fehlt niemandem.
        s.lastfaelle[1].einwirkung = Einwirkung.NUTZLAST
        s.lastfall("leer")
        self.assertEqual(self.hinweise(p, s), [])

    def test_zu_viele_sagen_es(self):
        p, s = traeger()
        for i in range(12):
            s.lastfall(f"Feld {i}", einwirkung="nutzlast")
        self.assertEqual(faelle_von(s, {}).kombinationen, [])
        self.assertTrue(any("Lastfälle zusammenlegen" in h for h in self.hinweise(p, s)))

    def test_eine_last_im_falschen_lastfall(self):
        p, s = traeger(nutzung="D")
        self.assertEqual(sum("liegt eine Last aus einer anderen Einwirkung" in h
                             for h in self.hinweise(p, s)), 1)

    def test_der_schnee_nimmt_die_hoehe_des_gebaeudes(self):
        """Auf 1500 m ist ψ₀ = 1 − 60/1500 = 0.96; von Hand stünden 500 m da."""
        p, s = traeger()
        haus = p.lastgebaeude("Hütte", H_M=1500.0, b=30.0, d=15.0, h=10.0, alpha_1=20.0, alpha_2=20.0)
        lf = s.lastfall("s", einwirkung="schnee")
        self.assertAlmostEqual(self.beiwert(p, s), 0.88)
        s.stablast(lf, s.linien[0], aus={"quelle": "schnee", "gebaeude": haus.kennung, "breite": 5.0})
        h_0 = p.aufbauen().bauteil(haus.kennung).objekt.schnee.ort.h_0
        self.assertAlmostEqual(self.beiwert(p, s), 1.0 - 60.0 / h_0)

    def beiwert(self, p, s):
        gebildet = p.aufbauen().bauteil(s.kennung).objekt.gebildet
        return next(k for k in gebildet.kombinationen if k.name == "GZT: q + s").faktoren["LF3"]

    def test_gespeichert_ist_keine(self):
        p, s = traeger()
        p.rechnen()
        wieder = Projekt.aus_dict(p.als_dict()).balkensysteme[0]
        self.assertEqual((wieder.kombinationen, wieder.automatisch), ([], True))
        self.assertEqual(wieder, s)

    def test_grenzen_am_feld(self):
        with self.assertRaisesRegex(ProjektFehler, "einwirkung"):
            BalkensystemEintrag(kennung="b", name="B").lastfall("x", einwirkung="regen")
        self.assertIs(EinwirkungsfallEintrag(eigengewicht=True).wirkt, Einwirkung.STAENDIG)

    def test_die_herleitung_nennt_regel_und_beiwerte(self):
        p, _ = traeger()
        text = p.rechnen().markdown()
        for stueck in ("Kombinationen aus den Einwirkungen", "SIA 260:2013, 4.4.4.4, Gl. (21)",
                       "GZG quasi-ständig: q"):
            self.assertIn(stueck, text)


class TestAmDienst(unittest.TestCase):
    def test_die_zeichendaten_nennen_sie(self):
        p, s = traeger()
        a = dienst.bearbeite("rechnen", {"projekt": p.als_dict()})
        self.assertEqual(a.status, 200, a.daten)
        auto = a.daten["zeichendaten"][s.kennung]["automatik"]
        self.assertEqual(auto["grund"], "")
        self.assertIn("ψ₀ 0.70", auto["lastfaelle"]["LF2"]["text"])
        k = next(k for k in auto["kombinationen"] if k["name"] == "GZT: q")
        self.assertEqual((k["art"], k["faktoren"]), ("tragsicherheit", {"LF1": 1.35, "LF2": 1.5}))

        b = dienst.bearbeite("kombination_uebernehmen", {
            "projekt": p.als_dict(), "kennung": s.kennung, "name": k["name"], "art": k["art"],
            "faktoren": k["faktoren"]})
        self.assertEqual(b.status, 200, b.daten)
        neu = Projekt.aus_dict(b.daten["projekt"]).balkensysteme[0].kombinationen
        self.assertEqual([(x.name, x.art.value, x.faktoren) for x in neu],
                         [("GZT: q (Kopie)", "tragsicherheit", k["faktoren"])])

    def test_ausgeschaltet_nennt_keine(self):
        p, s = traeger()
        s.automatisch = False
        a = dienst.bearbeite("rechnen", {"projekt": p.als_dict()})
        self.assertIsNone(a.daten["zeichendaten"][s.kennung]["automatik"])


if __name__ == "__main__":
    unittest.main()
