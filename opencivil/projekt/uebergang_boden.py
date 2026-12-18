"""
opencivil/projekt/uebergang_boden.py -- der Uebergang 3 → 4: der Boden wird ein Material.

VERANTWORTUNG:
Bis 2026-12-18 hatte jede App ihre Zahlen des Bodens selbst: der Grundbruch
γ, φ'_k, c'_k und s_u,k, je Schicht die Setzung M_E und M'_E, der Pfahl γ,
φ'_k, c'_k, s_u,k und E_s,k, die Boeschung γ, γ_g, φ'_k, c'_k und s_u,k,
dazu ihr Hang. Seither waehlen sie einen Boden, ein Material des Projekts
(:mod:`opencivil.material.boden`); das Verhalten bleibt, wo es war.
:func:`boden_als_material` bringt eine Datei der Datenfassung 3 so in die
Form 4 und deutet keine Zahl um.

DAS PAKET:
Je Eintrag oder Schicht die acht Zahlen eines Bodens (:data:`KENNWERTE`).
Was die alte Datei dort hat, gilt; fehlt ein Feld, gilt die Vorgabe der App
von damals (:data:`VORGABEN`), wie beim Lesen bis heute. Was die App nie
kannte -- der Grundbruch die Moduln, die Setzung die Raumlasten --, kommt
vom Lockergestein, dem Boden, den ein neuer Eintrag bekommt. Grundbruch
und Pfahl rechneten unter dem Wasser mit ihrer einen Raumlast: sie
bekommen γ_g = γ und rechnen damit wie bisher.

DER BODEN DES PAKETS:
Hat es genau die Zahlen des Lockergesteins (:data:`LOCKERGESTEIN`), waehlt
es dessen feste Sorte; sonst einen eigenen Boden «BO1», «BO2» … mit allen
acht Zahlen als Abweichungen -- auch denen, die gleich sind wie beim
Lockergestein: aendert sich dessen Vorgabe einmal, bleibt der Boden, wie er
war. Gleiche Pakete teilen sich einen Boden. Einen Boden bekommt nur ein
Projekt, das einen braucht; seine Kennung liegt ueber jeder, die das
Projekt je vergeben hat, und die Zaehlung steigt mit. Die Sandboxen gehen
mit wie jeder Eintrag. Je Eintrag sagt ein Satz, was gewaehlt ist.

NICHTS VOM MODELL VON HEUTE:
Die Zahlen des Lockergesteins und die Vorgaben der Apps stehen hier, wie
sie am 2026-12-18 galten: aendert sich eine spaeter, braucht es einen
neuen Uebergang, und dieser schreibt weiter, was er schrieb.
"""

from __future__ import annotations

import re
from typing import Any, Dict, Iterable, List, Mapping, Optional, Tuple

from opencivil.core.sprache import T, aufgezaehlt, beschriftung, verbunden
from opencivil.projekt.meldung import benannter_ort

#: Die Zahlen eines Bodens, in der Folge seiner Kennwerte.
KENNWERTE = ("gamma", "gamma_g", "phi_k", "c_k", "s_u", "M_E", "M_E_strich", "E_s")

#: Das Lockergestein am 2026-12-18, unter dem Schluessel seiner festen Sorte, wie er in der
#: Datei steht.
_FESTE_SORTE: Dict[str, Dict[str, float]] = {"Lockergestein": {
    "gamma": 20.0, "gamma_g": 21.0, "phi_k": 30.0, "c_k": 0.0, "s_u": 0.0,
    "M_E": 30.0, "M_E_strich": 90.0, "E_s": 30.0,
}}
_SORTE = next(iter(_FESTE_SORTE))

#: Die Zahlen des Lockergesteins am 2026-12-18: wer genau diese hat, waehlt seine feste Sorte.
LOCKERGESTEIN: Dict[str, float] = _FESTE_SORTE[_SORTE]

