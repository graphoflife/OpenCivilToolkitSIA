"""
Die Wand aus Mauerwerk, Schritt 14f: Konstruktion und Brand. Mindestdicke,
Überbindemass und Deckeneinbindung nach SIA 266:2015, Kapitel 5, gegen die
Handrechnung; der Feuerwiderstand nach Tabelle 10 -- welche Zeile gilt, der
Verputz, die Ausnutzung über 0.6, schmale Pfeiler und schlanke Wände -- und
was die Oberfläche davon zeigt.
"""

import unittest

from opencivil.core.protokoll import StillesProtokoll, Zwischenwerte
from opencivil.mauerwerk import brand
from opencivil.mauerwerk.modell import Kombinationsart
from opencivil.projekt import Projekt
from opencivil.projekt.feldkatalog import feldangaben
from opencivil.projekt.mauerwerk import MauerwerkEintrag, rechteck
from opencivil.web.mauerwerkdaten import katalog
from tests.test_mauerwerk import befund, zeichnung
from tests.test_mauerwerk_nachweise import urteile


def wand(p, sorte="MB", breite=2.0, hoehe=2.6, q=30.0, **felder):
    """
    Eine Wand aus ``sorte``, ``breite`` × ``hoehe`` m, Fuss gelenkig, mit den
    Fällen einer frischen Wand und der Auflast ``q`` in kN/m an der Krone --
    ohne Last trägt sie nur ihr Eigengewicht.
    """
    p.mauerwerk(sorte)
    w = p.wand("Wand", **{"t": 150, **felder})
    w.wand(rechteck(0, 0, breite, hoehe))
    w.frische_faelle()
    if q:
        w.linienlast(w.lastfaelle[1], (0, hoehe), (breite, hoehe), wert=q)
    return w


def grad(p, w, name):
    """Der Erfüllungsgrad des Urteils ``name`` der Wand -- «Feuerwiderstand – P1 – …»."""
    return urteile(p, w)[name].erfuellungsgrad.si


class TestMindestdicke(unittest.TestCase):
    """SIA 266:2015, 5.1.3.1."""

    def test_eine_tragende_wand(self):
        """2.6 m hoch: h_w/28 = 92.9 mm, also gilt 115 mm -- 150/115."""
        p = Projekt(name="Probe")
        w = wand(p)
        self.assertAlmostEqual(grad(p, w, "Mindestdicke – Wand"), 150 / 115, places=6)

    def test_eine_hohe_wand(self):
        """4.2 m hoch: h_w/28 = 150 mm -- eine Wand von 125 mm ist zu dünn."""
        p = Projekt(name="Probe")
        w = wand(p, hoehe=4.2, t=125)
        self.assertAlmostEqual(grad(p, w, "Mindestdicke – Wand"), 125 / 150, places=6)

    def test_eine_schubwand(self):
        """Schiebt eine Last die Wand in ihrer Ebene, gilt 150 mm."""
        p = Projekt(name="Probe")
        w = wand(p, t=125)
        w.punktlast(w.lastfaelle[1], (2, 2.6), wert=0, H=10)
        self.assertAlmostEqual(grad(p, w, "Mindestdicke – Wand"), 125 / 150, places=6)

    def test_eine_wand_ohne_last(self):
        """Trägt sie nur ihr Eigengewicht, gilt keine Mindestdicke."""
        p = Projekt(name="Probe")
        w = wand(p, q=0.0, t=100)
        self.assertNotIn("Mindestdicke – Wand", urteile(p, w))


class TestUeberbindemass(unittest.TestCase):
    """SIA 266:2015, 5.1.1.2 und 5.1.1.3."""

    def test_laengs_ein_fuenftel_der_steinlaenge(self):
        """Steine von 300 mm: ü ≥ 60 mm -- 50 mm sind zu wenig."""
        p = Projekt(name="Probe")
        w = wand(p, l_St=300, ue=50)
        self.assertAlmostEqual(grad(p, w, "Überbindemass – Wand"), 50 / 60, places=6)

    def test_im_verband_auch_quer(self):
        """Quer 30 mm gegen 40 mm: strenger als längs 150 gegen 60 mm."""
        p = Projekt(name="Probe")
        w = wand(p, mauerung="verband", ue_q=30)
        self.assertAlmostEqual(grad(p, w, "Überbindemass – Wand"), 30 / 40, places=6)

    def test_nie_mehr_als_ein_stein(self):
        """Das Feld weist ein Überbindemass ab, länger als der Stein -- schon in der Maske."""
        self.assertEqual(feldangaben(MauerwerkEintrag)["ue"]["bis_feld"]["feld"], "l_St")
        p = Projekt(name="Probe")
        w = wand(p, l_St=200, ue=250)
        self.assertIn("Überbindemass ü", p.aufbauen().unfertige[w.kennung].grund)


