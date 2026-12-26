"""Tests fuer die Berichtsausgabe (Konsole und LaTeX)."""

import re
import tempfile
import unittest
from pathlib import Path

from opencivil.bericht.konsole import als_text, protokoll_zeilen
from opencivil.bericht.latex_dokument import als_tex, finde_tex_maschine, schreibe
from opencivil.core.einheiten import EINHEITSLOS, N_PRO_MM2, Groesse
from opencivil.core.latex import Mathe
from opencivil.core.protokoll import (
    Block, Protokoll, TextBlock, TitelBlock, darstellen,
)
from opencivil.core.rechenwerk import Rechenwerk
from opencivil.core.wert import WertDef
from opencivil.material.beton import beton
from tests.karten import arten, saetze


def beispiel_loesung(vollstaendig: bool = True):
    werk = Rechenwerk()
    c30 = beton("C30/37").ins_rechenwerk(werk)
    if not vollstaendig:
        werk._nach_ausgabe.pop(c30.id_von("f_ck"))
    return werk.loese(c30.id_von("f_cd")), c30


class TestKonsole(unittest.TestCase):
    def test_bericht_enthaelt_die_abschnitte(self):
        loesung, c30 = beispiel_loesung()
        text = als_text(loesung, titel="Prüfbericht")
        self.assertIn("Prüfbericht", text)
        self.assertIn("Herleitung", text)
        self.assertIn("Werte", text)
        # Die Werteuebersicht nennt jeden Wert mit Bezeichnung und Symbol.
        self.assertIn("Bemessungswert der Betondruckfestigkeit", text)
        self.assertIn(c30.definition("f_cd").symbol, text)

    def test_latex_wird_roh_ausgegeben(self):
        """Auf der Konsole soll der LaTeX-Quelltext lesbar dastehen."""
        loesung, _ = beispiel_loesung()
        text = als_text(loesung)
        self.assertIn(r"\frac", text)
        self.assertIn(r"\mathrm{N}/\mathrm{mm}^{2}", text)

    def test_fehlende_eingaben_werden_aufgefuehrt(self):
        loesung, c30 = beispiel_loesung(vollstaendig=False)
        text = als_text(loesung)
        self.assertIn("Fehlende Eingaben", text)
        self.assertIn(c30.id_von("f_ck"), text)

    def test_ueberschriebene_werte_sind_gekennzeichnet(self):
        werk = Rechenwerk()
        c30 = beton("C30/37").ins_rechenwerk(werk)
        werk.setze(c30.id_von("f_cd"), Groesse(15, N_PRO_MM2))
        text = als_text(werk.loese(c30.id_von("f_cd")))
        self.assertIn("vom Benutzer überschrieben", text)

    def test_tabelle_wird_ausgerichtet(self):
        p = Protokoll()
        p.tabelle(["i", "x"], [["1", "150.00"], ["2", "75.0"]], titel="Verlauf")
        zeilen = protokoll_zeilen(p)
        self.assertTrue(any("Verlauf" in z for z in zeilen))
        self.assertTrue(any("150.00" in z for z in zeilen))

    def test_leere_loesung_stuerzt_nicht_ab(self):
        als_text(Rechenwerk().loese())


