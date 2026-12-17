"""
Die Sprachprobe am Ausgang (``werkzeug/sprachprobe.py``, Schritt 6.7).

- Keine Übersetzung fällt mit den Werten eines Satzes auf das Deutsche
  zurück, in keiner Anfrage der Probe.
- Was gespeichert wird, ist gewöhnlicher Text, in jeder Sprache angelegt.
- Was in der Prüfsprache deutsch ankommt, wird nur weniger, je Anfrage in
  der Oberfläche und in der Herleitung (``tests/sprachprobe.json``,
  «am_ausgang»); gesunken hält man es fest::

      python3 -m tests.test_sprachprobe --uebernehmen

- Ist eine Sprache ausser Deutsch fertig, kommt nichts mehr deutsch an.
"""

import json
import sys
import unittest

from opencivil.core.sprache import FERTIG, PRUEFSPRACHE, T
from tests.skripte import skript
from tests.test_sprachen import SPERRKLINKE

probe = skript("sprachprobe")


class TestLeser(unittest.TestCase):

    def test_deutsch_in(self):
        antwort = {"Titel der Liste": ["‹Die Platte ›Decke über EG‹ ist zu dünn.›",
                                       "f_cd = 16.7", "SIA 262:2025, 4.1.4, ‹Tabelle› 3"],
                   "art": "‹Hinweis›", "zeilen": "‹Eins›\nNoch nicht übersetzt\n‹Zwei›",
                   "protokoll": [{"titel": "Biegung"}], "formelseite": "Biegewiderstand"}
        self.assertEqual(probe.deutsch_in(antwort),
                         {"oberflaeche": ["Decke über EG", "Noch nicht übersetzt"],
                          "herleitung": ["Biegung"]})
        self.assertEqual(probe.deutsch_in({"a": "Noch nicht übersetzt"}, herleitung=True),
                         {"oberflaeche": [], "herleitung": ["Noch nicht übersetzt"]})
        # Mit dem Schlüssel, unter dem die Zeile steht -- für die Arbeitsliste.
        self.assertEqual(list(probe.deutsche_zeilen(antwort)),
                         [("oberflaeche", "Titel der Liste", "Decke über EG"),
                          ("oberflaeche", "zeilen", "Noch nicht übersetzt"),
                          ("herleitung", "titel", "Biegung")])

    def test_der_index_eines_zeichens_zaehlt_nicht(self):
        """Ein Formelzeichen bleibt in jeder Sprache, auch mit einem Wort im Index."""
        antwort = {"latex": [r"N_{Ed,\text{quasi-ständig}} = 5\,\mathrm{kN}",
                             r"\sigma_{\mathrm{Litze}} \le f_{pd}",
                             r"\sum_{\text{Stäbe}} k = 0 \quad \text{erfüllt}"]}
        self.assertEqual(probe.deutsch_in(antwort)["herleitung"],
                         [r"\sum_{\text{Stäbe}} k = 0 \quad \text{erfüllt}"])

    def test_gespeichertes_zaehlt_nicht(self):
        """Den Namen gab der Benutzer: er steht in jeder Sprache, wie er ihn schrieb."""
        from opencivil.projekt import Projekt
        projekt = Projekt.beispiel()
        projekt.name = "Haus am See"
        texte = probe.gespeichert(projekt)
        self.assertIn("Haus am See", texte)
        antwort = {"a": "‹Die Platte ›Haus am See‹ ist zu dünn.›", "b": "Haus am See – ‹Fall›",
                   "c": "Haus am Seeufer", "d": "Noch nicht übersetzt"}
        self.assertEqual(probe.deutsch_in(antwort, texte=texte)["oberflaeche"],
                         ["Haus am Seeufer", "Noch nicht übersetzt"])
        # Die Stellung eines Schalters ist kein freier Text: sie verdeckte ein Wort.
        self.assertNotIn("normal", texte)
        # Was zwischen zwei übersetzten Stücken steht, klebt nicht zu einem Wort.
        self.assertEqual(probe.deutsch_in({"a": "‹Teil ›1‹ des Kerns «›Haus am See‹»›"},
                                          texte=texte)["oberflaeche"], [])

    def test_das_wort_einer_wahl_zaehlt(self):
        """Ein Wort aus einer Wahl, «⸢unten⸣», ist deutsch, auch allein."""
        self.assertEqual(probe.deutsch_in({"a": "‹Bewehrungsgehalt ›⸢unten⸣"})["oberflaeche"],
                         ["⸢unten⸣"])

    def test_gespeichertes_auch_maskiert(self):
        """
        Im Bericht steht ein Name maskiert, «Ohne L_e» als «Ohne L\\_e»: auch so
        kommt er vom Benutzer. Ein Kommentar im LaTeX ist Quelltext und zählt
        nicht, ein Satz daneben schon.
        """
        from opencivil.projekt import Projekt
        projekt = Projekt.beispiel()
        projekt.name = "Ohne L_e"
        texte = probe.gespeichert(projekt)
        antwort = {"markdown": "#### Ohne L\\_e", "tex": "% Spalten umbrechen\nOhne L\\_e",
                   "latex": r"\alpha_{eff,\text{Ohne L\_e}} = 1"}
        self.assertEqual(probe.deutsch_in(antwort, herleitung=True, texte=texte)["herleitung"], [])
        self.assertEqual(probe.deutsch_in({"tex": "Noch nicht übersetzt"},
                                          herleitung=True)["herleitung"], ["Noch nicht übersetzt"])

    def test_eine_normstelle_kommt_uebersetzt(self):
        """
        Seit 2026-12-17 übersetzt der Kern die Wörter einer Normstelle
        (:class:`~opencivil.core.sprache.Normstelle`); die Probe nimmt keine
        mehr aus. Eine deutsche zählt, eine übersetzte nicht.
        """
        from opencivil.core.sprache import auf, normstelle
        stelle = "SIA 265:2012, 3.3.2, Tabelle 6; 3.4.2.2, Tabelle 7"
        self.assertEqual(probe.deutsch_in({"a": stelle})["oberflaeche"], [stelle])
        self.assertEqual(probe.deutsch_in({"a": auf(normstelle(stelle), "xx")})["oberflaeche"], [])

    def test_nicht_schlicht(self):
        self.assertEqual(probe.nicht_schlicht({"a": [T("Lage"), "Lage"], "b": {"c": T("x")}}),
                         [".a[0]", ".b.c"])


