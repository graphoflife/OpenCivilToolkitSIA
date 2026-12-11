"""
Der Durchstanznachweis (opencivil.durchstanzen.nachweis und .mit_bewehrung).

Eine Innenstütze gegen die Gleichungen (58) bis (60) von Hand, die Näherungen
für k_e je Lage, die Ovalstütze, Decke und Bodenplatte, die Wand in
Näherungsstufe 2, Aussparungen aus Knoten; die Durchstanzbewehrung mit
ancoPLUS -- Höhe, Abstände, Leisten, die Gleichungen (66) bis (70) und der
äussere Schnitt nach Figur 26 --, die Breite der Stützstreifen am Rand
(Figur 25), die Prüfungen der Eingabe und was die Oberflaeche davon zu sehen
bekommt.
"""

import math
import unittest
from itertools import accumulate, product

from opencivil.bericht.zusammenfassung import angaben, nachweistabelle, zusammenfassen
from opencivil.core.nachweis import OHNE_EINWIRKUNG
from opencivil.durchstanzen import produkte
from opencivil.durchstanzen.bewehrung import (
    Leiste, Vorschlag, aeussere_kandidaten, anrechenbar, bemessen, leisten_anordnen, setzen,
    vor_dem_schnitt,
)
from opencivil.durchstanzen.flaeche import Lage, Stuetzenform
from opencivil.durchstanzen.pruefung import beiwert_k_e, kreisdurchmesser, spannung, tabelle_21
from opencivil.durchstanzen.schnitt import (
    Schatten, Stuetzenflaeche, kandidaten_stuetze, nachweisschnitt, schatten_am_schnitt,
)
from opencivil.durchstanzen.stelle import KeArt, Naeherungsstufe, eingaben_fuer
from opencivil.durchstanzen.systeme import Durchstanzsystem
from opencivil.querschnitt.geometrie import abstand_strecke_polygon
from opencivil.projekt import DurchstanzEintrag, Projekt, ProjektFehler
from opencivil.web import dienst
from opencivil.web.katalogdaten import katalog
from opencivil.web.durchstanzdaten import situation
from tests.unfertig import meldung

#: C30/37 und B500B nach SIA 262 -- τ_cd = 0.3·√f_ck / γ_c, f_yd = f_sk / γ_s.
TAU_CD = 0.3 * math.sqrt(30.0) / 1.5
F_YD = 500.0 / 1.15
E_S = 200000.0

#: Die vier Urteile mit Durchstanzbewehrung (4.3.6.5.1), wie sie heissen.
MIT = ("mit Durchstanzbewehrung", "Verformungsvermögen", "Betondruckdiagonale",
       "ausserhalb der Durchstanzbewehrung")


def projekt(**felder):
    """
    Ein Projekt mit einer Durchstanzstelle -- C30/37, B500B, c = 30 mm, sonst
    die Vorgaben. Die Handrechnungen hier gelten für 30 mm, die Vorgabe bis
    2026-11-27.
    """
    p = Projekt(name="Probe")
    beton, stahl = p.beton("C30/37"), p.stahl("B500B")
    p.durchstanzen("S", beton.kennung, stahl.kennung, **{"c": 30.0, **felder})
    return p


def rechnen(p):
    """Aufbau, Lösung, Befund und Urteil der ersten Durchstanzstelle."""
    aufbau = p.aufbauen()
    loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
    nachweis = aufbau.feld("durchstanzen")[p.durchstanzstellen[0].kennung]
    urteil = next(u for u in loesung.urteile if u.raum == nachweis.id)
    return aufbau, loesung, loesung.befunde[nachweis.id], urteil


def texte(loesung):
    """Was das Protokoll in Worten sagt -- Titel, Erklärungen und Hinweise."""
    return " ".join(str(getattr(b, "titel", "") or getattr(b, "text", ""))
                    for b in loesung.protokoll.bloecke)


def ergebnis(loesung, name):
    """Das Ergebnis des Zwischenwerts ``name``, wie es in der Herleitung steht."""
    return next(b.formelzeile.ergebnis for b in loesung.protokoll.bloecke
                if getattr(b, "wert_id", "").endswith(f".{name}"))


class TestOhneEinwirkung(unittest.TestCase):
    """
    Eine frische Stelle, V_d = 0: kein Nachweis, und die Zusammenfassung sagt
    es mit dem Satz aller Nachweise -- bis 2026-11-19 stand «erfüllt, ∞» da.
    Der Grundriss bekommt seinen Schnitt trotzdem.
    """

    def test_ohne_stuetzenkraft(self):
        _, loesung, befund, urteil = rechnen(projekt(V_d=0.0))
        self.assertTrue(urteil.erfuellt)
        self.assertTrue(math.isinf(urteil.erfuellungsgrad.si))
        self.assertEqual(urteil.hinweis, OHNE_EINWIRKUNG)
        self.assertIn(OHNE_EINWIRKUNG, texte(loesung))
        self.assertTrue(befund.umriss)

    def test_der_grundriss_sagt_es_auch(self):
        """
        Unter dem Bild steht derselbe Satz -- bis 2026-11-27 stand dort
        «V_d = 0 ≤ V_Rd,c = 866.7 kN – erfüllt, α = ∞».
        """
        p = projekt(V_d=0.0)
        aufbau, loesung, _, _ = rechnen(p)
        legende = situation(aufbau, p.durchstanzstellen[0].kennung, loesung)["legende"]
        self.assertEqual(legende[-1], [{"text": OHNE_EINWIRKUNG}])
        self.assertNotIn("infty", str(legende))


