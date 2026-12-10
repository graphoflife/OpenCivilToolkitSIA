"""
opencivil/programm/einrichtung.py -- das Programm im Menue und in Claude Desktop.

VERANTWORTUNG:
Was das Paket (``werkzeug/paket.py``) auf dem Rechner einrichtet, damit
man es findet: einen Eintrag im Menue der Programme -- wie er je System
aussieht, sagt :mod:`~opencivil.programm.menue` -- und den Zugang fuer
Claude Desktop. Beides nur auf Wunsch -- beim ersten Start fragt die Seite
einmal, in den Einstellungen schaltet man um (``web/js/einrichtung.js``) --
und nur aus dem Paket: nur dort gibt es Starter, auf die ein Eintrag zeigen
kann (:func:`~opencivil.programm.paketordner.paket`). Fuer Claude Code
nennt es die Zeile, die den Zugang eintraegt; dessen Einstellungen fasst
das Programm nicht an.

Was eingerichtet ist, steht in den Dateien selbst und nicht in einer Liste
daneben: ob das Programm im Menue steht, sagt dessen Eintrag, ob Claude es
kennt, die Einstellungen von Claude. Selbst merkt sich das Programm nur, ob
es beim ersten Start schon gefragt hat.

DIE EINSTELLUNGEN VON CLAUDE GEHOEREN DEM BENUTZER:
Das Programm aendert darin nur seinen Zugang -- «opencivil» unter
«mcpServers» -- und laesst alles andere stehen. Vor jeder Aenderung legt es
die Datei daneben (:func:`~opencivil.projekt.datei.beiseitelegen`), und die
neue behaelt ihre Rechte. Was es darin nicht lesen kann, aendert es nicht.

DER ZUGANG JE SYSTEM:
Unter Linux und macOS startet Claude den Starter ``opencivil-mcp`` des
Pakets. Unter Windows startet es das Python des Pakets mit seinen
Argumenten (:func:`~opencivil.programm.paketordner.aufruf`): einen Starter
``.cmd`` startete nicht jedes Programm ohne eine Konsole dazwischen.

UMGEZOGEN:
Liegt das Paket nicht mehr, wo es beim Einrichten lag, zeigen seine Eintraege
ins Leere: das Menue blendet seinen aus, Claude findet den Zugang nicht. Beim
Start zieht das Programm sie nach (:meth:`Einrichtung.nachziehen`) -- nur
seine eigenen, und nur, wo es ihr Paket nicht mehr gibt: ein zweites Paket,
das noch daliegt, behaelt sie.
"""

from __future__ import annotations

import json
import shlex
import subprocess
from dataclasses import dataclass, field
from pathlib import Path, PurePath
from typing import Any, Dict, List, Optional, Tuple

from opencivil.core.sprache import satzanfang
from opencivil.mcp.server import SERVER
from opencivil.programm import NAME, menue, merken, paketordner, pfade, system
from opencivil.programm.menue import Menue, paket_aus, verwaist
from opencivil.projekt.datei import DateiFehler, als_text, beiseitelegen, schreiben
from opencivil.web.dienst import Antwort
from opencivil.web.umschlag import fehlerdaten

#: Wie der Zugang in den Einstellungen von Claude heisst: wie er sich selbst.
ZUGANG = SERVER["name"]

#: Die Einstellungen von Claude Desktop, in ihrem Ordner.
CLAUDE_DATEI = "claude_desktop_config.json"

#: Was in der Klammer steht, wenn die Einstellungen von Claude beiseitegelegt werden.
VORHER = "vor OpenCivil"

#: Was ein Eintrag bei Claude braucht, damit es gilt.
NEU_STARTEN = "Claude Desktop ganz beenden und neu starten, damit es gilt."


def claude_datei(welches: str) -> Path:
    """
    Wo Claude Desktop auf dem System ``welches`` seine Einstellungen hat.
    Unter Windows hat Claude aus dem Microsoft Store einen eigenen Ordner
    unter ``%LOCALAPPDATA%\\Packages`` -- nach Vorgabe, nicht nachgeschlagen:
    gibt es ihn, gilt er.
    """
    if welches == system.WINDOWS:
        pakete = pfade.aus_umgebung("LOCALAPPDATA", "AppData/Local") / "Packages"
        for ordner in sorted(pakete.glob("Claude_*")) if pakete.is_dir() else ():
            if (ordner / "LocalCache" / "Roaming" / "Claude").is_dir():
                return ordner / "LocalCache" / "Roaming" / "Claude" / CLAUDE_DATEI
        return pfade.aus_umgebung("APPDATA", "AppData/Roaming") / "Claude" / CLAUDE_DATEI
    if welches == system.MAC:
        return Path.home() / "Library" / "Application Support" / "Claude" / CLAUDE_DATEI
    return pfade.aus_umgebung("XDG_CONFIG_HOME", ".config") / "Claude" / CLAUDE_DATEI


