"""
Tests fuer den M-N-Nachweis der Platte. Den Plattenquerschnitt selbst --
Werkstoffgesetze, Dehnungsebene, Querschnittswerte -- prueft
tests/test_plattenquerschnitt.py; bis 2026-11-20 stand er hier, in einer
Datei von ueber tausend Zeilen.

Die Eckwerte der Resistenzlinie lassen sich von Hand nachrechnen und werden
darum genau geprueft; fuer den Biegewiderstand wird gegen die Handrechnung mit
Spannungsblock verglichen, die naturgemaess leicht abweicht.
"""

import math
import unittest

from opencivil.core.einheiten import EINHEITSLOS, KN, KNM, MM, Groesse
from opencivil.core.rechenwerk import Rechenwerk
from opencivil.material.beton import beton
from opencivil.material.betonstahl import betonstahl
from opencivil.core.nachweis import OHNE_EINWIRKUNG, Stand
from opencivil.core.protokoll import HinweisBlock, TextBlock
from opencivil.nachweis.biegung_normalkraft import (
    BiegungNormalkraft, Erfuellungsart, Schnittgroessen,
)
from opencivil.nachweis.linie import MOMENT, schnitte
from opencivil.querschnitt.platte import Richtung
from opencivil.querschnitt.werkstoffgesetz import Stahlgesetz
from tests.platten import einfache_platte, lage, platte, symmetrische_platte


def kreuzungen(punkte):
    """
    Die Kantenpaare eines geschlossenen Polygons, die sich kreuzen.

    Eine Resistenzlinie ist der Rand eines zusammenhängenden Bereichs; kreuzt
    sie sich, stimmen weder der Punkt-in-Linie-Test noch die Schnittsuche.
    """
    def richtung(p, q, r):
        return (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])

    def kreuzt(a, b, c, d):
        return ((richtung(a, b, c) > 0) != (richtung(a, b, d) > 0)
                and (richtung(c, d, a) > 0) != (richtung(c, d, b) > 0))

    anzahl = len(punkte)
    return [(i, j) for i in range(anzahl) for j in range(i + 2, anzahl)
            if not (i == 0 and j == anzahl - 1)          # gemeinsamer Ringschluss
            and kreuzt(punkte[i], punkte[(i + 1) % anzahl],
                       punkte[j], punkte[(j + 1) % anzahl])]


# ---------------------------------------------------------------------------


