"""
Das Knicken wählt zweimal: womit es die Verformung rechnet (e_2d) und womit
der Querschnitt widersteht (N_Rd bei M_Ed = N_Ed·e_tot).

Wählt es für den Widerstand dasselbe wie die Tragsicherheit, ist es deren
Linie -- einmal gerechnet, einmal hergeleitet. Sonst baut es eine eigene,
mit eigener Herleitung, und im Diagramm steht sie neben der massgebenden.
"""

import unittest
from dataclasses import replace

from opencivil.core.einheiten import EINHEITSLOS, Groesse
from opencivil.querschnitt.gesetzwahl import Rechenart, Rechenarten, Rechenwahl
from opencivil.nachweis.resistenzlinie import Ebenenlinie
from opencivil.projekt import (
    KnickEintrag, KnickVerformungswahl, KnickWiderstandswahl, Projekt, ProjektFehler,
    RechenwahlEintrag,
)
from opencivil.nachweis.knicken import KRIECHEN
from opencivil.projekt.mappe import projekt_aus_datei
from opencivil.web import diagrammdaten, dienst
from opencivil.web.katalogdaten import katalog

STUETZE = KnickEintrag("Stütze", N_Ed=-800.0, M_Ed_1=20.0, laenge=4.0, knicklaenge=4.0)


def beide(satz: str) -> dict:
    """Derselbe Wertesatz für den Beton und den Stahl des Beispiels."""
    return {"b1": satz, "s1": satz}


def gerechnet(*, verformung=None, widerstand=None, tragsicherheit=None):
    """Nur das Knicken und was es braucht -- der Teillauf des Auges."""
    projekt = Projekt.beispiel()
    q = projekt.querschnitte[0]
    q.knickfaelle = [STUETZE]
    q.knicken_wahl_verformung = verformung or q.knicken_wahl_verformung
    q.knicken_wahl_widerstand = widerstand or q.knicken_wahl_widerstand
    q.tragsicherheit_wahl = tragsicherheit or q.tragsicherheit_wahl
    aufbau = projekt.aufbauen()
    knicken = aufbau.feld("knicken")["q1"]
    loesung = aufbau.werk.loese(knicken.d_ausnutzung["Stütze"].id)
    return aufbau, knicken, loesung


def diagramm(aufbau) -> dict:
    """Das M-N-Bild der Platte -- nach einem ganzen Lauf, wie in der Oberflaeche."""
    loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
    return diagrammdaten.linie(aufbau.feld("nachweise")["q1.x"], loesung, aufbau)


def text(loesung) -> str:
    return " ".join(getattr(b, "text", "") + getattr(b, "latex", "")
                    for b in loesung.protokoll.alle_bloecke())


class TestVorgabe(unittest.TestCase):
    """
    Verformung präzise, Widerstand mit der 0.85·x-Vereinfachung -- gegen die
    Handrechnung der Tragsicherheit also eine eigene Linie. Die Handrechnung
    gibt es beim Knicken nicht mehr (2026-10-12).
    """

    @classmethod
    def setUpClass(cls):
        cls.aufbau, cls.knicken, cls.loesung = gerechnet()

    def test_praezise_fuer_die_verformung(self):
        self.assertEqual(self.knicken.verformung.art.value, "parabel")
        self.assertIn(r"\text{Präzise ohne Vereinfachung}", text(self.loesung))

    def test_der_widerstand_mit_der_vereinfachung(self):
        self.assertIs(self.knicken.widerstand.art, Rechenart.BLOCK)
        self.assertTrue(self.knicken.linienquelle.eigen)
        self.assertIsInstance(self.loesung.befund(self.knicken).linie, Ebenenlinie)
        self.assertIn(r"x\text{-Vereinfachung}", text(self.loesung))

    def test_das_fenster_steht_wie_gerechnet(self):
        """Gerechnet wird bis eps_c2d = 3.5 ‰, der Stahl bis eps_ud an seiner Lage -- so steht es da."""
        self.assertIn("der Beton an den Rändern bis -3.5 ‰", text(self.loesung))
        self.assertIn("jeder Stahl an seiner Lage bis zu seiner Bruchdehnung ε_ud",
                      text(self.loesung))

    def test_im_diagramm_daneben(self):
        linie = diagramm(self.aufbau)
        self.assertIn("0.85·x-Vereinfachung", linie["knicklinie"]["beschriftung"])


