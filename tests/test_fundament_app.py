"""
tests/test_fundament_app.py -- die Apps «Einzelfundamente» und «Streifenfundamente».

Was das Fundament bindet: einen Grundbruch und je Kombination des Gebrauchs
eine Setzung, gebaut mit dem Code ihrer Apps, hinter dem Fundament, nur zum
Lesen -- mit den Zahlen aus dem Fundament und ohne ein zweites Kippen. Dazu
die Kennungen, die es einmal vergibt, die Sandbox, die nicht in den Bericht
kommt, und Durchstanzen und Querkraft gegen die Apps «Durchstanzen» und
«Stahlbeton-Platten» im selben Fall: dasselbe Ergebnis.
"""

from __future__ import annotations

import re
import unittest
from types import SimpleNamespace

from opencivil.fundament.bauteil import Kombinationsart, Lastfaktor
from opencivil.geotechnik.setzung import Steifigkeit
from opencivil.mcp import ausgabe
from opencivil.mcp.sitzung import kennung_im_raum
from opencivil.projekt import Projekt, ProjektFehler
from opencivil.projekt.aufbau.fundament import felder
from opencivil.projekt.fundament import EinzelfundamentEintrag
from opencivil.web import dienst, speicher
from opencivil.web.loesungsdaten import gebunden

GZ = Kombinationsart.GEBRAUCH


def projekt_mit_fundament(**felder_des_fundaments):
    """Ein Projekt mit Kies über Silt und einem Einzelfundament: N = 1000 kN, M_x = 200 kNm."""
    p = Projekt(name="Probe")
    b, s = p.beton("C30/37"), p.stahl("B500B")
    p.fluessigkeit()
    kies = p.eigener_boden(name="Kies", gamma=20.0, gamma_g=21.0, phi_k=34.0, M_E=60.0)
    silt = p.eigener_boden(name="Silt", gamma=19.0, gamma_g=20.0, phi_k=26.0, M_E=12.0)
    f = p.einzelfundament("F1", b.kennung, s.kennung, **{"t": 1.0, "t1": 1.5,
                                                         **felder_des_fundaments})
    f.schicht("Oben", d=2.0, boden=kies.kennung)
    f.schicht("Unten", d=8.0, boden=silt.kennung)
    f.kombination("LK 1", N=1000.0, M_x=200.0, V_x=50.0)
    f.kombination("Quasi", art=GZ, N=700.0)
    return p, f


def rechnen(p):
    aufbau = p.aufbauen()
    return aufbau, aufbau.werk.loese(*aufbau.alle_ziele())


