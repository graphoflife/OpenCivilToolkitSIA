"""Tests für die JSON-Schnittstelle: was die Oberfläche zu sehen bekommt."""

import json
import unittest

from opencivil.core.einheiten import EINHEITSLOS, Groesse
from opencivil.projekt import GebrauchsfallEintrag, Projekt
from opencivil.web import dienst, katalogdaten, loesungsdaten, umschlag
from tests.karten import block, grad, karte, saetze, zeilen


class TestUrteilsraum(unittest.TestCase):
    """
    Jedes Urteil trägt den Namensraum seines Nachweises.

    Ohne ihn musste die Oberfläche aus dem Anzeigetext zurückschliessen, zu
    welcher Platte ein Urteil gehört -- und packte bei zwei Platten mit
    denselben Tragrichtungen alle Nachweise in dieselbe Tabelle.
    """

    def zweiplattenprojekt(self) -> Projekt:
        projekt = Projekt.beispiel()
        # Nur Platten: um sie geht es hier. Der Unterzug des Beispiels hat
        # seinen eigenen Namensraum und zählte sonst bei keiner mit -- und der
        # Rahmen, der seinen Querschnitt nimmt, geht mit ihm. Das Fundament
        # ebenso, mit seiner Setzung, der Pfahl, die Stützmauer und die Verbindung.
        projekt.querschnittsanalysen = []
        projekt.balkensysteme = []
        projekt.grundbrueche = []
        projekt.setzungen = []
        projekt.pfaehle = []
        projekt.stuetzmauern = []
        projekt.verbindungen = []
        zweite = Projekt.aus_dict(json.loads(json.dumps(projekt.als_dict()))).querschnitt("q1")
        zweite.kennung, zweite.name = "q2", "Decke über 1. OG"
        projekt.querschnitte.append(zweite)
        return projekt

    def test_zwei_platten_teilen_ihre_urteile_nicht(self):
        aufbau = self.zweiplattenprojekt().aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())

        je_platte = {"querschnitt.q1": [], "querschnitt.q2": []}
        for urteil in loesung.urteile:
            passend = [ns for ns in je_platte if urteil.raum.startswith(f"{ns}.")]
            self.assertEqual(len(passend), 1, f"'{urteil.name}' gehört zu {passend}")
            je_platte[passend[0]].append(urteil.name)

        # Beide Platten sind gleich bewehrt, also fällt für beide gleich viel
        # an -- gefragt ist hier nur, dass nichts vermischt wird.
        self.assertEqual(len(je_platte["querschnitt.q1"]),
                         len(je_platte["querschnitt.q2"]))
        self.assertTrue(je_platte["querschnitt.q1"])
        # Und die Namen allein hätten es nicht entschieden -- sie sind gleich.
        self.assertEqual(sorted(je_platte["querschnitt.q1"]),
                         sorted(je_platte["querschnitt.q2"]))

    def test_der_raum_steht_auch_in_der_json_antwort(self):
        antwort = dienst.bearbeite(
            "rechnen", {"projekt": self.zweiplattenprojekt().als_dict()})
        raeume = {u["raum"] for u in antwort.daten["urteile"]}
        self.assertTrue(all(r.startswith("querschnitt.q") for r in raeume), raeume)
        # 2 Platten, je ein M-N-Nachweis in x, die Verformung und die
        # konstruktiven Regeln -- mehr ist im Beispiel nicht eingeschaltet,
        # und die stillen Nachweise stehen nicht in dieser Liste.
        self.assertEqual(len(raeume), 6)


class TestSpannungsnachweisNurWoGefordert(unittest.TestCase):
    """
    Bei normaler Rissanforderung steht in Tabelle 17 ein Strich.

    Die Maske nahm häufige Lastfälle trotzdem entgegen und rechnete sie
    stillschweigend nicht. Welche Anforderung den Nachweis verlangt, sagt
    jetzt der Katalog -- damit die Oberfläche es sagen kann, ohne die Norm
    ein zweites Mal aufzuschreiben.
    """

    def test_der_katalog_sagt_es(self):
        nach_wert = {r["wert"]: r["fliessnachweis"]
                     for r in katalogdaten.katalog()["rissanforderungen"]}
        self.assertEqual(nach_wert,
                         {"normal": False, "erhoeht": True, "hoch": True})

    def test_und_es_stimmt_mit_dem_ueberein_was_gebaut_wird(self):
        from opencivil.projekt import GebrauchsfallEintrag

        for eintrag in katalogdaten.katalog()["rissanforderungen"]:
            projekt = Projekt.beispiel()
            q = projekt.querschnitt("q1")
            q.rissanforderung = eintrag["wert"]
            q.haeufig.faelle = [GebrauchsfallEintrag("Gebrauch", M_Ed=70.0)]
            with self.subTest(anforderung=eintrag["wert"]):
                self.assertEqual(bool(projekt.aufbauen().feld("spannung")),
                                 eintrag["fliessnachweis"])