class TestLatexDokument(unittest.TestCase):
    def test_dokument_ist_vollstaendig(self):
        loesung, _ = beispiel_loesung()
        tex = als_tex(loesung, titel="Prüfbericht")
        self.assertIn(r"\documentclass", tex)
        self.assertIn(r"\begin{document}", tex)
        self.assertIn(r"\end{document}", tex)
        # Die Praeambel muss vor jedem eigenen Befehl stehen.
        self.assertLess(tex.index(r"\documentclass"), tex.index(r"\newcommand"))

    def test_umlaute_bleiben_erhalten(self):
        loesung, _ = beispiel_loesung()
        tex = als_tex(loesung, titel="Decke über EG")
        self.assertIn("über", tex)
        self.assertIn(r"\usepackage[utf8]{inputenc}", tex)

    def test_sonderzeichen_im_text_werden_maskiert(self):
        d = WertDef("x.a", "a", EINHEITSLOS, "Anteil in % & mehr")
        werk = Rechenwerk()
        werk.definiere(d)
        werk.setze(d.id, Groesse(1, EINHEITSLOS))
        tex = als_tex(werk.loese(d.id))
        self.assertIn(r"\%", tex)
        self.assertIn(r"\&", tex)

    def test_werteuebersicht(self):
        loesung, c30 = beispiel_loesung()
        tex = als_tex(loesung)
        self.assertIn(r"\section{Werte}", tex)
        # Lang genug fuer mehrere Seiten: der Kopf wiederholt sich dort.
        werte = tex[tex.index(r"\section{Werte}"):]
        self.assertIn(r"\begin{xltabular}", werte)
        self.assertIn(r"\endhead", werte)

    def test_fehlende_eingaben_im_dokument(self):
        loesung, c30 = beispiel_loesung(vollstaendig=False)
        tex = als_tex(loesung)
        self.assertIn("Fehlende Eingaben", tex)

    def test_schreiben_erzeugt_datei(self):
        loesung, _ = beispiel_loesung()
        with tempfile.TemporaryDirectory() as ordner:
            ziel = Path(ordner) / "unterordner" / "bericht"
            ergebnis = schreibe(loesung, ziel, titel="Test", pdf=False)
            self.assertTrue(ergebnis.tex_pfad.exists())
            self.assertIn(r"\documentclass", ergebnis.tex_pfad.read_text(encoding="utf-8"))

    def test_ohne_tex_maschine_kein_fehler(self):
        """Fehlt eine TeX-Maschine, bleibt es beim .tex -- ohne Absturz."""
        loesung, _ = beispiel_loesung()
        with tempfile.TemporaryDirectory() as ordner:
            ergebnis = schreibe(loesung, Path(ordner) / "b", titel="Test", pdf=True)
            self.assertTrue(ergebnis.tex_pfad.exists())
            if finde_tex_maschine() is None:
                self.assertFalse(ergebnis.hat_pdf)
                self.assertIn("keine TeX-Maschine", ergebnis.meldung)


class TestNullOhneMinus(unittest.TestCase):
    """
    Was auf null rundet, steht in der Zusammenfassung ohne Minus -- in der
    Tabelle der Nachweise wie bei einer Kennzahl mit festen Stellen. Bis
    2026-12-10 stand dort «-0.0».
    """

    def setUp(self):
        from opencivil.core.einheiten import KNM
        from opencivil.core.wert import Wert, WertDef

        self.wert = Wert(WertDef(id="probe.M_Ed", symbol="M_{Ed}", einheit=KNM, stellen=1),
                         Groesse(-0.04, KNM))

    def test_in_der_tabelle_der_nachweise(self):
        from opencivil.bericht.zusammenfassung import _groesse

        self.assertEqual(_groesse(self.wert).latex, r"M_{Ed} = 0.0\,\mathrm{kNm}")

    def test_als_kennzahl(self):
        from opencivil.core.wert import Kennzahl

        kennzahl = Kennzahl(self.wert.definition, "Moment", feste_stellen=True)
        self.assertEqual(kennzahl.text(self.wert), "0.0")


