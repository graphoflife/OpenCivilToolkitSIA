"""
opencivil/boeschung/pruefen.py -- was einer Böschung fehlt oder an ihrer Zeichnung nicht stimmt.

VERANTWORTUNG:
Die Meldungen der Zeichnung, in dieser Folge:

- noch keine Schicht: grau;
- eine Linie, aus der sich nichts lesen lässt -- mit nur einem Punkt,
  senkrecht, zurück laufend: rot;
- eine Linie, die nicht über die ganze Breite des Schnitts reicht: rot. Die
  Breite geben die Schichten zusammen, von der Linie, die am weitesten
  links beginnt, bis zu der, die am weitesten rechts endet; auch der
  Grundwasserspiegel und die Absenkung müssen sie ganz überspannen;
- mehr als ein Grundwasserspiegel oder mehr als eine Absenkung: rot;
- eine Absenkung ohne Grundwasserspiegel: grau -- es fehlt, wovon sie
  absinkt;
- eine Absenkung, die irgendwo über dem Grundwasserspiegel liegt: rot;
- ein Boden ohne Festigkeit -- drainiert ohne Reibung und ohne Kohäsion,
  undrainiert ohne Scherfestigkeit: rot;
- mit Grundwasserspiegel eine Schicht, die gesättigt nicht schwerer ist als
  das Wasser: rot -- unter dem Spiegel trüge sie nichts;
- ein Suchraster, das kein Viereck ist -- mit mehr oder weniger als vier
  Ecken, mit einer einspringenden Ecke oder ohne Fläche: rot, aber nur an
  ihm; der Rest rechnet (:func:`raster_fehler`);
- ein Gleitpolygon mit nur einem Punkt oder eines, das zurück läuft: rot,
  ebenso nur an ihm (:func:`polygon_fehler`);
- eine Last ohne Breite, eine Wand ohne Länge oder waagrecht, ein Anker
  ohne Länge oder mit einem Verankerungskörper, länger als er: rot, nur an
  ihnen -- sie fehlen der Rechnung, der Rest rechnet (:func:`teile_pruefen`);
- eine Last, die über den Schnitt hinaus reicht: rot, nur an ihr -- sie
  zählt, so weit dort Gelände ist;
- ein Anker, der stärker festgesetzt ist, als er trägt, gegen Gl. (60) von
  SIA 267:2013: rot, nur an ihm -- er zählt mit R_k / γ_M.

Die unendlich lange Böschung hat keine Zeichnung: an ihr prüft
:func:`hang_pruefen` den Boden wie den einer Schicht und, grau, ob ihr
Grundwasserspiegel über der Gleitfläche liegt.

Was nur fehlt, steht grau und hält die Rechnung an; was falsch ist, rot
(Benutzer, 2026-11-19). Ein Verweis ins Leere -- ein Knoten, den es nicht
gibt -- meldet schon der Aufbau (:mod:`opencivil.projekt.aufbau.boeschung`).
Die Zeichnung prüft :func:`zeichnung_pruefen`, den Boden :func:`boden_pruefen`:
ein Boden ohne Festigkeit hält die Rechnung an, die Flächen der Schichten
zeigt das Bild trotzdem.
"""

from __future__ import annotations

from dataclasses import replace
from typing import List, Optional, Tuple

from opencivil.boeschung.herleitung import ort
from opencivil.boeschung.modell import (
    TOLERANZ, Anker, Boden, Boeschung, Last, Linie, Suchraster, Wand, kreuzungen,
)
from opencivil.boeschung.unendlich import Hang
from opencivil.geotechnik.verhalten import Verhalten
from opencivil.stabwerk.system import Meldung

#: Was der Zeichnung fehlt, solange sie keine Schicht hat.
KEINE_SCHICHT = ("Noch keine Schicht – ihre Oberkante mit dem Werkzeug «Schicht» zeichnen, "
                 "von einem Rand des Schnitts zum anderen.")