class TestResistenzlinie(unittest.TestCase):
    def setUp(self):
        self.platte = einfache_platte()
        self.werk = Rechenwerk()
        self.platte.ins_rechenwerk(self.werk)
        self.nachweis = BiegungNormalkraft(
            self.platte,
            [Schnittgroessen("Feld", M_Ed=Groesse(100, KNM))],
            Richtung.X,
        )
        self.werk.registriere(self.nachweis)
        self.loesung = self.werk.loese(
            self.nachweis.d_eckwerte["M_Rd_max"].id,
            self.nachweis.d_ausnutzung["Feld"].id,
        )
        self.befund = self.loesung.befund(self.nachweis)

    def eck(self, name: str) -> Groesse:
        return self.loesung.groesse(self.nachweis.d_eckwerte[name].id)

    def test_linie_schneidet_sich_nicht_selbst(self):
        """
        Eine Resistenzlinie ist der Rand eines zusammenhängenden Bereichs. Kreuzt
        sie sich, stimmt weder der Punkt-in-Linie-Test noch die Schnittsuche --
        und beides trägt jedes Urteil dieses Nachweises.
        """
        linie = self.befund.linie
        self.assertEqual(list(kreuzungen([(p.M, p.N) for p in linie])), [])

    def test_keine_faser_ueberschreitet_die_bruchdehnung(self):
        for p in self.befund.linie:
            self.assertGreaterEqual(min(p.eps_oben, p.eps_unten), -0.0035 - 1e-12)

    def test_keine_doppelten_punkte(self):
        linie = self.befund.linie
        for i in range(len(linie)):
            a, b = linie[i], linie[(i + 1) % len(linie)]
            with self.subTest(i=i):
                self.assertGreater(abs(a.N - b.N) + abs(a.M - b.M), 0.0)

    def test_groesste_zugkraft_ist_summe_der_fliesskraefte(self):
        a_s = math.pi * 18**2 / 4 * (1000 / 150) * 1e-6  # m^2
        f_yd = 500 / 1.15 * 1e6
        self.assertAlmostEqual(
            self.eck("N_Rd_zug").in_einheit(KN), a_s * f_yd / 1e3, delta=1.0
        )

    def test_gleichmaessiger_druck(self):
        """
        Bei reinem Druck ist eps_c1d massgebend, nicht eps_c2d -- und bei
        eps_c1d = 2.0 ‰ fliesst der Stahl noch nicht (eps_yd = 2.17 ‰).
        Anzusetzen ist also E_s * eps_c1d = 400 N/mm^2, nicht f_yd = 435.
        """
        a_s = math.pi * 18**2 / 4 * (1000 / 150) * 1e-6
        sigma_s = 200e9 * 0.002
        erwartet = -(20e6 * (1.0 * 0.3 - a_s) + a_s * sigma_s) / 1e3

        gleichmaessig = [
            p for p in self.befund.linie if abs(p.eps_oben - p.eps_unten) < 1e-9
        ]
        druckpunkt = min(gleichmaessig, key=lambda p: p.N)
        self.assertAlmostEqual(druckpunkt.eps_oben * 1000, -2.0, places=6)
        self.assertAlmostEqual(druckpunkt.N / 1e3, erwartet, delta=0.5)

    def test_groesste_druckkraft_liegt_leicht_neben_dem_reinen_druck(self):
        """
        Der Grösstwert der Druckkraft tritt nicht bei gleichmässiger Stauchung
        auf: eine leicht geneigte Ebene staucht die untere Bewehrung über
        eps_yd hinaus, sodass sie mit f_yd statt mit E_s*eps mitträgt.
        """
        extrem = min(self.befund.linie, key=lambda p: p.N)
        gleichmaessig = min(
            (p for p in self.befund.linie if abs(p.eps_oben - p.eps_unten) < 1e-9),
            key=lambda p: p.N)
        self.assertLess(extrem.N, gleichmaessig.N)
        self.assertGreater(extrem.N, gleichmaessig.N * 1.02)
        self.assertNotAlmostEqual(extrem.eps_oben, extrem.eps_unten, places=6)

    def test_biegewiderstand_bei_n_null_deckt_sich_mit_handrechnung(self):
        """
        Handrechnung mit Spannungsblock:

            a_s   = pi*18^2/4 * 1000/150      = 1696 mm^2
            F_s   = 1696 * 500/1.15           =  737 kN
            x_eff = 737e3 / (20 * 1000)       = 36.9 mm
            M_Rd  = 737 * (261 - 36.9/2)      ≈ 179 kNm
        """
        momente = schnitte(self.befund.linie, MOMENT, 0.0)
        m_rd = max(momente) / 1e3
        self.assertAlmostEqual(m_rd, 179.0, delta=8.0)

    def test_nur_untere_bewehrung_gibt_bei_n_null_kaum_negatives_moment(self):
        momente = schnitte(self.befund.linie, MOMENT, 0.0)
        self.assertLess(abs(min(momente)) / 1e3, 20.0)

    def test_groesstes_moment_liegt_beim_balancepunkt(self):
        """
        Der Höchstwert von M liegt nicht bei N = 0, sondern unter Druck:
        eine Normaldruckkraft vergrössert den Momentenwiderstand, bis die
        Druckzone zu gross wird. Das ist die charakteristische Bauchform des
        Interaktionsdiagramms.
        """
        bester = max(self.befund.linie, key=lambda punkt: punkt.M)
        self.assertLess(bester.N, 0.0)
        m_bei_null = max(schnitte(self.befund.linie, MOMENT, 0.0))
        self.assertGreater(bester.M, m_bei_null)

    def test_protokoll_zeigt_die_handrechnung(self):
        """
        Hergeleitet wird die Handrechnung, nicht die genaue Linie.

        Die genaue Linie entsteht aus hunderten Faserintegrationen; sie in die
        Mitschrift zu schreiben hiesse, Zeilen zu liefern, die niemand
        nachrechnen kann. Sie steht nur noch zum Vergleich im Diagramm.
        """
        from opencivil.core.protokoll import GleichungBlock, TabellenBlock

        bloecke = list(self.loesung.protokoll.alle_bloecke())
        titel = [b.titel for b in bloecke if isinstance(b, TabellenBlock)]
        self.assertIn("Zusammengefasste Bewehrung", titel)
        self.assertIn("Eckpunkte der Resistenzlinie aus Handrechnung", titel)

        # Die Herleitung der genauen Linie ist stillgelegt.
        self.assertNotIn("Stützstellen des Dehnungsfächers", titel)
        gleichungen = [b.latex for b in bloecke if isinstance(b, GleichungBlock)]
        self.assertFalse(any(r"\int_A" in g for g in gleichungen),
                         "die Faserintegration gehört nicht mehr in die Mitschrift")

    def test_protokoll_zeigt_die_formeln_der_eckpunkte(self):
        """Jeder Eckpunkt muss mit seiner Formel dastehen, nicht nur als Zahl."""
        from opencivil.core.protokoll import GleichungBlock

        titel = [b.titel for b in self.loesung.protokoll.alle_bloecke()
                 if isinstance(b, GleichungBlock)]
        for erwartet in (
            "Gleichmässiger Druck, ohne Bewehrung",
            "Beide Lagen fliessen auf Zug",
            "Druckzonenhöhe aus dem Kräftegleichgewicht",
            "Momentenwiderstand bei reiner Biegung",
        ):
            with self.subTest(titel=erwartet):
                self.assertIn(erwartet, titel)

    def test_protokoll_zeigt_die_interpolation(self):
        """
        Der Widerstand darf nicht vom Himmel fallen.

        Bei einer Normalkraft zwischen zwei Eckpunkten muss dastehen, zwischen
        welchen interpoliert wurde und mit welchem Anteil.
        """
        from opencivil.core.protokoll import GleichungBlock, TabellenBlock

        werk = Rechenwerk()
        platte = einfache_platte()
        platte.ins_rechenwerk(werk)
        nachweis = BiegungNormalkraft(
            platte,
            [Schnittgroessen("Druck", M_Ed=Groesse(100, KNM), N_Ed=Groesse(-200, KN))],
            Richtung.X,
        )
        werk.registriere(nachweis)
        loesung = werk.loese(nachweis.d_ausnutzung["Druck"].id)

        bloecke = list(loesung.protokoll.alle_bloecke())
        self.assertIn("Stützpunkte der Interpolation",
                      [b.titel for b in bloecke if isinstance(b, TabellenBlock)])
        self.assertTrue(any(
            isinstance(b, GleichungBlock) and "Widerstand bei festgehaltenem" in b.titel
            for b in bloecke))

    def test_bei_n_null_wird_nicht_interpoliert(self):
        """
        Trifft die Einwirkung genau einen Eckpunkt, ist nichts zu interpolieren.

        Bei ``N_Ed = 0`` stand dort ein Bruch mit null im Zähler --
        ``(0.0 - 0.0)/(910.6 - 0.0)`` --, der nichts erklärt und nur aussieht,
        als wäre etwas gerechnet worden. Jetzt steht der Eckpunkt selbst da.
        """
        from opencivil.core.protokoll import GleichungBlock, TabellenBlock

        bloecke = list(self.loesung.protokoll.alle_bloecke())
        self.assertNotIn("Stützpunkte der Interpolation",
                         [b.titel for b in bloecke if isinstance(b, TabellenBlock)])
        gleichungen = [b for b in bloecke if isinstance(b, GleichungBlock)]
        self.assertFalse(
            any(r"\frac{0.0 - 0.0}" in b.latex for b in gleichungen),
            "der entartete Bruch gehört nicht in die Mitschrift")
        self.assertTrue(
            any("liegt genau dort" in (b.titel or "") for b in gleichungen),
            "der getroffene Eckpunkt muss benannt sein")

    def test_der_massstab_steht_nicht_in_der_mitschrift(self):
        """
        Ob waagrecht oder senkrecht gemessen wird, ist eine Festlegung und
        kein Rechenschritt -- sie gehört nicht in die Herleitung.
        """
        from opencivil.core.protokoll import TextBlock

        texte = " ".join(b.text for b in self.loesung.protokoll.alle_bloecke()
                         if isinstance(b, TextBlock))
        self.assertNotIn("Massgebender Massstab", texte)


