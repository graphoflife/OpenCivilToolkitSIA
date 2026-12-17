"""
Was die Oberflaeche im Katalog liest, gibt es dort: jeder Pfad, den
``web/js`` an ``katalog(...)`` gibt, und jede Art, nach der ``feldangabe``
und ``ausVorlage`` fragen.

Die Oberflaeche wirft, wenn ein Schluessel fehlt (``katalog`` in
``web/js/zustand.js``), statt still einen leeren Schalter zu zeigen. Damit
das nicht erst beim Klicken auffaellt, liest dieser Test die Aufrufe aus dem
Quelltext und schlaegt jeden Pfad im Katalog des Kerns nach -- so weit er aus
festen Texten besteht. Ein umbenannter Schluessel im Kern faellt hier auf.
"""

import re
import unittest
from pathlib import Path

from opencivil.web.katalogdaten import katalog

WURZEL = Path(__file__).resolve().parents[1]

#: Ein Aufruf mit seinen Argumenten bis zur schliessenden Klammer -- ohne
#: verschachtelte Klammern, die stehen bei diesen Aufrufen nicht.
AUFRUF = r"(?<![.\w]){name}\(([^()]*)\)"


def aufrufe(name):
    """Je Datei und Aufruf die Argumente, als Liste von Texten."""
    for pfad in sorted((WURZEL / "web" / "js").glob("*.js")):
        quelltext = re.sub(r"//[^\n]*|/\*.*?\*/", "", pfad.read_text(encoding="utf-8"),
                           flags=re.S)
        for m in re.finditer(AUFRUF.format(name=name), quelltext):
            yield pfad.name, [a.strip() for a in m.group(1).split(",") if a.strip()]


def feste_teile(argumente):
    """Die Argumente von vorn, solange sie feste Texte sind."""
    teile = []
    for a in argumente:
        m = re.fullmatch(r"'([^']*)'", a)
        if not m:
            break
        teile.append(m.group(1))
    return teile


class TestKatalogpfade(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.katalog = katalog()

    def nachschlagen(self, pfad):
        wert = self.katalog
        for i, schluessel in enumerate(pfad):
            self.assertIsInstance(wert, dict, f"{'.'.join(pfad[:i])} ist kein Verzeichnis")
            self.assertIn(schluessel, wert, f"Im Katalog fehlt {'.'.join(pfad[:i + 1])}")
            wert = wert[schluessel]

    def test_jeder_pfad_von_katalog(self):
        gefunden = list(aufrufe("katalog"))
        self.assertGreater(len(gefunden), 30)
        for datei, argumente in gefunden:
            pfad = feste_teile(argumente)
            with self.subTest(datei=datei, pfad=pfad):
                self.nachschlagen(pfad)

    def test_feldangaben_und_vorlagen(self):
        """
        Die Art als festes Argument -- dazu die Klassen und Vorlagen, die eine
        Tabelle nennt (`klasse: '…'`, `vorlage: '…'`).
        """
        for muster, wurzel in ((r"(?<![.\w])feldangabe\(\s*'(\w+)'", "felder"),
                               (r"\bklasse: '(\w+)'", "felder"),
                               (r"(?<![.\w])ausVorlage\(\s*'(\w+)'", "vorlagen"),
                               (r"\bvorlage: '(\w+)'", "vorlagen")):
            arten = {(pfad.name, m.group(1))
                     for pfad in (WURZEL / "web" / "js").glob("*.js")
                     for m in re.finditer(muster, pfad.read_text(encoding="utf-8"))}
            self.assertTrue(arten, muster)
            for datei, art in sorted(arten):
                with self.subTest(datei=datei, art=art):
                    self.nachschlagen([wurzel, art])

    def test_systemkatalog_beider_arten(self):
        """
        Ein Balkensystem liest seinen Katalog ueber ``systemkatalog(art, ...)``
        (bs_teile.js) -- eben und im Raum mit denselben Schluesseln. Jeder
        feste Pfad dahinter steht darum in beiden Katalogen, und jede Klasse,
        die einer nennt, hat ihre Feldangaben und ihre Vorlage. Die Module
        nur des Systems analytisch (analytisch.js, an_diagramme.js) lesen
        seinen Katalog; was die gemeinsamen nur fuer es lesen, steht in
        einem Zweig ``za.genau`` und ist hier nicht zu sehen -- das zeigt
        der Browser.
        """
        arten = ("balkensystem", "balkensystem3d")
        analytisch = ("balkensystem_analytisch",)
        self.assertEqual(set(self.katalog[arten[0]]), set(self.katalog[arten[1]]))
        gefunden = list(aufrufe("systemkatalog"))
        self.assertGreater(len(gefunden), 20)
        for datei, argumente in gefunden:
            pfad = feste_teile(argumente[1:])
            for art in analytisch if datei in ("analytisch.js", "an_diagramme.js") else arten:
                with self.subTest(datei=datei, art=art, pfad=pfad):
                    self.nachschlagen([art, *pfad])
        for art in (*arten, *analytisch):
            for rolle, klasse in self.katalog[art]["klassen"].items():
                with self.subTest(art=art, rolle=rolle):
                    self.nachschlagen(["felder", klasse])
                    if rolle != "system":
                        self.nachschlagen(["vorlagen", klasse])


if __name__ == "__main__":
    unittest.main()
