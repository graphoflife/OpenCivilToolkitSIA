"""
werkzeug/zeichen.py -- das Zeichen des Programms als Bild für Windows und den Mac.

    python3 werkzeug/zeichen.py ziel/            # OpenCivil.ico, OpenCivil.icns und eine Probe als PNG

EINE STELLE:
Das Zeichen steht einmal, als ``web/favicon.svg`` (:func:`quelle`): im Tab
der Seite, im Menü unter Linux. Das Startmenü von Windows will eine Datei
``.ico``, der Mac eine ``.icns`` -- beide entstehen beim Packen aus dem
SVG (:func:`ico`, :func:`icns`), nicht von Hand: ändert sich das Zeichen,
folgen sie.

NUR, WAS DAS ZEICHEN BRAUCHT:
Gezeichnet wird ein Teil von SVG (:func:`lesen`): ``rect`` mit Rundung,
``circle``, ein ``path`` aus ``M`` und einem Kreisbogen ``A``, Flächen und
Striche mit runden Enden, Farben als ``#rrggbb``, Gruppen, die sie
weitergeben. Was darüber hinausgeht, bricht mit :class:`ZeichenFehler` ab
und nennt das Element -- ein Bild, das still anders aussähe als die Seite,
gibt es nicht.

WIE GEZEICHNET WIRD:
Je Form der Abstand zu ihrem Rand, je Bildpunkt in seiner Mitte gemessen:
ein Punkt, durch dessen Mitte der Rand geht, ist halb bedeckt. So sind die
Kanten geglättet wie im Browser, ohne Abtasten in Teilpunkten. Gerechnet
wird nur im Rechteck um jede Form; der Hintergrund ist innen ganz bedeckt.

Kein fremdes Paket: ``xml.etree``, ``zlib`` und ``struct`` aus der
Standardbibliothek.
"""

from __future__ import annotations

import argparse
import math
import re
import struct
import sys
import xml.etree.ElementTree as ET
import zlib
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence, Tuple

WURZEL = Path(__file__).resolve().parents[1]

#: Die Grössen in der Datei für Windows: das Startmenü, die Taskleiste, der Explorer.
ICO_GROESSEN = (16, 24, 32, 48, 64, 128, 256)

#: Die Einträge der Datei für den Mac, je mit ihrer Grösse in Bildpunkten --
#: die mit «@2x» für Bildschirme mit doppelter Dichte.
ICNS_TYPEN = (("icp4", 16), ("icp5", 32), ("icp6", 64), ("ic07", 128), ("ic08", 256),
              ("ic09", 512), ("ic11", 32), ("ic12", 64), ("ic13", 256), ("ic14", 512))

_SVG = "{http://www.w3.org/2000/svg}"

#: Eine Farbe mit Deckung, je 0 bis 1.
Farbe = Tuple[float, float, float]

#: Der Abstand eines Punktes zum Rand einer Form, innen negativ, in Einheiten des SVG.
Abstand = Callable[[float, float], float]


class ZeichenFehler(ValueError):
    """Das SVG verlangt, was hier nicht gezeichnet wird -- mit dem Element, das es verlangt."""


@dataclass(frozen=True)
class Form:
    """Eine Form des Zeichens: ihr Abstand, ihre Farbe und das Rechteck, ausserhalb dessen sie nichts deckt."""

    abstand: Abstand
    farbe: Farbe
    rahmen: Tuple[float, float, float, float]


@dataclass(frozen=True)
class Zeichen:
    """Was das SVG zeichnet: seine Fläche (``viewBox``) und die Formen, von unten nach oben."""

    breite: float
    hoehe: float
    formen: Tuple[Form, ...]


# ===========================================================================
# Das SVG lesen
# ===========================================================================

def lesen(text: str) -> Zeichen:
    """Liest das SVG in ``text``; was hier nicht gezeichnet wird, bricht ab (:class:`ZeichenFehler`)."""
    try:
        wurzel = ET.fromstring(text)
    except ET.ParseError as fehler:
        raise ZeichenFehler(f"Das SVG lässt sich nicht lesen: {fehler}.") from None
    if wurzel.tag != f"{_SVG}svg":
        raise ZeichenFehler(f"Das SVG beginnt mit «{wurzel.tag}», nicht mit «svg».")
    feld = [_zahl(z, "viewBox") for z in wurzel.get("viewBox", "").split()]
    if len(feld) != 4 or feld[:2] != [0.0, 0.0]:
        raise ZeichenFehler("Das SVG braucht eine viewBox «0 0 Breite Höhe».")
    formen: List[Form] = []
    _gruppe(wurzel, {}, formen)
    return Zeichen(feld[2], feld[3], tuple(formen))


