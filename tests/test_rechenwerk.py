"""
Tests fuer Werte, Berechnungen und den Loeser.

Gerechnet wird hier mit einem kleinen erfundenen Beispiel, damit die Tests die
Mechanik pruefen und nicht die Norminhalte -- die haben eigene Tests.
"""

import math
import unittest
from typing import Mapping

from opencivil.core.berechnung import (
    Ausfuehrung, Befundbezug, Berechnung, BerechnungsFehler, Eingabebezug, Eingaben, Formel,
    Prozedur, Vorgabe,
)
from opencivil.core.nachweis import (
    NICHT_FUEHRBAR, UNBESCHRAENKT, VERFEHLT, Nachweis, NachweisUrteil, Vergleich, gesamturteil,
    grad_def,
)
from opencivil.core.einheiten import (
    EINHEITSLOS, KN, KNM, M, MM, MM2, MPA, N_PRO_MM2, DimensionsFehler, Groesse,
)
from opencivil.core.latex import (
    Formelzeile, LatexFehler, bruchtiefe, einsetzen_numerisch, einsetzen_symbolisch,
    sichtbare_breite, vergleich,
)
from opencivil.core.protokoll import GleichungBlock, Protokoll, StillesProtokoll, TabellenBlock
from opencivil.core.rechenwerk import Rechenwerk, RechenwerkFehler, ZyklusFehler
from opencivil.core.wert import Quelle, Wert, WertDef

# ---------------------------------------------------------------------------
# Gemeinsame Definitionen
# ---------------------------------------------------------------------------

D_F_CK = WertDef("beton.f_ck", "f_{ck}", MPA, "Charakteristische Zylinderdruckfestigkeit", "SIA 262:2025, 3.1.2.2.7")
D_GAMMA_C = WertDef("beton.gamma_c", r"\gamma_c", EINHEITSLOS, "Teilsicherheitsbeiwert Beton", "SIA 262:2025, 2.4.2.6")
D_ETA_FC = WertDef("beton.eta_fc", r"\eta_{fc}", EINHEITSLOS, "Beiwert Festigkeitsminderung", stellen=3)
D_F_CD = WertDef("beton.f_cd", "f_{cd}", MPA, "Bemessungswert der Betondruckfestigkeit", "SIA 262:2025, 2.4.2.3",
                 stellen=1)
D_B = WertDef("qs.b", "b", MM, "Querschnittsbreite", stellen=0)
D_H = WertDef("qs.h", "h", MM, "Querschnittshoehe", stellen=0)
D_A = WertDef("qs.A", "A", MM2, "Querschnittsflaeche", stellen=0)
D_N_RD = WertDef("qs.N_Rd", "N_{Rd}", KN, "Normalkraftwiderstand", stellen=1)


def formel_eta_fc() -> Formel:
    return Formel(
        id="b.eta_fc",
        ausgabe=D_ETA_FC,
        eingaben={"f_ck": D_F_CK.id},
        vorlage=r"\min\left[\left(\frac{40\,\mathrm{N/mm^2}}{@f_ck}\right)^{1/3};\ 1.0\right]",
        funktion=lambda f_ck: Groesse(
            min((40.0 / f_ck.in_einheit(N_PRO_MM2)) ** (1 / 3), 1.0), EINHEITSLOS
        ),
    )


def formel_f_cd() -> Formel:
    return Formel(
        id="b.f_cd",
        ausgabe=D_F_CD,
        eingaben={"eta_fc": D_ETA_FC.id, "f_ck": D_F_CK.id, "gamma_c": D_GAMMA_C.id},
        vorlage=r"\frac{@eta_fc \cdot @f_ck}{@gamma_c}",
        funktion=lambda eta_fc, f_ck, gamma_c: eta_fc * f_ck / gamma_c,
    )


def formel_flaeche() -> Formel:
    return Formel(
        id="b.A",
        ausgabe=D_A,
        eingaben={"b": D_B.id, "h": D_H.id},
        vorlage=r"@b \cdot @h",
        funktion=lambda b, h: b * h,
    )


def formel_n_rd() -> Formel:
    return Formel(
        id="b.N_Rd",
        ausgabe=D_N_RD,
        eingaben={"A": D_A.id, "f_cd": D_F_CD.id},
        vorlage=r"@A \cdot @f_cd",
        funktion=lambda A, f_cd: A * f_cd,
    )


def standardwerk() -> Rechenwerk:
    werk = Rechenwerk()
    werk.definiere(D_F_CK, D_GAMMA_C, D_B, D_H)
    werk.registriere(formel_eta_fc(), formel_f_cd(), formel_flaeche(), formel_n_rd())
    return werk


# ---------------------------------------------------------------------------


