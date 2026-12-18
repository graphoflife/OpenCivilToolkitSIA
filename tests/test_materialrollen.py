"""
Die Rollen der Kennwerte je Materialart (:class:`opencivil.material.arten.Rollen`):
jede nennt einen Kennwert ihrer Art, eine Festigkeit hat ihre beiden Werte
und einen Beiwert, und aus den Rollen baut sich das Gesetz jeder Art, die
eines hat (:mod:`opencivil.querschnitt.werkstoffe`). Bis 2026-12-11 stand
das in sieben Tabellen, je von Hand.
"""

import unittest
from dataclasses import fields

from opencivil.core.rechenwerk import Rechenwerk
from opencivil.material.arten import MATERIALARTEN, Rollen
from opencivil.material.basis import Baustoffart
from opencivil.querschnitt.gesetzwahl import Rechenwahl, Werkstoffsatz, Wertesaetze
from opencivil.querschnitt.werkstoffe import kennwerte, kennzahlen, stoffgesetz


class TestRollen(unittest.TestCase):
    def test_jede_rolle_nennt_einen_kennwert_ihrer_art(self):
        for name, art in MATERIALARTEN.items():
            kurznamen = {v.kurzname for v in art.vorlagen}
            for feld in fields(Rollen):
                wert = getattr(art.rollen, feld.name)
                for kurz in filter(None, wert if isinstance(wert, tuple) else (wert,)):
                    with self.subTest(art=name, rolle=feld.name):
                        self.assertIn(kurz, kurznamen)

    def test_eine_festigkeit_hat_beide_werte_und_einen_beiwert(self):
        for name, art in MATERIALARTEN.items():
            r = art.rollen
            with self.subTest(art=name):
                self.assertIn(len(r.festigkeit), (0, 2))
                self.assertIn(len(r.druckfestigkeit), (0, 2) if r.festigkeit else (0,))
                self.assertEqual(bool(r.festigkeit), bool(r.beiwert))

    def test_einen_wertesatz_hat_wer_eine_festigkeit_hat(self):
        ohne = {name for name, art in MATERIALARTEN.items() if not art.mit_satz}
        self.assertEqual(ohne, {"holz", "fluessigkeit", "mauerwerk", "boden"})

    def test_der_satz_waehlt_den_wert_und_sein_zeichen(self):
        bemessung, charakteristisch = Werkstoffsatz.BEMESSUNG, Werkstoffsatz.CHARAKTERISTISCH
        self.assertEqual(bemessung.festigkeit(Baustoffart.BAUSTAHL), "f_yd")
        self.assertEqual(charakteristisch.festigkeit(Baustoffart.BAUSTAHL), "f_y")
        self.assertEqual(charakteristisch.festigkeit(Baustoffart.SPANNSTAHL), "f_p01k")
        self.assertEqual(charakteristisch.stahl_druck, "f_yk_druck")
        self.assertEqual(bemessung.stahl_zeichen, "f_{yd}")
        self.assertEqual(charakteristisch.beton_zeichen, "f_{ck}")

    def test_jede_art_mit_gesetz_baut_es_aus_ihren_rollen(self):
        for name in ("beton", "betonstahl", "baustahl", "spannstahl", "holz", "profilblech"):
            art = MATERIALARTEN[name]
            werk = Rechenwerk()
            stoff = art.bauen(art.anlegen[0]).ins_rechenwerk(werk)
            for satz in Werkstoffsatz:
                wahl = Rechenwahl(saetze=Wertesaetze.alle(satz))
                loesung = werk.loese(*(stoff.id_von(k) for k in kennwerte(stoff, wahl).values()),
                                     ohne_herleitung=True)
                zahlen = kennzahlen(stoff, wahl, lambda wid: loesung.groesse(wid).si)
                gesetz = stoffgesetz(stoff, zahlen, wahl)
                with self.subTest(art=name, satz=satz.value):
                    self.assertGreater(abs(gesetz.spannung(-0.001)) + gesetz.spannung(0.001), 0.0)


if __name__ == "__main__":
    unittest.main()
