"""
Die Vorgaben eines Nachweises stehen einmal (opencivil/core/vorgaben.py): die
Herleitung zeigt sie in ihren Kästen, die Maske in ihren Karten. Bis
2026-11-20 schrieben die Masken die Tafeln ab -- ein neues Feld des Kerns
erschien dort nie, und die Zeichen liefen auseinander.
"""

import dataclasses
import itertools
import unittest

from opencivil.core.berechnung import Vorgabe
from opencivil.core.einheiten import EINHEITSLOS, M
from opencivil.core.vorgaben import Feld, Gruppe, mit_index
from opencivil.durchstanzen.flaeche import Lage, Stuetzenform
from opencivil.durchstanzen.stelle import KeArt, Naeherungsstufe, Plattenart
from opencivil.einwirkungen.schnee import Dachform, Hoehensprung
from opencivil.erddruck.wand import Erddruckart
from opencivil.erddruck.werk import Grundwasser
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.pfahl.boden import Mantel
from opencivil.pfahl.pfahl import Grundlage, Pfahlart, Spitze, Tragglied, Umrechnung
from opencivil.projekt import Projekt
from opencivil.projekt.eintraege import KnickEintrag
from opencivil.projekt.qa_lastfaelle import QALastfallEintrag
from opencivil.projekt.querschnittsanalyse import QAKnickEintrag
from opencivil.projekt.stabilitaet import STABILE, QAStabilitaetEintrag
from opencivil.web.katalogdaten import katalog


def herleitung(rechnung):
    """
    Die Vorgaben einer Rechnung, wie die Herleitung sie zeigt: Kasten und
    Kurzname. Ohne die Vorgaben ohne Kasten, die keine Maske zeigt -- etwa
    g = 10 m/s² für das Eigengewicht.
    """
    return [(b.gruppe, b.ausgabe.kurzname) for b in rechnung.berechnungen
            if isinstance(b, Vorgabe) and b.gruppe]


def maske(klasse, eintrag, gelesen=None):
    """Was die Maske eines Eintrags zeigt, wie `eingabegruppen` es auswählt: Gruppe und Feld."""
    return [(g["schluessel"], f["feld"]) for g in katalog()["vorgaben"][klasse]
            for f in g["felder"]["|".join(str(eintrag[n]) for n in g["nach"])]
            if gelesen is None or f["feld"] in gelesen]


class TestBausteine(unittest.TestCase):
    def test_die_nummer_einer_schicht_kommt_in_den_index(self):
        for zeichen, erwartet in (("d", "d_{2}"), ("M_E", "M_{E,2}"), ("M'_E", "M'_{E,2}"),
                                  ("s_{u,k}", "s_{u,k,2}"), (r"\varphi'_k", r"\varphi'_{k,2}"),
                                  (r"\gamma", r"\gamma_{2}")):
            with self.subTest(zeichen=zeichen):
                self.assertEqual(mit_index(zeichen, 2), erwartet)

    def test_eine_gruppe_je_stellung_ihrer_wahlen(self):
        gruppe = Gruppe("Boden", lambda verhalten: (
            Feld("a", "a", M, "Ein Mass", beschriftung="Mass"),
            *((Feld("b", "b", M, "Dicke der #"),) if verhalten is Verhalten.DRAINIERT else ()),
        ), nach=("verhalten",))
        ausgeschrieben = gruppe.als_dict({"verhalten": tuple(Verhalten)})
        self.assertEqual({w: [f["feld"] for f in fs] for w, fs in ausgeschrieben["felder"].items()},
                         {"drainiert": ["a", "b"], "undrainiert": ["a"]})
        a, b = ausgeschrieben["felder"]["drainiert"]
        self.assertEqual((a["beschriftung"], b["beschriftung"]), ("Mass", "Dicke der Schicht"))
        self.assertEqual((a["feld"], b["feld"]), ("a", "b"))
        eintrag = type("E", (), {"verhalten": Verhalten.UNDRAINIERT})()
        self.assertEqual([f.kurz for f in gruppe.fuer(eintrag)], ["a"])
        self.assertEqual(Feld("b", "b", M, "Dicke der #").nummeriert(3).beschreibung,
                         "Dicke der Schicht 3")

    def test_ja_und_nein_wie_in_javascript(self):
        """
        Eine Wahl, die kein Feld des Eintrags ist, bringt ihre Stellungen mit;
        ja und nein heissen im Katalog wie in JavaScript, «true» und «false».
        """
        gruppe = Gruppe("Fall", lambda einachsig: (
            Feld("a", "a", M, "Ein Mass"), *(() if einachsig else (Feld("b", "b", M, "Noch eins"),))),
            nach=("einachsig",), stellungen=(("einachsig", (True, False)),))
        self.assertEqual(gruppe.aus_der_beschreibung, ())
        self.assertEqual({w: [f["feld"] for f in fs] for w, fs in gruppe.als_dict({})["felder"].items()},
                         {"true": ["a"], "false": ["a", "b"]})


