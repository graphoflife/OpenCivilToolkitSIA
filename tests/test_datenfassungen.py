"""
Datenfassungen: jede gespeicherte Datei geht auf (opencivil/projekt/datenfassung.py).

Die Form einer Datei von heute ist je Datenfassung eingefroren,
``tests/datenfassungen/form/<n>.json`` (:meth:`Mappe.form`). Weicht sie ab,
ist eine neue Datenfassung mit ihrem Uebergang faellig, und der Test sagt,
was sich geaendert hat. Im Archiv, ``tests/datenfassungen/archiv/<n>/``,
liegen Dateien jeder Datenfassung: jede geht auf, baut und behaelt jeden
Wert. Wie eine aus einer aelteren aufgeht, steht unter
``tests/datenfassungen/hochgebracht/<n>/``: was das Oeffnen ihr hinzufuegt
oder an ihr aendert, und eine Pruefsumme des Ganzen (:func:`festgehalten`).
Die Saetze dazu stehen in ``tests/datenfassungen/angepasst.txt``. Eine Datei ohne
Nummer, von vor der ersten, geht seit der Datenfassung 2 nicht mehr auf
(Benutzer, 2026-12-17): bis dahin lag im Archiv auch eine echte.

    python3 -m tests.test_datenfassungen                 # pruefen
    python3 -m tests.test_datenfassungen --uebernehmen   # festhalten

``--uebernehmen`` friert die Form einer neuen Datenfassung ein und legt ihre
Beispiele ins Archiv -- eine schon eingefrorene Form ueberschreibt es nie.
Die hochgebrachten Dateien und ``angepasst.txt`` schreibt es neu: vorher
lesen, was der Test als geaendert meldet (``angepasst.txt.ist``).
"""

import difflib
import hashlib
import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Tuple

from opencivil.projekt import Mappe, Projekt, ProjektFehler
from opencivil.projekt.beispiele_einfach import einfache
from opencivil.projekt.datenfassung import (
    DATENFASSUNG, UEBERGAENGE, datenfassung_von, hochbringen,
)

ORDNER = Path(__file__).parent / "datenfassungen"
FORM = ORDNER / "form"
ARCHIV = ORDNER / "archiv"
HOCHGEBRACHT = ORDNER / "hochgebracht"
ANGEPASST = ORDNER / "angepasst.txt"


def formdatei(fassung: int) -> Path:
    return FORM / f"{fassung}.json"


def form_als_text(form: Dict[str, Any]) -> str:
    """Je Pfad eine Zeile: so zeigt ein Vergleich in Git, was sich an der Form geaendert hat."""
    zeilen = [f"  {json.dumps(pfad)}: {json.dumps(angabe, ensure_ascii=False)}"
              for pfad, angabe in form.items()]
    return "{\n" + ",\n".join(zeilen) + "\n}\n"


def archivdateien() -> List[Tuple[int, Path]]:
    """Jede Datei im Archiv mit ihrer Datenfassung, die aelteste zuerst."""
    ordner = sorted((p for p in ARCHIV.iterdir() if p.is_dir()), key=lambda p: int(p.name))
    return [(int(o.name), datei) for o in ordner for datei in sorted(o.glob("*.json"))]


def alte_archivdateien() -> List[Tuple[int, Path]]:
    """Die Dateien im Archiv aus einer aelteren Datenfassung als der von heute."""
    return [(fassung, datei) for fassung, datei in archivdateien() if fassung < DATENFASSUNG]


def hochgebracht(fassung: int, datei: Path) -> Path:
    """Wo festgehalten ist, wie die Datei ``datei`` der Datenfassung ``fassung`` heute aufgeht."""
    return HOCHGEBRACHT / str(fassung) / f"{datei.stem}.txt"


def roh(datei: Path) -> Any:
    return json.loads(datei.read_text(encoding="utf-8"))


