"""
Das Zeichen des Programms als Bild (werkzeug/zeichen.py): wo das SVG keinen
Zweifel lässt, hat jeder Bildpunkt seine Farbe -- auch auf der richtigen
Seite des Bogens, der das C ist; die Dateien für Windows und den Mac haben
ihr Format; was es nicht zeichnen kann, sagt es, statt anders zu zeichnen.
"""

import contextlib
import io
import struct
import tempfile
import unittest
import zlib
from pathlib import Path
from typing import Tuple

from tests.skripte import skript

zeichen = skript("zeichen")

#: Die Farben des Zeichens der Seite (web/favicon.svg), mit voller Deckung.
GRUND = (0x0C, 0x22, 0x44, 255)
WEISS = (255, 255, 255, 255)
BLAU = (0x6E, 0xA8, 0xFE, 255)
LEER = (0, 0, 0, 0)


def svg(innen: str, feld: str = "0 0 4 4") -> str:
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{feld}">{innen}</svg>'


def punkt(rgba: bytes, groesse: int, x: int, y: int) -> Tuple[int, ...]:
    stelle = (y * groesse + x) * 4
    return tuple(rgba[stelle:stelle + 4])


def png_lesen(daten: bytes) -> Tuple[int, int, bytes]:
    """Breite, Höhe und RGBA eines PNG, wie :func:`zeichen.png` es schreibt -- jedes Stück mit seiner Prüfsumme."""
    if not daten.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("kein PNG")
    stelle, idat, kopf = 8, b"", None
    while stelle < len(daten):
        laenge, = struct.unpack(">I", daten[stelle:stelle + 4])
        art, inhalt = daten[stelle + 4:stelle + 8], daten[stelle + 8:stelle + 8 + laenge]
        if struct.unpack(">I", daten[stelle + 8 + laenge:stelle + 12 + laenge])[0] != \
                zlib.crc32(art + inhalt) & 0xFFFFFFFF:
            raise ValueError(f"Prüfsumme von {art!r} falsch")
        if art == b"IHDR":
            kopf = struct.unpack(">IIBBBBB", inhalt)
        elif art == b"IDAT":
            idat += inhalt
        stelle += 12 + laenge
    breite, hoehe, tiefe, farbart, *_ = kopf
    if (tiefe, farbart) != (8, 6):
        raise ValueError("nicht RGBA mit 8 Bit")
    roh = zlib.decompress(idat)
    zeile = breite * 4 + 1
    if any(roh[y * zeile] != 0 for y in range(hoehe)):
        raise ValueError("eine Zeile mit Filter")
    return breite, hoehe, b"".join(roh[y * zeile + 1:(y + 1) * zeile] for y in range(hoehe))