class TestWert(unittest.TestCase):
    def test_namensraum(self):
        self.assertEqual(D_F_CD.kurzname, "f_cd")
        self.assertEqual(D_F_CD.namensraum, "beton")

    def test_praefix(self):
        mit = D_F_CK.mit_praefix("projekt1")
        self.assertEqual(mit.id, "projekt1.beton.f_ck")
        self.assertEqual(mit.symbol, D_F_CK.symbol)
        # Das Original bleibt unangetastet.
        self.assertEqual(D_F_CK.id, "beton.f_ck")

    def test_dimension_wird_geprueft(self):
        with self.assertRaises(DimensionsFehler):
            D_F_CK.belegen(Groesse(300, MM))

    def test_dimensionslose_null_erlaubt(self):
        wert = D_F_CK.belegen(Groesse(0, EINHEITSLOS))
        self.assertAlmostEqual(wert.groesse.si, 0.0)

    def test_formatierung(self):
        wert = D_F_CD.belegen(Groesse(16.6667, MPA))
        self.assertEqual(wert.formatiert(), "16.7")
        self.assertEqual(wert.zahl_latex(), r"16.7\,\mathrm{MPa}")

    def test_ein_erfuellungsgrad_setzt_sich_selbst(self):
        """
        Überall derselbe Text: in der Werttabelle stand ein knapp verfehlter
        Grad als «1», gerundet an grad_als_text vorbei.
        """
        grad = grad_def("n.erfuellungsgrad", r"\alpha_{eff}", "Erfüllungsgrad")
        fall = lambda g: grad.belegen(Groesse(g, EINHEITSLOS))
        self.assertEqual(fall(0.9966).formatiert(), "0.996")
        self.assertEqual(fall(2.359).formatiert(), "2.36")
        self.assertEqual(fall(3.7).formatiert(), "3.70")
        self.assertEqual(fall(float("inf")).formatiert(), "∞")
        self.assertEqual(fall(float("inf")).zahl_latex(), r"\infty")


class TestLatexEinsetzen(unittest.TestCase):
    def setUp(self):
        self.eingaben = {
            "f_ck": D_F_CK.belegen(Groesse(30, MPA)),
            "gamma_c": D_GAMMA_C.belegen(Groesse(1.5, EINHEITSLOS)),
        }

    def test_symbolisch(self):
        ergebnis = einsetzen_symbolisch(r"\frac{@f_ck}{@gamma_c}", self.eingaben)
        self.assertEqual(ergebnis, r"\frac{f_{ck}}{\gamma_c}")

    def test_numerisch(self):
        ergebnis = einsetzen_numerisch(r"\frac{@f_ck}{@gamma_c}", self.eingaben)
        self.assertEqual(ergebnis, r"\frac{30\,\mathrm{MPa}}{1.5}")

    def test_geklammerter_platzhalter(self):
        ergebnis = einsetzen_symbolisch(r"@{f_ck}2", self.eingaben)
        self.assertEqual(ergebnis, "f_{ck}2")

    def test_unbekannter_platzhalter_wirft(self):
        with self.assertRaises(LatexFehler) as ctx:
            einsetzen_symbolisch(r"@f_yk", self.eingaben)
        self.assertIn("f_yk", str(ctx.exception))

    def test_negative_werte_werden_nach_einem_rechenzeichen_geklammert(self):
        eingaben = {"M": WertDef("m", "M", KNM).belegen(Groesse(-120, KNM))}
        # Auch nach einer Winkelfunktion: sin(-5°), nicht sin -5°.
        for vorlage in (r"2 \cdot @M", r"5 - @M", r"5 + @M", r"\sin @M", r"\cot @M"):
            with self.subTest(vorlage=vorlage):
                self.assertIn(r"\left(", einsetzen_numerisch(vorlage, eingaben))
        # Am Anfang eines Ausdrucks waere die Klammer nur Unruhe.
        for vorlage in (r"@M", r"@M \cdot 2", r"\frac{@M}{2}", r"\left(@M - 5\right)"):
            with self.subTest(vorlage=vorlage):
                ergebnis = einsetzen_numerisch(vorlage, eingaben)
                self.assertEqual(ergebnis.count(r"\left("), vorlage.count(r"\left("))

    def test_vor_einem_exponenten_steht_die_zahl_mit_einheit_in_klammern(self):
        eingaben = {"h": D_H.belegen(Groesse(300, MM))}
        self.assertEqual(einsetzen_numerisch(r"@h^{2}", eingaben),
                         r"\left(300\,\mathrm{mm}\right)^{2}")
        self.assertEqual(einsetzen_symbolisch(r"@h^{2}", eingaben), "h^{2}")


class TestFormelzeile(unittest.TestCase):
    def test_vier_teile(self):
        eingaben = {
            "eta_fc": D_ETA_FC.belegen(Groesse(0.933, EINHEITSLOS)),
            "f_ck": D_F_CK.belegen(Groesse(30, MPA)),
            "gamma_c": D_GAMMA_C.belegen(Groesse(1.5, EINHEITSLOS)),
        }
        ergebnis = D_F_CD.belegen(Groesse(18.66, MPA))
        zeile = Formelzeile.bauen(ergebnis, r"\frac{@eta_fc \cdot @f_ck}{@gamma_c}", eingaben)
        text = zeile.einzeilig()
        self.assertEqual(
            text,
            r"f_{cd} = \frac{\eta_{fc} \cdot f_{ck}}{\gamma_c}"
            r" = \frac{0.933 \cdot 30\,\mathrm{MPa}}{1.5} = 18.7\,\mathrm{MPa}",
        )

    def test_ohne_vorlage_nur_wert(self):
        zeile = Formelzeile.bauen(D_F_CK.belegen(Groesse(30, MPA)))
        self.assertEqual(zeile.einzeilig(), r"f_{ck} = 30\,\mathrm{MPa}")

    def test_mehrzeilig(self):
        eingaben = {"b": D_B.belegen(Groesse(1000, MM)), "h": D_H.belegen(Groesse(300, MM))}
        zeile = Formelzeile.bauen(D_A.belegen(Groesse(300000, MM2)), r"@b \cdot @h", eingaben)
        mehr = zeile.mehrzeilig()
        self.assertIn(r"\begin{aligned}", mehr)
        self.assertEqual(mehr.count(r"&="), 3)

    def test_gleichheitszeichen_in_formel_bricht_nichts(self):
        """Das alte Vorgehen zerschnitt den fertigen String an ' = '."""
        eingaben = {"f_ck": D_F_CK.belegen(Groesse(30, MPA))}
        zeile = Formelzeile.bauen(
            D_ETA_FC.belegen(Groesse(1.0, EINHEITSLOS)),
            r"\left[@f_ck = 30\,\mathrm{MPa}\right]",
            eingaben,
        )
        self.assertEqual(len(zeile._teile()), 4)