def zugang_fuer(paket: PurePath, welches: str) -> Dict[str, Any]:
    """Wie Claude den Zugang des Pakets in ``paket`` startet (Dateikopf, «Der Zugang je System»)."""
    if welches == system.WINDOWS:
        befehl, *argumente = paketordner.aufruf(paket, "opencivil.mcp",
                                                paketordner.PYTHON[system.WINDOWS])
        return {"command": befehl, "args": argumente}
    return {"command": str(paket / paketordner.MCP_STARTER)}


def claude_code_zeile(paket: PurePath, welches: str) -> str:
    """Die Zeile, die den Zugang in Claude Code eintraegt -- fuer alle Projekte, in einem Terminal des Systems."""
    zugang = zugang_fuer(paket, welches)
    befehl = [zugang["command"], *zugang.get("args", [])]
    gesetzt = subprocess.list2cmdline(befehl) if welches == system.WINDOWS else shlex.join(befehl)
    return f"claude mcp add --scope user {ZUGANG} -- {gesetzt}"


@dataclass
class Einrichtung:
    """
    Was das Paket in ``paket`` auf dem System ``welches`` einrichtet, und wo:
    den Eintrag im Menue (``menue``), den Zugang in den Einstellungen von
    Claude Desktop (``claude``), und wo es sich merkt, ob es gefragt hat
    (``einstellungen``). Die Orte des Systems gibt :meth:`fuer`; ein Test
    nimmt leere Ordner.
    """

    paket: Path
    menue: Menue
    claude: Path
    einstellungen: Path
    welches: str = system.LINUX
    #: Was :meth:`nachziehen` beim Start nachgezogen hat, bis die Seite es gezeigt hat.
    nachgezogen: List[str] = field(default_factory=list)

    @classmethod
    def fuer(cls, paket: Path) -> "Einrichtung":
        welches = system.welches()
        return cls(paket, menue=menue.fuer(welches), claude=claude_datei(welches),
                   einstellungen=pfade.einstellungen() / pfade.EINSTELLUNGEN, welches=welches)

    def _zugang_paket(self, zugang: Any) -> Optional[Path]:
        """Das Paket, dessen Zugang ``zugang`` startet -- ``None``, wo er von keinem ist."""
        befehl = _befehl(zugang)
        relativ = (paketordner.PYTHON[system.WINDOWS] if self.welches == system.WINDOWS
                   else paketordner.MCP_STARTER)
        return paket_aus(type(self.paket)(befehl), relativ) if befehl else None

    def _zugang(self) -> Dict[str, Any]:
        return zugang_fuer(self.paket, self.welches)

    # -- Wege des Programms ---------------------------------------------------

    def zeigen(self, _rumpf: Any = None) -> Antwort:
        """Was eingerichtet ist, je Eintrag in einem Satz (:meth:`stand`)."""
        return Antwort(self.stand())

    def aendern(self, rumpf: Any) -> Antwort:
        """
        Traegt ein oder aus -- ``{"menue": true}``, ``{"claude": false}`` --
        oder haelt fest, dass die Seite beim Start gefragt und gezeigt hat,
        was nachgezogen ist (``{"gezeigt": true}``). Die Antwort ist der neue
        Stand, dazu in ``meldung``, was geschehen ist.
        """
        taten = {"menue": self._menue, "claude": self._claude, "gezeigt": self._gezeigt}
        was, an = next(iter(rumpf.items())) if isinstance(rumpf, dict) and len(rumpf) == 1 else ("", 0)
        if was not in taten or not isinstance(an, bool):
            return Antwort(fehlerdaten("Erwartet ist eines von «menue», «claude» und «gezeigt», "
                                       "mit true oder false."), 400)
        try:
            meldung = taten[was](an)
        except DateiFehler as fehler:
            return Antwort(fehlerdaten(str(fehler)), 409)
        return Antwort({**self.stand(), "meldung": meldung})

    def stand(self) -> Dict[str, Any]:
        """
        Wo das Paket liegt, ob die Seite schon gefragt hat, wie jeder Eintrag
        steht (:func:`_stand`), die Zeile fuer Claude Code und was beim Start
        nachgezogen ist.
        """
        return {
            "paket": str(self.paket),
            "gefragt": merken.lesen(self.einstellungen).get("gefragt") is True,
            "menue": self._menue_stand(),
            "claude": self._claude_stand(),
            "claude_code": claude_code_zeile(self.paket, self.welches),
            "nachgezogen": list(self.nachgezogen),
        }

    # -- Beim Start ----------------------------------------------------------

    def nachziehen(self) -> List[str]:
        """
        Zieht die Eintraege eines umgezogenen Pakets hierher nach (Dateikopf,
        «Umgezogen»). Gibt in Saetzen zurueck, was es nachgezogen hat, und
        haelt sie fuer die Seite fest (:attr:`nachgezogen`).
        """
        saetze = []
        ziel = self.menue.ziel()
        if ziel is not None and ziel != self.paket and verwaist(ziel):
            try:
                self.menue.schreiben(self.paket)
            except DateiFehler as fehler:
                saetze.append(f"Der Eintrag {self.menue.wo} zeigt noch auf {ziel}: {fehler}")
            else:
                saetze.append(f"Der Eintrag {self.menue.wo} zeigt jetzt hierher; das Programm "
                              f"lag vorher in {ziel}.")
        try:
            roh, einstellungen = self._claude_lesen()
        except DateiFehler:
            roh, einstellungen = None, {}
        zugang = einstellungen.get("mcpServers", {}).get(ZUGANG)
        ziel = self._zugang_paket(zugang)
        if ziel is not None and ziel != self.paket and verwaist(ziel):
            # Nur wie er startet: was der Benutzer dazugeschrieben hat, etwa «env», bleibt.
            einstellungen["mcpServers"][ZUGANG] = {**zugang, **self._zugang()}
            try:
                self._claude_schreiben(roh, einstellungen)
            except DateiFehler as fehler:
                saetze.append(f"Der Zugang für Claude Desktop zeigt noch auf {ziel}: {fehler}")
            else:
                saetze.append(f"Der Zugang für Claude Desktop zeigt jetzt hierher; das Programm "
                              f"lag vorher in {ziel}. {NEU_STARTEN}")
        self.nachgezogen = saetze
        return saetze

    def _gezeigt(self, gezeigt: bool) -> str:
        """Ob die Seite beim Start gefragt hat -- dann fragt sie nicht wieder, und das Nachgezogene ist gesagt."""
        merken.ergaenzen(self.einstellungen, gefragt=gezeigt)
        if gezeigt:
            self.nachgezogen = []
        return ""

    # -- Das Menue -----------------------------------------------------------

    def _menue_stand(self) -> Dict[str, Any]:
        wo = self.menue.wo
        beschriftung = {"titel": self.menue.titel, "wahl": f"Das Programm {wo} eintragen"}
        ziel = self.menue.ziel()
        if ziel == self.paket:
            return _stand(True, f"«{NAME}» steht {wo}.", **beschriftung)
        if ziel is None:
            return _stand(False, f"Nicht {wo}.", **beschriftung)
        return _stand(False, f"{satzanfang(wo)} steht das Programm aus {ziel}; «ja» lässt den "
                             f"Eintrag hierher zeigen.", **beschriftung)

    def _menue(self, an: bool) -> str:
        if an:
            self.menue.schreiben(self.paket)
            return f"Eingetragen in {self.menue.datei}."
        if self.menue.ziel() != self.paket:
            return (f"{satzanfang(self.menue.wo)} steht dieses Programm nicht – der Eintrag "
                    f"bleibt, wie er ist.")
        self.menue.loeschen()
        return f"Ausgetragen: {self.menue.datei} ist gelöscht."

    # -- Claude Desktop ------------------------------------------------------

    def _claude_lesen(self) -> Tuple[Optional[bytes], Dict[str, Any]]:
        """
        Die Einstellungen von Claude Desktop, wie sie dastehen und gelesen --
        ``(None, {})``, wo es die Datei noch nicht gibt. Wo das Programm sie
        nicht aendern darf, sagt es ein :class:`DateiFehler`.
        """
        if not self.claude.parent.is_dir():
            raise DateiFehler("Claude Desktop ist auf diesem Rechner nicht eingerichtet.")
        try:
            roh = self.claude.read_bytes()
        except FileNotFoundError:
            return None, {}
        except OSError as fehler:
            raise DateiFehler(f"{self.claude} lässt sich nicht lesen: {fehler.strerror}.") from None
        try:
            einstellungen = json.loads(roh.decode("utf-8"))
        except ValueError:          # auch kein UTF-8
            einstellungen = None
        if (not isinstance(einstellungen, dict)
                or not isinstance(einstellungen.get("mcpServers", {}), dict)):
            raise DateiFehler(f"In {self.claude} steht nicht, was Claude Desktop dort erwartet – "
                              f"das Programm ändert die Datei nicht.")
        return roh, einstellungen

    def _claude_schreiben(self, roh: Optional[bytes], einstellungen: Dict[str, Any]) -> Optional[Path]:
        """Schreibt die Einstellungen von Claude, die alte Datei vorher daneben -- gibt die Sicherung zurueck."""
        sicherung = None if roh is None else beiseitelegen(self.claude, roh, VORHER)
        schreiben(self.claude, als_text(einstellungen))
        return sicherung

    def _claude_stand(self) -> Dict[str, Any]:
        beschriftung = {"titel": "Mit Claude Desktop",
                        "wahl": "Claude Desktop mit dem Programm rechnen lassen, über MCP"}
        if not self.claude.parent.is_dir():
            return _stand(False, "Claude Desktop ist auf diesem Rechner nicht eingerichtet.",
                          geht=False, **beschriftung)
        try:
            _, einstellungen = self._claude_lesen()
        except DateiFehler as fehler:
            return _stand(False, str(fehler), geht=False, falsch=True, **beschriftung)
        zugang = einstellungen.get("mcpServers", {}).get(ZUGANG)
        if self._zugang_paket(zugang) == self.paket:
            return _stand(True, "Claude Desktop rechnet mit dem Programm, auch wenn kein "
                                "Fenster offen ist.", **beschriftung)
        if zugang is None:
            return _stand(False, "Claude Desktop kennt das Programm nicht.", **beschriftung)
        return _stand(False, f"In Claude Desktop heisst schon ein Zugang «{ZUGANG}»: "
                             f"{_zeile(zugang)}. «ja» lässt ihn hierher zeigen.", **beschriftung)

    def _claude(self, an: bool) -> str:
        roh, einstellungen = self._claude_lesen()
        zugaenge = einstellungen.setdefault("mcpServers", {})
        if an:
            zugaenge[ZUGANG] = self._zugang()
        elif self._zugang_paket(zugaenge.get(ZUGANG)) == self.paket:
            del zugaenge[ZUGANG]
        else:
            return "Claude Desktop kennt dieses Programm nicht – die Einstellungen bleiben, wie sie sind."
        sicherung = self._claude_schreiben(roh, einstellungen)
        vorher = (f" Die Einstellungen von vorher liegen in «{sicherung.name}»."
                  if sicherung else "")
        return f"{'Eingetragen' if an else 'Ausgetragen'}.{vorher} {NEU_STARTEN}"