def zeichnung_pruefen(b: Boeschung) -> List[Meldung]:
    """Was an den Linien nicht stimmt oder fehlt, siehe Dateikopf -- leer, wenn sie taugen."""
    if not b.schichten:
        return [Meldung(KEINE_SCHICHT, fehler=False, unfertig=True)]
    linien = [(f"Die Schicht {s.name}", s.linie) for s in b.schichten]
    linien += [(f"Der Grundwasserspiegel {w.name}", w) for w in b.grundwasser]
    linien += [(f"Die Absenkung {w.name}", w) for w in b.absenkung]
    meldungen = [m for wer, linie in linien if (m := _linie(wer, linie)) is not None]
    if not meldungen:
        meldungen += _breite(b, linien)
    meldungen += [Meldung(f"Ein Grundwasserspiegel genügt: {w.name} ist einer zu viel.", (w.name,))
                  for w in b.grundwasser[1:]]
    meldungen += [Meldung(f"Eine Absenkung genügt: {w.name} ist eine zu viel.", (w.name,))
                  for w in b.absenkung[1:]]
    if b.absenkung and not b.grundwasser:
        meldungen.append(Meldung(
            f"Die Absenkung {b.absenkung[0].name} braucht einen Grundwasserspiegel, von dem das Wasser "
            f"absinkt – ihn mit dem Werkzeug «Grundwasser» zeichnen, wie er vor der Absenkung steht.",
            (b.absenkung[0].name,), fehler=False, unfertig=True))
    elif b.absenkung and not meldungen:
        meldungen += _absenkung(b.grundwasser[0], b.absenkung[0])
    return meldungen


def _absenkung(vorher: Linie, nachher: Linie) -> List[Meldung]:
    """
    Wo die Absenkung über dem Grundwasserspiegel liegt -- die erste Stelle:
    dazwischen sind beide gerade, also genügen ihre Punkte und Kreuzungen.
    """
    xs = {x for x, _ in vorher.punkte + nachher.punkte} | set(kreuzungen([vorher, nachher]))
    for x in sorted(xs):
        for rechts in (False, True):
            oben, unten = nachher.hoehe(x, rechts), vorher.hoehe(x, rechts)
            if oben is not None and unten is not None and oben > unten + TOLERANZ:
                return [Meldung(f"Die Absenkung {nachher.name} liegt bei x = {ort(x)} m über dem "
                                f"Grundwasserspiegel {vorher.name} – nach einer Absenkung steht das Wasser "
                                f"tiefer, nirgends höher.", (nachher.name,))]
    return []


def raster_fehler(r: Suchraster) -> Optional[str]:
    """Was am Viereck eines Suchrasters nicht stimmt, als Satz -- None, wenn es taugt."""
    if len(r.ecken) != 4:
        return f"Das Suchraster {r.name} hat {len(r.ecken)} Ecken – ein Raster ist ein Viereck."
    if not _konvex(r.ecken):
        return (f"Das Suchraster {r.name} hat eine einspringende Ecke oder keine Fläche – seine "
                f"vier Ecken müssen ein Viereck umschliessen.")
    return None


def polygon_fehler(zug: Linie) -> Optional[str]:
    """Was an einem Gleitpolygon nicht stimmt, als Satzteil hinter seinem Namen -- None, wenn es taugt."""
    if len(zug.punkte) < 2:
        return f"hat {'nur einen' if zug.punkte else 'keinen'} Punkt – ein Polygonzug braucht zwei"
    zurueck = zug.ruecklauf()
    if zurueck is not None:
        return (f"läuft bei x = {ort(zurueck[0])} m zurück – senkrecht springen darf es, zurück "
                f"laufen nicht: der Gleitkörper läge sonst doppelt über ihm")
    return None