class TestMaskeWieHerleitung(unittest.TestCase):
    """Die Maske zeigt genau die Vorgaben der Herleitung, in denselben Gruppen und derselben Folge."""

    def test_durchstanzen(self):
        """
        Je Stellung der Wahlen, mit dem, was der Nachweis liest: die Maske
        nimmt es aus dem Katalog, der Test von der Stelle selbst -- dass beides
        gleich ist, prüft tests/test_durchstanzen.py.
        """
        for lage, form, stufe, ke, plattenart in itertools.product(
                Lage, Stuetzenform, Naeherungsstufe, KeArt, Plattenart):
            with self.subTest(lage=lage, form=form, stufe=stufe, ke=ke, plattenart=plattenart):
                p = Projekt(name="Probe")
                d = p.durchstanzen("S", beton=p.beton().kennung, stahl=p.stahl().kennung,
                                   lage=lage.value, form=form.value, stufe=stufe.value,
                                   ke=ke.value, plattenart=plattenart.value)
                stelle = p.aufbauen().objekte("durchstanzen")[d.kennung]
                self.assertEqual(maske("durchstanz", d.als_dict(), set(stelle.eingaben())),
                                 herleitung(stelle))

    def test_grundbruch(self):
        for verhalten in Verhalten:
            with self.subTest(verhalten=verhalten):
                p = Projekt(name="Probe")
                p.fluessigkeit()
                p.eigener_boden(s_u=50.0)
                g = p.grundbruch("F", verhalten=verhalten.value)
                aufbau = p.aufbauen()
                self.assertEqual(maske("grundbruch", g.als_dict()),
                                 herleitung(aufbau.grundbrueche[g.kennung]))

    def test_setzung(self):
        """Die Schichten zeigt die Maske je in einer Zeile, die Herleitung je in einem Kasten."""
        p = Projekt(name="Probe")
        s = p.setzung("F")
        s.schicht("Lehm", d=2.0, boden=p.eigener_boden(M_E=10.0, M_E_strich=40.0).kennung)
        s.schicht("Kies", d=3.0, boden=p.eigener_boden(M_E=60.0, M_E_strich=180.0).kennung)
        eintrag = s.als_dict()
        erwartet = maske("setzung", eintrag)
        for i, schicht in enumerate(eintrag["schichten"], start=1):
            erwartet += [(f"Schicht {i}: {schicht['name']}", f"{feld}_{i}")
                         for _, feld in maske("schicht", schicht)]
        self.assertEqual(erwartet, herleitung(p.aufbauen().setzungen[s.kennung]))

    def test_pfahl(self):
        """Jede Stellung der Wahlen des Pfahls, darunter je eine Schicht jeder Stellung."""
        for art, tragglied, grundlage, umrechnung, spitze in itertools.product(
                Pfahlart, Tragglied, Grundlage, Umrechnung, Spitze):
            with self.subTest(art=art, tragglied=tragglied, grundlage=grundlage,
                              umrechnung=umrechnung, spitze=spitze):
                p = Projekt(name="Probe")
                p.fluessigkeit()
                boden = p.eigener_boden(s_u=50.0).kennung
                beton = p.beton().kennung if art is Pfahlart.BOHRPFAHL else ""
                t = p.pfahl("P", stahl=p.stahl().kennung, beton=beton, art=art.value,
                            tragglied=tragglied.value, grundlage=grundlage.value,
                            umrechnung=umrechnung.value, spitze=spitze.value)
                for verhalten, mantel in itertools.product(Verhalten, Mantel):
                    t.schicht(f"{verhalten.value}, {mantel.value}", boden=boden,
                              verhalten=verhalten.value, mantel=mantel.value)
                eintrag = t.als_dict()
                erwartet = maske("pfahl", eintrag)
                for i, schicht in enumerate(eintrag["schichten"], start=1):
                    erwartet += [(f"Schicht {i}: {schicht['name']}", f"{feld}_{i}")
                                 for _, feld in maske("pfahlschicht", schicht)]
                self.assertEqual(erwartet, herleitung(p.aufbauen().pfaehle[t.kennung]))

    def test_erddruck(self):
        """
        Jede Stellung von Erddruckart und Grundwasser, darunter eine Schicht
        je Verhalten: die Zahlen des Bodens liest die Wand am Boden, in der
        Maske steht je Schicht nur ihre Dicke.
        """
        for art, grundwasser in itertools.product(Erddruckart, Grundwasser):
            with self.subTest(art=art, grundwasser=grundwasser):
                p = Projekt(name="Probe")
                p.fluessigkeit()
                boden = p.eigener_boden(c_k=5.0, s_u=50.0).kennung
                k = p.erddruck("W", art=art.value, grundwasser=grundwasser.value)
                k.schicht("Lehm", d=1.0, boden=boden, verhalten="undrainiert")
                k.schicht("Kies", d=3.0, boden=boden)
                eintrag = k.als_dict()
                erwartet = maske("erddruck", eintrag)
                for i, schicht in enumerate(eintrag["schichten"], start=1):
                    erwartet += [(f"Schicht {i}: {schicht['name']}", f"{feld}_{i}")
                                 for _, feld in maske("erddruckschicht", schicht)]
                self.assertEqual(erwartet, herleitung(p.aufbauen().objekte("erddruck")[k.kennung]))

    def test_schnee_und_wind(self):
        """Jede Dachform, mit und ohne Höhensprung."""
        for form, sprung in itertools.product(Dachform, Hoehensprung):
            with self.subTest(form=form, sprung=sprung):
                p = Projekt(name="Probe")
                v = p.lastgebaeude("V", dachform=form.value, hoehensprung=sprung.value)
                self.assertEqual(maske("schneewind", v.als_dict()),
                                 herleitung(p.aufbauen().objekte("schnee_wind")[v.kennung]))

    def test_mauerwerk(self):
        """
        Die Dicke der Wand in der Kachel «Mauerwerk», die Ausmitte am Fuss in
        «Ränder», nur wenn er gelenkig ist, die Höhe einer Lage in
        «Gebrauch», in «Konstruktion» die Einbindetiefe nur, wo die Decke
        teilweise einbindet, das Überbindemass quer nur im Verband -- wie in
        den Kästen der Herleitung.
        """
        gebrauch = ("Gebrauch", "h_0")
        steine = [("Konstruktion", "l_St"), ("Konstruktion", "ue")]
        for felder, erwartet in (
                ({"fuss": "gelenkig"}, [("Mauerwerk", "t"), ("Ränder", "e_u"), gebrauch, *steine]),
                ({"fuss": "eingespannt"}, [("Mauerwerk", "t"), gebrauch, *steine]),
                ({"fuss": "eingespannt", "decke": "teilweise", "mauerung": "verband"},
                 [("Mauerwerk", "t"), gebrauch, ("Konstruktion", "a_D"), *steine,
                  ("Konstruktion", "ue_q")])):
            with self.subTest(**felder):
                p = Projekt(name="Probe")
                p.mauerwerk("MK")
                w = p.wand("Wand", t=175, **felder)
                self.assertEqual(maske("mauerwerk", w.als_dict()), erwartet)
                self.assertEqual(herleitung(p.aufbauen().mauerwerke[w.kennung]), erwartet)


