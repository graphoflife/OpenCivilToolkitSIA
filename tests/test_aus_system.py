"""
Die Nachweise einer Querschnittsanalyse aus einem Balkensystem (Plan vom
2026-11-27, Schritt 12): je Kombination die massgebenden Stellen der Stäbe
als Lastfälle -- gegen die Handrechnung, mit ihren Vorzeichen im Raum, und
was am Ort steht, wenn etwas fehlt.
"""

import unittest
from unittest import mock

from opencivil.einwirkungen.kombinationen import Grenzzustand
from opencivil.projekt import Projekt
from opencivil.projekt.aus_system import Stabwahl
from opencivil.projekt.datenfassung import art_der_kombinationen, stellen_nach_art
from opencivil.stabwerk import system as stabwerk_system
from opencivil.stabwerk.stellen import IN_DER_ANALYSE, aeusserste_stellen
from opencivil.web import diagrammdaten, dienst, speicher, zeichendaten
from tests.traeger import traeger


def mit_system(kombination: bool = True):
    """
    Der Einfeldträger von 6 m mit 10 kN/m, sein Querschnitt die Analyse
    «Träger» -- und die nimmt die Stellen dieses Systems: kein Kreis, die
    Werte der Analyse hängen an ihrer Zeichnung, nicht an ihren Lastfällen.
    """
    p = traeger()
    a = p.analyse("Träger")
    s = p.balkensysteme[0]
    s.linien[0].querschnitt = s.querschnitt_aus("Träger", "analyse", a).kennung
    if kombination:
        s.kombination("GZT", (s.lastfaelle[0], 1.35))
    a.aus_system.system = s.kennung
    return p, a, s


def aus_dem_system(p: Projekt, a):
    return p.aufbauen().bauteil(a.kennung).aus_system


TRAG = Grenzzustand.TRAGSICHERHEIT


def stellen_von(p: Projekt, a):
    """Die Stellen der Tragsicherheit, je mit ihrem Namen."""
    return aus_dem_system(p, a).stellen[TRAG]