class TestSymmetrisch(unittest.TestCase):
    def setUp(self):
        self.platte = symmetrische_platte()
        self.werk = Rechenwerk()
        self.platte.ins_rechenwerk(self.werk)
        self.nachweis = BiegungNormalkraft(
            self.platte, [Schnittgroessen("Feld", M_Ed=Groesse(50, KNM))], Richtung.X
        )
        self.werk.registriere(self.nachweis)
        self.loesung = self.werk.loese(self.nachweis.d_eckwerte["M_Rd_max"].id)

    def test_linie_ist_punktsymmetrisch(self):
        """Bei symmetrischer Bewehrung muss M_Rd^+ = -M_Rd^- gelten."""
        m_plus = self.loesung.groesse(self.nachweis.d_eckwerte["M_Rd_max"].id).in_einheit(KNM)
        m_minus = self.loesung.groesse(self.nachweis.d_eckwerte["M_Rd_min"].id).in_einheit(KNM)
        self.assertAlmostEqual(m_plus, -m_minus, delta=0.5)


class TestErfuellungsgrad(unittest.TestCase):
    def _pruefe(self, kombinationen, querschnitt=None):
        platte = querschnitt if querschnitt is not None else einfache_platte()
        werk = Rechenwerk()
        platte.ins_rechenwerk(werk)
        nachweis = BiegungNormalkraft(platte, kombinationen, Richtung.X)
        werk.registriere(nachweis)
        loesung = werk.loese(*[d.id for d in nachweis.d_ausnutzung.values()])
        return nachweis, loesung

    def test_kleines_moment_ist_erfuellt(self):
        nachweis, loesung = self._pruefe([Schnittgroessen("Feld", M_Ed=Groesse(100, KNM))])
        self.assertTrue(loesung.alle_nachweise_erfuellt)
        grad = loesung.groesse(nachweis.d_ausnutzung["Feld"].id).in_einheit(EINHEITSLOS)
        self.assertGreater(grad, 1.0)   # Erfüllungsgrad, nicht Ausnutzung

    def test_zu_grosses_moment_ist_nicht_erfuellt(self):
        nachweis, loesung = self._pruefe([Schnittgroessen("Feld", M_Ed=Groesse(400, KNM))])
        self.assertFalse(loesung.alle_nachweise_erfuellt)
        grad = loesung.groesse(nachweis.d_ausnutzung["Feld"].id).in_einheit(EINHEITSLOS)
        self.assertLess(grad, 1.0)

    def test_mehrere_kombinationen_gleichzeitig(self):
        # Alle drei mit demselben Massstab, sonst vergleicht man Momenten- mit
        # Normalkraftwiderständen -- zwei verschiedene Grössen.
        waagrecht = Erfuellungsart.NORMALKRAFT_KONSTANT
        kombinationen = [
            Schnittgroessen("Feld", M_Ed=Groesse(100, KNM), art=waagrecht),
            Schnittgroessen("Feld_mit_Druck", M_Ed=Groesse(100, KNM),
                            N_Ed=Groesse(-200, KN), art=waagrecht),
            Schnittgroessen("Feld_mit_Zug", M_Ed=Groesse(100, KNM),
                            N_Ed=Groesse(200, KN), art=waagrecht),
        ]
        nachweis, loesung = self._pruefe(kombinationen)
        self.assertEqual(len(loesung.urteile), 3)
        eta = {
            k.name: loesung.groesse(nachweis.d_ausnutzung[k.name].id).in_einheit(EINHEITSLOS)
            for k in kombinationen
        }
        # Zug verringert den Momentenwiderstand, Druck erhöht ihn -- der Bauch
        # des Interaktionsdiagramms. Siehe test_handrechnung_hat_einen_bauch.
        self.assertLess(eta["Feld_mit_Zug"], eta["Feld"])
        self.assertGreater(eta["Feld_mit_Druck"], eta["Feld"])

    def test_es_gilt_der_kleinere_der_beiden_massstaebe(self):
        """
        Gerechnet werden beide Wege, massgebend ist der ungünstigere.

        Vorher entschied eine Schwelle am Anteil der Grenznormalkraft, ob
        waagrecht (Momentenwiderstand bei festgehaltener Normalkraft) oder
        senkrecht gemessen wird. Das war eine Faustregel -- und sie konnte den
        grösseren der beiden Erfüllungsgrade stehen lassen, also den
        günstigeren. Jetzt wird nicht mehr geraten.
        """
        from opencivil.nachweis.biegung_normalkraft import geo

        nachweis, loesung = self._pruefe([Schnittgroessen("x", M_Ed=Groesse(100, KNM))])
        befund = loesung.befund(nachweis)
        N_zug = max(p.N for p in befund.handlinie)
        N_druck = min(p.N for p in befund.handlinie)

        for anteil, N_grenze, was in [
            (0.20, N_zug, "wenig Zug"), (0.30, N_zug, "viel Zug"),
            (0.50, N_druck, "wenig Druck"), (0.70, N_druck, "viel Druck"),
        ]:
            with self.subTest(fall=was):
                kombination = Schnittgroessen(
                    "x", M_Ed=Groesse(100, KNM),
                    N_Ed=Groesse.aus_si(N_grenze * anteil, KN))
                beide = [nachweis._messen(befund.massgebend, kombination, achse, True)
                         for achse in (geo.MOMENT, geo.NORMALKRAFT)]
                grade = [g.erfuellungsgrad for g in beide if g is not None]
                gewaehlt = nachweis._auswerten(befund.massgebend, kombination, {})
                self.assertAlmostEqual(gewaehlt.erfuellungsgrad, min(grade))

    def test_ein_vorgegebener_massstab_bleibt_stehen(self):
        """
        Wer die Richtung selbst wählt, bekommt sie -- auch die ungünstigere.

        Der Vergleich gilt nur für `automatisch`; sonst liesse sich ein
        Zwischenwert gar nicht mehr gezielt nachrechnen.
        """
        nachweis, loesung = self._pruefe([
            Schnittgroessen("N_fest", M_Ed=Groesse(100, KNM), N_Ed=Groesse(-200, KN),
                            art=Erfuellungsart.NORMALKRAFT_KONSTANT),
            Schnittgroessen("M_fest", M_Ed=Groesse(100, KNM), N_Ed=Groesse(-200, KN),
                            art=Erfuellungsart.MOMENT_KONSTANT),
        ])
        nach_name = {a.schnittgroessen.name: a
                     for a in loesung.befund(nachweis).auswertungen}
        self.assertIs(nach_name["N_fest"].massstab, Erfuellungsart.NORMALKRAFT_KONSTANT)
        self.assertIs(nach_name["M_fest"].massstab, Erfuellungsart.MOMENT_KONSTANT)

    def test_handrechnung_hat_einen_bauch(self):
        """
        Auch das Polygon zeigt den Bauch unter Druck.

        Eine Normaldruckkraft vergrössert den Momentenwiderstand, bis die
        Druckzone zu gross wird. Beim Polygon kommt das vom Eckpunkt bei
        x = h/2.

        Beide Höchstwerte liegen nahe beieinander. Auf welcher Seite die
        Handrechnung landet, ist nicht festgelegt und soll es auch nicht sein:
        sie vernachlässigt den gedrückten Stahl (das drückt), setzt dafür aber
        einen Spannungsblock der Höhe 0.85x an, dessen Resultierende etwas über
        der Parabel-Rechteck-Beziehung liegt (das hebt). Welcher Einfluss
        überwiegt, hängt vom Querschnitt ab.
        """
        nachweis, loesung = self._pruefe(
            [Schnittgroessen("Druck", M_Ed=Groesse(100, KNM), N_Ed=Groesse(-200, KN))])

        befund = loesung.befund(nachweis)
        genau = max(befund.linie, key=lambda punkt: punkt.M)
        hand = max(befund.handlinie, key=lambda punkt: punkt.M)
        self.assertLess(genau.N, 0.0, "die genaue Linie hat ihren Bauch unter Druck")
        self.assertLess(hand.N, 0.0, "das Polygon auch")
        self.assertAlmostEqual(hand.M / genau.M, 1.0, delta=0.10)

    def test_ohne_fliessen_rechnet_der_eckpunkt_elastisch(self):
        """
        Fliesst die Zugbewehrung bei x = h/2 nicht, rechnet der Eckpunkt mit
        σ_sd = E_s·ε_s < f_yd, statt wegzufallen.

        Der Fall aus der Oberfläche: x in der 2. Lage, darunter ⌀40 in y. Ohne
        den Eckpunkt lief das Polygon geradlinig vom reinen Druck zu
        M_Rd(N = 0) -- bei N = -2000 kN standen von Hand 81 kNm, genau 282.
        """
        querschnitt = platte(
            [lage(1, Richtung.Y, phi=40.0), lage(2, Richtung.X, phi=16.0),
             lage(3, Richtung.X, phi=12.0), lage(4, Richtung.Y, phi=12.0)])
        nachweis, loesung = self._pruefe(
            [Schnittgroessen("Druck", M_Ed=Groesse(200, KNM), N_Ed=Groesse(-2000, KN))],
            querschnitt=querschnitt)

        befund = loesung.befund(nachweis)
        self.assertEqual(
            2, sum(1 for q in befund.handlinie if q.name.startswith("x = h/2")))
        self.assertEqual(kreuzungen([(q.M, q.N) for q in befund.handlinie]), [])
        hand = max(schnitte(befund.handlinie, MOMENT, -2000e3))
        genau = max(schnitte(befund.linie, MOMENT, -2000e3))
        # Innerhalb der genauen Linie, aber nicht mehr weit davon.
        self.assertLess(hand, genau)
        self.assertGreater(hand / genau, 0.8)

    def test_alle_drei_massstaebe_liefern_ein_ergebnis(self):
        kombinationen = [
            Schnittgroessen("N_konst", M_Ed=Groesse(100, KNM), N_Ed=Groesse(-100, KN),
                            art=Erfuellungsart.NORMALKRAFT_KONSTANT),
            Schnittgroessen("M_konst", M_Ed=Groesse(100, KNM), N_Ed=Groesse(-100, KN),
                            art=Erfuellungsart.MOMENT_KONSTANT),
            Schnittgroessen("naechster", M_Ed=Groesse(100, KNM), N_Ed=Groesse(-100, KN),
                            art=Erfuellungsart.NAECHSTER_PUNKT),
        ]
        nachweis, loesung = self._pruefe(kombinationen)
        for k in kombinationen:
            grad = loesung.groesse(nachweis.d_ausnutzung[k.name].id).in_einheit(EINHEITSLOS)
            with self.subTest(art=k.art):
                self.assertGreater(grad, 1.0)
        # Derselbe Punkt liegt drin -- unabhängig vom Massstab.
        self.assertTrue(loesung.alle_nachweise_erfuellt)

    def test_widerstand_durch_einwirkung_ist_der_grad(self):
        """
        In jedem Massstab, auch beim kürzesten Abstand: dort sind es Längen
        im normierten Diagramm. Vorher stand das Moment des nächsten Punkts
        gegen M_Ed da -- 175.1 / 150, wo der Grad 1.40 war.
        """
        kombinationen = [
            Schnittgroessen(art.value, M_Ed=Groesse(100, KNM), N_Ed=Groesse(-500, KN),
                            art=art)
            for art in (Erfuellungsart.NORMALKRAFT_KONSTANT,
                        Erfuellungsart.MOMENT_KONSTANT, Erfuellungsart.NAECHSTER_PUNKT)
        ]
        _, loesung = self._pruefe(kombinationen)
        for u in loesung.urteile:
            with self.subTest(fall=u.fall):
                self.assertAlmostEqual(
                    u.widerstand.groesse.si / u.einwirkung.groesse.si,
                    u.erfuellungsgrad.si, places=9)

    def test_begruendung_nennt_den_widerstand(self):
        nachweis, loesung = self._pruefe([Schnittgroessen("Feld", M_Ed=Groesse(100, KNM))])
        self.assertTrue(loesung.urteile[0].begruendung.startswith("M_Rd = "))

    def test_normalkraft_ausserhalb_ist_nicht_erfuellt(self):
        nachweis, loesung = self._pruefe(
            [Schnittgroessen("Zugbruch", M_Ed=Groesse(0, KNM), N_Ed=Groesse(5000, KN))]
        )
        self.assertFalse(loesung.alle_nachweise_erfuellt)

    def test_ohne_schnitt_mit_der_linie_rot_statt_grau(self):
        """
        Bei fester Normalkraft jenseits jedes Widerstands schneidet keine
        Gerade die Linie: die Einwirkung liegt ausserhalb, es fehlt nichts.
        Bis 2026-12-11 stand der Fall grau «nicht geführt», im Diagramm rot,
        und die Herleitung nannte den Grund zweimal.
        """
        k = Schnittgroessen("Zerdrückt", M_Ed=Groesse(100, KNM), N_Ed=Groesse(-1e6, KN),
                            art=Erfuellungsart.NORMALKRAFT_KONSTANT)
        nachweis, loesung = self._pruefe([k])
        (u,) = loesung.urteile
        self.assertEqual((u.stand, u.hinweis), (
            Stand.VERFEHLT, "Kein Schnitt mit der Resistenzlinie → Einwirkung ausserhalb."))
        self.assertEqual(loesung.befunde[nachweis.id].auswertungen[0].stand, Stand.VERFEHLT)
        saetze = [b.text for b in loesung.protokoll.alle_bloecke()
                  if isinstance(b, (TextBlock, HinweisBlock))]
        self.assertEqual(sum("Einwirkung ausserhalb" in s for s in saetze), 1, saetze)

    def test_zuviel_zug_mit_moment_ist_nicht_unendlich_erfuellt(self):
        """
        Mehr Zug, als der Stahl trägt, dazu ein Moment: die feste Normalkraft
        schneidet die Linie nicht, das feste Moment nur auf der Druckseite.
        Bis 2026-12-22 stand dort «nicht erfüllt, ∞».
        """
        nachweis, loesung = self._pruefe(
            [Schnittgroessen("Zug", M_Ed=Groesse(200, KNM), N_Ed=Groesse(5000, KN))])
        (u,) = loesung.urteile
        self.assertEqual((u.stand, u.erfuellungsgrad.si), (Stand.VERFEHLT, 0.0))

    def test_ohne_einwirkung_kein_nachweis(self):
        """
        Wie bei jedem Nachweis der Satz statt «erfüllt, ∞» -- in jedem
        Massstab; bis 2026-12-11 stand hier ∞.
        """
        kombinationen = [Schnittgroessen(art.value, M_Ed=Groesse(0, KNM), art=art)
                         for art in Erfuellungsart]
        nachweis, loesung = self._pruefe(kombinationen)
        self.assertEqual({(u.fall, u.stand, u.gradtext(), u.hinweis) for u in loesung.urteile},
                         {(art.value, Stand.OHNE, "–", OHNE_EINWIRKUNG) for art in Erfuellungsart})
        self.assertTrue(loesung.alle_nachweise_erfuellt)

    def test_ohne_kombination_bleiben_die_eckwerte(self):
        """
        Die Resistenzlinie gehört dem Querschnitt, nicht der Einwirkung.

        Ohne Kombinationen fällt kein Urteil -- die Eckwerte entstehen
        trotzdem. Der Nachweis gegen sprödes Versagen hält M_Rd(N=0) gegen das
        Rissmoment und braucht dafür keine Schnittgrösse.
        """
        platte = einfache_platte()
        werk = Rechenwerk()
        platte.ins_rechenwerk(werk)
        nachweis = BiegungNormalkraft(platte, [], Richtung.X)
        werk.registriere(nachweis)
        loesung = werk.loese(nachweis.d_eckwerte["M_Rd_N0_pos"].id)
        self.assertTrue(loesung.vollstaendig)
        self.assertEqual(loesung.urteile, [])
        self.assertGreater(
            loesung.groesse(nachweis.d_eckwerte["M_Rd_N0_pos"].id).si, 0.0)


