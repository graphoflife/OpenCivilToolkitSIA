"""
opencivil/programm/freigaben.py -- welche Freigaben es auf GitHub gibt, und eine laden.

VERANTWORTUNG:
Fragt GitHub nach den Freigaben des Werkzeugs (:func:`freigaben`) und laedt
eine Datei daraus (:func:`laden`, :func:`text`). Mehr geht nicht an GitHub:
keine Projektdaten, kein Name -- nur die Frage nach den Freigaben, mit einem
Absender, der das Programm und seine Fassung nennt (:data:`ABSENDER`).
GitHub sieht dabei die IP-Adresse des Rechners.

WAS GITHUB SAGT, SIND DATEN:
Eine Freigabe zaehlt nur mit einer Marke wie ``v1.2.0``
(:func:`opencivil.fassung.aus_marke`), nicht als Entwurf und nicht als
Vorabfassung, und nur, wenn sie das Zip und seine Pruefsummen hat. Was sie
neu bringt, gilt nur in der strengen Form von ``fassungen/<Nummer>.md``,
über der Anleitung im Text der Freigabe
(:func:`opencivil.fassung.neu_der_freigabe`). Woher eine Datei kommt, sagt nicht
die Antwort von GitHub, sondern die :class:`Quelle`; eine Umleitung fuehrt
nie weg von https (:class:`_Umleitung`), und was groesser ist als erwartet,
bricht ab.

ZERTIFIKATE:
Das Python des Pakets kommt aus python-build-standalone. Es sucht die
Zertifikate, denen es traut, wo sie nicht jedes Linux ablegt; darum nimmt es
das Buendel des Systems dazu, von einem der ueblichen Orte (:data:`BUENDEL`).

Kein fremdes Paket: ``urllib``, ``ssl``, ``hashlib`` und ``json`` aus der
Standardbibliothek.
"""

from __future__ import annotations

import functools
import hashlib
import http.client
import json
import os
import socket
import ssl
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Any, BinaryIO, Dict, List, Optional, Tuple

from opencivil import fassung
from opencivil.core.sprache import Satz, T, satzanfang
from opencivil.programm import NAME
from opencivil.programm.paketordner import SUMMEN, ZIP


class FreigabeFehler(Exception):
    """GitHub antwortet nicht, wie es soll -- mit dem Satz, der sagt, was war."""


@dataclass(frozen=True)
class Freigabe:
    """
    Eine Freigabe: ihre Fassung, ihre Marke und was sie neu bringt, je
    Sprache in Sätzen (:func:`opencivil.fassung.neu_lesen`) -- leer, wo ihr
    Text es nicht sagt. Welche Sprache sie zeigt, wählt die Seite.
    """

    fassung: str
    marke: str
    neu: Dict[str, Tuple[str, ...]]


@dataclass(frozen=True)
class Quelle:
    """Wo die Freigaben stehen: ihre Liste, und unter welcher Adresse die Dateien je Marke liegen."""

    liste: str
    dateien: str

    def datei(self, marke: str, name: str) -> str:
        return f"{self.dateien}/{marke}/{name}"


#: Die Freigaben auf GitHub. Die Liste nennt die neuesten zuerst; dreissig reichen.
GITHUB = Quelle(
    liste=f"https://api.github.com/repos{urllib.parse.urlsplit(fassung.REPO).path}/releases"
          f"?per_page=30",
    dateien=f"{fassung.FREIGABEN}/download")

#: Wer fragt: das Programm und seine Fassung -- GitHub will einen Absender.
ABSENDER = f"{NAME}/{fassung.FASSUNG}"

#: Was an GitHub geht, in einem Satz -- die Seite sagt ihn beim Schalter «Updates».
DATENSCHUTZ = T("An GitHub geht nur die Frage nach den Fassungen, keine Projektdaten; GitHub "
                "sieht dabei die IP-Adresse dieses Rechners.")

#: So lange wartet das Programm auf jede Antwort, in Sekunden, und so gross darf die Liste sein.
WARTEN_S = 30.0
LISTE_BYTES = 2_000_000

