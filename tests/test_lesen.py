"""
Tests für das Lesen und Prüfen der Projektbeschreibung (opencivil.projekt.lesen).

Ein Leser für jeden Eintrag, eine Prüfung für jedes Feld -- und dieselbe
Prüfung für eine Datei wie für ein Projekt, das in Python gebaut wurde. Was
nicht stimmt, meldet sich mit Ort und Wert; umgedeutet wird nichts.
"""

import copy
import dataclasses
import json
import typing
import unittest

from opencivil.core.bereich import Bereich
from opencivil.core.einheiten import GRAD, MM
from opencivil.querschnitt.gesetzwahl import Rechenart
from opencivil.projekt import (
    Gebrauchswahl, KnickVerformungswahl, KombinationEintrag, PostenEintrag, Projekt,
    ProjektFehler, QuerschnittEintrag,
)
from opencivil.projekt.qa_elemente import SchubwandEintrag
from opencivil.nachweis.rissanforderung import Rissanforderung
from opencivil.projekt.feldkatalog import eintragsklassen, feldtypen
from opencivil.projekt.lesen import felder_pruefen
from opencivil.projekt.mappe import projekt_aus_datei
from opencivil.web import dienst
from opencivil.projekt.aufbau.balkensystem import modell_von
from tests import unfertig


def platte_roh(**aenderung) -> dict:
    """Das Beispiel als Datei, mit geänderten Feldern seiner Platte."""
    roh = Projekt.beispiel().als_dict()
    roh["querschnitte"][0].update(aenderung)
    return roh


def meldung(roh: dict) -> str:
    with unittest.TestCase().assertRaises(ProjektFehler) as fehler:
        Projekt.aus_dict(roh)
    return str(fehler.exception)


class TestStreng(unittest.TestCase):
    """Was in der Datei nicht stimmt, wird genannt -- mit Ort und Wert."""

    def test_ein_unbekanntes_feld_mit_vorschlag(self):
        text = meldung(platte_roh(rissanforderug="hoch"))
        self.assertIn("Platte 'Decke über EG'", text)
        self.assertIn("'rissanforderug' gibt es nicht", text)
        self.assertIn("Gemeint ist vielleicht 'rissanforderung'", text)

    def test_ein_text_statt_einer_zahl(self):
        text = meldung(platte_roh(h="300"))
        self.assertIn("'h' muss eine Zahl sein, nicht '300'", text)

    def test_unendlich_ist_keine_zahl(self):
        roh = platte_roh()
        roh["querschnitte"][0]["kombinationen"][0]["M_Ed"] = float("inf")
        self.assertIn("'M_Ed' muss eine Zahl sein", meldung(roh))

    def test_ein_schalter_ist_kein_text(self):
        """«false» als Text wäre als Wahrheit wahr -- der Nachweis stünde eingeschaltet da."""
        text = meldung(platte_roh(duktilitaet="false"))
        self.assertIn("'duktilitaet' ist ein Schalter", text)

    def test_eine_ganze_zahl_wird_nicht_abgeschnitten(self):
        """
        Mit dem Namen des Feldes, wo es einen hat: denselben Satz hört das
        Zahlenfeld (``eintrag_pruefen``). Bis 2026-12-11 stand dort die
        Kennung, «'alpha_min' muss eine ganze Zahl sein, nicht 35.7».
        """
        roh = platte_roh()
        roh["querschnitte"][0]["querkraftbewehrung"]["alpha_min"] = 35.7
        self.assertIn("Bügel: α_min muss eine ganze Zahl sein, angegeben ist 35.7°", meldung(roh))
        roh["querschnitte"][0]["querkraftbewehrung"]["alpha_min"] = "35"
        self.assertIn("Bügel: 'alpha_min' muss eine ganze Zahl sein, nicht '35'", meldung(roh))

    def test_eine_ganze_gleitkommazahl_ist_eine_ganze_zahl(self):
        roh = platte_roh()
        roh["querschnitte"][0]["querkraftbewehrung"]["alpha_min"] = 35.0
        buegel = Projekt.aus_dict(roh).querschnitt("q1").querkraftbewehrung
        self.assertEqual(buegel.alpha_min, 35)
        self.assertIs(type(buegel.alpha_min), int)

    def test_eine_ganze_zahl_aus_json_wird_eine_zahl(self):
        """300 aus der Datei ist 300.0 -- dieselbe Zahl, in der Art des Feldes."""
        h = Projekt.aus_dict(platte_roh(h=300)).querschnitt("q1").h
        self.assertIs(type(h), float)

    def test_eine_wahl_die_es_nicht_gibt(self):
        text = meldung(platte_roh(richtung_lage1="z"))
        self.assertIn("'z' gibt es als 'richtung_lage1' nicht. Möglich sind: x, y", text)

    def test_ein_pflichtfeld_fehlt(self):
        roh = platte_roh()
        del roh["querschnitte"][0]["name"]
        self.assertIn("das Feld 'name' fehlt", meldung(roh))

    def test_ein_leerer_name_haelt_nur_sein_bauteil_an(self):
        """
        Aus einer bearbeiteten Datei liess er bis 2026-11-19 das ganze Projekt
        nicht mehr öffnen (Benutzer: nur seine Platte oder Analyse).
        """
        for liste, feld, wort, name in (("querschnitte", "kombinationen", "Einwirkung", ""),
                                        ("querschnitte", "kombinationen", "Einwirkung", "  "),
                                        ("setzungen", "schichten", "Schicht", "")):
            with self.subTest(liste=liste, name=name):
                roh = Projekt.beispiel().als_dict()
                roh[liste][0][feld][0]["name"] = name
                aufbau = Projekt.aus_dict(roh).aufbauen()
                kennung = roh[liste][0]["kennung"]
                self.assertEqual(list(aufbau.unfertige), [kennung])
                self.assertEqual(aufbau.unfertige[kennung].grund, f"{wort} 1: noch kein Name")

    def test_null_nur_wo_leer_etwas_heisst(self):
        """
        Bei Durchmesser und Teilung heisst leer nichts: welche Menge gilt,
        sagt seit 2026-10-18 die Art, und beide Zahlen stehen immer da.
        """
        for feld in ("durchmesser", "abstand", "anzahl"):
            with self.subTest(feld=feld):
                roh = platte_roh()
                roh["querschnitte"][0]["lagen"][0]["grund"][feld] = None
                self.assertIn(f"'{feld}' muss eine Zahl sein, nicht None", meldung(roh))

    def test_eine_liste_bleibt_eine_liste(self):
        self.assertIn("'kombinationen' muss eine Liste sein", meldung(platte_roh(kombinationen={})))

    def test_eine_negative_kriechzahl_oeffnet_sich_und_meldet_sich_beim_rechnen(self):
        """Form beim Lesen, Inhalt vor dem Rechnen -- bis 2026-10-17 hielt sie das Öffnen auf."""
        roh = platte_roh()
        roh["querschnitte"][0]["tragsicherheit_wahl"]["kriechzahl"] = -1
        projekt = Projekt.aus_dict(roh)
        projekt.pruefen()
        text = unfertig.meldung(projekt)
        self.assertIn("Tragsicherheit, Rechenwahl: Kriechzahl φ kann nicht negativ sein, "
                      "angegeben ist -1.", text)

    def test_mehr_als_vier_lagen(self):
        roh = platte_roh()
        lagen = roh["querschnitte"][0]["lagen"]
        lagen.append(dict(lagen[0]))
        self.assertIn("5 Lagen angegeben", meldung(roh))