class TestRueckverfolgungNachweis(unittest.TestCase):
    def test_nachweis_zieht_die_ganze_kette(self):
        platte = einfache_platte()
        werk = Rechenwerk()
        platte.ins_rechenwerk(werk)
        nachweis = BiegungNormalkraft(
            platte, [Schnittgroessen("Feld", M_Ed=Groesse(100, KNM))], Richtung.X
        )
        werk.registriere(nachweis)
        ziel = nachweis.d_ausnutzung["Feld"].id
        loesung = werk.loese(ziel)

        benoetigt = loesung.benoetigte_werte(ziel)
        for erwartet in (
            platte.beton.id_von("f_cd"),
            platte.beton.id_von("f_ck"),
            platte.beton.id_von("E_cm"),
            platte.id_von("lage.1g.a_s"),
            platte.id_von("lage.1g.z"),
            platte.id_von("h"),
        ):
            self.assertIn(erwartet, benoetigt)

    def test_fehlender_kennwert_wird_benannt(self):
        """Ohne E_cm lässt sich die Parabel daneben nicht aufbauen."""
        platte = einfache_platte()
        werk = Rechenwerk()
        platte.ins_rechenwerk(werk)
        nachweis = BiegungNormalkraft(
            platte, [Schnittgroessen("Feld", M_Ed=Groesse(100, KNM))], Richtung.X
        )
        werk.registriere(nachweis)
        # Die Kette zu E_cm wird gekappt.
        werk._nach_ausgabe.pop(platte.beton.id_von("E_cm"))
        loesung = werk.loese(nachweis.d_ausnutzung["Feld"].id)
        self.assertFalse(loesung.vollstaendig)
        self.assertIn(
            platte.beton.id_von("E_cm"), [f.id for f in loesung.fehlende]
        )


