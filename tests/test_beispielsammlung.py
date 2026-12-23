"""
Die Beispiele der Sandbox (``beispielsammlung.py``): je App einige, die
zusammen fast alles zeigen, was sie kann.

Ein Beispiel lädt in die Sandbox seiner App, und was es braucht -- den
Querschnitt eines Riegels, den Kern eines Gebäudes -- in die Sandbox der App,
in die es gehört. Ein fehlendes Material kommt ins Projekt, ein vorhandenes
nimmt es mit. Geladen rechnet es genau wie in seiner Quelle.
"""

import copy
import json
import unittest

from opencivil.konsole.sitzung import Sitzung
from opencivil.projekt import Projekt, ProjektFehler
from opencivil.projekt.beispiele_einfach import SKRIPTE
from opencivil.projekt.beispielsammlung import SAMMLUNG, _teile, angebot, laden
from opencivil.projekt.projekt import APPLISTEN, SANDBOX
from opencivil.web import dienst


def mit_sandboxen():
    """Ein neues Projekt, wie die Seite es zeigt: mit allen Sandboxen."""
    projekt = Projekt.neu()
    projekt.sandboxen_anlegen()
    return projekt


#: Die Apps ohne Nachweise, wie ``nachweise: false`` in arten.js: ihr
#: Ergebnis steht in der Zeichnung.
OHNE_NACHWEISE = ("balkensysteme", "balkensysteme3d", "balkensysteme_analytisch", "decken",
                  "fachwerkmodelle", "erddruecke", "schnee_wind")

#: Was mit Absicht nichts rechnet: es zeigt, was noch fehlt.
NICHTS_ZU_RECHNEN = ("Kern ohne Querschnitt", "Zu nah am Rand", "Zu nah am Hirnholz",
                     "Zu kleine Fussplatte", "Stab stösst an die Naht",
                     "Kein Platz für die Muttern", "Ausklinkung zu kurz",
                     "Muttern auf der Ausrundung")

#: Was am längsten rechnet, vergleicht je eine eigene Datei, damit sich die
#: Tests auf die Kerne verteilen (tests.alle): die Querschnittsanalysen
#: test_beispielsammlung_analysen.py, die Balkensysteme
#: test_beispielsammlung_systeme.py.
LANGE = ("querschnittsanalysen", "balkensysteme", "balkensysteme3d")


def gerechnet(projekt):
    """
    Je Kennung eines Eintrags, was die Seite von ihm zeigt: seine Urteile und
    seine Zeichnung. Verglichen wird die Zeichnung nur, wo eine App keine
    Nachweise führt: sonst nennt sie, was der Eintrag nimmt, beim Namen --
    den Kern eines Gebäudes etwa, und der heisst geladen «Sandbox».
    """
    antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
    assert antwort.status == 200, antwort.daten
    urteile = {}
    for u in antwort.daten["urteile"]:
        urteile.setdefault(u["raum"].split(".")[1], []).append(
            (u["name"], u["erfuellungsgrad"], u["stand"], u["begruendung"]))
    return urteile, antwort.daten["zeichendaten"]


def nur(quelle, teile):
    """
    Die Quelle mit allen Materialien, aber nur mit den Einträgen eines
    Beispiels: die rechnen wie dort, und das Ganze rechnet schneller --
    «Jeder Nachweis einmal» braucht sonst eine halbe Minute.
    """
    return Projekt(name=quelle.name, materialien=copy.deepcopy(quelle.materialien),
                   **{app: [copy.deepcopy(e)] for app, e in teile.items()})


def mit_namen(zeichnung, projekt):
    """
    Die Zeichnung, ihre Materialien beim Namen -- geladen haben sie andere
    Kennungen. Ein Balkensystem analytisch hat keine. Eine Last aus Schnee
    und Wind und die Höhe für die ψ des Schnees ohne den Namen ihres
    Gebäudes: geladen heisst es «Sandbox».
    """
    if "materialien" not in zeichnung:
        return zeichnung
    namen = {m.kennung: m.anzeigename for m in projekt.materialien}
    lasten = [{**last, "name": last["name"].partition(" – ")[2]}
              for last in zeichnung.get("aus_schnee_wind", ())]
    automatik = zeichnung.get("automatik")
    if automatik:
        automatik = {**automatik, "lastfaelle": {
            k: lf["text"].partition(" aus «")[0] for k, lf in automatik["lastfaelle"].items()}}
    return {**zeichnung, "materialien": [namen[k] for k in zeichnung["materialien"]],
            "aus_schnee_wind": lasten, "automatik": automatik}