class TestVorgaben(unittest.TestCase):
    """Was fehlt, bekommt die Vorgabe -- die eines frischen Eintrags an dieser Stelle."""

    def test_eine_teilweise_rechenwahl_rechnet_wie_ihr_kapitel(self):
        """Die Verformung beim Knicken ist ohne Angabe präzise, nicht von Hand."""
        roh = platte_roh(knicken_wahl_verformung={"kriechzahl": 1.5})
        wahl = Projekt.aus_dict(roh).querschnitt("q1").knicken_wahl_verformung
        self.assertEqual(wahl, KnickVerformungswahl(kriechzahl=1.5))
        self.assertIs(wahl.von("rechenarten", "b1"), Rechenart.PARABEL)

    def test_eine_teilweise_gebrauchsliste_behaelt_ihren_anteil(self):
        roh = platte_roh(quasistaendig={"aus_tragsicherheit": True})
        liste = Projekt.aus_dict(roh).querschnitt("q1").quasistaendig
        self.assertEqual(liste.anteil, 60.0)
        self.assertEqual(liste.wahl, Gebrauchswahl())

    def test_ein_listenelement_bekommt_die_vorgaben_seiner_klasse(self):
        roh = platte_roh(kombinationen=[{"name": "Feld"}])
        self.assertEqual(Projekt.aus_dict(roh).querschnitt("q1").kombinationen,
                         [KombinationEintrag(name="Feld")])

    def test_fehlende_lagen_sind_leer(self):
        roh = platte_roh()
        roh["querschnitte"][0]["lagen"] = roh["querschnitte"][0]["lagen"][:2]
        lagen = Projekt.aus_dict(roh).querschnitt("q1").lagen
        self.assertEqual(len(lagen), 4)
        self.assertFalse(lagen[3].vorhanden)


