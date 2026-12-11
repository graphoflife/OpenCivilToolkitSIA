"""Tests für den Duktilitätsnachweis."""

import unittest

from opencivil.core.protokoll import TextBlock
from opencivil.nachweis import duktilitaet
from opencivil.material.betonstahl import betonstahl
from opencivil.projekt import MaterialEintrag, Projekt, ProjektFehler
from opencivil.web import dienst
from tests.karten import saetze, zeilen
from tests.unfertig import meldung


def projekt_mit(an: bool = True, **abweichungen) -> Projekt:
    projekt = Projekt.beispiel()
    q = projekt.querschnitte[0]
    q.duktilitaet = an
    for name, wert in abweichungen.items():
        setattr(q, name, wert)
    return projekt


def mit_stahl(projekt: Projekt, sorte: str) -> Projekt:
    """Die Platte aus einem anderen Stahl -- sie hat einen fuer alle Lagen."""
    projekt.materialien.append(MaterialEintrag("s2", "betonstahl", sorte, sorte))
    projekt.querschnitte[0].stahl = "s2"
    return projekt


def x_lagen(projekt: Projekt):
    """Die beiden Lagen, die nachgewiesen werden -- im Beispiel 2 und 3."""
    q = projekt.querschnitte[0]
    return [n for n in (1, 2, 3, 4) if q.richtung_von(n).value == "x"]


def urteile(projekt: Projekt):
    """
    Was der Nachweis je Lage fand, und die Urteile, wie sie in der Tabelle
    stehen.

    `gefuehrte_urteile` und nicht `urteile`: gerechnet wird jede Lage, und
    die rohe Liste traegt sie auch. In die Zusammenfassung kommt je Nachweis
    nur die schlechteste -- und danach fragen diese Tests.
    """
    aufbau = projekt.aufbauen()
    loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
    return (loesung.befund(aufbau.feld("duktilitaet")["q1"]).ergebnisse,
            {u.name: u for u in loesung.gefuehrte_urteile})


def alle_urteile(projekt: Projekt):
    """Jede Lage einzeln -- so, wie die Bewehrungssuche sie zaehlt."""
    aufbau = projekt.aufbauen()
    return aufbau.werk.loese(*aufbau.alle_nachweisziele()).urteile


class TestDruckzonenhoehe(unittest.TestCase):
    """Die Formel für sich, ohne Rechenwerk."""

    def test_von_hand(self):
        """
        0.85 · x · b · f_cd = A_s · f_yd

            x = 2450e-6 · 434.78e6 / (0.85 · 1.0 · 20e6)
              = 1065.2e3 / 17.0e6
              = 62.7 mm
        """
        x = duktilitaet.druckzonenhoehe(
            a_s=2450e-6, f_yd=434.78e6, b=1.0, f_cd=20.0e6)
        self.assertAlmostEqual(x * 1e3, 62.7, delta=0.1)

    def test_die_grenze_steht_als_benannte_groesse_da(self):
        """Eine 0.35 mitten in einer Bedingung sagt niemandem, was sie ist."""
        self.assertAlmostEqual(duktilitaet.BEIWERT, 0.35)

    def test_die_grenze_haengt_am_stahl(self):
        """
        SIA 262:2025, 4.1.4.2.5: x/d <= 0.35 · 435 N/mm² / f_yd.

            B500:  0.35 · 435 / 434.78 = 0.350
            B700B: 0.35 · 435 / 608.70 = 0.250
        """
        self.assertAlmostEqual(duktilitaet.grenze(0.35, 500e6 / 1.15), 0.3502, delta=1e-4)
        self.assertAlmostEqual(duktilitaet.grenze(0.35, 700e6 / 1.15), 0.2501, delta=1e-4)

    def test_was_die_baustoffe_ausschliessen(self):
        """Klasse A und Beton über C50/60 schliessen die Bedingung aus, B und C nicht."""
        for sorte, f_ck, hindernis in (("B500B", 30e6, ""), ("B500C", 50e6, ""),
                                       ("B500A", 30e6, "Duktilitätsklasse A"),
                                       ("B500B", 55e6, "über C50/60")):
            with self.subTest(sorte=sorte, f_ck=f_ck):
                grund = duktilitaet.hindernis([betonstahl(sorte)], f_ck)
                if hindernis:
                    self.assertIn(hindernis, grund)
                    self.assertIn("4.1.4.2.6", grund)
                else:
                    self.assertEqual(grund, "")