def wie_in_der_quelle(test, listen):
    """
    Lädt jedes Beispiel der Apps ``listen`` in ein neues Projekt und prüft,
    dass es für sich und für was es mitbringt dasselbe rechnet wie in seiner
    Quelle -- auch wo seine Materialien und Bauteile dort andere Kennungen
    haben. Wo eine App keine Nachweise führt, etwa das Balkensystem, steht
    das Ergebnis in ihrer Zeichnung.

    Und dass nicht aufgeht und grau bleibt, was das Beispiel nennt
    (``verfehlt``, ``grau``), und nur das: kippt ein Urteil, ändern sich
    Quelle und Sandbox gemeinsam, und nur dieser Vergleich merkt, dass die
    Beschreibung nicht mehr stimmt.
    """
    for liste in listen:
        for b in SAMMLUNG[liste]:
            with test.subTest(liste=liste, titel=b.titel):
                teile = _teile(b, liste)
                quelle = nur(b.quelle(), teile)
                urteile_soll, zeichnungen_soll = gerechnet(quelle)
                projekt = Projekt.neu()
                geladen = laden(projekt, liste, b.titel)
                urteile_ist, zeichnungen_ist = gerechnet(projekt)
                test.assertEqual(list(teile), list(geladen.sandboxen))
                test.assertTrue(urteile_soll.get(teile[liste].kennung) or liste in OHNE_NACHWEISE
                                or b.titel in NICHTS_ZU_RECHNEN, "nichts zu vergleichen")
                for app, eintrag in teile.items():
                    alt, neu = eintrag.kennung, geladen.sandboxen[app].kennung
                    test.assertEqual(urteile_ist.get(neu, []), urteile_soll.get(alt, []))
                    if app in OHNE_NACHWEISE:
                        test.assertEqual(mit_namen(zeichnungen_ist[neu], projekt),
                                         mit_namen(zeichnungen_soll[alt], quelle))
                eigene = urteile_ist.get(geladen.sandboxen[liste].kennung, [])
                test.assertEqual(sorted(name for name, _, stand, _ in eigene if stand == "verfehlt"),
                                 sorted(b.verfehlt), "was nicht aufgeht")
                test.assertEqual(sorted(name for name, _, stand, _ in eigene if stand == "offen"),
                                 sorted(b.grau), "was grau bleibt")


class TestAngebot(unittest.TestCase):
    def test_jede_app_mit_sandbox_hat_beispiele(self):
        self.assertEqual(set(SAMMLUNG), set(APPLISTEN))
        for liste, beispiele in SAMMLUNG.items():
            with self.subTest(liste=liste):
                self.assertGreaterEqual(len(beispiele), 2)
                titel = [b.titel for b in beispiele]
                self.assertEqual(len(titel), len(set(titel)), "ein Titel doppelt")

    def test_jedes_sagt_was_es_zeigt(self):
        for liste, beispiele in SAMMLUNG.items():
            for b in beispiele:
                with self.subTest(liste=liste, titel=b.titel):
                    self.assertGreater(len(b.beschreibung), 60)
                    self.assertNotIn("--", b.beschreibung)
                    self.assertNotIn("  ", b.beschreibung)
                    self.assertTrue(b.beschreibung.endswith("."))

    def test_sagt_was_es_mit_fuellt(self):
        """Bevor man lädt: welche Sandboxen anderer Apps das Beispiel mit füllt."""
        dazu = {b["titel"]: b["dazu"] for b in angebot("querschnittsanalysen")}
        self.assertEqual(dazu["Kastenträger"], ["querschnitte", "balkensysteme3d"])
        self.assertEqual(dazu["Stahlträger"], [])
        dazu = {b["titel"]: b["dazu"] for b in angebot("erdbeben")}
        self.assertEqual(dazu["Wohnhaus"], ["querschnittsanalysen"])

    def test_nicht_fuer_die_materialien(self):
        with self.assertRaisesRegex(ProjektFehler, "ausser den Materialien"):
            angebot("materialien")