class TestTextMaskierung(unittest.TestCase):
    r"""
    Nichts Unmaskiertes in ``\text{...}``.

    Namen kommen aus dem Projekt oder aus einer Berechnung: ``C12/15_1``,
    ``M_Rd(N=0) +``. Der Unterstrich ist auch im Textmodus ein
    Tiefstellungsbefehl -- KaTeX bricht ab, und die Oberfläche zeigt dann den
    rohen Quelltext statt der Beschriftung. Genau das ist zweimal passiert,
    darum dieser Wächter über der ganzen Mitschrift.
    """

    #: Zeichen, die in \text{...} maskiert sein müssen.
    HEIKEL = "_^&%$#"

    def unmaskierte_stellen(self, latex: str):
        """Alle \\text{...}-Inhalte mit unmaskierten Sonderzeichen."""
        treffer = []
        for inhalt in re.findall(r"\\text\{([^{}]*)\}", latex):
            # Ein Zeichen gilt als maskiert, wenn unmittelbar davor ein
            # Rückwärtsstrich steht.
            for i, zeichen in enumerate(inhalt):
                if zeichen in self.HEIKEL and (i == 0 or inhalt[i - 1] != "\\"):
                    treffer.append(inhalt)
                    break
        return treffer

    def test_erkennt_den_fehler_ueberhaupt(self):
        """Der Wächter muss anschlagen, sonst prüft er nichts."""
        self.assertTrue(self.unmaskierte_stellen(r"\text{M_Rd(N=0)}"))
        self.assertFalse(self.unmaskierte_stellen(r"\text{M\_Rd(N=0)}"))
        self.assertFalse(self.unmaskierte_stellen(r"\text{grösste Zugkraft}"))

    def test_die_ganze_mitschrift_ist_sauber(self):
        from opencivil.core.latex import Mathe
        from opencivil.core.protokoll import GleichungBlock, TabellenBlock
        from opencivil.projekt import Projekt

        aufbau = Projekt.beispiel().aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())

        for block in loesung.protokoll.alle_bloecke():
            if isinstance(block, GleichungBlock):
                stuecke = [block.latex]
            elif isinstance(block, TabellenBlock):
                # Nur die Mathe-Zellen sind LaTeX; Text wird beim Setzen
                # maskiert und steht hier roh.
                zellen = list(block.kopf) + [z for zeile in block.zeilen for z in zeile]
                stuecke = [z.latex for z in zellen if isinstance(z, Mathe)]
            else:
                continue
            for stueck in stuecke:
                schlecht = self.unmaskierte_stellen(stueck)
                self.assertEqual(
                    [], schlecht,
                    f"unmaskiert in \\text{{...}}: {schlecht} – bitte als_text() "
                    f"verwenden statt \\text{{}} von Hand")

    def test_als_text_maskiert(self):
        from opencivil.core.latex import als_text

        self.assertEqual(als_text("M_Rd(N=0) +"), r"\text{M\_Rd(N=0) +}")
        self.assertEqual(als_text("C12/15_1"), r"\text{C12/15\_1}")
        # Umlaute bleiben stehen -- der Bericht ist UTF-8.
        self.assertEqual(als_text("grösste Zugkraft"), r"\text{grösste Zugkraft}")


class TestAbschnittsordnung(unittest.TestCase):
    """
    Gerechnet wird in Abhängigkeitsreihenfolge, gelesen wird nach Bauteilen.

    Der Querkraftnachweis einer Platte braucht ihren Momentenwiderstand und
    kommt darum erst, wenn alle M-N-Nachweise durch sind. Im Protokoll stand
    die Überschrift einer Platte deshalb zweimal, mit der anderen Platte
    dazwischen.
    """

    def protokoll(self) -> Protokoll:
        p = Protokoll()
        p.titel("Beton: C30/37", raum="beton.b1")
        p.text("f_cd")
        p.titel("Platte A", raum="querschnitt.q1")
        p.text("A: Biegung")
        p.titel("Platte B", raum="querschnitt.q2")
        p.text("B: Biegung")
        p.titel("Platte A", raum="querschnitt.q1")
        p.titel("Querkraft", ebene=3)          # ohne Raum: eröffnet nichts
        p.text("A: Querkraft")
        p.titel("Platte B", raum="querschnitt.q2")
        p.text("B: Querkraft")
        return p

    def test_jede_ueberschrift_steht_genau_einmal(self):
        titel = [b.text for b in self.protokoll().nach_abschnitten()
                 if isinstance(b, TitelBlock) and b.raum]
        self.assertEqual(titel, ["Beton: C30/37", "Platte A", "Platte B"])

    def test_der_inhalt_folgt_seinem_abschnitt(self):
        texte = [b.text for b in self.protokoll().nach_abschnitten()
                 if isinstance(b, TextBlock)]
        self.assertEqual(texte, ["f_cd", "A: Biegung", "A: Querkraft",
                                 "B: Biegung", "B: Querkraft"])

    def test_untertitel_ohne_raum_bleiben_bei_ihrem_abschnitt(self):
        bloecke = self.protokoll().nach_abschnitten()
        namen = [getattr(b, "text", "") for b in bloecke]
        self.assertEqual(namen.index("Querkraft"), namen.index("A: Querkraft") - 1)

    def test_kein_block_geht_verloren(self):
        p = self.protokoll()
        self.assertEqual(len(p.nach_abschnitten()), len(p.bloecke) - 2)  # 2 Dubletten

    def test_ohne_abschnitte_bleibt_alles_wie_es_ist(self):
        p = Protokoll()
        p.text("eins")
        p.titel("Zwischentitel", ebene=3)
        p.text("zwei")
        self.assertEqual(p.nach_abschnitten(), p.bloecke)

    def test_was_vorn_steht_kommt_zuerst(self):
        p = self.protokoll()
        p.titel("Betonstahl: B500B", raum="betonstahl.s1")
        p.text("f_sd")
        # Was das Protokoll nicht kennt («holz.h1»), überspringt es.
        bloecke = p.nach_abschnitten(vorn=["betonstahl.s1", "beton.b1", "holz.h1"])
        titel = [b.text for b in bloecke if isinstance(b, TitelBlock) and b.raum]
        texte = [b.text for b in bloecke if isinstance(b, TextBlock)]
        self.assertEqual(titel, ["Betonstahl: B500B", "Beton: C30/37", "Platte A", "Platte B"])
        self.assertEqual(texte[:3], ["f_sd", "f_cd", "A: Biegung"])