class TestZeichnen(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.zeichen = zeichen.aus_quelle()
        cls.bild = zeichen.zeichnen(cls.zeichen, 64)     # ein Bildpunkt je Einheit des SVG

    def test_das_zeichen_der_seite(self):
        """Grund, O, C und T: fünf Formen auf 64 mal 64."""
        self.assertEqual((self.zeichen.breite, self.zeichen.hoehe), (64.0, 64.0))
        self.assertEqual(len(self.zeichen.formen), 5)

    def test_die_farben_wo_es_keinen_zweifel_gibt(self):
        for (x, y), farbe, was in (
                ((32, 5), GRUND, "der Grund"),
                ((0, 0), LEER, "die gerundete Ecke"),
                ((12, 26), WEISS, "der Ring des O"),
                ((12, 31), GRUND, "die Mitte des O"),
                ((51, 32), BLAU, "der Stamm des T"),
                ((50, 25), BLAU, "der Balken des T"),
                ((26, 31), BLAU, "das C links, wo der Bogen ist"),
                ((37, 31), GRUND, "das C rechts, wo es offen ist"),
                ((35, 27), BLAU, "das runde Ende des C oben")):
            with self.subTest(was=was):
                self.assertEqual(punkt(self.bild, 64, x, y), farbe)

    def test_eine_kante_durch_die_mitte_deckt_halb(self):
        bild = zeichen.zeichnen(zeichen.lesen(svg('<rect width="2.5" height="4" fill="#ff0000"/>')), 4)
        self.assertEqual(punkt(bild, 4, 1, 1), (255, 0, 0, 255))
        self.assertEqual(punkt(bild, 4, 2, 1), (255, 0, 0, 128))
        self.assertEqual(punkt(bild, 4, 3, 1), LEER)

    def test_was_oben_liegt_deckt(self):
        bild = zeichen.zeichnen(zeichen.lesen(svg('<rect width="4" height="4" fill="#ff0000"/>'
                                                  '<g fill="#0000ff"><circle cx="2" cy="2" r="1.5"/></g>')), 4)
        self.assertEqual(punkt(bild, 4, 0, 0), (255, 0, 0, 255))
        self.assertEqual(punkt(bild, 4, 1, 1), (0, 0, 255, 255))


class TestDateien(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.zeichen = zeichen.aus_quelle()

    def test_ein_png_ist_was_gezeichnet_ist(self):
        bild = zeichen.zeichnen(self.zeichen, 16)
        self.assertEqual(png_lesen(zeichen.png(bild, 16)), (16, 16, bild))

    def test_ico_fuer_windows(self):
        """Ein Verzeichnis mit einem PNG je Grösse; 256 steht als 0."""
        daten = zeichen.ico(self.zeichen)
        self.assertEqual(struct.unpack("<HHH", daten[:6]), (0, 1, len(zeichen.ICO_GROESSEN)))
        for nummer, groesse in enumerate(zeichen.ICO_GROESSEN):
            with self.subTest(groesse=groesse):
                breite, hoehe, _, _, ebenen, bits, laenge, stelle = struct.unpack(
                    "<BBBBHHII", daten[6 + 16 * nummer:22 + 16 * nummer])
                self.assertEqual((breite, hoehe, ebenen, bits), (groesse % 256, groesse % 256, 1, 32))
                self.assertEqual(png_lesen(daten[stelle:stelle + laenge])[:2], (groesse, groesse))
        self.assertEqual(stelle + laenge, len(daten))

    def test_icns_fuer_den_mac(self):
        daten = zeichen.icns(self.zeichen)
        self.assertEqual(daten[:4], b"icns")
        self.assertEqual(struct.unpack(">I", daten[4:8])[0], len(daten))
        stelle = 8
        for art, groesse in zeichen.ICNS_TYPEN:
            with self.subTest(art=art):
                self.assertEqual(daten[stelle:stelle + 4], art.encode("ascii"))
                laenge, = struct.unpack(">I", daten[stelle + 4:stelle + 8])
                self.assertEqual(png_lesen(daten[stelle + 8:stelle + laenge])[:2], (groesse, groesse))
                stelle += laenge
        self.assertEqual(stelle, len(daten))

    def test_die_befehlszeile_schreibt_die_drei_dateien(self):
        with tempfile.TemporaryDirectory() as ordner, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(zeichen.main([ordner]), 0)
            self.assertEqual(sorted(p.name for p in Path(ordner).iterdir()),
                             ["OpenCivil-256.png", "OpenCivil.icns", "OpenCivil.ico"])


class TestWasNichtGeht(unittest.TestCase):
    """Ein Bild, das still anders aussähe als die Seite, gibt es nicht: es bricht ab und nennt den Grund."""

    def test_jeder_grund_steht_im_satz(self):
        for text, grund in (
                (svg('<text>O</text>'), "«text»"),
                (svg('<rect width="1" height="1" transform="scale(2)"/>'), "«rect» mit transform"),
                (svg('<rect width="1" height="1" fill="red"/>'), "«red» an «rect» ist nicht #rrggbb"),
                (svg('<rect width="1" height="1" stroke="#000000"/>'), "rect mit Strich"),
                (svg('<path d="M 0 0 A 1 1 0 0 1 1 1" stroke="#000000" stroke-linecap="round"/>'),
                 "path mit Fläche"),
                (svg('<path d="M 0 0 A 1 1 0 0 1 1 1" fill="none" stroke="#000000"/>'), "runde Enden"),
                (svg('<path d="M 0 0 L 1 1" fill="none" stroke="#000000" stroke-linecap="round"/>'),
                 "ist nicht «M x y A"),
                (svg('<path d="M 0 0 A 1 2 0 0 1 1 1" fill="none" stroke="#000000" '
                     'stroke-linecap="round"/>'), "kein Kreisbogen"),
                (svg('', feld="1 1 4 4"), "viewBox «0 0 Breite Höhe»"),
                ('<svg xmlns="http://www.w3.org/2000/svg"', "lässt sich nicht lesen")):
            with self.subTest(grund=grund), self.assertRaisesRegex(zeichen.ZeichenFehler, grund):
                zeichen.lesen(text)


if __name__ == "__main__":
    unittest.main()