class TestInnenstuetzeVonHand(unittest.TestCase):
    """400 × 400 mm, h = 280 mm, ⌀16 @ 150 in x aussen, Näherungsstufe 1."""

    @classmethod
    def setUpClass(cls):
        cls.aufbau, cls.loesung, cls.befund, cls.urteil = rechnen(
            projekt(b_x=400, b_y=400, stufe="1", V_d=800.0))

    def test_statische_hoehe(self):
        """d_x = 280 − 30 − 8, d_y = 280 − 30 − 16 − 8; d ist ihr Mittel, d_v = d."""
        self.assertAlmostEqual(self.befund.d, (0.242 + 0.226) / 2)
        self.assertAlmostEqual(self.befund.innen.d_v, self.befund.d)

    def test_nachweisschnitt_mit_k_e(self):
        """u = k_e · (2·(b_x + b_y) + π·d_v), k_e = 0.9 für Innenstützen."""
        self.assertEqual(self.befund.innen.k_e, 0.9)
        self.assertAlmostEqual(self.befund.innen.u, 0.9 * (1.6 + math.pi * 0.234), places=4)

    def test_rotation_in_stufe_1(self):
        """ψ = 1.5 · r_s/d · f_yd/E_s mit r_s = 0.22 · l (60)."""
        psi = 1.5 * 0.22 * 7.0 / 0.234 * F_YD / E_S
        self.assertAlmostEqual(self.befund.psi, psi, places=6)

    def test_widerstand(self):
        """k_r nach (59) mit k_g = 1.2 (D_max = 32), V_Rd,c = k_r · τ_cd · d_v · u (58)."""
        psi = 1.5 * 0.22 * 7.0 / 0.234 * F_YD / E_S
        k_r = 1.0 / (0.45 + 0.18 * psi * 234.0 * 1.2)
        self.assertAlmostEqual(self.befund.k_r, k_r, places=5)
        V_Rd = k_r * TAU_CD * 234.0 * 0.9 * (1600.0 + math.pi * 234.0)
        self.assertAlmostEqual(self.befund.V_Rd_c, V_Rd, delta=1.0)

    def test_grad_ohne_bewehrung(self):
        """Der Erfüllungsgrad ist der Widerstand durch die Querkraft -- hier unter eins."""
        grad = next(w.groesse.si for k, w in self.loesung.werte.items()
                    if k.endswith("ohne.erfuellungsgrad"))
        self.assertAlmostEqual(grad, self.befund.V_Rd_c / 800e3, places=6)
        self.assertLess(grad, 1.0)


