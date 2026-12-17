"""
Das Balkensystem analytisch als Eintrag des Projekts: in Python gezeichnet,
geprueft wie aus der Datei, genau geteilt und umgekehrt, zum Modell
uebersetzt und gerechnet bis zur Formel und zur Herleitung.

Die Rechnung selbst pruefen tests/test_analytisch.py und
tests/test_analytisch_darstellung.py; hier geht es um den Weg dorthin.
"""

import unittest
from fractions import Fraction as F

from opencivil.algebra.text import Unlesbar, bruch, bruchtext, gekuerzt
from opencivil.analytisch import darstellung as ds
from opencivil.analytisch.extremwerte import GROESST
from opencivil.analytisch.modell import Lastbezug, Lagerverschiebung, Knotenlast, Steifigkeitsbezug
from opencivil.analytisch.werk import AnalytischesSystem
from opencivil.core.protokoll import Protokoll
from opencivil.projekt.aufbau.balkensystem_analytisch import modell_von
from opencivil.projekt.balkensystem_analytisch import BalkensystemAnalytischEintrag
from opencivil.projekt.lesen import widersprueche
from opencivil.projekt.meldung import ProjektFehler
from opencivil.projekt.balkensystem import Knotenlastart
from opencivil.web import analytischdaten, dienst


def balken(*, rechts="verschieblich"):
    """Ein Stab von 0 bis L, links gelenkig, rechts ``rechts``, mit 1·q im ersten Lastfall."""
    s = BalkensystemAnalytischEintrag.neu("y1", "Balken")
    linie = s.linie((0, 0), (1, 0))
    s.lager_an(linie.von, "gelenkig")
    s.lager_an(linie.bis, rechts)
    s.stablast(s.lastfaelle[0], linie)
    return s


def gerechnet(s):
    """Das System durch das Rechenwerk-Objekt: Befund und Protokoll."""
    system, meldungen = modell_von(s)
    rechnung = AnalytischesSystem(name=s.name, kennung=s.kennung, praefix="t.y1", system=system,
                                  meldungen=meldungen)
    p = Protokoll()
    befund = rechnung.rechnen_und_schreiben(p).befund
    return befund, p


class TestGenaueZahlen(unittest.TestCase):
    """Was ein Feld mit genauer Zahl liest (:func:`~opencivil.algebra.text.bruch`)."""

    def test_lesen(self):
        for text, wert in (("2", F(2)), ("0.25", F(1, 4)), ("1/3 + 1/4", F(7, 12)),
                           ("−1/2", F(-1, 2)), ("1e-3", F(1, 1000)), ("0,5", F(1, 2)),
                           (".5", F(1, 2)), ("1/3-1/6", F(1, 6))):
            with self.subTest(text=text):
                self.assertEqual(bruch(text), wert)
        self.assertIsNone(bruch("∞", unendlich=True))

    def test_nicht_lesbar(self):
        for text in ("", "1//3", "1/0", "abc", "1/3 1/4", "--1", "∞", "2*3"):
            with self.subTest(text=text), self.assertRaises(Unlesbar):
                bruch(text)

    def test_schreiben(self):
        self.assertEqual([bruchtext(w) for w in (None, F(3), F(-1, 3))], ["∞", "3", "-1/3"])

    def test_gekuerzt_abgelegt(self):
        """
        Was getippt ist, steht gekuerzt da -- aus einer Datei, aus Python und
        ueber die Anfrage des Feldes. Was sich nicht lesen laesst, bleibt und
        meldet sich vor dem Rechnen.
        """
        self.assertEqual([gekuerzt(t) for t in ("0.25", "1/3 + 1/4", "−2/4", "6/3")],
                         ["1/4", "7/12", "-1/2", "2"])
        # «∞» hat kaum eine Tastatur: getippt auch «inf», abgelegt «∞».
        self.assertEqual([gekuerzt(t, unendlich=True) for t in ("∞", "inf", " INF ")], ["∞"] * 3)
        with self.assertRaises(Unlesbar):
            gekuerzt("inf")
        roh = balken().als_dict()
        roh["linien"][0].update(ei="0.5", ea="1/3+1/3")
        roh["knoten"][1]["x"] = "2/2"
        gelesen = BalkensystemAnalytischEintrag.aus_dict(roh, "y1")
        self.assertEqual((gelesen.linien[0].ei, gelesen.linien[0].ea, gelesen.knoten[1].x),
                         ("1/2", "2/3", "1"))
        roh["linien"][0]["ei"] = "1/3 1/4"
        self.assertEqual(BalkensystemAnalytischEintrag.aus_dict(roh, "y1").linien[0].ei, "1/3 1/4")
        s = balken()
        self.assertEqual(s.linie((1, 0), (2, 0), ei="1/4 + 1/4").ei, "1/2")
        self.assertEqual(dienst.genaue_zahl({"text": "0.25"}), {"text": "1/4"})
        self.assertEqual(dienst.genaue_zahl({"text": "∞", "unendlich": True}), {"text": "∞"})
        self.assertIn("keine Zahl", dienst.genaue_zahl({"text": "zwei"})["grund"])
        # Ohne Punkt am Ende, wie jeder Grund eines Felds: die Seite haengt «– nicht übernommen.» an.
        self.assertEqual(dienst.genaue_zahl({"text": "1/0"}), {"grund": "«1/0» teilt durch null"})