class TestBaustoffeVorn(unittest.TestCase):
    """
    Im Bericht stehen die Baustoffe vor dem ersten Bauteil, wie in einer
    Berechnung von Hand (Benutzer, 2026-12-03). Vorher stand jeder dort, wo
    eine Rechnung ihn zum ersten Mal brauchte: im Beispiel der Beton nach
    der ersten Platte, das Wasser erst nach dem Grundbruch.
    """

    def test_die_herleitung_beginnt_mit_den_baustoffen(self):
        from opencivil.bericht.gliederung import bericht
        from opencivil.projekt import Projekt

        aufbau = Projekt.beispiel().aufbauen()
        loesung = aufbau.werk.loese(*aufbau.berichtsziele())
        titel = [b.text for b in bericht(loesung, aufbau=aufbau).nach_abschnitten()
                 if isinstance(b, TitelBlock) and b.raum]
        # Die Böden, die Grundbruch, Setzung und Pfahl wählen; das Lockergestein
        # wählt keiner, es steht nicht im Bericht.
        self.assertEqual(titel[:11], ["Herleitung", "Beton: C30/37", "Betonstahl: B500B",
                                      "Baustahl: S355", "Holz: GL24h", "Flüssigkeit: Wasser",
                                      "Boden: Auffüllung", "Boden: Kies, sandig",
                                      "Boden: Silt, tonig", "Boden: Moräne",
                                      "Plattenanalyse: Decke über EG"])


