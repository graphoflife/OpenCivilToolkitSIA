"""Tests für die Projektbeschreibung: lesen, ablegen, prüfen, aufbauen."""

import dataclasses
import json
import tempfile
import unittest
from pathlib import Path

from opencivil.core.einheiten import N_PRO_MM2
from opencivil.material.arten import MATERIALARTEN
from opencivil.projekt import (
    GebrauchsfallEintrag, Gebrauchsliste, KnickEintrag, KombinationEintrag, LageEintrag,
    MaterialEintrag, ObergrenzeEintrag, PostenEintrag, Projekt, ProjektFehler,
    QuerkraftbewehrungEintrag, QuerschnittEintrag, RechenwahlEintrag, KnickVerformungswahl,
    KnickWiderstandswahl, SpannungsfallEintrag, VerformungEintrag, VerformungsfallEintrag,
)
from opencivil.projekt.querschnittsanalyse import (
    QAGebrauchsfallEintrag, QAKnickEintrag, QALastfallEintrag, QASpannungsfallEintrag,
)
from opencivil.projekt.qa_elemente import (
    FlaecheEintrag, HilfslinieEintrag, KnotenEintrag, SchubwandEintrag, StabEintrag,
    StablinieEintrag,
)
from opencivil.projekt.mappe import projekt_aus_datei
from opencivil.projekt.stabilitaet import QAStabilitaetEintrag
from opencivil.querschnitt.geometrie import Linienart
from opencivil.web import dienst, katalogdaten
from tests.unfertig import meldung


class TestProjektBeschreibung(unittest.TestCase):
    def test_beispiel_baut_durch(self):
        aufbau = Projekt.beispiel().aufbauen()
        # C30/37, B500B, S355, GL24h, das Wasser und fünf Böden, das Lockergestein und vier eigene
        self.assertEqual(len(aufbau.baustoffe), 10)
        self.assertEqual(len(aufbau.querschnitte), 1)
        self.assertEqual(len(aufbau.querschnittsanalysen), 2)   # Unterzug und Wand des Hauses
        self.assertEqual(sorted(aufbau.feld("nachweise")), ["q1.x"])
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        self.assertTrue(loesung.vollstaendig)
        # Gefuehrt werden bei der Platte die 3 M-N-Nachweise, die
        # Verformung im Feld und die konstruktiven Regeln (Teilung in den
        # zwei x-Lagen, lichter Abstand in allen vier), beim Unterzug Biegung und Querkraft mit Torsion,
        # beim Fundament Grundbruch, Gleiten und Kippen -- ohne Moment «kein
        # Nachweis» -- und seine Setzung, beim Pfahl
        # äusserer und innerer Widerstand, beim Wohnhaus je Richtung die
        # Grenze der Grundschwingzeit (39), bei der Stützmauer Kippen und Kern,
        # im Beton Biegung, Querkraft, Druckzonenhöhe und sprödes Versagen der drei Kragarme und
        # die Mindestbewehrung der sechs Lagen, und, was sie bindet: je zweimal Grundbruch und
        # Gleiten, einmal die Setzung; bei der Schwergewichtsmauer statt des Stahlbetons
        # exzentrischer Druck, Klaffen und Abscheren. Die uebrigen rechnen still mit:
        # eingeschaltet hat sie niemand, und ungefragt in der Tabelle staenden
        # sie sonst bei jedem Bauteil.
        laut = [u for u in loesung.urteile if not u.still]
        platte = [u for u in laut if u.raum.startswith("querschnitt.q1.")]
        unterzug = [u for u in laut if u.raum.startswith("querschnittsanalyse.a1.")]
        fundament = [u for u in laut if u.raum.startswith("grundbruch.g1.")]
        setzung = [u for u in laut if u.raum.startswith("setzung.w1.")]
        pfahl = [u for u in laut if u.raum.startswith("pfahl.t1.")]
        haus = [u for u in laut if u.raum.startswith("erdbeben.h2.")]
        self.assertEqual(sorted(u.art for u in platte), ["KR"] * 6 + ["M-N", "M-N", "M-N", "w"])
        # Der eigene Lastfall, dazu aus dem Rahmen je zwei Stellen der GZT und der quasi-ständigen.
        self.assertEqual(sorted(u.art for u in unterzug),
                         ["M-N"] * 3 + ["V+T"] * 2 + ["σ_s,w"] * 2)
        self.assertEqual(sorted(u.art for u in fundament), ["GB", "GL", "KF"])
        self.assertEqual([u.art for u in setzung], ["s"])
        self.assertEqual(sorted(u.art for u in pfahl),
                         ["M-N", "R_a", "R_i", "R_tr", "V", "q_d"])
        self.assertEqual(sorted(u.fall for u in haus), ["Richtung x", "Richtung y"])
        mauer = [u for u in laut if u.raum.startswith(("stuetzmauer.z1.", "grundbruch.g2.",
                                                       "setzung.w2."))]
        self.assertEqual(sorted(u.art for u in mauer), ["GB", "GB", "GL", "GL", "KF", "KW"] + ["M"] * 3 + ["MB"] * 6
                         + ["SV"] * 3 + ["V"] * 3 + ["s"] + ["x/d"] * 3)
        schwer = [u for u in laut if u.raum.startswith(("stuetzmauer.z2.", "grundbruch.g3.",
                                                        "setzung.w3."))]
        self.assertEqual(sorted(u.art for u in schwer),
                         ["GB", "GB", "GL", "GL", "KF", "KL", "KW", "M-N", "V", "s"])
        knoten = [u for u in laut if u.raum.startswith("verbindung.j1.")]
        self.assertEqual(sorted(u.art for u in knoten), ["Fb", "Fv", "Fw", "net", "sig"])
        zugstab = [u for u in laut if u.raum.startswith("verbindung.j2.")]
        self.assertEqual(sorted(u.art for u in zugstab), ["Fb", "Fh", "Ft90", "Hn", "net", "sig"])
        nagelstoss = [u for u in laut if u.raum.startswith("verbindung.j22.")]
        self.assertEqual(sorted(u.art for u in nagelstoss), ["Fh", "Ft90", "Hn"])
        schuh = [u for u in laut if u.raum.startswith("verbindung.j23.")]
        self.assertEqual(sorted(u.art for u in schuh), ["Ft90", "Nc", "Rp"])
        dach = [u for u in laut if u.raum.startswith("verbindung.j24.")]
        self.assertEqual(sorted(u.art for u in dach), sorted(["Ft90", "Nc", "Rp"] * 2))
        fuss = [u for u in laut if u.raum.startswith("verbindung.j3.")]
        self.assertEqual(sorted(u.art for u in fuss), ["Fw", "N", "V"])
        # Je Nachweis eine Zeile je Kombination, die aus dem Stahlrahmen kommt.
        rahmen = [u for u in laut if u.raum.startswith("verbindung.j4.")]
        self.assertEqual(sorted(u.art for u in rahmen),
                         sorted(["Fb", "Fv", "Fw", "net", "sig"] * 8))
        verband = [u for u in laut if u.raum.startswith("verbindung.j5.")]
        self.assertEqual(sorted(u.art for u in verband), ["Fb", "Fv", "Fw", "Kn", "net", "sig"])
        kopf = [u for u in laut if u.raum.startswith("verbindung.j6.")]
        self.assertEqual(sorted(u.art for u in kopf), ["Fb", "Fv", "Fw", "net", "sig"])
        winkel = [u for u in laut if u.raum.startswith("verbindung.j7.")]
        self.assertEqual(sorted(u.art for u in winkel), ["Fb", "Fv", "net", "sig"])
        zange = [u for u in laut if u.raum.startswith("verbindung.j8.")]
        self.assertEqual(sorted(u.art for u in zange), ["Fb", "Fh", "Ft90", "Hn", "net", "sig"])
        stoss = [u for u in laut if u.raum.startswith("verbindung.j9.")]
        self.assertEqual(sorted(u.art for u in stoss), ["Fh", "Ft90", "Hn"])
        kreuz = [u for u in laut if u.raum.startswith("verbindung.j10.")]
        self.assertEqual(sorted(u.art for u in kreuz), ["Fh", "Ft90", "Hn"])
        schwelle = [u for u in laut if u.raum.startswith("verbindung.j11.")]
        self.assertEqual([u.art for u in schwelle], ["Fc90"])
        ende = [u for u in laut if u.raum.startswith("verbindung.j12.")]
        self.assertEqual(sorted(u.art for u in ende), ["Fc90", "Fv90"])
        strebe = [u for u in laut if u.raum.startswith("verbindung.j13.")]
        self.assertEqual(sorted(u.art for u in strebe), ["Fca", "Fva"])
        mast = [u for u in laut if u.raum.startswith("verbindung.j14.")]
        self.assertEqual(sorted(u.art for u in mast), ["C", "Fw", "Mp", "T", "V"])
        wand = [u for u in laut if u.raum.startswith("verbindung.j15.")]
        self.assertEqual(sorted(u.art for u in wand), ["MN", "V", "l"])
        pfosten = [u for u in laut if u.raum.startswith("verbindung.j16.")]
        self.assertEqual(sorted(u.art for u in pfosten), ["Fc", "Fc", "N", "N", "V", "V"])
        knick = [u for u in laut if u.raum.startswith("verbindung.j17.")]
        self.assertEqual(sorted(u.art for u in knick), ["Ff", "Fw", "M", "VKn"])
        gestossen = [u for u in laut if u.raum.startswith("verbindung.j18.")]
        self.assertEqual(sorted(u.art for u in gestossen), ["Fb", "Fv", "NL", "Nf", "net", "sig"])
        kontakt = [u for u in laut if u.raum.startswith("verbindung.j19.")]
        self.assertEqual(sorted(u.art for u in kontakt), sorted(["Fb", "Fv", "NK", "NL", "Nf", "net", "sig"] * 2))
        neben = [u for u in laut if u.raum.startswith("verbindung.j20.")]
        self.assertEqual(sorted(u.art for u in neben), ["Ft90", "Rax", "Rt"])
        genagelt = [u for u in laut if u.raum.startswith("verbindung.j21.")]
        self.assertEqual(sorted(u.art for u in genagelt), ["Fb", "Fh", "Ft90", "Hn", "net", "sig"])
        auf_wand = [u for u in laut if u.raum.startswith("verbindung.j25.")]
        self.assertEqual(sorted(u.art for u in auf_wand), ["Fcw", "N", "V"])
        konsole = [u for u in laut if u.raum.startswith("verbindung.j26.")]
        self.assertEqual(sorted(u.art for u in konsole), ["D", "N", "T", "l"])
        nase = [u for u in laut if u.raum.startswith("verbindung.j27.")]
        self.assertEqual(sorted(u.art for u in nase), ["D", "Fh", "N", "T", "Tu", "l", "lu"])
        an_wand = [u for u in laut if u.raum.startswith("verbindung.j28.")]
        self.assertEqual(sorted(u.art for u in an_wand), ["B", "C", "Fw", "Mp", "NV", "Nc", "Vc", "sig"])
        im_koecher = [u for u in laut if u.raum.startswith("verbindung.j29.")]
        self.assertEqual(sorted(u.art for u in im_koecher), ["Dk", "Ho", "Mw", "Nk", "Ro", "Ru", "Zv", "t"])
        beide = [u for u in laut if u.raum.startswith("verbindung.j30.")]
        self.assertEqual(sorted(u.art for u in beide), ["2F", "F", "M-N", "V"])
        rohr = [u for u in laut if u.raum.startswith("verbindung.j31.")]
        self.assertEqual(sorted(u.art for u in rohr), ["Fw", "FwR", "Kn", "NR", "bl", "sig"])
        strebe_unten = [u for u in laut if u.raum.startswith("verbindung.j32.")]
        self.assertEqual(sorted(u.art for u in strebe_unten), ["Fb", "Fv", "Fw", "Kn", "net", "sig"])
        ueber_dem_fuss = [u for u in laut if u.raum.startswith("verbindung.j33.")]
        self.assertEqual(sorted(u.art for u in ueber_dem_fuss), ["F", "M-N", "V"])
        fuss_mit_strebe = [u for u in laut if u.raum.startswith("verbindung.j34.")]
        self.assertEqual(sorted(u.art for u in fuss_mit_strebe), ["C", "Fw", "Mp", "T", "V"])
        frei = [u for u in laut if u.raum.startswith("verbindung.j35.")]
        self.assertEqual(sorted(u.art for u in frei), ["F", "Fb", "Fvt", "Kn", "R", "sig", "w"])
        self.assertEqual(len(laut), len(platte) + len(unterzug) + len(fundament) + len(setzung)
                         + len(pfahl) + len(haus) + len(mauer) + len(schwer) + len(knoten)
                         + len(zugstab) + len(fuss) + len(rahmen) + len(verband) + len(kopf) + len(winkel)
                         + len(zange) + len(stoss) + len(kreuz) + len(schwelle) + len(ende)
                         + len(strebe) + len(mast) + len(wand) + len(pfosten) + len(knick)
                         + len(gestossen) + len(kontakt) + len(neben) + len(genagelt) + len(nagelstoss)
                         + len(schuh) + len(dach) + len(auf_wand) + len(konsole) + len(nase) + len(an_wand)
                         + len(im_koecher) + len(beide) + len(rohr) + len(strebe_unten) + len(ueber_dem_fuss)
                         + len(fuss_mit_strebe) + len(frei))
        self.assertTrue(all(u.erfuellt for u in laut))
        self.assertTrue([u for u in loesung.urteile if u.still])


