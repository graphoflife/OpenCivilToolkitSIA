"""
Die App «Verbindungen»: der Eintrag mit seinen Vorgaben, wie er gebaut wird
-- rot, wo etwas nicht zusammenpasst --, das Bild, der Katalog und die
Beispiele. Die Rechnung selbst prüft tests/test_verbindungen.py.
"""

import ast
import json
import re
import unittest
from pathlib import Path

from opencivil.projekt import Projekt
from opencivil.projekt.beispiele import pruefprojekt
from opencivil.projekt.lesen import widersprueche
from opencivil.projekt.verbindung import VerbindungEintrag
from opencivil.verbindungen import arten
from opencivil.web import dienst, katalogdaten, verbindungsdaten

WURZEL = Path(__file__).resolve().parent.parent


def anschluss(V=100.0, N=0.0, stahl="S235", **felder):
    """Ein Projekt mit einem Fahnenblech der Vorgaben, alles aus demselben Stahl."""
    p = Projekt(name="Probe")
    s = p.baustahl(stahl).kennung
    v = p.verbindung("Knoten", stahl_traeger=s, stahl_tragend=s, stahl_blech=s, **felder)
    v.kombination("GZT", V=V, N=N)
    return p, v


def gerechnet(p):
    antwort = dienst.bearbeite("rechnen", {"projekt": p.als_dict()})
    assert antwort.status == 200, antwort.daten
    return antwort.daten


def _je_nachweis(daten, v, was):
    return {u["name"].split(" – ")[0]: u[was] for u in daten["urteile"]
            if u["raum"].startswith(f"verbindung.{v.kennung}.")}


def urteile(daten, v):
    """Je Nachweis einer Verbindung mit einer Kombination sein Erfüllungsgrad; «–» wird zu nan."""
    return {n: float(g.replace("∞", "inf").replace("–", "nan"))
            for n, g in _je_nachweis(daten, v, "erfuellungsgrad").items()}


def staende(daten, v):
    return _je_nachweis(daten, v, "stand")


def unfertig(p):
    return {k: (u["grund"], u["falsch"]) for k, u in gerechnet(p)["unfertige"]["verbindungen"].items()}


def zeichnung(p, v):
    return dienst.ANFRAGEN["zeichnung"]({"projekt": p.als_dict(),
                                         "kennung": v.kennung})["zeichnung"]


def masse(z):
    return {m["zeichen"]: m for s in z["sichten"] for m in s["masse"]}


class TestEintrag(unittest.TestCase):

    def test_neu_mit_dem_stahl_des_projekts(self):
        """Wie «+» der Seite: der erste Baustahl, eine Kombination -- und sie rechnet."""
        d = dienst.ANFRAGEN["eintrag_anlegen"]({"projekt": Projekt.neu().als_dict(),
                                                "liste": "verbindungen"})
        [v] = d["projekt"]["verbindungen"]
        art = {m["kennung"]: m["art"] for m in d["projekt"]["materialien"]}
        self.assertEqual({art[v[f"stahl_{r}"]] for r in ("traeger", "tragend", "blech")},
                         {"baustahl"})
        self.assertEqual([k["name"] for k in v["kombinationen"]], ["Kombination 1"])

    def test_nur_i_profile(self):
        for felder, wort in (({"tragend": "ROR 219.1 x 8"}, "ist kein I-Profil"),
                             ({"traeger": "IPE 301"}, "IPE 301")):
            with self.subTest(wort):
                p, v = anschluss(**felder)
                [fehler] = widersprueche(v, "Knoten")
                self.assertTrue(fehler.falsch)
                self.assertIn(wort, str(fehler))
                [(_, falsch)] = unfertig(p).values()
                self.assertTrue(falsch)

    def test_die_regelabstaende_lassen_die_eigenen_stehen(self):
        """Mit «Regelabständen» gelten die der Tabelle, die eingegebenen bleiben im Eintrag."""
        v = VerbindungEintrag.neu("v1", "Knoten")
        s = v.fahnenblech.schrauben
        s.p_1, s.groesse = 75.0, type(s.groesse)("M24")
        self.assertAlmostEqual(v.kernvorgaben()["p_1"].si, 0.070)
        self.assertEqual(s.p_1, 75.0)
        s.abstaende = type(s.abstaende)("eigene")
        self.assertAlmostEqual(v.kernvorgaben()["p_1"].si, 0.075)