class TestNachweis(unittest.TestCase):
    def test_erste_lage_von_hand(self):
        """
        2. Lage, x: Grund ⌀18@150 (A = 1696 mm²) und Zulage ⌀12@150
        (A = 754 mm²). Sie liegt innen -- unter ihr die y-Lage ⌀12 --, darum
        ist der Hebel kleiner als bei einer aussen liegenden Lage.

            A_s = 2450 mm²
            d   = z = 243.1 mm     (untere Lage -> gedrückt ist oben)
            x   = 62.7 mm          (hängt nur von A_s ab, nicht von d)
            x/d = 0.258 ≤ 0.350    -> erfüllt (0.35 · 435 / 434.78)
            α   = 0.350/0.258 = 1.36
        """
        lagen, gefunden = urteile(projekt_mit())
        erg = lagen[0]
        self.assertEqual(erg.lage.nummer, 2)
        self.assertAlmostEqual(erg.a_s * 1e6, 2450.0, delta=2.0)
        self.assertAlmostEqual(erg.d * 1e3, 243.1, delta=0.2)
        self.assertAlmostEqual(erg.x * 1e3, 62.7, delta=0.2)
        self.assertAlmostEqual(erg.verhaeltnis, 0.258, delta=0.002)
        self.assertTrue(erg.erfuellt)
        self.assertAlmostEqual(erg.erfuellungsgrad, 1.36, delta=0.02)

    def test_der_erfuellungsgrad_ist_die_grenze_durch_das_verhaeltnis(self):
        lagen, _ = urteile(projekt_mit())
        for erg in lagen:
            if not erg.machbar:
                continue
            with self.subTest(lage=erg.lage.nummer):
                self.assertAlmostEqual(erg.erfuellungsgrad, erg.grenze / erg.verhaeltnis)

    def test_bei_den_oberen_lagen_wird_von_unten_gemessen(self):
        """
        d gilt ab der **gedrückten** Randfaser. Bei einer oberen Lage ist das
        die Unterkante, also d = h - z. Wer hier z stehen liesse, bekäme eine
        Zahl, die keine statische Höhe ist -- derselbe Fehler, der beim
        Querkraftnachweis einmal d = 39 mm lieferte.
        """
        projekt = projekt_mit()
        lagen, _ = urteile(projekt)
        nach_lage = {e.lage.nummer: e for e in lagen}
        h = 0.300
        untere, obere = x_lagen(projekt)

        unten = nach_lage[untere]
        self.assertAlmostEqual(unten.d, unten.z)

        oben = nach_lage[obere]
        self.assertAlmostEqual(oben.d, h - oben.z)
        self.assertLess(oben.z, h / 2)          # liegt wirklich oben
        self.assertGreater(oben.d, h / 2)

    def test_eine_lage_zaehlt_mit_ihrem_schwerpunkt(self):
        """
        Grundbewehrung und Zulage liegen auf leicht verschiedenen Höhen, sind
        aber eine Lage. Gerechnet wird mit dem gemeinsamen Schwerpunkt.
        """
        ohne = projekt_mit()
        untere = x_lagen(ohne)[0]
        ohne.querschnitte[0].lagen[untere - 1].zulage.durchmesser = 0.0
        mit = projekt_mit()

        nur_grund = urteile(ohne)[0][0]
        beide = urteile(mit)[0][0]

        self.assertGreater(beide.a_s, nur_grund.a_s)
        # Die Zulage liegt weiter innen, zieht den Schwerpunkt also nach oben.
        self.assertLess(beide.d, nur_grund.d)
        # Mehr Stahl bei kleinerem Hebel: die Druckzone wird tiefer.
        self.assertGreater(beide.verhaeltnis, nur_grund.verhaeltnis)

    def test_zu_viel_bewehrung_faellt_durch(self):
        projekt = projekt_mit()
        untere = x_lagen(projekt)[0]
        lage = projekt.querschnitte[0].lagen[untere - 1]
        lage.grund.durchmesser = 34.0
        lage.grund.abstand = 75.0
        lagen, gefunden = urteile(projekt)
        erg = lagen[0]
        self.assertGreater(erg.verhaeltnis, erg.grenze)
        self.assertFalse(erg.erfuellt)
        self.assertLess(
            gefunden[f"Duktilität – {untere}. Lage"].erfuellungsgrad.si, 1.0)

    def test_eine_leere_lage_wird_nicht_nachgewiesen(self):
        """
        Ohne Stahl gibt es keine Druckzone, deren Höhe sich begrenzen liesse:
        die Lage fällt weg, die andere wird geprüft (Benutzer, 2026-10-19).
        Bis dahin stand sie mit «ohne Bewehrung → kein Nachweis» als nicht
        erfüllt da -- und mit ihr die ganze Platte.
        """
        projekt = projekt_mit()
        untere, obere = x_lagen(projekt)
        lage = projekt.querschnitte[0].lagen[untere - 1]
        lage.grund.durchmesser = 0.0
        lage.zulage.durchmesser = 0.0

        ergebnisse, gefunden = urteile(projekt)
        self.assertEqual([e.lage.nummer for e in ergebnisse], [obere])
        self.assertNotIn(f"Duktilität – {untere}. Lage", gefunden)
        self.assertIsNotNone(gefunden[f"Duktilität – {obere}. Lage"].einwirkung)

    def test_bekommt_er_trotzdem_eine_leere_lage_meldet_er_sich(self):
        """
        Die leere Lage lässt schon der Aufbau weg. Gibt er sie doch weiter,
        ist das sein Fehler -- und kein Urteil «ohne Bewehrung», das als
        nicht erfüllt zählte.
        """
        projekt = projekt_mit()
        untere, obere = x_lagen(projekt)
        lage = projekt.querschnitte[0].lagen[untere - 1]
        lage.grund.durchmesser = 0.0
        lage.zulage.durchmesser = 0.0
        querschnitt = projekt.aufbauen().feld("duktilitaet")["q1"].querschnitt

        with self.assertRaisesRegex(ValueError, f"die {untere}. Lage hat keinen"):
            duktilitaet.Duktilitaet(querschnitt, [untere, obere])

    def test_die_herleitung_zeigt_die_rechnung(self):
        from opencivil.core.protokoll import GleichungBlock

        aufbau = projekt_mit().aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        bloecke = [b for b in loesung.protokoll.alle_bloecke()
                   if isinstance(b, GleichungBlock)]
        titel = [b.titel for b in bloecke]
        for erwartet in ("Kräftegleichgewicht bei M_Ed = 0", "Bedingung",
                         "Druckzonenhöhe bei reiner Biegung",
                         "Bezogene Druckzonenhöhe"):
            self.assertIn(erwartet, titel)
        # Die Zahlen stehen mit drin, nicht bloss die Formel.
        rechnung = next(b for b in bloecke
                        if b.titel == "Druckzonenhöhe bei reiner Biegung")
        self.assertIn(r"\mathrm{mm}^{2}", rechnung.latex)


