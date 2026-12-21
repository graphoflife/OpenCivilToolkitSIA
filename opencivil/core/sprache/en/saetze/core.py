# Die Sätze aus opencivil/core/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "und": "and",
    "oder": "or",
    (
        "'{berechnung.id}' liest den Befund von '{bezug.berechnung_id}', die es im Rechenwerk "
        "nicht gibt."):
        (
            "“{berechnung.id}” reads the finding of “{bezug.berechnung_id}”, which does not exist "
            "in the [Berechnung:sg] engine."),
    (
        "'{berechnung.id}' liest den Befund von '{bezug.berechnung_id}', die in diesem Lauf keinen"
        " hinterlassen hat – ihre Ausgaben waren schon bekannt, oder sie haelt keinen fest."):
        (
            "“{berechnung.id}” reads the finding of “{bezug.berechnung_id}”, which left none in "
            "this run – its outputs were already known, or it records none."),
    "Alle geführten Nachweise sind erfüllt.": "All [Nachweis:pl] performed are satisfied.",
    "Annahme": "[Annahme:Sg]",
    "Berechnung '{b.id}' ist bereits registriert.":
        "[Berechnung:Sg] “{b.id}” is already registered.",
    "Ein Zusammenhang ist ein Name aus Kleinbuchstaben, nicht «{name}».":
        "A context is a name of lowercase letters, not “{name}”.",
    "Eingabe": "[Eingabe:Sg]",
    "Erfüllungsgrad": "[Erfüllungsgrad:Sg]",
    "Gewählte Variante '{berechnung.id}': {grund}": "Selected variant “{berechnung.id}”: {grund}",
    "Hinweis": "[Hinweis:Sg]",
    "Kein Nachweis liess sich führen.": "No [Nachweis:sg] could be performed.",
    "Keine Einwirkung → kein Nachweis.": "No [Einwirkung:sg] → no [Nachweis:sg].",
    "Mindestens ein Nachweis ist nicht erfüllt.": "At least one [Nachweis:sg] is not satisfied.",
    "NICHT erfüllt": "NOT satisfied",
    "Nicht alle Nachweise liessen sich führen; die übrigen sind erfüllt.":
        "Not all [Nachweis:pl] could be performed; the others are satisfied.",
    "Vorgabe": "Default",
    "Warnung": "[Warnung:Sg]",
    "Wert '{d.id}' ist bereits mit abweichender Definition bekannt.":
        "Value “{d.id}” is already known with a different definition.",
    (
        "Wert '{wert_id}' ist unbekannt. Bitte zuerst mit definiere(...) bekannt machen oder eine "
        "WertDef uebergeben."):
        (
            "Value “{wert_id}” is unknown. Please declare it first with definiere(...) or pass a "
            "WertDef."),
    "erfüllt": "satisfied",
    "grösser als {grenze}": "greater than {grenze}",
    "höchstens {grenze}": "at most {grenze}",
    "kann nicht negativ sein": "cannot be negative",
    "kein Nachweis": "no [Nachweis:sg]",
    "kleiner als {grenze}": "less than {grenze}",
    "mindestens {grenze}": "at least {grenze}",
    "muss {grenzen} sein": "must be {grenzen}",
    "nicht erfüllt": "not satisfied",
    "nicht geführt": "not performed",
    "null": "zero",
    "{a}: {b}": "{a}: {b}",
    "{a}; {b}": "{a}; {b}",
    "{faktor:g} · {heisst}": "{faktor:g} · {heisst}",
    "{heisst} darf nicht grösser sein als {grenze}, angegeben sind {a} und {b}.":
        "{heisst} must not be greater than {grenze}; given: {a} and {b}.",
    "{heisst} muss eine ganze Zahl sein, angegeben ist {zahl}.":
        "{heisst} must be an integer; given: {zahl}.",
    "{heisst} muss kleiner sein als {grenze}, angegeben sind {a} und {b}.":
        "{heisst} must be less than {grenze}; given: {a} and {b}.",
    (
        "{heisst} muss um mindestens {abstand} von {anderer} abweichen – 0° und 180° sind dieselbe"
        " Linie; angegeben sind {a} und {b}."):
        (
            "{heisst} must differ from {anderer} by at least {abstand} – 0° and 180° are the same "
            "line; given: {a} and {b}."),
    "{heisst} {verlangt}, angegeben ist {zahl}.": "{heisst} {verlangt}; given: {zahl}.",
    "{name}: {urteil} (Erfüllungsgrad {grad})": "{name}: {urteil} ([Erfüllungsgrad:sg] {grad})",
    "{paket}: «{satz}» steht in zwei Teilen, einer davon «{teil}».":
        "{paket}: “{satz}” appears in two parts, one of them “{teil}”.",
    "«{trenner}» steht nicht in jeder Sprache gleich – dafür eine Vorlage.":
        "“{trenner}” is not the same in every language – use a [Vorlage:sg] for it.",
    "in|einheit": "in",
    "berechnet": "calculated",
    "vom Benutzer überschrieben": "overridden by the user",
    "durch Halbieren": "by bisection",
    "mit dem Illinois-Verfahren, einer Sekante, die abwechselnd von beiden Seiten herankommt":
        "with the Illinois [Verfahren:sg], a secant that approaches alternately from both sides",
    "Massgebend: {fall} (kleinster Erfüllungsgrad).":
        "Governing: {fall} (smallest [Erfüllungsgrad:sg]).",
    "1 Nachweis, nicht erfüllt": "1 [Nachweis:sg], not satisfied",
    "1 Nachweis, nicht geführt": "1 [Nachweis:sg], not performed",
}