#: Je App, welche Zahlen des Bodens ihre Eintraege oder Schichten bis 2026-12-18 hatten, mit
#: ihrer Vorgabe von damals -- wo die Datei ein Feld nicht hat, gilt sie.
VORGABEN: Dict[str, Dict[str, float]] = {
    "grundbrueche": {"gamma": 21.0, "phi_k": 30.0, "c_k": 0.0, "s_u": 50.0},
    "setzungen": {"M_E": 20.0, "M_E_strich": 60.0},
    "pfaehle": {"gamma": 20.0, "phi_k": 30.0, "c_k": 0.0, "s_u": 50.0, "E_s": 30.0},
    "boeschungen": {"gamma": 20.0, "gamma_g": 21.0, "phi_k": 30.0, "c_k": 0.0, "s_u": 50.0},
}

#: Wie eine Zahl der alten Felder im Satz steht: ihr Zeichen und ihre Einheit.
_ZEICHEN = {"gamma": ("γ", " kN/m³"), "phi_k": ("φ'_k", "°"), "c_k": ("c'_k", " kPa"),
            "s_u": ("s_u,k", " kPa")}

#: Wohin die alten Felder gehen: in den Boden, den das Feld ``boden`` nennt -- je Wert
#: ``None``, denn gleiche Pakete teilen sich einen; die Saetze sagen es.
VERBLEIB = (
    (r"\.grundbrueche\[\d+\]\.(gamma|phi_k|c_k|s_u)$", None),
    (r"\.setzungen\[\d+\]\.schichten\[\d+\]\.(M_E|M_E_strich)$", None),
    (r"\.pfaehle\[\d+\]\.schichten\[\d+\]\.(gamma|phi_k|c_k|s_u|E_s)$", None),
    (r"\.boeschungen\[\d+\]\.(schichten\[\d+\]|hang)\.(gamma|gamma_g|phi_k|c_k|s_u)$", None),
)

#: Die Woerter der Apps im Satz: «Grundbruch 'G1'».
_ARTEN = {"grundbrueche": T("Grundbruch"), "setzungen": T("Setzung"), "pfaehle": T("Pfahl"),
          "boeschungen": T("Böschung")}

#: Die Vorsilbe der Kennung eines Bodens und der Anfang des Namens eines eigenen.
_VORSILBE, _EIGENE = "bo", "BO"


def boden_als_material(roh: Any) -> Tuple[Any, List[str]]:
    """
    Der Uebergang 3 → 4 (2026-12-18), siehe Dateikopf: je Projekt die
    Boeden, die seine Eintraege brauchen, und je Eintrag ein Satz.
    """
    if not isinstance(roh, Mapping):
        return roh, []
    saetze: List[str] = []
    projekte = [_projekt(p, saetze) if isinstance(p, Mapping) else p
                for p in roh.get("projekte", [])]
    return {**roh, "projekte": projekte}, saetze


class _Boeden:
    """Die Boeden, die ein Projekt im Uebergang bekommt -- je Paket einer, gleiche teilen ihn."""

    def __init__(self, projekt: Mapping[str, Any]) -> None:
        self.materialien: List[Any] = list(projekt.get("materialien", []))
        self.vergeben: Dict[str, Any] = dict(projekt.get("vergeben", {}))
        self.namen = {m.get("name") for m in self.materialien if isinstance(m, Mapping)}
        self.kennungen = [e.get("kennung") for wert in projekt.values() if isinstance(wert, list)
                          for e in wert if isinstance(e, Mapping)]
        self.je_paket: Dict[Tuple[float, ...], Tuple[str, str]] = {}

    def fuer(self, paket: Dict[str, float]) -> Tuple[str, str]:
        """Kennung und Name des Bodens mit den Zahlen ``paket`` -- neu, wo es noch keinen gibt."""
        schluessel = tuple(paket[k] for k in KENNWERTE)
        if schluessel not in self.je_paket:
            self.je_paket[schluessel] = self._anlegen(paket)
        return self.je_paket[schluessel]

    def _anlegen(self, paket: Dict[str, float]) -> Tuple[str, str]:
        """Ein neuer Boden: Kennung und Name im Satz -- das Lockergestein in der Sprache des Lesers."""
        n = max([_zahl(self.vergeben.get(_VORSILBE)),
                 *(int(k[len(_VORSILBE):]) for k in self.kennungen
                   if isinstance(k, str) and re.fullmatch(rf"{_VORSILBE}\d+", k))]) + 1
        kennung = f"{_VORSILBE}{n}"
        self.vergeben[_VORSILBE] = n
        self.kennungen.append(kennung)
        fest = paket == LOCKERGESTEIN and _SORTE not in self.namen
        name = _SORTE if fest else _freier_name(self.namen)
        self.namen.add(name)
        self.materialien.append({
            "kennung": kennung, "art": "boden", "sorte": _SORTE, "name": name,
            "eigenstaendig": not fest, "abweichungen": {} if fest else dict(paket),
            "ueberschreibungen": {}})
        return kennung, T("Lockergestein") if fest else name