def _stand(an: bool, satz: str, *, titel: str, wahl: str, geht: bool = True,
           falsch: bool = False) -> Dict[str, Any]:
    """
    Wie ein Eintrag steht: ob er auf dieses Programm zeigt, ob er sich
    umschalten laesst, ein Satz dazu, und ob der Satz sagt, dass etwas falsch
    ist -- dann zeigt ihn die Seite rot. Dazu, wie der Schalter heisst und
    was er waehlt.
    """
    return {"an": an, "geht": geht, "satz": satz, "falsch": falsch, "titel": titel, "wahl": wahl}


# ===========================================================================
# Ein Zugang in den Einstellungen von Claude
# ===========================================================================


def _befehl(zugang: Any) -> Optional[str]:
    """Das Programm, das ein Zugang startet -- ``None``, wo keines dasteht."""
    befehl = zugang.get("command") if isinstance(zugang, dict) else None
    return befehl if isinstance(befehl, str) else None


def _zeile(zugang: Any) -> str:
    """Ein Zugang, wie er in einem Terminal stuende: das Programm mit seinen Argumenten."""
    argumente = zugang.get("args") if isinstance(zugang, dict) else None
    if _befehl(zugang) is None or not isinstance(argumente, (list, type(None))):
        return json.dumps(zugang, ensure_ascii=False)
    return shlex.join([_befehl(zugang), *(str(a) for a in argumente or ())])