class TestStilleNachweiseImBericht(unittest.TestCase):
    """
    Ein ausgeschalteter Nachweis darf nicht als geführter dastehen.

    Beide Berichte zählten früher jedes Urteil auf, der Schlusssatz darunter
    aber nur die geführten -- das Dokument widersprach sich selbst: vier
    Zeilen «nicht erfüllt» und darunter «Sämtliche Nachweise sind erfüllt».
    """

    def aufbau_und_loesung(self):
        """Eine Platte, an der nur *stille* Nachweise durchfallen."""
        from opencivil.projekt import Projekt

        projekt = Projekt.beispiel()
        q = projekt.querschnitt("q1")
        q.h = 600.0
        for k in q.kombinationen:
            k.M_Ed, k.N_Ed, k.V_Ed = 10.0, 0.0, 0.0
        # Auch die Durchbiegung klein: bei 600 mm gälte die des Beispiels
        # nicht mehr, und die Verformung fiele laut durch.
        for f in q.verformung.faelle:
            f.w = 1.0
        lage = q.lagen[0]
        lage.grund.durchmesser, lage.grund.abstand = 6.0, 300.0
        lage.zulage.durchmesser = 0.0
        aufbau = projekt.aufbauen()
        return aufbau, aufbau.werk.loese(*aufbau.alle_nachweisziele())

    def text(self) -> str:
        aufbau, loesung = self.aufbau_und_loesung()
        return als_text(loesung, aufbau=aufbau)

    def tex(self) -> str:
        aufbau, loesung = self.aufbau_und_loesung()
        return als_tex(loesung, aufbau=aufbau)

    def test_die_probe_faellt_wirklich_nur_still_durch(self):
        """Sonst prüfte der Rest nichts."""
        _, loesung = self.aufbau_und_loesung()
        self.assertTrue(loesung.stille_maengel)
        self.assertTrue(loesung.alle_nachweise_erfuellt)
        self.assertTrue(any(u.name.startswith("Risse: Zwängung Normalkraft")
                            for u in loesung.stille_maengel))

    def test_die_konsole_zaehlt_nur_gefuehrte_auf(self):
        text = self.text()
        abschnitt = text[text.index("\nNachweise\n"):]
        tabelle = abschnitt[:abschnitt.index("[i] Hinweis")]
        self.assertNotIn("Risse: Zwängung Normalkraft", tabelle)
        self.assertIn("Biegung und Normalkraft", tabelle)
        self.assertIn("Alle geführten Nachweise sind erfüllt.", abschnitt)

    def test_die_konsole_verschweigt_sie_aber_nicht(self):
        text = self.text()
        self.assertRegex(text, r"\[i\] Hinweis: Risse: Zwängung Normalkraft – \d\. Lage: "
                               r"nicht erfüllt")
        # Die Konsole bricht den Satz um; verglichen wird der Wortlaut.
        self.assertRegex(" ".join(text.split()),
                         r"nicht erfüllt \(α_eff = [\d.]+\), ausgeschaltet\.")

    def test_das_latex_dokument_widerspricht_sich_nicht(self):
        tex = self.tex()
        abschnitt = tex[tex.index(r"\section{Nachweise}"):]
        tabelle = abschnitt[abschnitt.index("Nachweis & Bezeichnung"):]
        tabelle = tabelle[:tabelle.index(r"\end{xltabular}")]
        self.assertNotIn("Risse: Zwängung Normalkraft", tabelle)
        self.assertNotIn("nicht erfüllt", tabelle)
        self.assertIn("Alle geführten Nachweise sind erfüllt.", abschnitt)

    def test_das_latex_dokument_meldet_sie_darunter(self):
        tex = self.tex()
        abschnitt = tex[tex.index(r"\section{Nachweise}"):]
        hinweis = abschnitt[abschnitt.index(r"\end{xltabular}"):]
        self.assertRegex(hinweis, r"\\hinweis\{Hinweis\}\{Risse: Zwängung Normalkraft – "
                                  r"\d\. Lage: nicht erfüllt")


