"""
Der Boden, eine Materialart seit 2026-12-18 (opencivil.material.boden): das
Lockergestein und eigene, ihre Grenzen und Regeln, wie Grundbruch, Setzung,
Pfahl und Böschung ihn wählen und je Zahl eine Zeile der Herleitung
schreiben, die Raumlast unter dem Wasser -- und wie eine Datei von früher,
mit den Zahlen an jedem Eintrag, zu ihren Böden kommt
(opencivil.projekt.uebergang_boden). Bis 2026-12-11 stand die Festigkeit je
App, bis 2026-12-18 als Felder jedes Eintrags.
"""

import copy
import json
import unittest
from types import SimpleNamespace

from opencivil.core.einheiten import GRAD, KN_PRO_M3, KPA, MN_PRO_M2
from opencivil.core.sprache import auf
from opencivil.geotechnik.fundament import VORGABEN as GRUNDBRUCH
from opencivil.geotechnik.fundament import bodenwerte
from opencivil.geotechnik.fundamentform import Fundamentform
from opencivil.geotechnik.profil import Profil, grenzen
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.material.arten import MATERIALARTEN
from opencivil.material.boden import BODENSORTEN, ERSTER_BODEN
from opencivil.pfahl.boden import Mantel
from opencivil.pfahl.pfahl import JE_SCHICHT, aus_dem_boden
from opencivil.projekt import Mappe, Projekt
from opencivil.projekt.aufbau.kern import kennwert
from opencivil.projekt.uebergang_boden import LOCKERGESTEIN, boden_als_material
from opencivil.web import dienst
from opencivil.web.katalogdaten import katalog
from tests.unfertig import falsch, grund, meldung

FESTIGKEIT = ("phi_k", "c_k", "s_u")


def loesung(projekt):
    """Aufbau und Lösung aller Nachweise des Projekts."""
    aufbau = projekt.aufbauen()
    return aufbau, aufbau.werk.loese(*aufbau.alle_nachweisziele())


def titel(loesung):
    """Die Titel der Herleitung, je Block."""
    return [str(getattr(b, "titel", "")) for b in loesung.protokoll.alle_bloecke()]


def texte(loesung):
    """Die Sätze der Herleitung, je Block."""
    return [str(getattr(b, "text", "") or "") for b in loesung.protokoll.alle_bloecke()]


class TestDieArt(unittest.TestCase):

    def test_das_lockergestein(self):
        """Die feste Sorte: φ'_k = 30°, c'_k = 0, keine undrainierte Festigkeit (Benutzer, 2026-12-18)."""
        p = Projekt.neu()
        [boden] = [m for m in p.materialien if m.art == "boden"]
        self.assertEqual((boden.kennung, boden.anzeigename, boden.ist_normsorte),
                         ("bo1", "Lockergestein", True))
        aufbau = p.aufbauen()
        stoff = aufbau.baustoffe["bo1"]
        werte = {k: round(kennwert(aufbau, stoff, k).in_einheit(e), 9) for k, e in (
            ("gamma", KN_PRO_M3), ("gamma_g", KN_PRO_M3), ("phi_k", GRAD), ("c_k", KPA),
            ("s_u", KPA), ("M_E", MN_PRO_M2), ("M_E_strich", MN_PRO_M2), ("E_s", MN_PRO_M2))}
        self.assertEqual(werte, {"gamma": 20.0, "gamma_g": 21.0, "phi_k": 30.0, "c_k": 0.0,
                                 "s_u": 0.0, "M_E": 30.0, "M_E_strich": 90.0, "E_s": 30.0})

    def test_aus_keiner_norm_und_fest(self):
        """Wie das Wasser: eine feste Sorte; wer andere Zahlen will, legt einen eigenen an."""
        art = MATERIALARTEN["boden"]
        self.assertEqual((art.kennung, art.eigene, art.aus_norm), ("bo", "BO", False))
        self.assertEqual(list(BODENSORTEN), [ERSTER_BODEN])
        p = Projekt(name="Probe")
        p.boden().abweichungen["phi_k"] = 35.0
        self.assertIn("eine Normsorte darf keine abweichenden Kennwerte haben", meldung(p))

    def test_die_woerter_nach_dem_geschlecht(self):
        art = MATERIALARTEN["boden"]
        self.assertEqual((art.neu, art.eigen, art.einen, art.keinen, art.kein),
                         ("Neuer Boden", "Eigener Boden", "einen Boden", "keinen Boden",
                          "kein Boden"))

    def test_ein_eigener_mit_seinen_zahlen(self):
        p = Projekt(name="Probe")
        ton = p.eigener_boden(name="Ton", gamma=19.0, gamma_g=19.5, s_u=40.0)
        self.assertEqual((ton.kennung, ton.anzeigename, ton.sorte), ("bo1", "Ton", ERSTER_BODEN))
        self.assertEqual(p.eigener_boden().anzeigename, "BO1")
        aufbau = p.aufbauen()
        stoff = aufbau.baustoffe["bo1"]
        self.assertAlmostEqual(kennwert(aufbau, stoff, "gamma_g").in_einheit(KN_PRO_M3), 19.5)
        self.assertAlmostEqual(kennwert(aufbau, stoff, "phi_k").in_einheit(GRAD), 30.0)

    def test_die_materialseite_kennt_ihn(self):
        arten = katalog()["materialarten"]
        self.assertIn("boden", arten)
        self.assertEqual([v["kurzname"] for v in arten["boden"]["kennwerte"]],
                         ["gamma", "gamma_g", "phi_k", "c_k", "s_u", "M_E", "M_E_strich", "E_s"])