def zaehlung(pfad: str) -> bool:
    """Ob an ``pfad`` eine Zaehlung der Kennungen steht -- sie steigt hoechstens: keine kommt wieder."""
    return ".vergeben." in f".{pfad}"


def als_json(daten: Any) -> Any:
    """Wie es in der Datei stuende: eine Wahl als ihr Text."""
    return json.loads(json.dumps(daten, ensure_ascii=False))


def blaetter(daten: Any, pfad: str = "") -> Iterator[Tuple[str, Any]]:
    """Jeder Wert mit seinem Pfad: ``projekte[0].querschnitte[1].h``."""
    if isinstance(daten, dict):
        for schluessel, wert in daten.items():
            yield from blaetter(wert, f"{pfad}.{schluessel}" if pfad else schluessel)
    elif isinstance(daten, list):
        for i, wert in enumerate(daten):
            yield from blaetter(wert, f"{pfad}[{i}]")
    else:
        yield pfad, daten


def wohin(fassung: int, pfad: str) -> Optional[str]:
    """Wo der Wert an ``pfad`` einer Datei der Datenfassung ``fassung`` heute steht -- ``None``: nirgends mehr."""
    for uebergang in UEBERGAENGE[fassung:]:
        pfad = uebergang.wohin(pfad)
        if pfad is None:
            return None
    return pfad


def festgehalten(fassung: int, alt: Any, neu: Any) -> str:
    """
    Wie ``neu`` aus der Datei ``alt`` der Datenfassung ``fassung`` hervorging.

    Zuerst die Pruefsumme von ``neu``: sie aendert sich mit jedem Wert, jeder
    leeren Liste und jedem Platz. Darunter, woran man es liest: jeder Wert,
    der in ``alt`` nicht oder anders steht, ohne seine Nummern in den Listen
    und darum je einmal, mit seiner Anzahl. Was gleich blieb, steht in ``alt``
    (``test_jeder_wert_bleibt``). Bis 2026-12-30 lag hier je Datei ``neu`` als
    Ganzes: 70 MB, die jede Datenfassung neu schrieb.
    """
    text = json.dumps(neu, ensure_ascii=False, sort_keys=True)
    vorher = {wohin(fassung, pfad): wert for pfad, wert in blaetter(alt)}
    fehlt, nummer = object(), re.compile(r"\[\d+\]")
    anders = Counter(f"{nummer.sub('[]', pfad)} = {json.dumps(wert, ensure_ascii=False)}"
                     for pfad, wert in blaetter(neu) if vorher.get(pfad, fehlt) != wert)
    return "".join([f"sha256 {hashlib.sha256(text.encode('utf-8')).hexdigest()}\n",
                    *(f"{zahl} × {zeile}\n" for zeile, zahl in sorted(anders.items()))])


def beispiele() -> Mappe:
    """
    Was je Datenfassung ins Archiv kommt: das Startbeispiel mit seinen
    Sandboxen, das Pruefprojekt mit jedem Nachweis und die einfachen
    Beispiele -- zusammen alles, woraus die Sandboxen laden.
    """
    start = Projekt.beispiel()
    start.sandboxen_anlegen()
    return Mappe([start, Projekt.jeder_nachweis(), einfache()])


def angepasst_als_text() -> str:
    """Was das Oeffnen an jeder Datei des Archivs anpasst, je Datei ein Abschnitt."""
    teile = []
    for fassung, datei in archivdateien():
        _, saetze = Mappe.oeffnen(roh(datei))
        teile.append(f"== {datei.relative_to(ARCHIV).as_posix()} (Datenfassung {fassung})\n"
                     + "".join(f"- {satz}\n" for satz in saetze or ["(nichts angepasst)"]))
    return "\n".join(teile)


