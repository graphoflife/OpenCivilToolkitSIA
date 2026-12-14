"""
opencivil/haftung.py -- wer das Werkzeug gemacht hat und was es nicht verspricht.

VERANTWORTUNG:
Der Haftungsausschluss steht hier und nur hier (Benutzer, 2026-11-27). Die
Brücke (:mod:`opencivil.web.bruecke`) schreibt ihn in ``web/index.html``: in
den Ladeschirm Urheber, Adresse und den kurzen Satz, nach ihm den ganzen
Text mit seiner Fassung -- für das Fenster beim ersten Öffnen und für
«Über» (``web/js/haftung.js``). So steht er da, bevor der Rechenkern
geladen ist. In den Bericht kommt er nicht (Benutzer, 2026-12-03): vom
2026-12-02 an schloss jeder Bericht mit Urheber und kurzem Satz, einen
Tag lang.

DIE FASSUNG:
Eine Marke über alles, was hier steht (:func:`fassung`). Wer «Verstanden»
drückt, bestätigt diese Fassung; ändert sich ein Wort, fragt die Seite neu.

DIE SPRACHEN:
Jeder Absatz ist eine Vorlage und steht übersetzt in den Tafeln der
Sprachen, mit dem Satz, dass der deutsche Text massgebend ist (Benutzer,
2026-12-12). Die Marke rechnet nur über den deutschen Text: eine andere
Übersetzung fragt nicht neu, ein anderes deutsches Wort schon. Der
Ladeschirm bleibt deutsch, auch der kurze Satz darin.

WAS ER VERMAG:
Kein Text schliesst jede Haftung aus: für Absicht und grobe Fahrlässigkeit
lässt sie sich nach Schweizer Recht nicht im Voraus wegbedingen (Art. 100
Abs. 1 OR); er deckt vor allem die leichte Fahrlässigkeit. Er wirkt am
besten, wenn man ihn vor dem Gebrauch sieht und bestätigt -- darum das
Fenster beim ersten Öffnen. Rechtsberatung ist das nicht: ob eine
Fachperson des Rechts ihn ansieht, entscheidet der Benutzer.

WAS MAN EINGIBT:
Der letzte Absatz sagt, dass Eingaben den eigenen Rechner nicht verlassen.
Geprüft am 2026-12-02 (``web/js/api.js``): die Seite fragt einmal, ob unter
``api/katalog`` ein Server antwortet, mit leerem Inhalt; antwortet keiner --
auf GitHub Pages nie --, rechnet Python im Browser. Projekte gehen nur an
einen Server, den man selbst mit ``start_ui.py`` gestartet hat. Das
Programm fragt GitHub nach neuen Fassungen (:mod:`opencivil.programm.freigaben`),
ohne etwas von dem, was man eingegeben hat: darum «nichts davon» (Benutzer,
2026-12-04). Ein Link auf die Seite des Werkzeugs bei GitHub, etwa «alle
Fassungen» in «Über», geht erst mit einem Klick auf, in einem neuen Fenster
und ohne zu sagen, von welcher Seite er kommt: auch er schickt nichts davon
(2026-12-05, mit der Fassung 1.0). Ändert sich das, muss der Absatz mit.
"""

from __future__ import annotations

import hashlib

from opencivil.core.sprache import T

#: Von wem das Werkzeug ist, und die Adresse dafür.
URHEBER = "Stefan Beeler"
EMAIL = "beelerst@pm.me"

#: Der kurze Satz: im Ladeschirm, unter Urheber und Adresse.
KURZ = "Ein Prototyp ohne Gewähr: die Verantwortung für die Ergebnisse trägt, wer sie verwendet."

#: Der ganze Haftungsausschluss, Absatz um Absatz -- in eigenen Worten, wie im Plan vom 2026-11-27.
ABSAETZE = (
    T("OpenCivilToolkitSIA ist ein unentgeltlicher Prototyp und noch in Entwicklung. Für die "
      "Richtigkeit, die Vollständigkeit und die Aktualität seiner Ergebnisse gibt es keine Gewähr."),
    T("Die Ergebnisse ersetzen keine Prüfung durch eine Fachperson. Die Verantwortung für "
      "Bemessung, Ausführung und Prüfung trägt, wer sie verwendet."),
    T("Massgebend sind die Normen und Quellen im Original; die Verweise im Werkzeug ersetzen sie "
      "nicht."),
    T("Jede Haftung für Schäden aus der Nutzung ist ausgeschlossen, soweit das Gesetz es zulässt."),
    T("Was man eingibt, verlässt den eigenen Rechner nicht: die Seite rechnet im Browser oder mit "
      "einem Server, den man selbst gestartet hat, und schickt nichts davon an fremde Server."),
)

#: Was die Brücke um die Absätze schreibt: von wem das Werkzeug ist -- die
#: Adresse wird zum Link --, die Überschrift und, nur in einer Übersetzung,
#: dass der deutsche Text gilt.
VON = T("OpenCivilToolkitSIA ist von {urheber}, erreichbar unter {adresse}.", urheber=URHEBER,
        adresse=EMAIL)
TITEL = T("Haftungsausschluss")
MASSGEBEND = T("Dies ist eine Übersetzung; massgebend ist der deutsche Text.")


def fassung() -> str:
    """Die Marke des ganzen Textes: die ersten zwölf Zeichen von SHA-256 über alles, was hier steht."""
    text = "\n".join((URHEBER, EMAIL, KURZ, *ABSAETZE))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