class TestHerleitungAusVorlagen(unittest.TestCase):
    """
    Der Pilot: die Herleitung entsteht aus Vorlagen. Jede Formel steht einmal
    mit Symbolen da; Zahlen, Einheiten und Umrechnungen setzt die Vorlage ein.
    """

    @classmethod
    def setUpClass(cls):
        from opencivil.core.protokoll import GleichungBlock

        cls.aufbau = projekt_mit().aufbauen()
        loesung = cls.aufbau.werk.loese(*cls.aufbau.alle_nachweisziele())
        cls.bloecke = [b for b in loesung.protokoll.alle_bloecke()
                       if isinstance(b, GleichungBlock)]
        cls.nachweis = next(iter(cls.aufbau.feld("duktilitaet").values()))
        cls.befund = loesung.befund(cls.nachweis)

    def block(self, wert_id):
        return next(b for b in self.bloecke if b.wert_id == wert_id)

    def test_verhaeltnis_und_grad_tragen_die_werte_des_nachweises(self):
        """Damit hebt die Rückverfolgung genau diese Zeilen hervor."""
        for nummer in x_lagen(projekt_mit()):
            with self.subTest(lage=nummer):
                grad = self.block(self.nachweis.d_ausnutzung[nummer].id)
                self.assertEqual(grad.titel, "Erfüllungsgrad")
                self.assertIsNotNone(grad.formelzeile)
                verhaeltnis = self.block(self.nachweis.d_verhaeltnis[nummer].id)
                self.assertIn(r"\frac{x}{d_{", verhaeltnis.latex)

    def test_der_grad_folgt_der_regel_fuer_erfuellungsgrade(self):
        """Gesetzt wie in der Tabelle -- nicht mit der Stellenzahl des Werts."""
        from opencivil.core.wert import grad_als_text

        for erg in self.befund.ergebnisse:
            grad = self.block(self.nachweis.d_ausnutzung[erg.lage.nummer].id)
            self.assertEqual(
                grad.formelzeile.ergebnis,
                grad_als_text(erg.erfuellungsgrad, erg.erfuellt, latex=True))

    def test_der_schwerpunkt_zeigt_seine_zahlen(self):
        schwerpunkt = next(b for b in self.bloecke
                           if b.titel == "Gemeinsamer Schwerpunkt der Lage")
        # Beide Posten mit Querschnitt und Höhe, nicht nur das Resultat.
        self.assertIn(r"1696\,\mathrm{mm}^{2} \cdot 244\,\mathrm{mm}", schwerpunkt.latex)