class TestEineTuer(unittest.TestCase):
    """
    Was in Python gebaut wurde, geht durch dieselbe Prüfung wie eine Datei --
    vor jedem Rechnen. Vorher lief die Fassade an den Prüfungen der Leser
    vorbei: ein «festt» im Linienlager wurde still zur Bettung.
    """

    def rahmen(self, **linie) -> Projekt:
        p = Projekt("Probe")
        p.beton("C30/37")
        p.stahl("B500B")
        s = p.balkensystem("Rahmen")
        q = s.querschnitt("Rechteck", "rechteck")
        s.linie((0, 0), (5, 0), querschnitt=q, material=s.beton("b1"), **linie)
        s.lager_an((0, 0), "gelenkig")
        s.lager_an((5, 0), "verschieblich")
        return p

    def test_ein_feld_das_es_nicht_gibt_scheitert_laut(self):
        """
        Auch bei einer Zuweisung: ein Tippfehler oder ein entferntes Feld
        legte bis 2026-10-25 still ein neues Attribut an.
        """
        q = Projekt.beispiel().querschnitte[0]
        with self.assertRaisesRegex(ProjektFehler, "ein Feld 'knicklange' gibt es nicht"):
            q.knicklange = 4.0
        with self.assertRaisesRegex(ProjektFehler, "Gemeint ist vielleicht 'kombinationen'"):
            q.kombinatione = []

    def test_festt_wird_nicht_zur_feder(self):
        """An der Zeile, in der es steht -- und von Hand gesetzt beim Rechnen."""
        with self.assertRaises(ProjektFehler) as fehler:
            self.rahmen(quer="festt", k_quer=2000.0)
        self.assertIn("'festt' gibt es als 'quer' nicht", str(fehler.exception))
        projekt = self.rahmen()
        projekt.balkensysteme[0].linien[0].quer = "festt"
        with self.assertRaises(ProjektFehler) as fehler:
            projekt.rechnen()
        # Die Linie heisst, wie im Zeichenfenster: L1.
        self.assertIn("Balkensystem 'Rahmen', L1:", str(fehler.exception))
        self.assertIn("'festt' gibt es als 'quer' nicht", str(fehler.exception))

    def test_dieselbe_meldung_ueber_den_dienst(self):
        antwort = dienst.bearbeite("rechnen", {"projekt": self.rahmen().als_dict()})
        self.assertEqual(antwort.status, 200)
        roh = self.rahmen().als_dict()
        roh["balkensysteme"][0]["linien"][0]["quer"] = "festt"
        antwort = dienst.bearbeite("rechnen", {"projekt": roh})
        self.assertEqual(antwort.status, 400)
        self.assertIn("'festt' gibt es als 'quer' nicht", antwort.daten["fehler"])

    def test_ein_vertippter_stichwortname_beim_anlegen(self):
        p = self.rahmen()
        s = p.balkensysteme[0]
        with self.assertRaises(ProjektFehler) as fehler:
            s.stablast(s.lastfall("Wind"), s.linien[0], wert=3.0, richtng="waagrecht")
        self.assertIn("Gemeint ist vielleicht 'richtung'", str(fehler.exception))

    def test_ein_text_statt_einer_zahl_in_python(self):
        """An der Zeile, in der er steht -- nicht erst beim Rechnen."""
        p = self.rahmen()
        with self.assertRaises(ProjektFehler) as fehler:
            p.platte("Decke", b="1000")
        self.assertIn("Platte 'Decke': 'b' muss eine Zahl sein, nicht '1000'",
                      str(fehler.exception))

    def test_eine_rissanforderung_mit_tippfehler(self):
        """Früher die mildeste Stufe -- ohne x-Bewehrung sogar ganz ohne Meldung."""
        p = self.rahmen()
        with self.assertRaises(ProjektFehler) as fehler:
            p.platte("Ohne x", x=[0, 0], rissanforderung="hcoh")
        self.assertIn("'hcoh' gibt es als 'rissanforderung' nicht", str(fehler.exception))

    def test_von_hand_gesetzt_meldet_es_sich_beim_rechnen(self):
        p = self.rahmen()
        p.platte("Decke").rissanforderung = "hcoh"
        with self.assertRaises(ProjektFehler) as fehler:
            p.rechnen()
        self.assertIn("Platte 'Decke': 'hcoh' gibt es als 'rissanforderung' nicht",
                      str(fehler.exception))

    def test_ein_eintrag_am_falschen_ort(self):
        q = QuerschnittEintrag("q1", "Decke", "b1")
        q.lagen[0].grund = {"durchmesser": 12.0}
        p = self.rahmen()
        p.querschnitte.append(q)
        with self.assertRaises(ProjektFehler) as fehler:
            p.pruefen()
        self.assertIn("'grund' muss ein PostenEintrag sein", str(fehler.exception))

    def test_schnitte_einer_schubwand(self):
        p = self.rahmen()
        a = p.analyse("Unterzug")
        with self.assertRaises(ProjektFehler) as fehler:
            a.schubwand([50, 50], [250, 50], schnitte=9)
        self.assertIn("9 gibt es als 'schnitte' nicht", str(fehler.exception))
        self.assertEqual(SchubwandEintrag().schnitte, 2)

    def test_ein_posten_ist_ein_posten(self):
        self.assertEqual(PostenEintrag.aus_dict({}), PostenEintrag())