class TestVollstaendigeAblage(unittest.TestCase):
    """
    Die .json-Datei muss das *ganze* Projekt enthalten.

    Sie ist das einzige, was der Benutzer in der Hand hat: im Browser abgelegt,
    heruntergeladen, weitergegeben, in einem Jahr wieder geöffnet. Fehlt darin
    ein Feld, ist die Arbeit daran still verloren -- und zwar erst beim
    Öffnen, lange nachdem man es hätte merken können.
    """

    def test_ganzes_projekt_ueberlebt_die_datei(self):
        """Zwei Materialien, zwei Platten, nichts auf den Vorgabewerten."""
        projekt = Projekt(
            name="Mehrteilig",
            materialien=[
                MaterialEintrag("b1", "beton", "C30/37", "C30/37"),
                MaterialEintrag("b2", "beton", "C25/30", "C25/30_1",
                                eigenstaendig=True,
                                abweichungen={"f_ck": 27.0},
                                ueberschreibungen={"f_cd": 15.0}),
                MaterialEintrag("s1", "betonstahl", "B500B", "B500B"),
                MaterialEintrag("s2", "betonstahl", "B700B", "B700B"),
            ],
            querschnitte=[
                QuerschnittEintrag(
                    "q1", "Decke", "b1", stahl="s2", h=280.0, b=900.0,
                    ueberdeckung_unten=25.0, ueberdeckung_oben=40.0,
                    d_max=16.0, einlagenhoehe=40.0, k_c=0.6,
                    rissanforderung="hoch", beschreibung="Unter dem Dach",
                    zwaengung=True, zwaengung_begrenzt=True,
                    verformung=VerformungEintrag(kriechzahl=2.5, faelle=[
                        VerformungsfallEintrag("Kragarm", w=1.5, laenge=2.0,
                                               zugseite="oben", aktiv=False)]),
                    haeufig=Gebrauchsliste(anteil=75.0, aus_tragsicherheit=True, faelle=[
                        GebrauchsfallEintrag("Gebrauch", M_Ed=70.0, N_Ed=-40.0)]),
                    quasistaendig=Gebrauchsliste(anteil=55.0, aus_tragsicherheit=True, faelle=[
                        GebrauchsfallEintrag("Dauer", M_Ed=40.0, N_Ed=-5.0, aktiv=False)]),
                    knickfaelle=[KnickEintrag("Stütze", N_Ed=-900.0, M_Ed_1=25.0,
                                              laenge=5.0, knicklaenge=3.5)],
                    spannungsfaelle=[SpannungsfallEintrag("Feld", M_Ed=80.0)],
                    automatik_modus="grund_mit", automatik_dicke=True,
                    automatik_teilungen=[100.0, 200.0],
                    automatik_mindestdurchmesser=12.0, automatik_querkraft=True,
                    automatik_y_wie_x=True, automatik_mindestdicke=180.0,
                    automatik_grenze=ObergrenzeEintrag(
                        grund=PostenEintrag(durchmesser=26.0, abstand=150.0),
                        zulage=PostenEintrag(durchmesser=20.0, abstand=150.0)),
                    automatik_querkraft_teilungen=[150.0],
                    sproede=True, sproede_zug=True, zwaengung_biegung=True, duktilitaet=True,
                    konstruktion=False,
                    x_d_max=0.42, zwaengung_biegung_kriechzahl=1.2,
                    tragsicherheit_wahl=RechenwahlEintrag(
                        kriechzahl=1.5, rechenarten={"b1": "parabel"},
                        werkstoffsaetze={"b1": "charakteristisch", "s2": "bemessung"}),
                    knicken_wahl_verformung=KnickVerformungswahl(
                        kriechzahl=2.5, werkstoffsaetze={"b1": "charakteristisch"},
                        rechenarten={"b1": "parabel"}),
                    knicken_wahl_widerstand=KnickWiderstandswahl(
                        kriechzahl=0.5, werkstoffsaetze={"s2": "charakteristisch"},
                        rechenarten={"b1": "parabel"}),
                    querkraftbewehrung=QuerkraftbewehrungEintrag(
                        durchmesser=10.0, abstand_x=250.0,
                        art_y="anzahl", anzahl_y=4.0,
                        alpha_min=35, alpha_max=42),
                    querkraftkurve_normalkraft=-250.0,
                    richtung_lage1="x", richtung_lage4="x", vergeben={"K": 7},
                    lagen=[
                        LageEintrag(
                            grund=PostenEintrag(durchmesser=20.0, abstand=125.0),
                            zulage=PostenEintrag(durchmesser=14.0, anzahl=6.0)),
                        LageEintrag(grund=PostenEintrag(durchmesser=12.0, abstand=200.0)),
                        LageEintrag(unguenstig=False),
                        LageEintrag(grund=PostenEintrag(durchmesser=10.0, abstand=150.0)),
                    ],
                    kombinationen=[
                        KombinationEintrag("Feld", 120.0, -50.0, 80.0,
                                           art="M_konstant"),
                        KombinationEintrag("Stütze", -90.0, 0.0, 140.0,
                                           art="naechster_Punkt"),
                    ]),
                QuerschnittEintrag(
                    "q2", "Wand", "b2", stahl="s1", h=200.0, b=1000.0,
                    lagen=[LageEintrag(grund=PostenEintrag(durchmesser=10.0, abstand=100.0))],
                    kombinationen=[KombinationEintrag("Wind", 30.0, -400.0)]),
            ])

        # Genau der Weg der echten Datei: nach JSON und zurück.
        text = json.dumps(projekt.als_dict(), ensure_ascii=False, indent=2)
        kopie = Projekt.aus_dict(json.loads(text))

        self.assertEqual(kopie.als_dict(), projekt.als_dict())
        self.assertEqual(len(kopie.materialien), 4)
        self.assertEqual(len(kopie.querschnitte), 2)
        # Stichproben an Stellen, die leicht verloren gingen:
        self.assertEqual(kopie.material("b2").ueberschreibungen, {"f_cd": 15.0})
        self.assertEqual(kopie.querschnitt("q1").einlagenhoehe, 40.0)
        self.assertEqual(kopie.querschnitt("q1").richtung_lage1, "x")
        self.assertEqual(kopie.querschnitt("q1").lagen[0].zulage.anzahl, 6.0)
        self.assertEqual(kopie.querschnitt("q1").kombinationen[1].art, "naechster_Punkt")
        self.assertEqual(kopie.querschnitt("q1").kombinationen[0].V_Ed, 80.0)
        self.assertEqual(kopie.querschnitt("q2").stahl, "s1")
        buegel = kopie.querschnitt("q1").querkraftbewehrung
        self.assertEqual((buegel.durchmesser, buegel.abstand_x), (10.0, 250.0))
        self.assertEqual((buegel.art_y, buegel.anzahl_y), (Linienart.ANZAHL, 4.0))
        self.assertEqual((buegel.alpha_min, buegel.alpha_max), (35, 42))
        self.assertEqual(kopie.querschnitt("q1").k_c, 0.6)

        # Keine Auswahl von Proben: jedes Feld der ersten Platte weicht von
        # der Vorgabe ab, der Vergleich oben prüft also alle. Ein neues Feld
        # fällt hier auf, bis es mitgeprüft wird.
        vorgabe = QuerschnittEintrag("q9", "X", "b9")
        self.assertEqual([f.name for f in dataclasses.fields(QuerschnittEintrag)
                          if getattr(projekt.querschnitt("q1"), f.name)
                          == getattr(vorgabe, f.name)], [])

    def test_die_datei_geht_wieder_auf(self):
        """Was gespeichert wurde, muss der Kern beim Öffnen wieder annehmen."""
        projekt = Projekt.beispiel()
        aus_datei = json.loads(json.dumps(projekt.als_dict()))
        self.assertEqual(projekt_aus_datei(aus_datei).als_dict(), projekt.als_dict())

    def test_speichern_und_laden(self):
        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "unter" / "projekt.json"
            Projekt.beispiel().speichern(pfad)
            self.assertEqual(Projekt.laden(pfad).als_dict(), Projekt.beispiel().als_dict())

    def test_abweichung_wird_in_der_anzeigeeinheit_gelesen(self):
        """Die Beschreibung enthält blanke Zahlen -- die Einheit kommt aus der Definition."""
        projekt = Projekt.beispiel()
        eigen = projekt.eigener_beton("C30/37")
        eigen.abweichungen["f_ck"] = 45.0
        aufbau = projekt.aufbauen()
        c = aufbau.baustoffe[eigen.kennung]
        wid = c.id_von("f_ck")
        self.assertAlmostEqual(
            aufbau.werk.loese(wid).groesse(wid).in_einheit(N_PRO_MM2), 45.0)

    def test_ueberschreibung_kappt_den_zweig(self):
        projekt = Projekt.beispiel()
        eigen = projekt.eigener_beton("C30/37")
        eigen.ueberschreibungen["f_cd"] = 12.0
        aufbau = projekt.aufbauen()
        c = aufbau.baustoffe[eigen.kennung]
        loesung = aufbau.werk.loese(c.id_von("f_cd"))
        self.assertAlmostEqual(
            loesung.groesse(c.id_von("f_cd")).in_einheit(N_PRO_MM2), 12.0)
        self.assertFalse(loesung.hat(c.id_von("eta_fc")))

    def test_zwei_materialien_gleicher_sorte_bleiben_getrennt(self):
        projekt = Projekt(
            name="zwei",
            materialien=[
                MaterialEintrag("b1", "beton", "C30/37", "C30/37"),
                MaterialEintrag("b2", "beton", "C30/37", "C30/37_1",
                                eigenstaendig=True, abweichungen={"f_ck": 40.0}),
            ])
        aufbau = projekt.aufbauen()
        werk = aufbau.werk
        a, b = aufbau.baustoffe["b1"], aufbau.baustoffe["b2"]
        self.assertNotEqual(a.id_von("f_ck"), b.id_von("f_ck"))
        loesung = werk.loese(a.id_von("f_ck"), b.id_von("f_ck"))
        self.assertAlmostEqual(loesung.groesse(a.id_von("f_ck")).in_einheit(N_PRO_MM2), 30)
        self.assertAlmostEqual(loesung.groesse(b.id_von("f_ck")).in_einheit(N_PRO_MM2), 40)

    def test_fehlendes_material_sagt_es_ohne_kennung(self):
        projekt = Projekt.beispiel()
        projekt.materialien = [m for m in projekt.materialien if m.kennung != "b1"]
        text = meldung(projekt)
        self.assertIn("gibt es nicht mehr", text)
        self.assertNotIn("b1", text)

    def test_unbekannte_sorte_wird_benannt(self):
        projekt = Projekt(materialien=[MaterialEintrag("b1", "beton", "C99/100", "C99/100")])
        with self.assertRaises(ProjektFehler) as ctx:
            projekt.aufbauen()
        self.assertIn("C99/100", str(ctx.exception))

    def test_querschnitt_ohne_bewehrung(self):
        projekt = Projekt(
            materialien=[MaterialEintrag("b1", "beton", "C30/37", "C30/37")],
            querschnitte=[QuerschnittEintrag("q1", "leer", "b1")])
        self.assertEqual(meldung(projekt), "Platte 'leer': Stahl: noch kein Material gewählt.")

    def test_eine_null_wird_nicht_durch_die_vorgabe_ersetzt(self):
        """
        Der schlimmste der bisherigen Fehler: `float(d.get("h") or 300.0)`
        konnte eine eingegebene Null nicht von einem fehlenden Feld
        unterscheiden. Im Eingabefeld stand 0, gerechnet wurde mit 300 mm, und
        die Oberfläche meldete «alle Nachweise erfüllt» für eine Platte ohne
        Dicke.
        """
        roh = Projekt.beispiel().als_dict()
        roh["querschnitte"][0]["h"] = 0
        self.assertEqual(Projekt.aus_dict(roh).querschnitt("q1").h, 0.0)

        # Fehlt das Feld dagegen wirklich, greift die Vorgabe weiter.
        del roh["querschnitte"][0]["h"]
        self.assertEqual(Projekt.aus_dict(roh).querschnitt("q1").h, 300.0)

    def test_unmoegliche_abmessungen_werden_benannt(self):
        def mit(**aenderung):
            projekt = Projekt.beispiel()
            for feld, wert in aenderung.items():
                setattr(projekt.querschnitt("q1"), feld, wert)
            return meldung(projekt)

        self.assertIn("Dicke h", mit(h=0.0))
        self.assertIn("Dicke h", mit(h=-300.0))
        self.assertIn("Breite b", mit(b=0.0))
        self.assertIn("Grösstkorn", mit(d_max=0.0))
        self.assertIn("negativ", mit(ueberdeckung_unten=-10.0))
        # Zusammen dicker als die Platte: dort ist kein Platz für Bewehrung.
        self.assertIn("Überdeckungen", mit(ueberdeckung_unten=150.0, ueberdeckung_oben=150.0))

    def test_null_ueberdeckung_bleibt_erlaubt(self):
        """Unüblich, aber nicht unmöglich -- geprüft wird nur die Geometrie."""
        projekt = Projekt.beispiel()
        projekt.querschnitt("q1").ueberdeckung_unten = 0.0
        projekt.aufbauen()          # wirft nicht

    def test_die_lagen_muessen_in_die_platte_passen(self):
        """
        Bis 2026-11-19 rechnete eine Platte mit h = 80 mm und ⌀12 in jeder
        Lage: die oberen und unteren Lagen kreuzten sich, und dastand «Höhe
        der Distanzhalter −28 mm».
        """
        projekt = Projekt.beispiel()
        q = projekt.querschnitt("q1")
        q.ueberdeckung_unten = q.ueberdeckung_oben = 30.0
        for lage in q.lagen:
            lage.grund.durchmesser, lage.zulage.durchmesser = 12.0, 0.0
        q.h = 80.0
        self.assertEqual(meldung(projekt), (
            "Platte 'Decke über EG': Überdeckungen und Lagen ergeben zusammen 108 mm – "
            "mehr als die Dicke h = 80 mm; die oberen und unteren Lagen kreuzten sich."))
        self.assertTrue(projekt.aufbauen().unfertige["q1"].falsch)
        q.h = 108.0         # Sie berühren sich: das geht noch.
        self.assertNotIn("q1", projekt.aufbauen().unfertige)

    def test_materialkennwerte_muessen_positiv_sein(self):
        """
        gamma_c = 0 endete in einem ZeroDivisionError, ein negatives f_ck in
        einer komplexen Wurzel -- beides kam als Absturzmeldung beim Benutzer
        an. Jeder Kennwert dieser Baustoffe ist seiner Natur nach positiv.
        Die Meldung nennt ihn, wie die Maske: mit seiner Beschreibung.
        """
        for kurzname, zahl in (("gamma_c", 0.0), ("f_ck", -30.0)):
            projekt = Projekt.beispiel()
            projekt.eigener_beton().abweichungen = {kurzname: zahl}
            vorlage = next(v for v in MATERIALARTEN["beton"].vorlagen if v.kurzname == kurzname)
            self.assertIn(f"{vorlage.beschreibung} muss grösser als null sein", meldung(projekt))

    def test_fehlende_pflichtfelder_werden_benannt(self):
        """Vorher kam der nackte KeyError bis in die Oberfläche."""
        for weg in ("kennung", "name"):
            roh = Projekt.beispiel().als_dict()
            del roh["querschnitte"][0][weg]
            with self.assertRaises(ProjektFehler) as ctx:
                Projekt.aus_dict(roh)
            self.assertIn(weg, str(ctx.exception))

    def test_eine_zahl_die_keine_ist(self):
        roh = Projekt.beispiel().als_dict()
        roh["querschnitte"][0]["h"] = "dreihundert"
        with self.assertRaises(ProjektFehler) as ctx:
            Projekt.aus_dict(roh)
        self.assertIn("dreihundert", str(ctx.exception))

    def test_ohne_kombination_gibt_es_eine_warnung_statt_eines_fehlers(self):
        projekt = Projekt(
            materialien=[
                MaterialEintrag("b1", "beton", "C30/37", "C30/37"),
                MaterialEintrag("s1", "betonstahl", "B500B", "B500B"),
            ],
            querschnitte=[QuerschnittEintrag(
                "q1", "ohne Lasten", "b1", stahl="s1",
                lagen=[LageEintrag(grund=PostenEintrag(durchmesser=16.0, abstand=150.0))])])
        aufbau = projekt.aufbauen()
        self.assertTrue(aufbau.warnungen)
        # Der M-N-Nachweis entsteht (er liefert die Eckwerte), faellt aber
        # kein Urteil: ohne Schnittgroesse gibt es nichts zu beurteilen.
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        self.assertFalse([u for u in loesung.urteile if u.art == "M-N"])

    def test_stabzahl_statt_abstand(self):
        projekt = Projekt.beispiel()
        grund = projekt.querschnitt("q1").lagen[0].grund
        grund.art, grund.anzahl = "anzahl", 7.0
        aufbau = projekt.aufbauen()
        posten = aufbau.querschnitte["q1"].lagen[0].grund
        self.assertIsNone(posten.abstand)
        self.assertEqual(posten.anzahl, 7.0)

    def test_freie_kennung(self):
        projekt = Projekt.beispiel()
        self.assertNotIn(projekt.freie_kennung("b"), ["b1"])

    def test_leere_zulage_steht_auf_teilung(self):
        """
        Eine noch nicht gesetzte Zulage wird über die Teilung geführt.

        Sonst stünde das Feld in der Oberfläche auf 'Anzahl' -- bei einer
        Platte ist die Teilung der Regelfall.
        """
        lage = LageEintrag.aus_dict({"grund": {"durchmesser": 16.0}})
        self.assertEqual(lage.zulage.abstand, 150.0)
        self.assertIs(lage.zulage.art, Linienart.TEILUNG)
        self.assertFalse(lage.zulage.vorhanden)   # ohne Durchmesser trotzdem leer
        self.assertEqual(lage.grund.abstand, 150.0)

    def test_eine_gewaehlte_stabzahl_bleibt_eine_stabzahl(self):
        """Und die Teilung bleibt stehen: wer zurückschaltet, findet sie (2026-10-18)."""
        eintrag = PostenEintrag.aus_dict({"durchmesser": 14.0, "anzahl": 6.0, "art": "anzahl",
                                          "abstand": 125.0})
        self.assertIs(eintrag.art, Linienart.ANZAHL)
        self.assertEqual((eintrag.anzahl, eintrag.abstand), (6.0, 125.0))
        posten = eintrag.als_posten()
        self.assertEqual((posten.abstand, posten.anzahl), (None, 6.0))