def _zahl(wert: Any) -> int:
    """Eine Zaehlung, wie sie in der Datei steht -- 0, wo keine ist."""
    return wert if isinstance(wert, int) and not isinstance(wert, bool) else 0


def _freier_name(namen: Iterable[Optional[str]]) -> str:
    """«BO1», «BO2» …: der erste, den kein Material des Projekts traegt."""
    vergeben = set(namen)
    n = 1
    while f"{_EIGENE}{n}" in vergeben:
        n += 1
    return f"{_EIGENE}{n}"


def _projekt(projekt: Mapping[str, Any], saetze: List[str]) -> Dict[str, Any]:
    """Ein Projekt in der neuen Form: seine Eintraege mit Boden, die Boeden dazu."""
    boeden = _Boeden(projekt)
    neu = dict(projekt)
    for liste in ("grundbrueche", "setzungen", "pfaehle", "boeschungen"):
        eintraege = projekt.get(liste)
        if isinstance(eintraege, list):
            neu[liste] = [_eintrag(liste, e, boeden, saetze) if isinstance(e, Mapping) else e
                          for e in eintraege]
    if boeden.je_paket:
        neu["materialien"], neu["vergeben"] = boeden.materialien, boeden.vergeben
    return neu


def _eintrag(liste: str, eintrag: Mapping[str, Any], boeden: _Boeden,
             saetze: List[str]) -> Dict[str, Any]:
    """Ein Eintrag der App ``liste`` mit Boden -- beim Grundbruch er selbst, sonst seine Schichten."""
    wo = benannter_ort(_ARTEN[liste], eintrag)
    if liste == "grundbrueche":
        neu, name, paket = _mit_boden(liste, eintrag, boeden)
        werte = aufgezaehlt([f"{zeichen} = {paket[k]:g}{einheit}"
                             for k, (zeichen, einheit) in _ZEICHEN.items()])
        saetze.append(T("{wo}: statt {werte} ist jetzt der Boden «{boden}» mit diesen Werten "
                        "gewählt, unter dem Grundwasser mit γ_g = {gamma_g:g} kN/m³ wie bisher.",
                        wo=wo, werte=werte, boden=name, gamma_g=paket["gamma_g"]))
        return neu
    neu = dict(eintrag)
    teile: List[Tuple[str, str]] = []
    schichten = eintrag.get("schichten")
    if isinstance(schichten, list):
        neu["schichten"] = []
        for i, schicht in enumerate(schichten):
            if not isinstance(schicht, Mapping):
                neu["schichten"].append(schicht)
                continue
            gewaehlt, name, _ = _mit_boden(liste, schicht, boeden)
            neu["schichten"].append(gewaehlt)
            teile.append((_schichtname(liste, schicht, i), name))
    hang = None
    if liste == "boeschungen" and isinstance(eintrag.get("hang", {}), Mapping):
        neu["hang"], hang, _ = _mit_boden(liste, eintrag.get("hang", {}), boeden)
    if teile or hang is not None:
        saetze.append(_schichtsatz(liste, wo, teile, hang))
    return neu