class TestStellen(unittest.TestCase):
    def test_einfeldtraeger_gegen_die_handrechnung(self):
        """max M = 1.35 · 10 · 6²/8 = 60.75 kNm in der Mitte, max V = 1.35 · 30 = 40.5 kN am Lager."""
        p, a, _ = mit_system()
        aus = aus_dem_system(p, a)
        self.assertEqual(aus.staebe, ["L1"])
        self.assertEqual([n for n, _ in aus.stellen[TRAG]],
                         ["GZT, L1 bei x = 3.00 m", "GZT, L1 bei x = 0.00 m"])
        self.assertEqual([s.gruende for _, s in aus.stellen[TRAG]], [("max M_y",), ("max |V_z|",)])
        feld, lager = aus.lastfaelle(TRAG)
        self.assertAlmostEqual(feld.M_y_Ed, 60.75, places=9)
        self.assertAlmostEqual(feld.V_z_Ed, 0.0, places=9)
        self.assertAlmostEqual(lager.V_z_Ed, 40.5, places=9)
        self.assertAlmostEqual(lager.M_y_Ed, 0.0, places=9)
        for fall in aus.lastfaelle(TRAG):
            for feld_ in ("N_Ed", "M_z_Ed", "V_y_Ed", "T_Ed"):
                self.assertEqual(getattr(fall, feld_), 0.0)

    def test_eine_stelle_mit_mehreren_gruenden(self):
        """Am Kragarm sind das kleinste M und das grösste |V| an der Einspannung: eine Stelle."""
        p, a, s = mit_system()
        s.lager.clear()
        s.lager_an((0, 0), "eingespannt")
        (name, stelle), = stellen_von(p, a)
        self.assertEqual(name, "GZT, L1 bei x = 0.00 m")
        self.assertEqual(stelle.gruende, ("min M_y", "max |V_z|"))
        self.assertAlmostEqual(stelle.werte["M_y"], -1.35 * 10e3 * 6 ** 2 / 2, delta=1e-6)
        self.assertAlmostEqual(abs(stelle.werte["V_z"]), 1.35 * 10e3 * 6, delta=1e-6)

    def test_an_einem_sprung_die_seite(self):
        """
        30 kNm in der Mitte: M springt dort von -15 auf +15 kNm oder umgekehrt
        -- je Seite eine Stelle, und der Name sagt die Seite. V ist überall
        5 kN: die vorderste Stelle, wo nichts springt.
        """
        p, a, s = mit_system(kombination=False)
        s.lastfaelle[0].name = "M"
        s.linien[0].lasten.clear()
        s.stablast(s.lastfaelle[0], s.linien[0], art="moment", wert=30.0, stelle=50.0)
        s.kombination("GZT", (s.lastfaelle[0], 1.0))
        stellen = dict(stellen_von(p, a))
        mitte = "GZT, L1 bei x = 3.00 m"
        self.assertEqual(set(stellen), {f"{mitte} links", f"{mitte} rechts", "GZT, L1 bei x = 0.00 m"})
        links, rechts = stellen[f"{mitte} links"], stellen[f"{mitte} rechts"]
        self.assertAlmostEqual(abs(links.werte["M_y"]), 15e3, delta=1e-6)
        self.assertAlmostEqual(links.werte["M_y"], -rechts.werte["M_y"], delta=1e-6)
        self.assertEqual({links.gruende, rechts.gruende}, {("max M_y",), ("min M_y",)})
        self.assertEqual(stellen["GZT, L1 bei x = 0.00 m"].gruende, ("max |V_z|",))
        self.assertAlmostEqual(abs(stellen["GZT, L1 bei x = 0.00 m"].werte["V_z"]), 5e3, delta=1e-6)

    def test_unter_einer_einzellast_beide_seiten(self):
        """
        40 kN bei 1.5 m: M = 0.75 · 40 · 1.5 = 45 kNm, links davon V = 30 kN,
        rechts -10 kN. Das grösste M gilt mit beiden.
        """
        p, a, s = mit_system(kombination=False)
        s.linien[0].lasten.clear()
        s.stablast(s.lastfaelle[0], s.linien[0], art="einzellast", wert=40.0, stelle=25.0)
        s.kombination("GZT", (s.lastfaelle[0], 1.0))
        stellen = dict(stellen_von(p, a))
        links, rechts = (stellen[f"GZT, L1 bei x = 1.50 m {s}"] for s in ("links", "rechts"))
        for stelle, v in ((links, 30e3), (rechts, -10e3)):
            self.assertEqual(stelle.gruende[0], "max M_y")
            self.assertAlmostEqual(stelle.werte["M_y"], 45e3, delta=1e-6)
            self.assertAlmostEqual(abs(stelle.werte["V_z"]), abs(v), delta=1e-6)
        self.assertAlmostEqual(links.werte["V_z"], -3 * rechts.werte["V_z"], delta=1e-6)

    def test_nur_die_kombinationen(self):
        """Die Lastfälle des Systems geben keine Stelle -- ohne Kombination steht es grau da."""
        p, a, _ = mit_system(kombination=False)
        aus = aus_dem_system(p, a)
        self.assertEqual(aus.stellen, {})
        self.assertEqual(aus.hinweise, ["Das Balkensystem «Träger» hat noch keine Kombination."])

    def test_im_raum_kehren_sich_m_z_und_v_y_um(self):
        """
        Ein Kragarm von 4 m im Raum: am Ende 10 kN nach unten, 5 kN in y und
        2 kNm um x. An der Einspannung zieht M_z des Stabs, 20 kNm, seine
        Seite +y -- vom Anfang her gesehen rechts. In der Analyse zieht ein
        positives M_z links: dort sind es -20 kNm.
        """
        p = Projekt(name="Raum")
        p.beton("C30/37")
        p.stahl("B500B")
        a = p.analyse("Kragarm")
        s = p.balkensystem3d("Kragarm")
        q = s.querschnitt_aus("Kragarm", "analyse", a)
        s.linie((0, 0, 0), (4, 0, 0), querschnitt=q, material=s.beton("b1"))
        s.lager_an((0, 0, 0), "eingespannt")
        lf = s.lastfall("P")
        s.knotenlast(lf, (4, 0, 0), 10.0)
        s.knotenlast(lf, (4, 0, 0), 5.0, richtung="y")
        s.knotenlast(lf, (4, 0, 0), 2.0, art="moment", richtung="x")
        s.kombination("GZT", (lf, 1.0))
        a.aus_system.system = s.kennung
        aufbau = p.aufbauen()
        (name, stelle), = aufbau.bauteil(a.kennung).aus_system.stellen[TRAG]
        self.assertEqual(name, "GZT, L1 bei x = 0.00 m")
        self.assertEqual(stelle.gruende, ("min M_y", "min M_z", "max |V_z|", "max |V_y|", "max |T|"))
        for groesse, soll in (("M_y", -40e3), ("M_z", -20e3), ("T", 2e3), ("V_z", 10e3)):
            self.assertAlmostEqual(stelle.werte[groesse], soll, delta=1e-6)
        befund = aufbau.befund_im_aufbau(aufbau.bauteil(s.kennung))
        roh = befund.verlaeufe("GZT")["L1"].bei(0.0)
        for groesse, vorzeichen in IN_DER_ANALYSE.items():
            self.assertEqual(stelle.werte[groesse], vorzeichen * roh[groesse] + 0.0)
        self.assertAlmostEqual(abs(stelle.werte["V_y"]), 5e3, delta=1e-6)