class TestForm(unittest.TestCase):
    """Die Form von heute ist die eingefrorene ihrer Datenfassung."""

    def test_die_form_ist_die_ihrer_datenfassung(self):
        datei = formdatei(DATENFASSUNG)
        self.assertTrue(datei.exists(), f"Die Form der Datenfassung {DATENFASSUNG} ist noch nicht "
                                        f"festgehalten: python3 -m tests.test_datenfassungen "
                                        f"--uebernehmen")
        alt, neu = json.loads(datei.read_text(encoding="utf-8")), als_json(Mappe.form())
        aenderungen = [f"weg:   {p}" for p in alt if p not in neu]
        aenderungen += [f"neu:   {p}" for p in neu if p not in alt]
        aenderungen += [f"anders: {p}: {json.dumps(alt[p], ensure_ascii=False)} → "
                        f"{json.dumps(neu[p], ensure_ascii=False)}"
                        for p in neu if p in alt and alt[p] != neu[p]]
        self.assertFalse(aenderungen, (
            f"\nDie Form der gespeicherten Datei hat sich geändert, die Datenfassung ist noch "
            f"{DATENFASSUNG}:\n  " + "\n  ".join(aenderungen[:40])
            + ("\n  …" if len(aenderungen) > 40 else "")
            + f"\nSo geht es weiter (opencivil/projekt/datenfassung.py): einen Übergang "
              f"{DATENFASSUNG} → {DATENFASSUNG + 1} ans Ende von UEBERGAENGE, dann "
              f"python3 -m tests.test_datenfassungen --uebernehmen."))

    def test_jede_datenfassung_ist_festgehalten(self):
        """Mit Form und Archiv -- ab der ersten: eine Datei ohne Nummer geht nicht mehr auf."""
        for fassung in range(1, DATENFASSUNG + 1):
            self.assertTrue(formdatei(fassung).exists(), fassung)
            self.assertTrue(list((ARCHIV / str(fassung)).glob("*.json")), fassung)

    def test_nur_der_letzte_uebergang_liest_mit_dem_code_von_heute(self):
        """
        Einer, der mit dem Modell von heute liest, schriebe mit einer neueren
        Datenfassung deren Form unter seiner Nummer -- dann den Benutzer
        fragen, ob er eingefroren wird oder Dateien seiner Datenfassung nicht
        mehr aufgehen. So entschied er am 2026-12-17 fuer die ohne Nummer.
        """
        for von, uebergang in enumerate(UEBERGAENGE[:-1]):
            self.assertFalse(uebergang.mit_heutigem_code, (
                f"Der Übergang {von} → {von + 1} liest mit dem Code von heute, ist aber nicht "
                f"mehr der letzte. Den Benutzer fragen: einfrieren oder Dateien der "
                f"Datenfassung {von} nicht mehr öffnen."))