class TestEmpirischUndNachsatz(unittest.TestCase):
    """
    Eine empirische Normformel verlangt blanke Zahlen in bestimmten Einheiten.
    Automatisch mit Einheit eingesetzt stuende die Wurzel einer Spannung da.
    """

    def eingaben(self):
        f_ck = D_F_CK.belegen(Groesse(30, MPA))
        gamma = D_GAMMA_C.belegen(Groesse(1.5, EINHEITSLOS))
        return {"f_ck": f_ck, "gamma_c": gamma}

    def test_empirisch_steht_die_blanke_zahl_da(self):
        zeile = Formelzeile.bauen(
            D_F_CD.belegen(Groesse(1.1, MPA)), r"\frac{0.3 \cdot \sqrt{@f_ck}}{@gamma_c}",
            self.eingaben(), empirisch={"f_ck": MPA, "gamma_c": EINHEITSLOS})
        self.assertIn(r"\sqrt{30}", zeile.numerisch)
        # Welche Einheit gemeint ist, steht dahinter -- nur fuer die mit Einheit.
        self.assertIn(r"f_{ck}\ \text{in}\ \mathrm{MPa}", zeile.einzeilig())
        self.assertNotIn(r"\gamma_c\ \text{in}", zeile.einzeilig())

    def test_in_der_verlangten_einheit_mit_passenden_stellen(self):
        """248.1 mm, in Metern verlangt: 0.2481 und nicht 0.2."""
        d = WertDef("qs.d", "d", MM, "Statische Hoehe", stellen=1).belegen(Groesse(248.1, MM))
        self.assertEqual(einsetzen_numerisch(r"@d", {"d": d}, empirisch={"d": M}), "0.2481")

    def test_ohne_empirisch_wie_bisher(self):
        text = einsetzen_numerisch(r"\sqrt{@f_ck}", self.eingaben())
        self.assertIn(r"\mathrm{MPa}", text)

    def test_der_nachsatz_steht_hinter_dem_resultat(self):
        zeile = Formelzeile.bauen(
            D_F_CD.belegen(Groesse(20, MPA)), r"\frac{@f_ck}{@gamma_c}", self.eingaben(),
            nachsatz=vergleich(r"\ge", r"f_{grenz} = 15\,\mathrm{MPa}", True))
        self.assertTrue(zeile.einzeilig().endswith(r"\quad \ge \quad f_{grenz} = 15\,\mathrm{MPa}"))
        self.assertTrue(zeile.mehrzeilig().rstrip().endswith(r"\end{aligned}"))
        self.assertIn(r"f_{grenz} = 15", zeile.mehrzeilig())

    def test_die_formel_eines_baustoffs_setzt_empirisch_ein(self):
        """E_cm = k_e * f_cm^(1/3) mit f_cm in N/mm2 -- wie im Rechenwerk selbst."""
        from opencivil.material.beton import beton

        werk = Rechenwerk()
        c30 = beton("C30/37").ins_rechenwerk(werk)
        loesung = werk.loese(c30.id_von("E_cm"))
        zeile = next(b.latex for b in loesung.protokoll.alle_bloecke()
                     if isinstance(b, GleichungBlock) and b.wert_id == c30.id_von("E_cm"))
        self.assertIn(r"\sqrt[3]{38}", zeile)
        self.assertIn(r"f_{cm}\ \text{in}", zeile)


class TestSichtbareBreite(unittest.TestCase):
    """Gezählt wird, was man gesetzt sieht -- nicht der Quelltext."""

    def test_formatierung_zaehlt_nicht(self):
        self.assertEqual(sichtbare_breite(r"\left(x\right)"), sichtbare_breite("(x)"))
        self.assertEqual(sichtbare_breite(r"30\,\mathrm{mm}"),
                         sichtbare_breite("30mm") + 0.2)

    def test_ein_bruch_ist_so_breit_wie_sein_breiterer_teil(self):
        self.assertAlmostEqual(sichtbare_breite(r"\frac{a}{bbbb}"),
                               sichtbare_breite("bbbb") + 0.4)

    def test_bruchtiefe(self):
        """Ein Bruch in Zähler oder Nenner eines anderen wird klein gesetzt."""
        self.assertEqual(bruchtiefe(r"a \cdot b"), 0)
        self.assertEqual(bruchtiefe(r"\frac{a}{b} + \frac{c}{d}"), 1)
        self.assertEqual(bruchtiefe(r"\frac{a}{1 + \frac{b}{c}}"), 2)
        self.assertEqual(bruchtiefe(r"\frac{\sqrt{\frac{a}{b}}}{c}"), 2)

    def test_eine_umgebung_so_breit_wie_ihre_breiteste_zeile(self):
        self.assertEqual(sichtbare_breite(r"\begin{aligned} a \\ bbb \end{aligned}"), 3)

    def test_kurze_formel_bleibt_auf_einer_zeile(self):
        """Mit dem Quelltext gemessen standen solche Formeln auf drei Zeilen."""
        eingaben = {"b": D_B.belegen(Groesse(1000, MM)), "h": D_H.belegen(Groesse(300, MM))}
        zeile = Formelzeile.bauen(D_A.belegen(Groesse(300000, MM2)),
                                  r"\left(@b\right) \cdot \left(@h\right)", eingaben)
        self.assertGreater(len(zeile.einzeilig()), 90)
        self.assertEqual(zeile.darstellen(), zeile.einzeilig())