class TestStilleNachweise(unittest.TestCase):
    """
    Ausgeschaltet heisst still, nicht weg.

    Ein Schalter sagt «interessiert mich gerade nicht» und nicht «gilt nicht».
    Gerechnet wird darum weiter; was nicht aufgeht, steht als Hinweis unter
    der Zusammenfassung -- nicht in der Tabelle und nicht in der Herleitung.
    """

    def platte(self) -> Projekt:
        """
        Zu schwach bewehrt für ihr Rissmoment -- sprödes Versagen fällt durch.

        Die Einwirkung ist klein gehalten, damit die Tragsicherheit aufgeht:
        geprüft wird hier, was ein *stiller* Nachweis auslöst, und ein lauter
        daneben, der ebenfalls durchfällt, würde das verdecken.
        """
        projekt = Projekt.beispiel()
        q = projekt.querschnitt("q1")
        q.h = 600.0
        for k in q.kombinationen:
            k.M_Ed, k.N_Ed, k.V_Ed = 10.0, 0.0, 0.0
        # Beide x-Lagen dünn: geprüft wird der schlechtere Fall, und der soll
        # am sprödem Versagen scheitern und nicht daran, dass eine Lage fehlt.
        for nummer in (1, 2, 3, 4):
            if q.richtung_von(nummer).value != "x":
                continue
            lage = q.lagen[nummer - 1]
            lage.grund.durchmesser, lage.grund.abstand = 6.0, 300.0
            lage.zulage.durchmesser = 0.0
        return projekt

    def antwort(self, projekt: Projekt) -> list:
        return dienst.bearbeite(
            "rechnen", {"projekt": projekt.als_dict()}
        ).daten["zusammenfassungen"]["q1"]

    @staticmethod
    def stille(karten: list, nachweis: str) -> list:
        """Die Saetze ueber still verfehlte ``nachweis`` -- genau diesen, mit seiner Lage."""
        return [s for s in saetze(karten, "nachweise", "still") if s.startswith(f"{nachweis} – ")]

    def test_der_hinweis_steht_unter_der_tabelle(self):
        karten = self.antwort(self.platte())
        # Genau dieser Nachweis: das spröde Versagen unter Zug ist ein anderer.
        stille = self.stille(karten, "Sprödes Versagen")
        self.assertTrue(stille, saetze(karten))
        self.assertEqual(len(stille), 1)          # eine Zeile, nicht zwei
        self.assertLess(grad(stille[0]), 1.0)

    def test_und_nicht_in_der_tabelle(self):
        arten = {z["zellen"][0]["text"] for z in zeilen(self.antwort(self.platte()))}
        self.assertNotIn("Sprödes Versagen", arten)

    def test_und_nicht_in_der_herleitung(self):
        from opencivil.core.protokoll import TitelBlock

        aufbau = self.platte().aufbauen()
        loesung = aufbau.werk.loese(*(z for z in aufbau.alle_nachweisziele()
                                      if z.startswith("querschnitt.")))
        texte = [b.text for b in loesung.protokoll.alle_bloecke()
                 if isinstance(b, TitelBlock)]
        self.assertFalse([t for t in texte if "Sprödes Versagen" in t])

    def test_eingeschaltet_wechselt_er_die_seite(self):
        projekt = self.platte()
        projekt.querschnitt("q1").sproede = True
        karten = self.antwort(projekt)
        self.assertFalse(self.stille(karten, "Sprödes Versagen"))
        arten = {z["zellen"][0]["text"] for z in zeilen(karten)}
        self.assertIn("Sprödes Versagen", arten)

    def test_was_aufgeht_meldet_sich_nicht(self):
        """
        Ein Hinweis zu jedem stillen Nachweis wäre bloss Rauschen -- gemeldet
        wird nur, was nicht aufgeht.
        """
        stille = saetze(self.antwort(Projekt.beispiel()), "nachweise", "still")
        # Die Duktilität geht im Beispiel auf, sie steht also nirgends.
        self.assertFalse([s for s in stille if s.startswith("Duktilität")])
        for satz in stille:
            self.assertLess(grad(satz), 1.0, satz)

    def test_der_grad_spricht_die_sprache_seines_empfaengers(self):
        """
        `\\infty` gehört in die LaTeX-Tabelle, `∞` in den Fliesstext daneben.
        Eine Funktion, die immer LaTeX lieferte, schrieb im Hinweis wörtlich
        «α_eff = \\infty».
        """
        from opencivil.core.nachweis import NachweisUrteil, Stand
        from opencivil.core.einheiten import EINHEITSLOS, Groesse

        unendlich = NachweisUrteil(
            name="Probe", stand=Stand.ERFUELLT,
            erfuellungsgrad=Groesse(float("inf"), EINHEITSLOS))
        self.assertEqual(unendlich.gradtext(latex=True), r"\infty")
        self.assertEqual(unendlich.gradtext(), "∞")

        endlich = NachweisUrteil(
            name="Probe", stand=Stand.ERFUELLT,
            erfuellungsgrad=Groesse(2.345, EINHEITSLOS))
        self.assertEqual(endlich.gradtext(), "2.35")
        self.assertEqual(endlich.gradtext(latex=True), "2.35")

    def test_ein_knapp_verfehlter_grad_liest_sich_nicht_als_eins(self):
        """
        «nicht erfüllt (α_eff = 1.00)» widerspricht sich selbst. Die zweite
        Stelle rundet 0.997 auf eins -- dann kommt eine dritte dazu.
        """
        karten = self.antwort(Projekt.beispiel())
        knapp = self.stille(karten, "Risse: Zwängung Normalkraft")
        self.assertTrue(knapp, saetze(karten))
        for satz in knapp:
            self.assertIn("(α_eff = 0.996)", satz)


class TestApiAbbildung(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """Das Beispiel einmal für alle -- gelesen wird es nur."""
        aufbau = Projekt.beispiel().aufbauen()
        cls.d = loesungsdaten.loesung_dict(aufbau.werk.loese(*aufbau.alle_nachweisziele()), aufbau)

    def test_katalog(self):
        k = katalogdaten.katalog()
        self.assertEqual(len(k["betonsorten"]), 9)
        self.assertEqual(len(k["stahlsorten"]), 5)
        self.assertEqual(len(k["erfuellungsarten"]), 4)
        self.assertEqual(list(k["materialarten"]),
                         ["beton", "betonstahl", "baustahl", "spannstahl", "holz",
                          "profilblech", "fluessigkeit", "mauerwerk", "boden"])
        for art, angaben in k["materialarten"].items():
            with self.subTest(art=art):
                # Ein Boden rechnet nichts aus seinen Zahlen: jeder Kennwert ist eine Eingabe.
                self.assertEqual(any(v["berechnet"] for v in angaben["kennwerte"]), art != "boden")
                self.assertTrue(any(v["aus_sorte"] for v in angaben["kennwerte"]))
        self.assertEqual(k["materialarten"]["baustahl"]["anlegen"],
                         ["S235", "S275", "S355", "S460"])
        self.assertEqual(k["materialarten"]["spannstahl"]["anlegen"][0], "Y1860")
        self.assertEqual(k["materialarten"]["holz"]["anlegen"][0], "C24")
        self.assertEqual(k["materialarten"]["profilblech"]["anlegen"][0], "SE 350 G")
        self.assertEqual(k["materialarten"]["profilblech"]["neu"], "Neuer Profilblechstahl")
        self.assertEqual({a["eigene"] for a in k["materialarten"].values()},
                         {"BE", "S", "ST", "SP", "H", "PB", "FL", "MW", "BO"})
        # Das Wasser ist eine feste Sorte, aber aus keiner Norm, und weiblich.
        wasser = k["materialarten"]["fluessigkeit"]
        self.assertEqual((wasser["neu"], wasser["eigen"], wasser["kein"], wasser["aus_norm"]),
                         ("Neue Flüssigkeit", "Eigene Flüssigkeit", "keine Flüssigkeit", False))
        self.assertTrue(k["materialarten"]["beton"]["aus_norm"])

    def test_werte_tragen_ihre_herkunft(self):
        d = self.d
        f_cd = d["werte"]["beton.b1.f_cd"]
        self.assertEqual(f_cd["quelle"], "berechnet")
        # Die Oberfläche bekommt die lesbare Schreibweise -- sie setzt diese
        # Einheit als blanken Text neben die Zahl, nicht als LaTeX.
        self.assertEqual(f_cd["einheit"], "N/mm²")
        self.assertIn("mathrm", f_cd["latex"])

    def test_protokoll_enthaelt_gleichungen_und_tabellen(self):
        d = self.d
        arten = {b["art"] for b in d["protokoll"]}
        self.assertIn("gleichung", arten)
        self.assertIn("tabelle", arten)

    def test_linie_wird_mitgeliefert(self):
        d = self.d
        linie = d["linien"]["q1.x"]
        # Massgebend die Handrechnung mit ihren Eckpunkten, daneben präzise.
        self.assertTrue(linie["massgebend"]["ecken"])
        self.assertIn("Handrechnung", linie["massgebend"]["beschriftung"])
        self.assertGreater(len(linie["vergleich"]["punkte"]), 100)
        self.assertIn("Präzise ohne Vereinfachung", linie["vergleich"]["beschriftung"])
        self.assertEqual(len(linie["kombinationen"]), 3)
        self.assertIn("art_text", linie["kombinationen"][0])
        # Je Punkt sein Stand; der Satz nur, wo nichts gegeneinander steht.
        self.assertEqual({(k["stand"], k["hinweis"]) for k in linie["kombinationen"]},
                         {("erfuellt", "")})

    def test_eine_kombination_ohne_last_sagt_ihren_satz(self):
        """Im Diagramm wie in der Tabelle -- bis 2026-12-11 dort «erfüllt, ∞»."""
        from opencivil.core.nachweis import OHNE_EINWIRKUNG

        projekt = Projekt.beispiel()
        k = projekt.querschnitte[0].kombinationen[0]
        k.M_Ed = k.N_Ed = 0.0
        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()}).daten
        leer = antwort["linien"]["q1.x"]["kombinationen"][0]
        self.assertEqual((leer["stand"], leer["hinweis"]), ("ohne", OHNE_EINWIRKUNG))

    def test_zuordnung_verbindet_kennung_und_wert_id(self):
        d = self.d
        self.assertEqual(
            d["zuordnung"]["materialien"]["b1"]["kennwerte"]["f_cd"], "beton.b1.f_cd")

    def test_unfertige_stehen_unter_ihrer_liste(self):
        """
        Ein Bauteil, dem noch etwas fehlt, kommt mit Name und Grund unter
        seiner Liste an, wie in der Zuordnung -- die Oberfläche zeigt es an
        seiner Stelle (Benutzer, 2026-11-19), grau: es ist nicht falsch.
        Jede Liste ist da, auch leer.
        """
        p = dienst.bearbeite("beispiel", {}).daten["mappe"]["projekte"][0]
        platte = next(q for q in p["querschnitte"] if q["kennung"] == "q1")
        for lage in platte["lagen"]:
            lage["grund"]["durchmesser"] = lage["zulage"]["durchmesser"] = 0.0
        antwort = dienst.bearbeite("rechnen", {"projekt": p})
        self.assertEqual(antwort.status, 200)
        unfertige = antwort.daten["unfertige"]
        self.assertEqual(unfertige["querschnitte"],
                         {"q1": {"name": "Decke über EG", "grund": "noch keine Bewehrung",
                                 "falsch": False}})
        self.assertNotIn("q1", antwort.daten["zuordnung"]["querschnitte"])
        self.assertEqual(set(unfertige), set(antwort.daten["zuordnung"]))