class TestNeuePlatteKommtAusDemKern(unittest.TestCase):
    """
    Die Vorlage für eine frische Platte steht an *einer* Stelle.

    Sie stand einmal auch in der Oberfläche, als Wortschatz aus zwanzig
    Feldern. Als sich die Vorgaben änderten, blieb die Kopie stehen und neue
    Platten brachten Nachweise eingeschaltet mit, die überall sonst aus waren.
    Seit 2026-12-11 legt der Kern sie an, auch für die Seite (``plus``).
    """

    def test_auch_jede_neue_zeile(self):
        """Jede Vorlage ist ein gültiger Eintrag -- der Leser lässt sie, wie sie ist."""
        zeilen = katalogdaten.katalog()["vorlagen"]
        for art, cls in (("kombination", KombinationEintrag), ("knick", KnickEintrag),
                         ("gebrauchsfall", GebrauchsfallEintrag),
                         ("spannungsfall", SpannungsfallEintrag)):
            with self.subTest(art=art):
                roh = {**zeilen[art], "name": "Neu"}
                self.assertEqual(cls.aus_dict(roh).als_dict(), roh)
        material = {**zeilen["material"], "kennung": "b9", "art": "beton",
                    "sorte": "C30/37", "name": "C30/37"}
        self.assertEqual(MaterialEintrag.aus_dict(material).als_dict(), material)
        for art, cls, pflicht in (
                ("qalastfall", QALastfallEintrag, {"name": "Neu"}),
                ("qaspannungsfall", QASpannungsfallEintrag, {"name": "Neu"}),
                ("qagebrauchsfall", QAGebrauchsfallEintrag, {"name": "Neu"}),
                ("qaknick", QAKnickEintrag, {"name": "Neu"}),
                ("qastabilitaet", QAStabilitaetEintrag, {"name": "Neu"}),
                ("knoten", KnotenEintrag, {}), ("flaeche", FlaecheEintrag, {}),
                ("stab", StabEintrag, {}), ("stablinie", StablinieEintrag, {}),
                ("schubwand", SchubwandEintrag, {}), ("hilfslinie", HilfslinieEintrag, {})):
            with self.subTest(art=art):
                roh = {**zeilen[art], **pflicht}
                self.assertEqual(cls.aus_dict(roh).als_dict(), roh)

    def test_plus_bringt_sie(self):
        vorlage = plus()
        self.assertEqual(vorlage["h"], 300.0)
        # Alle vier: die y-Lagen liegen aussen und kosten x seine statische
        # Höhe -- sie leer zu lassen hiesse, mit einer Höhe zu rechnen, die es
        # auf der Baustelle nicht gibt.
        self.assertEqual([l["grund"]["durchmesser"] for l in vorlage["lagen"]],
                         [12.0] * 4)
        # Eine Einwirkung zum Anfangen, ohne Moment und ohne Kraft.
        einwirkung = vorlage["kombinationen"][0]
        self.assertEqual((einwirkung["M_Ed"], einwirkung["N_Ed"], einwirkung["V_Ed"]),
                         (0.0, 0.0, 0.0))

    def test_neue_lastfaelle_bringen_keine_einwirkung_mit(self):
        """
        Kräfte, Momente und Durchbiegungen jeder neuen Zeile sind null, bis
        jemand sie einträgt (Benutzer, 2026-10-19) -- in jeder Liste der
        Platte und des gezeichneten Querschnitts. Bis dahin standen 30 kNm,
        ein Knickfall unter Druck und w = 2 mm da.
        """
        zeilen = katalogdaten.katalog()["vorlagen"]
        for art in ("kombination", "gebrauchsfall", "knick", "verformungsfall", "spannungsfall",
                    "qalastfall", "qagebrauchsfall", "qaknick", "qaspannungsfall",
                    "qastabilitaet"):
            einwirkungen = {k: v for k, v in zeilen[art].items() if "_Ed" in k or k == "w"}
            with self.subTest(art=art):
                self.assertTrue(einwirkungen)
                self.assertEqual(set(einwirkungen.values()), {0.0})

    def test_ihre_nachweise_sind_ausgeschaltet(self):
        vorlage = plus()
        for feld in ("duktilitaet", "sproede", "zwaengung_biegung", "zwaengung"):
            with self.subTest(feld=feld):
                self.assertIs(vorlage[feld], False)
        self.assertFalse(vorlage["haeufig"]["aus_tragsicherheit"])

    def test_sie_folgt_den_vorgaben_der_beschreibung(self):
        """
        Der eigentliche Punkt: kein zweiter Satz Vorgaben. Ändert sich einer
        in QuerschnittEintrag, ändert sich die Vorlage mit.
        """
        from opencivil.projekt import QuerschnittEintrag

        vorlage = plus()
        leer = QuerschnittEintrag(kennung="x", name="x", beton="b").als_dict()
        for feld in ("duktilitaet", "sproede", "zwaengung_biegung", "zwaengung",
                     "haeufig", "quasistaendig", "automatik_modus",
                     "automatik_teilungen", "automatik_mindestdurchmesser",
                     "rissanforderung", "verformung", "d_max", "k_c", "b"):
            with self.subTest(feld=feld):
                self.assertEqual(vorlage[feld], leer[feld])

    def test_sie_laesst_sich_ohne_nacharbeit_rechnen(self):
        """Was «+» anlegt, rechnet gleich -- mit dem ersten Beton und Stahl des Projekts."""
        projekt, neu = plus(ganz=True)
        antwort = dienst.bearbeite("rechnen", {"projekt": projekt})
        self.assertEqual(antwort.status, 200)
        self.assertIn(neu["kennung"], antwort.daten["zusammenfassungen"])