class TestNachweise(unittest.TestCase):
    def test_die_nachweise_laufen_ueber_die_stellen(self):
        """Neben dem eigenen Lastfall stehen die beiden Stellen in der Biegung."""
        p, a, _ = mit_system()
        a.lastfall("Von Hand", M_y_Ed=10.0)
        e = p.rechnen()
        faelle = {u.fall for u in e.loesung.urteile
                  if u.raum == "querschnittsanalyse.a1.nachweis.mn"}
        self.assertEqual(faelle, {"Von Hand", "GZT, L1 bei x = 3.00 m", "GZT, L1 bei x = 0.00 m"})

    def test_die_herleitung_steht_vor_den_nachweisen(self):
        p, a, _ = mit_system()
        aufbau = p.aufbauen()
        teil = aufbau.bauteil(a.kennung)
        self.assertEqual(teil.vorab, ["querschnittsanalyse.a1.aus_system"])
        ziele = aufbau.berichtsziele()
        erster = min(ziele.index(n.id) for _, _, n in teil.nachweise)
        self.assertEqual(ziele.index(teil.vorab[0]), erster - 1)
        self.assertEqual(teil.ziele()[0], teil.vorab[0])

    def test_ein_eigener_name_bleibt_der_eigene(self):
        """Heisst ein eigener Lastfall wie eine Stelle, bekommt die Stelle eine Nummer."""
        p, a, _ = mit_system()
        a.lastfall("GZT, L1 bei x = 3.00 m", M_y_Ed=10.0)
        namen = [n for n, _ in stellen_von(p, a)]
        self.assertEqual(namen[0], "GZT, L1 bei x = 3.00 m (2)")

    def test_ohne_system_nichts(self):
        p, a, _ = mit_system()
        a.aus_system.system = ""
        teil = p.aufbauen().bauteil(a.kennung)
        self.assertIsNone(teil.aus_system)
        self.assertEqual(teil.vorab, [])


def urteile(e, a, nachweis: str):
    return [u for u in e.loesung.urteile if u.raum == f"querschnittsanalyse.{a.kennung}.nachweis.{nachweis}"]