class TestDurchstanzbewehrung(unittest.TestCase):
    """Dieselbe Innenstütze mit V_d = 800 kN: der Beton allein reicht nicht."""

    @classmethod
    def setUpClass(cls):
        cls.aufbau, cls.loesung, cls.befund, _ = rechnen(projekt(b_x=400, b_y=400, V_d=800.0))
        cls.urteile = {u.fall: u for u in cls.loesung.urteile}
        cls.b = cls.befund.leisten

    def test_vier_urteile_statt_einem(self):
        """
        4.3.6.5.1: drei Nachweise, der erste geteilt in den Beitrag der
        Bewehrung (68) und das Verformungsvermögen (67).
        """
        self.assertEqual(set(self.urteile), {"mit Durchstanzbewehrung", "Verformungsvermögen",
                                             "Betondruckdiagonale",
                                             "ausserhalb der Durchstanzbewehrung"})
        self.assertTrue(all(u.erfuellt for u in self.urteile.values()))

    def test_vorschlag(self):
        """Typ «D», ⌀10, h_A = 280 − 30 − 30 auf …5 mm abgerundet, Abstände ab 0.375·d."""
        v = self.b.vorschlag
        self.assertTrue(self.b.reicht)
        self.assertIsNone(self.befund.pilz)
        self.assertEqual(v.typ.buchstabe, "X")
        self.assertAlmostEqual(v.h_A, 0.215)
        self.assertEqual(v.abstaende[:3], (0.085, 0.14, 0.14))
        self.assertRegex(v.name, r"^\d+ × ancoPLUS DX\d-0215$")

    def test_beitrag_der_bewehrung_von_hand(self):
        """(68) und (69): V_Rd,s = ΣA_sw · k_e · σ_sd, zwei Anker je Leiste im Bereich."""
        v = self.b.vorschlag
        f_ctm = 2.9
        sigma = min(E_S * self.befund.psi / 6 * (1 + f_ctm / F_YD * 234.0 / 10.0), F_YD)
        self.assertAlmostEqual(self.b.sigma_sd / 1e6, sigma, places=3)
        A_sw = len(v.leisten) * 2 * math.pi * 10.0 ** 2 / 4
        self.assertEqual(v.anrechenbar, 2)
        self.assertAlmostEqual(self.b.V_Rd_s, A_sw * 0.9 * sigma, delta=1.0)

    def test_druckdiagonale_mit_dem_faktor_des_produkts(self):
        """(70) mit k_sys zwischen 3.0 (c_v ≤ d/10) und 2.0 (c_v ≥ d/6): c_v = 30 mm, d = 234 mm."""
        k_sys = 3.0 + (0.030 - 0.0234) / (0.234 / 6 - 0.0234) * (2.0 - 3.0)
        self.assertAlmostEqual(self.b.k_sys, k_sys, places=6)
        self.assertAlmostEqual(self.b.V_Rd_max, min(k_sys * self.befund.k_r, 3.5) * TAU_CD
                               * 234.0 * self.befund.innen.u * 1e3, delta=1.0)

    def test_ausserhalb_mit_d_v_out(self):
        """4.3.6.5.10: d_v,out = d − c_v; V_Rd,c,out = k_r · τ_cd · d_v,out · u_out."""
        self.assertAlmostEqual(self.b.aussen.d_v, 0.234 - 0.030)
        self.assertAlmostEqual(self.b.V_Rd_c_aussen, self.befund.k_r * TAU_CD * 204.0
                               * self.b.aussen.u * 1e3, delta=1.0)

    def test_ohne_bewehrung_steht_als_grad_da(self):
        """Der Grad ohne Bewehrung bleibt als Wert, ein Urteil fällt er nicht mehr."""
        grad = next(w for k, w in self.loesung.werte.items() if k.endswith("ohne.erfuellungsgrad"))
        self.assertAlmostEqual(grad.groesse.si, self.befund.V_Rd_c / self.befund.innen.V_d_red)
        self.assertNotIn("ohne Durchstanzbewehrung", self.urteile)

    def test_zu_viel_last_bricht_die_druckdiagonale(self):
        """
        Mehr Bewehrung hilft nicht mehr: (70) geht nicht auf, auch kein Stahlpilz
        reicht, und die Herleitung sagt beides.
        """
        _, loesung, befund, _ = rechnen(projekt(b_x=400, b_y=400, V_d=1600.0))
        urteile = {u.fall: u for u in loesung.urteile}
        self.assertFalse(urteile["Betondruckdiagonale"].erfuellt)
        self.assertFalse(befund.leisten.diagonale_haelt)
        self.assertIsNone(befund.pilz)
        self.assertIn("Betondruckdiagonale an der gestützten Fläche bricht", texte(loesung))
        self.assertIn("Auch kein ZEUS-Stahlpilz reicht", texte(loesung))

    def test_genug_beton_braucht_keine_bewehrung(self):
        """Ein Urteil ohne Bewehrung; die Grade mit Bewehrung unbeschränkt."""
        _, loesung, befund, urteil = rechnen(projekt(V_d=100.0))
        self.assertIsNone(befund.leisten)
        self.assertIsNone(befund.pilz)
        self.assertEqual([u.fall for u in loesung.urteile], ["ohne Durchstanzbewehrung"])
        grade = [w.groesse.si for k, w in loesung.werte.items()
                 if k.endswith(("mit.erfuellungsgrad", "aussen.erfuellungsgrad"))]
        self.assertTrue(grade and all(math.isinf(g) for g in grade))
        self.assertIn("Sicherung gegen Totaleinsturz", texte(loesung))

    def test_an_der_wand_noch_kein_vorschlag(self):
        _, loesung, befund, urteil = rechnen(projekt(lage="wandende", V_d=500.0))
        self.assertIsNone(befund.leisten)
        self.assertIsNone(befund.pilz)
        self.assertFalse(urteil.erfuellt)
        self.assertIn("schlägt das Werkzeug noch keine Durchstanzbewehrung vor", texte(loesung))

    def test_am_rand_nur_leisten_in_der_platte(self):
        """Keine Leiste ragt über den Rand: jeder Anker liegt um c_nom innerhalb."""
        befund = rechnen(projekt(lage="rand", a_y=0, V_d=300.0))[2]
        v = befund.leisten.vorschlag
        anker = [p for l in v.leisten for p in l.anker(v.radien)]
        self.assertTrue(anker)
        self.assertTrue(all(p[1] >= -0.15 + 0.030 - 1e-9 for p in anker))

    def test_anker_aus_b500b_auch_bei_b700b(self):
        """4.3.6.5.4: in (67) und (69) gilt die Fliessgrenze der Anker, nicht die der Platte."""
        p = Projekt(name="Probe")
        beton, stahl = p.beton("C30/37"), p.stahl("B700B")
        p.durchstanzen("S", beton.kennung, stahl.kennung, b_x=400, b_y=400, V_d=800.0)
        b = rechnen(p)[2].leisten
        self.assertAlmostEqual(b.f_yd / 1e6, F_YD)
        self.assertLessEqual(b.sigma_sd / 1e6, F_YD + 1e-9)

    def test_koepfe_genuegend_verankert(self):
        """5.5.3.11: c_v = 30 mm ≤ d_v/6 = 39 mm -- (68) und (70) ungemindert."""
        self.assertEqual(self.b.eta, 1.0)
        self.assertIn("genügend verankert", texte(self.loesung))

    def test_zu_tiefe_koepfe_mindern_68_und_70(self):
        """5.5.3.11: h = 220 mm gibt d_v = 174 mm, c_v = 30 mm > d_v/6 = 29 mm -- 30 % weniger."""
        _, loesung, befund, _ = rechnen(projekt(h=220, b_x=300, b_y=300, V_d=400.0))
        b = befund.leisten
        self.assertAlmostEqual(befund.innen.d_v, 0.174)
        self.assertEqual(b.eta, 0.7)
        self.assertAlmostEqual(b.V_Rd_s, 0.7 * b.A_sw * 0.9 * b.sigma_sd, delta=1.0)
        self.assertAlmostEqual(b.V_Rd_v, b.A_sw * 0.9 * b.f_yd, delta=1.0)
        self.assertAlmostEqual(b.V_Rd_max, 0.7 * min(b.k_sys * befund.k_r, 3.5) * TAU_CD
                               * 174.0 * befund.innen.u * 1e3, delta=1.0)
        self.assertIn("30 % weniger", texte(loesung))

    def test_aussen_eigenes_k_e_nach_57(self):
        """
        4.3.6.5.10 verweist auf 4.3.6.2.3: k_e nach (57) mit der Fläche und dem
        Schwerpunkt des äusseren Schnitts. Die Resultierende liegt in der
        Stützenachse, im Ursprung; an der Randstütze ist k_e aussen kleiner.
        """
        _, loesung, befund, _ = rechnen(projekt(lage="rand", ke="exzentrizitaet", a_y=0, b_x=400,
                                                b_y=400, V_d=400.0))
        a = befund.leisten.aussen.auswertung
        k_e = beiwert_k_e(math.hypot(*a.schwerpunkt), kreisdurchmesser(a.flaeche))
        self.assertAlmostEqual(befund.leisten.aussen.k_e, k_e)
        self.assertLess(befund.leisten.aussen.k_e, befund.innen.k_e - 0.05)
        # Die Herleitung zeigt das k_e, mit dem geprüft ist -- innen und aussen.
        self.assertEqual(ergebnis(loesung, "k_e"), f"{befund.innen.k_e:.3f}")
        self.assertEqual(ergebnis(loesung, "out_k_e"), f"{befund.leisten.aussen.k_e:.3f}")

    def test_hinweis_wo_das_produkt_tabelle_21_ueberschreitet(self):
        """
        5.5.3.8, Tabelle 21: bei d = 404 mm höchstens 200 + d/6 = 267 mm zwischen
        den Reihen; das Produkt stellt sie 0.75·d = 300 mm auseinander.
        """
        _, loesung, befund, _ = rechnen(projekt(h=450, b_x=400, b_y=400, V_d=2500.0))
        self.assertAlmostEqual(max(befund.leisten.vorschlag.abstaende), 0.300)
        self.assertIn("Tabelle 21 weniger zu", texte(loesung))