class TestEintrag(unittest.TestCase):
    def test_zahlen_in_python_werden_text(self):
        """Eine Zahl in Python ist genau die, die dasteht: 0.1 ist 1/10."""
        s = BalkensystemAnalytischEintrag.neu("y1", "Balken")
        linie = s.linie((0, 0), (F(1, 3), 0.1), ei=2, ea=F(1, 3))
        self.assertEqual([(k.x, k.z) for k in s.knoten], [("0", "0"), ("1/3", "1/10")])
        self.assertEqual((linie.ei, linie.ea), ("2", "1/3"))
        last = s.stablast(s.lastfaelle[0], linie, art="einzellast", wert=2, stelle=0.25)
        self.assertEqual((last.wert_a, last.stelle), ("2", "1/4"))

    def test_ein_lager_bewegt_sich_um_ein_promille(self):
        s = balken()
        self.assertEqual(s.knotenlast(s.lastfaelle[0], (1, 0), art="verschiebung").wert, "1/1000")
        self.assertEqual(s.knotenlast(s.lastfaelle[0], (1, 0)).wert, "1")

    def test_neu(self):
        """Ein Lastfall ohne Eigengewicht, die Diagramme M, V, N und das verschobene System."""
        s = BalkensystemAnalytischEintrag.neu("y1", "Balken")
        self.assertEqual([(lf.name, lf.eigengewicht) for lf in s.lastfaelle], [("Lastfall 1", False)])
        self.assertEqual([d.groesse for d in s.diagramme], ["M", "V", "N", "verschiebung"])

    def test_aus_der_datei(self):
        s = balken()
        self.assertEqual(BalkensystemAnalytischEintrag.aus_dict(s.als_dict()), s)


class TestPruefen(unittest.TestCase):
    """Leer fehlt eine Zahl nur -- grau --; was sich nicht lesen laesst oder nicht passt, ist rot."""

    def meldungen(self, s):
        return [(f.falsch, str(f)) for f in widersprueche(s, "Balken")]

    def test_leer_fehlt(self):
        s = balken()
        s.knoten[1].x = ""
        self.assertEqual(self.meldungen(s), [(False, "Balken, Knoten 2: x: noch keine Zahl.")])

    def test_unlesbar_ist_falsch(self):
        s = balken()
        s.knoten[1].x = "abc"
        ((falsch, text),) = self.meldungen(s)
        self.assertTrue(falsch)
        self.assertIn("«abc» ist keine Zahl", text)

    def test_bereich(self):
        s = balken()
        s.linien[0].ei = "0"
        s.linien[0].lasten[0].stelle = "3/2"
        s.lager[0].k_x = "∞"
        self.assertEqual(self.meldungen(s), [
            (True, "Balken, Linie 1: EI muss grösser als null sein, angegeben ist 0."),
            (True, "Balken, Linie 1, Last 1: Stelle muss mindestens null und höchstens 1 sein, "
                   "angegeben ist 3/2."),
            (True, "Balken, Lager 1: k_x: unendlich («∞») geht hier nicht."),
        ])

    def test_unendlich_steif(self):
        s = balken()
        s.linien[0].ea = "∞"
        self.assertEqual(self.meldungen(s), [])