class TestKnappVerfehlterGrad(unittest.TestCase):
    """
    0.9966 ist nicht erfüllt, und so darf es auch nicht aussehen.

    Das Beispielprojekt trägt genau einen solchen Fall: die Rissnormalkraft
    der 3. Lage, still, mit α = 0.9966. Auf zwei Stellen gerundet stand in
    beiden Berichten «1» -- neben der Überschrift «geht aber nicht auf».
    Wie Konsole und LaTeX-Dokument ihn schreiben, hält der Schnappschuss fest.
    """

    @classmethod
    def setUpClass(cls):
        from opencivil.projekt import Projekt

        cls.aufbau = Projekt.beispiel().aufbauen()
        cls.loesung = cls.aufbau.werk.loese(*cls.aufbau.alle_nachweisziele())
        cls.urteil = next(u for u in cls.loesung.stille_maengel
                          if u.name == "Risse: Zwängung Normalkraft x – 3. Lage")

    def test_die_probe_ist_knapp_verfehlt(self):
        """Sonst prüfte der Rest nichts."""
        self.assertFalse(self.urteil.erfuellt)
        self.assertEqual(f"{self.urteil.erfuellungsgrad.si:.2f}", "1.00")

    def test_die_herleitung_auch(self):
        """
        Eingeschaltet steht der Nachweis in der Herleitung. Dort rundete jeder
        Nachweis seinen Grad selbst -- «= 1.00» neben «nicht erfüllt».
        """
        from opencivil.core.protokoll import GleichungBlock
        from opencivil.projekt import Projekt

        projekt = Projekt.beispiel()
        projekt.querschnitt("q1").zwaengung = True
        aufbau = projekt.aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        urteil = next(u for u in loesung.gefuehrte_urteile
                      if u.name == "Risse: Zwängung Normalkraft x – 3. Lage")
        self.assertFalse(urteil.erfuellt)
        grade = [b.latex for b in loesung.protokoll.alle_bloecke()
                 if isinstance(b, GleichungBlock) and b.titel == "Erfüllungsgrad"
                 and r"\alpha_{eff,NR,3" in b.latex]
        self.assertEqual(len(grade), 1)
        self.assertIn("0.996", grade[0])
        self.assertNotIn("1.00", grade[0])

    def test_die_diagrammpunkte_bringen_den_grad_fertig_mit(self):
        """
        Die Tooltips rundeten in JavaScript selbst -- ``toFixed(2)`` neben
        «NICHT erfüllt». Jetzt kommt der Text aus derselben Regel.
        """
        from opencivil.projekt import KnickEintrag, Projekt
        from opencivil.web import loesungsdaten

        projekt = Projekt.beispiel()
        projekt.querschnitte[0].knickfaelle = [KnickEintrag(
            "überlastet", N_Ed=-8000.0, M_Ed_1=30.0, laenge=3.0, knicklaenge=3.0)]
        aufbau = projekt.aufbauen()
        loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
        linie = loesungsdaten.loesung_dict(loesung, aufbau=aufbau)["linien"]["q1.x"]
        self.assertEqual([k["grad_text"] for k in linie["kombinationen"]],
                         ["2.31", "2.48", "1.57"])
        knick = linie["knickfaelle"][0]
        self.assertEqual(knick["stand"], "verfehlt")
        from opencivil.core.wert import grad_als_text

        self.assertEqual(knick["grad_text"],
                         grad_als_text(knick["erfuellungsgrad"], False))


class TestMarkdown(unittest.TestCase):
    """Der Bericht als Markdown: Text ist Markdown, Formeln sind LaTeX-Mathe."""

    def test_text_wird_maskiert(self):
        from opencivil.bericht.markdown import absatz_markdown, text_markdown

        self.assertEqual(text_markdown("N_Ed = 5 * 3 $ | ü"),
                         r"N\_Ed = 5 \* 3 \$ \| ü")
        # Was Obsidian doppelt liest -- Kommentar, Markierung, Verweis --,
        # bleibt auch im Bericht Text, wie im Notizbuch.
        self.assertEqual(text_markdown("50%% Last, a==b, [[EG]]"),
                         r"50\%\% Last, a\=\=b, \[\[EG]]")
        # Nur am Anfang eines Absatzes wird aus «2.» eine Liste.
        self.assertEqual(text_markdown("2. Lage"), "2. Lage")
        self.assertEqual(absatz_markdown("2. Lage"), r"2\. Lage")
        self.assertEqual(absatz_markdown("- minus"), r"\- minus")

    def test_ein_betrag_in_der_tabelle_teilt_die_zelle_nicht(self):
        from opencivil.bericht.markdown import protokoll_zeilen

        p = Protokoll()
        p.tabelle([Mathe("N"), "Art"], [[Mathe(r"\left|N_{Ed}\right|"), "Druck"]],
                  ausrichtung="rl")
        kopf, trenner, zeile = [z for z in protokoll_zeilen(p) if z]
        self.assertEqual(trenner, "| ---: | :--- |")
        self.assertEqual(zeile, r"| $\left\vert N_{Ed}\right\vert $ | Druck |")

    def test_jede_formel_steht_als_formelblock_da(self):
        from opencivil.bericht.markdown import als_markdown

        loesung, _ = beispiel_loesung()
        text = als_markdown(loesung, titel="Probe")
        self.assertTrue(text.startswith("# Probe\n"))
        for gleichung in loesung.protokoll.gleichungen():
            self.assertIn(f"$$\n{gleichung.latex}\n$$", text)