class TestHandrechnungSymbole(unittest.TestCase):
    """
    Die zusammengefassten Lagen tragen ihren Index und ihre Teile.

    Beides ging verloren, als die Posten als blanke Tupel an die
    Handrechnung gingen: die Mitschrift schrieb ``A_{s,}`` mit
    leerem Index, und die Herleitung des Schwerpunkts fiel still aus, weil sie
    ``len(teile) > 1`` verlangt.
    """

    def mitschrift(self, qs) -> str:
        werk = Rechenwerk()
        qs.ins_rechenwerk(werk)
        nachweis = BiegungNormalkraft(
            qs, [Schnittgroessen("Feld", M_Ed=Groesse(100, KNM))], Richtung.X)
        werk.registriere(nachweis)
        loesung = werk.loese(nachweis.d_ausnutzung["Feld"].id)
        self.assertTrue(loesung.vollstaendig)
        return "\n".join(
            str(getattr(b, "latex", "") or "") for b in loesung.protokoll.bloecke)

    def test_kein_symbol_mit_leerem_index(self):
        text = self.mitschrift(einfache_platte())
        self.assertNotIn("A_{s,}", text)
        self.assertNotIn("d_{}", text)

    def test_zusammengefasste_lage_traegt_den_index_ihrer_teile(self):
        """Grund 1,x,g und Zulage 1,x,z ergeben zusammen 1,x."""
        text = self.mitschrift(platte([
            lage(1, Richtung.X, phi=18.0, zulage=12.0),
            lage(2, Richtung.Y), lage(3, Richtung.Y), lage(4, Richtung.X, phi=12.0),
        ]))
        self.assertIn("A_{s,1,x}", text)
        self.assertIn("d_{4,x}", text)

    def test_der_schwerpunkt_wird_hergeleitet_wo_zwei_posten_zusammenkommen(self):
        """
        Besteht eine Seite aus Grundbewehrung und Zulage, muss dastehen, wie
        ihre gemeinsame Tiefe z entsteht -- sonst fällt der Wert aus dem
        Nichts. Die statische Höhe d folgt daraus in einer eigenen Zeile.
        """
        text = self.mitschrift(platte([
            lage(1, Richtung.X, phi=18.0, zulage=12.0),
            lage(2, Richtung.Y), lage(3, Richtung.Y), lage(4, Richtung.X, phi=12.0),
        ]))
        # Ein- oder mehrzeilig gesetzt -- «=» oder «&=».
        self.assertRegex(
            text, r"z_\{1,x\} &?= \\frac\{A_\{s,1,x,g\} \\cdot z_\{1,x,g\}")
        self.assertIn("A_{s,1,x} = A_{s,1,x,g} + A_{s,1,x,z}", text)
        self.assertIn("d_{1,x} = z_{1,x}", text)
        self.assertIn(r"d_{4,x} = h - z_{4,x}", text)

    def test_ohne_zulage_gibt_es_nichts_herzuleiten(self):
        """Eine Seite aus einem einzigen Posten braucht keine Schwerpunktformel."""
        text = self.mitschrift(einfache_platte())
        self.assertNotIn(r"\frac{A_{s,1,x,g} \cdot z_{1,x,g}", text)