#: Was eine Gruppe an ihre Formen weitergibt, und was eine Form selbst sagen darf.
_GEERBT = ("fill", "stroke", "stroke-width", "stroke-linecap")


def _gruppe(element: ET.Element, geerbt: Dict[str, str], formen: List[Form]) -> None:
    for kind in element:
        name = kind.tag.removeprefix(_SVG)
        if name in ("title", "desc"):
            continue
        fremd = set(kind.attrib) - set(_GEERBT) - _ERLAUBT.get(name, set())
        if name not in _ERLAUBT or fremd:
            was = f"«{name}»" + (f" mit {', '.join(sorted(fremd))}" if fremd and name in _ERLAUBT else "")
            raise ZeichenFehler(f"Das SVG verlangt {was}; gezeichnet werden nur rect, circle, "
                                f"path aus M und A und Gruppen davon.")
        stil = {**geerbt, **{k: v for k, v in kind.attrib.items() if k in _GEERBT}}
        if name == "g":
            _gruppe(kind, stil, formen)
        else:
            formen.extend(_form(name, kind, stil))


_ERLAUBT = {
    "g": set(),
    "rect": {"x", "y", "width", "height", "rx"},
    "circle": {"cx", "cy", "r"},
    "path": {"d"},
}


def _form(name: str, element: ET.Element, stil: Dict[str, str]) -> List[Form]:
    """Fläche und Strich des Elements, als je eine Form -- was keine Farbe hat, fehlt."""
    flaeche = _farbe(stil.get("fill", "#000000"), name)
    strich = _farbe(stil.get("stroke", "none"), name)
    breite = _zahl(stil.get("stroke-width", "1"), "stroke-width")
    if strich is not None and stil.get("stroke-linecap") != "round" and name == "path":
        raise ZeichenFehler("Ein Strich als path braucht runde Enden (stroke-linecap=\"round\").")
    formen = []
    if name == "rect":
        x, y, b, h = (_zahl(element.get(k, "0"), k) for k in ("x", "y", "width", "height"))
        r = _zahl(element.get("rx", "0"), "rx")
        if strich is not None:
            raise ZeichenFehler("Ein rect mit Strich wird hier nicht gezeichnet.")
        if flaeche is not None:
            formen.append(Form(_rechteck(x, y, b, h, r), flaeche, (x, y, x + b, y + h)))
    elif name == "circle":
        cx, cy, r = (_zahl(element.get(k, "0"), k) for k in ("cx", "cy", "r"))
        if flaeche is not None:
            formen.append(Form(lambda px, py: math.hypot(px - cx, py - cy) - r, flaeche,
                               (cx - r, cy - r, cx + r, cy + r)))
        if strich is not None:
            aussen = r + breite / 2
            formen.append(Form(lambda px, py: abs(math.hypot(px - cx, py - cy) - r) - breite / 2,
                               strich, (cx - aussen, cy - aussen, cx + aussen, cy + aussen)))
    else:
        if flaeche is not None:
            raise ZeichenFehler("Ein path mit Fläche wird hier nicht gezeichnet – nur sein Strich "
                                "(fill=\"none\").")
        if strich is not None:
            formen.append(_bogen(element.get("d", ""), strich, breite))
    return formen


def _farbe(text: str, element: str) -> Optional[Farbe]:
    if text == "none":
        return None
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", text):
        raise ZeichenFehler(f"Die Farbe «{text}» an «{element}» ist nicht #rrggbb.")
    return tuple(int(text[i:i + 2], 16) / 255 for i in (1, 3, 5))


def _zahl(text: str, was: str) -> float:
    try:
        return float(text)
    except ValueError:
        raise ZeichenFehler(f"«{text}» ist für {was} keine Zahl.") from None