class TestFormel(unittest.TestCase):
    def test_rechnet_und_protokolliert(self):
        formel = formel_f_cd()
        eingaben = Eingaben({
            "eta_fc": D_ETA_FC.belegen(Groesse(0.933, EINHEITSLOS)),
            "f_ck": D_F_CK.belegen(Groesse(30, MPA)),
            "gamma_c": D_GAMMA_C.belegen(Groesse(1.5, EINHEITSLOS)),
        })
        p = Protokoll()
        ergebnis = formel.ausfuehren(eingaben, p).ausgaben
        self.assertAlmostEqual(ergebnis[D_F_CD.id].in_einheit(MPA), 0.933 * 30 / 1.5)
        gleichungen = p.gleichungen()
        self.assertEqual(len(gleichungen), 1)
        self.assertEqual(gleichungen[0].referenz, "SIA 262:2025, 2.4.2.3")

    def test_falsche_dimension_der_ausgabe_wirft(self):
        kaputt = Formel(
            id="kaputt",
            ausgabe=D_F_CD,
            eingaben={"b": D_B.id},
            vorlage=r"@b",
            funktion=lambda b: b,  # liefert eine Laenge, deklariert ist eine Spannung
        )
        eingaben = Eingaben({"b": D_B.belegen(Groesse(1000, MM))})
        with self.assertRaises(BerechnungsFehler) as ctx:
            kaputt.ausfuehren(eingaben, Protokoll())
        self.assertIn("kaputt", str(ctx.exception))

    def test_fehler_wird_nicht_verschluckt(self):
        """Der alte Code lieferte bei einer defekten Formel einen alten Wert."""
        kaputt = Formel(
            id="teilt_durch_null",
            ausgabe=D_F_CD,
            eingaben={"f_ck": D_F_CK.id},
            vorlage=r"@f_ck",
            funktion=lambda f_ck: f_ck / 0,
        )
        eingaben = Eingaben({"f_ck": D_F_CK.belegen(Groesse(30, MPA))})
        with self.assertRaises(BerechnungsFehler) as ctx:
            kaputt.ausfuehren(eingaben, Protokoll())
        self.assertIsInstance(ctx.exception.__cause__, ZeroDivisionError)

    def test_nicht_deklarierte_ausgabe_wirft(self):
        class Schlampig(Berechnung):
            def rechne(self, e, p):
                return {D_F_CD.id: Groesse(1, MPA), "unbekannt": Groesse(1, MPA)}

        b = Schlampig("schlampig", ausgaben=[D_F_CD])
        with self.assertRaises(BerechnungsFehler) as ctx:
            b.ausfuehren(Eingaben({}), Protokoll())
        self.assertIn("unbekannt", str(ctx.exception))


class TestRechenwerkRueckwaerts(unittest.TestCase):
    def test_ziel_wird_aufgeloest(self):
        werk = standardwerk()
        werk.setze(D_F_CK.id, Groesse(30, MPA))
        werk.setze(D_GAMMA_C.id, Groesse(1.5, EINHEITSLOS))
        loesung = werk.loese(D_F_CD.id)
        self.assertTrue(loesung.vollstaendig)
        self.assertAlmostEqual(
            loesung.groesse(D_F_CD.id).in_einheit(MPA),
            min((40 / 30) ** (1 / 3), 1.0) * 30 / 1.5,
        )

    def test_nur_noetige_berechnungen_laufen(self):
        """Die Flaeche wird fuer f_cd nicht gebraucht und darf nicht laufen."""
        werk = standardwerk()
        werk.setze(D_F_CK.id, Groesse(30, MPA))
        werk.setze(D_GAMMA_C.id, Groesse(1.5, EINHEITSLOS))
        werk.setze(D_B.id, Groesse(1000, MM))
        werk.setze(D_H.id, Groesse(300, MM))
        loesung = werk.loese(D_F_CD.id)
        self.assertEqual(loesung.reihenfolge, ["b.eta_fc", "b.f_cd"])
        self.assertNotIn(D_A.id, loesung.werte)

    def test_abhaengigkeiten_vor_abhaengigen(self):
        werk = standardwerk()
        for wid, g in ((D_F_CK.id, Groesse(30, MPA)), (D_GAMMA_C.id, Groesse(1.5, EINHEITSLOS)),
                       (D_B.id, Groesse(1000, MM)), (D_H.id, Groesse(300, MM))):
            werk.setze(wid, g)
        loesung = werk.loese(D_N_RD.id)
        self.assertEqual(loesung.reihenfolge, ["b.A", "b.eta_fc", "b.f_cd", "b.N_Rd"])

    def test_rueckverfolgung(self):
        werk = standardwerk()
        for wid, g in ((D_F_CK.id, Groesse(30, MPA)), (D_GAMMA_C.id, Groesse(1.5, EINHEITSLOS)),
                       (D_B.id, Groesse(1000, MM)), (D_H.id, Groesse(300, MM))):
            werk.setze(wid, g)
        loesung = werk.loese(D_N_RD.id)
        self.assertEqual(loesung.kette(D_N_RD.id), ["b.A", "b.eta_fc", "b.f_cd", "b.N_Rd"])
        self.assertEqual(loesung.kette(D_F_CD.id), ["b.eta_fc", "b.f_cd"])
        self.assertIn(D_F_CK.id, loesung.benoetigte_werte(D_F_CD.id))
        self.assertNotIn(D_B.id, loesung.benoetigte_werte(D_F_CD.id))