class TestJeArt(unittest.TestCase):
    """Jede Kombination geht in die Nachweise, für die sie gilt (Benutzer, 2026-12-22)."""

    def mit_arten(self, **werte):
        """Der Träger mit GZT (1.35), selten (1.0), häufig (0.8) und quasi-ständig (0.6)."""
        p, a, s = mit_system()
        for name, faktor, art in (("Selten", 1.0, "selten"), ("Häufig", 0.8, "haeufig"),
                                  ("Dauernd", 0.6, "quasi_staendig")):
            s.kombination(name, (s.lastfaelle[0], faktor), art=art)
        for feld, wert in werte.items():
            setattr(a, feld, wert)
        return p, a, s

    def spannungen(self, p, a):
        """Je Stahlspannung ihre Fälle und deren M_y in kNm, laute und stille getrennt."""
        teil = p.aufbauen().bauteil(a.kennung)
        return {feld: {f.name: (round(f.M_y / 1e3, 6), not n.leise(f.name)) for f in n.faelle}
                for feld, _, n in teil.nachweise if feld.startswith("qa_spannung")}

    def test_die_stellen_je_art(self):
        """M = q·6²/8 mit 10 kN/m: 60.75, 36 und 27 kNm -- nur die GZT ist Lastfall."""
        p, a, _ = self.mit_arten(rissanforderung="hoch")
        aus = aus_dem_system(p, a)
        self.assertEqual({art.value: round(aus.lastfaelle(art)[0].M_y_Ed, 6) for art in aus.stellen},
                         {"tragsicherheit": 60.75, "haeufig": 36.0, "quasi_staendig": 27.0})
        self.assertEqual(aus.ungenutzt, [Grenzzustand.SELTEN])
        self.assertEqual({u.fall for u in urteile(p.rechnen(), a, "mn")},
                         {"GZT, L1 bei x = 3.00 m", "GZT, L1 bei x = 0.00 m"})

    def test_die_stahlspannung_rechnet_mit_der_richtigen_kombination(self):
        """Nicht mehr 60 % und 70 % der GZT: 27 und 36 kNm aus dem System, laut."""
        p, a, _ = self.mit_arten(rissanforderung="hoch")
        self.assertEqual(self.spannungen(p, a), {
            "qa_spannung_riss": {"Dauernd, L1 bei x = 3.00 m": (27.0, True),
                                 "Dauernd, L1 bei x = 0.00 m": (0.0, True)},
            "qa_spannung": {"Häufig, L1 bei x = 3.00 m": (36.0, True),
                            "Häufig, L1 bei x = 0.00 m": (0.0, True)}})

    def test_eigene_lastfaelle_werden_weiter_geschaetzt(self):
        p, a, _ = self.mit_arten()
        a.lastfall("Von Hand", M_y_Ed=10.0)
        a.quasistaendig.aus_tragsicherheit = True
        self.assertEqual(self.spannungen(p, a)["qa_spannung_riss"]["Von Hand (60 %)"], (6.0, True))

    def test_was_das_system_nicht_hat_wird_geschaetzt(self):
        """Nur eine GZT: 60 % davon, still, bis der Schalter ein ist -- wie vorher."""
        p, a, _ = mit_system()
        faelle = self.spannungen(p, a)["qa_spannung_riss"]
        self.assertEqual(faelle["GZT, L1 bei x = 3.00 m (60 %)"], (36.45, False))

    def test_haeufige_nur_wo_die_anforderung_sie_verlangt(self):
        p, a, _ = self.mit_arten(rissanforderung="normal")
        aus = aus_dem_system(p, a)
        self.assertEqual(aus.ungenutzt, [Grenzzustand.SELTEN, Grenzzustand.HAEUFIG])
        self.assertNotIn("qa_spannung", self.spannungen(p, a))

    def test_ohne_tragsicherheit_sagt_es_ein_satz(self):
        p, a, s = self.mit_arten()
        s.kombinationen = [k for k in s.kombinationen if k.name != "GZT"]
        aus = aus_dem_system(p, a)
        self.assertEqual(aus.hinweise, ["Das Balkensystem «Träger» hat noch keine Kombination der "
                                        "Tragsicherheit."])
        self.assertEqual(list(aus.stellen), [Grenzzustand.QUASISTAENDIG])

    def test_die_kachel_sagt_je_liste_wie_viele(self):
        p, a, _ = self.mit_arten()
        e = p.rechnen()
        daten = zeichendaten.zeichnung(e.aufbau, a.kennung, e.loesung)["aus_system"]
        self.assertEqual([(g["art"], g["anzahl"]) for g in daten["gruppen"]],
                         [("tragsicherheit", 2), ("quasi_staendig", 2)])
        self.assertEqual(daten["gebrauch"], {"quasistaendig": 2, "haeufig": None})