class TestJsonTauglich(unittest.TestCase):
    """
    json.dumps schreibt fuer unendliche Werte ``Infinity`` -- gueltiges Python,
    aber kein gueltiges JSON. Im Browser scheiterte JSON.parse, und die Antwort
    kam mit Status 200 an: "unlesbare Antwort (200)".
    """

    def test_endlich_ersetzt_unendlich(self):
        roh = {"a": float("inf"), "b": float("-inf"), "c": float("nan"),
               "d": [1.0, float("inf")], "e": {"f": float("nan")}, "g": "text", "h": 3}
        sauber = umschlag.endlich(roh)
        self.assertIsNone(sauber["a"])
        self.assertIsNone(sauber["b"])
        self.assertIsNone(sauber["c"])
        self.assertEqual(sauber["d"], [1.0, None])
        self.assertIsNone(sauber["e"]["f"])
        self.assertEqual(sauber["g"], "text")
        self.assertEqual(sauber["h"], 3)

    def test_moment_konstant_liefert_gueltiges_json(self):
        """Genau der gemeldete Fall: 'Moment konstant' mit N_Ed = 0."""
        projekt = Projekt.beispiel()
        for k in projekt.querschnitte[0].kombinationen:
            k.art = "M_konstant"
            k.N_Ed = 0.0
        # Über bearbeite_json, also über genau den Weg, den der Browser nimmt:
        # nach_json wirft bei Infinity, statt es stumm durchzulassen.
        text = dienst.bearbeite_json(
            "rechnen", json.dumps({"projekt": projekt.als_dict()}))
        self.assertEqual(json.loads(text)["status"], 200)
        self.assertNotIn("Infinity", text)
        self.assertNotIn("NaN", text)

    def test_jede_antwort_ist_ohne_sonderwerte(self):
        for art in ("N_konstant", "M_konstant", "naechster_Punkt"):
            with self.subTest(art=art):
                projekt = Projekt.beispiel()
                for k in projekt.querschnitte[0].kombinationen:
                    k.art, k.N_Ed, k.M_Ed = art, 0.0, 0.0
                umschlag = json.loads(dienst.bearbeite_json(
                    "rechnen", json.dumps({"projekt": projekt.als_dict()})))
                self.assertEqual(umschlag["status"], 200)