class TestRechenwerkFehlendeEingaben(unittest.TestCase):
    def test_fehlende_eingabe_wird_benannt(self):
        werk = standardwerk()
        werk.setze(D_F_CK.id, Groesse(30, MPA))
        # gamma_c fehlt
        loesung = werk.loese(D_F_CD.id)
        self.assertFalse(loesung.vollstaendig)
        self.assertFalse(loesung.hat(D_F_CD.id))
        fehlende_ids = [f.id for f in loesung.fehlende]
        self.assertIn(D_GAMMA_C.id, fehlende_ids)

    def test_fehlende_eingabe_kennt_ihren_pfad(self):
        werk = standardwerk()
        werk.setze(D_B.id, Groesse(1000, MM))
        werk.setze(D_H.id, Groesse(300, MM))
        # f_ck und gamma_c fehlen -> N_Rd scheitert ueber f_cd
        loesung = werk.loese(D_N_RD.id)
        fehlend = {f.id: f for f in loesung.fehlende}
        self.assertIn(D_F_CK.id, fehlend)
        self.assertIn(D_F_CD.id, fehlend[D_F_CK.id].pfad)
        self.assertIn(D_N_RD.id, fehlend[D_F_CK.id].pfad)

    def test_fehlende_eingabe_kennt_ihre_beschreibung(self):
        werk = standardwerk()
        loesung = werk.loese(D_F_CD.id)
        fehlend = {f.id: f for f in loesung.fehlende}
        self.assertEqual(
            fehlend[D_F_CK.id].beschreibung, "Charakteristische Zylinderdruckfestigkeit"
        )

    def test_teilerfolg_bleibt_erhalten(self):
        """Was trotz Luecke berechenbar ist, soll berechnet werden."""
        werk = standardwerk()
        werk.setze(D_B.id, Groesse(1000, MM))
        werk.setze(D_H.id, Groesse(300, MM))
        loesung = werk.loese(D_N_RD.id, D_A.id)
        self.assertTrue(loesung.hat(D_A.id))
        self.assertFalse(loesung.hat(D_N_RD.id))


class TestRechenwerkVarianten(unittest.TestCase):
    """Welche Formel gilt, haengt von den vorhandenen Eingaben ab."""

    def _werk_mit_zwei_wegen(self) -> Rechenwerk:
        d_direkt = WertDef("qs.A_direkt", "A_{dir}", MM2, "Direkt angegebene Flaeche", stellen=0)
        werk = Rechenwerk()
        werk.definiere(D_B, D_H, d_direkt)
        werk.registriere(
            # Bevorzugt: direkt angegeben.
            Formel(
                id="A.direkt",
                ausgabe=D_A,
                eingaben={"A_direkt": d_direkt.id},
                vorlage=r"@A_direkt",
                funktion=lambda A_direkt: A_direkt,
                prioritaet=10,
                begruendung="Fläche wurde direkt angegeben.",
            ),
            # Rueckfall: aus den Abmessungen.
            Formel(
                id="A.aus_abmessungen",
                ausgabe=D_A,
                eingaben={"b": D_B.id, "h": D_H.id},
                vorlage=r"@b \cdot @h",
                funktion=lambda b, h: b * h,
                begruendung="Fläche aus Breite und Höhe bestimmt.",
            ),
        )
        return werk

    def test_bevorzugte_variante_wenn_eingabe_da(self):
        werk = self._werk_mit_zwei_wegen()
        werk.setze("qs.A_direkt", Groesse(250000, MM2))
        werk.setze(D_B.id, Groesse(1000, MM))
        werk.setze(D_H.id, Groesse(300, MM))
        loesung = werk.loese(D_A.id)
        self.assertEqual(loesung.reihenfolge, ["A.direkt"])
        self.assertAlmostEqual(loesung.groesse(D_A.id).in_einheit(MM2), 250000)

    def test_rueckfall_wenn_eingabe_fehlt(self):
        werk = self._werk_mit_zwei_wegen()
        werk.setze(D_B.id, Groesse(1000, MM))
        werk.setze(D_H.id, Groesse(300, MM))
        loesung = werk.loese(D_A.id)
        self.assertEqual(loesung.reihenfolge, ["A.aus_abmessungen"])
        self.assertAlmostEqual(loesung.groesse(D_A.id).in_einheit(MM2), 300000)
        self.assertTrue(loesung.vollstaendig)

    def test_wertabhaengige_anwendbarkeit(self):
        """anwendbar() darf vom Zahlenwert abhaengen, nicht nur von der Verfuegbarkeit."""
        werk = Rechenwerk()
        werk.definiere(D_F_CK, D_GAMMA_C)
        werk.registriere(
            Formel(
                id="f_cd.normalbeton",
                ausgabe=D_F_CD,
                eingaben={"f_ck": D_F_CK.id, "gamma_c": D_GAMMA_C.id},
                vorlage=r"\frac{@f_ck}{@gamma_c}",
                funktion=lambda f_ck, gamma_c: f_ck / gamma_c,
                prioritaet=10,
                bedingung=lambda e: (
                    (True, "f_ck ≤ 50 N/mm², Normalbeton")
                    if e.g("f_ck") <= Groesse(50, MPA)
                    else (False, "gilt nur bis C50/60")
                ),
            ),
            Formel(
                id="f_cd.hochfest",
                ausgabe=D_F_CD,
                eingaben={"f_ck": D_F_CK.id, "gamma_c": D_GAMMA_C.id},
                vorlage=r"\frac{0.8 \cdot @f_ck}{@gamma_c}",
                funktion=lambda f_ck, gamma_c: 0.8 * f_ck / gamma_c,
                begruendung="hochfester Beton",
            ),
        )
        werk.setze(D_GAMMA_C.id, Groesse(1.5, EINHEITSLOS))

        werk.setze(D_F_CK.id, Groesse(30, MPA))
        self.assertEqual(werk.loese(D_F_CD.id).reihenfolge, ["f_cd.normalbeton"])

        werk.setze(D_F_CK.id, Groesse(60, MPA))
        loesung = werk.loese(D_F_CD.id)
        self.assertEqual(loesung.reihenfolge, ["f_cd.hochfest"])
        self.assertAlmostEqual(loesung.groesse(D_F_CD.id).in_einheit(MPA), 0.8 * 60 / 1.5)

    def test_begruendung_steht_im_protokoll(self):
        werk = self._werk_mit_zwei_wegen()
        werk.setze(D_B.id, Groesse(1000, MM))
        werk.setze(D_H.id, Groesse(300, MM))
        loesung = werk.loese(D_A.id)
        texte = [
            b.text for b in loesung.protokoll.alle_bloecke() if hasattr(b, "text")
        ]
        self.assertTrue(any("Breite und Höhe" in t for t in texte))


