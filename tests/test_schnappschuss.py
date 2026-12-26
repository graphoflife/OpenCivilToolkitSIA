"""
Der ganze Bericht gegen eine abgelegte Fassung.

Die übrigen Tests prüfen je eine Zusage: dass diese Zahl stimmt, dass jene
Zeile dasteht. Was sie nicht zeigen, ist die *Summe* — ändert ein Umbau
irgendwo eine Zahl, meldet sich nur, was zufällig ein Einzeltest abdeckt. Das
ist in diesem Werkzeug mehrfach passiert: eine Lagenrichtung verschob sich,
und die statische Höhe wanderte von 261 auf 249 mm, ohne dass eine einzige
Prüfung darauf zeigte.

Hier steht darum der vollständige Bericht als Datei daneben -- für das
Beispielprojekt und für ein zweites, das jeden Nachweis einmal laut führt.
Das Beispiel allein zeigte weder Duktilität noch Bügel, Knicken, Fliessen
oder erhöhte Anforderung; ein Umbau dort wäre blind geblieben. Ändert sich
irgendetwas, wird dieser Test rot und legt die Ist-Fassung neben die
Soll-Fassung. War die Änderung gewollt, übernimmt man sie mit einem Befehl und
sieht im git-Diff **genau**, was sich bewegt hat.

    python3 -m tests.test_schnappschuss --uebernehmen

Der Schnappschuss ist kein Ersatz für die Einzeltests: er sagt, *dass* sich
etwas geändert hat, nicht ob es richtig ist. Aber er lässt nichts durch.
"""

import difflib
import functools
import math
import re
import sys
import unittest
from dataclasses import replace
from pathlib import Path

ORDNER = Path(__file__).parent / "schnappschuss"
WURZEL = Path(__file__).resolve().parents[1]

#: Formeln, deren Zahlen aus Konstanten der Rechnung kommen -- sie muss der
#: Test nachrechnen (:meth:`TestSchnappschuss.test_jede_formel_rechnet_was_sie_zeigt`).
AUS_KONSTANTEN = {
    "Beiwert Φ beim Knicken", "Beiwert Φ beim Kippen", "Beiwert ω der Momentenverteilung",
    "Hilfswert beim Knicken von Holz", "Feder am Pfahlfuss", "Tiefenfaktor d_c",
}

#: Die Sprachen, in denen das Startbeispiel zusätzlich festgehalten wird.
SPRACHEN = ("en", "fr", "it")

#: Feste Breite für den Konsolenbericht.
#:
#: `konsole._BREITE` liest beim Import die Terminalbreite -- unter einem
#: schmalen Fenster oder in einer Pipe bricht der Fliesstext anders um, und
#: ein Bytevergleich verglichen dann die Fenstergrösse statt der Rechnung.
BREITE = 100

#: So viele Zeilen Unterschied nennt die Meldung selbst.
ZEILEN = 24


def projekte() -> dict:
    """
    Name auf Projekt -- die Projekte, deren Bericht festgehalten wird. Das
    zweite führt jeden Nachweis laut (:meth:`Projekt.jeder_nachweis`).
    """
    from opencivil.projekt import Projekt

    return {"beispiel": Projekt.beispiel(), "voll": Projekt.jeder_nachweis()}


def _loesung(projekt):
    aufbau = projekt.aufbauen()
    return aufbau, aufbau.werk.loese(*aufbau.berichtsziele())


@functools.lru_cache(maxsize=None)
def _gerechnet() -> dict:
    """Name auf (Aufbau, Lösung) -- einmal je Lauf, die Tests teilen es."""
    return {name: _loesung(projekt) for name, projekt in projekte().items()}


@functools.lru_cache(maxsize=None)
def berichte() -> dict:
    """Name der Datei auf ihren Inhalt -- die eine Stelle, die das erzeugt."""
    from opencivil.bericht import konsole
    from opencivil.bericht.latex_dokument import als_tex
    from opencivil.bericht.markdown import als_markdown

    vorher, konsole._BREITE = konsole._BREITE, BREITE
    try:
        dateien = {}
        for name, (aufbau, loesung) in _gerechnet().items():
            titel = name.capitalize()
            dateien[f"{name}.txt"] = konsole.als_text(loesung, titel=titel,
                                                      aufbau=aufbau)
            dateien[f"{name}.tex"] = als_tex(loesung, titel=titel, aufbau=aufbau)
            dateien[f"{name}.md"] = als_markdown(loesung, titel=titel, aufbau=aufbau)
        # Das Startbeispiel auch in den übrigen Sprachen: jede geänderte
        # Übersetzung zeigt sich im Vergleich, und wer gegenliest, hat je
        # Sprache eine lesbare Datei.
        aufbau, loesung = _gerechnet()["beispiel"]
        for sprache in SPRACHEN:
            dateien[f"beispiel.{sprache}.md"] = als_markdown(
                loesung, titel="Beispiel", aufbau=aufbau, sprache=sprache)
        return dateien
    finally:
        konsole._BREITE = vorher