class TestOhneZugbewehrung(unittest.TestCase):
    """
    Ein Widerstand darf nicht aus dem Nichts entstehen.

    Ohne Bewehrung auf der gezogenen Seite gab es trotzdem einen Eckpunkt
    x = h/2: der Betondruckblock stand allein da und schob dem Polygon ein
    Moment unter. Eine Platte nur mit unterer Bewehrung wies so ein negatives
    Moment von 220 kNm nach.
    """

    def nur_unten(self):
        return platte([
            lage(1, Richtung.X, phi=18.0),
            lage(2, Richtung.Y), lage(3, Richtung.Y), lage(4, Richtung.X),
        ])

    def linie(self, qs):
        """Der Befund des M-N-Nachweises an diesem Querschnitt."""
        werk = Rechenwerk()
        qs.ins_rechenwerk(werk)
        nachweis = BiegungNormalkraft(
            qs, [Schnittgroessen("Feld", M_Ed=Groesse(100, KNM))], Richtung.X)
        werk.registriere(nachweis)
        return werk.loese(nachweis.d_ausnutzung["Feld"].id).befund(nachweis)

    def test_kein_eckpunkt_ohne_zugbewehrung(self):
        befund = self.linie(self.nur_unten())
        namen = [q.name for q in befund.handlinie]
        self.assertIn("x = h/2 +", namen)       # unten ist bewehrt
        self.assertNotIn("x = h/2 -", namen)    # oben nicht

    def test_kein_negatives_moment_ohne_obere_bewehrung(self):
        befund = self.linie(self.nur_unten())
        self.assertAlmostEqual(min(q.M for q in befund.handlinie), 0.0, places=6)

    def test_mit_oberer_bewehrung_gibt_es_den_eckpunkt(self):
        beidseitig = platte([
            lage(1, Richtung.X, phi=18.0),
            lage(2, Richtung.Y), lage(3, Richtung.Y),
            lage(4, Richtung.X, phi=12.0),
        ])
        namen = [q.name for q in self.linie(beidseitig).handlinie]
        self.assertIn("x = h/2 -", namen)