class TestRechenwerkUeberschreiben(unittest.TestCase):
    def test_ueberschriebener_wert_umgeht_die_berechnung(self):
        werk = standardwerk()
        werk.setze(D_F_CK.id, Groesse(30, MPA))
        werk.setze(D_GAMMA_C.id, Groesse(1.5, EINHEITSLOS))
        werk.setze(D_F_CD.id, Groesse(20, MPA))
        loesung = werk.loese(D_F_CD.id)
        self.assertAlmostEqual(loesung.groesse(D_F_CD.id).in_einheit(MPA), 20.0)
        self.assertEqual(loesung.reihenfolge, [])
        self.assertEqual(loesung.wert(D_F_CD.id).quelle, Quelle.UEBERSCHRIEBEN)

    def test_ueberschreiben_kappt_den_zweig(self):
        """Wird f_cd gesetzt, braucht es weder f_ck noch gamma_c."""
        werk = standardwerk()
        werk.setze(D_B.id, Groesse(1000, MM))
        werk.setze(D_H.id, Groesse(300, MM))
        werk.setze(D_F_CD.id, Groesse(20, MPA))
        loesung = werk.loese(D_N_RD.id)
        self.assertTrue(loesung.vollstaendig)
        self.assertAlmostEqual(loesung.groesse(D_N_RD.id).in_einheit(KN), 300000 * 20 / 1000)

    def test_quelle_eingabe_bei_reinem_eingabewert(self):
        werk = standardwerk()
        werk.setze(D_F_CK.id, Groesse(30, MPA))
        self.assertEqual(werk.vorgegebene_werte[D_F_CK.id].quelle, Quelle.EINGABE)

    def test_ruecknahme_der_ueberschreibung(self):
        werk = standardwerk()
        werk.setze(D_F_CK.id, Groesse(30, MPA))
        werk.setze(D_GAMMA_C.id, Groesse(1.5, EINHEITSLOS))
        werk.setze(D_F_CD.id, Groesse(20, MPA))
        werk.loesche(D_F_CD.id)
        loesung = werk.loese(D_F_CD.id)
        self.assertEqual(loesung.reihenfolge, ["b.eta_fc", "b.f_cd"])

    def test_unbekannter_wert_kann_nicht_gesetzt_werden(self):
        werk = standardwerk()
        with self.assertRaises(RechenwerkFehler):
            werk.setze("gibt.es.nicht", Groesse(1, MPA))


class TestRechenwerkZyklus(unittest.TestCase):
    def test_kreis_wird_erkannt(self):
        a = WertDef("z.a", "a", EINHEITSLOS)
        b = WertDef("z.b", "b", EINHEITSLOS)
        werk = Rechenwerk()
        werk.registriere(
            Formel(id="z.a_aus_b", ausgabe=a, eingaben={"b": b.id},
                   vorlage="@b", funktion=lambda b: b),
            Formel(id="z.b_aus_a", ausgabe=b, eingaben={"a": a.id},
                   vorlage="@a", funktion=lambda a: a),
        )
        with self.assertRaises(ZyklusFehler) as ctx:
            werk.loese("z.a")
        self.assertIn("z.a", str(ctx.exception))


class TestRechenwerkVorwaerts(unittest.TestCase):
    def test_alles_was_moeglich_ist(self):
        werk = standardwerk()
        werk.setze(D_B.id, Groesse(1000, MM))
        werk.setze(D_H.id, Groesse(300, MM))
        loesung = werk.loese_alles()
        self.assertTrue(loesung.hat(D_A.id))
        self.assertFalse(loesung.hat(D_F_CD.id))
        self.assertIn(D_F_CD.id, loesung.nicht_berechenbar)

    def test_mit_allen_eingaben_geht_alles(self):
        werk = standardwerk()
        for wid, g in ((D_F_CK.id, Groesse(30, MPA)), (D_GAMMA_C.id, Groesse(1.5, EINHEITSLOS)),
                       (D_B.id, Groesse(1000, MM)), (D_H.id, Groesse(300, MM))):
            werk.setze(wid, g)
        loesung = werk.loese_alles()
        self.assertTrue(loesung.vollstaendig)
        self.assertEqual(len(loesung.reihenfolge), 4)