class TestGrenzen(unittest.TestCase):
    """Was ein Boden nicht sein kann, weist schon das Material ab -- rot, an ihm."""

    def test_jede_zahl_in_ihrem_bereich(self):
        for feld, wert, satz in (
                ("gamma", 0.0, "Raumlast γ muss grösser als null sein"),
                ("phi_k", 90.0, "Reibungswinkel φ'_k muss mindestens null und kleiner als 90° "
                                "sein, angegeben ist 90°"),
                ("phi_k", -1.0, "Reibungswinkel φ'_k muss mindestens null und kleiner als 90° "
                                "sein, angegeben ist -1°"),
                ("c_k", -1.0, "Kohäsion c'_k kann nicht negativ sein"),
                ("s_u", -1.0, "Scherfestigkeit s_u,k kann nicht negativ sein"),
                ("M_E", 0.0, "Zusammendrückungsmodul M_E muss grösser als null sein"),
                ("M_E_strich", 0.0, "Zusammendrückungsmodul M'_E muss grösser als null sein"),
                ("E_s", 0.0, "Steifemodul E_s,k muss grösser als null sein")):
            with self.subTest(feld=feld, wert=wert):
                p = Projekt(name="Probe")
                boden = p.eigener_boden(**{feld: wert})
                self.assertIn(satz, meldung(p))
                self.assertTrue(falsch(p, boden.kennung))

    def test_feucht_nicht_schwerer_als_gesaettigt(self):
        p = Projekt(name="Probe")
        ton = p.eigener_boden(name="Ton", gamma=22.0, gamma_g=21.0)
        self.assertEqual(grund(p, ton.kennung),
                         "Raumlast γ darf nicht grösser sein als Raumlast gesättigt γ_g, angegeben "
                         "sind 22 kN/m³ und 21 kN/m³")
        self.assertTrue(falsch(p, ton.kennung))
        ton.abweichungen["gamma"] = 21.0
        self.assertNotIn(ton.kennung, p.aufbauen().unfertige)