class TestInhaltVorDemRechnen(unittest.TestCase):
    """
    Form beim Lesen, Inhalt vor dem Rechnen: was erst das Rechnen braucht --
    ein Bereich, eine Regel über mehrere Felder --, hält das Öffnen nicht auf.
    """

    def test_oeffnen_geht_rechnen_meldet(self):
        roh = platte_roh()
        roh["querschnitte"][0]["haeufig"]["anteil"] = 0.0
        projekt_aus_datei(roh)
        antwort = dienst.bearbeite("rechnen", {"projekt": roh})
        self.assertEqual(antwort.status, 200)
        self.assertEqual(antwort.daten["unfertige"]["querschnitte"]["q1"]["grund"],
                         "Fliessen häufig: Anteil aus der Tragsicherheit muss grösser als null und "
                         "höchstens 100 % sein, angegeben ist 0 %")

    def test_was_ein_bereich_verlangt(self):
        for bereich, wert, text in (
                (Bereich("Kriechzahl φ", ab=0.0), -1.0,
                 "Kriechzahl φ kann nicht negativ sein, angegeben ist -1."),
                (Bereich("Dicke h", MM, ueber=0.0), 0.0,
                 "Dicke h muss grösser als null sein, angegeben ist 0 mm."),
                (Bereich("α_min", GRAD, ab=1, bis=89), 90,
                 "α_min muss mindestens 1° und höchstens 89° sein, angegeben ist 90°."),
                (Bereich("φ_k", GRAD, ab=0.0, unter=90.0), 90.0,
                 "φ_k muss mindestens null und kleiner als 90° sein, angegeben ist 90°.")):
            with self.subTest(text=text):
                self.assertEqual(bereich.grund(wert - 1 if wert > 0 else wert + 1), "")
                self.assertEqual(bereich.grund(wert), text)


class TestOrtWieDieMaske(unittest.TestCase):
    """
    Eine Meldung nennt ihren Ort, wie die Maske ihn nennt -- «Lage 2, Grund»,
    «Kombination 'K'» --, nicht wie die Datei: «Lage 2, grund», «kombinationen
    'K'» (Benutzer, 2026-11-21).
    """

    def test_jeder_teil_eines_eintrags_hat_ein_wort(self):
        """
        Ein Eintrag im Eintrag trägt sein Wort (`teil`), ein Element einer
        Liste das seiner Klasse (`IM_ORT`, ein Bauteil `BEZEICHNUNG`) oder,
        ohne Namen, seine Kennung, wie die Zeichnung es nennt. Ohne stünde
        still das Feld der Datei in der Meldung.
        """
        ohne = []
        for klasse in eintragsklassen(Projekt).values():
            typen = typing.get_type_hints(klasse)
            for f in dataclasses.fields(klasse):
                typ = typen[f.name]
                if typing.get_origin(typ) is typing.Union:
                    typ = next(a for a in typing.get_args(typ) if a is not type(None))
                if dataclasses.is_dataclass(typ) and "heisst" not in f.metadata:
                    ohne.append(f"{klasse.__name__}.{f.name}")
                if typing.get_origin(typ) is list and dataclasses.is_dataclass(typing.get_args(typ)[0]):
                    element = typing.get_args(typ)[0]
                    felder = {x.name for x in dataclasses.fields(element)}
                    wort = getattr(element, "IM_ORT", None) or getattr(element, "BEZEICHNUNG", None)
                    if not wort and ("name" in felder or "kennung" not in felder):
                        ohne.append(f"{klasse.__name__}.{f.name}")
        self.assertEqual(ohne, [])


class TestJedesZahlfeld(unittest.TestCase):
    """
    Jede Zahl eines Eintrags hat ihren Bereich oder ist eine Wahl: so kennt
    der Katalog Einheit und Grenzen jedes Feldes, und die Maske setzt keine
    eigenen. Bis 2026-11-20 hatten 66 Zahlfelder keinen; die Teilung eines
    Postens etwa nahm 0 an, und erst die ganze Platte rechnete nicht.
    """

    @staticmethod
    def zahl(typ) -> bool:
        while typing.get_origin(typ) in (list, typing.Union):
            typ = next(t for t in typing.get_args(typ) if t is not type(None))
        return typ in (int, float)

    def test_jedes_zahlfeld_hat_seinen_bereich(self):
        ohne = [f"{klasse.__name__}.{f.name}"
                for klasse in eintragsklassen(Projekt).values()
                for f in dataclasses.fields(klasse)
                if self.zahl(typing.get_type_hints(klasse)[f.name])
                and not {"bereich", "wahl"} & set(f.metadata)]
        self.assertEqual(ohne, [])