def plus(ganz=False):
    """
    Eine neue Platte im Beispiel, wie «+» sie anlegt (Dienst ``eintrag_anlegen``)
    -- mit ``ganz`` dazu das Projekt danach.
    """
    daten = dienst.bearbeite("eintrag_anlegen", {"projekt": Projekt.beispiel().als_dict(),
                                                 "liste": "querschnitte"}).daten
    neu = next(q for q in daten["projekt"]["querschnitte"] if q["kennung"] == daten["kennung"])
    return (daten["projekt"], neu) if ganz else neu


class TestDoppelteFallnamen(unittest.TestCase):
    """
    Zwei Lastfälle gleichen Namens ergaben eine Zeile statt zwei.

    Die Nachweise legen ihre Ergebniswerte unter dem Fallnamen ab -- M-N,
    Querkraft und Stahlspannung alle drei. Der zweite überschrieb den ersten,
    ohne Fehler und ohne Warnung: in der Tabelle fehlte einfach eine Zeile.
    """

    def test_zwei_gleiche_kombinationen_werden_gemeldet(self):
        from opencivil.projekt import KombinationEintrag

        projekt = Projekt.beispiel()
        q = projekt.querschnitt("q1")
        q.kombinationen = [KombinationEintrag(name="Feld", M_Ed=30.0),
                           KombinationEintrag(name="Feld", M_Ed=99.0)]
        self.assertIn("«Feld» ist als Tragsicherheitseinwirkung schon vergeben",
                      meldung(projekt))

    def test_auch_haeufige_und_knickfaelle(self):
        from opencivil.projekt import GebrauchsfallEintrag, KnickEintrag

        for feld, eintraege in (
            ("haeufig", [GebrauchsfallEintrag("Gebrauch"), GebrauchsfallEintrag("Gebrauch")]),
            ("knickfaelle", [KnickEintrag("Stütze", N_Ed=-100.0, laenge=3.0,
                                          knicklaenge=3.0),
                             KnickEintrag("Stütze", N_Ed=-200.0, laenge=3.0,
                                          knicklaenge=3.0)]),
        ):
            with self.subTest(feld=feld):
                projekt = Projekt.beispiel()
                q = projekt.querschnitt("q1")
                if feld == "haeufig":
                    q.haeufig.faelle = eintraege
                else:
                    setattr(q, feld, eintraege)
                self.assertIn("schon vergeben", meldung(projekt))

    def test_ein_eigener_fall_darf_nicht_wie_der_abgeleitete_heissen(self):
        """
        Die abgeleiteten tragen den Namen ihrer Kombination mit angehängtem
        Anteil -- wer genau so benennt, trifft denselben Schlüssel.
        """
        from opencivil.projekt import GebrauchsfallEintrag

        projekt = Projekt.beispiel()
        q = projekt.querschnitt("q1")
        q.rissanforderung = "hoch"
        q.haeufig.faelle = [GebrauchsfallEintrag(
            f"{q.kombinationen[0].name} (70 %)", M_Ed=70.0)]
        self.assertIn("aus der Tragsicherheit abgeleitet", meldung(projekt))

    def test_verschiedene_namen_gehen_weiterhin(self):
        """Die Regel darf nicht mehr verbieten als sie muss."""
        from opencivil.projekt import GebrauchsfallEintrag

        projekt = Projekt.beispiel()
        q = projekt.querschnitt("q1")
        q.rissanforderung = "hoch"
        q.haeufig.faelle = [GebrauchsfallEintrag("Gebrauch", M_Ed=70.0),
                            GebrauchsfallEintrag("Gebrauch selten", M_Ed=40.0)]
        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        self.assertEqual(antwort.status, 200)

    def test_zwei_platten_duerfen_dieselben_namen_tragen(self):
        """Der Name muss je Platte eindeutig sein, nicht im ganzen Projekt."""
        d = Projekt.beispiel().als_dict()
        zweite = json.loads(json.dumps(d["querschnitte"][0]))
        zweite["kennung"], zweite["name"] = "q2", "Decke über 1. OG"
        d["querschnitte"].append(zweite)
        self.assertEqual(dienst.bearbeite("rechnen", {"projekt": d}).status, 200)


