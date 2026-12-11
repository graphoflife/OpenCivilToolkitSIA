"""
Jede Bauteilart steht in jedem Verzeichnis, das nach Art fragt.

Eine Bauteilart hat ihren Steckbrief in :data:`~opencivil.projekt.aufbau.BAUTEILE`.
Was der Bericht und die Oberflaeche je Art brauchen, steht in ihren
Schichten -- der Kern kennt sie nicht. Fehlt dort eine Art, soll es laut
werden und nicht still: kein leeres Bild, keine Tabelle ohne Kopf, kein Knopf
ohne Zeichen. Wo es beim Laden nicht geht, prueft es dieser Test.
"""

import re
import unittest
from collections import Counter
from pathlib import Path

from opencivil.bericht.zusammenfassung import ANGABEN
from opencivil.core.rechenobjekt import Rechenobjekt
from opencivil.projekt import Projekt
from opencivil.projekt.aufbau import BAUTEILE
from opencivil.projekt.eintraege import BauteilEintrag
from opencivil.web.katalogdaten import katalog
from opencivil.web.zeichendaten import ZEICHNUNGEN

WURZEL = Path(__file__).resolve().parents[1]
JS = WURZEL / "web" / "js"


class TestJedeArtIstVerzeichnet(unittest.TestCase):
    def test_was_ueber_der_nachweistabelle_steht(self):
        """Auch eine Art ohne Nachweise steht da -- mit ``None``."""
        self.assertEqual(set(ANGABEN), {a.name for a in BAUTEILE})
        self.assertEqual({a.name for a in BAUTEILE if ANGABEN[a.name] is None},
                         {a.name for a in BAUTEILE if not a.felder})

    def test_jedes_nachweisfeld_gehoert_einer_art(self):
        """Sonst faende ``Aufbau.feld`` die Nachweise zweier Arten unter einem Namen."""
        felder = [f for a in BAUTEILE for f in a.felder]
        self.assertEqual(len(felder), len(set(felder)))

    def test_was_die_oberflaeche_zeichnet(self):
        self.assertEqual(set(ZEICHNUNGEN), {a.name for a in BAUTEILE})


class TestVertraege(unittest.TestCase):
    """Was jede Art kann, steht in einer Klasse -- nicht in jeder Art von Hand."""

    def test_jeder_eintrag_sagt_worauf_er_zeigt(self):
        for art in BAUTEILE:
            with self.subTest(art=art.name):
                self.assertTrue(issubclass(art.eintrag, BauteilEintrag))

    def test_jedes_gebaute_bauteil_und_jeder_baustoff_ist_ein_rechenobjekt(self):
        aufbau = Projekt.jeder_nachweis().aufbauen()
        self.assertEqual({t.art.name for t in aufbau.teile.values()}, {a.name for a in BAUTEILE})
        for kennung, teil in aufbau.teile.items():
            with self.subTest(teil=kennung):
                self.assertIsInstance(teil.objekt, Rechenobjekt)
        for baustoff in aufbau.baustoffe.values():
            self.assertIsInstance(baustoff, Rechenobjekt)

    def test_ein_unbekannter_kurzname_nennt_die_bekannten(self):
        teil = Projekt.beispiel().aufbauen().teile["g1"].objekt
        with self.assertRaisesRegex(KeyError, r"Grundbruch '.*' kennt keinen Wert 'x'\. Bekannt: "):
            teil.id_von("x")