class TestLaden(unittest.TestCase):
    def test_an_den_platz_der_sandbox(self):
        """Kennung, Name und Platz bleiben; die Beschreibung sagt, was es zeigt."""
        projekt = mit_sandboxen()
        vorher = {liste: [e.kennung for e in getattr(projekt, liste)] for liste in APPLISTEN}
        geladen = laden(projekt, "querschnittsanalysen", "Kastenträger")
        self.assertEqual(list(geladen.sandboxen),
                         ["querschnittsanalysen", "querschnitte", "balkensysteme3d"])
        for liste, sandbox in geladen.sandboxen.items():
            with self.subTest(liste=liste):
                self.assertEqual([e.kennung for e in getattr(projekt, liste)], vorher[liste])
                self.assertIs(getattr(projekt, liste)[0], sandbox)
                self.assertEqual((sandbox.kennung, sandbox.name),
                                 (projekt.sandboxen[liste], SANDBOX))
        kasten = geladen.sandboxen["querschnittsanalysen"]
        beschreibung = next(b.beschreibung for b in SAMMLUNG["querschnittsanalysen"]
                            if b.titel == "Kastenträger")
        self.assertEqual(kasten.beschreibung, beschreibung)
        self.assertIn("«Kastenträger»", geladen.sandboxen["balkensysteme3d"].beschreibung)
        projekt.pruefen()

    def test_verweise_zeigen_auf_die_sandboxen(self):
        """Das Balkensystem nimmt die Analyse in ihrer Sandbox, nicht die der Quelle."""
        projekt = mit_sandboxen()
        geladen = laden(projekt, "balkensysteme", "Rahmen")
        self.assertEqual(projekt.bezuege_von(geladen.sandboxen["balkensysteme"].kennung),
                         [projekt.sandboxen["querschnittsanalysen"]])

    def test_ein_fehlendes_material_kommt_dazu_ein_vorhandenes_nicht(self):
        projekt = mit_sandboxen()
        vorher = len(projekt.materialien)
        geladen = laden(projekt, "querschnitte", "Geschossdecke")
        self.assertEqual([m.anzeigename for m in geladen.materialien], ["C30/37"])
        self.assertEqual(len(projekt.materialien), vorher + 1)
        c30 = geladen.materialien[0].kennung
        self.assertEqual(geladen.sandboxen["querschnitte"].beton, c30)
        # Noch einmal: dasselbe C30/37 genügt, und B500B hatte das Projekt schon.
        zweites = laden(projekt, "querschnitte", "Geschossdecke")
        self.assertEqual(zweites.materialien, [])
        self.assertEqual(zweites.sandboxen["querschnitte"].beton, c30)
        self.assertEqual(len(projekt.materialien), vorher + 1)

    def test_ein_anderes_material_mit_demselben_namen(self):
        """Welches gemeint wäre, lässt sich nicht sagen: die Meldung sagt, was zu tun ist."""
        projekt = mit_sandboxen()
        laden(projekt, "querschnitte", "Geschossdecke")
        c30 = next(m for m in projekt.materialien if m.anzeigename == "C30/37")
        c30.eigenstaendig, c30.name, c30.abweichungen = True, "C30/37", {"f_ck": 31.0}
        with self.assertRaisesRegex(ProjektFehler, "Umbenennen, dann geht es"):
            laden(projekt, "querschnitte", "Geschossdecke")

    def test_eine_fehlende_sandbox_entsteht(self):
        projekt = Projekt.neu()
        geladen = laden(projekt, "erdbeben", "Wohnhaus")
        self.assertEqual(set(projekt.sandboxen), {"erdbeben", "querschnittsanalysen"})
        self.assertIs(projekt.erdbeben[0], geladen.sandboxen["erdbeben"])

    def test_ein_unbekanntes(self):
        with self.assertRaisesRegex(ProjektFehler, "«Gibt es nicht»"):
            laden(mit_sandboxen(), "querschnitte", "Gibt es nicht")

    def test_ueber_den_dienst(self):
        projekt = mit_sandboxen()
        antwort = dienst.bearbeite("sandboxbeispiel_laden", {
            "projekt": projekt.als_dict(), "liste": "erdbeben", "beispiel": "Turm"})
        self.assertEqual(antwort.status, 200, antwort.daten)
        daten = antwort.daten
        self.assertEqual((set(daten["sandboxen"]), daten["materialien"], daten["kennung"]),
                         ({"erdbeben", "querschnittsanalysen"}, ["C30/37"],
                          projekt.sandboxen["erdbeben"]))
        # Das Projekt danach, ganz: mit dem neuen Beton und dem Zähler seiner Kennung.
        danach = Projekt.aus_dict(daten["projekt"])
        beton = danach.materialien[-1]
        self.assertEqual((beton.anzeigename, f"b{danach.vergeben['b']}"),
                         ("C30/37", beton.kennung))
        angebot_ = dienst.bearbeite("sandboxbeispiele", {"liste": "skripte"})
        self.assertEqual([b["titel"] for b in angebot_.daten["beispiele"]],
                         [name for name, _ in SKRIPTE])
        falsch = dienst.bearbeite("sandboxbeispiele", {"liste": "materialien"})
        self.assertEqual(falsch.status, 400)


