"""
opencivil/web/systemkatalog.py -- was die Oberflaeche an einem Balkensystem waehlen laesst.

VERANTWORTUNG:
Der Katalog eines Balkensystems, eben und im Raum aus derselben Funktion
(:func:`katalog`): Querschnitte -- Vorlagen, Stahlprofile, Arten --,
Materialien, Lasten und ihre Richtungen, Lager und Linienlager, die
Diagramme und wie die Ergebnisse heissen. Beide haben dieselben Schluessel;
was eine Art anders hat, sagen ihre Beschreibung -- Achsen, Lagerfelder,
Linienlager, die Wahl jedes Feldes, die Einheiten der Federn --, ihre
Rechnung -- die Kennwerte von Querschnitt und Material -- und die
Darstellung ihrer Ergebnisse (:mod:`opencivil.web.balkendaten`). Bis
2026-11-15 stand der Katalog des 2D-Balkensystems in ``web/api.py``.
"""

from __future__ import annotations

import dataclasses
from typing import Any, Callable, Dict, Optional

from opencivil.core.sprache import T
from opencivil.core.wahl import stellungen
from opencivil.projekt.aufbau import BAUTEILE
from opencivil.projekt.balkensystem import EINHEIT_DER_LAST, Lagerhalt
from opencivil.projekt.felder import wahl_von
from opencivil.projekt.feldkatalog import katalogname
from opencivil.projekt.staebe import MATERIAL_DES_QUERSCHNITTS, Querschnittsart
from opencivil.stabwerk.modell import Lastart
from opencivil.stabwerk import querschnitte as stabquerschnitte
from opencivil.stabwerk.rechnung import stoffkennwerte
from opencivil.web.balkendaten import Darstellung

#: Wie ein Diagramm heisst -- kurz im Schalter, lang ueber dem Diagramm --,
#: welches Feld der Proben es zeigt und zu welcher Achse des Stabs ein
#: positiver Wert aufgetragen wird: zur Faser, an der ein positives Moment
#: zieht, die Querkraft wie ihr Moment. Ohne Achse die, die im Bild laenger
#: ist -- bei N und T gibt es keine Seite.
_DIAGRAMME = {
    "M": ("M", T("Moment M"), "M", "z"),
    "V": ("V", T("Querkraft V"), "V", "z"),
    "N": ("N", T("Normalkraft N"), "N", None),
    "verdrehung": (T("Verdrehung"), T("Verdrehung φ"), "phi", "z"),
    "M_y": ("M_y", T("Moment M_y"), "M_y", "z"),
    "M_z": ("M_z", T("Moment M_z"), "M_z", "y"),
    "V_y": ("V_y", T("Querkraft V_y"), "V_y", "y"),
    "V_z": ("V_z", T("Querkraft V_z"), "V_z", "z"),
    "T": ("T", T("Torsionsmoment T"), "T", None),
    "verschiebung": (T("Verschiebung"), T("Verschiebung"), None, None),
    "lagerkraefte": (T("Lager"), T("Lagerkräfte"), None, None),
}

#: Wie ein Linienlager heisst -- im Fenster, kurz in der Liste, als Zeichen
#: seiner Bettung --, was sein Schalter erklaert und in welcher Achse des
#: Stabs es haelt: quer in der Ebene zur gestrichelten Faser, in z.
_LINIENLAGER = {
    "quer": (T("Lager quer"), T("quer"), "⊥",
             T("Quer zur Linie, auf der Seite der gestrichelten Faser: fest – der Stab biegt sich"
               " nicht –, oder gebettet"), "z"),
    "quer_y": (T("Lager quer y"), T("quer y"), "⊥y",
               T("Quer zur Linie, in y des Stabs: fest oder gebettet"), "y"),
    "quer_z": (T("Lager quer z"), T("quer z"), "⊥z",
               T("Quer zur Linie, in z des Stabs – zur gestrichelten Faser: fest oder gebettet"),
               "z"),
    "laengs": (T("Lager längs"), T("längs"), "∥", T("Längs der Linie: fest oder gebettet"), "x"),
}


def _zeichen(feld: str) -> str:
    """Wie eine Richtung eines Lagers heisst: ``x``, ``φ``, ``φ_y``."""
    return feld.replace("phi", "φ")


def _hat_feld(cls: type, feld: str) -> bool:
    return any(f.name == feld for f in dataclasses.fields(cls))


