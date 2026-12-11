"""Tests für die Nachweise gegen sprödes Versagen."""

import math
import unittest

from opencivil.nachweis import mindestbewehrung, rissgroessen, zustand2
from opencivil.nachweis.rissanforderung import Rissanforderung
from opencivil.projekt import Projekt
from opencivil.web import dienst
from tests.karten import zeilen


def projekt_mit(**abweichungen) -> Projekt:
    projekt = Projekt.beispiel()
    q = projekt.querschnitte[0]
    q.zwaengung = True
    for name, wert in abweichungen.items():
        setattr(q, name, wert)
    return projekt


def urteile(projekt: Projekt):
    """
    Aufbau und die Urteile, wie sie in der Tabelle stehen.

    `gefuehrte_urteile` und nicht `urteile`: gerechnet wird jede Lage, und
    die rohe Liste traegt sie auch. In die Zusammenfassung kommt je Nachweis
    nur die schlechteste -- und danach fragen diese Tests.
    """
    aufbau = projekt.aufbauen()
    loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
    return aufbau, {u.name: u for u in loesung.gefuehrte_urteile}


def befund(projekt: Projekt, nachweise: str):
    """
    Was ein Nachweis der x-Richtung im Lauf fand. ``nachweise`` ist der Name
    seiner Liste im Aufbau, etwa ``"sproede"``.
    """
    aufbau = projekt.aufbauen()
    loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
    return loesung.befund(aufbau.feld(nachweise)["q1.x"])


def alle_urteile(projekt: Projekt):
    """Jede Lage einzeln -- so, wie die Bewehrungssuche sie zaehlt."""
    aufbau = projekt.aufbauen()
    return aufbau.werk.loese(*aufbau.alle_nachweisziele()).urteile


def x_lagen(projekt: Projekt):
    """Die beiden Lagen, die nachgewiesen werden -- im Beispiel 2 und 3."""
    q = projekt.querschnitte[0]
    return [n for n in (1, 2, 3, 4) if q.richtung_von(n).value == "x"]


class TestRisskraft(unittest.TestCase):
    """Die Formeln für sich, ohne Rechenwerk."""

    def test_von_hand(self):
        """
        h = 300 mm, b = 1000 mm, f_ctm = 2.9 N/mm², unbegrenzt:

            k_t      = 1/(1 + 0.5·0.300)     = 0.8696
            f_ct,eff = 0.8696 · 2.9          = 2.522 N/mm²
            N_Riss   = 0.150 · 1.0 · 2.522e6 = 378.2 kN
        """
        g = rissgroessen.risskraft_platte(
            h=0.300, b=1.0, f_ctm=2.9e6, begrenzt=False)
        self.assertAlmostEqual(g.h_eff, 0.300)
        self.assertAlmostEqual(g.k_t, 0.8696, places=4)
        self.assertAlmostEqual(g.f_ct_eff / 1e6, 2.522, places=3)
        self.assertAlmostEqual(g.N_Riss / 1e3, 378.2, delta=0.2)

    def test_die_begrenzung_greift_erst_ueber_500_mm(self):
        duenn = rissgroessen.risskraft_platte(
            h=0.300, b=1.0, f_ctm=2.9e6, begrenzt=True)
        self.assertAlmostEqual(duenn.h_eff, 0.300)

        dick = rissgroessen.risskraft_platte(
            h=0.800, b=1.0, f_ctm=2.9e6, begrenzt=True)
        self.assertAlmostEqual(dick.h_eff, 0.500)
        # k_t = 1/(1+0.25) = 0.800, N_Riss = 0.250 · 1.0 · 0.8·2.9e6
        self.assertAlmostEqual(dick.k_t, 0.800, places=3)
        self.assertAlmostEqual(dick.N_Riss / 1e3, 580.0, delta=0.5)

    def test_ohne_begrenzung_zaehlt_die_ganze_dicke(self):
        dick = rissgroessen.risskraft_platte(
            h=0.800, b=1.0, f_ctm=2.9e6, begrenzt=False)
        self.assertAlmostEqual(dick.h_eff, 0.800)
        self.assertGreater(dick.N_Riss,
                           rissgroessen.risskraft_platte(
                               h=0.800, b=1.0, f_ctm=2.9e6, begrenzt=True).N_Riss)


