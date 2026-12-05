"""
Der Haftungsausschluss (opencivil/haftung.py): eine Stelle im Kern, von der
Brücke in die Seite geschrieben. In den Bericht kommt er nicht (Benutzer,
2026-12-03).
"""

import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from opencivil import fassung, haftung
from opencivil.web import bruecke

WURZEL = Path(__file__).resolve().parents[1]


class TestText(unittest.TestCase):

    def test_die_fassung_haengt_an_jedem_wort(self):
        """Ändert sich ein Wort, fragt die Seite neu -- sonst bestätigte man einen Text, den man nie sah."""
        vorher = haftung.fassung()
        self.assertRegex(vorher, r"^[0-9a-f]{12}$")
        with mock.patch.object(haftung, "ABSAETZE", haftung.ABSAETZE[:-1] + ("Anders.",)):
            self.assertNotEqual(haftung.fassung(), vorher)
        with mock.patch.object(haftung, "KURZ", "Anders."):
            self.assertNotEqual(haftung.fassung(), vorher)
        self.assertEqual(haftung.fassung(), vorher)

    def test_in_der_schrift_der_oberflaeche(self):
        """Der Gedankenstrich, nie «--»; keine doppelten Leerschläge."""
        for satz in (haftung.KURZ, *haftung.ABSAETZE):
            with self.subTest(satz=satz[:30]):
                self.assertNotIn("--", satz)
                self.assertNotIn("  ", satz)
                self.assertTrue(satz.endswith("."))


class TestSeite(unittest.TestCase):
    """Was die Brücke in web/index.html schreibt."""

    def test_die_seite_ist_auf_dem_stand_des_kerns(self):
        self.assertTrue(
            bruecke.haftung_stimmt(),
            "Der Haftungsausschluss in web/index.html passt nicht mehr zu opencivil/haftung.py. "
            "Bitte 'python3 -m opencivil.web.bruecke' laufen lassen.")

    def test_der_ladeschirm_nennt_urheber_adresse_und_den_kurzen_satz(self):
        block = bruecke.urheber()
        for teil in (haftung.URHEBER, haftung.EMAIL, haftung.KURZ):
            self.assertIn(teil, block)

    def test_die_vorlage_traegt_fassung_und_jeden_absatz(self):
        block = bruecke.haftung()
        self.assertIn(f'data-fassung="{haftung.fassung()}"', block)
        self.assertIn(f'href="mailto:{haftung.EMAIL}"', block)
        for absatz in haftung.ABSAETZE:
            self.assertIn(f"<p>{absatz}</p>", block)

    def test_schreiben_laesst_den_rest_der_seite(self):
        kopf = f"<body>\n  {bruecke.URHEBER_ANFANG}\n"
        mitte = f"  {bruecke.URHEBER_ENDE}\n<p>bleibt</p>\n{bruecke.HAFTUNG_ANFANG}\n"
        fuss = f"{bruecke.HAFTUNG_ENDE}\n</body>\n"
        with tempfile.TemporaryDirectory() as ordner:
            seite = Path(ordner) / "index.html"
            seite.write_text(kopf + "alt\n" + mitte + "alt\n" + fuss, encoding="utf-8")
            bruecke.haftung_schreiben(seite)
            self.assertEqual(seite.read_text(encoding="utf-8"),
                             kopf + bruecke.urheber() + mitte + bruecke.haftung() + fuss)

    def test_die_vorlage_steht_ausserhalb_des_ladeschirms(self):
        """app.js nimmt den Ladeschirm weg, sobald der Kern antwortet; «Über» braucht den Text danach noch."""
        seite = bruecke.SEITE.read_text(encoding="utf-8")
        schirm = re.search(r'<div id="ladeschirm".*?\n</div>\n', seite, re.S)
        self.assertIsNotNone(schirm)
        self.assertIn(bruecke.URHEBER_ANFANG, schirm.group(0))
        self.assertNotIn('<template id="haftung"', schirm.group(0))
        self.assertIn('<template id="haftung"', seite)
        self.assertIn('id="btn-ueber"', seite)


class TestNichtsAnFremdeServer(unittest.TestCase):
    """
    Der letzte Absatz sagt, dass Eingaben den eigenen Rechner nicht verlassen.
    Darüber wacht dieser Test: keine Adresse eines fremden Servers in der
    Oberfläche -- nur die Namensräume von SVG und MathML, die nichts holen,
    und Links auf die Seite des Werkzeugs bei GitHub (:data:`LINK`).
    Schlägt er an, muss der Absatz mit (opencivil/haftung.py).
    """

    NAMENSRAEUME = {"http://www.w3.org/2000/svg", "http://www.w3.org/1998/Math/MathML"}

    #: Ein Link auf die Seite des Werkzeugs bei GitHub, etwa «alle Fassungen»
    #: in «Über»: er holt nichts und schickt nichts -- erst ein Klick öffnet
    #: ihn, in einem neuen Fenster und ohne zu sagen, von welcher Seite er kommt.
    LINK = re.compile(rf'<a href="({re.escape(fassung.REPO)}(?:/[^"]*)?)" target="_blank" '
                      rf'rel="noopener noreferrer">')

    def test_keine_fremde_adresse_im_code_der_seite(self):
        dateien = [*sorted((WURZEL / "web" / "js").glob("*.js")), *sorted((WURZEL / "web" / "css").glob("*.css")),
                   WURZEL / "sw.js", WURZEL / "web" / "index.html"]
        for datei in dateien:
            text = datei.read_text(encoding="utf-8")
            # Kommentare zählen nicht: sie holen nichts.
            text = re.sub(r"/\*.*?\*/|<!--.*?-->", "", text, flags=re.S)
            text = re.sub(r"^\s*//.*$", "", text, flags=re.M)
            links = set(self.LINK.findall(text))
            for adresse in re.findall(r"https?://[^\s'\"`)]+", text):
                with self.subTest(datei=datei.name, adresse=adresse):
                    self.assertIn(adresse, self.NAMENSRAEUME | links)

    def test_ein_link_nur_auf_die_seite_des_werkzeugs(self):
        """Nicht auf eine andere Seite, und nicht so, dass er sagt, woher er kommt."""
        gut = f'<a href="{fassung.FREIGABEN}" target="_blank" rel="noopener noreferrer">'
        self.assertEqual(self.LINK.findall(gut), [fassung.FREIGABEN])
        for schlecht in (gut.replace(fassung.REPO, "https://example.com/x"),
                         gut.replace(fassung.REPO, fassung.REPO + "-anders"),
                         gut.replace(" noreferrer", ""),
                         gut.replace(' target="_blank"', "")):
            with self.subTest(link=schlecht):
                self.assertEqual(self.LINK.findall(schlecht), [])


if __name__ == "__main__":
    unittest.main()