class TestDieWahl(unittest.TestCase):
    """Jede App wählt den Boden; was fehlt, steht grau, was falsch ist, rot -- mit Namen."""

    def test_ein_neuer_eintrag_nimmt_den_ersten_boden(self):
        p = Projekt.neu()
        self.assertEqual(p.eintrag_anlegen("grundbrueche").boden, "bo1")
        self.assertEqual(p.eintrag_anlegen("setzungen").schichten[0].boden, "bo1")
        self.assertEqual(p.eintrag_anlegen("pfaehle").schichten[0].boden, "bo1")
        self.assertEqual(p.eintrag_anlegen("boeschungen").hang.boden, "bo1")

    def test_eine_neue_schicht_nimmt_den_ersten_boden(self):
        """«+ Schicht» setzt den Boden im Kern; bis 2026-12-18 legte die Seite sie an, ohne."""
        p = Projekt.neu()
        p.eigener_boden(name="Kies")
        setzung = p.eintrag_anlegen("setzungen")
        antwort = dienst.bearbeite("schicht_anlegen", {"projekt": p.als_dict(),
                                                       "kennung": setzung.kennung})
        self.assertEqual(antwort.status, 200)
        [roh] = [e for e in antwort.daten["projekt"]["setzungen"] if e["kennung"] == setzung.kennung]
        self.assertEqual([(s["name"], s["boden"]) for s in roh["schichten"]],
                         [("Schicht 1", "bo1"), ("Schicht 2", "bo1")])
        pfahl = p.eintrag_anlegen("pfaehle")
        schicht = pfahl.schicht_anlegen(p.materialien)
        self.assertEqual((schicht.name, schicht.boden), ("Schicht 2", "bo1"))

    def test_nur_wer_schichten_hat(self):
        p = Projekt.neu()
        g = p.eintrag_anlegen("grundbrueche")
        antwort = dienst.bearbeite("schicht_anlegen", {"projekt": p.als_dict(), "kennung": g.kennung})
        self.assertEqual(antwort.status, 400)
        self.assertIn("hat keine Schichten", antwort.daten["fehler"])

    def test_ohne_boden_fehlt_er_nur(self):
        p = Projekt.neu()
        s = p.setzung("S", q_E=50.0)
        s.schicht("Kies", d=2.0, boden="")
        self.assertEqual(meldung(p), "Setzung 'S': Schicht 1: Boden: noch kein Material gewählt.")
        self.assertFalse(falsch(p, s.kennung))

    def test_ein_beton_ist_kein_boden(self):
        p = Projekt.neu()
        g = p.grundbruch("G", boden="b1")
        g.kombination("K", N_Ed=500.0)
        self.assertEqual(meldung(p), "Grundbruch 'G': Boden: «C25/30» ist kein Boden.")
        self.assertTrue(falsch(p, g.kennung))

    def test_undrainiert_ohne_scherfestigkeit_rot(self):
        """Das Lockergestein hat kein s_u,k: undrainiert trägt es nicht, und der Satz nennt es."""
        p = Projekt.neu()
        g = p.grundbruch("G", verhalten="undrainiert")
        g.kombination("K", N_Ed=500.0)
        t = p.pfahl("P")
        t.schicht("Ton", d=20.0, boden="bo1", verhalten="undrainiert")
        t.kombination("K", N_Ed=500.0)
        self.assertEqual(grund(p, g.kennung), "der Boden «Lockergestein» hat keine undrainierte "
                                              "Scherfestigkeit s_u,k")
        self.assertTrue(falsch(p, g.kennung))
        self.assertEqual(grund(p, t.kennung), "Schicht 1: der Boden «Lockergestein» hat keine "
                                              "undrainierte Scherfestigkeit s_u,k")
        self.assertTrue(falsch(p, t.kennung))

    def test_undrainiert_in_der_boeschung(self):
        p = Projekt.neu()
        b = p.boeschung("B")
        b.unendlich_lang(alpha=20.0, verhalten="undrainiert")
        _, l = loesung(p)
        self.assertIn("Der Hang trägt nichts – der Boden «Lockergestein» hat keine undrainierte "
                      "Scherfestigkeit s_u,k.", texte(l))

    def test_leichter_als_das_wasser(self):
        """Unter dem Wasser zählt γ_g − γ_w: wer nicht schwerer ist, trüge nichts."""
        p = Projekt.neu()
        torf = p.eigener_boden(name="Torf", gamma=10.0, gamma_g=10.0)
        t = p.pfahl("P")
        t.schicht("Torf", d=20.0, boden=torf.kennung)
        t.kombination("K", N_Ed=500.0)
        self.assertEqual(meldung(p), "Pfahl 'P': Schicht 1: der Boden «Torf» ist gesättigt mit "
                                     "γ_g = 10 kN/m³ nicht schwerer als das Wasser «Wasser» mit "
                                     "γ_w = 10 kN/m³ – unter dem Grundwasser trüge er nichts.")
        self.assertTrue(falsch(p, t.kennung))

    def test_welche_zahlen_gelten_sagt_das_verhalten(self):
        """Herleitung des Grundbruchs und des Pfahls lesen dieselben, wie die Seite sie zeigt."""
        stellungen = {v["wert"]: v["werte"] for v in katalog()["verhalten"]}
        for v in Verhalten:
            with self.subTest(verhalten=v.value):
                self.assertEqual([f.kurz for f in bodenwerte(v) if f.kurz in FESTIGKEIT],
                                 list(v.festigkeiten))
                self.assertEqual([f.kurz for f in aus_dem_boden(v) if f.kurz in FESTIGKEIT],
                                 list(v.festigkeiten))
                self.assertEqual(stellungen[v.value], list(v.festigkeiten))
                wahl = SimpleNamespace(verhalten=v, mantel=Mantel.RECHNEN,
                                       form=Fundamentform.RECHTECK)
                felder = [f.kurz for g in (*GRUNDBRUCH, *JE_SCHICHT) for f in g.fuer(wahl)]
                self.assertFalse(set(felder) & {*FESTIGKEIT, "gamma", "gamma_g", "E_s"})