class TestAngabengruppen(unittest.TestCase):
    """
    Die Plattenangaben stehen in zwei Kästen -- bleiben aber einzelne Blöcke.

    Das ist der Kern: würde man sie im Protokoll zu *einem* Block verschmelzen,
    verlöre die Rückverfolgung ihre Auflösung. Wird nur `h` gebraucht, läuft
    auch nur dessen Vorgabe, und dann steht im Kasten eben nur `h`.
    """

    def gruppen(self, ziele=None):
        antwort = dienst.bearbeite(
            "rechnen", {"projekt": Projekt.beispiel().als_dict(), "ziele": ziele})
        self.assertEqual(antwort.status, 200)
        gefunden = {}
        for block in antwort.daten["protokoll"]:
            if block.get("gruppe"):
                gefunden.setdefault(block["gruppe"], []).append(block["titel"])
        return gefunden

    def test_zwei_kaesten_statt_vier_zeilen(self):
        gruppen = self.gruppen()
        # Zwei Kästen der Platte, einer des Unterzugs, vier des Fundaments,
        # sechs seiner Setzung, acht des Pfahls, fünf des Wohnhauses,
        # dazu einer seines Kerns, drei der Halle im Schnee, je fünf der
        # beiden Wände im Erddruck, acht der Winkelstützmauer, sieben
        # der Schwergewichtsmauer, drei, fünf und drei der drei Verbindungen
        # und je die ihres Grundbruchs und ihrer Setzung
        # -- das «Fundament» der Setzung heisst wie das des Grundbruchs, die
        # dritte Schicht des Pfahls wie die der Setzung, die Schichten der
        # Kellerwand wie die des Pfahls, ihr Grundwasser wie das des Pfahls,
        # der Querschnitt des Kerns wie der des Unterzugs; sie stehen hier je
        # in einer Liste.
        self.assertEqual(sorted(gruppen),
                         ["Abmessungen – Beton C30/37", "Abstände der Bolzen", "Abstände der Nägel",
                          "Abstände der Schrauben", "Abstände der Stabdübel", "Anker", "Ankerplatte",
                          "Anordnung", "Aufhängung", "Auflager", "Ausklinkung", "Balkenschuh", "Baugrund",
                          "Beiwerte", "Beiwerte und Durchmesser", "Bemessung", "Beton um die Platte",
                          "Bewehrung", "Blech und Naht", "Bleche aussen", "Boden", "Bolzen", "Bruttoquerschnitt",
                          "Dach", "Einschnitt", "Erddruck", "Form", "Fuge", "Fundament", "Fussplatte", "Gebäude",
                          "Gelände und Auflast", "Gelände und Grundwasser", "Geschoss 1: EG",
                          "Geschoss 2: 1. OG", "Geschoss 3: 2. OG", "Geschoss 4: Dach", "Grundwasser", "Gurt",
                          "Hauptträger", "Holz", "Kern «Kern aus vier Wänden»", "Knotenblech und Naht",
                          "Konsole", "Kopfbolzen", "Köcher und Verguss", "Lager und Lagerplatte", "Lagerplatte",
                          "Laschen", "Laschen am Flansch", "Laschen am Steg", "Last am Kopf",
                          "Last und Lagerplatte", "Liegende Ringe", "Lochbleche", "Mörtel und Beton", "Nachweis",
                          "Nebenträger", "Nägel", "Nähte am Träger", "Oberes Holz", "Ort", "Pfahl",
                          "Platte und Naht", "Pressung in der Sohle", "Querkraft am Fuss",
                          "Querkraft und Abheben", "Querlast", "Querschnitt", "Schicht 1: Auffüllung",
                          "Schicht 1: Kies, sandig", "Schicht 1: Moräne", "Schicht 2: Kies, sandig",
                          "Schicht 2: Moräne", "Schicht 2: Silt, tonig", "Schicht 3: Moräne",
                          "Schlitz und Nähte", "Schlitzbleche", "Schrauben im Stoss", "Schraubenbild",
                          "Schraubenreihe", "Schräge Schrauben", "Schweissgut", "Schwelle", "Senkrechte Stäbe",
                          "Sohlreibung", "Stab", "Stabdübel", "Strebe", "Stäbe durch die Fuge", "Stäbe unten", "Stütze",
                          "Stütze am Knoten", "Stütze im Köcher", "Träger", "Träger und Nase", "Unteres Holz",
                          "Verhaltensbeiwert", "Wand", "Wind", "Winkel", "Winkelverbinder", "Zugband",
                          "Zugband der Nase", "Zweites Holz", "Äusserer Widerstand", "Überdeckungen"])
        self.assertEqual(gruppen["Fundament"],
                         ["Breite des Fundaments", "Länge des Fundaments",
                          "Tiefe der Sohle unter Terrain", "Neigung der Sohle",
                          "Breite des Fundaments", "Länge des Fundaments",
                          # Je Stützmauer ihr Grundbruch und ihre Setzung.
                          *["Breite des Fundaments", "Tiefe der Sohle unter Terrain",
                            "Neigung der Sohle", "Breite des Fundaments"] * 2])
        self.assertEqual(gruppen["Schicht 2: Silt, tonig"],
                         ["Dicke der Schicht 2",
                          "M_E-Wert der Schicht 2, Erstbelastung, «Silt, tonig»",
                          "M_E-Wert der Schicht 2, Wiederbelastung, «Silt, tonig»"])
        self.assertEqual(gruppen["Bruttoquerschnitt"],
                         ["Fläche des Bruttoquerschnitts", "Schwerpunkt, y", "Schwerpunkt, z",
                          "Trägheitsmoment um y", "Trägheitsmoment um z", "Deviationsmoment"] * 2)
        self.assertEqual(gruppen["Geschoss 4: Dach"],
                         ["Höhe des Geschosses", "Ständige Last des Geschosses",
                          "Nutzlast des Geschosses", "Beiwert der Nutzlast, quasi-ständig",
                          "Anteil der ungerissenen Biegesteifigkeit"])
        self.assertEqual(gruppen["Kern «Kern aus vier Wänden»"],
                         [f"{was} des Kerns «Kern aus vier Wänden»" for was in (
                             "Trägheitsmoment um y", "Trägheitsmoment um z", "Deviationsmoment")])
        self.assertEqual(gruppen["Abmessungen – Beton C30/37"],
                         ["Plattendicke", "Betrachtete Breite (x)",
                          "Betrachtete Breite (y)"])
        self.assertEqual(gruppen["Überdeckungen"],
                         ["Überdeckung unten", "Überdeckung oben"])

    def test_die_rueckverfolgung_verkleinert_den_kasten(self):
        nur_h = self.gruppen(["querschnitt.q1.h"])
        self.assertEqual(nur_h, {"Abmessungen – Beton C30/37": ["Plattendicke"]})

        nur_unten = self.gruppen(["querschnitt.q1.c_nom_unten"])
        self.assertEqual(nur_unten, {"Überdeckungen": ["Überdeckung unten"]})

    def test_ohne_plattenwerte_gibt_es_keinen_kasten(self):
        self.assertEqual(self.gruppen(["beton.b1.f_cd"]), {})

    def test_ein_ziel_das_alles_braucht_zeigt_alles(self):
        alle = self.gruppen(["querschnitt.q1.bewehrungsmass"])
        self.assertEqual(len(alle["Abmessungen – Beton C30/37"]), 3)
        self.assertEqual(len(alle["Überdeckungen"]), 2)

    def test_die_zusammenfassung_kommt_fertig_aus_dem_kern(self):
        """
        Zeilen und LaTeX an einer Stelle. Die Oberfläche baute sie früher ein
        zweites Mal zusammen -- einmal fürs Auge, einmal für den Kopierknopf,
        und die beiden liefen auseinander.
        """
        antwort = dienst.bearbeite("rechnen", {"projekt": Projekt.beispiel().als_dict()})
        karten = antwort.daten["zusammenfassungen"]["q1"]
        tabelle = block(karten, "nachweise")

        # Fuenf Spalten: Nachweis, Bezeichnung, Widerstand, Einwirkung,
        # Erfuellungsgrad. Eine Spalte "Urteil" gab es einmal; sie stand neben
        # dem Grad und sagte dasselbe noch einmal.
        self.assertEqual(len(tabelle["kopf"]), 5)
        # 3 x M-N in x, die Verformung und die konstruktiven Regeln, diese
        # als eine Zeile, ihr ungünstigster Fall -- die uebrigen Nachweise
        # rechnen still mit und stehen darum nicht in der Tabelle.
        self.assertEqual(len(zeilen(karten)), 5)
        for zeile in zeilen(karten):
            self.assertEqual(len(zeile["zellen"]), len(tabelle["kopf"]))
            self.assertEqual(zeile["stand"], "erfuellt")
        self.assertTrue(tabelle["latex"].startswith(r"\begin{tabular}"))
        # Welche Spalte eingefaerbt wird, sagt der Kern -- die Oberflaeche
        # soll es nicht aus der Kopfzeile erraten muessen.
        self.assertEqual(tabelle["kopf"][karte(karten, "nachweise")["grad_spalte"]],
                         {"mathe": r"\alpha_{eff}"})

    def test_jede_zeile_traegt_ihr_ziel(self):
        """
        Das Auge in der Zusammenfassung: der Teillauf mit dem Ziel der Zeile
        rechnet genau diesen Nachweis nach -- und kommt auf denselben Grad.
        """
        projekt = Projekt.beispiel().als_dict()
        voll = dienst.bearbeite("rechnen", {"projekt": projekt}).daten
        for zeile in zeilen(voll["zusammenfassungen"]["q1"]):
            ziel = zeile["ziel"]
            with self.subTest(ziel=ziel):
                teil = dienst.bearbeite(
                    "rechnen", {"projekt": projekt, "ziele": [ziel]}).daten
                self.assertEqual(teil["werte"][ziel]["wert"], voll["werte"][ziel]["wert"])
                self.assertLess(len(teil["reihenfolge"]), len(voll["reihenfolge"]))

    def test_nachweis_und_bezeichnung_stehen_getrennt(self):
        """
        Erste Spalte: was fuer ein Nachweis, ausgeschrieben und mit Richtung.
        Zweite Spalte: wie der Fall heisst.

        Beide kommen aus eigenen Feldern des Urteils und werden nicht aus dem
        langen Namen herausgeschnitten -- aus Anzeigetext auf Bedeutung zu
        schliessen geht schief, sobald jemand einen Fall "Nachweis Ost" nennt.
        """
        antwort = dienst.bearbeite(
            "rechnen", {"projekt": Projekt.beispiel().als_dict()})
        paare = [(z["zellen"][0]["text"], z["zellen"][1]["text"])
                 for z in zeilen(antwort.daten["zusammenfassungen"]["q1"])]
        self.assertIn(("Biegung und Normalkraft", "Feld"), paare)

    def test_der_querkraftwiderstand_ist_gross_geschrieben(self):
        projekt = Projekt.beispiel()
        for k in projekt.querschnitt("q1").kombinationen:
            k.V_Ed = 80.0
        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        quer = [z for z in zeilen(antwort.daten["zusammenfassungen"]["q1"])
                if z["zellen"][0]["text"].startswith("Querkraft")]
        self.assertTrue(quer)
        for zeile in quer:
            self.assertTrue(zeile["zellen"][2]["mathe"].startswith("V_{Rd"), zeile["zellen"][2])
            self.assertTrue(zeile["zellen"][3]["mathe"].startswith("V_{Ed"), zeile["zellen"][3])
            self.assertNotIn("left|", zeile["zellen"][3]["mathe"])

    def test_ueber_der_tabelle_stehen_die_angaben_zur_platte(self):
        """
        Beton, Dicke, Breite -- und darunter die Bewehrung von unten nach oben.

        Beide kommen fertig aus dem Kern und tragen ihr eigenes LaTeX: in der
        Oberfläche sind es eine gewöhnliche Gleichung und eine gewöhnliche
        Tabelle, mit denselben Kopierknöpfen wie alles andere.
        """
        antwort = dienst.bearbeite(
            "rechnen", {"projekt": Projekt.beispiel().als_dict()})
        karten = antwort.daten["zusammenfassungen"]["q1"]
        angaben = block(karten, "angaben")["latex"]

        self.assertIn("C30/37", angaben)
        # Der Betonstahl steht einmal hier, nicht in jeder Lage (Benutzer, 2026-11-25).
        self.assertIn("Betonstahl B500B", angaben)
        self.assertIn("h = 300", angaben)
        self.assertIn("b_x = 1000", angaben)
        # b_y steht nur da, wenn es von b_x abweicht.
        self.assertNotIn("b_y", angaben)

        bewehrung = block(karten, "uebersicht")
        self.assertTrue(bewehrung["latex"].startswith(r"\begin{tabular}"))
        erste = [z[0]["text"] for z in bewehrung["zeilen"]]
        # Wie man die Platte im Schnitt sieht: von oben nach unten, also
        # dieselbe Folge wie in der Eingabemaske.
        self.assertEqual(erste, [
            "Überdeckung oben", "4. Lage", "3. Lage",
            "2. Lage", "1. Lage", "Überdeckung unten",
        ])
        # Durchmesser und Teilung, daneben A_s über b_x: π · 12²/4 · 1000/150 = 754 mm².
        erste_lage = bewehrung["zeilen"][4]
        self.assertIn(r"\varnothing 12@150", erste_lage[2]["mathe"])
        self.assertEqual(bewehrung["kopf"][3], {"mathe": r"A_s\ [\mathrm{mm}^2]"})
        self.assertEqual(erste_lage[3], {"mathe": "754"})
        # Grund und Zulage zusammen: Ø18@150 und Ø12@150 in der 2. Lage, 1696 + 754 mm².
        zweite_lage = bewehrung["zeilen"][3]
        self.assertIn("+", zweite_lage[2]["mathe"])
        self.assertEqual(zweite_lage[3], {"mathe": "2450"})

    def test_eine_leere_lage_steht_ohne_bewehrung_da(self):
        """Eine nicht definierte Lage darf keinen Stahl ausweisen."""
        projekt = Projekt.beispiel()
        lage = projekt.querschnitt("q1").lagen[1]
        lage.grund.durchmesser = 0.0
        lage.zulage.durchmesser = 0.0
        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        lagen = block(antwort.daten["zusammenfassungen"]["q1"], "uebersicht")["zeilen"]
        zweite = next(z for z in lagen if z[0] == {"text": "2. Lage"})
        self.assertEqual(zweite[2], {"text": "–"})
        self.assertEqual(zweite[3], {"text": "–"})

    def test_die_zahlen_der_tabelle_haben_feste_stellen(self):
        """In einer Spalte steht immer dieselbe Grösse, also auch dieselbe Genauigkeit."""
        antwort = dienst.bearbeite("rechnen", {"projekt": Projekt.beispiel().als_dict()})
        erste = zeilen(antwort.daten["zusammenfassungen"]["q1"])[0]["zellen"]
        self.assertIn("100.0", erste[3]["mathe"])  # M_Ed, eine Nachkommastelle
        self.assertRegex(erste[4]["mathe"], r"^\d+\.\d{2}$")  # alpha, zwei

    def test_ohne_einwirkung_bleibt_die_mindestbewehrung(self):
        """
        Ohne Schnittgrössen und ohne Duktilität bleiben die Rissmomente --
        und die konstruktiven Regeln, die nach keiner Einwirkung fragen.

        Sprödes Versagen unter Biegung geht jede Platte an -- unabhängig von
        Zwängung und Einwirkung. Eine Bewehrung, die das Rissmoment nicht
        übernehmen kann, kündigt nichts an.
        """
        projekt = Projekt.beispiel()
        q = projekt.querschnitt("q1")
        q.ohne_lastfaelle()
        q.duktilitaet = False
        q.sproede = True
        q.zwaengung_biegung = True
        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        namen = [z["zellen"][0]["text"] for z in zeilen(antwort.daten["zusammenfassungen"]["q1"])]
        self.assertTrue(namen)
        self.assertEqual(sorted(namen), ["Konstruktive Regeln", "Risse: Zwängung Biegung",
                                         "Sprödes Versagen"])

    def test_die_duktilitaet_laeuft_auch_ohne_schnittgroessen(self):
        projekt = Projekt.beispiel()
        projekt.querschnitt("q1").ohne_lastfaelle()
        projekt.querschnitt("q1").duktilitaet = True
        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        namen = [z["zellen"][0]["text"] for z in zeilen(antwort.daten["zusammenfassungen"]["q1"])]
        # Eine Zeile: die ungünstigere der beiden x-Lagen. Dazu die
        # konstruktiven Regeln, die nach keiner Einwirkung fragen.
        self.assertEqual(namen, ["Duktilität", "Konstruktive Regeln"])

    def test_jede_angabe_behaelt_ihre_wert_id(self):
        """Ohne sie liesse sich im Kasten nichts einzeln hervorheben."""
        antwort = dienst.bearbeite("rechnen", {"projekt": Projekt.beispiel().als_dict()})
        ids = {b["wert_id"] for b in antwort.daten["protokoll"] if b.get("gruppe")}
        self.assertEqual(ids, {
            "querschnitt.q1.h", "querschnitt.q1.b", "querschnitt.q1.b_y",
            "querschnitt.q1.c_nom_unten", "querschnitt.q1.c_nom_oben",
            *(f"querschnittsanalyse.{a}.{n}" for a in ("a1", "a2")
              for n in ("A", "y_S", "z_S", "I_y", "I_z", "I_yz")),
            *(f"grundbruch.g1.{n}" for n in (
                "phi_k", "gamma_phi", "c_k", "gamma_c", "gamma", "gamma_g", "b", "L", "t",
                "alpha", "t1", "beta", "q_Ed", "delta_faktor", "gamma_R")),
            *(f"setzung.w1.{n}" for n in ("B", "L", "q_W", "q_E", "s_zul", "dz")),
            *(f"setzung.w1.{n}_{i}" for i in (1, 2, 3) for n in ("d", "M_E", "M_E_strich")),
            *(f"pfahl.t1.{n}" for n in (
                "D", "L", "t_K", "t_w", "n", "phi_l", "c", "phi_w", "s_w", "eta_i",
                "eta_a", "t_red", "eta_tr")),
            *(f"pfahl.t1.{n}_{i}" for i in (1, 2, 3)
              for n in ("d", "gamma", "gamma_g", "phi_k", "c_k", "E_s")),
            "pfahl.t1.q_s_1",
            *(f"pfahl.t1.{n}_{i}" for i in (2, 3) for n in ("K", "delta_faktor")),
            "erdbeben.h2.q_x", "erdbeben.h2.q_y",
            *(f"erdbeben.h2.{n}_{i}" for i in (1, 2, 3, 4)
              for n in ("h", "G_k", "Q_k", "psi_2", "eta_EI")),
            *(f"erdbeben.h2.kern.a2.{n}" for n in ("I_y", "I_z", "I_yz")),
            *(f"erddruck.{k}.{n}" for k in ("k1", "k2")
              for n in ("H", "alpha", "beta", "q_G", "q_Q")),
            *(f"schnee_wind.v1.{n}" for n in ("H_M", "b", "d", "h", "alpha_1", "alpha_2", "C_T",
                                             "c_d")),
            "erddruck.k1.t_w", "erddruck.k1.gamma_GQ", "erddruck.k1.gamma_W",
            "erddruck.k2.gamma_M",
            *(f"erddruck.k1.{n}_{i}" for i in (1, 2)
              for n in ("d", "gamma", "gamma_g", "phi_k", "c_k")),
            *(f"erddruck.k2.{n}_1" for n in ("d", "gamma", "gamma_g", "phi_k", "c_k")),
            *(f"stuetzmauer.z1.{n}" for n in (
                "H", "d_o", "d_u", "h_F", "l_V", "l_H", "beta", "q_G", "q_Q", "t", "N_G", "H_G",
                "M_G", "N_Q", "H_Q", "M_Q", "mu", "gamma_G_sup", "gamma_G_inf", "gamma_G_kipp",
                "gamma_Q", "gamma_GQ", "psi", "M_E", "c_W", "c_o", "c_u", "phi_wh", "s_wh", "phi_wv",
                "s_wv", "phi_po", "s_po", "phi_pu", "s_pu", "phi_l", "s_l", "D_max")),
            *(f"stuetzmauer.z2.{n}" for n in (
                "H", "d_o", "a_V", "a_H", "beta", "q_G", "q_Q", "t", "N_G", "H_G", "M_G", "N_Q",
                "H_Q", "M_Q", "mu", "gamma_G_sup", "gamma_G_inf", "gamma_G_kipp", "gamma_Q",
                "gamma_GQ", "psi")),
            *(f"stuetzmauer.{z}.{n}_{i}" for z in ("z1", "z2") for i in (1, 2)
              for n in ("d", "gamma", "gamma_g", "phi_k", "c_k")),
            *(f"verbindung.j1.{n}" for n in (
                "reihen", "p_1", "e_1", "e_2", "e_T", "t", "g", "a", "f_uE")),
            *(f"verbindung.j2.{n}" for n in (
                "b", "h", "u", "t", "s", "e_x", "e_z", "d", "f_uk", "reihen", "spalten", "a_1", "a_2",
                "a_3", "eta_w")),
            *(f"verbindung.j3.{n}" for n in (
                "h_p", "b_p", "t", "a", "f_uE", "t_m", "f_ckm", "L", "B", "H", "mu")),
            *(f"verbindung.j4.{n}" for n in (
                "reihen", "p_1", "e_1", "e_2", "e_T", "t", "g", "a", "f_uE")),
            *(f"verbindung.{v}.{n}" for v in ("j5", "j32") for n in (
                "anzahl", "p_1", "e_1", "e_K", "w", "t", "b_K", "alpha", "g", "l_K", "e_N", "a",
                "f_uE")),
            *(f"verbindung.j6.{n}" for n in (
                "reihen", "w", "p_1", "e_1", "e_2", "t", "a", "f_uE")),
            *(f"verbindung.j7.{n}" for n in ("reihen", "p_1", "e_1", "w_1", "w_2", "g")),
            *(f"verbindung.j8.{n}" for n in (
                "b", "h", "u", "t", "e_x", "e_z", "d", "f_uk", "reihen", "spalten", "a_1", "a_2",
                "a_3", "eta_w")),
            *(f"verbindung.j9.{n}" for n in (
                "b", "h", "u", "t_L", "d", "f_uk", "reihen", "spalten", "a_1", "a_2", "a_3",
                "eta_w")),
            *(f"verbindung.j11.{n}" for n in ("b", "h", "b_2", "h_2", "v_l", "v_r", "eta_w")),
            *(f"verbindung.j12.{n}" for n in (
                "b", "h", "b_2", "h_2", "l", "ue", "v_l", "v_r", "dh", "s", "eta_w")),
            *(f"verbindung.{v}.{n}" for v in ("j14", "j34") for n in (
                "h_p", "b_p", "t", "a", "f_uE", "n_A", "p_A", "e_A", "D_A", "l_v", "s_A", "t_m",
                "f_ckm", "L", "B", "H", "mu")),
            *(f"verbindung.j15.{n}" for n in ("b", "d", "D", "s", "c", "l_u", "l_o", "H")),
            *(f"verbindung.j16.{n}" for n in ("b", "h", "b_p", "h_p", "t", "t_m", "f_ckm", "B", "L", "H", "V_R",
                                              "Z_R", "eta_w")),
            *(f"verbindung.j17.{n}" for n in ("a_f", "a", "f_uE", "eta_S")),
            *(f"verbindung.j18.{n}" for n in ("n_f", "n_w", "m_w", "w", "p_z", "p_1", "e_1", "g", "t_L", "b_L", "t_S")),
            *(f"verbindung.j19.{n}" for n in ("n_f", "n_w", "m_w", "w", "p_z", "p_1", "e_1", "t_L", "b_L", "t_S")),
            *(f"verbindung.j20.{n}" for n in (
                "b", "h", "b_2", "h_2", "o", "d", "alpha", "l_1", "l_2", "R_t", "R_k", "a_x", "a_e", "spalten", "a_y",
                "c", "reihen", "a_z", "eta_w")),
            *(f"verbindung.j21.{n}" for n in (
                "b", "h", "u", "t", "d_0", "raster", "e_x", "e_z", "d", "f_uk", "l", "reihen", "spalten", "a_1",
                "a_2", "a_3",
                "eta_w")),
            *(f"verbindung.j22.{n}" for n in (
                "b", "h", "u", "t_L", "d", "f_uk", "l", "reihen", "spalten", "a_1", "a_2", "a_3", "eta_w")),
            *(f"verbindung.j23.{n}" for n in (
                "b", "h", "b_2", "h_2", "o", "h_S", "z_o", "z_u", "R_ab", "R_auf", "R_N", "eta_w")),
            *(f"verbindung.j24.{n}" for n in (
                "b", "h", "R_90", "b_2", "h_2", "z_o", "z_u", "R_auf", "R_H", "eta_w")),
            *(f"verbindung.j25.{n}" for n in (
                "l_p", "b_p", "t", "ue", "t_m", "f_ckm", "a_R", "d", "B", "H", "mu")),
            *(f"verbindung.j26.{n}" for n in (
                "l_K", "h", "h_v", "b", "h_S", "a_c", "l_P", "b_P", "n", "D", "c", "l_S")),
            *(f"verbindung.j27.{n}" for n in (
                "h_T", "b", "h", "l_K", "a_c", "l_P", "b_P", "n", "D", "c", "l_S", "n_h", "D_h", "e_1", "s_h", "n_u",
                "D_u")),
            *(f"verbindung.j28.{n}" for n in (
                "h_B", "t_B", "e", "a", "f_uE", "h_P", "b_P", "t_P", "n", "g", "p", "d_B", "h_D", "d_K", "k_K",
                "f_uB", "f_yB",
                "c_o", "c_u", "c_s", "d_W")),
            *(f"verbindung.j29.{n}" for n in (
                "h", "b", "t", "d_w", "t_m", "f_ckm", "n_o", "n_u", "D_r", "c", "n_v", "D_v")),
            *(f"verbindung.j31.{n}" for n in (
                "l_S", "s_R", "a_R", "t", "b_K", "alpha", "g", "l_K", "e_N", "a", "f_uE")),
            "verbindung.j35.f_uE",
            *(f"verbindung.j13.{n}" for n in (
                "b", "d", "beta", "b_2", "h", "a_v", "t_v", "eta_w")),
            *(f"verbindung.j10.{n}" for n in (
                "b", "h", "b_2", "h_2", "gamma", "d", "f_uk", "reihen", "spalten", "a_1", "a_2",
                "a_3", "eta_w")),
            *(f"grundbruch.{g}.{n}" for g in ("g2", "g3") for n in (
                "phi_k", "gamma_phi", "c_k", "gamma_c", "gamma", "gamma_g", "b", "t",
                "alpha", "t1", "beta", "q_Ed", "delta_faktor", "gamma_R")),
            *(f"setzung.{w}.{n}" for w in ("w2", "w3") for n in ("B", "q_W", "q_E", "s_zul", "dz", "d_1", "M_E_1",
                                          "M_E_strich_1")),
        })