class TestNichtsStill(unittest.TestCase):
    """
    Was beim Rechnen bisher still einen Ersatz bekam, meldet sich: ein Posten
    mit Durchmesser ohne Teilung, eine Knicklänge null, ein Stab ohne Stahl,
    ein Kennwert, den es nicht gibt, zwei gleiche Kennungen.
    """

    def fehler(self, projekt: Projekt) -> str:
        return unfertig.meldung(projekt)

    def test_ein_posten_braucht_eine_teilung(self):
        """
        Bis 2026-10-16 hiess eine Teilung von null still «kein Stab»; seit
        2026-11-20 weist sie schon ihr Feld ab, mit oder ohne Durchmesser.
        """
        p = Projekt.beispiel()
        p.querschnitt("q1").lagen[1].grund.abstand = 0.0
        self.assertIn("Lage 2, Grund: Teilung muss grösser als null sein, angegeben ist 0 mm.",
                      self.fehler(p))
        grund = p.querschnitt("q1").lagen[1].grund
        grund.abstand, grund.art, grund.anzahl = 150.0, "anzahl", 0.0
        self.assertIn("Stabzahl muss grösser als null sein, angegeben ist 0.", self.fehler(p))

    def test_eine_knicklaenge_von_null(self):
        """Sie rechnete und hiess «erfüllt»."""
        p = Projekt.beispiel()
        p.querschnitt("q1").knickfall("Wand", N_Ed=-500.0, laenge=0.0)
        self.assertIn("Knicknachweis 'Wand': Höhe des Druckglieds muss grösser als null sein, "
                      "angegeben ist 0 m.", self.fehler(p))

    def test_die_grenzen_der_buegel_gelten_auch_ohne_buegel(self):
        """Bis 2026-10-17 prüfte die Platte k_c und α nur, wenn Bügel lagen."""
        for setzen, text in (
                (lambda q: setattr(q, "k_c", 0.0),
                 "Platte 'Decke über EG': k_c muss grösser als null und höchstens 1 sein, "
                 "angegeben ist 0."),
                (lambda q: setattr(q.querkraftbewehrung, "alpha_max", 90),
                 "Bügel: α_max muss mindestens 25° und höchstens 45° sein, "
                 "angegeben ist 90°."),
                (lambda q: setattr(q.querkraftbewehrung, "durchmesser", -10.0),
                 "Bügel: Bügeldurchmesser kann nicht negativ sein")):
            with self.subTest(text=text):
                p = Projekt.beispiel()
                q = p.querschnitt("q1")
                q.querkraftbewehrung.durchmesser = 0.0
                setzen(q)
                self.assertIn(text, self.fehler(p))

    def test_die_neigungen_der_buegel_gegeneinander(self):
        """Am Feld abgewiesen und vor dem Rechnen geprüft, mit denselben Worten."""
        p = Projekt.beispiel()
        buegel = p.querschnitt("q1").querkraftbewehrung
        buegel.alpha_min, buegel.alpha_max = 42, 40
        self.assertIn("Bügel: α_min darf nicht grösser sein als α_max, "
                      "angegeben sind 42° und 40°.", self.fehler(p))
        buegel.alpha_min = 40
        with self.assertRaisesRegex(AssertionError, "Alles rechnet"):
            self.fehler(p)

    def test_die_grenzen_des_gezeichneten_querschnitts(self):
        for feld, wert, text in (("alpha_max", 28, "α_min darf nicht grösser sein als α_max, "
                                                    "angegeben sind 30° und 28°."),
                                 ("alpha_min", 20, "α_min muss mindestens 25° und höchstens 45° "
                                                   "sein, angegeben ist 20°."),
                                 ("k_c", -1.0, "k_c muss grösser als null und höchstens 1 sein"),
                                 ("k_c", 1.5, "k_c muss grösser als null und höchstens 1 sein"),
                                 ("x_d_max", 0.9, "k der Grenze x/d muss grösser als null")):
            with self.subTest(feld=feld):
                p = Projekt.beispiel()
                setattr(p.querschnittsanalysen[0], feld, wert)
                self.assertIn(text, self.fehler(p))

    def test_ein_stab_ohne_stahl_nimmt_nicht_den_ersten(self):
        p = Projekt.beispiel()
        p.querschnittsanalysen[0].stablinien[0].stahl = ""
        self.assertIn("Linie 1: noch kein Material gewählt", self.fehler(p))

    def test_eine_platte_ohne_stahl_nimmt_nicht_den_ersten(self):
        p = Projekt.beispiel()
        p.querschnitt("q1").stahl = ""
        self.assertIn("Platte 'Decke über EG': Stahl: noch kein Material gewählt", self.fehler(p))

    def test_ein_stahl_ist_kein_beton(self):
        p = Projekt.beispiel()
        p.querschnitt("q1").beton = "s1"
        self.assertIn("Beton: «B500B» ist kein Beton", self.fehler(p))

    def test_falsch_oder_nur_fehlt(self):
        """
        Ein Stahl, wo ein Beton hingehört, widerspricht sich: die Antwort sagt
        es mit «falsch», und die Seite zeigt es rot. Ein Material, das noch
        fehlt, steht grau (Benutzer, 2026-11-19).
        """
        for beton, falsch in (("s1", True), ("", False)):
            with self.subTest(beton=beton):
                p = Projekt.beispiel()
                p.querschnitt("q1").beton = beton
                antwort = dienst.bearbeite("rechnen", {"projekt": p.als_dict()})
                self.assertIs(antwort.daten["unfertige"]["querschnitte"]["q1"]["falsch"], falsch)

    def test_ein_kennwert_den_es_nicht_gibt(self):
        """Eine Abweichung «fck» fiel still weg -- gerechnet wurde mit der Sorte."""
        p = Projekt.beispiel()
        p.eigener_beton().abweichungen = {"fck": 35.0}
        self.assertIn("einen Kennwert 'fck' gibt es nicht", self.fehler(p))

    def test_zwei_gleiche_kennungen(self):
        """Das spätere Material ersetzte still das frühere -- jetzt hält es das Projekt an."""
        p = Projekt.beispiel()
        p.beton("C50/60").kennung = "b1"
        with self.assertRaisesRegex(ProjektFehler, "dieselbe Kennung 'b1'"):
            p.aufbauen()

    def test_eine_unbekannte_wahl_je_material(self):
        """
        Je Material eine Wahl, unter seiner Kennung -- zwei für dasselbe kann
        es so nicht geben. Eine Wahl, die es nicht gibt, nennt ihren Ort.
        """
        p = Projekt.beispiel()
        a = p.querschnittsanalysen[0]
        a.werkstoffsaetze = {"b1": "mittel"}
        with self.assertRaisesRegex(
                ProjektFehler, "werkstoffsaetze 'b1': 'mittel' gibt es als 'werkstoffsaetze' nicht"):
            p.pruefen()
        a.werkstoffsaetze = {}
        a.rechenarten = {"b1": "handrechnung"}
        with self.assertRaisesRegex(ProjektFehler, "'handrechnung' gibt es als 'rechenarten' "
                                                   "nicht. Möglich sind: block, parabel"):
            p.pruefen()

    def test_zwei_lastfaelle_mit_derselben_kennung_im_rahmen(self):
        """Eine Last fiel still in beide -- jetzt rechnet das System nicht und sagt warum."""
        p = Projekt.beispiel()
        rahmen = p.balkensysteme[0]
        rahmen.lastfaelle[1].kennung = rahmen.lastfaelle[0].kennung
        meldungen = [m.text for m in modell_von(rahmen).meldungen if m.fehler]
        self.assertTrue(any("Mehrere Lastfälle haben die Kennung" in m for m in meldungen))

    def test_ein_unbekanntes_mass_eines_stabquerschnitts(self):
        """``B=500`` stand still da, gerechnet wurde mit b = 300."""
        p = Projekt.beispiel()
        q = p.balkensysteme[0].querschnitt("Stütze", "rechteck", B=500.0)
        self.assertIn("ein Mass «B» gibt es bei «Rechteck» nicht", q.fehler())

    def test_eine_leere_teilungsliste_der_suche(self):
        """Sie wurde still zu 150 mm."""
        p = Projekt.beispiel()
        p.querschnitt("q1").automatik_teilungen = []
        antwort = dienst.bearbeite("bewehrung_suchen", {"projekt": p.als_dict(), "kennung": "q1"})
        self.assertEqual(antwort.status, 400)
        self.assertIn("Teilung: noch keine Zahl – es braucht mindestens eine.",
                      antwort.daten["fehler"])

    def test_eine_teilung_null_der_suche(self):
        """Mit dem Satz des Feldes -- bis 2026-11-20 sagte es die Suche mit einem eigenen."""
        p = Projekt.beispiel()
        p.querschnitt("q1").automatik_querkraft_teilungen = [150.0, 0.0]
        antwort = dienst.bearbeite("bewehrung_suchen", {"projekt": p.als_dict(), "kennung": "q1"})
        self.assertEqual(antwort.status, 400)
        self.assertIn("Bügelteilung muss grösser als null sein, angegeben ist 0 mm.",
                      antwort.daten["fehler"])

    def test_eine_unbekannte_rissanforderung_im_nachweis(self):
        from opencivil.nachweis.rissanforderung import Rissanforderung
        with self.assertRaisesRegex(ValueError, "'mittel' gibt es als Rissanforderung nicht"):
            Rissanforderung("mittel")
        self.assertEqual([a.gegen_fliessen for a in Rissanforderung], [False, True, True])