# ===========================================================================
# Die Formen: je der Abstand zu ihrem Rand
# ===========================================================================

def _rechteck(x: float, y: float, b: float, h: float, r: float) -> Abstand:
    """Ein Rechteck mit Ecken vom Radius ``r``."""
    mx, my = x + b / 2, y + h / 2
    hx, hy = b / 2 - r, h / 2 - r

    def abstand(px: float, py: float) -> float:
        qx, qy = abs(px - mx) - hx, abs(py - my) - hy
        return math.hypot(max(qx, 0.0), max(qy, 0.0)) + min(max(qx, qy), 0.0) - r
    return abstand


def _bogen(d: str, farbe: Farbe, breite: float) -> Form:
    """
    Der Strich eines Kreisbogens ``M x1 y1 A r r 0 gross richtung x2 y2``,
    mit runden Enden: Mittelpunkt und Winkel nach SVG 1.1, Anhang F.6.5.
    """
    teile = re.findall(r"[MA]|-?[\d.]+(?:e-?\d+)?", d)
    if len(teile) != 11 or teile[0] != "M" or teile[3] != "A":
        raise ZeichenFehler(f"Der path «{d}» ist nicht «M x y A r r 0 groß richtung x y».")
    x1, y1 = float(teile[1]), float(teile[2])
    rx, ry, drehung, gross, richtung, x2, y2 = (float(t) for t in teile[4:])
    if rx != ry or drehung != 0:
        raise ZeichenFehler(f"Der Bogen in «{d}» ist kein Kreisbogen.")
    r = rx
    hx, hy = (x1 - x2) / 2, (y1 - y2) / 2
    sehne = math.hypot(hx, hy)
    if sehne == 0 or sehne > r:
        raise ZeichenFehler(f"Der Bogen in «{d}» hat keinen Kreis vom Radius {r}.")
    hoehe = math.sqrt(r * r - sehne * sehne) / sehne
    vorzeichen = -1.0 if gross == richtung else 1.0
    cx = (x1 + x2) / 2 + vorzeichen * hoehe * hy
    cy = (y1 + y2) / 2 - vorzeichen * hoehe * hx
    anfang = math.atan2(y1 - cy, x1 - cx)
    spanne = (math.atan2(y2 - cy, x2 - cx) - anfang) % (2 * math.pi)
    if not richtung:
        spanne -= 2 * math.pi        # gegen den Uhrzeigersinn: der Winkel nimmt ab

    def auf_dem_bogen(px: float, py: float) -> bool:
        winkel = (math.atan2(py - cy, px - cx) - anfang) % (2 * math.pi)
        return winkel <= spanne if spanne >= 0 else winkel >= 2 * math.pi + spanne

    def abstand(px: float, py: float) -> float:
        if auf_dem_bogen(px, py):
            zum_bogen = abs(math.hypot(px - cx, py - cy) - r)
        else:
            zum_bogen = min(math.hypot(px - x1, py - y1), math.hypot(px - x2, py - y2))
        return zum_bogen - breite / 2

    aussen = r + breite / 2
    return Form(abstand, farbe, (cx - aussen, cy - aussen, cx + aussen, cy + aussen))


# ===========================================================================
# Zeichnen und als Datei schreiben
# ===========================================================================

def zeichnen(zeichen: Zeichen, groesse: int) -> bytes:
    """
    Das Zeichen in ``groesse`` mal ``groesse`` Bildpunkten, als RGBA Zeile
    für Zeile, 8 Bit je Kanal, Deckung nicht vormultipliziert.
    """
    mass = groesse / max(zeichen.breite, zeichen.hoehe)
    farben = [[0.0, 0.0, 0.0, 0.0] for _ in range(groesse * groesse)]
    for form in zeichen.formen:
        x0, y0, x1, y1 = (int(math.floor(w * mass)) for w in form.rahmen)
        r, g, b = form.farbe
        for py in range(max(0, y0 - 1), min(groesse, y1 + 2)):
            sy = (py + 0.5) / mass
            for px in range(max(0, x0 - 1), min(groesse, x1 + 2)):
                deckung = min(1.0, max(0.0, 0.5 - form.abstand((px + 0.5) / mass, sy) * mass))
                if deckung <= 0.0:
                    continue
                punkt = farben[py * groesse + px]
                alt = punkt[3] * (1.0 - deckung)
                neu = deckung + alt
                punkt[0] = (r * deckung + punkt[0] * alt) / neu
                punkt[1] = (g * deckung + punkt[1] * alt) / neu
                punkt[2] = (b * deckung + punkt[2] * alt) / neu
                punkt[3] = neu
    return bytes(round(k * 255) for punkt in farben for k in punkt)