class TestKopierknoepfe(unittest.TestCase):
    """
    Der MD-Knopf an einem Block liefert, was im Markdown-Bericht steht --
    aus derselben Tafel, nicht aus einer zweiten Regel in der Oberfläche.
    """

    @classmethod
    def setUpClass(cls):
        from opencivil.bericht.markdown import als_markdown
        from opencivil.projekt import Projekt
        from opencivil.web import loesungsdaten

        cls.aufbau = Projekt.beispiel().aufbauen()
        cls.loesung = cls.aufbau.werk.loese(*cls.aufbau.alle_nachweisziele())
        cls.bloecke = loesungsdaten.protokoll_liste(cls.loesung.protokoll)
        cls.zusammenfassung = loesungsdaten.zusammenfassungen(cls.loesung, cls.aufbau)["q1"]
        cls.dokument = als_markdown(cls.loesung, aufbau=cls.aufbau)

    def test_jede_formel_und_tabelle_der_herleitung(self):
        mit = [b for b in self.bloecke if b["art"] in ("gleichung", "tabelle")]
        self.assertTrue(any(b["art"] == "tabelle" for b in mit))
        for block in mit:
            self.assertIn(block["markdown"], self.dokument)

    def test_die_zusammenfassung_auch(self):
        bloecke = [b for karte in self.zusammenfassung for b in karte["bloecke"]]
        self.assertEqual(len(bloecke), 4)   # Angaben, Bewehrung, Nachweise, Kennzahlen
        for block in bloecke:
            self.assertIn(block["markdown"], self.dokument)


class TestBerichtWieBildschirm(unittest.TestCase):
    """
    Der Bericht zeigt je Platte, was der Bildschirm zeigt -- aus denselben
    Stücken. Vorher fasste er die Nachweise flach zusammen, ohne Platten, und
    zwei Kombinationen «Feld» zweier Platten sahen gleich aus.
    """

    @classmethod
    def setUpClass(cls):
        from opencivil.projekt import Projekt
        from opencivil.web import loesungsdaten

        projekt = Projekt.beispiel()
        dach = projekt.platte("Dach", h=200, x=[10, 10])
        dach.einwirkung("Feld", M_Ed=300)
        ohne = projekt.platte("Ohne x", h=250, x=[0, 0], y=[12, 12])
        ohne.einwirkung("Feld", M_Ed=30, V_Ed=20)
        cls.neu = {dach.kennung, ohne.kennung}
        cls.aufbau = projekt.aufbauen()
        cls.loesung = cls.aufbau.werk.loese(*cls.aufbau.alle_nachweisziele())
        cls.web = loesungsdaten.zusammenfassungen(cls.loesung, cls.aufbau)
        # Die Konsole bricht lange Saetze um; verglichen wird der Wortlaut.
        cls.text = " ".join(als_text(cls.loesung, aufbau=cls.aufbau).split())

    def test_jedes_bauteil_hat_seinen_abschnitt(self):
        # Einen Abschnitt hat jedes Bauteil, das Nachweise fuehren kann, auch
        # die zwei Platten dieses Tests. Fuehrt es keinen, etwa eine Wand
        # ohne Lastfall, sagt sein Abschnitt das, wie die Seite; ein Bauteil,
        # das keine fuehren kann, etwa ein Rahmen, hat keinen -- ausser es
        # hat Kennzahlen, wie die Waende im Erddruck mit ihren Bemessungswerten.
        self.assertEqual(sorted(self.web),
                         sorted(b.kennung for b in self.aufbau.bauteile()
                                if b.art.felder or b.kennzahlen))
        self.assertIn("k1", self.web)
        self.assertLessEqual(self.neu, set(self.web))
        titel = {"platte": "Angaben zur Platte", "querschnittsanalyse": "Angaben zum Querschnitt",
                 "grundbruch": "Angaben zum Fundament", "setzung": "Angaben zum Fundament",
                 "pfahl": "Angaben zum Pfahl", "erdbeben": "Angaben zum Gebäude",
                 "stuetzmauer": "Angaben zur Stützmauer",
                 "verbindung": "Angaben zur Verbindung"}
        for bauteil in self.aufbau.bauteile():
            name = bauteil.name
            karten = self.web.get(bauteil.kennung)
            if karten and arten(karten)[0] == "angaben":
                self.assertIn(f"{name} {'-' * len(name)} {titel[bauteil.art.name]}", self.text)
            elif karten and arten(karten)[0] == "uebersicht":
                # Ein Knoten ohne Angaben beginnt mit seinen Kräften.
                self.assertIn(f"{name} {'-' * len(name)} {karten[0]['titel']}", self.text)
            elif karten:
                (satz,) = saetze(karten, "nachweise", "leer")
                self.assertIn(f"{name} {'-' * len(name)} {satz}", self.text)

    def test_jede_karte_steht_im_bericht(self):
        """Ihre Gleichungen und Tabellen Zelle fuer Zelle, ihre Saetze wortgleich."""
        def wie_im_text(text: str) -> str:
            return " ".join(text.split())

        for kennung, karten in self.web.items():
            for karte in karten:
                with self.subTest(bauteil=kennung, karte=karte["art"]):
                    for block in karte["bloecke"]:
                        if block["art"] == "gleichung":
                            self.assertIn(wie_im_text(block["latex"]), self.text)
                            continue
                        for zeile in [block["kopf"], *block["zeilen"]]:
                            for zelle in zeile:
                                self.assertIn(wie_im_text(zelle.get("mathe", zelle.get("text"))),
                                              self.text)
                    for satz in karte["saetze"]:
                        self.assertIn(wie_im_text(satz["text"]), self.text)
        alle = {s["art"] for karten in self.web.values() for k in karten for s in k["saetze"]}
        self.assertLessEqual({"hinweis", "still", "verfehlt"}, alle,
                             "die Probe braucht einen Hinweis, einen stillen und einen verfehlten")

    def test_was_nicht_aufgeht_steht_mit_begruendung_darunter(self):
        """Auf Papier gibt es weder rote Zeilen noch Tooltips."""
        self.assertIn("[!] Warnung: Biegung und Normalkraft – Feld: nicht erfüllt. "
                      "M_Rd = ", self.text)
        # Die Platte ohne Bewehrung erklaert schon der gebuendelte Hinweis.
        self.assertNotIn("Querkraft – Feld: nicht erfüllt.", self.text)