class TestAufbau(unittest.TestCase):

    def test_was_nicht_zusammenpasst_ist_falsch(self):
        """Je ein Mass, das nicht geht, und was die Meldung dazu nennt."""
        eigene = {"abstaende": "eigene"}
        for felder, teile in (
                ({"fahnenblech": {"schrauben": {**eigene, "e_2": 20.0}}}, ("e_2", "25 mm")),
                ({"fahnenblech": {"schrauben": {**eigene, "p_1": 40.0}}}, ("p_1", "45 mm")),
                ({"fahnenblech": {"schrauben": {"reihen": 5}}}, ("320 mm hoch", "IPE 300")),
                ({"tragend": "IPE 500", "fahnenblech": {"anschluss": "traegersteg"},
                  "traeger": "IPE 450"}, ("passt nicht zwischen die Flansche", "ab 95 mm"))):
            with self.subTest(teile[0]):
                p, _ = anschluss(**felder)
                [(grund, falsch)] = unfertig(p).values()
                self.assertTrue(falsch)
                for t in teile:
                    self.assertIn(t, grund)

    def test_ohne_stahl_fehlt_er_nur(self):
        p = Projekt(name="Probe")
        v = p.verbindung("Leer")
        [(_, falsch)] = unfertig(p).values()
        self.assertFalse(falsch)
        self.assertEqual(list(unfertig(p)), [v.kennung])

    def test_ohne_kombination_kein_nachweis(self):
        p, v = anschluss()
        v.kombinationen = []
        self.assertEqual(urteile(gerechnet(p), v), {})


class TestZeichnung(unittest.TestCase):

    def test_ansicht_und_schnitt_mit_ihren_massen(self):
        z = zeichnung(*anschluss())
        self.assertEqual([s["titel"] for s in z["sichten"]], ["Ansicht", "Schnitt durch das Blech"])
        m = masse(z)
        self.assertLessEqual({"p_1", "e_1", "e_2", "e_T", "g", "z", "h_p"}, set(m))
        for zeichen, laenge in (("z", 50.0), ("h_p", 200.0), ("e_2", 40.0)):
            self.assertAlmostEqual(abs(m[zeichen]["bis"] - m[zeichen]["von"]), laenge)

    def test_ein_zu_kleines_mass_steht_rot_im_bild(self):
        """Rechnet der Anschluss nicht, zeigt das Bild ihn trotzdem -- und welches Mass zu klein ist."""
        z = zeichnung(*anschluss(fahnenblech={"schrauben": {"abstaende": "eigene", "e_2": 20.0}}))
        self.assertTrue(z["meldungen"])
        self.assertEqual({k: m["mindestens"] for k, m in masse(z).items() if m["mindestens"]},
                         {"e_2": 25.0})