class TestKnickenUndKippen(unittest.TestCase):
    """
    Die Spalten eines Falls von Knicken und Kippen kommen aus dem Kern
    (opencivil/projekt/stabilitaet.py), je Bauweise und Biegung -- bis
    2026-12-03 standen sie mit Zeichen und Titel in qa_stabilitaet.js.
    """

    def spalten(self, bauweise, einachsig):
        gruppe, = katalog()["vorgaben"]["qastabilitaet"]
        return gruppe["felder"][f"{bauweise}|{str(einachsig).lower()}"]

    def test_je_bauweise_die_spalten_von_bisher(self):
        stahl = ["N_Ed", "L_K_y", "L_K_z", "L_D", "M_y_Ed", "psi_y"]
        holz = ["N_Ed", "L_K_y", "L_K_z", "L_D", "M_y_Ed"]
        verbund = ["N_Ed", "staendig", "L_K_y", "L_K_z", "L", "M_y_Ed", "psi_y"]
        for bauweise, einachsig, erwartet in (
                ("stahl", True, stahl), ("stahl", False, stahl + ["M_z_Ed", "psi_z"]),
                ("holz", True, holz), ("holz", False, holz + ["M_z_Ed"]),
                ("verbund", True, verbund), ("verbund", False, verbund + ["M_z_Ed", "psi_z"])):
            with self.subTest(bauweise=bauweise, einachsig=einachsig):
                self.assertEqual([f["feld"] for f in self.spalten(bauweise, einachsig)], erwartet)

    def test_einheit_des_feldes_und_leer_nur_bei_lasten(self):
        """Jede Spalte ist ein Feld des Falls, in seiner Einheit; geleert heisst nur eine Last null."""
        felder = {f.name: f for f in dataclasses.fields(QAStabilitaetEintrag)}
        for bauweise in STABILE:
            for spalte in QAStabilitaetEintrag.VORGABEN[0].felder(bauweise, False):
                with self.subTest(bauweise=bauweise.value, feld=spalte.kurz):
                    self.assertEqual(spalte.einheit,
                                     felder[spalte.kurz].metadata["bereich"].einheit or EINHEITSLOS)
                    self.assertEqual(spalte.leer,
                                     0.0 if spalte.kurz in ("N_Ed", "M_y_Ed", "M_z_Ed") else None)

    def test_das_holz_hat_seine_kipplaenge(self):
        stahl, holz = ({f["feld"]: f["beschreibung"] for f in self.spalten(b, True)}
                       for b in ("stahl", "holz"))
        self.assertEqual(holz["L_D"], "Kipplänge: Abstand der seitlichen Halterungen")
        self.assertIn("Druckgurt", stahl["L_D"])