class TestZulaessigeStahlspannung(unittest.TestCase):
    werte = dict(f_yk=500e6, E_s=200e9, f_ctm=2.9e6, durchmesser=18e-3)

    def test_normal_ist_die_fliessgrenze(self):
        """f_yk, nicht f_yd: nachgewiesen wird das Überleben des Risses."""
        sigma = mindestbewehrung.zulaessige_stahlspannung(
            anforderung=Rissanforderung.NORMAL, **self.werte)
        self.assertAlmostEqual(sigma / 1e6, 500.0)

    def test_erhoeht_von_hand(self):
        """sqrt(9 · 200000 · 2.9 · 0.5 / 18) = sqrt(145000) = 380.8 N/mm²."""
        sigma = mindestbewehrung.zulaessige_stahlspannung(
            anforderung=Rissanforderung.ERHOEHT, **self.werte)
        self.assertAlmostEqual(sigma / 1e6, math.sqrt(145000.0), places=3)
        self.assertAlmostEqual(sigma / 1e6, 380.8, delta=0.1)

    def test_hoch_von_hand(self):
        """sqrt(9 · 200000 · 2.9 · 0.2 / 18) = sqrt(58000) = 240.8 N/mm²."""
        sigma = mindestbewehrung.zulaessige_stahlspannung(
            anforderung=Rissanforderung.HOCH, **self.werte)
        self.assertAlmostEqual(sigma / 1e6, 240.8, delta=0.1)

    def test_der_duennere_stab_darf_mehr(self):
        """Er verteilt den Riss auf mehr Stäbe."""
        duenn = mindestbewehrung.zulaessige_stahlspannung(
            anforderung=Rissanforderung.HOCH, **{**self.werte, "durchmesser": 8e-3})
        dick = mindestbewehrung.zulaessige_stahlspannung(
            anforderung=Rissanforderung.HOCH, **{**self.werte, "durchmesser": 26e-3})
        self.assertGreater(duenn, dick)

    def test_die_fliessgrenze_bleibt_die_obere_schranke(self):
        """Ein sehr dünner Stab dürfte rechnerisch mehr -- er darf es nicht."""
        sigma = mindestbewehrung.zulaessige_stahlspannung(
            anforderung=Rissanforderung.ERHOEHT, **{**self.werte, "durchmesser": 6e-3})
        self.assertAlmostEqual(sigma / 1e6, 500.0)

    def test_die_anforderung_ist_monoton(self):
        reihe = [mindestbewehrung.zulaessige_stahlspannung(
            anforderung=a, **self.werte) for a in Rissanforderung]
        self.assertEqual(reihe, sorted(reihe, reverse=True))


