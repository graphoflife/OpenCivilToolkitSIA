"""
opencivil/programm/einrichtung.py -- das Programm im Menue und in Claude Desktop.

VERANTWORTUNG:
Was das Paket fuer Linux (``werkzeug/paket.py``) auf dem Rechner einrichtet,
damit man es findet: einen Eintrag im Menue der Programme und den Zugang fuer
Claude Desktop. Beides nur auf Wunsch -- beim ersten Start fragt die Seite
einmal, in den Einstellungen schaltet man um (``web/js/einrichtung.js``) --
und nur aus dem Paket: nur dort gibt es Starter, auf die ein Eintrag zeigen
kann (:func:`paket`). Fuer Claude Code nennt es die Zeile, die den Zugang
eintraegt; dessen Einstellungen fasst das Programm nicht an.

Was eingerichtet ist, steht in den Dateien selbst und nicht in einer Liste
daneben: ob das Programm im Menue steht, sagt dessen Datei, ob Claude es
kennt, die Einstellungen von Claude. Selbst merkt sich das Programm nur, ob
es beim ersten Start schon gefragt hat.

DIE EINSTELLUNGEN VON CLAUDE GEHOEREN DEM BENUTZER:
Das Programm aendert darin nur seinen Zugang -- «opencivil» unter
«mcpServers» -- und laesst alles andere stehen. Vor jeder Aenderung legt es
die Datei daneben (:func:`~opencivil.projekt.datei.beiseitelegen`), und die
neue behaelt ihre Rechte. Was es darin nicht lesen kann, aendert es nicht.

UMGEZOGEN:
Liegt das Paket nicht mehr, wo es beim Einrichten lag, zeigen seine Eintraege
ins Leere: das Menue blendet seinen aus, Claude findet den Zugang nicht. Beim
Start zieht das Programm sie nach (:meth:`Einrichtung.nachziehen`) -- nur
seine eigenen, und nur, wo es ihr Ziel nicht mehr gibt: ein zweites Paket,
das noch daliegt, behaelt sie.
"""

from __future__ import annotations

import json
import re
import shlex
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from opencivil.mcp.server import SERVER
from opencivil.programm import NAME, pfade
from opencivil.projekt.datei import DateiFehler, beiseitelegen, schreiben
from opencivil.web.dienst import Antwort
from opencivil.web.umschlag import fehlerdaten

#: Die beiden Starter des Pakets und der Ordner des Programms daneben -- so
#: legt ``werkzeug/paket.py`` sie an.
STARTER = "OpenCivil"
MCP_STARTER = "opencivil-mcp"
PROGRAMM = "programm"

#: Die Datei des Eintrags im Menue, unter ``$XDG_DATA_HOME/applications``: mit
#: der Adresse des Repos davor, wie die Desktop Entry Specification es
#: empfiehlt -- so heisst keine andere.
MENUEDATEI = "io.github.graphoflife.OpenCivilToolkitSIA.desktop"

#: Wie der Zugang in den Einstellungen von Claude heisst: wie er sich selbst.
ZUGANG = SERVER["name"]


def claude_code_zeile(mcp: str) -> str:
    """Die Zeile, die den Zugang ``mcp`` in Claude Code eintraegt -- fuer alle Projekte."""
    return f"claude mcp add --scope user {ZUGANG} -- {shlex.quote(mcp)}"


#: Was in der Klammer steht, wenn die Einstellungen von Claude beiseitegelegt werden.
VORHER = "vor OpenCivil"

#: Was ein Eintrag bei Claude braucht, damit es gilt.
NEU_STARTEN = "Claude Desktop ganz beenden und neu starten, damit es gilt."


def paket(code: Path = Path(__file__).resolve().parents[2]) -> Optional[Path]:
    """
    Der Ordner des Pakets, aus dem das Programm laeuft -- ``None`` aus dem
    Quellcode. Im Paket liegt der Code (``code``, der Ordner mit
    ``opencivil``) im Ordner :data:`PROGRAMM`, daneben die beiden Starter.
    """
    ordner = code.parent
    if code.name == PROGRAMM and all((ordner / s).is_file() for s in (STARTER, MCP_STARTER)):
        return ordner
    return None