class TestVorgabe(unittest.TestCase):
    def test_konstante_als_knoten(self):
        werk = Rechenwerk()
        werk.registriere(
            Vorgabe(
                id="v.gamma_c",
                ausgabe=D_GAMMA_C,
                groesse=Groesse(1.5, EINHEITSLOS),
                begruendung="Ständige Bemessungssituation.",
            )
        )
        loesung = werk.loese(D_GAMMA_C.id)
        self.assertAlmostEqual(loesung.groesse(D_GAMMA_C.id).si, 1.5)
        self.assertEqual(loesung.wert(D_GAMMA_C.id).quelle, Quelle.VORGABE)

    def test_vorgabe_ist_ueberschreibbar(self):
        werk = Rechenwerk()
        werk.registriere(
            Vorgabe(id="v.gamma_c", ausgabe=D_GAMMA_C, groesse=Groesse(1.5, EINHEITSLOS))
        )
        werk.setze(D_GAMMA_C.id, Groesse(1.2, EINHEITSLOS))
        loesung = werk.loese(D_GAMMA_C.id)
        self.assertAlmostEqual(loesung.groesse(D_GAMMA_C.id).si, 1.2)


class TestProzedur(unittest.TestCase):
    """Eine Prozedur liefert mehrere Werte und schreibt ihren Ablauf mit."""

    def _iterations_prozedur(self):
        d_x = WertDef("p.x", "x", MM, "Nulllinienlage", stellen=2)
        d_i = WertDef("p.i", "n_{iter}", EINHEITSLOS, "Anzahl Iterationsschritte", stellen=0)

        class Wurzelsuche(Prozedur):
            def rechne(self, e: Eingaben, p) -> Mapping[str, Groesse]:
                p.text("Die Nulllinienlage wird iterativ eingegabelt.")
                ziel = e.g("h")
                unten, oben = Groesse(0, MM), ziel
                zeilen = []
                schritt = 0
                for schritt in range(1, 21):
                    mitte = (unten + oben) / 2
                    if mitte * mitte < ziel * ziel / 4:
                        unten = mitte
                    else:
                        oben = mitte
                    zeilen.append([str(schritt), mitte.als_latex(2)])
                    if (oben - unten) < Groesse(0.01, MM):
                        break
                p.tabelle(["i", "x_i"], zeilen, titel="Iterationsverlauf")
                x = (unten + oben) / 2
                p.formel(d_x.belegen(x), r"\frac{@h}{2}", {"h": e["h"]})
                return {d_x.id: x, d_i.id: Groesse(schritt, EINHEITSLOS)}

        return d_x, d_i, Wurzelsuche(
            "p.wurzelsuche",
            ausgaben=[d_x, d_i],
            bezuege=[Eingabebezug("h", D_H.id)],
            titel="Nulllinienlage",
        )

    def test_mehrere_ausgaben(self):
        d_x, d_i, prozedur = self._iterations_prozedur()
        werk = Rechenwerk()
        werk.definiere(D_H)
        werk.registriere(prozedur)
        werk.setze(D_H.id, Groesse(300, MM))
        loesung = werk.loese(d_x.id)
        self.assertAlmostEqual(loesung.groesse(d_x.id).in_einheit(MM), 150, places=1)
        # Die zweite Ausgabe entsteht im selben Lauf mit.
        self.assertTrue(loesung.hat(d_i.id))

    def test_ablauf_wird_mitgeschrieben(self):
        d_x, d_i, prozedur = self._iterations_prozedur()
        werk = Rechenwerk()
        werk.definiere(D_H)
        werk.registriere(prozedur)
        werk.setze(D_H.id, Groesse(300, MM))
        loesung = werk.loese(d_x.id)
        bloecke = list(loesung.protokoll.alle_bloecke())
        tabellen = [b for b in bloecke if isinstance(b, TabellenBlock)]
        self.assertEqual(len(tabellen), 1)
        self.assertGreater(len(tabellen[0].zeilen), 3)
        self.assertIn(r"\begin{tabular}", tabellen[0].als_latex())

    def test_stilles_protokoll_verwirft(self):
        d_x, d_i, prozedur = self._iterations_prozedur()
        eingaben = Eingaben({"h": D_H.belegen(Groesse(300, MM))})
        still = StillesProtokoll()
        ergebnis = prozedur.ausfuehren(eingaben, still).ausgaben
        self.assertAlmostEqual(ergebnis[d_x.id].in_einheit(MM), 150, places=1)
        self.assertTrue(still.ist_leer)