class TestNurDieMassgebende(unittest.TestCase):
    """Gerechnet wird jede Stelle, gezeigt die massgebende."""

    def setUp(self):
        self.p, self.a, s = mit_system()
        for name, faktor in (("Klein", 0.5), ("Gross", 2.0), ("Mittel", 1.0)):
            s.kombination(name, (s.lastfaelle[0], faktor))
        self.a.lastfall("Von Hand", M_y_Ed=10.0)
        self.e = self.p.rechnen()

    def test_gerechnet_sind_alle(self):
        alle = urteile(self.e, self.a, "mn")
        self.assertEqual(len(alle), 1 + 4 * 2)
        gefuehrt = [u for u in self.e.loesung.gefuehrte_urteile if u in alle]
        self.assertEqual([u.fall for u in gefuehrt], ["Von Hand", "Gross, L1 bei x = 3.00 m"])
        self.assertEqual(min(u.erfuellungsgrad.si for u in alle), gefuehrt[1].erfuellungsgrad.si)

    def test_wie_von_hand_eingegeben(self):
        """Jede Stelle bekommt denselben Grad wie als eigener Lastfall."""
        p, a, _ = mit_system()
        a.aus_system.system = ""
        for l in self.e.aufbau.bauteil(self.a.kennung).aus_system.lastfaelle(TRAG):
            a.lastfaelle.append(l)
        von_hand = {u.fall: u.erfuellungsgrad.si for u in urteile(p.rechnen(), a, "mn")}
        self.assertEqual(len(von_hand), 8)
        for u in urteile(self.e, self.a, "mn"):
            if u.fall != "Von Hand":
                self.assertEqual(u.erfuellungsgrad.si, von_hand[u.fall])

    def test_die_herleitung_zeigt_sie_und_sagt_wie_viele(self):
        self.a.laengszugkraft = False  # sonst steht die Querkraft mit da
        ziel = f"querschnittsanalyse.{self.a.kennung}.nachweis.mn"
        bloecke = self.p.aufbauen().werk.loese(ziel).protokoll.alle_bloecke()
        faelle = {b.fall for b in bloecke if b.fall}
        self.assertEqual(faelle, {"Von Hand", "Gross, L1 bei x = 3.00 m"})
        titel = next(i for i, b in enumerate(bloecke)
                     if getattr(b, "text", "") == "Gross, L1 bei x = 3.00 m")
        self.assertEqual(bloecke[titel + 1].text,
                         "Massgebend von 8 Stellen aus dem Balkensystem: gerechnet sind alle, "
                         "hergeleitet ist nur diese.")

    def test_die_tabelle_zeigt_die_aeussersten(self):
        stellen = aus_dem_system(self.p, self.a).stellen[TRAG]
        self.assertEqual([(n, s.gruende) for n, s in aeusserste_stellen(stellen)],
                         [("Gross, L1 bei x = 3.00 m", ("max M_y",)),
                          ("Gross, L1 bei x = 0.00 m", ("max |V_z|",))])

    def test_das_diagramm_auch(self):
        d = diagrammdaten.analyse(self.e.aufbau, self.e.loesung, self.a.kennung)
        # Die mittlere ist die der Querkraft: ohne Schubwand ist jede nicht führbar, die erste zählt.
        self.assertEqual([f["name"] for f in d["faelle"]],
                         ["Von Hand", "GZT, L1 bei x = 0.00 m", "Gross, L1 bei x = 3.00 m"])
        self.assertEqual(d["weitere"], 6)


class TestAlteDateien(unittest.TestCase):
    """Was der Übergang zu den Arten einer alten Datei tut und sagt."""

    def test_das_oeffnen_nennt_die_analyse(self):
        """Hat ihr System Kombinationen des Gebrauchs, zählen sie anders als bisher."""
        p, a, s = mit_system()
        self.assertEqual(stellen_nach_art({"projekte": [p.als_dict()]})[1], [])
        s.kombination("Dauernd", (s.lastfaelle[0], 0.6), art="quasi_staendig")
        roh = {"projekte": [p.als_dict()]}
        neu, saetze = stellen_nach_art(roh)
        self.assertEqual(neu, roh)
        self.assertEqual(len(saetze), 1)
        self.assertIn("Träger", saetze[0])

    def test_nur_beiwerte_bis_1_bleiben_tragsicherheit(self):
        """Lasten als Bemessungswerte mit 1.0 · LF: als Gebrauch fielen sie aus den Nachweisen."""
        def arten(*faktoren):
            roh = {"projekte": [{"balkensysteme": [{
                "kennung": "r1", "name": "Rahmen",
                "kombinationen": [{"faktoren": {"LF1": f}} for f in faktoren]}]}]}
            neu, saetze = art_der_kombinationen(roh)
            return ([k.get("art") for k in neu["projekte"][0]["balkensysteme"][0]["kombinationen"]],
                    len(saetze))
        self.assertEqual(arten(1.0, 1.0), ([None, None], 0))
        self.assertEqual(arten(1.35, 1.0), ([None, "selten"], 1))