class TestLeistenAnAussparungen(unittest.TestCase):
    """
    Eine Leiste ist Stahl vom Rand der Stütze bis zum letzten Anker: sie läuft
    durch keine Aussparung, auch nicht zwischen zwei Ankern, und hält die
    Überdeckung. Im Schatten einer Aussparung liegt keine (Figur 23d).
    """

    #: Eine Leiste an der Oberkante einer Stütze 400 × 400, nach oben.
    LEISTE = Leiste((0.0, 0.2), (0.0, 1.0))
    RADIEN = (0.085, 0.225, 0.365, 0.54)

    def gesetzt(self, aussparung, angerechnet=2, schatten=()):
        return setzen([self.LEISTE], self.RADIEN, angerechnet, raender=(),
                      aussparungen=[aussparung], schatten=schatten, achse=(0.0, 0.0),
                      ueberdeckung=0.03)

    def test_nicht_durch_einen_schlitz_zwischen_zwei_ankern(self):
        """Kein Anker liegt im Schlitz, die Leiste liefe trotzdem hindurch."""
        schlitz = [(-0.06, 0.33), (0.06, 0.33), (0.06, 0.36), (-0.06, 0.36)]
        self.assertEqual(self.gesetzt(schlitz), [])
        kurz = self.gesetzt(schlitz, angerechnet=1)
        self.assertEqual([l.anzahl for l in kurz], [1])

    def test_endet_vor_der_aussparung(self):
        """Die Leiste behält die Anker, die die Überdeckung zur Aussparung halten."""
        weiter = [(-0.05, 0.70), (0.05, 0.70), (0.05, 0.80), (-0.05, 0.80)]
        (leiste,) = self.gesetzt(weiter)
        self.assertEqual(leiste.anzahl, 3)
        self.assertEqual(len(leiste.anker(self.RADIEN)), 3)

    def test_nicht_im_schatten(self):
        weit_weg = [(5.0, 5.0), (5.1, 5.0), (5.1, 5.1)]
        self.assertEqual(len(self.gesetzt(weit_weg)), 1)
        oben = Schatten(math.radians(80), math.radians(100))
        self.assertEqual(self.gesetzt(weit_weg, schatten=[oben]), [])

    def test_ganze_stelle(self):
        """Ein Schlitz quer vor der Stütze: keine Leiste kommt ihm näher als c_nom."""
        p = projekt(b_x=400, b_y=400, V_d=700.0)
        p.durchstanzstellen[0].aussparung([[-60, 330], [60, 330], [60, 360], [-60, 360]])
        befund = rechnen(p)[2]
        v = befund.leisten.vorschlag
        schlitz = [(-0.06, 0.33), (0.06, 0.33), (0.06, 0.36), (-0.06, 0.36)]
        for l in v.leisten:
            self.assertGreaterEqual(abstand_strecke_polygon(l.wurzel, l.anker(v.radien)[-1], schlitz),
                                    0.03 - 1e-9)
        schatten = schatten_am_schnitt([schlitz], befund.innen.auswertung.kandidat.stuecke,
                                       d_v=befund.innen.d_v, achse=(0.0, 0.0))
        self.assertEqual(len(schatten), 1)
        for l in v.leisten:
            for x, y in l.anker(v.radien)[:2]:
                self.assertFalse(schatten[0].enthaelt(math.atan2(y, x)))

    def test_name_mit_gekuerzten_leisten(self):
        """Verschieden lange Leisten sind verschiedene Typen: «… + 1 × … DX2-0215»."""
        typ = produkte.ANKERTYPEN[0]
        leisten = (Leiste((0, 0), (1, 0), 3), Leiste((0, 0), (0, 1), 3), Leiste((0, 0), (-1, 0), 2))
        v = Vorschlag(Durchstanzsystem.ANCOPLUS.regeln, typ, 0.215, (0.085, 0.14, 0.14),
                      leisten, 2, None)
        self.assertEqual(v.name, "2 × ancoPLUS DX3-0215 + 1 × ancoPLUS DX2-0215")


class TestStahlpilz(unittest.TestCase):
    """V_d = 1000 kN: die Druckdiagonale an der Stütze bricht, ein ZEUS mit Leisten hält."""

    @classmethod
    def setUpClass(cls):
        cls.aufbau, cls.loesung, cls.befund, _ = rechnen(projekt(b_x=400, b_y=400, V_d=1000.0))

    def test_der_kleinste_pilz_der_reicht(self):
        pilz = self.befund.pilz.pilz
        self.assertEqual((pilz.art, pilz.s, pilz.g), ("Doppelkreuz", 0.730, 0.150))
        self.assertLessEqual(pilz.h, 0.280 - produkte.PILZ_OBEN - produkte.PILZ_UNTEN)

    def test_vier_urteile_um_den_pilz(self):
        """4.3.6.6.2: ausserhalb des Pilzes die Nachweise nach 4.3.6.3 bis 4.3.6.5."""
        faelle = [u.fall for u in self.loesung.urteile]
        self.assertEqual(faelle, ["mit Durchstanzbewehrung um den Stahlpilz",
                                  "Verformungsvermögen um den Stahlpilz",
                                  "Betondruckdiagonale um den Stahlpilz",
                                  "ausserhalb der Durchstanzbewehrung um den Stahlpilz"])
        self.assertTrue(all(u.erfuellt for u in self.loesung.urteile))

    def test_gestuetzte_flaeche_bis_an_die_stege(self):
        """Die Fläche des Pilzes reicht bis an die Enden der Stege; d_v bis zu seiner Unterkante."""
        umriss = self.befund.pilz.umriss
        self.assertAlmostEqual(max(x for x, _ in umriss), 0.365)
        self.assertAlmostEqual(self.befund.pilz.pruefung.d_v, 0.234 - produkte.PILZ_UNTEN)
        self.assertIn("bestätigt der Hersteller", texte(self.loesung))

    def test_leisten_um_den_pilz(self):
        """Die Leisten wurzeln am Rand des Pilzes; ihr innerer Schnitt ist der um ihn."""
        leisten = self.befund.leisten
        self.assertTrue(leisten.reicht)
        self.assertIs(leisten.innen, self.befund.pilz.pruefung)
        v = leisten.vorschlag
        wurzeln = [l.wurzel for l in v.leisten]
        self.assertTrue(all(max(abs(x), abs(y)) >= 0.2 for x, y in wurzeln))