class TestSprachprobe(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.gefunden = probe.probe()
        cls.vorher = json.loads(SPERRKLINKE.read_text(encoding="utf-8"))["am_ausgang"]

    def test_kein_rueckfall(self):
        """Eine Übersetzung, die mit den Werten nicht aufgeht, käme still deutsch an."""
        self.assertEqual(self.gefunden.rueckfaelle, [])

    def test_nirgends_mehr(self):
        for name, je in self.gefunden.zahlen().items():
            for teil, zahl in je.items():
                with self.subTest(anfrage=name, teil=teil):
                    self.assertLessEqual(
                        zahl, self.vorher.get(name, {}).get(teil, 0),
                        "Mehr Deutsch am Ausgang als vorher: "
                        "'python3 werkzeug/sprachprobe.py --zeigen' zeigt es.")

    def test_gesunken_ist_festgehalten(self):
        self.assertEqual(self.gefunden.zahlen(), self.vorher,
                         "Weniger als vorher – gut. Festhalten mit "
                         "'python3 -m tests.test_sprachprobe --uebernehmen'.")

    def test_fertig_heisst_nichts_deutsch(self):
        """
        Eine Zahl für alle Sprachen: was ausserhalb einer Vorlage steht, ist
        in jeder deutsch. Was je Sprache fehlt -- eine Vorlage ohne
        Übersetzung --, sagt ``sprachquellen.bereit``. Den Text einer Sprache
        selbst zu zählen ginge nicht: im Englischen hielte der Zähler jeden
        grossen Satzanfang für ein deutsches Nomen.
        """
        if set(FERTIG) - {"de"}:
            for teil in probe.TEILE:
                self.assertEqual(self.gefunden.summe(teil), 0)


class TestGespeichert(unittest.TestCase):

    def test_gewoehnlicher_text_in_jeder_sprache(self):
        for sprache in (PRUEFSPRACHE, *probe.UEBERSETZT):
            with self.subTest(sprache=sprache):
                self.assertEqual(probe.nicht_schlicht(probe.angelegt(sprache)), [])


def uebernehmen() -> None:
    """Hält fest, was am Ausgang deutsch ist; der Rest der Datei bleibt."""
    gefunden = probe.probe()
    if gefunden.rueckfaelle:
        sys.exit(f"Erst die Rückfälle beheben: {gefunden.rueckfaelle}")
    daten = json.loads(SPERRKLINKE.read_text(encoding="utf-8"))
    daten["am_ausgang"] = gefunden.zahlen()
    SPERRKLINKE.write_text(json.dumps(daten, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
                           encoding="utf-8")
    print(f"geschrieben: {SPERRKLINKE} (Oberfläche {gefunden.summe('oberflaeche')}, "
          f"Herleitung {gefunden.summe('herleitung')} Zeilen)")


if __name__ == "__main__":
    if "--uebernehmen" in sys.argv:
        uebernehmen()
    else:
        unittest.main()