class TestQuerkraftbewehrungInDerAusgabe(unittest.TestCase):
    """Was die Oberfläche von den Bügeln zu sehen bekommt."""

    def projekt(self, **buegel) -> dict:
        p = Projekt.beispiel()
        q = p.querschnitt("q1")
        for k in q.kombinationen:
            k.V_Ed = 150.0
        b = q.querkraftbewehrung
        b.durchmesser = 10.0
        b.abstand_x, b.abstand_y = 200.0, 200.0
        for name, wert in buegel.items():
            setattr(b, name, wert)
        return p.als_dict()

    def test_die_buegel_stehen_in_der_bewehrungsuebersicht(self):
        antwort = dienst.bearbeite("rechnen", {"projekt": self.projekt()})
        letzte = block(antwort.daten["zusammenfassungen"]["q1"], "uebersicht")["zeilen"][-1]
        self.assertEqual(letzte[0], {"text": "Querkraftbewehrung"})
        # Kurzform wie bei den Lagen: Durchmesser und die beiden Teilungen.
        self.assertEqual(letzte[2], {"mathe": r"\varnothing 10@200@200"})
        # Der Bügelquerschnitt steht in der Herleitung, wo er hergeleitet
        # wird -- in einer Übersicht ist er nur Ballast; seine Spalte A_s
        # bleibt leer (Benutzer, 2026-11-25).
        self.assertEqual(letzte[3], {"text": "–"})
        self.assertNotIn(r"A_{\varnothing,V}", letzte[2]["mathe"])

    def test_jede_lage_mit_ihrer_hoehe_ab_unterkante(self):
        """h - z der Stabachse; Grund und Zulage verschieden hoch: beide."""
        antwort = dienst.bearbeite(
            "rechnen", {"projekt": Projekt.beispiel().als_dict()})
        tabelle = block(antwort.daten["zusammenfassungen"]["q1"], "uebersicht")
        self.assertEqual(tabelle["kopf"][-1], {"text": "Höhe ab UK [mm]"})
        hoehen = {z[0]["text"]: z[-1] for z in tabelle["zeilen"]}
        self.assertEqual(hoehen, {
            "Überdeckung oben": {"text": "–"},
            "4. Lage": {"mathe": "259"},
            "3. Lage": {"mathe": "247"},
            "2. Lage": {"mathe": "56 / 59"},
            "1. Lage": {"mathe": "41"},
            "Überdeckung unten": {"text": "–"},
        })

    def test_eine_stabzahl_in_y_steht_als_stueckzahl_da(self):
        antwort = dienst.bearbeite(
            "rechnen", {"projekt": self.projekt(art_y="anzahl", anzahl_y=5.0)})
        letzte = block(antwort.daten["zusammenfassungen"]["q1"], "uebersicht")["zeilen"][-1]
        self.assertEqual(letzte[2], {"mathe": r"\varnothing 10@200@5\,\text{Stk}"})

    def test_ohne_buegel_steht_dort_nichts(self):
        antwort = dienst.bearbeite(
            "rechnen", {"projekt": Projekt.beispiel().als_dict()})
        erste = [z[0]["text"] for z
                 in block(antwort.daten["zusammenfassungen"]["q1"], "uebersicht")["zeilen"]]
        self.assertNotIn("Querkraftbewehrung", erste)

    def test_mit_buegeln_tritt_das_neigungsdiagramm_an_die_stelle_der_m_v_kurve(self):
        antwort = dienst.bearbeite("rechnen", {"projekt": self.projekt()})
        self.assertEqual(antwort.daten["querkraftkurven"], {})
        self.assertTrue(antwort.daten["neigungskurven"])

    def test_ohne_buegel_bleibt_es_bei_der_m_v_kurve(self):
        p = Projekt.beispiel()
        for k in p.querschnitt("q1").kombinationen:
            k.V_Ed = 150.0
        antwort = dienst.bearbeite("rechnen", {"projekt": p.als_dict()})
        self.assertTrue(antwort.daten["querkraftkurven"])
        self.assertEqual(antwort.daten["neigungskurven"], {})

    def test_je_statischer_hoehe_ein_eigenes_bild(self):
        """
        Feld und Stütze haben verschiedene Vorzeichen des Moments, also
        verschiedene statische Höhen -- und damit verschiedene Kurven.
        """
        antwort = dienst.bearbeite("rechnen", {"projekt": self.projekt()})
        kurven = antwort.daten["neigungskurven"]
        hoehen = {round(k["d"], 6) for k in kurven.values()}
        self.assertEqual(len(kurven), len(hoehen))
        for kurve in kurven.values():
            self.assertTrue(kurve["faelle"])

    def test_die_kurve_reicht_ueber_die_grenzen_hinaus(self):
        """
        Gezeichnet wird von 25° bis 45°, blass ausserhalb der beiden Grenzen.
        Ein dort abgeschnittener Ast liesse offen, ob die Kurve endet oder der
        Bereich.
        """
        antwort = dienst.bearbeite(
            "rechnen", {"projekt": self.projekt(alpha_min=35, alpha_max=40)})
        kurve = next(iter(antwort.daten["neigungskurven"].values()))
        winkel = [p["alpha"] for p in kurve["punkte"]]
        self.assertEqual(winkel, list(range(25, 46)))
        drin = [p["alpha"] for p in kurve["punkte"] if p["im_bereich"]]
        self.assertEqual(drin, list(range(35, 41)))

    def test_bei_zug_waechst_die_achse_mit(self):
        """α_min steigt auf 40, und α_max zieht mit: beide müssen ins Bild passen."""
        p = Projekt.beispiel()
        q = p.querschnitt("q1")
        q.kombinationen = [q.kombinationen[0]]
        q.kombinationen[0].V_Ed = 150.0
        q.kombinationen[0].N_Ed = 400.0
        b = q.querkraftbewehrung
        b.durchmesser = 10.0
        b.abstand_x, b.abstand_y = 200.0, 200.0
        b.alpha_min, b.alpha_max = 30, 35

        antwort = dienst.bearbeite("rechnen", {"projekt": p.als_dict()})
        kurve = next(iter(antwort.daten["neigungskurven"].values()))
        self.assertTrue(kurve["zug"])
        self.assertEqual((kurve["alpha_min"], kurve["alpha_max"]), (40, 40))
        self.assertGreaterEqual(kurve["punkte"][-1]["alpha"], 40)

    # Ein Widerstand von null trug seinen Grund -- geprüft wurde das an einer
    # Bügeldefinition, die in y nicht rechenbar war. In y wird nichts mehr
    # nachgewiesen; dieselbe Zusage prüft jetzt `TestOhneBewehrungInX`.

    def test_erfuellte_nachweise_tragen_keinen_hinweis(self):
        """Sonst stünde unter jeder Tabelle eine Wand aus Begründungen."""
        antwort = dienst.bearbeite(
            "rechnen", {"projekt": Projekt.beispiel().als_dict()})
        karten = antwort.daten["zusammenfassungen"]["q1"]
        # Im Beispiel ist jeder erfuellt, also steht kein Hinweis darunter.
        self.assertEqual({z["stand"] for z in zeilen(karten)}, {"erfuellt"})
        self.assertEqual(saetze(karten, "nachweise", "hinweis"), [])