#: Wo Linux das Buendel der Zertifikate ablegt: Debian und Ubuntu, Fedora und
#: RHEL, openSUSE, Alpine.
BUENDEL = ("/etc/ssl/certs/ca-certificates.crt", "/etc/pki/tls/certs/ca-bundle.crt",
           "/etc/ssl/ca-bundle.pem", "/etc/ssl/cert.pem")


def freigaben(quelle: Quelle = GITHUB) -> List[Freigabe]:
    """Die Freigaben, die es gibt, von der neuesten bis zur aeltesten -- je Fassung eine."""
    roh = _lesen(quelle.liste, LISTE_BYTES, "application/vnd.github+json", T("die Liste der Freigaben"))
    try:
        liste = json.loads(roh.decode("utf-8"))
    except ValueError:
        liste = None
    if not isinstance(liste, list):
        raise FreigabeFehler(T("GitHub antwortet nicht mit der Liste der Freigaben."))
    gefunden = {}
    for eintrag in liste:
        freigabe = _freigabe(eintrag)
        if freigabe is not None:
            gefunden.setdefault(freigabe.fassung, freigabe)
    return sorted(gefunden.values(), key=lambda f: fassung.zahlen(f.fassung), reverse=True)


def _freigabe(eintrag: Any) -> Optional[Freigabe]:
    """Ein Eintrag der Liste als :class:`Freigabe` -- ``None``, wo er keine ist, die zaehlt."""
    if not isinstance(eintrag, dict) or eintrag.get("draft") or eintrag.get("prerelease"):
        return None
    marke = eintrag.get("tag_name")
    try:
        nummer = fassung.aus_marke(marke) if isinstance(marke, str) else None
    except ValueError:
        return None
    dateien = eintrag.get("assets")
    namen = {d.get("name") for d in dateien if isinstance(d, dict)} if isinstance(dateien, list) else set()
    if nummer is None or not {ZIP, SUMMEN} <= namen:
        return None
    text = eintrag.get("body")
    try:
        neu = fassung.neu_der_freigabe(text) if isinstance(text, str) else {}
    except ValueError:
        neu = {}
    return Freigabe(nummer, marke, neu)