class TestDeckeneinbindung(unittest.TestCase):
    """SIA 266:2015, 5.1.3.4."""

    def test_eine_duenne_aussenwand_traegt_die_decke_ganz(self):
        """t_w = 150 mm: die Decke bindet ganz ein -- 120 von 150 mm genügen nicht."""
        p = Projekt(name="Probe")
        w = wand(p, decke="teilweise", a_D=120)
        self.assertAlmostEqual(grad(p, w, "Deckeneinbindung – Wand"), 120 / 150, places=6)

    def test_eine_dickere_mindestens_120_mm(self):
        p = Projekt(name="Probe")
        w = wand(p, t=175, decke="teilweise", a_D=125)
        self.assertAlmostEqual(grad(p, w, "Deckeneinbindung – Wand"), 125 / 120, places=6)

    def test_tiefer_als_die_wand_dick_ist(self):
        p = Projekt(name="Probe")
        w = wand(p, t=175, decke="teilweise", a_D=200)
        u = urteile(p, w)["Deckeneinbindung – Wand"]
        self.assertEqual(u.stand, "offen")
        self.assertIn("grösser als die Wand dick ist", u.begruendung)

    def test_nur_bei_teilweise_eingebundener_decke(self):
        for decke in ("innen", "ganz"):
            with self.subTest(decke=decke):
                p = Projekt(name="Probe")
                w = wand(p, decke=decke)
                self.assertNotIn("Deckeneinbindung – Wand", urteile(p, w))


class TestTabelle10(unittest.TestCase):
    """Die Werte der Tabelle 10 (SIA 266:2015, S. 35), am Seitenbild abgelesen."""

    def test_einige_werte(self):
        for zeile, sorte, verputzt, minuten, mm in (
                ("R", "MB", False, 90, 175), ("R", "MBL", True, 240, 250),
                ("R", "MCL", False, 30, 150), ("REI", "MC", False, 90, 150),
                ("REI", "MK", True, 120, 125), ("EI", "MPL", True, 240, 125),
                ("EI", "MB", False, 30, 60), ("EI", "MK", True, 60, 75)):
            with self.subTest(zeile=zeile, sorte=sorte, verputzt=verputzt, minuten=minuten):
                self.assertAlmostEqual(brand.t_F(zeile, sorte, verputzt, minuten) * 1e3, mm)

    def test_jede_zeile_waechst_mit_der_dauer(self):
        for (zeile, sorte), (ohne, mit) in brand.TABELLE_10.items():
            with self.subTest(zeile=zeile, sorte=sorte):
                self.assertEqual(list(ohne), sorted(ohne))
                self.assertEqual(list(mit), sorted(mit))
                self.assertTrue(all(m <= o for o, m in zip(ohne, mit)))


class TestBauteil(unittest.TestCase):
    """Welche Zeile gilt (4.6.1.3) -- tragend sagen die Lasten."""

    def test_die_zeilen(self):
        for q, raumabschluss, zeile in ((30.0, "nein", "R"), (30.0, "ja", "REI"),
                                        (0.0, "ja", "EI"), (0.0, "nein", None)):
            with self.subTest(q=q, raumabschluss=raumabschluss):
                p = Projekt(name="Probe")
                w = wand(p, q=q, raumabschluss=raumabschluss, feuerwiderstand="60")
                self.assertEqual(brand.bauteil(befund(p, w).wand), zeile)

    def test_ohne_zeile_kein_nachweis(self):
        p = Projekt(name="Probe")
        w = wand(p, q=0.0, feuerwiderstand="60")
        self.assertFalse(any(n.startswith("Feuerwiderstand") for n in urteile(p, w)))
        self.assertIn("keine Dicke", befund(p, w).zum_brand[0].text)

    def test_ohne_anforderung_nichts(self):
        p = Projekt(name="Probe")
        w = wand(p)
        self.assertFalse(any(n.startswith("Feuerwiderstand") for n in urteile(p, w)))
        self.assertEqual(befund(p, w).zum_brand, [])