class TestPolygonreihenfolge(unittest.TestCase):
    """
    Das Polygon darf sich nicht selbst kreuzen.

    Welcher der beiden Punkte einer Seite oben liegt, steht nicht fest: der
    Punkt x = h/2 liegt gewöhnlich im Druck, bei einer dünnen, stark bewehrten
    Platte aber im Zug. Fest verdrahtet kreuzte sich das Polygon dort -- und
    ein sich kreuzendes Polygon ist keine Resistenzlinie mehr.
    """

    def duenn_und_stark_bewehrt(self):
        """
        h = 150 mm, ⌀20@100 beidseitig, Überdeckung 15 mm.

        A_s·f_yd = 3142·435 = 1367 kN übersteigt die Blockdruckkraft
        0.85·1000·20·75 = 1275 kN -- N bei x = h/2 wird damit positiv.
        """
        return platte([
            lage(1, Richtung.X, phi=20.0, s=100.0),
            lage(2, Richtung.Y), lage(3, Richtung.Y),
            lage(4, Richtung.X, phi=20.0, s=100.0),
        ], h=Groesse(150, MM),
           ueberdeckung_unten=Groesse(15, MM), ueberdeckung_oben=Groesse(15, MM))

    def linie(self):
        qs = self.duenn_und_stark_bewehrt()
        werk = Rechenwerk()
        qs.ins_rechenwerk(werk)
        nachweis = BiegungNormalkraft(
            qs, [Schnittgroessen("Feld", M_Ed=Groesse(50, KNM))], Richtung.X)
        werk.registriere(nachweis)
        return werk.loese(nachweis.d_ausnutzung["Feld"].id).befund(nachweis).handlinie

    def test_der_fall_tritt_ueberhaupt_ein(self):
        """Ohne eine Zugkraft bei x = h/2 prüfte der Test nichts."""
        punkt = next(q for q in self.linie() if q.name == "x = h/2 +")
        self.assertGreater(punkt.N, 0.0)

    def test_das_polygon_kreuzt_sich_nicht(self):
        self.assertEqual(kreuzungen([(q.M, q.N) for q in self.linie()]), [])