class TestAnordnung(unittest.TestCase):
    """Die Regeln von ancoPLUS (produkte.py) und die Leisten um die Stütze (bewehrung.py)."""

    def test_ankerhoehe_wie_die_beispiele_von_ancotech(self):
        """h 300, c 25/25 → 245 mm; h 350 → 295 mm; h 280, c 30/30 → 215 mm."""
        self.assertAlmostEqual(produkte.ankerhoehe(0.300, 0.025, 0.025), 0.245)
        self.assertAlmostEqual(produkte.ankerhoehe(0.350, 0.025, 0.025), 0.295)
        self.assertAlmostEqual(produkte.ankerhoehe(0.280, 0.030, 0.030), 0.215)

    def test_abstaende_nicht_konstant(self):
        """0.375·d, bis zum dritten Anker 0.60·d, danach 0.75·d -- auf 5 mm abgerundet."""
        self.assertEqual(produkte.abstaende(0.234, 5), (0.085, 0.14, 0.14, 0.175, 0.175))

    def test_anrechenbar_zwischen_0_35_und_1_d_v(self):
        radien = tuple(accumulate(produkte.abstaende(0.234, 4)))
        self.assertEqual(anrechenbar(radien, 0.234), 2)

    def test_acht_leisten_um_eine_stuetze_300(self):
        """Wie im Beispiel von AncoTech: 8 Leisten, je zwei an den Enden jeder Seite."""
        d = 0.259
        radien = tuple(accumulate(produkte.abstaende(d, 2)))
        stuetze = Stuetzenflaeche(((-0.15, -0.15), (0.15, -0.15), (0.15, 0.15), (-0.15, 0.15)))
        leisten = leisten_anordnen(kandidaten_stuetze(stuetze, radien[1], 1e9)[0].stuecke,
                                   radien[1], 1.5 * d)
        self.assertEqual(len(leisten), 8)

    def test_leisten_beim_zweiten_anker_hoechstens_1_5_d_v_auseinander(self):
        """
        5.5.3.9 misst in d_v: um einen Stahlpilz ist d_v kleiner als d, und die
        Suche stellt die Leisten dichter -- hier d_v = 150 mm bei d = 234 mm.
        """
        d, d_v = 0.234, 0.150
        rund = Stuetzenflaeche(((0.0, 0.0),), 0.25)

        class Reicht:
            """Die Prüfung eines Vorschlags, der alles erfüllt."""
            traegt = aussen_reicht = True

            def __init__(self, vorschlag):
                self.vorschlag = vorschlag

        v = bemessen(system=Durchstanzsystem.ANCOPLUS.regeln,
                     d=d, d_v=d_v, d_v_out=d - 0.030, h_A=0.215,
                     r_2_zu=lambda r: kandidaten_stuetze(rund, r, 1e9)[0].stuecke,
                     umriss=rund.umriss(), innen=kandidaten_stuetze(rund, d_v / 2, 1e9)[0].stuecke,
                     raender=(), aussparungen=(), schatten=(),
                     achse=(0.0, 0.0), ueberdeckung=0.030, pruefen=Reicht).vorschlag
        zweite = [l.anker(v.radien)[1] for l in v.leisten]
        abstaende = [math.dist(zweite[i - 1], zweite[i]) for i in range(len(zweite))]
        self.assertLessEqual(max(abstaende), 1.5 * d_v + 1e-9)

    def test_nur_leisten_vor_zaehlenden_teilen_zaehlen(self):
        """
        Eine Stütze 400 × 2000 mm, d_v = 200 mm: vom Schnitt zählen an den
        langen Seiten nur je 300 mm von den Ecken her (Figur 23a). Je lange
        Seite stehen 8 Leisten, 2000/7 mm auseinander; die 4 mittleren queren
        den Schnitt, wo er nicht zählt -- sie stehen, zählen aber nicht in (68).
        """
        lang = Stuetzenflaeche(((-0.2, -1.0), (0.2, -1.0), (0.2, 1.0), (-0.2, 1.0)))
        d_v = 0.2
        alle = leisten_anordnen(kandidaten_stuetze(lang, 0.3, 1.5 * d_v)[0].stuecke, 0.3, 0.3)
        innen = kandidaten_stuetze(lang, d_v / 2, 1.5 * d_v)[0].stuecke
        nicht = [l.wurzel for l in vor_dem_schnitt(alle, innen, d_v / 2) if not l.zaehlt]
        self.assertEqual(len(nicht), 8)
        for x, y in nicht:
            self.assertAlmostEqual(abs(x), 0.2)
            self.assertLess(abs(y), 0.5)

    def test_tabelle_21(self):
        """Unter d = 140 mm nichts; eine Grenze gehört zur Zeile darunter."""
        self.assertIsNone(tabelle_21(0.139))
        for d, phi, s_1 in ((0.140, 12, 0.6 * 140), (0.160, 12, 0.6 * 160),
                            (0.161, 14, 0.66 * 161), (0.340, 20, 0.75 * 340),
                            (0.341, 26, 200 + 341 / 6), (0.601, 30, 200 + 601 / 6)):
            with self.subTest(d=d):
                grenzen = tabelle_21(d)
                self.assertAlmostEqual(grenzen.durchmesser, phi * 1e-3)
                self.assertAlmostEqual(grenzen.s_1, s_1 * 1e-3)

    def test_aeusserer_schnitt_zaehlt_zwischen_ankern_hoechstens_3_d_v_out(self):
        """
        Figur 26: vier Leisten im Kreuz um eine dünne Stütze -- von jeder der
        vier langen Geraden zwischen den äussersten Ankern zählen 2 × 1.5·d_v,out,
        dazu die vier Viertelkreise um die Anker.
        """
        d_v_out = 0.2
        radien = (0.1, 0.25, 0.4, 0.55, 0.7, 0.85)
        stuetze = Stuetzenflaeche(((0.0, 0.0),), 0.01)
        r_2 = stuetze.radius + radien[1]
        leisten = leisten_anordnen(kandidaten_stuetze(stuetze, radien[1], 1e9)[0].stuecke,
                                   radien[1], 1.42 * r_2)
        self.assertEqual(len(leisten), 4)
        schnitt = nachweisschnitt(aeussere_kandidaten(leisten, radien, stuetze.umriss(), (), d_v_out),
                                  d_v=d_v_out, achse=(0.0, 0.0))
        self.assertAlmostEqual(schnitt.u, 4 * 2 * 1.5 * d_v_out + math.pi * d_v_out, delta=0.01)

    def test_spannung_hoechstens_f_yd(self):
        self.assertEqual(spannung(200e9, 0.1, 2.9e6, 435e6, 0.234, 0.010), 435e6)


