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

DAS NETZ FUER SICH:
Was jedes System aus Knoten, Linien, Lagern und Lasten hat -- Teile,
Lasten, Richtungen, Lager, Diagramme --, gibt :func:`netzkatalog`, auch dem
Balkensystem analytisch (:mod:`opencivil.web.analytischdaten`). Wie seine
Lasten heissen, sagen ihm :class:`Lastnamen`: mit Einheit wie hier
(:data:`IN_ZAHLEN`), oder als Vielfaches eines Zeichens.
"""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass
from typing import Any, Callable, Dict, Mapping, Optional, Tuple

from opencivil.core.sprache import T
from opencivil.core.wahl import stellungen
from opencivil.projekt.aufbau import BAUTEILE
from opencivil.projekt.balkensystem import EINHEIT_DER_LAST, Knotenlastart, Lagerhalt
from opencivil.projekt.felder import typen_der_felder, wahl_von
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
DIAGRAMME = {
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


@dataclass(frozen=True)
class Lastnamen:
    """
    Wie eine Art von System ihre Lasten nennt: je Art einer Last auf einem
    Stab und an einem Knoten ihre Einheit -- mit Zahlen kN/m, kN, mm
    (:data:`IN_ZAHLEN`), analytisch das Zeichen, dessen Vielfaches sie ist,
    q, F, L (:mod:`opencivil.web.analytischdaten`) --, und womit ein Lager
    beginnt, das sich bewegt.
    """

    stablast: Callable[[Lastart], str]
    knotenlast: Callable[[Knotenlastart], str]
    vorgabe: Callable[[Knotenlastart], Any]


#: Die Lasten eines Balkensystems mit Zahlen, eben und im Raum.
IN_ZAHLEN = Lastnamen(stablast=lambda a: EINHEIT_DER_LAST[a].beschriftung,
                      knotenlast=lambda a: a.einheit.beschriftung, vorgabe=lambda a: a.vorgabe)


def _lastangaben(namen: Lastnamen, um_mehrere: bool) -> Dict[str, Callable[[Any], Any]]:
    """
    Was eine Art einer Last auf einem Stab mehr sagt als ihr Wort, je für
    :func:`stellungen`: ob sie verteilt liegt, ob sie eine Kraft ist, ihre
    Einheit (:class:`Lastnamen`) und ob sie eine Richtung wählt: eine Kraft
    immer, ein Moment nur, wo das System um mehr als eine Achse dreht
    (:attr:`~opencivil.stabwerk.art.Art.drehungen`) -- in der Ebene dreht
    jedes um dieselbe. Bis 2026-12-11 schrieb die Seite diese Regel dreimal
    selbst, «Kraft oder im Raum».
    """
    return {"verteilt": lambda a: a.verteilt, "kraft": lambda a: a.kraft,
            "einheit": namen.stablast, "gerichtet": lambda a: a.kraft or um_mehrere}


def _knotenlastangaben(namen: Lastnamen, um_mehrere: bool) -> Dict[str, Callable[[Any], Any]]:
    """
    Was eine Art einer Last an einem Knoten mehr sagt als ihr Wort -- wie
    :func:`_lastangaben`: ``kraft`` heisst, sie wirkt entlang einer Richtung
    und nicht um eine Achse, auch wenn ein Lager sich so verschiebt.
    """
    return {"verteilt": lambda a: False, "kraft": lambda a: not a.dreht,
            "einheit": namen.knotenlast,
            "gerichtet": lambda a: not a.dreht or um_mehrere,
            "auf_stab": lambda a: a.auf_stab.value if a.auf_stab else None,
            "zwang": lambda a: a.zwang, "vorgabe": namen.vorgabe}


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


def netzkatalog(eintrag: type, namen: Lastnamen, um_mehrere: bool, ergebnisse: Dict[str, Any],
                diagramme: Mapping[str, Tuple[Any, Any, Optional[str], Optional[str]]] = DIAGRAMME
                ) -> Dict[str, Any]:
    """
    Was jedes gezeichnete Stabwerk im Katalog hat -- mit Zahlen wie
    analytisch (:class:`~opencivil.projekt.staebe.MitStabnetz`): Achsen,
    Teile, Lasten, Lager, Diagramme. ``namen`` sagt, wie seine Lasten
    heissen, ``um_mehrere``, ob es um mehr als eine Achse dreht,
    ``ergebnisse``, wie seine Ergebnisse heissen, und ``diagramme`` je
    Diagramm seine Namen, sein Feld und seine Achse (:data:`DIAGRAMME`).
    """
    return {
        "achsen": list(eintrag.ACHSEN),
        "laufrichtungen": [list(r) for r in eintrag.LAUFRICHTUNGEN],
        # Die Teile mit Kennung: Vorsilbe, Namen und Form (``TEILE``); eine
        # Last auf einer Linie hat die der Lasten an Knoten.
        "teile": [art.als_dict() for art in eintrag.TEILE],
        # Unter welchem Namen die Vorlagen und Feldangaben der Teile stehen --
        # und die des Systems selbst, etwa wo seine Lasten stehen (``lastorte``).
        "klassen": {"system": katalogname(eintrag),
                    **{rolle: katalogname(getattr(eintrag, rolle.upper()))
                       for rolle in ("knoten", "linie", "lager", "stablast", "knotenlast", "diagramm")},
                    # Die Wahl, woher eine Linienlast kommt -- analytisch gibt es sie nicht.
                    **({"stabherkunft": katalogname(typen_der_felder(eintrag.STABLAST)["aus"])}
                       if _hat_feld(eintrag.STABLAST, "aus") else {})},
        # Was ein Diagramm der Statik-Analyse zeigt -- kurz im Schalter,
        # lang ueber dem Diagramm, mit dem Feld der Proben und der Achse.
        "diagrammgroessen": [{"wert": wert, "beschriftung": diagramme[wert][0],
                              "titel": diagramme[wert][1], "feld": diagramme[wert][2],
                              "achse": diagramme[wert][3]}
                             for wert in wahl_von(eintrag.DIAGRAMM, "groesse")],
        "lastarten": stellungen(wahl_von(eintrag.STABLAST, "art"), **_lastangaben(namen, um_mehrere)),
        # An einem Knoten wie dieselbe Last auf einem Stab, mit eigenem Namen
        # -- oder ein Lager, das sich verschiebt oder dreht: das gibt es nur
        # an einem Knoten (``zwang``), und es beginnt mit seiner ``vorgabe``.
        "knotenlastarten": stellungen(wahl_von(eintrag.KNOTENLAST, "art"),
                                      **_knotenlastangaben(namen, um_mehrere)),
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
        "ergebnisse": ergebnisse,
    }


def katalog(eintrag: type, rechnung: type, darstellung: Darstellung) -> Dict[str, Any]:
    """
    Der Katalog einer Art von Balkensystem mit Zahlen: ``eintrag`` ihre
    Beschreibung (eine :class:`~opencivil.projekt.staebe.MitStaeben`),
    ``rechnung`` die Klasse, die sie rechnet, ``darstellung`` wie ihre
    Ergebnisse gezeigt werden. Zum :func:`netzkatalog` kommen Querschnitte
    und Materialien.
    """
    querschnittsarten = wahl_von(eintrag.QUERSCHNITT, "art")
    netz = netzkatalog(eintrag, IN_ZAHLEN, len(rechnung.ART.drehungen) > 1, darstellung.als_dict())
    return {
        **netz,
        # Zahlen mit Einheit, keine Brueche (bs_zahlen.js).
        "genau": False,
        "klassen": {**netz["klassen"], **{rolle: katalogname(getattr(eintrag, rolle.upper()))
                                          for rolle in ("material", "querschnitt")}},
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
    }