class TestRotOderGrau(unittest.TestCase):
    """
    Jede Regel sagt, ob ein Eintrag falsch ist oder ob ihm nur etwas fehlt
    (Benutzer, 2026-12-03: «Rot für alle Widersprüche»). Falsch, rot, ist
    er, wo man ändern muss, was dasteht; es fehlt, grau, wo man ergänzt.
    Bis dahin standen nur ein Material der falschen Art und die zu dünne
    Platte rot, alles andere grau.
    """

    def test_was_falsch_ist(self):
        def alpha(p):
            a = p.querschnittsanalyse("a1")
            a.alpha_min, a.alpha_max = 42, 40

        def teilung(p):
            p.querschnitt("q1").lagen[1].grund.abstand = 0.0

        def kurz(p):
            g = p.bauteil("g1")
            g.L = g.b / 2.0

        def zweimal(p):
            g = p.bauteil("g1")
            g.kombinationen.append(copy.deepcopy(g.kombinationen[0]))

        def eta(p):
            t = p.bauteil("t1")
            t.umrechnung, t.eta_a = "hand", 0.9

        def gekreuzt(p):
            p.querschnittsanalyse("a1").flaechen[0].knoten = ["K1", "K3", "K2", "K4"]

        for aendern, kennung, grund in (
                (alpha, "a1", "α_min darf nicht grösser sein als α_max"),
                (teilung, "q1", "Teilung muss grösser als null sein"),
                (kurz, "g1", "b ist die kürzere Seite des Fundaments"),
                (zweimal, "g1", "«Tragsicherheit» ist als Kombination schon vergeben"),
                (eta, "t1", "η_a = 0.9 liegt über 0.7"),
                (gekreuzt, "a1", "Polygon 1: die Kanten 1 und 3 kreuzen sich")):
            with self.subTest(grund):
                p = Projekt.beispiel()
                aendern(p)
                self.assertIn(grund, unfertig.grund(p, kennung))
                self.assertTrue(unfertig.falsch(p, kennung))

    def test_was_nur_fehlt(self):
        def ohne_name(p):
            p.querschnitt("q1").name = ""

        def ohne_beton(p):
            p.querschnitt("q1").beton = ""

        def ohne_schicht(p):
            p.bauteil("t1").schichten = []

        def ohne_flaeche(p):
            p.querschnittsanalyse("a1").flaechen = []

        for aendern, kennung, grund in (
                (ohne_name, "q1", "noch kein Name"),
                (ohne_beton, "q1", "Beton: noch kein Material gewählt"),
                (ohne_schicht, "t1", "noch keine Schicht"),
                (ohne_flaeche, "a1", "Es gibt kein Polygon mit Material")):
            with self.subTest(grund):
                p = Projekt.beispiel()
                aendern(p)
                self.assertIn(grund, unfertig.grund(p, kennung))
                self.assertFalse(unfertig.falsch(p, kennung))

    def test_was_auf_ein_falsches_material_wartet_steht_grau(self):
        """Rot steht das Material bei sich; die Kopfzeile zählt den einen Fehler einmal."""
        p = Projekt.beispiel()
        m = p.eigener_beton()
        m.abweichungen = {"fck": 35.0}
        p.querschnitt("q1").beton = m.kennung
        self.assertTrue(unfertig.falsch(p, m.kennung))
        self.assertEqual(unfertig.grund(p, "q1"), "das Material «BE1» rechnet nicht – warum, steht bei ihm")
        self.assertFalse(unfertig.falsch(p, "q1"))

    def test_der_widerspruch_vor_dem_was_fehlt(self):
        """
        Eine Zeichnung ohne Polygon mit Material, deren Aussparung sich
        kreuzt: das Bauteil nennt die Kreuzung, rot -- nicht das fehlende
        Polygon, das unter den Meldungen der Zeichnung zuerst steht.
        """
        p = Projekt.beispiel()
        f = p.querschnittsanalyse("a1").flaechen[0]
        f.material, f.knoten = "", ["K1", "K3", "K2", "K4"]
        self.assertIn("Aussparung 1: die Kanten 1 und 3 kreuzen sich", unfertig.grund(p, "a1"))
        self.assertTrue(unfertig.falsch(p, "a1"))