class TestStahl(unittest.TestCase):
    """Die Grenze folgt dem Stahl der Platte, und Klasse A schliesst sie aus."""

    def test_b700b_hat_die_tiefere_grenze(self):
        """
        Dieselbe Lage aus B700B: f_yd = 608.7 N/mm², also tiefere Grenze und
        tiefere Druckzone zugleich -- bis 2026-11-14 hielt sie 0.35.

            x      = 2450e-6 · 608.7e6 / (0.85 · 1.0 · 20e6) = 87.7 mm
            x/d    = 87.7 / 243.1 = 0.361
            Grenze = 0.35 · 435 / 608.7 = 0.250
        """
        erg = urteile(mit_stahl(projekt_mit(), "B700B"))[0][0]
        self.assertAlmostEqual(erg.grenze, 0.2501, delta=1e-4)
        self.assertAlmostEqual(erg.verhaeltnis, 0.361, delta=0.002)
        self.assertFalse(erg.erfuellt)
        self.assertAlmostEqual(erg.erfuellungsgrad, erg.grenze / erg.verhaeltnis)

    def test_klasse_a_ist_nicht_fuehrbar(self):
        lagen, gefunden = urteile(mit_stahl(projekt_mit(), "B500A"))
        for erg in lagen:
            with self.subTest(lage=erg.lage.nummer):
                self.assertFalse(erg.machbar)
                self.assertFalse(erg.erfuellt)
                self.assertIn("Duktilitätsklasse A", erg.begruendung)