class TestFormenUndLagen(unittest.TestCase):

    def test_k_e_nach_der_naeherung(self):
        """4.3.6.2.5: innen 0.9, Rand 0.7, Ecke 0.65, Wandende und Wandecke 0.75."""
        for lage, k_e in (("innen", 0.9), ("rand", 0.7), ("ecke", 0.65),
                          ("wandende", 0.75), ("wandecke", 0.75)):
            with self.subTest(lage=lage):
                self.assertEqual(rechnen(projekt(lage=lage, V_d=100.0))[2].innen.k_e, k_e)

    def test_ovalstuetze(self):
        """Zwei Geraden b_x − b_y und zwei Halbkreise mit dem Radius b_y/2 + d_v/2."""
        befund = rechnen(projekt(form="oval", b_x=900, b_y=300, V_d=100.0))[2]
        soll = 2 * 0.6 + math.pi * (0.3 + befund.innen.d_v)
        self.assertAlmostEqual(befund.innen.auswertung.in_der_platte, soll, places=3)
        self.assertAlmostEqual(befund.innen.u, 0.9 * soll, places=3)

    def test_rundstuetze(self):
        befund = rechnen(projekt(form="rund", D=400, V_d=100.0))[2]
        self.assertAlmostEqual(befund.innen.u, 0.9 * math.pi * (0.4 + befund.innen.d_v), places=3)

    def test_bodenplatte_zieht_die_bodenpressung_ab(self):
        """4.3.6.2.6: V_d,red = V_d − q_d · A im Schnitt; die Zugbewehrung liegt unten."""
        _, loesung, befund, _ = rechnen(projekt(plattenart="bodenplatte", V_d=1000.0, q_d=200.0))
        A = befund.innen.flaeche
        self.assertAlmostEqual(befund.innen.V_d_red, 1000e3 - 200e3 * A, places=3)
        self.assertIn("Bodenpressung innerhalb des Nachweisschnitts", texte(loesung))
        self.assertIn("Überdeckung der Zugbewehrung unten", texte(loesung))

    def test_stufe_2_m_sd_aus_der_ganzen_auflagerkraft(self):
        """
        (62) bis (65) mit V_d ohne Abzug (Benutzer, 2026-11-26): an der
        Innenstütze ohne Exzentrizität m_sd = V_d/8 = 150 kNm/m, nicht
        V_d,red/8. Die Bodenpressung im Schnitt zieht nur die Querkraft im
        Nachweis ab.
        """
        _, loesung, befund, urteil = rechnen(projekt(
            plattenart="bodenplatte", stufe="2", h=600, c=50, phi_x=20, s_x=150,
            phi_y=20, s_y=150, V_d=1200.0, q_d=150.0))
        self.assertLess(befund.innen.V_d_red, 1150e3)
        for r in befund.rotationen:
            self.assertAlmostEqual(r.m_sd, 1200e3 / 8.0, places=3)
        self.assertIn("m_sd kommt aus der ganzen Auflagerkraft", texte(loesung))
        self.assertEqual(urteil.begruendung,
                         f"V_d = {befund.innen.V_d_red / 1e3:.1f} kN ≤ "
                         f"V_Rd,c = {befund.V_Rd_c / 1e3:.1f} kN.")

    def test_ohne_flaechenlast_kein_satz_zum_abzug(self):
        """Ohne q_d ist V_d,red = V_d: der Satz zur ganzen Auflagerkraft fehlt."""
        loesung = rechnen(projekt(stufe="2", V_d=500.0))[1]
        self.assertNotIn("m_sd kommt aus der ganzen Auflagerkraft", texte(loesung))

    def test_einzellasten_sind_nicht_geprueft(self):
        """4.3.6.2.3: grau, dass Einzellasten nahe am Schnitt nicht geprüft sind -- ohne Last nicht."""
        self.assertIn("Nicht geprüft: Einzellasten über 0.2·V_d",
                      texte(rechnen(projekt(V_d=500.0))[1]))
        self.assertNotIn("Einzellasten", texte(rechnen(projekt(V_d=0.0))[1]))

    def test_wand_rechnet_in_stufe_2_wie_in_stufe_1(self):
        """Für Wände nennt 4.3.6.4.7 keine Momente: ψ wie in Stufe 1, und e fragt niemand."""
        zwei = rechnen(projekt(lage="wandende", stufe="2", V_d=300.0))
        eins = rechnen(projekt(lage="wandende", stufe="1", V_d=300.0))
        self.assertAlmostEqual(zwei[2].psi, eins[2].psi)
        self.assertIn("gerechnet wie in Näherungsstufe 1", texte(zwei[1]))
        stelle = zwei[0].teile["d1"].objekt
        self.assertNotIn("e_x", stelle.eingaben())

    def test_randstreifen_an_der_ecke_bis_zum_zweiten_rand(self):
        """
        Figur 25: an der Eckstütze 300 × 300 mit a = 0 reicht der Streifen innen
        b_sr/2 = 450 mm weit, aussen nur bis zum zweiten Rand, 150 mm -- 600 statt
        900 mm.
        """
        loesung = rechnen(projekt(lage="ecke", b_x=300, b_y=300, a_x=0, a_y=0, V_d=150.0))[1]
        self.assertEqual(ergebnis(loesung, "b_srx"), r"900\,\mathrm{mm}")
        self.assertEqual(ergebnis(loesung, "b_sx"), r"600\,\mathrm{mm}")
        self.assertEqual(ergebnis(loesung, "b_sy"), r"600\,\mathrm{mm}")

    def test_stufe_3_am_rand_r_s_mindestens_zwei_drittel_b_sr(self):
        """4.3.6.4.8: senkrecht zum Rand r_s ≥ 2/3 · b_sr = 2/3 · (300 + 2 · 300) = 600 mm."""
        befund = rechnen(projekt(lage="rand", a_y=0, stufe="3", r_sx=0.3, r_sy=0.3,
                                 m_sdx=50.0, m_sdy=50.0, V_d=200.0))[2]
        r_s = {r.richtung.value: r.r_s for r in befund.rotationen}
        self.assertAlmostEqual(r_s["x"], 0.3)
        self.assertAlmostEqual(r_s["y"], 0.6)

    def test_stufe_3_mit_momenten_von_hand(self):
        """1.2 statt 1.5 als erster Faktor in (60), r_s und m_sd wie eingegeben."""
        befund = rechnen(projekt(stufe="3", r_sx=1.6, r_sy=1.6, m_sdx=100.0, m_sdy=100.0,
                                 V_d=500.0))[2]
        x = next(r for r in befund.rotationen if r.richtung.value == "x")
        self.assertAlmostEqual(x.psi, 1.2 * 1.6 / befund.d * F_YD / E_S
                               * (x.m_sd / x.m_Rd) ** 1.5, places=8)