def _paket(liste: str, roh: Mapping[str, Any]) -> Dict[str, float]:
    """
    Die acht Zahlen eines Eintrags oder einer Schicht der App ``liste`` --
    siehe Dateikopf. Eine Zahl, die keine ist, scheitert hier, und
    :func:`~opencivil.projekt.datenfassung.hochbringen` sagt es.
    """
    paket = dict(LOCKERGESTEIN)
    for k, vorgabe in VORGABEN[liste].items():
        wert = roh.get(k, vorgabe)
        if isinstance(wert, bool) or not isinstance(wert, (int, float)):
            raise TypeError(T("'{feld}' ist keine Zahl", feld=k))
        paket[k] = float(wert)
    if liste in ("grundbrueche", "pfaehle"):
        paket["gamma_g"] = paket["gamma"]
    return paket


def _mit_boden(liste: str, roh: Mapping[str, Any], boeden: _Boeden
               ) -> Tuple[Dict[str, Any], str, Dict[str, float]]:
    """
    ``roh`` ohne die alten Felder, mit ``boden`` an der Stelle des ersten --
    dazu der Name des Bodens und sein Paket.
    """
    paket = _paket(liste, roh)
    kennung, name = boeden.fuer(paket)
    alt = VORGABEN[liste]
    neu: Dict[str, Any] = {}
    for schluessel, wert in roh.items():
        if schluessel in alt:
            neu.setdefault("boden", kennung)
        else:
            neu[schluessel] = wert
    neu.setdefault("boden", kennung)
    return neu, name, paket


def _schichtname(liste: str, schicht: Mapping[str, Any], i: int) -> str:
    """Wie eine Schicht im Satz heisst: in der Böschung ihre Kennung, sonst «Schicht 1» mit ihrem Namen."""
    if liste == "boeschungen":
        kennung = schicht.get("kennung")
        return kennung if isinstance(kennung, str) and kennung else beschriftung(
            T("Schicht {nummer}", nummer=i + 1))
    name = schicht.get("name")
    return T("«{name}»", name=name) if isinstance(name, str) and name.strip() else beschriftung(
        T("Schicht {nummer}", nummer=i + 1))


def _schichtsatz(liste: str, wo: str, teile: List[Tuple[str, str]], hang: Optional[str]) -> str:
    """Der Satz eines Eintrags mit Schichten: welche Schichten welche Böden wählen."""
    namen = list(dict.fromkeys([name for _, name in teile] + ([hang] if hang else [])))
    boeden = aufgezaehlt([T("«{name}»", name=name) for name in namen])
    if not teile:
        return T("{wo}: der Hang wählt jetzt den Boden {boeden}, mit den bisherigen Werten.",
                 wo=wo, boeden=boeden)
    n, m = len(teile), len(namen)
    if liste == "boeschungen":
        return T("{wo}: {n:die Schicht|die Schichten} {schichten} und der Hang wählen jetzt "
                 "{m:den Boden|die Böden} {boeden}, mit den bisherigen Werten.", wo=wo, n=n,
                 schichten=verbunden([schicht for schicht, _ in teile], ", "), m=m, boeden=boeden)
    schichten = aufgezaehlt([schicht for schicht, _ in teile])
    if liste == "pfaehle":
        return T("{wo}: {n:die Schicht|die Schichten} {schichten} {n:wählt|wählen} jetzt "
                 "{m:den Boden|die Böden} {boeden}, mit den bisherigen Werten und unter dem "
                 "Grundwasser mit γ_g = γ wie bisher.",
                 wo=wo, n=n, schichten=schichten, m=m, boeden=boeden)
    return T("{wo}: {n:die Schicht|die Schichten} {schichten} {n:wählt|wählen} jetzt "
             "{m:den Boden|die Böden} {boeden}, mit den bisherigen Werten.",
             wo=wo, n=n, schichten=schichten, m=m, boeden=boeden)