class TestJedeAppRechnetMitDemBoden(unittest.TestCase):
    """Je Zahl des Bodens eine Zeile der Herleitung, mit seinem Namen; ändert er sich, rechnet alles neu."""

    def projekt(self):
        p = Projekt.neu()
        kies = p.eigener_boden(name="Kies", gamma=20.0, gamma_g=21.0, phi_k=34.0, M_E=60.0,
                               M_E_strich=180.0, E_s=60.0)
        g = p.grundbruch("G", boden=kies.kennung, t1=0.5)
        g.kombination("K", N_Ed=500.0)
        s = p.setzung("S", q_E=100.0)
        s.schicht("Kies", d=4.0, boden=kies.kennung)
        t = p.pfahl("P", t_w=2.0)
        t.schicht("Kies", d=20.0, boden=kies.kennung)
        t.kombination("K", N_Ed=1000.0)
        b = p.boeschung("B")
        b.unendlich_lang(alpha=20.0, boden=kies.kennung)
        return p, kies

    def test_alle_rechnen(self):
        p, _ = self.projekt()
        aufbau, l = loesung(p)
        self.assertEqual(dict(aufbau.unfertige), {})
        for zeile in ("Reibungswinkel, charakteristisch, «Kies»",
                      "Raumlast des Bodens unter dem Grundwasser, gesättigt, «Kies»",
                      "M_E-Wert der Schicht 1, Erstbelastung, «Kies»",
                      "Steifemodul der Schicht 1, charakteristisch, «Kies»"):
            self.assertIn(zeile, titel(l))
        g = aufbau.bauteil("g1").objekt
        self.assertAlmostEqual(l.werte[g.id_von("phi_k")].groesse.in_einheit(GRAD), 34.0)

    def test_der_boden_aendert_jede_rechnung(self):
        """Ein Material für alle: ein steiferer Kies setzt sich weniger, ein festerer trägt mehr."""
        p, kies = self.projekt()
        aufbau, vorher = loesung(p)
        kies.abweichungen.update(phi_k=36.0, M_E=120.0, M_E_strich=360.0)
        nachher = loesung(p)[1]
        g, s = aufbau.bauteil("g1").objekt, aufbau.bauteil("w1").objekt
        for wert, faktor in ((g.id_von("phi_k"), 36.0 / 34.0), (s.id_von("M_E_1"), 2.0)):
            self.assertAlmostEqual(nachher.werte[wert].groesse.si / vorher.werte[wert].groesse.si,
                                   faktor)

    def test_unter_dem_wasser_gesaettigt(self):
        """Grundbruch und Pfahl rechnen neu mit γ_g − γ_w, wie Böschung und Buch."""
        p, _ = self.projekt()
        aufbau, l = loesung(p)
        g = aufbau.bauteil("g1").objekt
        self.assertAlmostEqual(l.werte[g.id_von("gamma_auftrieb")].groesse.in_einheit(KN_PRO_M3),
                               11.0)
        self.assertIn("Raumlast der Schicht 1 unter dem Grundwasser, «Kies»", titel(l))

    def test_das_profil_wiegt_unter_dem_wasser_gesaettigt(self):
        """Oben 2 m mit γ = 20, darunter 3 m mit γ_g = 21 und γ_w = 10: σ'_v = 40 + 33 = 73 kPa."""
        profil = Profil([5.0, 5.0], [20e3, 19e3], t_w=2.0, gamma_w=10e3,
                        gesaettigt=[21e3, 20e3])
        self.assertAlmostEqual(profil.sigma_v_wirksam(5.0), 73e3)
        self.assertAlmostEqual(profil.sigma_v_wirksam(7.0), 73e3 + 2 * 10e3)
        gleich = Profil([5.0], [20e3], t_w=2.0, gamma_w=10e3)
        self.assertEqual(gleich.sigma_v(5.0), 100e3)

    def test_die_schichten_liegen_untereinander(self):
        self.assertEqual(grenzen([2.0, 3.5, 1.0]), [(0.0, 2.0), (2.0, 5.5), (5.5, 6.5)])
        self.assertEqual(grenzen([]), [])