class TestGebunden(unittest.TestCase):

    def setUp(self):
        self.p, self.f = projekt_mit_fundament()
        self.aufbau, self.loesung = rechnen(self.p)

    def test_hinter_dem_fundament(self):
        self.assertEqual([t.kennung for t in self.aufbau.bauteile()],
                         [self.f.kennung, self.f.grundbruch, self.f.kombinationen[1].setzung])
        self.assertEqual(set(self.aufbau.gebunden), {self.f.grundbruch,
                                                     self.f.kombinationen[1].setzung})

    def test_kennungen_einmal_vergeben(self):
        # Je Kombination eine Kennung, auch für die der Tragsicherheit: sie
        # kann zum Gebrauch werden, ohne dass eine neue entsteht.
        kennungen = [self.f.grundbruch, *(k.setzung for k in self.f.kombinationen)]
        self.assertTrue(all(kennungen))
        self.assertEqual(len(set(kennungen)), 3)
        vorher = list(kennungen)
        self.p.aufbauen()
        self.assertEqual([self.f.grundbruch, *(k.setzung for k in self.f.kombinationen)], vorher)

    def test_gebunden_ist_was_gebaut_wird(self):
        # Die Kennung an der Kombination der Tragsicherheit bleibt vorgemerkt,
        # aber eine Setzung gibt es zu ihr nicht: das Projekt nennt genau, was
        # der Aufbau baut -- bis 2026-12-18 nannte es auch sie.
        self.assertEqual(set(self.p.gebundene()), set(self.aufbau.gebunden))
        self.assertNotIn(self.f.kombinationen[0].setzung, self.p.gebundene())

    def test_ausgeschaltet_ohne_setzung(self):
        self.f.kombinationen[1].aktiv = False
        self.assertEqual(set(self.p.gebundene()), {self.f.grundbruch})
        self.assertEqual(set(self.p.aufbauen().gebunden), {self.f.grundbruch})

    def test_grundbruch_aus_dem_fundament(self):
        gb = self.aufbau.gebunden[self.f.grundbruch].eintrag
        befund = self.loesung.befunde[self.aufbau.teile[self.f.kennung].objekt.rechnung.id]
        fall = befund.fall("LK 1")
        self.assertEqual([k.name for k in gb.kombinationen],
                         ["LK 1 – ungünstig, γ_G,sup", "LK 1 – günstig, γ_G,inf"])
        for k, faktor, gamma in zip(gb.kombinationen, (Lastfaktor.SUP, Lastfaktor.INF),
                                    (1.35, 1.0)):
            self.assertAlmostEqual(k.N_Ed, (1000e3 + gamma * befund.G) / 1e3, places=9)
            self.assertAlmostEqual(k.T_Ed, 50.0, places=9)
            # Das Moment an der Sohle: M + V·h, b in x (B_x = B_y).
            self.assertAlmostEqual(k.M_b, fall.sohle[faktor].M_x / 1e3, places=9)
        self.assertAlmostEqual(fall.M_x, 200e3 + 50e3 * 0.6, places=6)
        # Der Boden unter der Sohle trägt.
        self.assertEqual(self.p.materialien[[m.kennung for m in self.p.materialien]
                                            .index(gb.boden)].name, "Kies")

    def test_kein_zweites_kippen(self):
        gb = self.aufbau.teile[self.f.grundbruch]
        self.assertEqual({feld for feld, _, _ in gb.nachweise}, {"grundbruch", "gleiten"})
        kippen = self.aufbau.teile[self.f.kennung].im_feld("einzelfundament_kippen")
        self.assertEqual([n.id for n in gb.mitgezeigt], [n.id for n in kippen])
        raeume = {u.raum for u in self.aufbau.urteile_von(self.f.grundbruch,
                                                          self.loesung.gefuehrte_urteile)}
        self.assertIn(kippen[0].id, raeume)
        text = "\n".join(str(b) for b in self.loesung.protokoll.bloecke)
        self.assertIn("Das Kippen prüft das Fundament selbst", text)

    def test_fundament_zeigt_ihre_nachweise(self):
        raeume = {u.raum.split(".")[1] for u in self.aufbau.urteile_von(
            self.f.kennung, self.loesung.gefuehrte_urteile)}
        self.assertEqual(raeume, {self.f.kennung, self.f.grundbruch,
                                  self.f.kombinationen[1].setzung})

    def test_setzung_aus_der_pressung(self):
        s = self.aufbau.gebunden[self.f.kombinationen[1].setzung].eintrag
        befund = self.loesung.befunde[self.aufbau.teile[self.f.kennung].objekt.rechnung.id]
        sigma = befund.fall("Quasi").sohle[Lastfaktor.GEBRAUCH].sigma_m / 1e3
        # Vor dem Aushub trug die Sohle 1 m Kies, das Grundwasser 1.5 m tief: 20 kN/m².
        self.assertAlmostEqual(s.q_W, 20.0, places=9)
        self.assertAlmostEqual(s.q_W + s.q_E, sigma, places=9)
        self.assertEqual([(x.name, x.d) for x in s.schichten], [("Oben", 1.0), ("Unten", 8.0)])
        self.assertIs(s.steifigkeit, Steifigkeit.STARR)
        self.assertEqual(s.name, "F1 – Quasi")

    def test_gleitkoerper_im_anderen_boden(self):
        text = "\n".join(str(b) for b in self.loesung.protokoll.bloecke)
        self.assertIn("in den Boden «Silt», der 1.00 m unter ihr beginnt", text)

    def test_felder_in_der_folge_des_kerns(self):
        self.assertEqual(felder("einzelfundament", False)[0], "einzelfundament_kippen")
        self.assertNotIn("streifenfundament_durchstanzen", felder("streifenfundament", True))