class TestNachweis(unittest.TestCase):
    def test_erste_lage_von_hand(self):
        """
        Untere x-Lage: ⌀18@150 + ⌀12@150, A_s = 2450 mm², normale
        Anforderung.

            N_s,adm = 2450 · 500 = 1225 kN
            N_Riss  = 378.2 kN
            α       = 3.24
        """
        projekt = projekt_mit()
        erg = befund(projekt, "rissnormalkraft").ergebnisse[0]
        self.assertEqual(erg.lage.nummer, x_lagen(projekt)[0])
        self.assertAlmostEqual(erg.a_s * 1e6, 2450.0, delta=2.0)
        self.assertAlmostEqual(erg.sigma_s_adm / 1e6, 500.0)
        self.assertAlmostEqual(erg.N_s_adm / 1e3, 1225.2, delta=1.0)
        self.assertAlmostEqual(erg.erfuellungsgrad, 3.24, delta=0.02)
        self.assertTrue(erg.erfuellt)

    def test_der_dickste_stab_der_lage_zaehlt(self):
        """
        Er verteilt den Riss auf die wenigsten Stäbe und bekommt damit die
        grösste Spannung -- also ist er massgebend.
        """
        erg = befund(projekt_mit(rissanforderung=Rissanforderung.HOCH), "rissnormalkraft").ergebnisse[0]
        # Grund ⌀18, Zulage ⌀12 -> der Grundstab bestimmt.
        self.assertAlmostEqual(erg.durchmesser * 1e3, 18.0)

    def test_eine_haertere_anforderung_macht_den_nachweis_schwerer(self):
        grade = {}
        for anforderung in ("normal", "erhoeht", "hoch"):
            grade[anforderung] = befund(projekt_mit(rissanforderung=anforderung),
                                        "rissnormalkraft").ergebnisse[0].erfuellungsgrad
        self.assertGreater(grade["normal"], grade["erhoeht"])
        self.assertGreater(grade["erhoeht"], grade["hoch"])

    def test_eine_leere_lage_ist_nicht_machbar(self):
        """Und sie ist damit die schlechtere -- also die, die dasteht."""
        projekt = projekt_mit()
        obere = x_lagen(projekt)[1]
        projekt.querschnitte[0].lagen[obere - 1].grund.durchmesser = 0.0
        projekt.querschnitte[0].lagen[obere - 1].zulage.durchmesser = 0.0
        _, gefunden = urteile(projekt)
        urteil = gefunden[f"Risse: Zwängung Normalkraft x – {obere}. Lage"]
        self.assertFalse(urteil.erfuellt)
        self.assertIn("ohne Bewehrung → kein Nachweis", urteil.hinweis)
        self.assertIsNone(urteil.einwirkung)
        self.assertIsNone(urteil.widerstand)

    def test_die_herleitung_ist_vollstaendig(self):
        from opencivil.core.protokoll import GleichungBlock

        aufbau = projekt_mit(rissanforderung=Rissanforderung.ERHOEHT).aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        titel = [b.titel for b in loesung.protokoll.alle_bloecke()
                 if isinstance(b, GleichungBlock)]
        for erwartet in ("Rissaktive Plattendicke", "Beiwert für die Plattendicke",
                         "Wirksame Zugfestigkeit",
                         "Risskraft der gezogenen Querschnittshälfte",
                         "Aufnehmbare Risskraft"):
            self.assertIn(erwartet, titel)
        self.assertTrue(any("Zulässige Stahlspannung" in t for t in titel))


class TestInDerZusammenfassung(unittest.TestCase):
    def test_einwirkung_und_widerstand_sind_kraefte(self):
        projekt = projekt_mit()
        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        zeile = next(z for z in zeilen(antwort.daten["zusammenfassungen"]["q1"])
                     if z["zellen"][0] == {"text": "Risse: Zwängung Normalkraft"})
        self.assertIn("N_{Riss}", zeile["zellen"][3]["mathe"])
        self.assertIn("N_{s,adm", zeile["zellen"][2]["mathe"])
        self.assertIn(r"\mathrm{kN}", zeile["zellen"][2]["mathe"])


# ===========================================================================
# Rissmoment
# ===========================================================================