class TestRechnetWieDieQuelle(unittest.TestCase):
    def test_die_uebrigen_apps(self):
        """Alle ausser den langen (``LANGE``) und den Skripten -- die rechnen hier nichts."""
        wie_in_der_quelle(self, [liste for liste in SAMMLUNG
                                 if liste not in LANGE and liste != "skripte"])


class TestWasDieEinfachenSagen(unittest.TestCase):
    """
    Was die Beschreibungen der einfachen Beispiele (``beispiele_einfach.py``)
    versprechen -- sie stehen in keinem Schnappschuss.
    """

    def rechnen(self, liste, titel, aendern=lambda eintrag: None):
        projekt = Projekt.neu()
        sandbox = laden(projekt, liste, titel).sandboxen[liste]
        aendern(sandbox)
        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        self.assertEqual(antwort.status, 200, antwort.daten)
        urteile = {u["name"]: u["stand"] for u in antwort.daten["urteile"]}
        return urteile, json.dumps(antwort.daten["zeichendaten"][sandbox.kennung],
                                   ensure_ascii=False)

    def test_stuetzenkopf(self):
        """Mit dem Kopf hält die Platte ohne Durchstanzbewehrung, ohne ihn braucht sie welche."""
        mit, _ = self.rechnen("durchstanzstellen", "Stützenkopf")
        self.assertEqual(mit, {"Durchstanzen – ohne Durchstanzbewehrung": "erfuellt",
                               "Durchstanzen – an der Stufe von Bereich B1": "erfuellt"})
        ohne, _ = self.rechnen("durchstanzstellen", "Stützenkopf",
                               lambda kopf: kopf.plattenbereiche.clear())
        self.assertIn("Durchstanzen – mit Durchstanzbewehrung", ohne)

    def test_turm(self):
        """In y gilt das Ersatzkraftverfahren nicht mehr; ein Hinweis nennt die Achsen."""
        urteile, zeichnung = self.rechnen("erdbeben", "Turm")
        self.assertEqual(urteile, {"Ersatzkraftverfahren – Richtung x": "erfuellt",
                                   "Ersatzkraftverfahren – Richtung y": "verfehlt"})
        self.assertIn("keine Hauptachsen", zeichnung)