class TestSinnbilder(unittest.TestCase):
    """
    Jedes Zeichen, das die Oberflaeche nennt, gibt es in sinnbilder.js --
    sonst meldete `sinnbild` einen Fehler, wo der Knopf stehen sollte.
    """

    @classmethod
    def setUpClass(cls):
        """
        Die Zeichen, die die Seite kennt: die aus sinnbilder.js und aus den
        Dateien der Apps, die es laedt und in seine Tafel nimmt -- nicht jede
        sinnbilder_*.js im Ordner.
        """
        haupt = (JS / "sinnbilder.js").read_text(encoding="utf-8")
        genommen = set(re.findall(r"Object\.entries\((\w+)\)", haupt))
        cls.dateien = ["sinnbilder.js"] + [
            datei for name, datei in re.findall(
                r"^import \{ ZEICHEN as (\w+) \} from '\./(sinnbilder_\w+\.js)';$", haupt, flags=re.M)
            if name in genommen]
        cls.namen = []
        for datei in cls.dateien:
            quelltext = (JS / datei).read_text(encoding="utf-8")
            tabelle = quelltext[quelltext.index("const ZEICHEN = {"):]
            tabelle = tabelle[:tabelle.index("\n};\n")]
            cls.namen += re.findall(r"^  '?([a-z0-9_-]+)'?: \{", tabelle, flags=re.M)
        cls.vorhanden = set(cls.namen)

    def test_jede_datei_der_zeichen_laedt_die_seite(self):
        """
        Eine sinnbilder_*.js, die sinnbilder.js nicht laedt, kennt die Seite
        nicht: wer ein Zeichen daraus nennt, bekaeme «kein Zeichen».
        """
        self.assertEqual(sorted(p.name for p in JS.glob("sinnbilder*.js")), sorted(self.dateien))

    def test_kein_zeichen_zweimal(self):
        """
        Steht ein Name zweimal in einer Tabelle, gilt in JavaScript wortlos
        das zweite Zeichen: so zeigte der Schnitt der Querschnittsanalyse bis
        2026-12-03 das Zeichen des Schnitts einer Decke.
        """
        doppelt = sorted(name for name, zahl in Counter(self.namen).items() if zahl > 1)
        self.assertGreater(len(self.namen), 100)
        self.assertEqual(doppelt, [])

    def test_jedes_genannte_zeichen_gibt_es(self):
        """
        Genannt als `zeichen: '…'`, als `sinnbild('…')`, als Knopf des
        Zeichenfensters -- und als Kapitel, das heisst wie sein Zeichen
        (kapitel.js): die Einträge mit `stand`.
        """
        vorhanden = self.vorhanden
        muster = (r"zeichen: '([a-z0-9_-]+)'", r"sinnbild\('([a-z0-9_-]+)'\)",
                  r"\bknopf\('([a-z0-9_-]+)'",
                  r"schluessel: '([a-z0-9_]+)'(?:(?!schluessel:)[\s\S])*?\bstand:")
        genannt = {(pfad.name, m.group(1))
                   for pfad in JS.glob("*.js")
                   for form in muster
                   for m in re.finditer(form, pfad.read_text(encoding="utf-8"))}
        self.assertGreater(len(genannt), 10)
        self.assertIn(("decke.js", "ergebnisse"), genannt)
        for datei, zeichen in sorted(genannt):
            with self.subTest(datei=datei, zeichen=zeichen):
                self.assertIn(zeichen, vorhanden)

    def test_jede_stellung_hat_ihr_bild(self):
        """
        Wo ein Schalter je Stellung ein Bild zeigt, heisst es `art-wert` --
        jede Stellung des Katalogs hat ihres, auch eine, die neu dazukommt.
        Sonst stünde sie ohne Bild da, und keiner merkte es.
        """
        k = katalog()
        rechenwahl = k["rechenwahl"]
        familien = {
            "rechenart": rechenwahl["rechenarten"],
            "lage": k["durchstanzen"]["lagen"],
            "stuetzenform": k["durchstanzen"]["formen"],
            "system": k["durchstanzen"]["systeme"],
            "seite": k["durchstanzen"]["seiten"],
            "kopf": k["pfahl"]["koepfe"],
            "tragglied": k["pfahl"]["tragglieder"],
            "setzung": k["setzung"]["steifigkeiten"],
            "linie": k["querschnittsanalyse"]["linienarten"],
            "wirkung": k["querschnittsanalyse"]["spannglied"]["wirkungen"],
            "knickkurve": k["querschnittsanalyse"]["knickkurven"],
            "feuchteklasse": k["querschnittsanalyse"]["feuchteklassen"],
            "verduebelung": k["querschnittsanalyse"]["verduebelungen"],
            "blechfeld": k["querschnittsanalyse"]["blechfelder"],
            "blechlast": k["querschnittsanalyse"]["blechlasten"],
            "verfahren": k["decke"]["verfahren"],
            "halt": k["fachwerkmodell"]["halt"],
            "fw-verfahren": k["fachwerkmodell"]["verfahren"],
            "mauerung": k["mauerwerk"]["mauerung"],
            "stossfugen": k["mauerwerk"]["stossfugen"],
            "halterung": k["mauerwerk"]["halterung"],
            "seitenrand": k["mauerwerk"]["seitenrand"],
            "sturz": k["mauerwerk"]["sturz"],
            "anforderung": k["mauerwerk"]["anforderung"],
            "decke": k["mauerwerk"]["decke"],
            "raumabschluss": k["mauerwerk"]["raumabschluss"],
            "verputz": k["mauerwerk"]["verputz"],
            "bo-verfahren": k["boeschung"]["verfahren"],
            "bo-art": k["boeschung"]["arten"],
            "bo-hangwasser": k["boeschung"]["hangwasser"],
            # Grund und Zulage, je in den unteren und den oberen Lagen (platte.js).
            "zulage": [{"wert": f"{seite}-{gunst}"} for seite in ("unten", "oben")
                       for gunst in ("unguenstig", "guenstig")],
        }
        for art, stellungen in familien.items():
            for stellung in stellungen:
                with self.subTest(zeichen=f"{art}-{stellung['wert']}"):
                    self.assertIn(f"{art}-{stellung['wert']}", self.vorhanden)


if __name__ == "__main__":
    unittest.main()