class TestLastfallspalten(unittest.TestCase):
    """
    Die Spalten eines Lastfalls der Querschnittsanalyse kommen aus dem Kern
    (opencivil/projekt/qa_lastfaelle.py) -- bis 2026-12-03 standen sie mit
    Zeichen und Titel in querschnittsanalyse.js.
    """

    def spalten(self, klasse, blechverbund, einachsig):
        gruppe, = katalog()["vorgaben"][klasse]
        return gruppe["felder"][f"{str(blechverbund).lower()}|{str(einachsig).lower()}"]

    def test_die_spalten_von_bisher(self):
        alle = ["N_Ed", "M_y_Ed", "M_z_Ed", "V_y_Ed", "V_z_Ed", "T_Ed"]
        for klasse, einachsig, erwartet in (
                ("qalastfall", False, alle), ("qalastfall", True, ["N_Ed", "M_y_Ed", "V_z_Ed", "T_Ed"]),
                ("qagebrauchsfall", False, alle[:3]), ("qagebrauchsfall", True, alle[:2])):
            with self.subTest(klasse=klasse, einachsig=einachsig):
                self.assertEqual([f["feld"] for f in self.spalten(klasse, False, einachsig)], erwartet)

    def test_die_titel_von_bisher(self):
        """Was sie ist, in der Einheit ihres Feldes, und ihr Vorzeichen -- wie die Maske sie zusammensetzt."""
        einheiten = katalog()["felder"]["qalastfall"]
        titel = [f"{f['beschreibung']} in {einheiten[f['feld']]['einheit']} – {f['hinweis']}"
                 for f in self.spalten("qalastfall", False, False)]
        self.assertEqual(titel, [
            "Normalkraft in kN – Zug positiv", "Moment um y in kNm – positiv: Zug unten",
            "Moment um z in kNm – positiv: Zug links", "Querkraft in y in kN – positiv nach rechts",
            "Querkraft in z in kN – positiv nach oben", "Torsion in kNm – positiv im Gegenuhrzeigersinn"])

    def test_die_blechverbunddecke_zeigt_den_rest_nur_mit_zahl(self):
        """Sie trägt N, M_y und V_z (5.4.1.1): M_z, V_y und T stehen, solange ein Fall dort eine Zahl hat."""
        for klasse, quer in (("qalastfall", {"M_z_Ed", "V_y_Ed", "T_Ed"}), ("qagebrauchsfall", {"M_z_Ed"})):
            for einachsig in (True, False):
                with self.subTest(klasse=klasse, einachsig=einachsig):
                    spalten = self.spalten(klasse, True, einachsig)
                    self.assertEqual({f["feld"] for f in spalten if f.get("nur_mit_zahl")}, quer)
                    self.assertTrue(all("5.4.1.1" in f["referenz"] for f in spalten if f.get("nur_mit_zahl")))

    def test_einheit_des_feldes_und_leer_null(self):
        """Eine Last, die man leert, ist keine Last."""
        felder = {f.name: f for f in dataclasses.fields(QALastfallEintrag)}
        for spalte in QALastfallEintrag.VORGABEN[0].felder(False, False):
            with self.subTest(feld=spalte.kurz):
                self.assertEqual(spalte.einheit, felder[spalte.kurz].metadata["bereich"].einheit)
                self.assertEqual(spalte.leer, 0.0)