class TestTafeln(unittest.TestCase):
    """
    Jede Darstellung setzt die Blöcke über eine Tafel {Blockart: Funktion}.

    Vorher unterschied jede die Blockarten mit einer eigenen if/elif-Kette,
    und die der Oberfläche liess eine unbekannte Art still weg.
    """

    def tafeln(self):
        from opencivil.bericht import konsole, latex_dokument, markdown
        from opencivil.web import loesungsdaten

        return {"Konsole": konsole.TAFEL, "LaTeX": latex_dokument.TAFEL,
                "Markdown": markdown.TAFEL, "Oberfläche": loesungsdaten.TAFEL}

    def test_jede_tafel_kennt_jede_blockart(self):
        def unterklassen(art):
            for unter in art.__subclasses__():
                yield unter
                yield from unterklassen(unter)

        arten = set(unterklassen(Block))
        for name, tafel in self.tafeln().items():
            with self.subTest(darstellung=name):
                self.assertEqual(set(tafel), arten)

    def test_eine_unbekannte_blockart_wirft(self):
        p = Protokoll()
        p.titel("Titel")
        p.text("Text")
        with self.assertRaisesRegex(TypeError, "TextBlock"):
            darstellen(p, {TitelBlock: lambda block: block.text})


class TestJedesUrteilHatEinenLangnamen(unittest.TestCase):
    """
    Die Zusammenfassung nennt ein Urteil nur beim Langnamen -- ohne Rückfall
    auf Kürzel oder Namen. ``Nachweis.rechne`` stempelt ihn auf, aus
    ``LANGNAME`` oder dem Thema. Ein neuer Nachweis ohne beides stünde mit
    leerer Zeile da; das meldet dieser Test.
    """

    def test_beispiel_und_jeder_nachweis(self):
        from opencivil.projekt import Projekt

        for name, projekt in (("beispiel", Projekt.beispiel()),
                              ("jeder_nachweis", Projekt.jeder_nachweis())):
            with self.subTest(projekt=name):
                aufbau = projekt.aufbauen()
                loesung = aufbau.werk.loese(*aufbau.alle_nachweisziele())
                self.assertTrue(loesung.urteile)
                self.assertEqual([u.name for u in loesung.urteile if not u.langname], [])


if __name__ == "__main__":
    unittest.main()