class TestArchiv(unittest.TestCase):
    """Jede Datei im Archiv geht auf, baut und behaelt jeden Wert."""

    @classmethod
    def setUpClass(cls):
        cls.geoeffnet = {datei: Mappe.oeffnen(roh(datei)) for _, datei in archivdateien()}

    def test_jede_datei_geht_auf_und_baut(self):
        for datei, (mappe, _) in self.geoeffnet.items():
            for projekt in mappe.projekte:
                with self.subTest(datei=datei.name, projekt=projekt.name):
                    projekt.aufbauen()

    def test_eine_von_heute_bleibt_wie_sie_ist(self):
        """Lesen und neu Schreiben gibt dieselbe Datei -- und eine hochgebrachte bleibt danach."""
        for fassung, datei in archivdateien():
            with self.subTest(datei=datei.name):
                mappe, _ = self.geoeffnet[datei]
                geschrieben = als_json(mappe.als_dict())
                if fassung == DATENFASSUNG:
                    self.assertEqual(geschrieben, roh(datei))
                self.assertEqual(als_json(Mappe.aus_dict(geschrieben).als_dict()), geschrieben)

    def test_jeder_wert_bleibt(self):
        """
        Jeder Wert der alten Datei steht danach noch da, wo der Uebergang
        sagt -- ausser er sagt, dass er ihn umrechnet oder weglaesst
        (:attr:`Uebergang.verbleib`). Eine Zaehlung der Kennungen darf
        steigen, ein neuer Kern etwa nimmt eine Kennung.
        """
        for fassung, datei in archivdateien():
            neu = dict(blaetter(als_json(self.geoeffnet[datei][0].als_dict())))
            anders = []
            for pfad, wert in blaetter(roh(datei)):
                if pfad == "datenfassung":
                    continue
                pfad = wohin(fassung, pfad)
                if pfad is None:
                    continue
                jetzt = neu.get(pfad, "(fehlt)")
                if not ((isinstance(jetzt, int) and jetzt >= wert) if zaehlung(pfad)
                        else jetzt == wert):
                    anders.append(f"{pfad}: {wert!r} → {jetzt!r}")
            with self.subTest(datei=datei.name):
                self.assertEqual(anders, [])

    def test_eine_alte_geht_auf_wie_festgehalten(self):
        """
        Eine Datei einer aelteren Datenfassung geht auf, wie festgehalten
        (``tests/datenfassungen/hochgebracht/``). Deutet der Code von heute
        sie anders -- eine andere Vorgabe fuer ein Feld, das ihr fehlt, ein
        Uebergang, der anders rechnet --, sagt es dieser Test.
        """
        for fassung, datei in alte_archivdateien():
            with self.subTest(datei=datei.name):
                ziel = hochgebracht(fassung, datei)
                self.assertTrue(ziel.exists(), f"Noch nicht festgehalten: {ziel} – "
                                               f"python3 -m tests.test_datenfassungen --uebernehmen")
                ist = festgehalten(fassung, roh(datei), als_json(self.geoeffnet[datei][0].als_dict()))
                soll = ziel.read_text(encoding="utf-8")
                if ist == soll:
                    continue
                anders = [zeile for zeile in difflib.unified_diff(soll.splitlines()[1:], ist.splitlines()[1:],
                                                                  lineterm="", n=0)
                          if not zeile.startswith(("---", "+++", "@@"))]
                self.fail(
                    f"\n{datei.relative_to(ARCHIV)} geht anders auf als festgehalten:\n  "
                    + ("\n  ".join(anders[:40]) if anders else "(dieselben Werte an anderen Plätzen, oder nur leere "
                                                             "Listen und Felder)")
                    + ("\n  …" if len(anders) > 40 else "")
                    + "\nGewollt – etwa mit einer neuen Datenfassung –, dann python3 -m "
                      "tests.test_datenfassungen --uebernehmen. Sonst deutet der Code von heute "
                      "eine alte Datei um: das gehört in einen Übergang.")

    def test_was_das_oeffnen_sagt(self):
        """Je Datei die Saetze, die der Benutzer beim Oeffnen liest -- wie ein Schnappschuss."""
        ist = angepasst_als_text()
        soll = ANGEPASST.read_text(encoding="utf-8") if ANGEPASST.exists() else ""
        if ist != soll:
            ANGEPASST.with_name(ANGEPASST.name + ".ist").write_text(ist, encoding="utf-8")
        self.assertEqual(ist, soll, "Die Sätze beim Öffnen haben sich geändert: angepasst.txt.ist "
                                    "lesen, dann python3 -m tests.test_datenfassungen --uebernehmen.")