class TestEigeneGrenze(unittest.TestCase):
    """Der Beiwert k der Grenze je Platte: Vorgabe 0.35, höchstens 0.5."""

    def dicke_untere_lage(self, grenze: float) -> Projekt:
        """⌀26@150 + ⌀10@150 unten: x/d = 0.435 -- über 0.35, unter 0.5."""
        projekt = projekt_mit(x_d_max=grenze)
        lage = projekt.querschnitte[0].lagen[x_lagen(projekt)[0] - 1]
        lage.grund.durchmesser, lage.zulage.durchmesser = 26.0, 10.0
        return projekt

    def test_die_vorgabe_ist_die_des_nachweises(self):
        self.assertEqual(Projekt.beispiel().querschnitt("q1").x_d_max,
                         duktilitaet.BEIWERT)

    def test_sie_entscheidet_ueber_erfuellt(self):
        for grenze, erfuellt in ((0.35, False), (0.5, True)):
            erg = urteile(self.dicke_untere_lage(grenze))[0][0]
            with self.subTest(grenze=grenze):
                self.assertAlmostEqual(erg.verhaeltnis, 0.435, delta=0.002)
                self.assertIs(erg.erfuellt, erfuellt)
                self.assertAlmostEqual(erg.grenze, grenze * 435 / (500 / 1.15))
                self.assertAlmostEqual(erg.erfuellungsgrad, erg.grenze / erg.verhaeltnis)

    def test_ausserhalb_ist_ein_fehler_mit_grund(self):
        for grenze in (0.0, 0.6):
            with self.subTest(grenze=grenze):
                text = meldung(projekt_mit(x_d_max=grenze))
                self.assertIn("k der Grenze x/d", text)
                self.assertIn("höchstens 0.5", text)

    def test_eine_andere_grenze_steht_in_der_herleitung(self):
        """Ein geänderter Beiwert ist eine Annahme -- die muss man finden."""
        for grenze, steht_da in ((duktilitaet.BEIWERT, False), (0.45, True)):
            aufbau = projekt_mit(x_d_max=grenze).aufbauen()
            loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
            texte = [b.text for b in loesung.protokoll.alle_bloecke()
                     if isinstance(b, TextBlock)]
            with self.subTest(grenze=grenze):
                self.assertIs(any("Beiwert eingegeben: k = 0.45" in text
                                  for text in texte), steht_da)

    def test_eine_alte_datei_bekommt_die_vorgabe(self):
        d = Projekt.beispiel().als_dict()
        d["querschnitte"][0].pop("x_d_max")
        self.assertEqual(Projekt.aus_dict(d).querschnitt("q1").x_d_max,
                         duktilitaet.BEIWERT)


class TestVorgabeUndAblage(unittest.TestCase):
    def test_eine_beschreibung_ohne_das_feld_bekommt_die_vorgabe(self):
        """Eine Datei aus der Zeit vor diesem Nachweis muss weiter laufen."""
        d = Projekt.beispiel().als_dict()
        for q in d["querschnitte"]:
            q.pop("duktilitaet", None)
        projekt = Projekt.aus_dict(d)
        self.assertIs(projekt.querschnitt("q1").duktilitaet, False)

    def test_eine_alte_liste_je_lage_wird_genannt(self):
        """
        Früher war das eine Wahl je Lage. Eine Datei von damals bringt die
        Liste noch mit -- sie wird genannt und nicht mehr gedeutet.
        """
        d = Projekt.beispiel().als_dict()
        d["querschnitte"][0]["duktilitaet"] = [False, True]
        with self.assertRaises(ProjektFehler) as fehler:
            Projekt.aus_dict(d)
        self.assertIn("'duktilitaet' ist ein Schalter", str(fehler.exception))


class TestInDerZusammenfassung(unittest.TestCase):
    def test_die_zeile_steht_unter_den_tragsicherheitsnachweisen(self):
        projekt = projekt_mit()
        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        paare = [(z["zellen"][0]["text"], z["zellen"][1]["text"])
                 for z in zeilen(antwort.daten["zusammenfassungen"]["q1"])]
        # Eine Zeile, nicht vier: die ungünstigere der beiden x-Lagen.
        dukt = [pa for pa in paare if pa[0] == "Duktilität"]
        self.assertEqual(len(dukt), 1)
        self.assertGreater(
            paare.index(dukt[0]),
            paare.index(("Biegung und Normalkraft", "Feld")))

    def test_eine_leere_lage_steht_nicht_in_der_tabelle(self):
        """In der Zeile der Duktilität steht die Lage mit Stahl, mit Zahlen."""
        projekt = projekt_mit()
        untere, obere = x_lagen(projekt)
        lage = projekt.querschnitte[0].lagen[untere - 1]
        lage.grund.durchmesser = 0.0
        lage.zulage.durchmesser = 0.0

        antwort = dienst.bearbeite("rechnen", {"projekt": projekt.als_dict()})
        karten = antwort.daten["zusammenfassungen"]["q1"]
        betroffen = [z for z in zeilen(karten) if z["zellen"][0] == {"text": "Duktilität"}]
        self.assertEqual([z["zellen"][1] for z in betroffen], [{"text": f"{obere}. Lage"}])
        # Kein Satz darunter erklaert einen Widerstand von null.
        self.assertFalse([s for s in saetze(karten, "nachweise", "hinweis")
                          if betroffen[0]["bezeichnung"] in s])
        self.assertNotEqual(betroffen[0]["zellen"][2], {"text": "–"})