def uebernehmen() -> None:
    """Die Ist-Fassung zur neuen Soll-Fassung machen."""
    ORDNER.mkdir(exist_ok=True)
    for name, inhalt in berichte().items():
        (ORDNER / name).write_text(inhalt, encoding="utf-8")
        print(f"geschrieben: {ORDNER / name}")
    # Die Ist-Fassungen sind damit Soll geworden; liegen blieben sie nur als
    # veralteter Vergleich.
    for ist in ORDNER.glob("*.ist"):
        ist.unlink()


def nur_katex_in(inhalt: str) -> set:
    """
    Die Makros in ``inhalt``, die nur KaTeX auf der Oberflaeche kennt. Welche
    das sind, sagt die Einstellung von KaTeX selbst -- dazu die, die erst
    ``trust`` freischaltet. Auch das Notizbuch prueft damit: Obsidian setzt
    mit MathJax.
    """
    einstellung = (WURZEL / "web" / "js" / "mathe.js").read_text(encoding="utf-8")
    nur_katex = re.findall(r"'\\\\([a-zA-Z]+)':", einstellung)
    if "diameter" not in nur_katex:
        raise AssertionError("die Einstellung von KaTeX liess sich nicht lesen")
    nur_katex += ["htmlClass", "htmlId", "htmlStyle", "htmlData", "href", "url",
                  "includegraphics"]
    return set(re.findall(r"\\([a-zA-Z]+)", inhalt)) & set(nur_katex)