class TestGeometrie(unittest.TestCase):
    """Teilen und Umkehren, genau: ein Drittel bleibt ein Drittel."""

    def test_teilen(self):
        s = balken()
        s.stablast(s.lastfaelle[0], "L1", art="einzellast", stelle="1/2")
        s.teilen("L1", "1/3")
        self.assertEqual([(k.kennung, k.x) for k in s.knoten], [("K1", "0"), ("K2", "1"), ("K3", "1/3")])
        l1, l2 = s.linien
        self.assertEqual((l1.von, l1.bis, l2.von, l2.bis), ("K1", "K3", "K3", "K2"))
        # Die Einzellast bei der Haelfte liegt auf dem zweiten Stueck, bei
        # (1/2 - 1/3)/(2/3) = 1/4; die Linienlast liegt auf beiden.
        self.assertEqual([(last.art.value, last.stelle) for last in l1.lasten],
                         [("linienlast", "1/2")])
        self.assertEqual([(last.art.value, last.stelle) for last in l2.lasten],
                         [("linienlast", "1/2"), ("einzellast", "1/4")])

    def test_teilen_nur_dazwischen(self):
        s = balken()
        with self.assertRaisesRegex(ProjektFehler, "L1 lässt sich nur zwischen Anfang und Ende teilen"):
            s.teilen("L1", "1")

    def test_umkehren(self):
        s = balken()
        s.linien[0].lasten[0].wert_b = "3"
        s.stablast(s.lastfaelle[0], "L1", art="einzellast", stelle="1/3")
        s.umkehren("L1")
        trapez, einzellast = s.linien[0].lasten
        self.assertEqual((trapez.wert_a, trapez.wert_b), ("3", "1"))
        self.assertEqual(einzellast.stelle, "2/3")


class TestModell(unittest.TestCase):
    def test_knotenlast_und_lagerverschiebung(self):
        """Senkrecht heisst nach unten, wie im Balkensystem; die Verschiebung in L."""
        s = balken()
        lf = s.lastfaelle[0]
        s.knotenlast(lf, (1, 0), "2", richtung="senkrecht")
        s.knotenlast(lf, (1, 0), "1/2", art="moment")
        s.knotenlast(lf, (0, 0), art="verschiebung")
        s.knotenlast(lf, (0, 0), "1/100", art="verschiebung", richtung="waagrecht")
        system, meldungen = modell_von(s)
        self.assertEqual(meldungen, [])
        lasten = system.lastfaelle[0].lasten
        self.assertEqual(lasten[1:], [
            Knotenlast("K2", Fx=F(0), Fz=F(-2)), Knotenlast("K2", M=F(1, 2)),
            Lagerverschiebung("K1", ux=F(0), uz=F(-1, 1000)),
            Lagerverschiebung("K1", ux=F(1, 100), uz=F(0))])

    def test_beiwerte_genau(self):
        s = balken()
        s.kombination("ULS", (s.lastfaelle[0], 1.35))
        system, _ = modell_von(s)
        self.assertEqual(system.kombinationen[0].faktoren, {"Lastfall 1": F(27, 20)})

    def test_kein_eigengewicht(self):
        s = balken()
        s.lastfaelle[0].eigengewicht = True
        _, meldungen = modell_von(s)
        self.assertEqual([(m.fehler, m.text) for m in meldungen], [
            (False, "Ein Eigengewicht gibt es hier nicht – ohne Material wiegt kein Stab etwas; "
                    "«Lastfall 1» bekommt keines.")])

    def test_vereinfachung(self):
        s = balken()
        s.lasten_in = Lastbezug.Q
        s.f = "2"
        system, _ = modell_von(s)
        self.assertEqual((system.vereinfachung.lasten, system.vereinfachung.f), (Lastbezug.Q, F(2)))