class TestMaterialsperre(unittest.TestCase):
    """Nur die unveränderte Normsorte darf die Sortenbezeichnung tragen."""

    def test_normsorte_darf_nicht_abweichen(self):
        projekt = Projekt.beispiel()
        projekt.material("b1").abweichungen["f_ck"] = 45.0
        self.assertIn("Normsorte", meldung(projekt))

    def test_normsorte_darf_nicht_umbenannt_werden(self):
        projekt = Projekt.beispiel()
        projekt.material("b1").name = "Mein Beton"
        self.assertIn("eine unveränderte Normsorte muss 'C30/37' heissen", meldung(projekt))

    def test_eigenes_material_heisst_BE_und_BS(self):
        projekt = Projekt.beispiel()
        beton = projekt.eigener_beton("C25/30")
        self.assertTrue(beton.eigenstaendig)
        self.assertEqual((beton.name, beton.sorte, beton.kennung), ("BE1", "C25/30", "b2"))
        beton.abweichungen["f_ck"] = 45.0
        self.assertEqual(projekt.eigener_stahl().name, "S1")
        projekt.aufbauen()  # abweichende Kennwerte sind hier erlaubt

    def test_eigener_name_weicht_belegten_aus(self):
        projekt = Projekt.beispiel()
        projekt.materialien.append(
            MaterialEintrag("b2", "beton", "C30/37", "BE1", eigenstaendig=True))
        self.assertEqual(projekt.eigener_beton().name, "BE2")

    def test_eigenes_material_heisst_nicht_wie_eine_normsorte(self):
        projekt = Projekt.beispiel()
        projekt.materialien.append(
            MaterialEintrag("b2", "beton", "C30/37", "C25/30", eigenstaendig=True))
        self.assertIn("Normsorte", meldung(projekt))

    def test_doppelte_namen_verboten(self):
        projekt = Projekt.beispiel()
        projekt.materialien.append(MaterialEintrag("b2", "beton", "C30/37", "C30/37"))
        with self.assertRaises(ProjektFehler) as ctx:
            projekt.aufbauen()
        # Ohne die Kennungen «(b1 und b2)»: die sieht der Benutzer nirgends.
        self.assertEqual(str(ctx.exception),
                         "Der Name «C30/37» ist zweimal vergeben. Materialnamen müssen "
                         "eindeutig sein, sonst lässt sich im Bericht nicht erkennen, "
                         "welches gemeint ist.")
        self.assertTrue(ctx.exception.falsch)

    def test_ein_falscher_name_oeffnet_sich_und_meldet_sich_beim_rechnen(self):
        """
        Beim Öffnen zählen Kennung und Sorte; Name und Kennwerte erst beim
        Rechnen. Dann rechnet das Material nicht, falsch (seit 2026-12-03),
        und wer es nimmt, sagt es, grau: falsch ist nur das Material.
        """
        for setzen, name, grund in (
                (lambda m: setattr(m, "name", "Mein Beton"),
                 "Mein Beton", "eine unveränderte Normsorte muss 'C30/37' heissen"),
                (lambda m: m.abweichungen.update(f_ck=45.0),
                 "C30/37", "eine Normsorte darf keine abweichenden Kennwerte haben. Bitte "
                           "zuerst zu einem eigenen Material machen")):
            projekt = Projekt.beispiel()
            setzen(projekt.material("b1"))
            roh = projekt.als_dict()
            with self.subTest(grund=grund):
                projekt_aus_datei(roh)
                antwort = dienst.bearbeite("rechnen", {"projekt": roh})
                self.assertEqual(antwort.status, 200)
                unfertige = antwort.daten["unfertige"]
                self.assertEqual(unfertige["materialien"]["b1"],
                                 {"name": name, "grund": grund, "falsch": True})
                self.assertEqual(unfertige["querschnitte"]["q1"], {
                    "name": "Decke über EG", "falsch": False,
                    "grund": f"das Material «{name}» rechnet nicht – warum, steht bei ihm"})

    def test_eine_unbekannte_sorte_haelt_das_oeffnen_auf(self):
        """Ohne Sorte keine Kennwerte -- das Material liesse sich nicht einmal zeigen."""
        roh = Projekt.beispiel().als_dict()
        roh["materialien"][0]["sorte"] = "C31/37"
        with self.assertRaisesRegex(ProjektFehler, "Unbekannte Sorte 'C31/37'"):
            projekt_aus_datei(roh)

    def test_mehrere_materialien_bekommen_indizierte_symbole(self):
        """Sonst stünden im Bericht zwei gleich aussehende Gleichungen."""
        projekt = Projekt.beispiel()
        projekt.materialien.append(
            MaterialEintrag("b2", "beton", "C50/60", "C50/60"))
        aufbau = projekt.aufbauen()
        self.assertIn("C30/37", aufbau.baustoffe["b1"].definition("f_cd").symbol)
        self.assertIn("C50/60", aufbau.baustoffe["b2"].definition("f_cd").symbol)

    def test_einzelnes_material_bleibt_ohne_index(self):
        aufbau = Projekt.beispiel().aufbauen()
        self.assertEqual(aufbau.baustoffe["b1"].definition("f_cd").symbol, "f_{cd}")