class TestNurLesen(unittest.TestCase):

    def test_loeschen_lehnt_ab(self):
        p, f = projekt_mit_fundament()
        p.aufbauen()
        with self.assertRaises(ProjektFehler) as fehler:
            p.eintrag_loeschen(f.grundbruch)
        self.assertIn("gehört zum Einzelfundament «F1» – dort ändern", str(fehler.exception))

    def test_kopieren_gibt_einen_freien(self):
        p, f = projekt_mit_fundament()
        p.aufbauen()
        kopie = p.eintrag_kopieren(f.grundbruch)
        self.assertIn(kopie, p.grundbrueche)
        self.assertNotEqual(kopie.kennung, f.grundbruch)
        self.assertEqual(len(kopie.kombinationen), 2)
        self.assertNotIn(kopie.kennung, p.gebundene())

    def test_nie_wieder_vergeben(self):
        p, f = projekt_mit_fundament()
        p.aufbauen()
        alte = {f.grundbruch, *(k.setzung for k in f.kombinationen)}
        kopie = p.eintrag_kopieren(f.kennung)
        self.assertFalse(alte & {kopie.grundbruch, *(k.setzung for k in kopie.kombinationen)})
        p.eintrag_loeschen(f.kennung)
        neu = p.eintrag_anlegen("einzelfundamente")
        self.assertFalse(alte & {neu.grundbruch, *(k.setzung for k in neu.kombinationen)})

    def test_sandbox_behaelt_ihre_und_fehlt_im_bericht(self):
        p = Projekt.neu()
        p.sandboxen_anlegen()
        sandbox = p.einzelfundamente[0]
        vorher = (sandbox.grundbruch, [k.setzung for k in sandbox.kombinationen])
        p.sandbox_zuruecksetzen("einzelfundamente")
        sandbox = p.einzelfundamente[0]
        self.assertEqual((sandbox.grundbruch, [k.setzung for k in sandbox.kombinationen]), vorher)
        self.assertIn(sandbox.grundbruch, p.aufbauen().teile)
        self.assertNotIn(sandbox.grundbruch, p.ohne_sandboxen().aufbauen().teile)

    def test_zwei_mit_derselben_kennung(self):
        p, f = projekt_mit_fundament()
        p.aufbauen()
        p.grundbruch("G")
        p.grundbrueche[-1].kennung = f.grundbruch
        with self.assertRaises(ProjektFehler):
            p.pruefen()