def alte_datei(**listen):
    """Eine Datei der Datenfassung 3 mit einem Projekt, das nur ``listen`` hat."""
    projekt = {"name": "Alt", "materialien": [
        {"kennung": "b1", "art": "beton", "sorte": "C30/37", "name": "C30/37",
         "eigenstaendig": False, "abweichungen": {}, "ueberschreibungen": {}},
        {"kennung": "fl1", "art": "fluessigkeit", "sorte": "Wasser", "name": "Wasser",
         "eigenstaendig": False, "abweichungen": {}, "ueberschreibungen": {}}],
        "vergeben": {"b": 1, "fl": 1}, **listen}
    return {"datenfassung": 3, "projekte": [projekt]}


class TestDerUebergang(unittest.TestCase):
    """Datenfassung 3 → 4: je Paket gleicher Zahlen ein Boden, und keine Zahl rechnet anders."""

    def test_gleiche_teilen_einen_boden(self):
        roh = alte_datei(grundbrueche=[
            {"kennung": "g1", "name": "Ost", "phi_k": 32.0, "wasser": "fl1"},
            {"kennung": "g2", "name": "West", "phi_k": 32.0, "wasser": "fl1"},
            {"kennung": "g3", "name": "Nord", "phi_k": 28.0, "c_k": 4.0, "wasser": "fl1"}],
            vergeben={"b": 1, "fl": 1, "g": 3})
        neu, saetze = boden_als_material(copy.deepcopy(roh))
        [p] = neu["projekte"]
        self.assertEqual([g["boden"] for g in p["grundbrueche"]], ["bo1", "bo1", "bo2"])
        self.assertNotIn("phi_k", p["grundbrueche"][0])
        boeden = [m for m in p["materialien"] if m["art"] == "boden"]
        self.assertEqual([(m["kennung"], m["name"], m["eigenstaendig"]) for m in boeden],
                         [("bo1", "BO1", True), ("bo2", "BO2", True)])
        self.assertEqual(boeden[0]["abweichungen"], {
            "gamma": 21.0, "gamma_g": 21.0, "phi_k": 32.0, "c_k": 0.0, "s_u": 50.0, "M_E": 30.0,
            "M_E_strich": 90.0, "E_s": 30.0})
        self.assertEqual(p["vergeben"]["bo"], 2)
        self.assertEqual(saetze[0], "Grundbruch 'Ost': statt γ = 21 kN/m³, φ'_k = 32°, "
                                    "c'_k = 0 kPa und s_u,k = 50 kPa ist jetzt der Boden «BO1» mit "
                                    "diesen Werten gewählt, unter dem Grundwasser mit "
                                    "γ_g = 21 kN/m³ wie bisher.")
        self.assertEqual(len(saetze), 3)

    def test_wer_das_lockergestein_hat_waehlt_es(self):
        """Nur wer genau seine Zahlen hat -- hier ein Hang mit s_u = 0, sonst die Vorgaben."""
        neu, saetze = boden_als_material(alte_datei(boeschungen=[
            {"kennung": "n1", "name": "Hang", "art": "unendlich", "schichten": [],
             "hang": {"verhalten": "drainiert", "s_u": 0.0, "alpha": 20.0}}]))
        [p] = neu["projekte"]
        [boden] = [m for m in p["materialien"] if m["art"] == "boden"]
        self.assertEqual((boden["name"], boden["eigenstaendig"], boden["abweichungen"]),
                         ("Lockergestein", False, {}))
        self.assertEqual(p["boeschungen"][0]["hang"], {"boden": boden["kennung"],
                                                       "verhalten": "drainiert", "alpha": 20.0})
        self.assertEqual(saetze, ["Böschung 'Hang': der Hang wählt jetzt den Boden "
                                  "«Lockergestein», mit den bisherigen Werten."])

    def test_das_lockergestein_vom_2026_12_18(self):
        """
        Der Übergang hält die Zahlen des Lockergesteins selbst, wie sie am
        2026-12-18 galten. Ändert sich die Sorte, bleibt er, wie er ist, und
        dieser Test sagt: das braucht einen neuen Übergang, nicht einen
        anderen alten.
        """
        sorte = BODENSORTEN[ERSTER_BODEN]
        self.assertEqual(LOCKERGESTEIN, {k: getattr(sorte, k) for k in LOCKERGESTEIN})

    def test_schichten_in_einem_satz(self):
        neu, saetze = boden_als_material(alte_datei(
            setzungen=[{"kennung": "w1", "name": "Damm", "schichten": [
                {"name": "Kies", "d": 2.0, "M_E": 60.0, "M_E_strich": 180.0},
                {"name": "Ton", "d": 4.0, "M_E": 5.0, "M_E_strich": 25.0},
                {"name": "", "d": 4.0, "M_E": 60.0, "M_E_strich": 180.0}]}],
            pfaehle=[{"kennung": "t1", "name": "P", "schichten": [
                {"name": "Kies", "d": 20.0, "gamma": 21.0, "phi_k": 34.0, "E_s": 60.0}]}],
            boeschungen=[{"kennung": "n1", "name": "N", "schichten": [
                {"kennung": "S1", "knoten": ["k1", "k2"], "phi_k": 32.0},
                {"kennung": "S2", "knoten": ["k3", "k4"], "phi_k": 32.0}], "hang": {}}]))
        self.assertEqual(saetze, [
            "Setzung 'Damm': die Schichten «Kies», «Ton» und Schicht 3 wählen jetzt die Böden "
            "«BO1» und «BO2», mit den bisherigen Werten.",
            "Pfahl 'P': die Schicht «Kies» wählt jetzt den Boden «BO3», mit den bisherigen Werten "
            "und unter dem Grundwasser mit γ_g = γ wie bisher.",
            "Böschung 'N': die Schichten S1, S2 und der Hang wählen jetzt die Böden «BO4» und "
            "«BO5», mit den bisherigen Werten."])
        [p] = neu["projekte"]
        self.assertEqual([s["boden"] for s in p["setzungen"][0]["schichten"]], ["bo1", "bo2", "bo1"])
        self.assertEqual(p["pfaehle"][0]["schichten"][0], {"name": "Kies", "d": 20.0, "boden": "bo3"})

    def test_auf_englisch(self):
        roh = alte_datei(grundbrueche=[{"kennung": "g1", "name": "G", "phi_k": 32.0}])
        _, saetze = boden_als_material(roh)
        self.assertEqual(auf(saetze[0], "en"),
                         "Bearing capacity failure “G”: instead of γ = 21 kN/m³, φ'_k = 32°, "
                         "c'_k = 0 kPa and s_u,k = 50 kPa, the soil “BO1” with these values is now "
                         "selected, below the groundwater with γ_g = 21 kN/m³ as before.")

    def test_das_lockergestein_in_der_sprache_des_lesers(self):
        """Die feste Sorte heisst im Satz, wie das Material sie nennt; eine Schicht ohne Namen klein."""
        _, saetze = boden_als_material(alte_datei(
            boeschungen=[{"kennung": "n1", "name": "H", "schichten": [], "hang": {"s_u": 0.0}}],
            setzungen=[{"kennung": "w1", "name": "S", "schichten": [
                {"name": "Kies", "d": 2.0}, {"name": "", "d": 2.0, "M_E": 5.0}]}]))
        self.assertEqual(auf(saetze[0], "en"), "Settlement “S”: the layers “Kies” and layer 2 now "
                                               "select the soils “BO1” and “BO2”, with the previous "
                                               "values.")
        self.assertEqual(auf(saetze[1], "fr"), "Talus «\u202fH\u202f»\u202f: le versant "
                                               "choisit désormais le sol «\u202fRoche meuble\u202f», "
                                               "avec les valeurs précédentes.")

    def test_neben_dem_was_es_gibt(self):
        """Kennung und Name nach allem, was das Projekt je hatte -- auch einem Material «BO1»."""
        roh = alte_datei(grundbrueche=[{"kennung": "g1", "name": "G", "phi_k": 32.0}])
        projekt = roh["projekte"][0]
        projekt["materialien"].append({"kennung": "b2", "art": "beton", "sorte": "C30/37",
                                       "name": "BO1", "eigenstaendig": True, "abweichungen": {},
                                       "ueberschreibungen": {}})
        projekt["vergeben"]["bo"] = 4
        [p] = boden_als_material(roh)[0]["projekte"]
        [boden] = [m for m in p["materialien"] if m["art"] == "boden"]
        self.assertEqual((boden["kennung"], boden["name"]), ("bo5", "BO2"))
        self.assertEqual(p["vergeben"]["bo"], 5)

    def test_ohne_boden_kein_material(self):
        """Ein Projekt ohne Grundbruch, Setzung, Pfahl und Böschung bekommt keinen Boden."""
        roh = alte_datei()
        neu, saetze = boden_als_material(copy.deepcopy(roh))
        self.assertEqual((neu, saetze), (roh, []))

    def test_die_sandbox_geht_mit(self):
        roh = alte_datei(grundbrueche=[{"kennung": "g1", "name": "Sandbox", "phi_k": 30.0}],
                         sandboxen={"grundbrueche": "g1"})
        mappe, saetze = Mappe.oeffnen(json.loads(json.dumps(roh)))
        [p] = mappe.projekte
        self.assertEqual(p.grundbrueche[0].boden, "bo1")
        self.assertEqual(p.sandboxen, {"grundbrueche": "g1"})
        self.assertIn("Grundbruch 'Sandbox'", saetze[0])

    def test_es_rechnet_wie_vorher(self):
        """γ_g = γ beim Grundbruch: unter dem Wasser wie bis 2026-12-18 mit γ − γ_w."""
        roh = alte_datei(grundbrueche=[{"kennung": "g1", "name": "G", "phi_k": 32.0, "gamma": 19.0,
                                        "t1": 0.5, "wasser": "fl1", "kombinationen": [
                                            {"name": "K", "N_Ed": 500.0}]}])
        mappe, _ = Mappe.oeffnen(roh)
        aufbau, l = loesung(mappe.projekte[0])
        g = aufbau.bauteil("g1").objekt
        self.assertAlmostEqual(l.werte[g.id_von("gamma_auftrieb")].groesse.in_einheit(KN_PRO_M3),
                               9.0)


if __name__ == "__main__":
    unittest.main()