class TestKatalog(unittest.TestCase):

    def test_die_wahlen_und_die_hilfe(self):
        k = json.loads(json.dumps(katalogdaten.katalog()["verbindung"], default=str))
        self.assertEqual([g["wert"] for g in k["groessen"]],
                         ["M12", "M16", "M20", "M24", "M27", "M30"])
        self.assertEqual([g["wert"] for g in k["klassen"]], ["4.6", "8.8", "10.9"])
        self.assertEqual({art: list(kapitel) for art, kapitel in k["hilfe"].items()}, {
            "fahnenblech": ["bauteile", "schrauben", "abstaende", "blech", "ausklinkung",
                            "kombinationen"],
            "stirnplatte": ["bauteile", "schrauben", "abstaende", "blech", "ausklinkung",
                            "kombinationen"],
            "winkelanschluss": ["bauteile", "winkel", "schrauben", "abstaende", "ausklinkung",
                                "kombinationen"],
            "knotenblech": ["stab", "schrauben", "abstaende", "blech", "kombinationen"],
            "rohranschluss": ["rohr", "schlitz", "blech", "kombinationen"],
            "traegerstoss": ["bauteile", "schrauben", "abstaende", "am_flansch", "am_steg", "kombinationen"],
            "stuetzenstoss": ["stuetze", "druck", "schrauben", "abstaende", "am_flansch", "am_steg",
                              "kombinationen"],
            "rahmenknoten": ["bauteile", "naehte", "stuetze", "rippen", "schubfeld", "kombinationen"],
            "stahlknoten": ["stuetze", "anschluesse", "kombinationen"],
            "freierknoten": ["teile", "fugen", "enden", "kombinationen"],
            "schlitzblech": ["holz", "stabduebel", "abstaende", "bleche", "kombinationen"],
            "aussenbleche": ["holz", "bolzen", "abstaende", "bleche", "kombinationen"],
            "lochblech": ["holz", "naegel", "abstaende", "bleche", "kombinationen"],
            "laschenstoss": ["holz", "laschen", "bolzen", "abstaende", "kombinationen"],
            "nagelstoss": ["holz", "laschen", "naegel", "abstaende", "kombinationen"],
            "gekreuzt": ["holz", "zweites", "bolzen", "abstaende", "kombinationen"],
            "schwelle": ["stuetze", "schwelle", "kombinationen"],
            "holzauflager": ["traeger", "auflager", "ausklinkung", "kombinationen"],
            "versatz": ["strebe", "gurt", "einschnitt", "kombinationen"],
            "vollgewinde": ["nebentraeger", "haupttraeger", "schrauben", "anordnung", "kombinationen"],
            "balkenschuh": ["nebentraeger", "haupttraeger", "schuh", "kombinationen"],
            "winkelverbinder": ["oben", "unten", "winkel", "kombinationen"],
            "stuetzenfuss": ["platte", "beton", "vom_knoten", "schub", "kombinationen"],
            "einspannung": ["platte", "anker", "beton", "vom_knoten", "schub", "kombinationen"],
            "stahlauflager": ["bauteile", "platte", "beton", "kombinationen"],
            "ankerplatte": ["blech", "platte", "bolzen", "beton", "kombinationen"],
            "konsole": ["konsole", "last", "zugband", "kombinationen"],
            "betonauflager": ["traeger", "lager", "nase", "aufhaengung", "unten", "kombinationen"],
            "koecher": ["stuetze", "koecher", "ringe", "senkrecht", "kombinationen"],
            "holzstuetze": ["stuetze", "platte", "beton", "halt", "kombinationen"],
            "schwellebeton": ["schwelle", "beton", "halt", "kombinationen"],
            "betonierfuge": ["fuge", "staebe", "kombinationen"],
            "bewehrungsanschluss": ["fuge", "staebe", "kombinationen"]})

    def test_kein_schluessel_steht_zweimal(self):
        """Der zweite überschriebe den ersten still: ein Schalter zeigte die Stellungen eines anderen."""
        for pfad in (Path(verbindungsdaten.__file__), *Path(arten.__file__).parent.glob("*.py")):
            for knoten in ast.walk(ast.parse(pfad.read_text(encoding="utf-8"))):
                if isinstance(knoten, ast.Dict):
                    namen = [k.value for k in knoten.keys if isinstance(k, ast.Constant)]
                    self.assertEqual(sorted(namen), sorted(set(namen)), pfad.name)

    def test_die_seite_hat_je_art_ihre_kacheln(self):
        """Genau einmal, im Modul der Art: sonst merkte es erst, wer sie anklickt."""
        namen = []
        for pfad in sorted((WURZEL / "web" / "js").glob("vb_*.js")):
            for tafel in re.findall(r"^export const ARTEN = \{\n(.*?)^\};", pfad.read_text(encoding="utf-8"),
                                    re.M | re.S):
                namen += re.findall(r"^  (\w+): \{ kurztext: \w+, kacheln: \w+ \},$", tafel, re.M)
                self.assertRegex((WURZEL / "web" / "js" / "verbindung.js").read_text(encoding="utf-8"),
                                 rf"import \{{ ARTEN as \w+ \}} from './{pfad.name}'")
        self.assertEqual(sorted(namen), sorted(a.value for a in arten.Verbindungsart))

    def test_jede_art_bringt_die_felder_ihrer_maske_mit(self):
        """Die Seite sucht sie unter dem Schlüssel der Art; fehlt er, bricht sie beim Wechsel ab."""
        k = katalogdaten.katalog()
        arten = [a["wert"] for p in k["verbindung"]["paarungen"] for a in p["arten"]]
        # Ein Stahlknoten hat keine eigenen Zahlen, nur seine Plätze.
        for teil, ohne in (("vorgaben", ["stahlknoten"]), ("felder", []), ("vorlagen", [])):
            with self.subTest(teil=teil):
                self.assertEqual([a for a in arten if a not in k[teil]], ohne)

    def test_jede_art_steht_unter_einer_paarung(self):
        k = katalogdaten.katalog()["verbindung"]
        self.assertEqual({p["wert"]: [a["wert"] for a in p["arten"]] for p in k["paarungen"]},
                         {"stahl_stahl": ["fahnenblech", "stirnplatte", "winkelanschluss",
                                          "knotenblech", "rohranschluss", "rahmenknoten", "traegerstoss",
                                          "stuetzenstoss", "stahlknoten", "freierknoten"],
                          "stahl_holz": ["schlitzblech", "aussenbleche", "lochblech"],
                          "holz_holz": ["laschenstoss", "nagelstoss", "gekreuzt", "schwelle", "holzauflager",
                                        "versatz", "vollgewinde", "balkenschuh", "winkelverbinder"],
                          "stahl_beton": ["stuetzenfuss", "einspannung", "stahlauflager", "ankerplatte"],
                          "holz_beton": ["holzstuetze", "schwellebeton"],
                          "beton_beton": ["betonierfuge", "bewehrungsanschluss", "konsole", "betonauflager",
                                          "koecher"]})
        self.assertEqual([a for a, nimmt in k["nimmt"].items() if "M" in nimmt],
                         ["rahmenknoten", "traegerstoss", "stuetzenstoss", "stahlknoten", "freierknoten",
                          "schlitzblech",
                          "aussenbleche", "lochblech", "laschenstoss", "nagelstoss", "gekreuzt", "einspannung",
                          "bewehrungsanschluss", "koecher"])
        self.assertEqual(k["stossartig"], ["schlitzblech", "aussenbleche", "lochblech", "laschenstoss",
                                           "nagelstoss", "gekreuzt", "schwelle", "holzauflager", "versatz", "vollgewinde",
                                           "balkenschuh", "winkelverbinder", "holzstuetze", "schwellebeton"])