@dataclass
class Einrichtung:
    """
    Was das Paket in ``paket`` einrichtet, und wo: den Eintrag im Menue
    (``menue``), den Zugang in den Einstellungen von Claude Desktop
    (``claude``), und wo es sich merkt, ob es gefragt hat
    (``einstellungen``). Die Orte nach XDG gibt :meth:`fuer`; ein Test nimmt
    leere Ordner.
    """

    paket: Path
    menue: Path
    claude: Path
    einstellungen: Path
    #: Was :meth:`nachziehen` beim Start nachgezogen hat, bis die Seite es gezeigt hat.
    nachgezogen: List[str] = field(default_factory=list)

    @classmethod
    def fuer(cls, paket: Path) -> "Einrichtung":
        return cls(paket,
                   menue=pfade.xdg("XDG_DATA_HOME", ".local/share") / "applications" / MENUEDATEI,
                   claude=(pfade.xdg("XDG_CONFIG_HOME", ".config") / "Claude"
                           / "claude_desktop_config.json"),
                   einstellungen=pfade.einstellungen() / "einstellungen.json")

    @property
    def starter(self) -> str:
        return str(self.paket / STARTER)

    @property
    def mcp(self) -> str:
        return str(self.paket / MCP_STARTER)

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
            "gefragt": self._gemerkt().get("gefragt") is True,
            "menue": self._menue_stand(),
            "claude": self._claude_stand(),
            "claude_code": claude_code_zeile(self.mcp),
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
        ziel = self._menue_ziel()
        if ziel is not None and ziel != self.starter and _verwaist(ziel, STARTER):
            try:
                schreiben(self.menue, _desktop(self.paket))
            except DateiFehler as fehler:
                saetze.append(f"Der Eintrag im Menü zeigt noch auf {ziel}: {fehler}")
            else:
                saetze.append(f"Der Eintrag im Menü zeigt jetzt hierher; das Programm lag "
                              f"vorher in {Path(ziel).parent}.")
        try:
            roh, einstellungen = self._claude_lesen()
        except DateiFehler:
            roh, einstellungen = None, {}
        zugang = einstellungen.get("mcpServers", {}).get(ZUGANG)
        ziel = _befehl(zugang)
        if ziel is not None and ziel != self.mcp and _verwaist(ziel, MCP_STARTER):
            # Nur den Befehl: was der Benutzer dazugeschrieben hat, etwa «env», bleibt.
            einstellungen["mcpServers"][ZUGANG] = {**zugang, "command": self.mcp}
            try:
                self._claude_schreiben(roh, einstellungen)
            except DateiFehler as fehler:
                saetze.append(f"Der Zugang für Claude Desktop zeigt noch auf {ziel}: {fehler}")
            else:
                saetze.append(f"Der Zugang für Claude Desktop zeigt jetzt hierher; das Programm "
                              f"lag vorher in {Path(ziel).parent}. {NEU_STARTEN}")
        self.nachgezogen = saetze
        return saetze

    def _gemerkt(self) -> Dict[str, Any]:
        """Was sich das Programm gemerkt hat -- leer, wo nichts oder nichts Lesbares dasteht."""
        try:
            gemerkt = json.loads(self.einstellungen.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}
        return gemerkt if isinstance(gemerkt, dict) else {}

    def _gezeigt(self, gezeigt: bool) -> str:
        """Ob die Seite beim Start gefragt hat -- dann fragt sie nicht wieder, und das Nachgezogene ist gesagt."""
        schreiben(self.einstellungen, _json({**self._gemerkt(), "gefragt": gezeigt}))
        if gezeigt:
            self.nachgezogen = []
        return ""

    # -- Das Menue -----------------------------------------------------------

    def _menue_ziel(self) -> Optional[str]:
        """Der Starter, auf den der Eintrag im Menue zeigt -- ``None`` ohne Eintrag."""
        try:
            text = self.menue.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return None
        treffer = re.search(r"^TryExec=(.*)$", text, re.MULTILINE)
        return _desktop_lesen(treffer.group(1)) if treffer else None

    def _menue_stand(self) -> Dict[str, Any]:
        ziel = self._menue_ziel()
        if ziel == self.starter:
            return _stand(True, f"«{NAME}» steht im Menü der Programme.")
        if ziel is None:
            return _stand(False, "Nicht im Menü der Programme.")
        return _stand(False, f"Im Menü steht das Programm aus {Path(ziel).parent}; «ja» "
                             f"lässt den Eintrag hierher zeigen.")

    def _menue(self, an: bool) -> str:
        if an:
            schreiben(self.menue, _desktop(self.paket))
            return f"Eingetragen in {self.menue}."
        if self._menue_ziel() != self.starter:
            return "Im Menü steht dieses Programm nicht – der Eintrag bleibt, wie er ist."
        try:
            self.menue.unlink(missing_ok=True)
        except OSError as fehler:
            raise DateiFehler(f"{self.menue} lässt sich nicht löschen: {fehler.strerror}.") from None
        return f"Ausgetragen: {self.menue} ist gelöscht."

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
        schreiben(self.claude, _json(einstellungen))
        return sicherung

    def _claude_stand(self) -> Dict[str, Any]:
        if not self.claude.parent.is_dir():
            return _stand(False, "Claude Desktop ist auf diesem Rechner nicht eingerichtet.",
                          geht=False)
        try:
            _, einstellungen = self._claude_lesen()
        except DateiFehler as fehler:
            return _stand(False, str(fehler), geht=False, falsch=True)
        zugang = einstellungen.get("mcpServers", {}).get(ZUGANG)
        if _befehl(zugang) == self.mcp:
            return _stand(True, "Claude Desktop rechnet mit dem Programm, auch wenn kein "
                                "Fenster offen ist.")
        if zugang is None:
            return _stand(False, "Claude Desktop kennt das Programm nicht.")
        return _stand(False, f"In Claude Desktop heisst schon ein Zugang «{ZUGANG}»: "
                             f"{_zeile(zugang)}. «ja» lässt ihn hierher zeigen.")

    def _claude(self, an: bool) -> str:
        roh, einstellungen = self._claude_lesen()
        zugaenge = einstellungen.setdefault("mcpServers", {})
        if an:
            zugaenge[ZUGANG] = {"command": self.mcp}
        elif _befehl(zugaenge.get(ZUGANG)) == self.mcp:
            del zugaenge[ZUGANG]
        else:
            return "Claude Desktop kennt dieses Programm nicht – die Einstellungen bleiben, wie sie sind."
        sicherung = self._claude_schreiben(roh, einstellungen)
        vorher = (f" Die Einstellungen von vorher liegen in «{sicherung.name}»."
                  if sicherung else "")
        return f"{'Eingetragen' if an else 'Ausgetragen'}.{vorher} {NEU_STARTEN}"