class TestWahlen(unittest.TestCase):
    """
    Ein Wahlfeld hält das Mitglied seiner Wahl -- gelesen, gebaut oder im Code
    zugewiesen. Bis 2026-10-17 hielt es Text, und rund dreissig Stellen machten
    daraus wieder das Mitglied.
    """

    def test_lesen_gibt_das_mitglied(self):
        roh = Projekt.beispiel().als_dict()
        roh["querschnitte"][0]["rissanforderung"] = "hoch"
        self.assertIs(Projekt.aus_dict(roh).querschnitte[0].rissanforderung,
                      Rissanforderung.HOCH)

    def test_text_im_code_wird_das_mitglied(self):
        q = Projekt.beispiel().querschnitte[0]
        q.rissanforderung = "erhoeht"
        self.assertIs(q.rissanforderung, Rissanforderung.ERHOEHT)

    def test_die_datei_bleibt_text(self):
        p = Projekt.beispiel()
        p.querschnitte[0].rissanforderung = Rissanforderung.HOCH
        roh = json.loads(json.dumps(p.als_dict()))
        self.assertEqual(roh["querschnitte"][0]["rissanforderung"], "hoch")

    def test_unbekanntes_meldet_sich_mit_ort(self):
        q = Projekt.beispiel().querschnitte[0]
        q.rissanforderung = "mittel"
        with self.assertRaisesRegex(ProjektFehler, "Platte: 'mittel' gibt es als "
                                    "'rissanforderung' nicht. Möglich sind: normal, erhoeht, hoch"):
            felder_pruefen(q, "Platte")