class TestBeispiele(unittest.TestCase):

    def test_das_beispiel_ist_erfuellt(self):
        p = Projekt.beispiel()
        (v, stab, fuss, rahmen, verband, platte, winkel, zange, stoss, kreuz, schwelle, ende,
         strebe, mast, wand, pfosten, steif, gestossen, kontakt, neben, genagelt,
         laschen, schuh, dach, auf_wand, konsole, nase, an_wand, im_koecher, beide, rohr,
         strebe_unten, ueber_dem_fuss, fuss_mit_strebe, frei) = p.verbindungen
        daten = gerechnet(p)
        ist = urteile(daten, v)
        self.assertEqual(list(ist), ["Abscheren der Schrauben", "Lochleibung",
                                     "Riss durch die Löcher", "Spannung im Blech", "Kehlnaht"])
        self.assertGreaterEqual(min(ist.values()), 1.0)
        # «Am knappsten sind die Schrauben, dicht gefolgt vom Loch im Steg»
        self.assertEqual(sorted(ist, key=ist.get)[:2], ["Abscheren der Schrauben", "Lochleibung"])
        # «Am knappsten sind die Stabdübel»
        self.assertEqual(set(staende(daten, stab).values()), {"erfuellt", "ohne"})
        ist = {n: g for n, g in urteile(daten, stab).items() if g == g}
        self.assertEqual(min(ist, key=ist.get), "Stabdübel im Holz")
        # «Am knappsten sind die Schrauben»
        ist = {n: g for n, g in urteile(daten, verband).items() if g == g}
        self.assertEqual(min(ist, key=ist.get), "Abscheren der Schrauben")
        # «Am knappsten ist der Steg neben der Naht»
        ist = urteile(daten, platte)
        self.assertGreaterEqual(min(ist.values()), 1.0)
        self.assertEqual(min(ist, key=ist.get), "Spannung im Blech")
        # «Am knappsten ist die Lochleibung im Steg des Trägers»
        ist = urteile(daten, winkel)
        self.assertGreaterEqual(min(ist.values()), 1.0)
        self.assertEqual(min(ist, key=ist.get), "Lochleibung")
        # «Am knappsten sind die Bolzen»
        self.assertEqual(set(staende(daten, zange).values()), {"erfuellt", "ohne"})
        ist = {n: g for n, g in urteile(daten, zange).items() if g == g}
        self.assertEqual(min(ist, key=ist.get), "Bolzen im Holz")
        # «Am knappsten sind wieder die Bolzen»
        self.assertEqual(set(staende(daten, stoss).values()), {"erfuellt", "ohne"})
        ist = {n: g for n, g in urteile(daten, stoss).items() if g == g}
        self.assertEqual(min(ist, key=ist.get), "Bolzen im Holz")
        # «Am knappsten sind die Bolzen»
        self.assertEqual(set(staende(daten, kreuz).values()), {"erfuellt", "ohne"})
        ist = {n: g for n, g in urteile(daten, kreuz).items() if g == g}
        self.assertEqual(min(ist, key=ist.get), "Bolzen im Holz")
        # «Am knappsten ist die Schwelle, quer zur Faser gedrückt»
        self.assertEqual(set(staende(daten, schwelle).values()), {"erfuellt"})
        # «am knappsten ist die Naht am Steg, die ihren Teil vom Moment trägt»
        ist = urteile(daten, steif)
        self.assertGreaterEqual(min(ist.values()), 1.0)
        self.assertEqual(min(ist, key=ist.get), "Kehlnaht am Steg")
        # «am knappsten ist der gezogene Flansch an seinen Schraubenlöchern»
        ist = urteile(daten, gestossen)
        self.assertGreaterEqual(min(ist.values()), 1.0)
        self.assertEqual(min(ist, key=ist.get), "Zug im Flansch am Stoss")
        # «am knappsten ist das Gewinde»; über mehr als 70 % der Höhe reisst das Holz nicht auf.
        self.assertEqual(staende(daten, neben)["Querzug im Holz"], "ohne")
        ist = {n: g for n, g in urteile(daten, neben).items() if g == g}
        self.assertEqual(min(ist, key=ist.get), "Gewinde im Holz")
        self.assertGreaterEqual(min(ist.values()), 1.0)
        # «am knappsten reissen die Blöcke mit den Nägeln aus»
        ist = {n: g for n, g in urteile(daten, genagelt).items() if g == g}
        self.assertEqual(min(ist, key=ist.get), "Holz im Anschluss")
        self.assertGreaterEqual(min(ist.values()), 1.0)
        # «der Druck geht durch die Fuge»
        self.assertEqual(set(staende(daten, kontakt).values()), {"erfuellt"})
        self.assertAlmostEqual(urteile(daten, kontakt)["Kontakt in der Fuge"], 3.30, delta=0.01)
        # «dort ist er am knappsten»
        self.assertEqual(set(staende(daten, ende).values()), {"erfuellt"})
        ist = urteile(daten, ende)
        self.assertEqual(min(ist, key=ist.get), "Querkraft an der Ausklinkung")
        # «am knappsten ist die Stirn des Einschnitts»
        self.assertEqual(set(staende(daten, strebe).values()), {"erfuellt"})
        ist = urteile(daten, strebe)
        self.assertEqual(min(ist, key=ist.get), "Druck am Versatz")
        # «am knappsten ist die Länge der Anker im Beton»
        self.assertEqual(set(staende(daten, mast).values()), {"erfuellt"})
        ist = urteile(daten, mast)
        self.assertEqual(min(ist, key=ist.get), "Anker auf Zug")
        # «am knappsten ist die Länge der Stäbe»
        self.assertEqual(set(staende(daten, wand).values()), {"erfuellt"})
        ist = urteile(daten, wand)
        self.assertEqual(min(ist, key=ist.get), "Länge der Stäbe")
        # «am knappsten ist der Schuh, wenn der Wind abhebt»
        self.assertEqual(set(staende(daten, pfosten).values()), {"erfuellt"})
        ist = urteile(daten, pfosten)
        self.assertEqual(min(ist, key=ist.get), "Querkraft und Abheben am Holz")
        # «Am knappsten ist der Druck unter der Platte»
        self.assertEqual(set(staende(daten, fuss).values()), {"erfuellt"})
        ist = urteile(daten, fuss)
        self.assertEqual(min(ist, key=ist.get), "Druck unter der Fussplatte")
        # «Am knappsten sind die Schrauben»
        self.assertEqual(set(staende(daten, rahmen).values()), {"erfuellt"})
        ist = urteile(daten, rahmen)
        self.assertEqual(min(ist, key=ist.get), "Abscheren der Schrauben")
        # «Am knappsten sind die Nägel»
        self.assertEqual(set(staende(daten, laschen).values()), {"erfuellt", "ohne"})
        ist = {n: g for n, g in urteile(daten, laschen).items() if g == g}
        self.assertEqual(min(ist, key=ist.get), "Nägel im Holz")
        # «… bleibt der Schuh», alles andere wirkt nicht
        self.assertEqual({n for n, s in staende(daten, schuh).items() if s != "ohne"},
                         {"Formteil nach Datenblatt"})
        self.assertGreaterEqual(urteile(daten, schuh)["Formteil nach Datenblatt"], 1.0)
        # «Am knappsten sind die Winkel»
        ist = urteile(daten, dach)
        self.assertEqual(set(staende(daten, dach).values()), {"erfuellt"})
        self.assertEqual(min(ist, key=ist.get), "Formteil nach Datenblatt")
        # «am knappsten ist der Druck unter der Lagerplatte»
        self.assertEqual(set(staende(daten, auf_wand).values()), {"erfuellt"})
        ist = urteile(daten, auf_wand)
        self.assertEqual(min(ist, key=ist.get), "Druck unter der Lagerplatte")
        # «am knappsten sind die Stäbe des Zugbands in der Konsole»
        self.assertEqual(set(staende(daten, konsole).values()), {"erfuellt"})
        ist = urteile(daten, konsole)
        self.assertEqual(min(ist, key=ist.get), "Verankerung des Zugbands")
        # «am knappsten sind wieder die Stäbe der Nase, vorn am Lager»
        self.assertEqual(set(staende(daten, nase).values()), {"erfuellt"})
        ist = urteile(daten, nase)
        self.assertEqual(min(ist, key=ist.get), "Verankerung des Zugbands")
        # «am knappsten ist der Beton, mit Zug und Schub zusammen»
        self.assertEqual(set(staende(daten, an_wand).values()), {"erfuellt"})
        ist = urteile(daten, an_wand)
        self.assertEqual(min(ist, key=ist.get), "Beton auf Zug und Schub")
        # «am knappsten ist, wie tief sie steckt»
        self.assertEqual(set(staende(daten, im_koecher).values()), {"erfuellt"})
        ist = urteile(daten, im_koecher)
        self.assertEqual(min(ist, key=ist.get), "Tiefe der Stütze im Köcher")
        # «am knappsten ist ihr Steg, auf den beide drücken»
        self.assertEqual(set(staende(daten, beide).values()), {"erfuellt"})
        ist = urteile(daten, beide)
        self.assertEqual(min(ist, key=ist.get), "Druck von beiden Seiten")
        # «am knappsten sind die Nähte am Rohr»
        self.assertEqual(set(staende(daten, rohr).values()), {"erfuellt", "ohne"})
        ist = {n: g for n, g in urteile(daten, rohr).items() if g == g}
        self.assertEqual(min(ist, key=ist.get), "Nähte am Rohr")
        # «Der Knoten sagt, was in der Stütze bleibt, und der Fuss nimmt es von ihm -- beide grün»
        for teil in (strebe_unten, ueber_dem_fuss, fuss_mit_strebe):
            self.assertLessEqual(set(staende(daten, teil).values()), {"erfuellt", "ohne"})
        self.assertGreater(urteile(daten, fuss_mit_strebe)["Druck unter dem Flansch"], 1.0)
        # «am knappsten sind die Schrauben der oberen»
        self.assertEqual(set(staende(daten, frei).values()), {"erfuellt"})
        ist = urteile(daten, frei)
        self.assertEqual(min(ist, key=ist.get), "Schrauben")

    def test_das_pruefprojekt(self):
        """Erfüllt, erfüllt mit Zug, offen unter Druck, zu schwach -- und eines, das nicht rechnet."""
        p = pruefprojekt()
        daten = gerechnet(p)
        je = {v.name: set(staende(daten, v).values()) for v in p.verbindungen}
        self.assertEqual(je["Nebenträger am Hauptträger"], {"erfuellt"})
        self.assertIn("verfehlt", je["Trägerstoss, Laschen aussen und innen"])
        self.assertEqual(je["Trägerstoss, nur die Flansche tragen M"], {"erfuellt", "verfehlt"})
        self.assertEqual(je["Trägerstoss, zu hohe Laschen"], set())
        self.assertIn("verfehlt", je["Stützenstoss, Druck durch die Laschen"])
        self.assertEqual(je["Stützenstoss mit viel Druck"], {"erfuellt", "verfehlt"})
        self.assertEqual(je["Träger mit Zug"], {"erfuellt"})
        self.assertEqual(je["Kreuzung mit fünf Anschlüssen"], {"erfuellt"})
        self.assertEqual(je["Stützenkopf mit Strebe"], {"erfuellt", "ohne"})
        self.assertEqual(je["Zu dünne Stütze"], {"erfuellt", "verfehlt"})
        self.assertEqual(je["Zwei am selben Ort"], set())
        self.assertEqual(je["Noch ohne Verbindung"], set())
        self.assertEqual(je["Rundrohr am Knotenblech"], {"erfuellt", "ohne"})
        self.assertEqual(je["Rundrohr mit kürzeren Nähten"], {"erfuellt", "ohne"})
        self.assertEqual(je["Flaches Rohr am Knotenblech"], {"erfuellt", "ohne"})
        self.assertEqual(je["Rohr unter Druck"], {"erfuellt", "ohne"})
        self.assertEqual(je["Zu kurze Nähte am Rohr"], {"erfuellt", "offen", "ohne", "verfehlt"})
        self.assertEqual(je["Rohr zu nah an der Naht"], set())
        self.assertEqual(je["Zwei Streben über dem Fuss"], {"erfuellt", "ohne"})
        self.assertEqual(je["Fuss mit zwei Streben"], {"erfuellt"})
        for name in ("Gelenkiger Fuss mit Streben", "Andere Stütze als am Knoten", "Blech in der Fussplatte"):
            self.assertEqual(je[name], set())
        self.assertEqual(je["Fuss unter einem leeren Knoten"], {"erfuellt", "ohne"})
        self.assertEqual(je["Schräger Träger an der Stütze"], {"erfuellt", "offen"})
        for name in ("Fahne am Rechteckrohr", "Fahne am Steg", "Blech auf dem Flansch",
                     "Blech unter Druck auf dem Flansch"):
            self.assertEqual(je[name], {"erfuellt", "ohne"})
        self.assertEqual(je["Lasche längs geschweisst"], {"erfuellt"})
        self.assertEqual(je["Träger rundum geschweisst"], {"erfuellt", "offen", "ohne"})
        self.assertEqual(je["Strebe mit zwei Wegen"], {"offen"})
        for name in ("Strebe ohne Fuge", "Strebe zu nah am Rand"):
            self.assertEqual(je[name], set())
        self.assertEqual(je["Träger unter Druck"], {"erfuellt", "offen"})
        self.assertIn("verfehlt", je["Zu schwacher Anschluss"])
        self.assertEqual(je["Zu nah am Rand"], set())
        self.assertEqual(je["Balken am Schlitzblech"], {"erfuellt", "ohne"})
        self.assertEqual(je["Balken ohne Verstärkung"], {"erfuellt", "offen"})
        self.assertEqual(je["Balken mit Verstärkung"], {"erfuellt"})
        self.assertIn("offen", je["Ungleiche Teilung"])
        self.assertIn("verfehlt", je["Zu wenige Stabdübel"])
        self.assertEqual(je["Zu nah am Hirnholz"], set())
        self.assertEqual(je["Balken zwischen zwei Blechen"], {"erfuellt", "ohne"})
        self.assertEqual(je["Balken mit Bolzen im Freien"], {"erfuellt"})
        self.assertIn("verfehlt", je["Zu schmales Holz"])
        self.assertEqual(je["Stütze am Ende der Schwelle"], {"verfehlt"})
        self.assertEqual(je["Schwelle, die sich eindrücken darf"], {"erfuellt"})
        self.assertEqual(je["Träger auf einer Stütze"], {"erfuellt"})
        self.assertEqual(je["Verstärkte Ausklinkung"], {"erfuellt"})
        self.assertEqual(je["Zu tiefe Ausklinkung"], {"erfuellt", "offen"})
        self.assertEqual(je["Doppelter Versatz"], {"offen"})
        self.assertEqual(je["Zu kurzes Vorholz"], {"erfuellt", "verfehlt"})
        self.assertEqual(je["Zu tiefer Versatz"], set())
        self.assertEqual(je["Schräge Schrauben nach Norm"], {"erfuellt", "offen", "ohne"})
        self.assertIn("verfehlt", je["Schrauben nur auf Zug"])
        self.assertEqual(je["Kurze Schrauben im hohen Träger"], {"erfuellt", "offen"})
        self.assertEqual(je["Verstärkter hoher Träger"], {"erfuellt"})
        self.assertEqual(je["Gewinde zu nah am Hirnholz"], set())
        self.assertEqual(je["Balken mit Lochblechen"], {"erfuellt", "ohne"})
        self.assertEqual(je["Eiche ohne Vorbohrung"], {"erfuellt", "ohne", "verfehlt"})
        self.assertEqual(je["Eiche, vorgebohrt"], {"erfuellt", "ohne"})
        self.assertEqual(je["Kurze Nägel"], {"erfuellt", "ohne"})
        for name in ("Genagelter Balkenstoss", "Eiche mit Rillennägeln", "Dünne Laschen"):
            self.assertEqual(je[name], {"erfuellt", "ohne"})
        self.assertEqual(je["Laschen zu dünn für die Nägel"], set())
        self.assertEqual(je["Schuh mit Wind"], {"erfuellt"})
        self.assertEqual(je["Niedriger Schuh"], {"erfuellt", "offen", "ohne"})
        self.assertEqual(je["Niedriger Schuh, verstärkt"], {"erfuellt", "ohne"})
        self.assertEqual(je["Schuh ohne Datenblatt"], {"offen", "ohne"})
        self.assertEqual(je["Nebenträger zu tief"], set())
        self.assertEqual(je["Balken auf Eiche"], {"erfuellt"})
        self.assertEqual(je["Ein einzelner Winkel"], {"erfuellt", "offen", "ohne"})
        self.assertEqual(je["Winkel ohne Halt längs"], {"erfuellt", "offen", "ohne"})
        self.assertEqual(je["Zu lange Nägel"], set())
        self.assertIn("offen", je["Stützenfuss mit Knagge"])
        self.assertEqual(je["Stützenfuss über Kontakt"], {"erfuellt"})
        self.assertEqual(je["Zu dünne Fussplatte"], {"verfehlt"})
        self.assertIn("offen", je["Stützenfuss mit Zug"])
        self.assertEqual(je["Zu kleine Fussplatte"], set())
        self.assertEqual(je["Einspannung mit Knagge"], {"erfuellt"})
        self.assertEqual(je["Einspannung mit Ankerschrauben"], {"erfuellt", "offen"})
        self.assertIn("verfehlt", je["Zu dünne Platte und zu kurze Anker"])
        self.assertEqual(je["Kein Platz für die Anker"], set())
        self.assertEqual(je["Schwerer Träger auf der Wand"], {"erfuellt", "offen", "verfehlt"})
        self.assertEqual(je["Kleine Lagerplatte am Rand"], {"ohne", "verfehlt"})
        self.assertEqual(je["Lagerplatte über der Wand"], set())
        self.assertEqual(je["Hohe Konsole, gerade Stäbe"], {"erfuellt", "offen"})
        self.assertEqual(je["Zu schwache Konsole"], {"offen", "verfehlt"})
        self.assertEqual(je["Zu niedrige Konsole"], {"erfuellt", "verfehlt"})
        self.assertEqual(je["Last vor der Konsole"], set())
        self.assertEqual(je["Hoher Träger, gerade Stäbe"], {"erfuellt", "offen", "verfehlt"})
        self.assertIn("verfehlt", je["Zu schwache Nase"])
        self.assertIn("offen", je["Zu lange Nase"])
        self.assertEqual(je["Zugband endet in den Bügeln"], set())
        self.assertEqual(je["Grosse Ankerplatte"], {"erfuellt", "offen"})
        self.assertEqual(je["Ankerplatte in der Stütze"], {"erfuellt", "verfehlt"})
        self.assertEqual(je["Köpfe am Rand"], {"erfuellt", "offen", "verfehlt"})
        self.assertEqual(je["Zu weit vor der Platte"], {"offen", "verfehlt"})
        self.assertEqual(je["Bolzen durch die Wand"], set())
        self.assertEqual(je["Köcher mit rauen Flächen"], {"erfuellt", "offen", "ohne", "verfehlt"})
        self.assertEqual(je["Zu knapper Köcher"], {"erfuellt", "verfehlt"})
        self.assertEqual(je["Zu dünne Wände"], set())
        self.assertEqual(je["Stirnplatte am Hauptträger"], {"erfuellt", "offen"})
        self.assertEqual(je["Stirnplatte mit Zug"], {"erfuellt", "offen"})
        self.assertEqual(je["Zu dünne Stirnplatte"], {"verfehlt"})
        self.assertEqual(je["Kein Platz für die Muttern"], set())
        self.assertEqual(je["Oben ausgeklinkt"], {"erfuellt"})
        self.assertEqual(je["Beidseits ausgeklinkt"], {"erfuellt"})
        self.assertEqual(je["Ausklinkung zu kurz"], set())
        self.assertEqual(je["Nebenträger an zwei Winkeln"], {"erfuellt", "offen"})
        self.assertEqual(je["Zu schwacher Winkel"], {"verfehlt"})
        self.assertEqual(je["Muttern auf der Ausrundung"], set())
        self.assertEqual(je["Zwei Winkel am Knotenblech"], {"erfuellt", "ohne"})
        self.assertIn("offen", je["Winkel unter Druck"])
        self.assertEqual(je["Flachstahl am Knotenblech"], {"erfuellt", "ohne"})
        self.assertIn("verfehlt", je["Zu wenige Schrauben"])
        self.assertEqual(je["Stab stösst an die Naht"], set())
        self.assertEqual([falsch for _, falsch in unfertig(p).values()], [True] * 28)


if __name__ == "__main__":
    unittest.main()