def png(rgba: bytes, groesse: int) -> bytes:
    """Ein PNG aus RGBA-Punkten, ohne Filter -- zlib packt das einfarbige Zeichen auch so klein."""
    zeile = groesse * 4
    roh = b"".join(b"\0" + rgba[y * zeile:(y + 1) * zeile] for y in range(groesse))

    def stueck(art: bytes, daten: bytes) -> bytes:
        return (struct.pack(">I", len(daten)) + art + daten
                + struct.pack(">I", zlib.crc32(art + daten) & 0xFFFFFFFF))
    return (b"\x89PNG\r\n\x1a\n"
            + stueck(b"IHDR", struct.pack(">IIBBBBB", groesse, groesse, 8, 6, 0, 0, 0))
            + stueck(b"IDAT", zlib.compress(roh, 9)) + stueck(b"IEND", b""))


def bilder(zeichen: Zeichen, groessen: Sequence[int]) -> Dict[int, bytes]:
    """Je Grösse das Zeichen als PNG, jede Grösse einmal gezeichnet."""
    return {g: png(zeichnen(zeichen, g), g) for g in sorted(set(groessen))}


def ico(zeichen: Zeichen) -> bytes:
    """
    Die Datei für Windows: je Grösse aus :data:`ICO_GROESSEN` ein PNG, wie
    Windows es seit Vista liest. 256 steht im Verzeichnis als 0.
    """
    png_je = bilder(zeichen, ICO_GROESSEN)
    kopf = struct.pack("<HHH", 0, 1, len(ICO_GROESSEN))
    stelle = len(kopf) + 16 * len(ICO_GROESSEN)
    verzeichnis, daten = b"", b""
    for g in ICO_GROESSEN:
        bild = png_je[g]
        verzeichnis += struct.pack("<BBBBHHII", g % 256, g % 256, 0, 0, 1, 32, len(bild),
                                   stelle + len(daten))
        daten += bild
    return kopf + verzeichnis + daten


def icns(zeichen: Zeichen) -> bytes:
    """Die Datei für den Mac: je Eintrag aus :data:`ICNS_TYPEN` ein PNG."""
    png_je = bilder(zeichen, [g for _, g in ICNS_TYPEN])
    inhalt = b"".join(art.encode("ascii") + struct.pack(">I", 8 + len(png_je[g])) + png_je[g]
                      for art, g in ICNS_TYPEN)
    return b"icns" + struct.pack(">I", 8 + len(inhalt)) + inhalt


def quelle(wurzel: Path = WURZEL) -> Path:
    """Das Zeichen, wie die Seite es zeigt, im Repo unter ``wurzel``."""
    return wurzel / "web" / "favicon.svg"


def aus_quelle(wurzel: Path = WURZEL) -> Zeichen:
    """Das Zeichen der Seite, aus ``web/favicon.svg`` unter ``wurzel``."""
    return lesen(quelle(wurzel).read_text(encoding="utf-8"))


def main(argumente: Optional[List[str]] = None) -> int:
    leser = argparse.ArgumentParser(description="Das Zeichen als .ico und .icns, dazu eine Probe als PNG.")
    leser.add_argument("ziel", type=Path)
    gelesen = leser.parse_args(argumente)
    try:
        zeichen = aus_quelle()
    except ZeichenFehler as fehler:
        print(f"Zeichen: {fehler}", file=sys.stderr)
        return 1
    gelesen.ziel.mkdir(parents=True, exist_ok=True)
    for name, daten in (("OpenCivil.ico", ico(zeichen)), ("OpenCivil.icns", icns(zeichen)),
                        ("OpenCivil-256.png", bilder(zeichen, [256])[256])):
        (gelesen.ziel / name).write_bytes(daten)
        print(f"{gelesen.ziel / name}: {len(daten)} Bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