def _stand(an: bool, satz: str, *, geht: bool = True, falsch: bool = False) -> Dict[str, Any]:
    """
    Wie ein Eintrag steht: ob er auf dieses Programm zeigt, ob er sich
    umschalten laesst, ein Satz dazu, und ob der Satz sagt, dass etwas falsch
    ist -- dann zeigt ihn die Seite rot.
    """
    return {"an": an, "geht": geht, "satz": satz, "falsch": falsch}


def _verwaist(ziel: str, name: str) -> bool:
    """Ob ``ziel`` der Starter ``name`` eines Pakets ist, das es dort nicht mehr gibt."""
    pfad = Path(ziel)
    return pfad.is_absolute() and pfad.name == name and not pfad.exists()


def _json(daten: Dict[str, Any]) -> str:
    return json.dumps(daten, indent=2, ensure_ascii=False) + "\n"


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


# ===========================================================================
# Der Eintrag im Menue: eine .desktop-Datei
# ===========================================================================


def _desktop(paket: Path) -> str:
    """
    Der Eintrag im Menue fuer das Paket in ``paket``, nach der Desktop Entry
    Specification 1.5. Aus dem Menue startet das Programm ohne Terminal: was
    es meldet, kommt darum in sein Protokoll (``--protokoll``). Mit
    ``TryExec`` blendet das Menue den Eintrag aus, sobald der Starter nicht
    mehr dort liegt.
    """
    starter = paket / STARTER
    zeilen = {
        "Type": "Application",
        "Version": "1.5",
        "Name": NAME,
        "GenericName": "Tragwerksnachweise nach SIA",
        "Comment": "Bemessung nach SIA 262 und SIA 267, jede Rechnung mit ihrer Herleitung",
        "Exec": f"{_desktop_befehl(starter)} --protokoll",
        "TryExec": _desktop_wert(str(starter)),
        "Icon": _desktop_wert(str(paket / PROGRAMM / "web" / "favicon.svg")),
        "Terminal": "false",
        "StartupNotify": "false",
        "Categories": "Science;Engineering;",
        "Keywords": "SIA;Statik;Bemessung;Stahlbeton;Geotechnik;",
    }
    return "[Desktop Entry]\n" + "".join(f"{k}={v}\n" for k, v in zeilen.items())


def _desktop_wert(text: str) -> str:
    """Ein Wert der Art «string»: Rueckstrich, Zeilenwechsel und Tabulator mit Escape."""
    return text.translate({ord("\\"): "\\\\", ord("\n"): "\\n", ord("\t"): "\\t", ord("\r"): "\\r"})


def _desktop_lesen(wert: str) -> str:
    """Ein Wert der Art «string», wie er war (:func:`_desktop_wert`)."""
    escapes = {"s": " ", "n": "\n", "t": "\t", "r": "\r"}
    return re.sub(r"\\(.)", lambda t: escapes.get(t.group(1), t.group(1)), wert)


def _desktop_befehl(pfad: Path) -> str:
    """
    Ein Programm fuer «Exec»: in Anfuehrungszeichen, darin «"», «`», «$» und
    der Rueckstrich mit einem Rueckstrich davor, darueber die Escapes von
    :func:`_desktop_wert`, und «%» doppelt. Ein Pfad mit Leerzeichen,
    Anfuehrungszeichen oder Prozent startet so, wie er ist.
    """
    gequotet = '"' + re.sub(r'(["`$\\])', r"\\\1", str(pfad)) + '"'
    return _desktop_wert(gequotet).replace("%", "%%")