class TestAmOrt(unittest.TestCase):
    """Was fehlt, steht grau an der Analyse -- sie rechnet mit ihren eigenen Lastfällen weiter."""

    def test_ein_geloeschtes_system(self):
        p, a, _ = mit_system()
        a.aus_system.system = "r9"
        aufbau = p.aufbauen()
        satz = "Das gewählte Balkensystem gibt es nicht mehr – ein anderes wählen."
        self.assertEqual(aufbau.bauteil(a.kennung).aus_system.hinweise, [satz])
        self.assertIn(f"Querschnittsanalyse 'Träger': {satz}", [w.text for w in aufbau.warnungen])

    def test_ein_gewaehlter_stab_der_keiner_mehr_ist(self):
        p, a, _ = mit_system()
        a.aus_system.stabwahl = Stabwahl.GEWAEHLT
        a.aus_system.staebe = ["L1", "L9"]
        aus = aus_dem_system(p, a)
        self.assertEqual(aus.hinweise, ["L9 ist im System kein Stab mehr."])
        self.assertEqual(len(aus.stellen[TRAG]), 2)
        self.assertEqual(aus.kandidaten, [("L1", "Träger")])

    def test_kein_stab_mit_diesem_querschnitt(self):
        p, a, s = mit_system()
        s.linien[0].querschnitt = s.querschnitte[0].kennung
        self.assertEqual(aus_dem_system(p, a).hinweise,
                         ["Im System hat noch kein Stab «Träger» als Querschnitt."])

    def test_noch_kein_stab_gewaehlt(self):
        p, a, _ = mit_system()
        a.aus_system.stabwahl = Stabwahl.GEWAEHLT
        self.assertEqual(aus_dem_system(p, a).hinweise, ["Noch kein Stab gewählt."])


class TestEinmalGeloest(unittest.TestCase):
    def test_das_system_einmal_je_aufbau(self):
        """
        Die Analyse liest das System schon beim Bauen, der Lauf danach
        schreibt seine Herleitung -- gelöst wird es einmal, nicht zweimal
        (bis 2026-12-03).
        """
        p, a, s = mit_system()
        with mock.patch("opencivil.stabwerk.rechnung.rechnen",
                        wraps=stabwerk_system.rechnen) as geloest:
            aufbau = p.aufbauen()
            self.assertEqual(geloest.call_count, 1)
            loesung = aufbau.werk.loese(*aufbau.berichtsziele())
        self.assertEqual(geloest.call_count, 1)
        befund = loesung.befund(aufbau.bauteil(s.kennung).objekt.rechnung.id)
        self.assertEqual([f.name for f in befund.ergebnis.faelle], ["G", "GZT"])
        self.assertEqual(len(aufbau.bauteil(a.kennung).aus_system.stellen[TRAG]), 2)


class TestZwischenspeicher(unittest.TestCase):
    def test_eine_analyse_im_system_rechnet_die_stellen_neu(self):
        """
        «Stellen» nimmt die Stellen des gewählten Stabs, dessen Querschnitt
        die Analyse «Träger» ist. Ändert sich nur «Träger», gilt auch
        «Stellen» nicht mehr -- über zwei Stufen.
        """
        p, a, s = mit_system()
        a.aus_system.system = ""
        stellen = p.analyse("Stellen")
        stellen.aus_system.system = s.kennung
        stellen.aus_system.stabwahl = Stabwahl.GEWAEHLT
        stellen.aus_system.staebe = ["L1"]
        self.assertEqual(p.bezuege_von(stellen.kennung), [a.kennung, s.kennung])
        d = p.als_dict()
        speicher.LOESUNGEN.leeren()
        dienst.bearbeite("rechnen", {"projekt": d})
        speicher.LOESUNGEN.treffer = speicher.LOESUNGEN.fehlgriffe = 0
        d["querschnittsanalysen"][0]["knoten"][2]["z"] = 700.0
        antwort = dienst.bearbeite("rechnen", {"projekt": d})
        self.assertEqual((speicher.LOESUNGEN.treffer, speicher.LOESUNGEN.fehlgriffe), (0, 3))
        daten = antwort.daten["zeichendaten"][stellen.kennung]["aus_system"]
        gruppe, = daten["gruppen"]
        self.assertEqual((gruppe["art"], gruppe["anzahl"]), ("tragsicherheit", 2))
        self.assertEqual([(z["name"], z["gruende"]) for z in gruppe["stellen"]],
                         [("GZT, L1 bei x = 3.00 m", "max M_y"),
                          ("GZT, L1 bei x = 0.00 m", "max |V_z|")])
        self.assertAlmostEqual(gruppe["stellen"][0]["M_y_Ed"], 60.75, places=9)


if __name__ == "__main__":
    unittest.main()
