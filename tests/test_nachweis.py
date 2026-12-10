"""
Tests fuer die Nachweise im Kern (:mod:`opencivil.core.nachweis`): der
Vergleich von Widerstand und Einwirkung, das Urteil eines Nachweises, das
Gesamturteil und welche Faelle nur mitrechnen.

Wie in ``tests/test_rechenwerk.py`` mit kleinen erfundenen Beispielen: die
Tests pruefen die Mechanik, die Norminhalte haben eigene Tests.
"""

import math
import unittest

from opencivil.core.berechnung import Ausfuehrung, BerechnungsFehler, Eingabebezug
from opencivil.core.einheiten import EINHEITSLOS, KNM, M, Groesse
from opencivil.core.nachweis import (
    NICHT_FUEHRBAR, UNBESCHRAENKT, VERFEHLT, Nachweis, NachweisUrteil, Stand, Vergleich,
    gesamturteil, grad_def, massgebend,
)
from opencivil.core.protokoll import Protokoll
from opencivil.core.rechenwerk import Rechenwerk
from opencivil.core.wert import Wert, WertDef


def _wert(si: float, name: str = "x") -> Wert:
    """Ein Wert in kNm aus einer Zahl in SI -- fuer die Vergleiche unten."""
    return WertDef(f"v.{name}", name, KNM, name, stellen=1).belegen(Groesse.aus_si(si, KNM))


class TestVergleich(unittest.TestCase):
    """Die Regeln jedes Nachweises, an einer Stelle (2026-10-25)."""

    def test_der_grad_ist_widerstand_durch_einwirkung(self):
        v = Vergleich(_wert(120e3), _wert(150e3))
        self.assertAlmostEqual(v.grad, 1.25)
        self.assertTrue(v.erfuellt)
        self.assertFalse(Vergleich(_wert(200e3), _wert(150e3)).erfuellt)

    def test_genau_eins_ist_erfuellt(self):
        self.assertTrue(Vergleich(_wert(150e3), _wert(150e3)).erfuellt)

    def test_ohne_einwirkung_ist_der_grad_unbeschraenkt(self):
        """Statt 1e9, wie zwei Nachweise es schrieben -- dort stand «1000000000.00»."""
        v = Vergleich(_wert(0.0), _wert(150e3))
        self.assertTrue(math.isinf(v.grad))
        self.assertTrue(v.erfuellt)

    def test_entgegen_dem_widerstand_ist_nichts_zu_begrenzen(self):
        """Ein gedrueckter Stahl unter der Grenze seiner Zugspannung."""
        self.assertTrue(math.isinf(Vergleich(_wert(-50e3), _wert(300e3)).grad))

    def test_gleiche_vorzeichen_zaehlen_als_betrag(self):
        """Druck gegen den Druckwiderstand."""
        self.assertAlmostEqual(Vergleich(_wert(-3000e3), _wert(-5000e3)).grad, 5 / 3)

    def test_ohne_widerstand_ist_der_grad_null(self):
        v = Vergleich(_wert(100e3), _wert(0.0))
        self.assertEqual(v.grad, 0.0)
        self.assertFalse(v.erfuellt)

    def test_wo_die_geometrie_entscheidet_gilt_ihr_urteil(self):
        v = Vergleich(_wert(120e3), _wert(150e3), entscheid=False)
        self.assertAlmostEqual(v.grad, 1.25)
        self.assertFalse(v.erfuellt)

    def test_das_urteil_steht_hinter_dem_grad(self):
        """
        «⇒ erfüllt» steht immer hinter dem Erfüllungsgrad, nie in der
        Bedingung davor -- bis 2026-11-20 entschieden das zwei Schalter.
        """
        for E, urteil in ((120e3, r"\text{erfüllt}"), (200e3, r"\text{NICHT erfüllt}")):
            with self.subTest(E=E):
                p = Protokoll()
                v = Vergleich(_wert(E, "E"), _wert(150e3, "R"))
                v.bedingung(p, "Einwirkung gegen Widerstand")
                v.zeile(p, grad_def("v.grad", r"\alpha", "Erfüllungsgrad"))
                bedingung, grad = (b.latex for b in p.bloecke)
                self.assertNotIn(r"\Rightarrow", bedingung)
                self.assertTrue(grad.endswith(rf"\Rightarrow \quad {urteil}"), grad)

    def test_ohne_vergleich(self):
        self.assertEqual((NICHT_FUEHRBAR.grad, NICHT_FUEHRBAR.erfuellt), (0.0, False))
        self.assertEqual((UNBESCHRAENKT.grad, UNBESCHRAENKT.erfuellt), (math.inf, True))


