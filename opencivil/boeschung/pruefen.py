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
  undrainiert ohne Scherfestigkeit: rot, mit dem Namen des Bodens, eines
  Materials -- dort ändert man ihn, oder das Verhalten der Schicht;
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
from opencivil.core.sprache import T
from opencivil.geotechnik.verhalten import fehlende_festigkeit
from opencivil.stabwerk.system import Meldung

#: Was der Zeichnung fehlt, solange sie keine Schicht hat.
KEINE_SCHICHT = (T("Noch keine Schicht – ihre Oberkante mit dem Werkzeug «Schicht» zeichnen, von "
                   "einem Rand des Schnitts zum anderen."))


def zeichnung_pruefen(b: Boeschung) -> List[Meldung]:
    """Was an den Linien nicht stimmt oder fehlt, siehe Dateikopf -- leer, wenn sie taugen."""
    if not b.schichten:
        return [Meldung(KEINE_SCHICHT, fehler=False, unfertig=True)]
    linien = [(T("Die Schicht {s.name}", s=s), s.linie) for s in b.schichten]
    linien += [(T("Der Grundwasserspiegel {w.name}", w=w), w) for w in b.grundwasser]
    linien += [(T("Die Absenkung {w.name}", w=w), w) for w in b.absenkung]
    meldungen = [m for wer, linie in linien if (m := _linie(wer, linie)) is not None]
    if not meldungen:
        meldungen += _breite(b, linien)
    meldungen += [Meldung(T("Ein Grundwasserspiegel genügt: {w.name} ist einer zu viel.", w=w),
                          (w.name,))
                  for w in b.grundwasser[1:]]
    meldungen += [Meldung(T("Eine Absenkung genügt: {w.name} ist eine zu viel.", w=w), (w.name,))
                  for w in b.absenkung[1:]]
    if b.absenkung and not b.grundwasser:
        meldungen.append(Meldung(
            T("Die Absenkung {b.absenkung[0].name} braucht einen Grundwasserspiegel, von dem das "
              "Wasser absinkt – ihn mit dem Werkzeug «Grundwasser» zeichnen, wie er vor der "
              "Absenkung steht.", b=b),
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
                return [Meldung(T("Die Absenkung {nachher.name} liegt bei x = {ort_x} m über dem "
                                  "Grundwasserspiegel {vorher.name} – nach einer Absenkung steht "
                                  "das Wasser tiefer, nirgends höher.",
                                  nachher=nachher, ort_x=ort(x), vorher=vorher), (nachher.name,))]
    return []


def raster_fehler(r: Suchraster) -> Optional[str]:
    """Was am Viereck eines Suchrasters nicht stimmt, als Satz -- None, wenn es taugt."""
    if len(r.ecken) != 4:
        return T("Das Suchraster {r.name} hat {n} Ecken – ein Raster ist ein Viereck.",
                 r=r, n=len(r.ecken))
    if not _konvex(r.ecken):
        return (T("Das Suchraster {r.name} hat eine einspringende Ecke oder keine Fläche – seine "
                  "vier Ecken müssen ein Viereck umschliessen.", r=r))
    return None


def polygon_fehler(zug: Linie) -> Optional[str]:
    """Was an einem Gleitpolygon nicht stimmt, als Satzteil hinter seinem Namen -- None, wenn es taugt."""
    if len(zug.punkte) < 2:
        return (T("hat nur einen Punkt – ein Polygonzug braucht zwei") if zug.punkte
                else T("hat keinen Punkt – ein Polygonzug braucht zwei"))
    zurueck = zug.ruecklauf()
    if zurueck is not None:
        return (T("läuft bei x = {x} m zurück – senkrecht springen darf es, zurück laufen "
                  "nicht: der Gleitkörper läge sonst doppelt über ihm", x=ort(zurueck[0])))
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
        meldungen += [Meldung(T("Die Last {l.name} reicht über den Schnitt hinaus, der von x = "
                                "{ort_x0} bis {ort_x1} m geht: daneben liegt kein Gelände, dort "
                                "zählt sie nicht.", l=l, ort_x0=ort(x0), ort_x1=ort(x1)), (l.name,))
                      for l in lasten if l.x0 < x0 - TOLERANZ or l.x1 > x1 + TOLERANZ]
    meldungen += [Meldung(T("Der Anker {a.name} ist stärker festgesetzt, als er trägt: γ_A · P_0 "
                            "= {a_gamma_a_a_p_0:.1f} kN ist mehr als R_k / γ_M = "
                            "{a_r_k_a_gamma_m:.1f} kN (SIA 267:2013, Gl. (60)). Er zählt mit R_k "
                            "/ γ_M.",
                            a=a, a_gamma_a_a_p_0=a.gamma_A * a.P_0, a_r_k_a_gamma_m=a.R_k /
                            a.gamma_M), (a.name,))
                  for a in anker if a.ueberlastet]
    return replace(b, lasten=lasten, waende=waende, anker=anker), meldungen


def _last(l: Last) -> Optional[str]:
    """Was an einer Last nicht stimmt -- None, wenn sie taugt."""
    if l.x1 - l.x0 <= TOLERANZ:
        return (T("Die Last {l.name} hat keine Breite: sie liegt lotrecht auf dem Gelände "
                  "zwischen den x ihrer Enden – die Enden nebeneinander zeichnen, nicht "
                  "übereinander.", l=l))
    return None


def _wand(w: Wand) -> Optional[str]:
    """Was an einer Wand nicht stimmt -- None, wenn sie taugt."""
    if w.laenge <= TOLERANZ:
        return T("Die Wand {w.name} hat keine Länge – sie braucht einen Kopf und einen Fuss.", w=w)
    if abs(w.kopf[1] - w.fuss[1]) <= TOLERANZ:
        return T("Die Wand {w.name} liegt waagrecht – sie geht von ihrem Kopf hinunter zum Fuss.",
                 w=w)
    return None


def _anker(a: Anker) -> Optional[str]:
    """Was an einem Anker nicht stimmt -- None, wenn er taugt."""
    if a.laenge <= TOLERANZ:
        return T("Der Anker {a.name} hat keine Länge – er braucht einen Kopf und ein Ende.", a=a)
    if a.l_v > a.laenge + TOLERANZ:
        return (T("Der Verankerungskörper des Ankers {a.name} ist mit l_v = {a.l_v:.2f} m länger "
                  "als der Anker mit {a.laenge:.2f} m – l_v kürzer wählen oder den Anker länger "
                  "zeichnen.", a=a))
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
    return [m for s in b.schichten
            if (m := festigkeit_pruefen(s.boden, T("Die Schicht {name}", name=s.name),
                                        (s.name,))) is not None]


def wasser_pruefen(b: Boeschung, gamma_w: float) -> List[Meldung]:
    """Mit Grundwasserspiegel jede Schicht, die gesättigt nicht schwerer ist als das Wasser."""
    if not b.grundwasser:
        return []
    return [m for s in b.schichten
            if (m := schwer_pruefen(s.boden, gamma_w, s.name, (s.name,))) is not None]


def hang_pruefen(h: Hang, gamma_w: float) -> List[Meldung]:
    """
    Was der unendlich langen Böschung fehlt oder an ihr nicht stimmt: ihr
    Boden wie der einer Schicht -- ohne Festigkeit, mit Wasser gesättigt
    nicht schwerer als dieses: rot --; grau, wo der Grundwasserspiegel nicht
    über der Gleitfläche liegt: das Wasser zählt dann nicht, und sie rechnet
    wie trocken.
    """
    meldungen = [m for m in (festigkeit_pruefen(h.boden, T("Der Hang"), ()),
                             schwer_pruefen(h.boden, gamma_w, None, ())
                             if h.t_w is not None else None)
                 if m is not None]
    if h.t_w is not None and h.t_w >= h.t:
        meldungen.append(Meldung(T("Der Grundwasserspiegel liegt mit t_w = {h.t_w:.2f} m nicht "
                                   "über der Gleitfläche in t = {h.t:.2f} m: das Wasser zählt "
                                   "nicht, der Hang rechnet wie trocken.", h=h), fehler=False))
    return meldungen


def festigkeit_pruefen(boden: Boden, wer: str, elemente: Tuple[str, ...]) -> Optional[Meldung]:
    """
    Ein Boden, der nichts trägt -- None, wenn er Festigkeit hat. ``wer``
    beginnt den Satz, «Die Schicht S1». Anders als Grundbruch und Pfahl
    hält eine Böschung auch mit Kohäsion allein.
    """
    satz = fehlende_festigkeit(boden, boden.name, kohaesion_genuegt=True)
    return None if satz is None else Meldung(T("{wer} trägt nichts – {satz}.", wer=wer, satz=satz),
                                             elemente)


def schwer_pruefen(boden: Boden, gamma_w: float, schicht: Optional[str],
                   elemente: Tuple[str, ...]) -> Optional[Meldung]:
    """
    Ein Boden, der gesättigt nicht schwerer ist als das Wasser -- None, wenn
    er es ist; sonst wie oben. ``schicht`` ist der Name der Schicht, None
    der Boden des Halbraums.
    """
    if boden.gamma_g > gamma_w:
        return None
    werte = {"gamma_g": boden.gamma_g, "gamma_w": gamma_w}
    if schicht is None:
        satz = T("Der Boden ist gesättigt mit γ_g = {gamma_g:.1f} kN/m³ nicht schwerer als das "
                 "Wasser mit γ_w = {gamma_w:.1f} kN/m³ – unter dem Grundwasserspiegel trüge er "
                 "nichts.", **werte)
    else:
        satz = T("Die Schicht {name} ist gesättigt mit γ_g = {gamma_g:.1f} kN/m³ nicht schwerer "
                 "als das Wasser mit γ_w = {gamma_w:.1f} kN/m³ – unter dem Grundwasserspiegel "
                 "trüge sie nichts.", name=schicht, **werte)
    return Meldung(satz, elemente)


def _linie(wer: str, linie: Linie) -> Optional[Meldung]:
    """Eine Linie, aus der sich keine Höhe lesen lässt -- None, wenn sie taugt."""
    if len(linie.punkte) < 2:
        return Meldung(T("{wer} hat nur einen Punkt – eine Linie braucht zwei.", wer=wer),
                       (linie.name,))
    if linie.x1 - linie.x0 < TOLERANZ:
        return Meldung(T("{wer} steht senkrecht – die Linie muss von einem Rand des Schnitts zum "
                         "anderen gehen.", wer=wer), (linie.name,))
    zurueck = linie.ruecklauf()
    if zurueck is not None:
        return Meldung(T("{wer} läuft bei x = {ort_zurueck} m zurück – senkrecht springen darf "
                         "die Linie, zurück laufen nicht: einen Überhang rechnet das Werkzeug "
                         "nicht.", wer=wer, ort_zurueck=ort(zurueck[0])), (linie.name,))
    return None


def _breite(b: Boeschung, linien: List[Tuple[str, Linie]]) -> List[Meldung]:
    """Jede Linie, die nicht über die ganze Breite des Schnitts reicht."""
    x0, x1 = b.breite
    meldungen = []
    for wer, linie in linien:
        links, rechts = linie.x0 > x0 + TOLERANZ, linie.x1 < x1 - TOLERANZ
        if links and rechts:
            wo = T("die Linie reicht nur von x = {ort_linie_x0} bis {ort_linie_x1} m",
                   ort_linie_x0=ort(linie.x0), ort_linie_x1=ort(linie.x1))
        elif links:
            wo = T("die Linie beginnt erst bei x = {ort_linie_x0} m", ort_linie_x0=ort(linie.x0))
        elif rechts:
            wo = T("die Linie endet schon bei x = {ort_linie_x1} m", ort_linie_x1=ort(linie.x1))
        else:
            continue
        meldungen.append(Meldung(T("{wer} reicht nicht über die ganze Breite des Schnitts, von x "
                                   "= {ort_x0} bis {ort_x1} m: {wo}.",
                                   wer=wer, ort_x0=ort(x0), ort_x1=ort(x1), wo=wo), (linie.name,)))
    return meldungen