class TestAussparungen(unittest.TestCase):

    def test_aussparung_im_schatten(self):
        """Eine Aussparung neben der Stütze mindert u; k_e wie bei grossen Aussparungen 0.7."""
        p = projekt(V_d=500.0)
        p.durchstanzstellen[0].aussparung([[250, -100], [450, -100], [450, 100], [250, 100]])
        befund = rechnen(p)[2]
        self.assertGreater(befund.innen.auswertung.hinter_aussparungen, 0.1)
        self.assertEqual(befund.innen.k_e, 0.7)
        self.assertEqual(len(befund.aussparungen), 1)

    def test_gleiche_ecken_sind_ein_knoten(self):
        """Zwei Aussparungen an derselben Ecke teilen sich den Knoten -- wie im Zeichenfenster."""
        d = projekt().durchstanzstellen[0]
        d.aussparung([[500, 0], [700, 0], [700, 200]])
        d.aussparung([[700, 200], [900, 200], [900, 400]])
        self.assertEqual(len(d.knoten), 5)
        self.assertEqual([a.kennung for a in d.aussparungen], ["A1", "A2"])

    def test_aussparung_mit_zwei_ecken(self):
        p = projekt()
        p.durchstanzstellen[0].aussparung([[500, 0], [700, 0]])
        self.assertEqual(meldung(p), "Durchstanzen 'S': Aussparung A1: ein Polygon braucht "
                                     "mindestens drei Punkte.")

    def test_aussparung_mit_fehlendem_knoten(self):
        p = projekt()
        d = p.durchstanzstellen[0]
        d.aussparung([[500, 0], [700, 0], [700, 200]])
        d.aussparungen[0].knoten.append("K99")
        self.assertIn("die Knoten K99 gibt es nicht", meldung(p))


class TestEingaben(unittest.TestCase):

    def test_neu_ohne_einwirkung(self):
        neu = DurchstanzEintrag.neu(kennung="d1", name="S")
        self.assertEqual((neu.V_d, neu.q_d), (0.0, 0.0))
        self.assertEqual((neu.lage, neu.form), ("innen", "rechteck"))

    def test_unmoegliche_zahlen_vor_dem_rechnen(self):
        for felder, satz in (({"h": 0.0}, "Plattendicke h muss grösser als null sein"),
                             ({"V_d": -1.0}, "Auflagerkraft V_d kann nicht negativ sein"),
                             ({"b_x": 0.0}, "Stütze b_x muss grösser als null sein")):
            with self.subTest(felder=felder):
                self.assertIn(satz, meldung(projekt(**felder)))

    def test_eine_lage_die_es_nicht_gibt(self):
        with self.assertRaises(ProjektFehler) as fehler:
            projekt(lage="mitte")
        self.assertIn("'mitte' gibt es als 'lage' nicht", str(fehler.exception))

    def test_datei_hin_und_zurueck(self):
        p = projekt(lage="ecke", a_x=50, a_y=80, form="oval", b_x=600, b_y=300)
        p.durchstanzstellen[0].aussparung([[500, 0], [700, 0], [700, 200]])
        wieder = Projekt.aus_dict(p.als_dict())
        self.assertEqual(wieder.als_dict(), p.als_dict())
        self.assertEqual(wieder.durchstanzstellen[0].aussparungen[0].knoten, ["K1", "K2", "K3"])