class TestNachweis(unittest.TestCase):
    def test_urteil_wird_gesammelt(self):
        d_ausn = grad_def("n.grad", r"\alpha_{eff}", "Erfüllungsgrad")
        d_m_ed = WertDef("n.M_Ed", "M_{Ed}", KNM, "Bemessungsmoment", stellen=1)
        d_m_rd = WertDef("n.M_Rd", "M_{Rd}", KNM, "Momentenwiderstand", stellen=1)

        class Biegenachweis(Nachweis):
            ART = "M"

            def pruefe(self, e, p):
                v = Vergleich(e["M_Ed"], e["M_Rd"])
                v.zeile(p, d_ausn)
                # Den Grad nennt das Urteil; als Ausgabe stempelt ihn der Nachweis.
                return Ausfuehrung({}, [self.urteil(d_ausn, "Feld", v, "M_Rd gegen M_Ed.")])

        werk = Rechenwerk()
        werk.definiere(d_m_ed, d_m_rd)
        werk.registriere(
            Biegenachweis(
                "n.biegung",
                ausgaben=[d_ausn],
                bezuege=[Eingabebezug("M_Ed", d_m_ed.id), Eingabebezug("M_Rd", d_m_rd.id)],
            )
        )
        werk.setze(d_m_ed.id, Groesse(120, KNM))
        werk.setze(d_m_rd.id, Groesse(150, KNM))
        loesung = werk.loese(d_ausn.id)

        self.assertEqual(len(loesung.urteile), 1)
        self.assertTrue(loesung.alle_nachweise_erfuellt)
        urteil = loesung.urteile[0]
        self.assertAlmostEqual(urteil.erfuellungsgrad.si, 1.25)
        self.assertEqual((urteil.art, urteil.fall, urteil.ziel), ("M", "Feld", d_ausn.id))
        self.assertEqual(urteil.einwirkung.id, d_m_ed.id)
        self.assertAlmostEqual(loesung.groesse(d_ausn.id).si, 1.25)

        werk.setze(d_m_ed.id, Groesse(200, KNM))
        self.assertFalse(werk.loese(d_ausn.id).alle_nachweise_erfuellt)

    def test_ohne_vergleich_steht_der_grund_als_hinweis_da(self):
        d_ausn = grad_def("n.grad", r"\alpha_{eff}", "Erfüllungsgrad")

        class Leer(Nachweis):
            def pruefe(self, e, p):
                return Ausfuehrung({}, [self.urteil(d_ausn, "Lage", NICHT_FUEHRBAR,
                                                    "Ohne Bewehrung → kein Nachweis.")])

        werk = Rechenwerk()
        werk.registriere(Leer("n.leer", ausgaben=[d_ausn], bezuege=[]))
        loesung = werk.loese(d_ausn.id)
        urteil = loesung.urteile[0]
        self.assertFalse(urteil.erfuellt)
        self.assertEqual(urteil.hinweis, "Ohne Bewehrung → kein Nachweis.")
        self.assertIsNone(urteil.einwirkung)
        self.assertEqual(loesung.groesse(d_ausn.id).si, 0.0)

    def test_nicht_fuehrbar_ist_offen_nicht_verfehlt(self):
        """
        Grau mit Strich statt rot mit 0.00 (Benutzer, 2026-11-27): wo etwas
        fehlt, ist nichts falsch -- nachgewiesen ist es aber auch nicht. Ohne
        Einwirkung (unbeschränkt) ist ein Nachweis erfüllt, nicht offen; er
        heisst «kein Nachweis», mit einem Strich statt «∞» (2026-12-03).
        """
        d_leer = grad_def("n.leer.grad", r"\alpha_{eff}", "Erfüllungsgrad")
        d_frei = grad_def("n.frei.grad", r"\alpha_{eff}", "Erfüllungsgrad")

        class Leer(Nachweis):
            def pruefe(self, e, p):
                return Ausfuehrung({}, [
                    self.urteil(d_leer, "Lage", NICHT_FUEHRBAR, "Ohne Bewehrung → kein Nachweis."),
                    self.urteil(d_frei, "frei", UNBESCHRAENKT, "Keine Einwirkung → kein Nachweis.")])

        werk = Rechenwerk()
        werk.registriere(Leer("n.leer", ausgaben=[d_leer, d_frei], bezuege=[]))
        loesung = werk.loese(d_leer.id, d_frei.id)
        leer, frei = loesung.urteile
        self.assertEqual((leer.stand, leer.erfuellt), (Stand.OFFEN, False))
        self.assertEqual((leer.gradtext(), leer.gradtext(latex=True), leer.stand.wort),
                         ("–", r"\text{–}", "nicht geführt"))
        self.assertEqual((frei.stand, frei.erfuellt, frei.stand.wort, frei.gradtext()),
                         (Stand.OHNE, True, "kein Nachweis", "–"))
        self.assertFalse(loesung.alle_nachweise_erfuellt)
        self.assertEqual(gesamturteil(loesung.gefuehrte_urteile),
                         "Nicht alle Nachweise liessen sich führen; die übrigen sind erfüllt.")

    def test_verfehlt_ohne_vergleich_ist_rot(self):
        """
        Was das Bauteil gar nicht kann -- Zug in unbewehrtem Mauerwerk --, steht
        rot mit 0.00, nicht grau (Benutzer, 2026-12-03); der Grund kommt als
        Hinweis mit.
        """
        d = grad_def("n.zug.grad", r"\alpha_{eff}", "Erfüllungsgrad")

        class Zug(Nachweis):
            def pruefe(self, e, p):
                return Ausfuehrung({}, [self.urteil(d, "Kopf", VERFEHLT, "Kein Druck am Kopf.")])

        werk = Rechenwerk()
        werk.registriere(Zug("n.zug", ausgaben=[d], bezuege=[]))
        loesung = werk.loese(d.id)
        u = loesung.urteile[0]
        self.assertEqual((u.stand, u.erfuellt), (Stand.VERFEHLT, False))
        self.assertEqual((u.gradtext(), u.stand.wort, u.hinweis),
                         ("0.00", "nicht erfüllt", "Kein Druck am Kopf."))
        self.assertEqual(gesamturteil(loesung.gefuehrte_urteile), gesamturteil([u]))
        self.assertNotIn("führen", gesamturteil([u]))

    def test_gesamturteil(self):
        """Ein verfehlter macht «nicht erfüllt», ein offener nur «nicht alle geführt»."""
        erfuellt = NachweisUrteil(Stand.ERFUELLT, Groesse(1.2, EINHEITSLOS))
        verfehlt = NachweisUrteil(Stand.VERFEHLT, Groesse(0.8, EINHEITSLOS))
        offen = NachweisUrteil(Stand.OFFEN, Groesse(0.0, EINHEITSLOS))
        self.assertEqual((verfehlt.stand.wort, str(verfehlt)),
                         ("nicht erfüllt", ": NICHT erfüllt (Erfüllungsgrad 0.80)"))
        for urteile, satz in (
                ([erfuellt], "Alle geführten Nachweise sind erfüllt."),
                ([erfuellt, offen], "Nicht alle Nachweise liessen sich führen; die übrigen sind "
                                    "erfüllt."),
                ([verfehlt, offen, erfuellt], "Mindestens ein Nachweis ist nicht erfüllt."),
                ([offen, offen], "Kein Nachweis liess sich führen.")):
            with self.subTest(satz=satz):
                self.assertEqual(gesamturteil(urteile), satz)

    def test_massgebend_nach_stand_dann_grad(self):
        """
        Ein verfehltes vor einem offenen, obwohl dessen Grad null ist, vor
        einem erfuellten, vor einem ohne Nachweis; im selben Stand der
        kleinste Grad, bei gleichem das erste.
        """
        def urteil(stand, grad):
            return NachweisUrteil(stand, Groesse(grad, EINHEITSLOS))

        offen, verfehlt = urteil(Stand.OFFEN, 0.0), urteil(Stand.VERFEHLT, 0.8)
        knapp, reichlich = urteil(Stand.ERFUELLT, 1.1), urteil(Stand.ERFUELLT, 2.0)
        ohne, auch_knapp = urteil(Stand.OHNE, math.inf), urteil(Stand.ERFUELLT, 1.1)
        self.assertIs(massgebend([reichlich, offen, verfehlt, knapp, ohne]), verfehlt)
        self.assertIs(massgebend([reichlich, ohne, offen, knapp]), offen)
        self.assertIs(massgebend([ohne, reichlich, knapp, auch_knapp]), knapp)
        self.assertIsNone(massgebend([]))

    def test_das_bild_eines_urteils(self):
        """
        Die Farbe eines Bilds ist sein Stand; ohne Nachweis sagt der Titel
        den Grund, nicht «kein Nachweis, –».
        """
        from opencivil.web.anzeige import urteilsbild

        def bild(stand, grad, hinweis=""):
            return urteilsbild(NachweisUrteil(stand, Groesse(grad, EINHEITSLOS), hinweis=hinweis),
                               "Normalkraft – GZT")

        self.assertEqual(bild(Stand.VERFEHLT, 0.8), {
            "zustand": "verfehlt", "grad": "0.80", "titel": "Normalkraft – GZT: nicht erfüllt, 0.80"})
        self.assertEqual(bild(Stand.OFFEN, 0.0), {
            "zustand": "offen", "grad": "–", "titel": "Normalkraft – GZT: nicht geführt, –"})
        self.assertEqual(bild(Stand.OHNE, math.inf, "Keine Einwirkung → kein Nachweis."), {
            "zustand": "ohne", "grad": "–", "titel": "Keine Einwirkung → kein Nachweis."})

    def test_ein_stand_je_ausgang(self):
        """Ohne Vergleich folgt der Grad aus dem Stand; ein Vergleich ist erfuellt oder verfehlt."""
        self.assertEqual([(k.stand, k.grad) for k in (NICHT_FUEHRBAR, UNBESCHRAENKT, VERFEHLT)],
                         [(Stand.OFFEN, 0.0), (Stand.OHNE, math.inf), (Stand.VERFEHLT, 0.0)])
        self.assertEqual([(s.value, s.wort, s.erfuellt, s.strich) for s in Stand], [
            ("verfehlt", "nicht erfüllt", False, False), ("offen", "nicht geführt", False, True),
            ("erfuellt", "erfüllt", True, False), ("ohne", "kein Nachweis", True, True)])