class TestOrtUndGrund(unittest.TestCase):
    """
    Ein Fehler trägt Ort und Grund getrennt; die Meldung ist beides. Bis
    2026-11-20 stand der Ort nur im Text, und der Aufbau schnitt ihn wieder
    heraus, wo der Grund an seiner Stelle stehen sollte.
    """

    def test_die_meldung_ist_ort_und_grund(self):
        self.assertEqual(str(ProjektFehler("noch keine Bewehrung.", wo="Platte 'Decke'")),
                         "Platte 'Decke': noch keine Bewehrung.")
        self.assertEqual(str(ProjektFehler("Material 'b9' gibt es im Projekt nicht.")),
                         "Material 'b9' gibt es im Projekt nicht.")

    def test_in_einer_anderen_sprache(self):
        """Der Ort bleibt Stufe für Stufe ein Satz; bis 2026-12-12 war er deutscher Text."""
        from opencivil.core.sprache import T, meldung_von
        from opencivil.projekt.meldung import im_projekt, ort, ort_unter, projekt_ort

        class Platte:
            BEZEICHNUNG = T("Platte")

        wo = ort(Platte, {"name": "Decke"})
        fehler = ProjektFehler(T("noch keine Bewehrung."),
                               wo=ort_unter(wo, T("Lage {nummer}", nummer=2)))
        self.assertEqual(str(fehler), "Platte 'Decke', Lage 2: noch keine Bewehrung.")
        self.assertEqual(meldung_von(fehler).auf("xx"),
                         "‹Platte›‹ '›Decke‹'›, ‹Lage ›2‹: ›‹noch keine Bewehrung.›")
        self.assertEqual(fehler.grund_bei(wo).auf("xx"), "‹Lage ›2‹: ›‹noch keine Bewehrung›")
        with self.assertRaises(ProjektFehler) as gefangen, im_projekt(projekt_ort({}, 1)):
            raise fehler
        self.assertEqual(gefangen.exception.wo.stufen[0].auf("xx"), "‹Projekt ›2")
        self.assertEqual(str(gefangen.exception),
                         "Projekt 2, Platte 'Decke', Lage 2: noch keine Bewehrung.")

    def test_der_grund_an_seiner_stelle(self):
        fehler = ProjektFehler("undrainiert braucht s_u,k über null.", wo="Pfahl 'P', Schicht 2")
        for wo, text in (
                ("Pfahl 'P', Schicht 2", "undrainiert braucht s_u,k über null"),
                ("Pfahl 'P'", "Schicht 2: undrainiert braucht s_u,k über null"),
                ("Pfahl 'Pf'", "Pfahl 'P', Schicht 2: undrainiert braucht s_u,k über null")):
            with self.subTest(wo=wo):
                self.assertEqual(fehler.grund_bei(wo), text)


class TestFeldtypen(unittest.TestCase):
    """Was jedes Feld hält -- für wer ohne Maske schreibt, den MCP-Zugang."""

    def test_blaetter_wahlen_und_listen(self):
        typen = feldtypen(QuerschnittEintrag)
        self.assertEqual(typen["h"], {"art": "zahl"})
        self.assertEqual(typen["zwaengung"], {"art": "ja/nein"})
        self.assertEqual(typen["rissanforderung"],
                         {"art": "wahl", "wahl": [r.value for r in Rissanforderung]})
        self.assertEqual(typen["kombinationen"],
                         {"art": "liste", "von": {"art": "eintrag", "klasse": "kombination"}})
        self.assertEqual(typen["querkraftkurve_normalkraft"], {"art": "zahl", "leer": True})

    def test_eine_teilmenge_ihrer_wahl(self):
        """Ein Posten in mm oder Stk -- die übrigen Linienarten nimmt sein Feld nicht."""
        self.assertEqual(feldtypen(PostenEintrag)["art"], {"art": "wahl", "wahl": ["teilung", "anzahl"]})


if __name__ == "__main__":
    unittest.main()