def teile_pruefen(b: Boeschung) -> Tuple[Boeschung, List[Meldung]]:
    """
    Die Böschung ohne die Lasten, Wände und Anker, aus denen sich nichts
    rechnen lässt, und die Meldungen an ihnen -- dazu an jeder Last über den
    Schnitt hinaus und an jedem Anker, der Gl. (60) nicht erfüllt. Siehe
    Dateikopf.
    """
    meldungen: List[Meldung] = []

    def gilt(name: str, fehler: Optional[str]) -> bool:
        if fehler:
            meldungen.append(Meldung(fehler, (name,)))
        return not fehler

    lasten = tuple(l for l in b.lasten if gilt(l.name, _last(l)))
    waende = tuple(w for w in b.waende if gilt(w.name, _wand(w)))
    anker = tuple(a for a in b.anker if gilt(a.name, _anker(a)))
    breite = b.breite
    if breite is not None:
        x0, x1 = breite
        meldungen += [Meldung(f"Die Last {l.name} reicht über den Schnitt hinaus, der von x = {ort(x0)} bis "
                              f"{ort(x1)} m geht: daneben liegt kein Gelände, dort zählt sie nicht.", (l.name,))
                      for l in lasten if l.x0 < x0 - TOLERANZ or l.x1 > x1 + TOLERANZ]
    meldungen += [Meldung(f"Der Anker {a.name} ist stärker festgesetzt, als er trägt: γ_A · P_0 = "
                          f"{a.gamma_A * a.P_0:.1f} kN ist mehr als R_k / γ_M = {a.R_k / a.gamma_M:.1f} kN "
                          f"(SIA 267:2013, Gl. (60)). Er zählt mit R_k / γ_M.", (a.name,))
                  for a in anker if a.ueberlastet]
    return replace(b, lasten=lasten, waende=waende, anker=anker), meldungen


def _last(l: Last) -> Optional[str]:
    """Was an einer Last nicht stimmt -- None, wenn sie taugt."""
    if l.x1 - l.x0 <= TOLERANZ:
        return (f"Die Last {l.name} hat keine Breite: sie liegt lotrecht auf dem Gelände zwischen den "
                f"x ihrer Enden – die Enden nebeneinander zeichnen, nicht übereinander.")
    return None


def _wand(w: Wand) -> Optional[str]:
    """Was an einer Wand nicht stimmt -- None, wenn sie taugt."""
    if w.laenge <= TOLERANZ:
        return f"Die Wand {w.name} hat keine Länge – sie braucht einen Kopf und einen Fuss."
    if abs(w.kopf[1] - w.fuss[1]) <= TOLERANZ:
        return f"Die Wand {w.name} liegt waagrecht – sie geht von ihrem Kopf hinunter zum Fuss."
    return None


def _anker(a: Anker) -> Optional[str]:
    """Was an einem Anker nicht stimmt -- None, wenn er taugt."""
    if a.laenge <= TOLERANZ:
        return f"Der Anker {a.name} hat keine Länge – er braucht einen Kopf und ein Ende."
    if a.l_v > a.laenge + TOLERANZ:
        return (f"Der Verankerungskörper des Ankers {a.name} ist mit l_v = {a.l_v:.2f} m länger als "
                f"der Anker mit {a.laenge:.2f} m – l_v kürzer wählen oder den Anker länger zeichnen.")
    return None


def _konvex(ecken) -> bool:
    """Ob die Ecken der Reihe nach ein Viereck mit Fläche umschliessen, alle nach einer Seite drehend."""
    drehungen = []
    for i, a in enumerate(ecken):
        b, c = ecken[(i + 1) % len(ecken)], ecken[(i + 2) % len(ecken)]
        drehungen.append((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]))
    return all(d > TOLERANZ for d in drehungen) or all(d < -TOLERANZ for d in drehungen)


def boden_pruefen(b: Boeschung) -> List[Meldung]:
    """Jede Schicht, deren Boden nichts trägt."""
    return [m for s in b.schichten if (m := festigkeit_pruefen(s.boden, f"Die Schicht {s.name}", "sie",
                                                                (s.name,))) is not None]


def wasser_pruefen(b: Boeschung, gamma_w: float) -> List[Meldung]:
    """Mit Grundwasserspiegel jede Schicht, die gesättigt nicht schwerer ist als das Wasser."""
    if not b.grundwasser:
        return []
    return [m for s in b.schichten
            if (m := schwer_pruefen(s.boden, gamma_w, f"Die Schicht {s.name}", "sie", (s.name,))) is not None]