class TestGerechnet(unittest.TestCase):
    def test_einfacher_balken(self):
        """qL²/8 in der Mitte -- im Befund und in der Herleitung."""
        befund, p = gerechnet(balken())
        self.assertTrue(befund.ergebnis.gueltig)
        ((art, wert, stellen),) = [
            (w.art, ds.formel(w.wert, "moment", befund.system.vereinfachung, ds.KLARTEXT),
             tuple(ds.laenge(s.x, ds.KLARTEXT) for s in w.stellen))
            for w in befund.extreme("Lastfall 1")["L1"]["M"].werte if w.art == GROESST]
        self.assertEqual((art, wert, stellen), (GROESST, "qL²/8", ("L/2",)))
        tabelle = next(b for b in p.alle_bloecke() if getattr(b, "titel", "") == "Extremwerte")
        self.assertTrue(tabelle.zeilen)

    def test_eine_meldung_der_beschreibung_haelt_an(self):
        """Zwei Lastfaelle gleichen Namens: kein Ergebnis, nur die Meldung."""
        s = balken()
        s.lastfall("Lastfall 1")
        befund, _ = gerechnet(s)
        self.assertFalse(befund.ergebnis.faelle)
        self.assertTrue(any(m.haelt_an for m in befund.ergebnis.meldungen))

    def test_beweglich(self):
        """Zwei Rollen: das System ist beweglich -- eine Meldung, keine Ausnahme."""
        befund, _ = gerechnet(self._zwei_rollen())
        self.assertFalse(befund.ergebnis.gueltig)

    def test_rahmen_in_ei_und_q(self):
        """
        Zwei Felder, zwei Geschosse, q auf den Riegeln und F am Kopf,
        vereinfacht mit EA = 1000·EI/L² und F = qL: die
        Stellen der Extremwerte sind Nullstellen mit riesigen Koeffizienten.
        Ihre Wurzeln wurden zerlegt, bis die Rechnung nach Minuten noch lief;
        jetzt steht die Stelle genaehert da (2026-12-17).
        """
        s = BalkensystemAnalytischEintrag.neu("y1", "Rahmen")
        s.steifigkeit_in, s.lasten_in = "EI", "q"
        riegel = []
        for x in range(3):
            s.linie((x, 0), (x, 1))
            s.linie((x, 1), (x, 2))
            s.lager_an(s.linien[-2].von, "eingespannt")
        for z in (1, 2):
            riegel += [s.linie((0, z), (1, z)), s.linie((1, z), (2, z))]
        for stab in riegel:
            s.stablast(s.lastfaelle[0], stab)
        s.knotenlast(s.lastfaelle[0], (0, 2), 1, art="kraft", richtung="waagrecht")
        befund, _ = gerechnet(s)
        self.assertTrue(befund.ergebnis.gueltig)
        stellen = [st for je in befund.extreme("Lastfall 1").values() for x in je.values()
                   for w in x.werte for st in w.stellen]
        self.assertTrue(any(not st.genau for st in stellen))
        self.assertTrue(all(0 <= st.naeherung <= 1 for st in stellen))

    def test_koordinate_mit_vielen_stellen(self):
        """
        Ein schraeger Stab, dessen Knoten mit sechzehn Stellen getippt ist,
        etwa √2/2 aus dem Taschenrechner: seine Laenge genau zu rechnen
        hiesse, nach zehnstelligen Primzahlen zu suchen. Die Rechnung sagt es
        am Stab, statt zu haengen; gezeichnet wird er mit seiner genaeherten
        Laenge. Waagrecht geht dieselbe Zahl genau (2026-12-17).
        """
        roh = balken().als_dict()
        roh["knoten"][1].update(x="0.7071067811865476", z="1")
        s = BalkensystemAnalytischEintrag.aus_dict(roh, "y1")
        befund, _ = gerechnet(s)
        self.assertFalse(befund.ergebnis.gueltig)
        (meldung,) = [m for m in befund.ergebnis.meldungen if "Stellen" in m.text]
        self.assertEqual((meldung.elemente, meldung.fehler), (("L1",), True))
        self.assertTrue(analytischdaten.linien(s)["L1"]["laenge"].startswith("≈ 1.225"))
        roh["knoten"][1].update(x="0.7071067811865476", z="0")
        befund, _ = gerechnet(BalkensystemAnalytischEintrag.aus_dict(roh, "y1"))
        self.assertTrue(befund.ergebnis.gueltig)

    @staticmethod
    def _zwei_rollen():
        s = BalkensystemAnalytischEintrag.neu("y1", "Balken")
        linie = s.linie((0, 0), (1, 0))
        s.lager_an(linie.von, "verschieblich")
        s.lager_an(linie.bis, "verschieblich")
        s.stablast(s.lastfaelle[0], linie)
        return s