class TestSchnappschuss(unittest.TestCase):
    def test_die_projekte_zeigen_jeden_nachweis(self):
        """
        Der Schnappschuss prüft nur, was in seinen Projekten vorkommt. Zusammen
        müssen sie darum jeden Nachweis einmal **laut** führen -- kommt ein
        neuer dazu, schlägt dieser Test an, bis ein Projekt ihn zeigt.
        """
        from opencivil.projekt.aufbau import BAUTEILE

        gezeigt = set()
        for aufbau, loesung in _gerechnet().values():
            laut = {u.raum for u in loesung.urteile if not u.still}
            gezeigt |= {feld for teil in aufbau.bauteile() for feld, _, n in teil.nachweise
                        if n.id in laut}
        self.assertEqual({feld for art in BAUTEILE for feld in art.felder} - gezeigt, set())

    def test_die_bauteile_stehen_wie_im_baum(self):
        """
        Die Herleitung geht die Bauteile durch wie Baum und Seite: Art fuer
        Art in der Folge von BAUTEILE, darin wie im Projekt. Bis 2026-12-10
        ging sie Feld fuer Feld durch die Nachweise -- das Mauerwerk stand
        nach dem Erdbeben, jedes Balkensystem am Ende, und eine Platte ohne
        Biegenachweis nach den Platten mit. Ein Bauteil, das nichts herleitet
        (ohne Kombination), hat keinen Abschnitt.
        """
        from opencivil.core.protokoll import TitelBlock

        for name, (aufbau, loesung) in _gerechnet().items():
            raeume = [t.raum for t in aufbau.bauteile()]
            folge = []
            for block in loesung.protokoll.nach_abschnitten():
                if isinstance(block, TitelBlock) and block.raum in raeume \
                        and block.raum not in folge:
                    folge.append(block.raum)
            with self.subTest(projekt=name):
                self.assertGreater(len(folge), len(raeume) * 0.9)
                self.assertEqual(folge, [r for r in raeume if r in folge])

    def test_nur_gewoehnliches_latex(self):
        """
        Markdown und LaTeX-Dokument gehen an Leser, die nicht KaTeX sind:
        GitHub, Pandoc, pdflatex. Ein Makro, das nur die Oberflaeche kennt,
        stuende dort als Fehler.
        """
        for name, inhalt in berichte().items():
            if name.endswith(".txt"):
                continue
            with self.subTest(datei=name):
                self.assertEqual(nur_katex_in(inhalt), set())

    def test_jede_formel_rechnet_was_sie_zeigt(self):
        """
        Jede Formel der beiden Berichte gibt mit ihren Zahlen ihr Ergebnis,
        nachgerechnet mit dem Formelbaum wie jede Umformung der Kurzform. So
        fällt auf, wenn eine Vorlage eine andere Zahl zeigt, als die Rechnung
        nimmt -- 0.2 neben einer geänderten Konstanten --, oder die Rechnung
        anders rechnet, als ihre Formel sagt: bis 2026-12-10 kam R_mat,d des
        Pfahls aus den Fasern statt aus A_s·σ_s, und am Wandende war der
        Schnitt 0.6 mm länger als seine Formel.

        Was der Baum nicht liest -- Summen, Einheiten in der Vorlage,
        Tabellenwerte --, bleibt aussen vor; die Formeln aus
        :data:`AUS_KONSTANTEN` müssen darunter sein. Ein unbeschränkter Grad
        rechnet sich nicht nach: dort wirkt die Einwirkung dem Widerstand
        entgegen (``Vergleich.grad``). Eine empirische Formel gibt ihr
        Ergebnis in SI oder in der Einheit, in der es dasteht -- je nachdem,
        was ihre blanken Zahlen ergeben.
        """
        from opencivil.core import formelbaum as fb

        nachgerechnet = set()
        for name, (_, loesung) in _gerechnet().items():
            for block in loesung.protokoll.gleichungen():
                zeile = block.formelzeile
                if zeile is None or zeile.vorlage is None \
                        or not math.isfinite(zeile.resultat.groesse.si):
                    continue
                try:
                    ist = fb.rechnen(fb.lesen(zeile))
                except fb.Unlesbar:
                    continue
                soll = zeile.resultat.groesse
                moeglich = [soll.si, soll.zahl] if zeile.empirisch else [soll.si]
                with self.subTest(projekt=name, formel=block.titel, vorlage=zeile.vorlage):
                    self.assertTrue(
                        any(math.isclose(ist, s, rel_tol=1e-9, abs_tol=1e-12) for s in moeglich),
                        f"Die Formel gibt {ist!r}, die Zeile zeigt {soll.si!r}.")
                nachgerechnet.add(block.name)
        self.assertEqual(AUS_KONSTANTEN - nachgerechnet, set())

    def test_verbindungen_gehen_mit_den_gezeigten_zahlen_auf(self):
        """
        Wer die Formel einer Verbindung mit den Zahlen nachrechnet, wie sie
        dastehen, trifft ihr Ergebnis auf 2 %: am 2026-12-24 stand dort
        2 N/mm² · 140 mm · 140 mm = 49 kN, gerechnet mit 2.5.
        """
        from opencivil.core import formelbaum as fb
        from opencivil.core.einheiten import Groesse

        def gezeigt(wert):
            zahl = round(wert.groesse.in_einheit(wert.einheit), wert.stellen)
            return replace(wert, groesse=Groesse(zahl, wert.einheit))

        nachgerechnet = 0
        for name, (_, loesung) in _gerechnet().items():
            for block in loesung.protokoll.gleichungen():
                zeile = block.formelzeile
                if zeile is None or zeile.vorlage is None or zeile.empirisch \
                        or not zeile.resultat.id.startswith("verbindung.") \
                        or not 1e-6 < abs(zeile.resultat.groesse.zahl) < math.inf:
                    continue
                gerundet = {n: gezeigt(w) for n, w in dict(zeile.eingaben).items()}
                try:
                    ist = fb.rechnen(fb.lesen(replace(zeile, eingaben=gerundet)))
                except fb.Unlesbar:
                    continue
                soll = zeile.resultat.groesse.si
                with self.subTest(projekt=name, formel=block.titel, vorlage=zeile.vorlage):
                    self.assertLess(abs(ist / soll - 1.0), 0.02)
                nachgerechnet += 1
        self.assertGreater(nachgerechnet, 100)

    def test_der_bericht_ist_unveraendert(self):
        for name, ist in berichte().items():
            soll_datei = ORDNER / name
            with self.subTest(datei=name):
                self.assertTrue(
                    soll_datei.exists(),
                    f"{soll_datei} fehlt. Einmalig anlegen mit "
                    f"`python3 -m tests.test_schnappschuss --uebernehmen`.")
                soll = soll_datei.read_text(encoding="utf-8")
                if ist == soll:
                    continue
                # Die Ist-Fassung danebenlegen, damit man sie ansehen kann --
                # eine Meldung mit 2000 Zeilen Unterschied hilft niemandem.
                ist_datei = soll_datei.with_suffix(soll_datei.suffix + ".ist")
                ist_datei.write_text(ist, encoding="utf-8")
                # Die ersten Zeilen hier: auf einem Rechner von GitHub kommt
                # niemand an die Datei daneben.
                zeilen = [z[:200] for z in difflib.unified_diff(
                    soll.split("\n"), ist.split("\n"), "Soll", "Ist", lineterm="", n=0)]
                self.fail(
                    f"Der Bericht hat sich geändert.\n"
                    f"  Soll: {soll_datei}\n"
                    f"  Ist:  {ist_datei}\n"
                    f"Ansehen mit `diff {soll_datei} {ist_datei}`.\n"
                    f"War die Änderung gewollt: "
                    f"`python3 -m tests.test_schnappschuss --uebernehmen`, "
                    f"dann im git-Diff prüfen, was sich bewegt hat.\n"
                    + "\n".join(zeilen[:ZEILEN]))


if __name__ == "__main__":
    if "--uebernehmen" in sys.argv:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        uebernehmen()
    else:
        unittest.main()