class TestKnickspalten(unittest.TestCase):
    """
    Die Spalten eines Knickfalls, der Platte und der Querschnittsanalyse,
    kommen aus dem Kern (``knickspalten`` in opencivil/projekt/eintraege.py)
    -- bis 2026-12-03 standen sie mit Köpfen und Titeln in
    plattenkapitel.js und querschnittsanalyse.js.
    """

    def spalten(self, klasse):
        gruppe, = katalog()["vorgaben"][klasse]
        return gruppe["felder"][""]

    def test_die_spalten_von_bisher(self):
        """Dieselben Köpfe wie vorher: bei der Platte mit der Richtung x."""
        einheiten = katalog()["felder"]
        for klasse, kraefte in (("knick", ["N_{Ed,x}", "M_{Ed,1,x}"]), ("qaknick", ["N_{Ed}", "M_{Ed,1}"])):
            with self.subTest(klasse=klasse):
                spalten = self.spalten(klasse)
                self.assertEqual([f["feld"] for f in spalten], ["N_Ed", "M_Ed_1", "laenge", "knicklaenge"])
                self.assertEqual([[f["zeichen"], einheiten[klasse][f["feld"]]["einheit"]] for f in spalten],
                                 [[kraefte[0], "kN"], [kraefte[1], "kNm"], ["l", "m"], ["l_{cr}", "m"]])
                self.assertEqual([f["schritt"] for f in spalten], [50, 10, 0.5, 0.5])

    def test_die_titel(self):
        """Wie die Maske sie zusammensetzt (`spaltentitel` in maske.js)."""
        einheiten = katalog()["felder"]
        hoehe = ("Höhe des Druckglieds in m – bei mehreren übereinander die ganze; sie bestimmt "
                 "die Schiefstellung")
        for klasse, erwartet in (
                ("knick", ["Druckkraft in kN – negativ, in x-Richtung",
                           "Moment 1. Ordnung in kNm – um die y-Achse (Tragrichtung x)", hoehe, "Knicklänge in m"]),
                ("qaknick", ["Druckkraft in kN – negativ", "Moment 1. Ordnung in kNm – es zieht die gewählte Seite",
                             hoehe, "Knicklänge in m"])):
            with self.subTest(klasse=klasse):
                titel = [" – ".join(filter(None, [f"{f['beschreibung']} in "
                                                  f"{einheiten[klasse][f['feld']]['einheit']}", f["hinweis"]]))
                         for f in self.spalten(klasse)]
                self.assertEqual(titel, erwartet)

    def test_einheit_des_feldes_und_kein_leer(self):
        """Eine Länge null gibt es nicht: eine geleerte Zahl behält ihren Wert."""
        felder = {f.name: f for f in dataclasses.fields(KnickEintrag)}
        for gruppen in (KnickEintrag.VORGABEN, QAKnickEintrag.VORGABEN):
            for spalte in gruppen[0].felder():
                with self.subTest(feld=spalte.kurz):
                    self.assertEqual(spalte.einheit, felder[spalte.kurz].metadata["bereich"].einheit)
                    self.assertIsNone(spalte.leer)


if __name__ == "__main__":
    unittest.main()