def _lastangaben(lastart: Callable[[Any], Lastart],
                 rechnung: type) -> Dict[str, Callable[[Any], Any]]:
    """
    Was eine Art einer Last mehr sagt als ihr Wort, je für :func:`stellungen`:
    ob sie verteilt liegt, ob sie eine Kraft ist, ihre Einheit -- die der Last
    auf einem Stab, die ``lastart`` zu ihr nennt --, und ob sie eine Richtung
    wählt: eine Kraft immer, ein Moment nur, wo ``rechnung`` um mehr als eine
    Achse dreht (:attr:`~opencivil.stabwerk.art.Art.drehungen`) -- in der
    Ebene dreht jedes um dieselbe. Bis 2026-12-11 schrieb die Seite diese
    Regel dreimal selbst, «Kraft oder im Raum».
    """
    um_mehrere = len(rechnung.ART.drehungen) > 1
    return {"verteilt": lambda a: lastart(a).verteilt, "kraft": lambda a: lastart(a).kraft,
            "einheit": lambda a: EINHEIT_DER_LAST[lastart(a)].beschriftung,
            "gerichtet": lambda a: lastart(a).kraft or um_mehrere}


def _knotenlastangaben(rechnung: type) -> Dict[str, Callable[[Any], Any]]:
    """
    Was eine Art einer Last an einem Knoten mehr sagt als ihr Wort -- wie
    :func:`_lastangaben`: ``kraft`` heisst, sie wirkt entlang einer Richtung
    und nicht um eine Achse, auch wenn ein Lager sich so verschiebt.
    """
    um_mehrere = len(rechnung.ART.drehungen) > 1
    return {"verteilt": lambda a: False, "kraft": lambda a: not a.dreht,
            "einheit": lambda a: a.einheit.beschriftung,
            "gerichtet": lambda a: not a.dreht or um_mehrere,
            "auf_stab": lambda a: a.auf_stab.value if a.auf_stab else None,
            "zwang": lambda a: a.zwang, "vorgabe": lambda a: a.vorgabe}


def _bezug(art: Querschnittsart) -> Optional[Dict[str, str]]:
    """
    Worauf ein Querschnitt der Art ``art`` zeigt, je fuer :func:`stellungen`:
    sein Feld mit der Kennung, die Liste des Projekts, aus der man waehlt,
    wie eines heisst und wie das Moment fuer sein E_eq zieht -- nichts bei
    einer Form. Ob er ein Material mitbringt, sagt dasselbe: nur einer aus
    einem Bauteil tut es.
    """
    quelle = art.quelle
    if quelle is None:
        return None
    liste = next(a.liste for a in BAUTEILE if a.name == quelle.art)
    return {"feld": quelle.feld, "liste": liste, "heisst": quelle.heisst, "moment": quelle.moment}