class TestBerechnungAlsZiel(unittest.TestCase):
    """
    Ein Ziel darf eine Berechnung sein -- auch eine ohne Ausgabe, deren
    Ergebnis allein ihr Befund ist. Vorher brauchte sie dafuer einen Wert,
    den niemand las.
    """

    def werk(self, gezaehlt):
        class Verdoppeln(Prozedur):
            def rechne(self, e, p):
                gezaehlt.append(1)
                p.text("Verdoppelt.")
                return Ausfuehrung({}, befund=2 * e.g("h").si)

        werk = Rechenwerk()
        werk.definiere(D_H)
        werk.registriere(Verdoppeln("p.doppelt", ausgaben=[], titel="Verdoppeln",
                                    bezuege=[Eingabebezug("h", D_H.id)]))
        return werk

    def test_sie_laeuft_einmal_und_haelt_ihren_befund(self):
        gezaehlt = []
        werk = self.werk(gezaehlt)
        werk.setze(D_H.id, Groesse(300, MM))
        loesung = werk.loese("p.doppelt", "p.doppelt")
        self.assertEqual(len(gezaehlt), 1)
        self.assertAlmostEqual(loesung.befund("p.doppelt"), 0.6)
        self.assertEqual(loesung.reihenfolge, ["p.doppelt"])
        self.assertTrue(loesung.vollstaendig)

    def test_fehlt_eine_eingabe_steht_sie_unter_ihrer_id(self):
        loesung = self.werk([]).loese("p.doppelt")
        self.assertIn("p.doppelt", loesung.nicht_berechenbar)
        self.assertEqual([f.id for f in loesung.fehlende], [D_H.id])

    def test_ihr_befund_laesst_sich_lesen(self):
        """Wer ihren Befund liest, stoesst sie an -- ohne Umweg ueber einen Wert."""
        werk = self.werk([])
        d_y = WertDef("p.y", "y", MM, "Doppelte Höhe", stellen=0)

        class Lesen(Prozedur):
            def rechne(self, e, p):
                return {d_y.id: Groesse(e.befund("doppelt") * 1e3, MM)}

        werk.registriere(Lesen("p.lesen", ausgaben=[d_y],
                               befunde=[Befundbezug("doppelt", "p.doppelt")]))
        werk.setze(D_H.id, Groesse(300, MM))
        loesung = werk.loese(d_y.id)
        self.assertAlmostEqual(loesung.groesse(d_y.id).in_einheit(MM), 600)
        self.assertEqual(loesung.reihenfolge, ["p.doppelt", "p.lesen"])

    def test_alles_erreichbare_schliesst_sie_ein(self):
        gezaehlt = []
        werk = self.werk(gezaehlt)
        werk.setze(D_H.id, Groesse(300, MM))
        werk.loese_alles()
        self.assertEqual(len(gezaehlt), 1)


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
        self.assertEqual((leer.offen, leer.verfehlt, leer.erfuellt), (True, False, False))
        self.assertEqual((leer.gradtext(), leer.gradtext(latex=True), leer.urteilswort),
                         ("–", r"\text{–}", "nicht geführt"))
        self.assertEqual((frei.offen, frei.erfuellt, frei.ohne_nachweis, frei.urteilswort,
                          frei.gradtext()), (False, True, True, "kein Nachweis", "–"))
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
        self.assertEqual((u.offen, u.verfehlt, u.erfuellt), (False, True, False))
        self.assertEqual((u.gradtext(), u.urteilswort, u.hinweis),
                         ("0.00", "nicht erfüllt", "Kein Druck am Kopf."))
        self.assertEqual(gesamturteil(loesung.gefuehrte_urteile), gesamturteil([u]))
        self.assertNotIn("führen", gesamturteil([u]))

    def test_gesamturteil(self):
        """Ein verfehlter macht «nicht erfüllt», ein offener nur «nicht alle geführt»."""
        erfuellt = NachweisUrteil(True, Groesse(1.2, EINHEITSLOS))
        verfehlt = NachweisUrteil(False, Groesse(0.8, EINHEITSLOS))
        offen = NachweisUrteil(False, Groesse(0.0, EINHEITSLOS), offen=True)
        self.assertEqual((verfehlt.urteilswort, str(verfehlt)),
                         ("nicht erfüllt", ": NICHT erfüllt (Erfüllungsgrad 0.80)"))
        for urteile, satz in (
                ([erfuellt], "Alle geführten Nachweise sind erfüllt."),
                ([erfuellt, offen], "Nicht alle Nachweise liessen sich führen; die übrigen sind "
                                    "erfüllt."),
                ([verfehlt, offen, erfuellt], "Mindestens ein Nachweis ist nicht erfüllt."),
                ([offen, offen], "Kein Nachweis liess sich führen.")):
            with self.subTest(satz=satz):
                self.assertEqual(gesamturteil(urteile), satz)


class TestHinweisReihenfolge(unittest.TestCase):
    """
    Ein Hinweis gehört hinter seine eigene Gleichung, nicht davor.

    Davor stand er unmittelbar unter der vorherigen Gleichung und las sich wie
    deren Begründung. So ist der "Regelwert für übliche Gesteinskörnung" von
    k_e unter den Teilsicherheitsbeiwert für den Elastizitätsmodul geraten --
    ein Hinweis am falschen Wert ist schlimmer als gar keiner.
    """

    def bloecke(self):
        from opencivil.core.protokoll import HinweisBlock

        erst = WertDef("a.erst", "a", EINHEITSLOS, "Erster Wert")
        zweit = WertDef("a.zweit", "b", EINHEITSLOS, "Zweiter Wert")

        werk = Rechenwerk()
        werk.registriere(Vorgabe(id="a.erst", ausgabe=erst,
                                 groesse=Groesse(1, EINHEITSLOS)))
        werk.registriere(Vorgabe(id="a.zweit", ausgabe=zweit,
                                 groesse=Groesse(2, EINHEITSLOS),
                                 begruendung="Gehört zum zweiten Wert."))
        loesung = werk.loese(erst.id, zweit.id)
        return [
            b for b in loesung.protokoll.alle_bloecke()
            if isinstance(b, (GleichungBlock, HinweisBlock))
        ]

    def test_hinweis_folgt_der_eigenen_gleichung(self):
        from opencivil.core.protokoll import HinweisBlock

        bloecke = self.bloecke()
        stelle = next(i for i, b in enumerate(bloecke) if isinstance(b, HinweisBlock))
        davor = bloecke[stelle - 1]

        self.assertIsInstance(davor, GleichungBlock)
        self.assertEqual(davor.wert_id, "a.zweit",
                         "der Hinweis steht unter der falschen Gleichung")

    def test_ohne_begruendung_kein_hinweis(self):
        from opencivil.core.protokoll import HinweisBlock

        self.assertEqual(
            1, sum(1 for b in self.bloecke() if isinstance(b, HinweisBlock)))


class TestStillstellen(unittest.TestCase):
    """
    Welche Fälle nur mitrechnen -- und was passiert, wenn man sich vertippt.
    """

    def nachweis(self):
        from opencivil.core.nachweis import Nachweis
        from opencivil.core.einheiten import EINHEITSLOS
        from opencivil.core.wert import WertDef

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