class TestImDienst(unittest.TestCase):

    def test_rechnen_bringt_die_gebundenen(self):
        p, f = projekt_mit_fundament()
        p.aufbauen()
        antwort = dienst.bearbeite("rechnen", {"projekt": p.als_dict()}, "de")
        self.assertFalse(antwort.ist_fehler, antwort.daten)
        daten = antwort.daten
        self.assertEqual(daten["gebunden"][f.grundbruch]["von"]["kennung"], f.kennung)
        self.assertIn(f.grundbruch, daten["zeichendaten"])
        zeichnung = daten["zeichendaten"][f.kennung]
        self.assertEqual(len(zeichnung["faelle"]), 4)
        self.assertTrue(zeichnung["schnitte"]["durchstanzen"])

    def test_kombination_bekommt_ihre_setzung(self):
        p, f = projekt_mit_fundament()
        p.aufbauen()
        antwort = dienst.bearbeite("kombination_anlegen",
                                   {"projekt": p.als_dict(), "kennung": f.kennung}, "de")
        self.assertFalse(antwort.ist_fehler, antwort.daten)
        neu = antwort.daten["projekt"]["einzelfundamente"][0]["kombinationen"][-1]
        self.assertTrue(neu["setzung"])

    def test_abdruck_folgt_dem_fundament(self):
        p, f = projekt_mit_fundament()
        p.aufbauen()
        vorher = speicher.abdruck_von(p, p.als_dict(), f.grundbruch)
        self.assertEqual(vorher, speicher.abdruck_von(p, p.als_dict(), f.kennung))
        f.B_x = 2.5
        self.assertNotEqual(vorher, speicher.abdruck_von(p, p.als_dict(), f.grundbruch))

    def test_gespeichert_wird_nur_das_fundament(self):
        p, f = projekt_mit_fundament()
        aufbau = p.aufbauen()
        self.assertEqual(p.grundbrueche, [])
        self.assertEqual(p.als_dict()["setzungen"], [])
        self.assertEqual(set(gebunden(aufbau)), set(aufbau.gebunden))


class TestFuerClaude(unittest.TestCase):
    """Was der Zugang für Claude über die gebundenen Einträge sagt (:mod:`opencivil.mcp.ausgabe`)."""

    def setUp(self):
        self.p, self.f = projekt_mit_fundament()
        self.p.aufbauen()

    def test_liste_ohne_setzung_der_tragsicherheit(self):
        text = ausgabe.eintraege(SimpleNamespace(projekt=self.p), ["setzungen"])
        self.assertIn(f"({self.f.kombinationen[1].setzung},", text)
        self.assertNotIn(f"({self.f.kombinationen[0].setzung},", text)

    def test_nur_das_fundament_mit_seinen_gebundenen(self):
        # Die Tabelle des Fundaments zeigt Grundbruch, Gleiten und Setzung
        # mit; der Kopf zählt sie, und ihre Abschnitte folgen dem Fundament.
        gerechnet = self.p.nur(self.f.kennung)
        antwort = dienst.bearbeite("rechnen", {"projekt": gerechnet.als_dict()}, "de")
        self.assertFalse(antwort.ist_fehler, antwort.daten)
        text = ausgabe.rechnung(antwort.daten, gerechnet, nur=self.f.kennung)
        drei = [self.f.kennung, self.f.grundbruch, self.f.kombinationen[1].setzung]
        self.assertEqual(self._abschnitte(text), drei)
        urteile = [u for u in antwort.daten["urteile"] if kennung_im_raum(u["raum"]) in drei]
        self.assertEqual({kennung_im_raum(u["raum"]) for u in urteile}, set(drei))
        self.assertRegex(text.splitlines()[0], rf"\b{len(urteile)} Nachweis")

    def test_nur_der_gebundene_allein(self):
        gerechnet = self.p.nur(self.f.grundbruch)
        antwort = dienst.bearbeite("rechnen", {"projekt": gerechnet.als_dict()}, "de")
        text = ausgabe.rechnung(antwort.daten, gerechnet, nur=self.f.grundbruch)
        self.assertEqual(self._abschnitte(text), [self.f.grundbruch])

    @staticmethod
    def _abschnitte(text):
        """Die Kennungen der Abschnitte, «## Grundbruch 'F1' (g2) – …» gibt g2."""
        return [re.search(r"\((\w+)\) –", z)[1] for z in text.splitlines() if z.startswith("## ")]