class TestZustand2(unittest.TestCase):
    """Der gerissene Querschnitt für sich."""

    def test_wertigkeit_von_hand(self):
        """
        n = (E_s/E_cm)·(1+φ) = (200000/33620)·3 = 17.85

        Die Klammer ist wesentlich: E_s/(E_cm·(1+φ)) wäre das Gegenteil.
        """
        n = zustand2.wertigkeit(E_s=200e9, E_cm=33.62e9, phi=2.0)
        self.assertAlmostEqual(n, 17.85, delta=0.02)

    def test_nulllinie_von_hand(self):
        """
        n = 17.846, A_s = 2450 mm², b = 1000 mm, d = 260.1 mm:

            ρ = 17.846·2450e-6/1.0 = 43.72 mm
            x = √(43.72² + 2·260.1·43.72) − 43.72 = 113.3 mm
            z = 260.1 − 113.3/3 = 222.3 mm
        """
        z2 = zustand2.gerissen(n=17.846, a_s=2450e-6, b=1.0, d=0.2601)
        self.assertAlmostEqual(z2.x * 1e3, 113.3, delta=0.2)
        self.assertAlmostEqual(z2.z * 1e3, 222.3, delta=0.2)

    def test_die_nulllinie_erfuellt_das_erste_moment(self):
        """b·x²/2 = n·A_s·(d − x) -- die Bedingung, aus der x kommt."""
        n, a_s, b, d = 17.846, 2450e-6, 1.0, 0.2601
        x = zustand2.gerissen(n=n, a_s=a_s, b=b, d=d).x
        self.assertAlmostEqual(b * x * x / 2.0, n * a_s * (d - x), places=9)

    def test_kriechen_ist_immer_konservativ(self):
        """
        dx/dρ > 0, also senkt ein grösseres φ den Hebelarm -- für jede
        Geometrie. Nachgerechnet über einen weiten Bereich, damit die Aussage
        nicht an einem Zahlenbeispiel hängt.
        """
        for a_s in (200e-6, 1000e-6, 5000e-6):
            for d in (0.05, 0.26, 0.9):
                with self.subTest(a_s=a_s, d=d):
                    ohne = zustand2.gerissen(
                        n=zustand2.wertigkeit(E_s=200e9, E_cm=33.62e9, phi=0.0),
                        a_s=a_s, b=1.0, d=d)
                    mit = zustand2.gerissen(
                        n=zustand2.wertigkeit(E_s=200e9, E_cm=33.62e9, phi=2.0),
                        a_s=a_s, b=1.0, d=d)
                    self.assertGreater(mit.x, ohne.x)
                    self.assertLess(mit.z, ohne.z)

    def test_ohne_bewehrung_gibt_es_keine_nulllinie(self):
        with self.assertRaises(ValueError):
            zustand2.gerissen(n=17.8, a_s=0.0, b=1.0, d=0.26)


class TestRissmomentGroessen(unittest.TestCase):
    def test_von_hand(self):
        """
        h = 300 mm, f_ctm = 2.9 N/mm²:

            k_t      = 1/(1 + 0.5·0.300/3) = 0.9524
            f_ct,eff = 2.762 N/mm²
            M_Riss   = 2.762 · 300²·1000/6 = 41.4 kNm
        """
        g = rissgroessen.rissmoment_rechteck(h=0.300, b=1.0, f_ctm=2.9e6)
        self.assertAlmostEqual(g.k_t, 0.9524, places=4)
        self.assertAlmostEqual(g.f_ct_eff / 1e6, 2.762, places=3)
        self.assertAlmostEqual(g.M_Riss / 1e3, 41.4, delta=0.1)

    def test_der_teiler_unterscheidet_sich_vom_zwang(self):
        """
        Unter Biegung reisst nur der Randbereich, unter Zwang die halbe Höhe --
        darum h/3 statt h. Das Rissmoment ist damit weniger abgemindert.
        """
        biegung = rissgroessen.rissmoment_rechteck(h=0.800, b=1.0, f_ctm=2.9e6)
        zwang = rissgroessen.risskraft_platte(
            h=0.800, b=1.0, f_ctm=2.9e6, begrenzt=False)
        self.assertGreater(biegung.k_t, zwang.k_t)

    def test_die_dicke_geht_ungekuerzt_ein(self):
        """Die 500-mm-Grenze gilt nur für die Zwängung."""
        g = rissgroessen.rissmoment_rechteck(h=0.800, b=1.0, f_ctm=2.9e6)
        # M_Riss waechst mit h^2 -- bei 500 mm waere es weniger als die Haelfte.
        self.assertGreater(g.M_Riss,
                           rissgroessen.rissmoment_rechteck(
                               h=0.500, b=1.0, f_ctm=2.9e6).M_Riss * 2.0)