class TestFuerDieSeite(unittest.TestCase):
    """Was die Seite von einem gerechneten System bekommt (:mod:`opencivil.web.analytischdaten`)."""

    def test_marke_in_der_mitte(self):
        """Das Bild des Moments: «qL²/8» bei «L/2», nur dort, die Enden sind null."""
        befund, _ = gerechnet(balken())
        (marke,) = analytischdaten.verlauf(befund, "Lastfall 1")["staebe"]["L1"]["marken"]["M"]
        self.assertEqual((marke["x"], marke["text"], marke["stelle"]), (0.5, "qL²/8", "L/2"))
        self.assertAlmostEqual(marke["v"], 1 / 8)

    def test_verschiebungen_zu_ihrer_seite(self):
        """
        u_x und u_z stehen auf der Seite, in die ihre Achse zeigt -- eine
        Durchbiegung nach unten unten, eine Verschiebung nach links links.
        Liegt der Stab in der Achse, zur gestrichelten Faser.
        """
        befund, _ = gerechnet(balken())
        achsen = analytischdaten.verlauf(befund, "Lastfall 1")["staebe"]["L1"]["achsen"]
        self.assertEqual((achsen["z"], achsen["ux"], achsen["uz"]), ([0, -1], [0, -1], [0, 1]))
        # Ein Pfosten, der nach unten laeuft: seine Faser liegt links, u_x positiv rechts.
        self.assertEqual(analytischdaten._quer(0.0, -1.0, 0), (1.0, 0.0))
        self.assertEqual(analytischdaten._quer(0.0, -1.0, 1), (-1.0, 0.0))

    def test_form_nur_was_vorkommt(self):
        """
        Unter dem Bild steht, womit gezeichnet ist, nur wo die Formeln es
        offen lassen: beim Balken mit q nichts -- EA kommt nicht vor --, mit
        einer Kraft längs EA und F, mit «Vereinfachen» wieder nichts.
        """
        befund, _ = gerechnet(balken())
        self.assertIsNone(analytischdaten.uebersicht(befund)["form"])
        self.assertEqual(analytischdaten.uebersicht(befund)["verhaeltnisse"], ["ea"])
        s = balken()
        s.knotenlast(s.lastfaelle[0], (1, 0), "1", art=Knotenlastart.KRAFT, richtung="waagrecht")
        befund, _ = gerechnet(s)
        uebersicht = analytischdaten.uebersicht(befund)
        self.assertEqual((uebersicht["form"], uebersicht["verhaeltnisse"]),
                         ("Form mit EA = 1000EI/L², F = qL", ["ea", "f"]))
        self.assertEqual(analytischdaten.verlauf(befund, "Lastfall 1")["form"], uebersicht["form"])
        s.steifigkeit_in, s.lasten_in = Steifigkeitsbezug.EI, Lastbezug.Q
        befund, _ = gerechnet(s)
        self.assertIsNone(analytischdaten.uebersicht(befund)["form"])

    def test_eine_last_allein(self):
        """
        Ein Kragarm nur mit F: unter dem Bild steht nichts, und «Vereinfachen»
        fragt nicht nach F/(qL) -- erst, wo F in q stehen soll.
        """
        s = BalkensystemAnalytischEintrag.neu("y1", "Kragarm")
        linie = s.linie((0, 0), (1, 0))
        s.lager_an(linie.von, "eingespannt")
        s.knotenlast(s.lastfaelle[0], linie.bis, "1", art=Knotenlastart.KRAFT)
        befund, _ = gerechnet(s)
        uebersicht = analytischdaten.uebersicht(befund)
        self.assertEqual((uebersicht["form"], uebersicht["verhaeltnisse"]), (None, ["ea"]))
        s.lasten_in = Lastbezug.Q
        befund, _ = gerechnet(s)
        self.assertEqual(analytischdaten.uebersicht(befund)["verhaeltnisse"], ["ea", "f"])

    def test_katalog(self):
        """Jede Zahl ein Bruch, je Richtung eines Lagers das Zeichen der Feder, die Wahl von «Vereinfachen»."""
        k = analytischdaten.katalog()
        self.assertTrue(k["genau"])
        self.assertEqual([(f["feld"], f["feder"]) for f in k["lagerfelder"]],
                         [("x", "k"), ("z", "k"), ("phi", "k_φ")])
        self.assertEqual([w["wert"] for w in k["steifigkeit_in"]], ["allgemein", "EI", "EA"])
        self.assertEqual([w["wert"] for w in k["lasten_in"]], ["allgemein", "q", "F", "M"])


if __name__ == "__main__":
    unittest.main()