class TestWasDasLehrbuchSagt(unittest.TestCase):
    """
    Was die Beschreibungen der Balkensysteme analytisch aus dem Lehrbuch
    (``beispiele_einfach.py``) versprechen, an der Zusammenfassung der Seite:
    je Stab und Grösse die Extremwerte, als LaTeX.
    """

    def fall(self, titel):
        projekt = Projekt.neu()
        sandbox = laden(projekt, "balkensysteme_analytisch", titel).sandboxen[
            "balkensysteme_analytisch"]
        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        self.assertEqual(antwort.status, 200, antwort.daten)
        (fall,) = antwort.daten["zeichendaten"][sandbox.kennung]["uebersicht"]["faelle"]
        return fall

    def werte(self, fall, stab, groesse):
        return [(w["art"], w["wert"], w["stellen"]) for w in fall["staebe"][stab][groesse]["werte"]]

    def lagerkraefte(self, fall, richtung="R_z"):
        return [k[richtung] for k in fall["lagerkraefte"]]

    def test_einfacher_balken(self):
        fall = self.fall("Einfacher Balken")
        self.assertIn(("groesst", r"\frac{qL^{2}}{8}", [r"\frac{L}{2}"]), self.werte(fall, "L1", "M"))
        self.assertIn(("kleinst", r"-\frac{5qL^{4}}{384EI}", [r"\frac{L}{2}"]),
                      self.werte(fall, "L1", "uz"))
        self.assertEqual(self.lagerkraefte(fall), [r"\frac{qL}{2}"] * 2)

    def test_zweifeldtraeger(self):
        fall = self.fall("Zweifeldträger")
        self.assertEqual(self.werte(fall, "L1", "M"),
                         [("groesst", r"\frac{9qL^{2}}{128}", [r"\frac{3L}{8}"]),
                          ("kleinst", r"-\frac{qL^{2}}{8}", ["L"])])
        self.assertIn(("groesst", r"\frac{9qL^{2}}{128}", [r"\frac{5L}{8}"]), self.werte(fall, "L2", "M"))
        self.assertEqual(self.lagerkraefte(fall),
                         [r"\frac{3qL}{8}", r"\frac{5qL}{4}", r"\frac{3qL}{8}"])

    def test_dreieckslast(self):
        fall = self.fall("Dreieckslast")
        self.assertIn(("groesst", r"\frac{\sqrt{3}\,qL^{2}}{27}", [r"\frac{\sqrt{3}\,L}{3}"]),
                      self.werte(fall, "L1", "M"))
        ((_, _, stellen),) = [w for w in self.werte(fall, "L1", "uz") if w[0] == "kleinst"]
        self.assertEqual(stellen, [r"\approx 0.5193\,\cdot\,L"])

    def test_rahmen_mit_starrem_riegel(self):
        fall = self.fall("Rahmen mit starrem Riegel")
        for stuetze in ("L1", "L3"):
            with self.subTest(stuetze=stuetze):
                self.assertEqual(self.werte(fall, stuetze, "V"), [("ueberall", r"\frac{F}{2}", [])])
                self.assertEqual({w for _, w, _ in self.werte(fall, stuetze, "M")},
                                 {r"\frac{FL}{4}", r"-\frac{FL}{4}"})
        self.assertEqual(self.werte(fall, "L2", "ux"), [("ueberall", r"\frac{FL^{3}}{24EI}", [])])


class TestSkripte(unittest.TestCase):
    """Die Skripte der App «Python» laufen ohne Fehler und sagen, was sie sollen."""

    def ausgabe(self, name):
        code = dict(SKRIPTE)[name]
        lauf = Sitzung().ausfuehren(code, name=name)
        self.assertTrue(lauf.fehlerfrei, lauf.ereignisse)
        return "".join(e["text"] for e in lauf.ereignisse if e["art"] == "ausgabe")

    def test_jedes_laeuft(self):
        for name, _ in SKRIPTE:
            with self.subTest(name=name):
                self.ausgabe(name)

    def test_wie_dick(self):
        self.assertIn("Es reicht ab h = 260 mm.", self.ausgabe("Wie dick muss die Decke sein?"))

    def test_momentenlinie_wie_von_hand(self):
        self.assertIn("M_max = 90.0 kNm, von Hand q·L²/8 = 90.0 kNm",
                      self.ausgabe("Momentenlinie"))


if __name__ == "__main__":
    unittest.main()