class TestStillstellen(unittest.TestCase):
    """
    Welche Fälle nur mitrechnen -- und was passiert, wenn man sich vertippt.
    """

    def nachweis(self):
        class Probe(Nachweis):
            def pruefe(self, e, p):
                return Ausfuehrung({})

        return Probe("probe", ausgaben=[WertDef(
            id="probe.wert", symbol="x", einheit=EINHEITSLOS,
            beschreibung="Probe")])

    def test_einer_laut_heisst_der_nachweis_spricht(self):
        n = self.nachweis()
        n.stillstellen([1, 2, 3, 4], [2])
        self.assertFalse(n.still)
        self.assertEqual(n.stille_faelle, {1, 3, 4})
        self.assertTrue(n.leise(1))
        self.assertFalse(n.leise(2))

    def test_keiner_laut_heisst_der_ganze_nachweis_schweigt(self):
        n = self.nachweis()
        n.stillstellen([1, 2], [])
        self.assertTrue(n.still)
        self.assertTrue(n.leise(1))
        self.assertTrue(n.leise(2))

    def test_ein_unbekannter_schluessel_wird_gemeldet(self):
        """
        Stillschweigend übergangen wäre er die unangenehmste Art von Fehler:
        der Nachweis verschwände aus Tabelle und Herleitung, ohne dass
        irgendwo etwas danebenstünde.
        """
        n = self.nachweis()
        with self.assertRaises(BerechnungsFehler) as fehler:
            n.stillstellen([1, 2, 3, 4], ["2"])      # String statt Zahl
        self.assertIn("kommen aber nicht vor", str(fehler.exception))
        self.assertIn("'2'", str(fehler.exception))


if __name__ == "__main__":
    unittest.main()