class TestFeuerwiderstand(unittest.TestCase):
    """SIA 266:2015, 4.6.2: Gl. (24) bis (26), mit den Regeln 4.6.2.2 bis 4.6.2.5."""

    NAME = "Feuerwiderstand – P1 – GZG quasi-ständig"

    def ausnutzung(self, p, w):
        """E_d/R_d der ersten Stelle, aus der Rechnung des Nachweises."""
        aufbau = p.aufbauen()
        n = next(n for f, _, n in aufbau.teile[w.kennung].nachweise if f == "mw_feuerwiderstand")
        return n.ausnutzung(StillesProtokoll(), Zwischenwerte("probe"), befund(p, w), n.stellen[0])

    def test_wenig_ausgenutzt(self):
        """R 60 aus MB, ohne Verputz: t_F = 125 mm -- 150/125."""
        p = Projekt(name="Probe")
        w = wand(p, feuerwiderstand="60")
        self.assertLess(self.ausnutzung(p, w), brand.AUSNUTZUNG)
        self.assertAlmostEqual(grad(p, w, self.NAME), 150 / 125, places=6)

    def test_stark_ausgenutzt(self):
        """
        Über 0.6 die kleinere Dicke aus R 90, 175 mm, und aus 125 + 25 mm:
        150 mm -- 150/150.
        """
        p = Projekt(name="Probe")
        w = wand(p, q=400.0, feuerwiderstand="60")
        self.assertGreater(self.ausnutzung(p, w), brand.AUSNUTZUNG)
        self.assertAlmostEqual(grad(p, w, self.NAME), 1.0, places=6)

    def test_stark_ausgenutzt_in_der_hoechsten_klasse(self):
        """R 240 aus MB: über 0.6 bleibt nur 350 + 25 mm."""
        p = Projekt(name="Probe")
        w = wand(p, q=2000.0, t=350, feuerwiderstand="240")
        self.assertGreater(self.ausnutzung(p, w), brand.AUSNUTZUNG)
        self.assertAlmostEqual(grad(p, w, self.NAME), 350 / 375, places=6)

    def test_mit_verputz(self):
        """Beidseitig verputzt und vollfugig: R 60 aus MB mit Verputz, 115 mm."""
        p = Projekt(name="Probe")
        w = wand(p, feuerwiderstand="60", verputz="beidseitig", stossfugen="vollfugig")
        self.assertAlmostEqual(grad(p, w, self.NAME), 150 / 115, places=6)

    def test_der_verputz_zaehlt_nur_vollfugig(self):
        p = Projekt(name="Probe")
        w = wand(p, feuerwiderstand="60", verputz="beidseitig")
        self.assertAlmostEqual(grad(p, w, self.NAME), 150 / 125, places=6)
        self.assertTrue(any("Verputz zählt nicht" in m.text for m in befund(p, w).zum_brand))

    def test_ein_schmaler_pfeiler(self):
        """
        REI 60 aus MB, ohne Verputz. P1, 0.3 m breit, ist ein Pfeiler: Zeile R,
        t_F = 125 mm, Gl. (26) mit b_F = 600 mm: 300 · 150 gegen 600 · 125 =
        0.6. P2, 1 m breit, bleibt in der Zeile REI: 150/115.
        """
        p = Projekt(name="Probe")
        w = wand(p, breite=2.5, q=10.0, feuerwiderstand="60", raumabschluss="ja")
        w.oeffnung(rechteck(0.3, 0, 1.5, 2.1))
        self.assertAlmostEqual(grad(p, w, self.NAME), 0.6, places=6)
        self.assertAlmostEqual(grad(p, w, "Feuerwiderstand – P2 – GZG quasi-ständig"),
                               150 / 115, places=6)

    def test_zu_schlank_fuer_die_tabelle(self):
        """h_w = 3 m > 28 · 100 mm: Tabelle 10 gilt nicht -- offen."""
        p = Projekt(name="Probe")
        w = wand(p, hoehe=3.0, t=100, feuerwiderstand="30")
        u = urteile(p, w)[self.NAME]
        self.assertEqual(u.stand, "offen")
        self.assertIn("Tabelle 10 nicht", u.begruendung)

    def test_eine_unbelastete_wand(self):
        """EI 90 aus MP, ohne Verputz: 100 mm, an der ganzen Wand -- und bis 40 · t_w hoch."""
        p = Projekt(name="Probe")
        w = wand(p, sorte="MP", q=0.0, t=100, hoehe=4.0, feuerwiderstand="90",
                 raumabschluss="ja")
        self.assertAlmostEqual(grad(p, w, "Feuerwiderstand – Wand"), 1.0, places=6)

    def test_ohne_kombination_des_gebrauchs(self):
        """Einer tragenden Wand fehlen die Lasten im Brand: kein Nachweis, ein grauer Hinweis."""
        p = Projekt(name="Probe")
        w = wand(p, feuerwiderstand="60")
        w.kombinationen = [k for k in w.kombinationen if k.art is not Kombinationsart.GEBRAUCH]
        self.assertFalse(any(n.startswith("Feuerwiderstand") for n in urteile(p, w)))
        self.assertTrue(befund(p, w).zum_brand[-1].unfertig)


class TestOberflaeche(unittest.TestCase):
    """Was die Kacheln «Konstruktion» und «Brand» vom Kern bekommen."""

    def test_die_klasse_und_die_hinweise(self):
        p = Projekt(name="Probe")
        w = wand(p, feuerwiderstand="90", raumabschluss="ja")
        d = zeichnung(p, w)
        self.assertEqual(d["brandklasse"], "REI 90")
        self.assertIn("REI 90 nach Tabelle 10", d["zum_brand"][0]["text"])

    def test_ein_urteil_der_ganzen_wand_ohne_kombination(self):
        """Der Titel eines Urteils der ganzen Wand nennt keine Kombination."""
        p = Projekt(name="Probe")
        w = wand(p, hoehe=4.2, t=125)
        self.assertEqual(zeichnung(p, w)["urteile"]["Wand"]["titel"],
                         "Mindestdicke: nicht erfüllt, 0.83")

    def test_die_schalter(self):
        k = katalog()
        self.assertEqual([s["wert"] for s in k["feuerwiderstand"]],
                         ["keiner", "30", "60", "90", "120", "180", "240"])
        self.assertEqual([s["wert"] for s in k["decke"]], ["innen", "ganz", "teilweise"])
        self.assertTrue(all(s["titel"] for liste in ("raumabschluss", "verputz")
                            for s in k[liste]))


if __name__ == "__main__":
    unittest.main()