class TestWasDieOberflaecheSieht(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        p = projekt(lage="rand", a_y=100, V_d=400.0)
        p.durchstanzstellen[0].aussparung([[300, 200], [500, 200], [500, 400], [300, 400]])
        cls.projekt = p
        cls.antwort = dienst.bearbeite("rechnen", {"projekt": p.als_dict()})

    def test_katalog(self):
        k = katalog()
        self.assertEqual(Projekt.neu().eintrag_anlegen("durchstanzstellen").h, 280.0)
        self.assertEqual(k["felder"]["durchstanz"]["l_x"]["einheit"], "m")
        self.assertEqual([f["wert"] for f in k["durchstanzen"]["formen"]],
                         ["rechteck", "rund", "oval"])
        self.assertEqual([f["wert"] for f in k["durchstanzen"]["lagen"]],
                         ["innen", "rand", "ecke", "wandende", "wandecke"])

    def test_die_maske_liest_dieselben_felder_wie_der_kern(self):
        """
        Die Maske zeigt die Vereinigung dessen, was der Katalog je Wahl nennt;
        das ist für jede Wahl, was der Nachweis liest.
        """
        k = katalog()["durchstanzen"]
        for lage, form, stufe, ke in product(Lage, Stuetzenform, Naeherungsstufe, KeArt):
            eintrag = next(l for l in k["lagen"] if l["wert"] == lage.value)
            ke_eintrag = next(x for x in k["ke"] if x["wert"] == ke.value)
            maske = (set(k["fest"]) | set(eintrag["masse"][form.value])
                     | set(eintrag["stufen"][stufe.value]) | set(ke_eintrag["eingaben"]))
            with self.subTest(lage=lage, form=form, stufe=stufe, ke=ke):
                self.assertEqual(maske, set(eingaben_fuer(lage.flaeche(form), stufe, ke)))

    def test_nach_dem_umschalten_sagt_der_schalter_was_zu_pruefen_ist(self):
        """
        Decke und Bodenplatte haben dieselben Vorgaben: die Zahlen bleiben
        stehen, aber c, c_v, q_d und die Biegebewehrung meinen nach dem
        Umschalten die andere Seite (Benutzer, 2026-11-19).
        """
        arten = {w["wert"]: w["umgeschaltet"] for w in katalog()["durchstanzen"]["plattenarten"]}
        self.assertEqual(arten["bodenplatte"],
                         "c, c_v, q_d und die Biegebewehrung gelten jetzt für die Bodenplatte – prüfen.")
        self.assertIn("für die Decke", arten["decke"])

    def test_kurztext_der_liste(self):
        lagen = {l["wert"]: l for l in katalog()["durchstanzen"]["lagen"]}
        self.assertEqual(lagen["rand"]["kurz"]["rund"], "⌀{D} mm")
        self.assertEqual(lagen["wandecke"]["kurz"]["rechteck"], "Wand {t} mm")
        self.assertFalse(lagen["wandende"]["hat_form"])
        self.assertEqual(lagen["ecke"]["masse"]["oval"], ["b_x", "b_y", "a_x", "a_y"])

    def test_grundriss_in_mm(self):
        self.assertEqual(self.antwort.status, 200)
        s = self.antwort.daten["zeichendaten"]["d1"]
        self.assertEqual(len(s["raender"]), 1)
        rand = s["raender"][0]
        self.assertAlmostEqual(rand["punkt"][1], -250.0)
        self.assertAlmostEqual(rand["richtung"], math.pi / 2)
        self.assertEqual(s["aussparungen"], [[[300.0, 200.0], [500.0, 200.0], [500.0, 400.0],
                                              [300.0, 400.0]]])
        self.assertTrue(any(not l["zaehlt"] for l in s["schnitt"]))
        # Was ausgezogen ist, ist der Umfang, mit dem der Kern rechnet.
        aufbau = self.projekt.aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        innen = loesung.befunde[aufbau.feld("durchstanzen")["d1"].id].innen
        self.assertAlmostEqual(innen.u * 1e3, innen.k_e * (
            sum(math.dist(p, q) for l in s["schnitt"] if l["zaehlt"]
                for p, q in zip(l["punkte"], l["punkte"][1:]))), delta=2.0)

    def test_legende_aus_dem_kern(self):
        """
        Zahlen, Vergleich und Urteil der Legende schreibt der Kern, Text und
        Formeln getrennt -- die Oberfläche setzt sie nur. Hier reicht der
        Beton allein nicht.
        """
        zeilen = self.antwort.daten["zeichendaten"]["d1"]["legende"]
        self.assertTrue(all(set(z) in ({"text"}, {"mathe"}) for zeile in zeilen for z in zeile))
        self.assertIn({"mathe": r"1.5 \cdot d_v"}, zeilen[1])
        letzte = "".join(z.get("text", "") for z in zeilen[-1])
        self.assertIn("Nachweise erfüllt, kleinstes", letzte)

    def test_zusammenfassung(self):
        aufbau = self.projekt.aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        teil = next(b for b in zusammenfassen(aufbau, loesung).bauteile if b.kennung == "d1")
        kopf, tabelle = angaben(aufbau, "d1", loesung)
        self.assertEqual(kopf.titel, "Angaben zur Durchstanzstelle")
        self.assertIn("Randstütze, Decke", kopf.latex)
        self.assertEqual(tabelle.zeilen[0][0], "Wirksame statische Höhe")
        self.assertEqual([z[:2] for z in nachweistabelle(teil).zeilen],
                         [["Durchstanzen", "mit Durchstanzbewehrung"],
                          ["Durchstanzen", "Verformungsvermögen"],
                          ["Durchstanzen", "Betondruckdiagonale"],
                          ["Durchstanzen", "ausserhalb der Durchstanzbewehrung"]])
        self.assertIn("Durchstanzbewehrung", [z[0] for z in tabelle.zeilen])


class TestVorgabeDerUeberdeckung(unittest.TestCase):
    """
    Neue Platten und Durchstanzstellen beginnen mit c_nom = 35 mm, dem Wert
    für XC2 und XC3 nach Tabelle 18 (Benutzer, 2026-11-27); bis dahin 30 mm.
    """

    def test_neue_eintraege_beginnen_mit_35_mm(self):
        p = Projekt(name="Probe")
        beton, stahl = p.beton("C30/37"), p.stahl("B500B")
        platte = p.platte("Platte")
        stelle = p.durchstanzen("S", beton.kennung, stahl.kennung)
        self.assertEqual((platte.ueberdeckung_unten, platte.ueberdeckung_oben), (35.0, 35.0))
        self.assertEqual(stelle.c, 35.0)


if __name__ == "__main__":
    unittest.main()