class TestSortenindex(unittest.TestCase):
    """
    Symbole tragen die Sorte, sobald mehrere in Frage kommen.

    Bei zwei Betonen stünde sonst zweimal `f_cd` mit verschiedenen Zahlen im
    selben Bericht, und niemand könnte sagen, welcher gemeint ist. Solange es
    nur einen gibt, wäre der Index Ballast.
    """

    def mitschrift(self, projekt) -> str:
        """Mit Querkraft, damit auch tau_cd und E_s vorkommen."""
        for k in projekt.querschnitt("q1").kombinationen:
            k.V_Ed = 120.0
        aufbau = projekt.aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        return "\n".join(
            str(getattr(b, "latex", "") or "") for b in loesung.protokoll.bloecke)

    def test_ohne_index_wenn_es_nur_einen_gibt(self):
        from opencivil.projekt import Projekt

        text = self.mitschrift(Projekt.beispiel())
        self.assertIn("f_{cd}", text)
        self.assertNotIn(r"f_{cd,\text", text)

    def test_mit_index_bei_zwei_betonen(self):
        from opencivil.projekt import MaterialEintrag, Projekt

        projekt = Projekt.beispiel()
        projekt.materialien.append(MaterialEintrag("b2", "beton", "C40/50", "C40/50"))
        text = self.mitschrift(projekt)
        self.assertIn(r"f_{cd,\text{C30/37}}", text)
        self.assertIn(r"\tau_{cd,\text{C30/37}}", text)
        self.assertIn(r"\varepsilon_{c2d,\text{C30/37}}", text)

    def test_mit_index_bei_zwei_staehlen(self):
        import copy

        from opencivil.projekt import MaterialEintrag, Projekt

        projekt = Projekt.beispiel()
        projekt.materialien.append(MaterialEintrag("s2", "betonstahl", "B500A", "B500A"))
        # Eine zweite Platte aus dem zweiten Stahl -- eine Platte hat einen
        # Stahl für alle Lagen (Benutzer, 2026-10-24).
        zweite = copy.deepcopy(projekt.querschnitt("q1"))
        zweite.kennung, zweite.name, zweite.stahl = "q9", "Zweite", "s2"
        projekt.querschnitte.append(zweite)
        text = self.mitschrift(projekt)
        self.assertIn(r"f_{yd,\text{B500B}}", text)
        self.assertIn(r"f_{yd,\text{B500A}}", text)

    def test_eine_seite_aus_grund_und_zulage(self):
        """
        Je Seite eine Lage im Schwerpunkt, nach der Regel des Lösers
        (``je_seite``): Index und Name aus den Teilen, die Teile für die
        Herleitung, der Index des Stahls nach seiner Sorte. Eine Seite ohne
        Stahl zählt mit null Fläche und den Kennwerten der anderen.
        """
        from opencivil.nachweis.handrechnung import seiten
        from opencivil.nachweis.querschnittsloeser import Stahllage
        from opencivil.querschnitt.gesetzwahl import Werkstoffsatz
        from opencivil.querschnitt.zugseite import Zugseite

        stahl = Stahlgesetz(E_s=205e9, f_yd=435e6, f_yd_druck=435e6, eps_ud=0.045)
        teile = [Stahllage(a_s=1e-3, z=0.26, stahl=stahl, sorte="s2", seite=Zugseite.UNTEN,
                           text="Grund", index="1,x,g"),
                 Stahllage(a_s=1e-3, z=0.25, stahl=stahl, sorte="s2", seite=Zugseite.UNTEN,
                           text="Zulage", index="1,x,z")]
        unten, oben = seiten(teile, saetze={"s2": Werkstoffsatz.BEMESSUNG},
                             stahl_index={"s2": "B500A"})
        self.assertAlmostEqual(unten.z, 0.255)
        self.assertEqual((unten.index, unten.text), ("1,x", "Grund + Zulage"))
        self.assertEqual(len(unten.teile), 2)
        self.assertEqual(unten.symbol_f_yd, r"f_{yd,\text{B500A}}")
        self.assertEqual((oben.a_s, oben.text, oben.f_yd), (0.0, "keine", 435e6))


if __name__ == "__main__":
    unittest.main()
