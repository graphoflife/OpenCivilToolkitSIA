"""
Formeln als lesbarer Text (opencivil/core/klartext.py) -- fuer die
Zusammenfassung auf der Konsole und in der App «Python».
"""

import unittest

from opencivil.bericht.zusammenfassung import zusammenfassen
from opencivil.core.klartext import klartext
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import TabellenBlock
from opencivil.projekt import Projekt


class TestKlartext(unittest.TestCase):
    def test_was_in_der_zusammenfassung_steht(self):
        for latex, text in (
            (r"M_{Rd,x} = 87.8\,\mathrm{kNm}", "M_Rd,x = 87.8 kNm"),
            (r"A_s\ [\mathrm{mm}^2]", "A_s [mm²]"),
            (r"\varnothing 18@150 + \varnothing 12@150", "⌀ 18@150 + ⌀ 12@150"),
            (r"\sigma_{s,adm} = 381\,\mathrm{N}/\mathrm{mm}^{2}", "σ_s,adm = 381 N/mm²"),
            (r"\left(x/d\right)^{+}", "(x/d)⁺"),
            (r"\varphi_{eff} = 27.51{}^{\circ}", "φ_eff = 27.51°"),
            (r"\ddot{u}_q = 60\,\mathrm{mm}", "ü_q = 60 mm"),
            (r"\rho_w = 0.126\,\%", "ρ_w = 0.126 %"),
            (r"t_w = 150~\mathrm{mm}", "t_w = 150 mm"),
            (r"\infty", "∞"),
            (r"V_{Rd}(\alpha_{opt})", "V_Rd(α_opt)"),
        ):
            with self.subTest(latex=latex):
                self.assertEqual(klartext(latex), text)

    def test_luft_zwischen_angaben_und_zeilen(self):
        """``\\qquad`` trennt zwei Angaben, eine Zeile von aligned bleibt eine Zeile."""
        self.assertEqual(klartext(r"\text{Beton C30/37} \qquad h = 300\,\mathrm{mm}"),
                         "Beton C30/37   h = 300 mm")
        self.assertEqual(klartext(r"\begin{aligned} & a = 1 \qquad b = 2 \\ & c = 3 \end{aligned}"),
                         "a = 1   b = 2\nc = 3")

    def test_ein_bruch(self):
        self.assertEqual(klartext(r"\frac{M_{Ed}}{\mu_d\, M_{pl,Rd}} = 0.79"),
                         "M_Ed/(μ_d M_pl,Rd) = 0.79")

    def test_was_es_nicht_kennt_bleibt_ganz(self):
        """Halb uebersetzt waere schlechter zu lesen als der Quelltext."""
        for latex in (r"\unbekannt{x} = 1", r"a_{b", "a \\"):
            with self.subTest(latex=latex):
                self.assertIsNone(klartext(latex))

    def test_jede_formel_der_zusammenfassungen(self):
        """Alle Formeln in den Karten der beiden grossen Beispiele -- keine bleibt roh."""
        for projekt in (Projekt.beispiel(), Projekt.jeder_nachweis()):
            aufbau = projekt.aufbauen()
            loesung = aufbau.werk.loese(*aufbau.alle_ziele())
            for bauteil in zusammenfassen(aufbau, loesung).bauteile:
                for karte in bauteil.karten:
                    for block in karte.bloecke:
                        if isinstance(block, TabellenBlock):
                            formeln = [z.latex for zeile in (block.kopf, *block.zeilen)
                                       for z in zeile if isinstance(z, Mathe)]
                        else:
                            formeln = [block.latex]
                        for latex in formeln:
                            text = klartext(latex)
                            self.assertIsNotNone(text, latex)
                            self.assertNotIn("\\", text, latex)


if __name__ == "__main__":
    unittest.main()