class TestOhneBewehrungInX(unittest.TestCase):
    """
    Die Tragrichtung x ohne jeden Bewehrungsposten.

    Der Nachweis entfiel früher stillschweigend: wer eine Einwirkung angegeben
    hatte, fand sie in der Zusammenfassung nirgends wieder. Ein leerer Platz
    liest sich aber wie «geprüft und in Ordnung».
    """

    def projekt(self, *, mit_querkraft: bool = False) -> Projekt:
        projekt = Projekt.beispiel()
        q = projekt.querschnitt("q1")
        for nummer in (1, 2, 3, 4):
            if q.richtung_von(nummer).value != "x":
                continue
            q.lagen[nummer - 1].grund.durchmesser = 0.0
            q.lagen[nummer - 1].zulage.durchmesser = 0.0
        if mit_querkraft:
            q.kombinationen[0].V_Ed = 120.0
        return projekt

    def karten(self, projekt: Projekt) -> list:
        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        self.assertEqual(antwort.status, 200)
        return antwort.daten["zusammenfassungen"]["q1"]

    def zeilen(self, projekt: Projekt):
        return zeilen(self.karten(projekt))

    def test_der_nachweis_steht_da_und_ist_nicht_gefuehrt(self):
        """Grau mit Strich statt rot mit 0.00 (Benutzer, 2026-11-27): es fehlt die Bewehrung."""
        karten = self.karten(self.projekt())
        ohne = [z for z in zeilen(karten) if "Rd,x" in z["zellen"][2]["mathe"]]
        self.assertEqual(len(ohne), 3)          # drei Kombinationen
        for zeile in ohne:
            self.assertEqual(zeile["stand"], "offen")
            self.assertEqual(zeile["zellen"][4], {"text": "–"})
            self.assertIn("0.0", zeile["zellen"][2]["mathe"])    # M_Rd = 0
        # Der Grund einmal darunter, mit allen dreien davor -- nicht dreimal.
        (grund,) = [s for s in saetze(karten, "nachweise", "hinweis")
                    if "Keine Bewehrung in x-Richtung" in s]
        for zeile in ohne:
            self.assertIn(zeile["bezeichnung"], grund)

    def test_die_einwirkung_steht_trotzdem_da(self):
        """Ohne sie bliebe unklar, wogegen der Widerstand null nicht reicht."""
        zeile = next(z for z in self.zeilen(self.projekt())
                     if "M_{Rd,x}" in z["zellen"][2]["mathe"])
        self.assertIn("M_{Ed,x}", zeile["zellen"][3]["mathe"])
        self.assertIn("100.0", zeile["zellen"][3]["mathe"])

    def test_auch_die_querkraft_faellt_aus(self):
        """
        Ohne Bewehrung gibt es keine statische Höhe, also auch keinen
        Querkraftwiderstand. Nur die M-N-Zeile zu zeigen hiesse, die Lücke
        halb zu schliessen.
        """
        zeilen = self.zeilen(self.projekt(mit_querkraft=True))
        quer = [z for z in zeilen if "V_{Rd,x}" in z["zellen"][2]["mathe"]]
        self.assertEqual(len(quer), 1)
        self.assertEqual(quer[0]["zellen"][4], {"text": "–"})
        self.assertIn("V_{Ed,x}", quer[0]["zellen"][3]["mathe"])

    def test_erst_alle_m_n_dann_die_querkraft(self):
        """Dieselbe Folge wie dort, wo wirklich gerechnet wird."""
        zeilen = self.zeilen(self.projekt(mit_querkraft=True))
        arten = [z["zellen"][0]["text"].startswith("Biegung und Normalkraft")
                 for z in zeilen]
        self.assertEqual(arten, sorted(arten, reverse=True), zeilen)

    def test_die_y_lagen_bleiben_unberuehrt(self):
        """Sie stehen im Querschnitt und zählen zum Bewehrungsgehalt."""
        projekt = self.projekt()
        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        bewehrung = block(antwort.daten["zusammenfassungen"]["q1"], "uebersicht")
        self.assertIn("12@150", bewehrung["latex"])