class TestHochbringen(unittest.TestCase):
    def test_ohne_nummer_ist_es_datenfassung_0(self):
        self.assertEqual(datenfassung_von({"projekte": []}), 0)
        self.assertEqual(datenfassung_von(Mappe([Projekt.neu()]).als_dict()), DATENFASSUNG)

    def test_eine_neuere_geht_nicht_auf(self):
        neuer = {**Mappe([Projekt.neu()]).als_dict(), "datenfassung": DATENFASSUNG + 1}
        with self.assertRaisesRegex(ProjektFehler, "neueren Fassung.*Bitte das Werkzeug "
                                                   "aktualisieren"):
            Mappe.oeffnen(neuer)

    def test_die_nummer_ist_eine_ganze_zahl_ab_1(self):
        for falsch in (0, -1, 1.0, "1", True, None):
            with self.subTest(falsch=falsch), self.assertRaisesRegex(ProjektFehler, "ganze Zahl"):
                datenfassung_von({"datenfassung": falsch, "projekte": []})

    def test_eine_von_heute_bleibt_unberuehrt(self):
        heute = Mappe([Projekt.beispiel()]).als_dict()
        self.assertEqual(hochbringen(heute), (heute, []))

    def test_eine_ohne_nummer_geht_nicht_auf(self):
        """
        Gespeichert vor dem 2026-12-04 -- eine Mappe, ein einzelnes Projekt wie
        bis 2026-11-20 --, oder keine Datei des Werkzeugs: die Meldung sagt,
        wie sie doch aufgeht (Benutzer, 2026-12-17).
        """
        projekt = Projekt.beispiel().als_dict()
        for alt in (projekt, {"projekte": [projekt]}, {}, {"einkaufsliste": ["Brot"]}):
            with self.subTest(alt=list(alt)), self.assertRaisesRegex(
                    ProjektFehler, "^Diese Datei trägt keine Datenfassung: sie ist vor dem 4. "
                                   "Dezember 2026 gespeichert.*Fassung 1.2 öffnet sie noch"):
                Mappe.oeffnen(alt)

    def test_was_keine_mappe_ist_meldet_das_lesen(self):
        for fremd in ([1, 2], "text", None):
            with self.subTest(fremd=fremd):
                self.assertEqual(hochbringen(fremd), (fremd, []))
                with self.assertRaisesRegex(ProjektFehler, "JSON-Objekt"):
                    Mappe.oeffnen(fremd)

    def test_aus_dict_liest_nur_die_form_von_heute(self):
        with self.assertRaisesRegex(ProjektFehler, "Mappe.oeffnen"):
            Mappe.aus_dict({"projekte": [Projekt.beispiel().als_dict()]})


def uebernehmen() -> None:
    """Haelt eine neue Datenfassung fest und schreibt die Saetze des Oeffnens neu."""
    datei = formdatei(DATENFASSUNG)
    form = als_json(Mappe.form())
    if datei.exists() and json.loads(datei.read_text(encoding="utf-8")) != form:
        sys.exit(f"Die Form der Datenfassung {DATENFASSUNG} ist schon eingefroren und weicht "
                 f"ab – eine geänderte Form braucht eine neue Datenfassung "
                 f"(opencivil/projekt/datenfassung.py).")
    if not datei.exists():
        FORM.mkdir(parents=True, exist_ok=True)
        datei.write_text(form_als_text(form), encoding="utf-8")
        print(f"festgehalten: {datei}")
    archiv = ARCHIV / str(DATENFASSUNG)
    if not list(archiv.glob("*.json")):
        archiv.mkdir(parents=True, exist_ok=True)
        ziel = archiv / "beispiele.json"
        ziel.write_text(json.dumps(beispiele().als_dict(), indent=2, ensure_ascii=False) + "\n",
                        encoding="utf-8")
        print(f"ins Archiv: {ziel}")
    for fassung, alt in alte_archivdateien():
        ziel = hochgebracht(fassung, alt)
        ziel.parent.mkdir(parents=True, exist_ok=True)
        mappe, _ = Mappe.oeffnen(roh(alt))
        ziel.write_text(festgehalten(fassung, roh(alt), als_json(mappe.als_dict())), encoding="utf-8")
        print(f"festgehalten: {ziel}")
    ANGEPASST.write_text(angepasst_als_text(), encoding="utf-8")
    ANGEPASST.with_name(ANGEPASST.name + ".ist").unlink(missing_ok=True)
    print(f"übernommen: {ANGEPASST}")


if __name__ == "__main__":
    if "--uebernehmen" in sys.argv:
        uebernehmen()
    else:
        unittest.main()