class TestMehrfachverwendung(unittest.TestCase):
    def test_zwei_platten_mit_demselben_beton(self):
        """
        Früher scheiterte das ganze Projekt: der Beton wurde von jeder Platte
        erneut angemeldet und das Rechenwerk lehnte die Doppelung ab.
        """
        projekt = Projekt.beispiel()
        zweite = QuerschnittEintrag.aus_dict(projekt.querschnitte[0].als_dict())
        zweite.kennung, zweite.name = "q2", "Zweite Platte"
        projekt.querschnitte.append(zweite)
        aufbau = projekt.aufbauen()
        self.assertEqual(sorted(aufbau.feld("nachweise")), ["q1.x", "q2.x"])
        self.assertTrue(aufbau.werk.loese(*aufbau.alle_nachweisziele()).vollstaendig)


class TestAltesFormat(unittest.TestCase):
    """
    Alte Speicherstände müssen nicht mehr aufgehen (Benutzer, 2026-10-11).
    Eine solche Datei wird nicht umgerechnet und nicht still beschnitten --
    sie nennt das Feld, das es nicht mehr gibt, mit dem, das es heute ist.
    """

    def test_vier_lagen_statt_lagen_unten(self):
        roh = Projekt.beispiel().als_dict()
        platte = roh["querschnitte"][0]
        platte["lagen_unten"] = platte.pop("lagen")[:2]
        with self.assertRaises(ProjektFehler) as fehler:
            Projekt.aus_dict(roh)
        self.assertIn("'lagen_unten' gibt es nicht", str(fehler.exception))
        self.assertIn("Gemeint ist vielleicht 'lagen'", str(fehler.exception))
        self.assertIn("Platte 'Decke über EG'", str(fehler.exception))