def laden(quelle: Quelle, marke: str, name: str, senke: BinaryIO, hoechstens: int) -> str:
    """
    Laedt die Datei ``name`` der Freigabe ``marke`` nach ``senke`` und gibt
    ihre SHA-256 zurueck. Ist sie groesser als ``hoechstens`` Bytes, bricht
    es ab.
    """
    was = T("«{name}»", name=name)
    summe = hashlib.sha256()
    groesse = 0
    with _oeffnen(quelle.datei(marke, name), "application/octet-stream", was) as antwort:
        try:
            while stueck := antwort.read(1 << 16):
                groesse += len(stueck)
                if groesse > hoechstens:
                    raise FreigabeFehler(T("{was} ist grösser als erwartet – mehr als "
                                           "{mb} MB.", was=satzanfang(was), mb=hoechstens // 1_000_000))
                summe.update(stueck)
                senke.write(stueck)
        except (OSError, http.client.HTTPException) as fehler:
            raise FreigabeFehler(T("{was} kam nicht ganz an – die Verbindung brach ab:"
                                   " {grund}.",
                                   was=satzanfang(was), grund=_grund(fehler))) from None
        _ganz(antwort, was)
    return summe.hexdigest()


def text(quelle: Quelle, marke: str, name: str, hoechstens: int) -> str:
    """Eine kleine Datei der Freigabe ``marke`` als Text, etwa die Pruefsummen."""
    was = T("«{name}»", name=name)
    try:
        return _lesen(quelle.datei(marke, name), hoechstens, "application/octet-stream",
                      was).decode("utf-8")
    except UnicodeDecodeError:
        raise FreigabeFehler(T("{was} ist kein Text.", was=satzanfang(was))) from None


def _lesen(adresse: str, hoechstens: int, art: str, was: str) -> bytes:
    """Hoechstens ``hoechstens`` Bytes von ``adresse``; ``was`` nennt sie in den Meldungen."""
    with _oeffnen(adresse, art, was) as antwort:
        try:
            roh = antwort.read(hoechstens + 1)
        except (OSError, http.client.HTTPException) as fehler:
            raise FreigabeFehler(T("{was} kam nicht ganz an – die Verbindung brach ab:"
                                   " {grund}.",
                                   was=satzanfang(was), grund=_grund(fehler))) from None
        if len(roh) > hoechstens:
            raise FreigabeFehler(T("{was} ist grösser als erwartet.",
                                   was=satzanfang(was)))
        _ganz(antwort, was)
    return roh


def _ganz(antwort: http.client.HTTPResponse, was: str) -> None:
    """
    Kam alles, was der Server angekuendigt hat? ``read`` sagt es nicht: bricht
    die Verbindung ab, gibt es still weniger zurueck.
    """
    if getattr(antwort, "length", None):
        raise FreigabeFehler(T("{was} kam nicht ganz an – die Verbindung brach ab.",
                               was=satzanfang(was)))


def _oeffnen(adresse: str, art: str, was: str):
    anfrage = urllib.request.Request(adresse, headers={"User-Agent": ABSENDER, "Accept": art})
    try:
        return _oeffner().open(anfrage, timeout=WARTEN_S)
    except urllib.error.HTTPError as fehler:
        fehler.close()
        if fehler.code in (403, 429):
            satz = T("GitHub nimmt von diesem Rechner gerade keine Fragen an – es sind höchstens "
                     "60 je Stunde. Später nochmals.")
        elif fehler.code == 404:
            satz = T("Bei GitHub fehlt {was}.", was=was)
        else:
            satz = T("{was} kam nicht: GitHub antwortet mit Fehler {code}.",
                     was=satzanfang(was), code=fehler.code)
        raise FreigabeFehler(satz) from None
    except (OSError, http.client.HTTPException) as fehler:
        raise FreigabeFehler(T("GitHub ist nicht erreichbar: {grund}.", grund=_grund(fehler))) from None


@functools.lru_cache(maxsize=None)
def _oeffner() -> urllib.request.OpenerDirector:
    """Einmal je Prozess: das Buendel der Zertifikate zu lesen kostet Zeit."""
    return urllib.request.build_opener(_Umleitung(), urllib.request.HTTPSHandler(context=_tls()))


def _tls() -> ssl.SSLContext:
    """Wie jede Verbindung prueft, mit wem sie spricht -- dazu das Buendel des Systems."""
    kontext = ssl.create_default_context()
    for buendel in BUENDEL:
        if os.path.isfile(buendel):
            try:
                kontext.load_verify_locations(cafile=buendel)
            except (OSError, ssl.SSLError):
                continue
            break
    return kontext


class _Umleitung(urllib.request.HTTPRedirectHandler):
    """Folgt einer Umleitung -- GitHub leitet jede Datei weiter --, aber nie weg von https."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if (urllib.parse.urlsplit(req.full_url).scheme == "https"
                and urllib.parse.urlsplit(newurl).scheme != "https"):
            fp.close()
            raise urllib.error.URLError(T("eine Umleitung weg von https, nach {newurl}",
                                          newurl=newurl))
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _grund(fehler: BaseException) -> str:
    """Was eine Verbindung abbrechen liess, kurz -- was oft vorkommt, auf Deutsch."""
    grund = getattr(fehler, "reason", None) or fehler
    if isinstance(grund, ssl.SSLCertVerificationError):
        return T("das Zertifikat liess sich nicht prüfen ({grund})", grund=grund.verify_message)
    if isinstance(grund, TimeoutError):
        return T("keine Antwort innert {s:.0f} s", s=WARTEN_S)
    if isinstance(grund, socket.gaierror):
        return T("kein Netz – der Name des Servers lässt sich nicht auflösen")
    if isinstance(grund, ConnectionRefusedError):
        return T("die Verbindung wurde abgewiesen")
    if isinstance(grund, ConnectionResetError):
        return T("die Verbindung brach ab")
    if isinstance(grund, Satz):        # die Umleitung weg von https
        return grund
    return str(grund) or type(grund).__name__