def projekt_zwang_biegung(**abweichungen) -> Projekt:
    """Zwängung auf Biegung für alle vier Lagen eingeschaltet, mit φ = 2."""
    projekt = Projekt.beispiel()
    q = projekt.querschnitte[0]
    q.zwaengung_biegung = True
    q.zwaengung_biegung_kriechzahl = 2.0
    for name, wert in abweichungen.items():
        setattr(q, name, wert)
    return projekt


class TestZwaengungBiegung(unittest.TestCase):
    """
    Die Stahlspannung aus einer aufgezwungenen Krümmung.

    Nicht zu verwechseln mit dem Nachweis gegen sprödes Versagen: dort steht
    der Biegewiderstand gegen das Rissmoment, hier die Stahlspannung gegen
    ihre Grenze.
    """

    def test_untere_lage_von_hand(self):
        """
        Untere x-Lage, φ = 2, normale Anforderung:

            n       = 17.85
            x       = 108.5 mm,  z = 206.9 mm
            M_s,adm = 500 · 2450 · 206.9 = 253.5 kNm
            M_Riss  = 41.4 kNm
            α       = 6.12
        """
        projekt = projekt_zwang_biegung()
        erg = befund(projekt, "zwaengung_biegung").ergebnisse[0]
        self.assertEqual(erg.lage.nummer, x_lagen(projekt)[0])
        self.assertAlmostEqual(erg.n, 17.85, delta=0.02)
        self.assertAlmostEqual(erg.x * 1e3, 108.5, delta=0.3)
        self.assertAlmostEqual(erg.hebelarm * 1e3, 206.9, delta=0.3)
        self.assertAlmostEqual(erg.M_s_adm / 1e3, 253.5, delta=0.5)
        self.assertAlmostEqual(erg.erfuellungsgrad, 6.12, delta=0.03)
        self.assertTrue(erg.erfuellt)

    def test_bei_den_oberen_lagen_wird_von_unten_gemessen(self):
        projekt = projekt_zwang_biegung()
        nach_lage = {e.lage.nummer: e
                     for e in befund(projekt, "zwaengung_biegung").ergebnisse}
        h = 0.300
        untere, obere = x_lagen(projekt)
        self.assertAlmostEqual(nach_lage[untere].d, nach_lage[untere].z_s)
        self.assertAlmostEqual(nach_lage[obere].d, h - nach_lage[obere].z_s)

    def test_kriechen_macht_den_nachweis_schwerer(self):
        """Der Hebelarm schrumpft -- φ > 0 liegt auf der sicheren Seite."""
        trocken = befund(projekt_zwang_biegung(zwaengung_biegung_kriechzahl=0.0),
                         "zwaengung_biegung").ergebnisse[0]
        kriechend = befund(projekt_zwang_biegung(zwaengung_biegung_kriechzahl=2.0),
                           "zwaengung_biegung").ergebnisse[0]

        self.assertLess(trocken.x, kriechend.x)
        self.assertGreater(trocken.hebelarm, kriechend.hebelarm)
        self.assertGreater(trocken.erfuellungsgrad, kriechend.erfuellungsgrad)

    def test_das_phi_der_platte_spielt_keine_rolle(self):
        """
        Seit 2026-10-09 hat die Zwängung ihr eigenes φ: das der Tragsicherheit
        und das der Verformung ändern sie nicht. Bis 2026-10-25 setzte der
        Test ein Feld «kriechzahl», das es seit dem Verformungsnachweis nicht
        mehr gab -- und prüfte nichts.
        """
        anders = projekt_zwang_biegung()
        q = anders.querschnitte[0]
        q.tragsicherheit_wahl.kriechzahl = 5.0
        q.verformung.kriechzahl = 5.0
        a = befund(projekt_zwang_biegung(), "zwaengung_biegung")
        b = befund(anders, "zwaengung_biegung")
        self.assertEqual(a.ergebnisse[0].erfuellungsgrad, b.ergebnisse[0].erfuellungsgrad)

    def test_eine_leere_lage_wird_nicht_nachgewiesen(self):
        """
        Die Zwängung auf Biegung lässt eine Lage ohne Stahl weg (Benutzer,
        2026-10-19) und prüft die andere. Die Zwängung auf Normalkraft meldet
        sie weiter (:class:`TestNachweis`).
        """
        projekt = projekt_zwang_biegung()
        untere, obere = x_lagen(projekt)
        projekt.querschnitte[0].lagen[obere - 1].grund.durchmesser = 0.0
        projekt.querschnitte[0].lagen[obere - 1].zulage.durchmesser = 0.0
        _, gefunden = urteile(projekt)
        self.assertNotIn(f"Risse: Zwängung Biegung x – {obere}. Lage", gefunden)
        self.assertIsNotNone(gefunden[f"Risse: Zwängung Biegung x – {untere}. Lage"].einwirkung)

    def test_zu_wenig_bewehrung_faellt_durch(self):
        projekt = projekt_zwang_biegung()
        obere = x_lagen(projekt)[1]
        lage = projekt.querschnitte[0].lagen[obere - 1]
        lage.grund.durchmesser = 6.0
        lage.grund.abstand = 300.0
        lage.zulage.durchmesser = 0.0
        projekt.querschnitte[0].h = 600.0
        _, gefunden = urteile(projekt)
        self.assertFalse(gefunden[f"Risse: Zwängung Biegung x – {obere}. Lage"].erfuellt)

    def test_die_herleitung_zeigt_beide_querschnitte(self):
        from opencivil.core.protokoll import GleichungBlock

        aufbau = projekt_zwang_biegung().aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        titel = [b.titel for b in loesung.protokoll.alle_bloecke()
                 if isinstance(b, GleichungBlock)]
        for erwartet in ("Rissmoment des ungerissenen Querschnitts",
                         "Wertigkeit im gerissenen Zustand",
                         "Nulllinie des gerissenen Querschnitts",
                         "Innerer Hebelarm",
                         "Aufnehmbares Moment der Bewehrung"):
            self.assertIn(erwartet, titel)