class TestNurDieTragrichtungX(unittest.TestCase):
    """
    Schnittgrössen gehören immer zur Tragrichtung x.

    Je Kombination war das einmal wählbar -- x, y oder beide. Nachgewiesen
    wird nur noch x: die y-Lagen stehen im Querschnitt, weil sie die statische
    Höhe von x bestimmen und zum Bewehrungsgehalt zählen, aber kein Nachweis
    fragt nach ihnen. Die halbe Tabelle handelte von einer Richtung, für die
    niemand Schnittgrössen hatte.
    """

    def test_jede_kombination_wirkt_in_x(self):
        projekt = Projekt.beispiel()
        mn = [u for u in self._loesen(projekt).urteile
              if u.art == "M-N" and u.raum.startswith("querschnitt.q1.")]
        self.assertEqual(len(mn), len(projekt.querschnitt("q1").kombinationen))
        self.assertTrue(all("Biegung und Normalkraft x" in u.name for u in mn))

    def test_in_y_entsteht_kein_nachweis(self):
        aufbau = Projekt.beispiel().aufbauen()
        self.assertEqual([s for teil in aufbau.bauteile() for _, s, _ in teil.nachweise
                          if s.endswith(".y")], [])

    def test_ohne_kombination_bleibt_es_stumm(self):
        """
        Keine Kombination ist eine Entscheidung des Benutzers, kein Mangel --
        dafür gibt es keine Warnung. Der M-N-Nachweis entsteht trotzdem: er
        liefert die Eckwerte der Resistenzlinie, und die gehören dem
        Querschnitt. Ein **Urteil** fällt er ohne Kombination nicht.
        """
        projekt = Projekt.beispiel()
        projekt.querschnitt("q1").kombinationen = []
        aufbau = projekt.aufbauen()
        self.assertEqual(sorted(aufbau.feld("nachweise")), ["q1.x"])
        self.assertEqual(aufbau.feld("nachweise")["q1.x"].kombinationen, [])
        # Eine Warnung gibt es -- dass ohne Schnittgrössen kein
        # Tragsicherheitsnachweis läuft. Das ist keine Aussage über die
        # Richtung, und genau darum geht es hier nicht.
        self.assertFalse([w for w in aufbau.warnungen if "Richtung" in w.text])

    def _loesen(self, projekt: Projekt):
        aufbau = projekt.aufbauen()
        return aufbau.werk.loese(*aufbau.alle_nachweisziele())


class TestUnbenutztesMaterial(unittest.TestCase):
    """
    Ein Material, das noch keine Platte verwendet, muss trotzdem gerechnet
    werden -- sonst stünden im Editor leere Felder, obwohl die Sorte alles
    hergibt.
    """

    def test_unbenutzter_beton_wird_gerechnet(self):
        projekt = Projekt.beispiel()
        projekt.materialien.append(MaterialEintrag("b2", "beton", "C12/15", "C12/15"))
        werte = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()}).daten["werte"]
        eigene = [k for k in werte if k.startswith("beton.b2.")]
        self.assertGreaterEqual(len(eigene), 12)
        self.assertIn("beton.b2.f_cd", werte)

    def test_unbenutzter_stahl_wird_gerechnet(self):
        projekt = Projekt.beispiel()
        projekt.materialien.append(MaterialEintrag("s2", "betonstahl", "B700B", "B700B"))
        werte = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()}).daten["werte"]
        self.assertIn("betonstahl.s2.f_yd", werte)

    def test_materialziele_umfassen_alle_kennwerte(self):
        aufbau = Projekt.beispiel().aufbauen()
        ziele = aufbau.materialziele()
        self.assertIn("beton.b1.f_cd", ziele)
        self.assertIn("betonstahl.s1.f_yd", ziele)


class TestNachweisfelder(unittest.TestCase):
    """
    Die Felder je Bauteilart (``Bauteilart.felder``), aus denen Rechenziele,
    Aufteilen und Zwischenspeichern folgen. Stimmen sie nicht, fällt ein
    Nachweis aus allen dreien heraus oder steht am falschen Ort.
    """

    def aufbau(self):
        projekt = Projekt.beispiel()
        q = projekt.querschnitt("q1")
        q.rissanforderung = "hoch"
        q.zwaengung = q.zwaengung_biegung = q.sproede = True
        q.duktilitaet = True
        q.knickfaelle = [KnickEintrag("Stütze", N_Ed=-500.0, M_Ed_1=20.0)]
        for k in q.kombinationen:
            k.V_Ed = 80.0
        return projekt.aufbauen(schnell=True)

    def test_ein_feld_ausserhalb_der_liste_scheitert_laut(self):
        """
        Ein Nachweis in einem Feld, das seine Art nicht fuehrt, stuende
        ausserhalb der Folge von Herleitung und Bericht. Das Anmelden weist
        ihn darum zurueck -- hier ein Nachweis der Platte im Feld einer Analyse.
        """
        aufbau = self.aufbau()
        teil = aufbau.bauteil("q1")
        _, schluessel, nachweis = teil.nachweise[0]
        with self.assertRaises(ValueError) as fehler:
            aufbau.eintragen(teil, "qa_knicken", schluessel, nachweis)
        self.assertIn("'qa_knicken' führt die Bauteilart 'platte' nicht", str(fehler.exception))

    def test_jeder_nachweis_gehoert_zu_genau_einem_bauteil(self):
        """Sonst käme ein Ergebnis beim Zwischenspeichern doppelt oder gar nicht -- auch ein System."""
        aufbau = self.aufbau()
        je_bauteil = [z for b in aufbau.bauteile() for z in aufbau.ziele_von(b.kennung)]
        # Ein Gebundenes stellt seinen Nachweisen voran, woher es kommt.
        systeme = [z for b in aufbau.bauteile() for z in b.vorab + b.weitere_ziele]
        self.assertTrue(systeme)
        self.assertEqual(sorted(je_bauteil), sorted(aufbau.alle_nachweisziele() + systeme))
        for b in aufbau.bauteile():
            for _, _, nachweis in b.nachweise:
                self.assertIs(aufbau.bauteil_von(nachweis), b)