class TestGeteilteLinie(unittest.TestCase):
    """Rechnet die Tragsicherheit mit der 0.85·x-Vereinfachung, ist es deren Linie."""

    @classmethod
    def setUpClass(cls):
        cls.aufbau, cls.knicken, cls.loesung = gerechnet(
            tragsicherheit=RechenwahlEintrag(rechenarten={"b1": "block"}))

    def test_der_widerstand_ist_die_linie_der_tragsicherheit(self):
        self.assertFalse(self.knicken.linienquelle.eigen)
        self.assertIs(self.loesung.befund(self.knicken).linie,
                      self.loesung.befund(self.aufbau.feld("nachweise")["q1.x"]).massgebend)
        self.assertIn("Dieselbe Wahl wie die Tragsicherheit", text(self.loesung))

    def test_im_diagramm_keine_eigene_linie(self):
        self.assertIsNone(diagramm(self.aufbau)["knicklinie"])


class TestEigeneLinie(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.aufbau, cls.knicken, cls.loesung = gerechnet(
            widerstand=KnickWiderstandswahl(werkstoffsaetze=beide("charakteristisch"),
                                            rechenarten={"b1": "parabel"}))

    def test_mit_eigener_herleitung(self):
        self.assertTrue(self.knicken.linienquelle.eigen)
        self.assertIsInstance(self.loesung.befund(self.knicken).linie, Ebenenlinie)
        t = text(self.loesung)
        self.assertIn("Widerstand: Resistenzlinie aus Dehnungsebenen", t)
        self.assertIn(r"\text{charakteristisch}", t)

    def test_die_zeichen_folgen_dem_widerstand(self):
        erg = self.loesung.befund(self.knicken).ergebnisse[0]
        urteil = next(u for u in self.loesung.urteile if u.fall == "Stütze")
        self.assertIn("N_{Rk,K}", urteil.widerstand.symbol)
        self.assertIn("N_Rk", erg.begruendung)

    def test_im_diagramm_daneben(self):
        linie = diagramm(self.aufbau)
        self.assertIn("Präzise", linie["knicklinie"]["beschriftung"])
        self.assertGreater(len(linie["knicklinie"]["punkte"]), 100)

    def test_der_grenzpunkt_liegt_in_ihr(self):
        """
        Bei N_Rd steht der Stab an seiner Grenze. Ist es die Festigkeit, liegt
        der Punkt auf der Linie; beim schlanken Stab ist es die Stabilität --
        die Folge läuft knapp darüber nicht mehr ein --, und er liegt darin.
        """
        befund = self.loesung.befund(self.knicken)
        erg = befund.ergebnisse[0]
        self.assertLessEqual(erg.M_bei_N_Rd, befund.linie.moment_bei(-erg.N_Rd, True))


class TestGleicheWahl(unittest.TestCase):
    def test_die_kriechzahl_zaehlt_nur_wo_sie_wirkt(self):
        praezise = {"b1": "parabel"}
        parabel = RechenwahlEintrag(kriechzahl=1.0, rechenarten=praezise)
        _, geteilt, _ = gerechnet(
            widerstand=KnickWiderstandswahl(kriechzahl=1.0, rechenarten=praezise),
            tragsicherheit=parabel)
        self.assertFalse(geteilt.linienquelle.eigen)
        _, anders, _ = gerechnet(
            widerstand=KnickWiderstandswahl(kriechzahl=2.0, rechenarten=praezise),
            tragsicherheit=parabel)
        self.assertTrue(anders.linienquelle.eigen)
        # Bei der 0.85·x-Vereinfachung wirkt phi nicht: dieselbe Linie.
        block = RechenwahlEintrag(rechenarten={"b1": "block"})
        _, gleich, _ = gerechnet(widerstand=KnickWiderstandswahl(kriechzahl=3.0,
                                                                 rechenarten={"b1": "block"}),
                                 tragsicherheit=block)
        self.assertFalse(gleich.linienquelle.eigen)

    def test_der_modul_zaehlt_wo_ein_gesetz_an_ihm_haengt(self):
        """Eine Parabel mit E_cd ist eine andere als mit E_cm; dem Spannungsblock ist der Modul gleich."""
        parabel = Rechenwahl(arten=Rechenarten.alle(Rechenart.PARABEL))
        self.assertFalse(parabel.gleiche_linie(replace(parabel, modul="E_cd")))
        block = Rechenwahl(arten=Rechenarten.alle(Rechenart.BLOCK))
        self.assertTrue(block.gleiche_linie(replace(block, modul="E_cd")))


class TestVerformung(unittest.TestCase):
    def test_mehr_kriechen_mehr_ausmitte(self):
        e_2d = {}
        for phi in (0.0, 2.0):
            _, knicken, loesung = gerechnet(
                verformung=KnickVerformungswahl(kriechzahl=phi))
            e_2d[phi] = loesung.befund(knicken).ergebnisse[0].e_2d
        self.assertGreater(e_2d[2.0], e_2d[0.0])

    def test_mit_dem_bemessungswert_des_moduls(self):
        """
        Ein Druckglied mit Einflüssen 2. Ordnung verformt sich mit
        E_cd = E_cm / 1.2 (SIA 262:2025, 4.2.1.17) -- bis 2026-11-14 mit E_cm.
        Weicher heisst: mehr Ausmitte, als mit E_cm herauskäme.
        """
        aufbau, knicken, loesung = gerechnet()
        self.assertEqual(knicken.verformung.modul, "E_cd")
        beton = aufbau.baustoffe["b1"]
        E_cm, E_cd = (loesung.groesse(beton.id_von(k)).si for k in ("E_cm", "E_cd"))
        self.assertAlmostEqual(E_cd, E_cm / 1.2)

        aufbau.werk.setze(beton.id_von("gamma_cE"), Groesse(1.0, EINHEITSLOS))
        steif = aufbau.werk.loese(knicken.d_ausnutzung["Stütze"].id)
        self.assertGreater(loesung.befund(knicken).ergebnisse[0].e_2d,
                           steif.befund(knicken).ergebnisse[0].e_2d)

    def test_den_block_gibt_es_fuer_die_verformung_nicht(self):
        """
        Mit ihm trüge auf flachen Stücken jede Krümmung dasselbe Moment, und
        nahe der Grenzkraft hinge N_Rd an der Suche (2026-10-15).
        """
        p = Projekt.beispiel()
        p.querschnitte[0].knicken_wahl_verformung.rechenarten = {"b1": "block"}
        with self.assertRaisesRegex(ProjektFehler, "'block' gibt es als 'rechenarten' nicht"):
            p.pruefen()

    def test_die_werte_sind_waehlbar(self):
        """Charakteristisch ist der Beton steifer begrenzt: weniger Ausmitte als mit f_cd."""
        e_2d = {}
        for satz in ("bemessung", "charakteristisch"):
            _, knicken, loesung = gerechnet(
                verformung=KnickVerformungswahl(werkstoffsaetze=beide(satz)))
            e_2d[satz] = loesung.befund(knicken).ergebnisse[0].e_2d
        self.assertLess(e_2d["charakteristisch"], e_2d["bemessung"])


class TestKriechen(unittest.TestCase):
    """
    Die Verformung kriecht nach Vorgabe mit φ = 2 (Benutzer, 2026-12-03):
    SIA 262:2025, 4.3.7.2 verlangt das Kriechen beim Druckglied. Was dazu
    gilt, sagt immer ein Satz -- in der Herleitung und im Fenster derselbe.
    """

    def test_die_vorgabe_ist_2(self):
        self.assertEqual(KnickVerformungswahl().kriechzahl, 2.0)
        _, knicken, _ = gerechnet()
        self.assertEqual(knicken.verformung.kriechzahl, 2.0)

    def test_mit_kriechen_nennt_die_herleitung_die_annahme(self):
        _, _, loesung = gerechnet()
        self.assertIn(KRIECHEN["mit"], text(loesung))
        self.assertNotIn(KRIECHEN["ohne"], text(loesung))

    def test_ohne_kriechen_sagt_sie_es_auch(self):
        _, _, loesung = gerechnet(verformung=KnickVerformungswahl(kriechzahl=0.0))
        self.assertIn(KRIECHEN["ohne"], text(loesung))
        self.assertNotIn(KRIECHEN["mit"], text(loesung))

    def test_das_fenster_liest_dieselben_saetze(self):
        self.assertEqual(katalog()["knicken"]["kriechen"], KRIECHEN)


class TestDatei(unittest.TestCase):
    def oeffnen(self, **wahl) -> str:
        """Öffnet das Beispiel mit dieser Wahl -- und gibt die Meldung zurück."""
        daten = Projekt.beispiel().als_dict()
        daten["querschnitte"][0].update(wahl)
        with self.assertRaises(ProjektFehler) as fall:
            projekt_aus_datei(daten)
        return str(fall.exception)

    def test_elastisch_gibt_es_beim_knicken_nicht(self):
        self.assertIn("Knicken, Verformung (e_2d), rechenarten 'b1': 'elastisch' gibt es als "
                      "'rechenarten' nicht",
                      self.oeffnen(knicken_wahl_verformung={"rechenarten": {"b1": "elastisch"}}))

    def test_eine_alte_datei_mit_einer_rechenart_fuer_alle(self):
        """
        Bis 2026-11-25 galt eine Rechenart je Kapitel, im Feld «rechenart».
        Eine solche Datei oeffnet sich nicht und nennt das Feld -- umgedeutet
        wird sie nicht (Prototyp, Benutzer, 2026-10-11).
        """
        self.assertIn("Knicken, Verformung (e_2d): ein Feld 'rechenart' gibt es nicht. "
                      "Gemeint ist vielleicht 'rechenarten'?",
                      self.oeffnen(knicken_wahl_verformung={"rechenart": "parabel"}))

    def test_die_handrechnung_einer_alten_datei_wird_genannt(self):
        """
        Bis 2026-10-12 gab es sie beim Knicken. Eine alte Datei, die sie noch
        wählt, wird nicht mehr umgedeutet -- sie nennt die Wahl.
        """
        for feld, wort in (("knicken_wahl_verformung", "Knicken, Verformung (e_2d)"),
                           ("knicken_wahl_widerstand", "Knicken, Widerstand (N_Rd)")):
            with self.subTest(feld=feld):
                text = self.oeffnen(**{feld: {"rechenarten": {"b1": "handrechnung"}}})
                self.assertIn(f"{wort}, rechenarten 'b1': 'handrechnung' gibt es als "
                              f"'rechenarten' nicht", text)

    def test_der_block_gibt_es_in_der_verformung_nicht(self):
        self.assertIn("'block' gibt es als 'rechenarten' nicht", self.oeffnen(
            knicken_wahl_verformung={"rechenarten": {"b1": "block"}}))

    def test_eine_teilweise_wahl_rechnet_wie_ihr_kapitel(self):
        daten = Projekt.beispiel().als_dict()
        daten["querschnitte"][0]["knicken_wahl_verformung"] = {
            "kriechzahl": 1.5, "werkstoffsaetze": {"b1": "charakteristisch"}}
        wahl = Projekt.aus_dict(daten).querschnitte[0].knicken_wahl_verformung
        self.assertEqual((wahl.von("rechenarten", "b1"), wahl.kriechzahl, wahl.werkstoffsaetze),
                         ("parabel", 1.5, {"b1": "charakteristisch"}))

    def test_von_hand_gesetzt_meldet_sich(self):
        p = Projekt.beispiel()
        p.querschnitte[0].knicken_wahl_widerstand.rechenarten = {"b1": "handrechnung"}
        with self.assertRaisesRegex(ProjektFehler, "'handrechnung' gibt es als 'rechenarten' nicht"):
            p.pruefen()


if __name__ == "__main__":
    unittest.main()