class TestWieDieApps(unittest.TestCase):

    def test_durchstanzen_wie_die_app(self):
        """
        Eine Innenstütze 400 × 400 auf einem Fundament 2.4 × 2.0 × 0.6,
        Ø16/150 in beiden Lagen, N = 1200 kN: in der App «Durchstanzen» eine
        Bodenplatte mit q_d = 1200/(2.4·2.0) = 250 kN/m² und r_s = 0.22·l
        gleich dem Abstand der Achse vom Rand.
        """
        p = Projekt(name="Probe")
        b, s = p.beton("C30/37"), p.stahl("B500B")
        p.fluessigkeit()
        boden = p.boden()
        f = p.einzelfundament("F", b.kennung, s.kennung, B_x=2.4, B_y=2.0, h=0.6, c_x=0.4,
                              c_y=0.4, c_u=50.0, phi_x=16.0, s_x=150.0, phi_y=16.0, s_y=150.0,
                              D_max=32.0)
        f.schicht("Boden", d=10.0, boden=boden.kennung)
        f.kombination("LK", N=1200.0)
        p.durchstanzen("S", b.kennung, s.kennung, plattenart="bodenplatte", stufe="1", h=600.0,
                       c=50.0, phi_x=16.0, s_x=150.0, phi_y=16.0, s_y=150.0, b_x=400.0,
                       b_y=400.0, D_max=32.0, V_d=1200.0, q_d=250.0, ke="exzentrizitaet",
                       e_x=0.0, e_y=0.0, l_x=1.2 / 0.22, l_y=1.0 / 0.22)
        aufbau, loesung = rechnen(p)
        fundament = next(u for u in loesung.urteile if u.name == "Durchstanzen – LK")
        stelle = aufbau.feld("durchstanzen")[p.durchstanzstellen[0].kennung]
        app = next(u for u in loesung.urteile if u.raum == stelle.id)
        self.assertAlmostEqual(fundament.erfuellungsgrad.si, app.erfuellungsgrad.si, places=6)

    def test_querkraft_wie_die_platte(self):
        """
        Ein Streifen 2.4 m unter einer Wand 0.4 m, N = 600 kN/m, Ø16/150
        zuunterst: die Platte h = 600 mit derselben Bewehrung, V_Ed und M_Ed
        am Schnitt des Fundaments, rechnet denselben Widerstand.
        """
        p = Projekt(name="Probe")
        b, s = p.beton("C30/37"), p.stahl("B500B")
        p.fluessigkeit()
        boden = p.boden()
        f = p.streifenfundament("W", b.kennung, s.kennung, B_x=2.4, h=0.6, c_x=0.4, c_u=50.0,
                                phi_x=16.0, s_x=150.0, phi_y=10.0, s_y=200.0, D_max=32.0)
        f.schicht("Boden", d=10.0, boden=boden.kennung)
        f.kombination("LK", N=600.0)
        aufbau, loesung = rechnen(p)
        fundament = next(u for u in loesung.urteile if u.name == "Querkraft – LK")
        M_Ed = next(bl.formelzeile.resultat.groesse.si for bl in loesung.protokoll.gleichungen()
                    if "nachweis.querkraft.lk.m_ed" in getattr(bl, "wert_id", "").lower())
        q = p.platte("P", h=600.0, x=(16.0, 16.0), y=(10.0, 10.0), teilung=150.0,
                     x_innen=False, beton=b.kennung, stahl=s.kennung, ueberdeckung_unten=50.0,
                     ueberdeckung_oben=50.0, d_max=32.0)
        q.einwirkung("LK", M_Ed=M_Ed / 1e3, V_Ed=fundament.einwirkung.groesse.si / 1e3)
        aufbau, loesung = rechnen(p)
        platte = next(u for u in loesung.urteile if u.name == "Querkraft x – LK")
        self.assertAlmostEqual(fundament.erfuellungsgrad.si, platte.erfuellungsgrad.si, places=6)


class TestEintrag(unittest.TestCase):

    def test_gehoert(self):
        f = EinzelfundamentEintrag(kennung="i1", name="F1")
        self.assertEqual(f.gehoert(), "gehört zum Einzelfundament «F1» – dort ändern")


if __name__ == "__main__":
    unittest.main()