class TestGradzeichen(unittest.TestCase):
    """
    `\\,^{\\circ}` ist ein Exponent ohne Basis -- daran bricht KaTeX ab.

    Im Bericht stand dann der rohe Quelltext statt `30°`, und zwar für den
    ganzen Kasten, in dem die Winkel mit den übrigen Bügelangaben zusammenstehen.
    """

    def test_das_gradzeichen_hat_eine_basis(self):
        from opencivil.core.einheiten import GRAD, Groesse

        latex = Groesse(30, GRAD).als_latex(0, GRAD)
        self.assertEqual(latex, r"30{}^{\circ}")
        self.assertNotIn(r"\,^", latex)

    def test_in_der_herleitung_steht_es_richtig(self):
        projekt = Projekt.beispiel()
        b = projekt.querschnitt("q1").querkraftbewehrung
        b.durchmesser = 10.0
        b.abstand_x = b.abstand_y = 300.0
        for k in projekt.querschnitt("q1").kombinationen:
            k.V_Ed = 100.0

        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        winkel = [b["latex"] for b in antwort.daten["protokoll"]
                  if b.get("art") == "gleichung" and r"\alpha_{min}" in b.get("latex", "")]
        self.assertTrue(winkel)
        for latex in winkel:
            self.assertNotIn(r"\,^{\circ}", latex)

    def test_die_buegelangaben_stehen_in_einem_kasten(self):
        """
        Fünf Vorgaben, ein Kasten. Der Bügelquerschnitt lief früher zwischen
        Durchmesser und Teilung -- und zerriss ihn damit in zwei.
        """
        projekt = Projekt.beispiel()
        b = projekt.querschnitt("q1").querkraftbewehrung
        b.durchmesser = 10.0
        b.abstand_x = b.abstand_y = 300.0
        for k in projekt.querschnitt("q1").kombinationen:
            k.V_Ed = 100.0

        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        gruppen = [b.get("gruppe") for b in antwort.daten["protokoll"]
                   if b.get("art") == "gleichung"]
        # Die fünf Angaben müssen ohne Unterbruch aufeinanderfolgen.
        erste = gruppen.index("Querkraftbewehrung")
        self.assertEqual(gruppen[erste:erste + 5], ["Querkraftbewehrung"] * 5)
        self.assertNotEqual(gruppen[erste + 5], "Querkraftbewehrung")


if __name__ == "__main__":
    unittest.main()