def projekt_sproede(**abweichungen) -> Projekt:
    """Sprödes Versagen für die 1. Lage eingeschaltet."""
    projekt = Projekt.beispiel()
    q = projekt.querschnitte[0]
    q.sproede = True
    for name, wert in abweichungen.items():
        setattr(q, name, wert)
    return projekt


class TestSproedesVersagen(unittest.TestCase):
    """M_Rd(N_Ed = 0) gegen M_Riss -- der einfachere und strengere Weg."""

    def test_untere_lage_von_hand(self):
        """
        Untere x-Lage (⌀18 + ⌀12, innen liegend): M_Rd(N=0) = 230.6 kNm,
        M_Riss = 41.4 kNm, α = 5.57.
        """
        projekt = Projekt.beispiel()
        aufbau = projekt.aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        nachweis = aufbau.feld("sproede")["q1.x"]
        erg = loesung.befund(nachweis).ergebnisse[0]
        self.assertEqual(erg.lage.nummer, x_lagen(projekt)[0])
        self.assertAlmostEqual(erg.M_Rd / 1e3, 230.6, delta=0.5)
        # M_Riss steht als Einwirkung im Urteil -- dort, wo man es liest.
        urteil = next(u for u in loesung.urteile
                      if u.raum == nachweis.id and u.fall == f"{erg.lage.nummer}. Lage")
        self.assertAlmostEqual(urteil.einwirkung.groesse.si / 1e3, 41.4, delta=0.1)
        self.assertAlmostEqual(erg.erfuellungsgrad, 5.57, delta=0.05)
        self.assertTrue(erg.erfuellt)

    def test_die_obere_lage_nimmt_den_negativen_eckwert(self):
        projekt = Projekt.beispiel()
        projekt.querschnitte[0].sproede = True
        nach_lage = {e.lage.nummer: e for e in befund(projekt, "sproede").ergebnisse}
        untere, obere = x_lagen(projekt)
        # Die obere x-Lage traegt weniger -- ⌀12 gegen ⌀18+⌀12.
        self.assertLess(nach_lage[obere].M_Rd, nach_lage[untere].M_Rd)
        self.assertGreater(nach_lage[obere].M_Rd, 0.0)

    def test_er_laeuft_ohne_schnittgroessen(self):
        """Die Resistenzlinie gehört dem Querschnitt, nicht der Einwirkung."""
        projekt = projekt_sproede(kombinationen=[])
        aufbau, gefunden = urteile(projekt)
        self.assertIn("q1.x", aufbau.feld("sproede"))
        self.assertTrue([n for n, u in gefunden.items()
                         if n.startswith("Sprödes Versagen") and not u.still])

    def test_eine_leere_lage_wird_nicht_nachgewiesen(self):
        """
        Ohne Stahl oben gibt es kein negatives Moment, das sich gegen das
        Rissmoment halten liesse: die Lage fällt weg (Benutzer, 2026-10-19).
        Bis dahin stand sie mit «kein Biegewiderstand» als nicht erfüllt da.
        """
        projekt = projekt_sproede()
        untere, obere = x_lagen(projekt)
        projekt.querschnitte[0].lagen[obere - 1].grund.durchmesser = 0.0
        projekt.querschnitte[0].lagen[obere - 1].zulage.durchmesser = 0.0
        self.assertEqual([e.lage.nummer for e in befund(projekt, "sproede").ergebnisse],
                         [untere])
        _, gefunden = urteile(projekt)
        self.assertNotIn(f"Sprödes Versagen x – {obere}. Lage", gefunden)
        self.assertTrue(gefunden[f"Sprödes Versagen x – {untere}. Lage"].erfuellt)

    def test_zu_wenig_bewehrung_faellt_durch(self):
        projekt = projekt_sproede()
        untere = x_lagen(projekt)[0]
        lage = projekt.querschnitte[0].lagen[untere - 1]
        lage.grund.durchmesser = 6.0
        lage.grund.abstand = 300.0
        lage.zulage.durchmesser = 0.0
        projekt.querschnitte[0].h = 600.0
        _, gefunden = urteile(projekt)
        self.assertFalse(gefunden[f"Sprödes Versagen x – {untere}. Lage"].erfuellt)

    def test_die_herleitung_stellt_beide_gegenueber(self):
        from opencivil.core.protokoll import GleichungBlock

        aufbau = projekt_sproede().aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        titel = [b.titel for b in loesung.protokoll.alle_bloecke()
                 if isinstance(b, GleichungBlock)]
        for erwartet in ("Rissmoment des ungerissenen Querschnitts",
                         "Biegewiderstand gegen Rissmoment"):
            self.assertIn(erwartet, titel)

    def test_die_herleitung_zeigt_beide_lagen_und_sagt_welche_gilt(self):
        """
        In der Tabelle steht eine Zeile, in der Herleitung beide Lagen. Dort
        will man sehen, warum -- und welche der beiden es entschieden hat.
        """
        from opencivil.core.protokoll import GleichungBlock, TextBlock

        aufbau = projekt_sproede().aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        bloecke = loesung.protokoll.alle_bloecke()
        titel = [b.titel for b in bloecke if isinstance(b, GleichungBlock)]
        self.assertEqual(titel.count("Biegewiderstand gegen Rissmoment"), 2)

        texte = [b.text for b in bloecke if isinstance(b, TextBlock)]
        self.assertTrue([x for x in texte if x.startswith("Massgebend: ")])
