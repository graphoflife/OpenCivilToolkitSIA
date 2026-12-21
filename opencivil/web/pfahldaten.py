"""
opencivil/web/pfahldaten.py -- was die Oberflaeche von einem Pfahl zeichnet.

VERANTWORTUNG:
Je Pfahl die Zahlen der Situationszeichnung, in den Einheiten der Anzeige:
die Mantelreibung je Stück und der Spitzendruck, wie der äussere Widerstand
sie gerechnet hat, mit ihren Grössen (:data:`SITUATION`). Dazu die Legende unter dem Bild
(:mod:`opencivil.web.anzeige`): Mantel und Fuss, die Bemessungswerte beider
Nachweise auf Druck und auf Zug, quer je Kombination, und der Fall, der
entscheidet. Masse, Schichten und Grundwasser liest die Oberflaeche aus dem
Eintrag.

Dazu das Bild des Querschnitts (:func:`querschnitt`), auch ohne
Kombination: seine Masse in mm, mit r_s und dem Durchmesser nach der
Abrostung aus denselben Funktionen wie im Nachweis.

Und je Kombination die Verläufe über die Tiefe, wie die Steifigkeit sie
gerechnet hat (:func:`verlaeufe`), mit dem Satz, der unter ihnen steht --
neben Moment und Querkraft der Widerstand des Pfahls, neben dem
Bettungsdruck der Erdwiderstand: die Grenzen, die sie nicht übersteigen
dürfen. Jede Grösse bringt Zeichen, Einheit und Stellen mit
(:data:`VERLAEUFE`); das Bild schreibt keine davon selbst.

Gerechnet wird hier nichts: alles steht in den Befunden.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from opencivil.core.einheiten import KN, KNM, KPA, MM, MRAD, fest
from opencivil.core.latex import Mathe
from opencivil.core.nachweis import massgebend
from opencivil.core.rechenwerk import Loesung
from opencivil.core.sprache import T
from opencivil.core.wahl import stellungen
from opencivil.pfahl.aussen import Aussenbefund
from opencivil.pfahl.boden import Mantel
from opencivil.pfahl.hilfe import HILFE
from opencivil.pfahl.innen import Innenbefund, bewehrungsradius, nach_abrostung
from opencivil.pfahl.innen_quer import Innenquerbefund
from opencivil.pfahl.pfahl import (
    Abscheren, Grundlage, Kopf, Pfahl, Pfahlart, Spitze, Tragglied, Umrechnung,
)
from opencivil.pfahl.quer import Querbefund
from opencivil.pfahl.steifigkeit import GAMMA_E, Pfahlsteifigkeit, Steifigkeitsbefund, Verlauf
from opencivil.projekt import Aufbau
from opencivil.web.anzeige import Anzeigegroesse, zahl, zahlformel, zeile

#: Die Verläufe über die Tiefe, in der Folge der Bilder: Feld des Befunds und
#: Grösse der Anzeige. Eine Grenze steht in derselben Einheit wie ihr Verlauf.
VERLAEUFE = (
    ("N", Anzeigegroesse("N", KN, stellen=0)),
    ("w", Anzeigegroesse("w", MM, stellen=2)),
    ("y", Anzeigegroesse("y", MM, stellen=2)),
    ("theta", Anzeigegroesse("θ", MRAD, r"\theta", 2)),
    ("M", Anzeigegroesse("M", KNM)),
    ("V", Anzeigegroesse("V", KN)),
    ("p", Anzeigegroesse("p", KPA, stellen=0)),
)

#: Was die Situationszeichnung aus der Lösung anschreibt.
SITUATION = {"q_s": Anzeigegroesse("q_s,k", KPA, "q_{s,k}"),
             "q_b": Anzeigegroesse("q_b,k", KPA, "q_{b,k}", 0)}


def situation(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """
    Was die Zeichnung eines Pfahls braucht. Ohne Kombination gibt es keinen
    Nachweis und keinen Befund -- dann zeichnet sie nur den Pfahl im Boden.
    """
    schnitt = querschnitt(aufbau.bauteil(kennung).objekt)
    nachweise = [aufbau.feld(f).get(kennung) for f in ("pfahl_aussen", "pfahl_innen")]
    if any(n is None for n in nachweise):
        return {"stuecke": [], "q_b": None, "querschnitt": schnitt,
                "legende": [zeile(T("Ohne Kombination kein Nachweis."))]}
    aussen: Optional[Aussenbefund] = loesung.befunde.get(nachweise[0].id)
    innen: Optional[Innenbefund] = loesung.befunde.get(nachweise[1].id)
    if aussen is None or innen is None:
        return {"stuecke": [], "q_b": None, "querschnitt": schnitt,
                "legende": [zeile(T("Nicht gerechnet."))]}
    quer = [aufbau.feld(f).get(kennung) for f in ("pfahl_quer", "pfahl_innen_quer")]
    raeume = {n.id for n in [*nachweise, *quer] if n is not None}
    urteile = [u for u in loesung.urteile if u.raum in raeume and not u.still]
    return {
        "stuecke": [{"z_o": s.stueck.z_o, "z_u": s.stueck.z_u, "q_s": SITUATION["q_s"].zahl(s.q_s)}
                    for s in aussen.stuecke],
        "q_b": SITUATION["q_b"].zahl(aussen.q_b),
        "querschnitt": schnitt,
        "groessen": {feld: g.als_dict() for feld, g in SITUATION.items()},
        "legende": _legende(aussen, innen, _befund(aufbau, kennung, loesung, "pfahl_quer"),
                            urteile),
        **verlaeufe(aufbau, kennung, loesung),
    }


def querschnitt(pfahl: Pfahl) -> Dict[str, Any]:
    """
    Was das Bild des Querschnitts braucht, in mm: beim Bohrpfahl
    Durchmesser, Laengsstaebe, Wendel und der Radius r_s ihrer Mitten, beim
    Mikropfahl Verpresskoerper und Tragglied -- ``t`` ``None`` beim
    Vollstab -- mit dem Durchmesser nach der Abrostung. Dazu die Legende.
    """
    p = pfahl
    masse = T("Masse in mm, massstäblich.")
    if p.art is Pfahlart.BOHRPFAHL:
        beton = p.beton.name if p.beton is not None else "–"
        return {"art": "bohrpfahl", "D": zahl(p.D.si, MM), "n": round(p.n.si),
                "phi_l": zahl(p.phi_l.si, MM), "c": zahl(p.c.si, MM),
                "phi_w": zahl(p.phi_w.si, MM), "s_w": zahl(p.s_w.si, MM),
                "r_s": zahl(bewehrungsradius(p.D.si, p.c.si, p.phi_w.si, p.phi_l.si), MM),
                "legende": [zeile(T("Beton {beton}, Längsbewehrung {stahl}.", beton=beton,
                                     stahl=p.stahl.name)), zeile(masse)]}
    rohr = p.tragglied is Tragglied.ROHR
    if p.dt.si > 0:
        stahl = zeile(T("Es trägt nur das Tragglied aus {stahl}, aussen um die Abrostung {dt} "
                        "verkleinert: gestrichelt (SIA 267:2013, 9.5.2.4.8).", stahl=p.stahl.name,
                        dt=zahlformel(r"\Delta t", p.dt.si, MM, 1)))
    else:
        stahl = zeile(T("Es trägt nur das Tragglied aus {stahl}; ohne Abrostung, {dt}.",
                        stahl=p.stahl.name, dt=Mathe(r"\Delta t = 0")))
    return {"art": "mikropfahl", "D": zahl(p.D.si, MM), "d_a": zahl(p.d_a.si, MM),
            "t": zahl(p.t_r.si, MM) if rohr else None, "dt": zahl(p.dt.si, MM),
            "d_rest": zahl(nach_abrostung(p.d_a.si, p.dt.si), MM),
            "legende": [stahl, zeile(masse)]}


def _befund(aufbau: Aufbau, kennung: str, loesung: Loesung, feld: str) -> Optional[Any]:
    """Der Befund des Nachweises in ``feld`` -- ``None``, wo es ihn nicht gibt."""
    nachweis = aufbau.feld(feld).get(kennung)
    return loesung.befunde.get(nachweis.id) if nachweis is not None else None


def verlaeufe(aufbau: Aufbau, kennung: str, loesung: Loesung) -> Dict[str, Any]:
    """
    Je Kombination Setzung, Normalkraft und -- wo quer gerechnet ist --
    Verschiebung, Verdrehung, Moment, Querkraft und Bettungsdruck über die
    Tiefe ab Terrain, dazu der Satz darunter. Leer ohne Steifigkeit.
    """
    befund: Optional[Steifigkeitsbefund] = loesung.befunde.get(
        Pfahlsteifigkeit.kennung(aufbau.bauteil(kennung).objekt))
    if befund is None:
        return {"verlaeufe": [], "verlaufslegende": []}
    aussen: Optional[Querbefund] = _befund(aufbau, kennung, loesung, "pfahl_quer")
    innen: Optional[Innenquerbefund] = _befund(aufbau, kennung, loesung, "pfahl_innen_quer")
    E_sd = Mathe(rf"E_{{s,d}} = E_{{s,k}} / {fest(GAMMA_E, 1)}")
    legende = [
        zeile(T("Tragsicherheit, mit {E_sd}; der Kopf eingespannt. Die Tiefe z ab Terrain, die "
                "Querkraft H in Richtung von y, das Moment dreht wie H über dem Kopf.", E_sd=E_sd)
              if befund.eingespannt else
              T("Tragsicherheit, mit {E_sd}; der Kopf frei drehbar. Die Tiefe z ab Terrain, die "
                "Querkraft H in Richtung von y, das Moment dreht wie H über dem Kopf.", E_sd=E_sd)),
    ]
    if aussen is not None and innen is not None:
        legende.append(zeile(T("Gestrichelt, so weit sie ins Bild fallen, die Grenzen: neben M "
                               "und V der Widerstand des Pfahls mit der Normalkraft in derselben "
                               "Tiefe, neben p der Erdwiderstand {p_E}.",
                               p_E=Mathe(r"p_{E,d} / D"))))
    return {"verlaeufe": [_verlauf(v, aussen, innen) for v in befund.verlaeufe],
            "verlaufslegende": legende}


def _verlauf(v: Verlauf, aussen: Optional[Querbefund],
             innen: Optional[Innenquerbefund]) -> Dict[str, Any]:
    """
    Eine Kombination: die Tiefen und je gerechnete Grösse ihre Werte, mit der
    Grenze, wo es eine gibt (sonst ``None``).
    """
    grenzen = _grenzen(v.name, aussen, innen)
    return {"name": v.name, "z": v.z, "groessen": [
        {"feld": feld, **g.als_dict(), "werte": [g.zahl(x) for x in getattr(v, feld)],
         "grenze": [g.zahl(x) for x in grenzen[feld]] if feld in grenzen else None}
        for feld, g in VERLAEUFE if getattr(v, feld) is not None]}


def _grenzen(name: str, aussen: Optional[Querbefund],
             innen: Optional[Innenquerbefund]) -> Dict[str, List[float]]:
    """Die Grenzen einer Kombination neben M, V und p, in SI -- leer, wo sie nicht quer belastet."""
    heraus = {}
    if aussen is not None and name in aussen.faelle:
        heraus["p"] = aussen.faelle[name].grenze
    if innen is not None and name in innen.faelle:
        fall = innen.faelle[name]
        heraus["M"], heraus["V"] = fall.M_grenze, fall.V_grenze
    return heraus


def _legende(aussen: Aussenbefund, innen: Innenbefund, quer: Optional[Querbefund],
             urteile: List[Any]) -> List[list]:
    """Mantel und Fuss, die Bemessungswerte, quer je Kombination, der entscheidende Fall."""
    kn = lambda zeichen, si: zahlformel(zeichen, si, KN, 0)
    if aussen.aus_versuch:
        herkunft = zeile(T("Aus dem Versuch {R_druck} auf Druck und {R_zug} auf Zug.",
                           R_druck=kn("R_{a,k}", aussen.R_ak),
                           R_zug=kn("R_{a,k,Z}", aussen.R_ak_zug)))
    else:
        herkunft = zeile(T("Mantel {R_s} und Fuss {R_b}: {R_a}. Rechts der Achse die "
                           "Mantelreibung {q_s} je Stück, unten der Spitzendruck {q_b}.",
                           R_s=kn("R_{s,k}", aussen.R_s), R_b=kn("R_{b,k}", aussen.R_b),
                           R_a=kn("R_{a,k}", aussen.R_ak), q_s=Mathe("q_{s,k}"),
                           q_b=Mathe("q_{b,k}")))
    zeilen = [
        herkunft,
        zeile(T("Auf Druck {R_a} und {R_i}, auf Zug {R_a_zug} und {R_i_zug}.",
                R_a=kn("R_{a,d}", aussen.R_ad), R_i=kn("R_{i,d}", innen.R_id),
                R_a_zug=kn("R_{a,d,Z}", aussen.R_ad_zug), R_i_zug=kn("R_{i,d,Z}", innen.R_id_zug))),
    ]
    mit_querkraft = [(name, f) for name, f in (quer.faelle.items() if quer else ())
                     if f.R_trd is not None]
    if mit_querkraft:
        # Je Kombination ein Stück mit seiner Formel: eine Vorlage nimmt Formeln
        # nur als ihre eigenen Werte, nicht in einer Aufzählung.
        teile: List[Any] = []
        for name, f in mit_querkraft:
            teile += [T("; in «{name}» ", name=name) if teile else
                      T("Quer, in «{name}» ", name=name),
                      kn("R_{tr,d}", f.R_trd), T(" ({bruch})", bruch=f.bruch.was)]
        zeilen.append(zeile(*teile, "."))
    u = massgebend(urteile)
    if u is not None:
        zeilen.append(zeile(T("Massgebend: {nachweis}, {fall} – {urteil}, ", nachweis=u.langname,
                              fall=u.fall, urteil=u.stand.wort),
                            Mathe(rf"\alpha = {u.gradtext(latex=True)}"), "."))
    return zeilen


def katalog() -> Dict[str, Any]:
    """
    Die Wahlen eines Pfahls -- je ein Schalter, das Wort auf dem Knopf, die
    Erklärung darüber --, bei der Grundlage dazu, ob R_a,k aus einem Versuch
    kommt. Den Grenzwert von eta_a sagt sein Feld (``vorgaben``).
    """
    return {
        **{name: stellungen(wahl)
           for name, wahl in (("arten", Pfahlart), ("spitzen", Spitze),
                              ("abscheren", Abscheren), ("mantel", Mantel),
                              ("umrechnungen", Umrechnung))},
        "tragglieder": stellungen(Tragglied, bild="tragglied"),
        "koepfe": stellungen(Kopf, bild="kopf"),
        "grundlagen": stellungen(Grundlage, versuch=lambda g: g.aus_versuch),
        # Die Hilfe je Kapitel, mit den Zahlen, mit denen der Kern rechnet.
        "hilfe": HILFE,
    }