def hang_pruefen(h: Hang, gamma_w: float) -> List[Meldung]:
    """
    Was der unendlich langen Böschung fehlt oder an ihr nicht stimmt: ihr
    Boden wie der einer Schicht -- ohne Festigkeit, mit Wasser gesättigt
    nicht schwerer als dieses: rot --; grau, wo der Grundwasserspiegel nicht
    über der Gleitfläche liegt: das Wasser zählt dann nicht, und sie rechnet
    wie trocken.
    """
    meldungen = [m for m in (festigkeit_pruefen(h.boden, "Der Boden", "er", ()),
                             schwer_pruefen(h.boden, gamma_w, "Der Boden", "er", ()) if h.t_w is not None else None)
                 if m is not None]
    if h.t_w is not None and h.t_w >= h.t:
        meldungen.append(Meldung(f"Der Grundwasserspiegel liegt mit t_w = {h.t_w:.2f} m nicht über der "
                                 f"Gleitfläche in t = {h.t:.2f} m: das Wasser zählt nicht, der Hang rechnet "
                                 f"wie trocken.", fehler=False))
    return meldungen


def festigkeit_pruefen(boden: Boden, wer: str, pronomen: str, elemente: Tuple[str, ...]) -> Optional[Meldung]:
    """
    Ein Boden, der nichts trägt -- None, wenn er Festigkeit hat. ``wer``
    beginnt den Satz, «Die Schicht S1», ``pronomen`` nimmt ihn auf, «sie».
    """
    if boden.verhalten is Verhalten.DRAINIERT and boden.phi_k <= 0.0 and boden.c_k <= 0.0:
        return Meldung(f"{wer} hat weder Reibung noch Kohäsion – drainiert braucht {pronomen} φ'_k oder "
                       f"c'_k über null.", elemente)
    if boden.verhalten is Verhalten.UNDRAINIERT and boden.s_u <= 0.0:
        return Meldung(f"{wer} hat keine Scherfestigkeit – undrainiert braucht {pronomen} s_u,k über null.",
                       elemente)
    return None


def schwer_pruefen(boden: Boden, gamma_w: float, wer: str, pronomen: str,
                   elemente: Tuple[str, ...]) -> Optional[Meldung]:
    """Ein Boden, der gesättigt nicht schwerer ist als das Wasser -- None, wenn er es ist; sonst wie oben."""
    if boden.gamma_g > gamma_w:
        return None
    return Meldung(f"{wer} ist gesättigt mit γ_g = {boden.gamma_g:.1f} kN/m³ nicht schwerer als das Wasser "
                   f"mit γ_w = {gamma_w:.1f} kN/m³ – unter dem Grundwasserspiegel trüge {pronomen} nichts.",
                   elemente)


def _linie(wer: str, linie: Linie) -> Optional[Meldung]:
    """Eine Linie, aus der sich keine Höhe lesen lässt -- None, wenn sie taugt."""
    if len(linie.punkte) < 2:
        return Meldung(f"{wer} hat nur einen Punkt – eine Linie braucht zwei.", (linie.name,))
    if linie.x1 - linie.x0 < TOLERANZ:
        return Meldung(f"{wer} steht senkrecht – die Linie muss von einem Rand des Schnitts zum "
                       f"anderen gehen.", (linie.name,))
    zurueck = linie.ruecklauf()
    if zurueck is not None:
        return Meldung(f"{wer} läuft bei x = {ort(zurueck[0])} m zurück – senkrecht springen darf "
                       f"die Linie, zurück laufen nicht: einen Überhang rechnet das Werkzeug "
                       f"nicht.", (linie.name,))
    return None


def _breite(b: Boeschung, linien: List[Tuple[str, Linie]]) -> List[Meldung]:
    """Jede Linie, die nicht über die ganze Breite des Schnitts reicht."""
    x0, x1 = b.breite
    meldungen = []
    for wer, linie in linien:
        links, rechts = linie.x0 > x0 + TOLERANZ, linie.x1 < x1 - TOLERANZ
        if links and rechts:
            wo = f"die Linie reicht nur von x = {ort(linie.x0)} bis {ort(linie.x1)} m"
        elif links:
            wo = f"die Linie beginnt erst bei x = {ort(linie.x0)} m"
        elif rechts:
            wo = f"die Linie endet schon bei x = {ort(linie.x1)} m"
        else:
            continue
        meldungen.append(Meldung(f"{wer} reicht nicht über die ganze Breite des Schnitts, von "
                                 f"x = {ort(x0)} bis {ort(x1)} m: {wo}.", (linie.name,)))
    return meldungen