class TestAusgeschaltetHeisstStill(unittest.TestCase):
    """
    Ausgeschaltet heisst nicht weg: der Nachweis rechnet still mit. In
    Tabelle und Herleitung steht er nicht, unter der Tabelle kann ein Hinweis
    stehen. Für jeden Schalter derselbe Mechanismus -- darum ein Test.
    """

    #: Schalter der Platte -> (Feld im Aufbau, Art der Urteile).
    SCHALTER = {
        "duktilitaet": ("duktilitaet", "D"),
        "sproede": ("sproede", "SV"),
        "zwaengung": ("rissnormalkraft", "N_Riss"),
        "zwaengung_biegung": ("zwaengung_biegung", "ZB"),
    }

    #: Dieselben Schalter am gezeichneten Querschnitt -> (Feld, Art, Zahl der
    #: Urteile): je Richtung eines, die Zwängung auf Normalkraft eines für alles.
    QA_SCHALTER = {
        "duktilitaet": ("qa_duktilitaet", "x/d", 4),
        "sproede": ("qa_sproede", "Riss", 4),
        "zwaengung": ("qa_rissnormalkraft", "N_Riss", 1),
        "zwaengung_biegung": ("qa_zwaengung_biegung", "ZB", 4),
    }

    def test_jeder_schalter(self):
        for schalter, (feld, art) in self.SCHALTER.items():
            projekt = Projekt.beispiel()
            setattr(projekt.querschnitt("q1"), schalter, False)
            self._still(projekt, "q1", schalter, feld, art, 2)   # beide x-Lagen

    def test_jeder_schalter_des_gezeichneten_querschnitts(self):
        for schalter, (feld, art, anzahl) in self.QA_SCHALTER.items():
            projekt = Projekt.beispiel()
            setattr(projekt.querschnittsanalyse("a1"), schalter, False)
            self._still(projekt, "a1", schalter, feld, art, anzahl)

    def _still(self, projekt, kennung, schalter, feld, art, anzahl):
        aufbau = projekt.aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        # Nur die des geschalteten Bauteils: die Wand des Hauses im Beispiel
        # ist ein zweiter gezeichneter Querschnitt mit denselben Nachweisen.
        nachweise = [n for n in aufbau.feld(feld).values()
                     if aufbau.bauteil_von(n).kennung == kennung]
        with self.subTest(schalter=schalter, feld=feld):
            self.assertTrue(nachweise and all(n.still for n in nachweise))
            urteile = [u for u in loesung.urteile
                       if u.art == art and any(u.ziel.startswith(n.id) for n in nachweise)]
            self.assertEqual(len(urteile), anzahl)
            self.assertTrue(all(u.still for u in urteile))
            self.assertFalse([u for u in loesung.gefuehrte_urteile if u in urteile])


class TestEinUrteilJeLagennachweis(unittest.TestCase):
    """
    Gerechnet wird jede x-Lage, in der Tabelle steht eine Zeile: die
    schlechtere. Vier Zeilen für eine Frage wären drei zuviel -- beantwortet
    wird sie ohnehin von der schlechteren Lage. Derselbe Mechanismus für jeden
    Lagennachweis (``Nachweis.teilurteile``), darum ein Test.
    """

    def test_jeder_lagennachweis(self):
        projekt = Projekt.beispiel()
        for schalter in TestAusgeschaltetHeisstStill.SCHALTER:
            setattr(projekt.querschnitt("q1"), schalter, True)
        aufbau = projekt.aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        for schalter, (feld, art) in TestAusgeschaltetHeisstStill.SCHALTER.items():
            with self.subTest(schalter=schalter):
                nachweis, = aufbau.feld(feld).values()
                lagen = loesung.befund(nachweis).ergebnisse
                self.assertEqual(len(lagen), 2)                     # beide x-Lagen
                laut = [u for u in loesung.gefuehrte_urteile
                        if u.art == art and u.raum.startswith("querschnitt.q1.")]
                self.assertEqual(len(laut), 1)
                self.assertAlmostEqual(
                    laut[0].erfuellungsgrad.si,
                    min(e.erfuellungsgrad for e in lagen), places=9)


class TestMindestbewehrungsEingaben(unittest.TestCase):
    """
    Die Eingaben der Mindestbewehrung: sie überleben die Datei, und eine
    unbekannte Rissanforderung wird nicht stillschweigend auf die mildeste
    gezogen.
    """

    def test_vorgaben(self):
        q = Projekt.beispiel().querschnitt("q1")
        self.assertEqual(q.rissanforderung, "normal")
        self.assertFalse(q.zwaengung)
        self.assertFalse(q.zwaengung_begrenzt)
        # Die 70 % sind eine Abschaetzung und keine Norm -- eingeschaltet wird
        # sie von Hand. Gerechnet wird sie trotzdem, still.
        self.assertFalse(q.haeufig.aus_tragsicherheit)
        self.assertEqual(q.haeufig.faelle, [])

    def test_eine_beschreibung_ohne_die_felder_bekommt_die_vorgaben(self):
        d = Projekt.beispiel().als_dict()
        for q in d["querschnitte"]:
            for feld in ("rissanforderung", "zwaengung",
                         "zwaengung_begrenzt", "haeufig"):
                q.pop(feld, None)
        q = Projekt.aus_dict(d).querschnitt("q1")
        self.assertEqual(q.rissanforderung, "normal")
        self.assertFalse(q.haeufig.aus_tragsicherheit)

    def test_unbekannte_rissanforderung_wird_gemeldet(self):
        d = Projekt.beispiel().als_dict()
        d["querschnitte"][0]["rissanforderung"] = "mittel"
        with self.assertRaises(ProjektFehler) as fehler:
            Projekt.aus_dict(d)
        self.assertIn("'mittel' gibt es als 'rissanforderung' nicht", str(fehler.exception))

    def test_der_katalog_kennt_die_drei_stufen(self):
        stufen = katalogdaten.katalog()["rissanforderungen"]
        self.assertEqual([s["wert"] for s in stufen],
                         ["normal", "erhoeht", "hoch"])
        self.assertEqual([s["beschriftung"] for s in stufen],
                         ["Normal", "Erhöht", "Hoch"])



class TestBuegelteilung(unittest.TestCase):
    """
    Eine Bügelteilung von null ist ein Fehler und wird gemeldet. Bis
    2026-10-15 wurde sie beim Lesen still zu 200 mm -- die Maske zeigte 0,
    gerechnet wurde mit 200. Seit 2026-11-20 weist sie ihr Feld ab, auch
    ohne Bügel.
    """

    def buegel(self, **felder):
        d = Projekt.beispiel().als_dict()
        d["querschnitte"][0]["querkraftbewehrung"].update(
            {"durchmesser": 10.0, **felder})
        return d

    def fehler(self, d) -> str:
        """Was der Platte fehlt -- das Projekt rechnet weiter."""
        antwort = dienst.bearbeite("rechnen", {"projekt": d})
        self.assertEqual(antwort.status, 200)
        return antwort.daten["unfertige"]["querschnitte"]["q1"]["grund"]

    def test_eine_null_bleibt_beim_lesen_eine_null(self):
        d = self.buegel(abstand_x=0)
        self.assertEqual(Projekt.aus_dict(d).querschnitt("q1").querkraftbewehrung.abstand_x, 0.0)

    def test_nur_was_fehlt_bekommt_die_vorgabe(self):
        d = self.buegel()
        d["querschnitte"][0]["querkraftbewehrung"].pop("abstand_x")
        self.assertEqual(Projekt.aus_dict(d).querschnitt("q1").querkraftbewehrung.abstand_x,
                         200.0)

    def test_teilung_in_x(self):
        self.assertIn("Bügelteilung in x muss grösser als null sein, angegeben ist 0 mm",
                      self.fehler(self.buegel(abstand_x=0)))

    def test_teilung_in_y(self):
        self.assertIn("Bügelteilung in y muss grösser als null sein",
                      self.fehler(self.buegel(abstand_y=0)))

    def test_stabzahl_in_y(self):
        self.assertIn("Bügelzahl in y muss grösser als null sein",
                      self.fehler(self.buegel(art_y="anzahl", anzahl_y=0)))

    def test_auch_ohne_buegel_gilt_die_grenze(self):
        """Das Feld kennt den Durchmesser nicht -- eine Teilung von null ist nie eine."""
        self.assertIn("Bügelteilung in x muss grösser als null sein",
                      self.fehler(self.buegel(durchmesser=0.0, abstand_x=0)))


if __name__ == "__main__":
    unittest.main()