def katalog(eintrag: type, rechnung: type, darstellung: Darstellung) -> Dict[str, Any]:
    """
    Der Katalog einer Art von Balkensystem: ``eintrag`` ihre Beschreibung
    (eine :class:`~opencivil.projekt.staebe.MitStaeben`), ``rechnung`` die
    Klasse, die sie rechnet, ``darstellung`` wie ihre Ergebnisse gezeigt werden.
    """
    querschnittsarten = wahl_von(eintrag.QUERSCHNITT, "art")
    return {
        "achsen": list(eintrag.ACHSEN),
        "laufrichtungen": [list(r) for r in eintrag.LAUFRICHTUNGEN],
        # Die Teile mit Kennung: Vorsilbe, Namen und Form (``TEILE``); eine
        # Last auf einer Linie hat die der Lasten an Knoten.
        "teile": [art.als_dict() for art in eintrag.TEILE],
        # Unter welchem Namen die Vorlagen und Feldangaben der Teile stehen.
        "klassen": {rolle: katalogname(getattr(eintrag, rolle.upper()))
                    for rolle in ("knoten", "linie", "lager", "stablast", "knotenlast",
                                  "material", "querschnitt", "diagramm")},
        "vorlagen": [
            {"schluessel": v.schluessel, "name": v.name,
             "masse": [m.als_dict() for m in v.masse],
             "skizze": [[[round(y, 1), round(z, 1)] for y, z in umriss]
                        for umriss in v.umriss(v.vorgaben())]}
            for v in stabquerschnitte.VORLAGEN
        ],
        # Um welche Achse sich ein Profil biegt -- nur in der Ebene; im Raum
        # dreht der Winkel β der Linie den Querschnitt.
        "profilachsen": (stellungen(wahl_von(eintrag.QUERSCHNITT, "achse"),
                                    beschriftung=lambda a: a.kurz, titel=lambda a: a.beschriftung)
                         if _hat_feld(eintrag.QUERSCHNITT, "achse") else []),
        # Woher die Kennwerte eines Stabs kommen. Der kurze Name steht im
        # Schalter, der lange in seinem Titel; worauf er zeigt, sagt auch, ob
        # eine Linie sein Material «gemäss Querschnitt» nehmen kann.
        "querschnittsarten": stellungen(querschnittsarten, kurz=lambda a: a.kurz, bezug=_bezug),
        # Die Kennwerte eines Querschnitts von Hand, wie die Rechnung sie nimmt.
        "kennwerte": [{"kurz": k.kurzname, "beschriftung": k.beschreibung,
                       "angabe": k.bereich.angabe(), "schritt": k.schritt}
                      for k in rechnung.KENNWERTE],
        # Je Art, aus der ein Stab sein kann -- Beton und Baustahl des
        # Projekts --, die Kennwerte, die er nimmt; die Tabelle der
        # Materialien zeigt sie gesperrt. Ein eigenes Material hat sie von Hand.
        "stabkennwerte": {art.value: dict(k) for art, k in
                          stoffkennwerte(rechnung.MATERIALKENNWERTE).items()},
        "materialkennwerte": [{"kurz": k.kurzname, "zeichen": k.symbol.replace(r"\rho", "ρ"),
                               "beschreibung": k.beschreibung, "schritt": k.schritt}
                              for k in rechnung.MATERIALKENNWERTE],
        # Welches E ein Stab hat, der das Material seines Querschnitts
        # nimmt -- mitbringen kann es nur einer aus einem Bauteil (``bezug``
        # seiner Art); bis 2026-12-11 stand hier die Liste dieser Arten noch
        # einmal.
        "e_module": [
            {"wert": "e0", "beschriftung": "E₀ = E_cm",
             "titel": T("E_cm des Betons, den der Querschnitt mitbringt")},
            {"wert": "e_eq", "beschriftung": "E_eq",
             "titel": T("Der äquivalente E-Modul der Platte oder Querschnittsanalyse bei N und M")},
        ],
        # Was als Material einer Linie heisst: das ihres Querschnitts.
        "material_des_querschnitts": MATERIAL_DES_QUERSCHNITTS,
        # Was ein Diagramm der Statik-Analyse zeigt -- kurz im Schalter,
        # lang ueber dem Diagramm, mit dem Feld der Proben und der Achse.
        "diagrammgroessen": [{"wert": wert, "beschriftung": _DIAGRAMME[wert][0],
                              "titel": _DIAGRAMME[wert][1], "feld": _DIAGRAMME[wert][2],
                              "achse": _DIAGRAMME[wert][3]}
                             for wert in wahl_von(eintrag.DIAGRAMM, "groesse")],
        "lastarten": stellungen(wahl_von(eintrag.STABLAST, "art"),
                                **_lastangaben(lambda a: a, rechnung)),
        # An einem Knoten wie dieselbe Last auf einem Stab, mit eigenem Namen
        # -- oder ein Lager, das sich verschiebt oder dreht: das gibt es nur
        # an einem Knoten (``zwang``), und es beginnt mit seiner ``vorgabe``.
        "knotenlastarten": stellungen(wahl_von(eintrag.KNOTENLAST, "art"),
                                      **_knotenlastangaben(rechnung)),
        # Je Richtung einer Last: im System mit ihrem Vektor, sonst die
        # Achse des Stabs, in der sie liegt.
        "richtungen": stellungen(wahl_von(eintrag.STABLAST, "richtung"),
                                 im_system=lambda r: r.im_system, stabachse=lambda r: r.stabachse,
                                 vektor=lambda r: list(r.systemvektor) if r.im_system else None),
        "knotenrichtungen": [r.value for r in wahl_von(eintrag.KNOTENLAST, "richtung")],
        # Wie ein Lager je Richtung hält -- an einer Linie heisst die Feder Bettung.
        "halt": stellungen(Lagerhalt, an_linie=lambda h: h.an_linie),
        "lagerfelder": [{"feld": f, "zeichen": _zeichen(f)} for f in eintrag.LAGERFELDER],
        "lagerarten": [{"wert": art, **dict(zip(eintrag.LAGERFELDER, halt))}
                       for art, halt in eintrag.LAGERARTEN.items()],
        "linienlager": [dict(zip(("beschriftung", "kurz", "zeichen", "titel", "achse"), _LINIENLAGER[f]),
                             feld=f)
                        for f in eintrag.LINIENLAGER],
        # Wie die Ergebnisse heissen: Zeichen, Einheit, Stellen.
        "ergebnisse": darstellung.als_dict(),
    }
