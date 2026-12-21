# Die Sätze aus opencivil/core/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "und": "et",
    "oder": "ou",
    (
        "'{berechnung.id}' liest den Befund von '{bezug.berechnung_id}', die es im Rechenwerk "
        "nicht gibt."):
        (
            "« {berechnung.id} » lit le constat de « {bezug.berechnung_id} », qui n’existe pas "
            "dans le moteur de [Berechnung:sg]."),
    (
        "'{berechnung.id}' liest den Befund von '{bezug.berechnung_id}', die in diesem Lauf keinen"
        " hinterlassen hat – ihre Ausgaben waren schon bekannt, oder sie haelt keinen fest."):
        (
            "« {berechnung.id} » lit le constat de « {bezug.berechnung_id} », qui n’en a laissé "
            "aucun lors de cette exécution – ses sorties étaient déjà connues, ou elle n’en "
            "consigne aucun."),
    "Alle geführten Nachweise sind erfüllt.": "Toutes [Nachweis:les] effectuées sont satisfaites.",
    "Annahme": "[Annahme:Sg]",
    "Berechnung '{b.id}' ist bereits registriert.":
        "[Berechnung:Le] « {b.id} » est déjà enregistré.",
    "Ein Zusammenhang ist ein Name aus Kleinbuchstaben, nicht «{name}».":
        "Un contexte est un nom en lettres minuscules, pas « {name} ».",
    "Eingabe": "[Eingabe:Sg]",
    "Erfüllungsgrad": "[Erfüllungsgrad:Sg]",
    "Gewählte Variante '{berechnung.id}': {grund}":
        "Variante choisie « {berechnung.id} » : {grund}",
    "Hinweis": "[Hinweis:Sg]",
    "Kein Nachweis liess sich führen.": "[Nachweis:Aucun] n’a pu être effectuée.",
    "Keine Einwirkung → kein Nachweis.": "Pas [Einwirkung:de] → pas [Nachweis:de].",
    "Mindestens ein Nachweis ist nicht erfüllt.":
        "Au moins une [Nachweis:sg] n’est pas satisfaite.",
    "NICHT erfüllt": "NON satisfait",
    "Nicht alle Nachweise liessen sich führen; die übrigen sind erfüllt.":
        "Certaines [Nachweis:pl] n’ont pas pu être effectuées ; les autres sont satisfaites.",
    "Vorgabe": "Valeur par défaut",
    "Warnung": "[Warnung:Sg]",
    "Wert '{d.id}' ist bereits mit abweichender Definition bekannt.":
        "La valeur « {d.id} » est déjà connue avec une autre définition.",
    (
        "Wert '{wert_id}' ist unbekannt. Bitte zuerst mit definiere(...) bekannt machen oder eine "
        "WertDef uebergeben."):
        (
            "La valeur « {wert_id} » est inconnue. La déclarer d’abord avec definiere(...) ou "
            "transmettre une WertDef."),
    "erfüllt": "satisfait",
    "grösser als {grenze}": "plus de {grenze}",
    "höchstens {grenze}": "au plus {grenze}",
    "kann nicht negativ sein": "ne peut pas prendre une valeur négative",
    "kein Nachweis": "pas [Nachweis:de]",
    "kleiner als {grenze}": "moins de {grenze}",
    "mindestens {grenze}": "au moins {grenze}",
    "muss {grenzen} sein": "doit valoir {grenzen}",
    "nicht erfüllt": "non satisfait",
    "nicht geführt": "non effectué",
    "null": "zéro",
    "{a}: {b}": "{a} : {b}",
    "{a}; {b}": "{a} ; {b}",
    "{faktor:g} · {heisst}": "{faktor:g} · {heisst}",
    "{heisst} darf nicht grösser sein als {grenze}, angegeben sind {a} und {b}.":
        "{heisst} ne doit pas valoir plus que {grenze} ; valeurs données : {a} et {b}.",
    "{heisst} muss eine ganze Zahl sein, angegeben ist {zahl}.":
        "{heisst} doit être un nombre entier ; valeur donnée : {zahl}.",
    "{heisst} muss kleiner sein als {grenze}, angegeben sind {a} und {b}.":
        "{heisst} doit valoir moins que {grenze} ; valeurs données : {a} et {b}.",
    (
        "{heisst} muss um mindestens {abstand} von {anderer} abweichen – 0° und 180° sind dieselbe"
        " Linie; angegeben sind {a} und {b}."):
        (
            "{heisst} doit s’écarter d’au moins {abstand} de {anderer} – 0° et 180° sont la même "
            "ligne ; valeurs données : {a} et {b}."),
    "{heisst} {verlangt}, angegeben ist {zahl}.": "{heisst} {verlangt} ; valeur donnée : {zahl}.",
    "{name}: {urteil} (Erfüllungsgrad {grad})": "{name} : {urteil} ([Erfüllungsgrad:sg] {grad})",
    "{paket}: «{satz}» steht in zwei Teilen, einer davon «{teil}».":
        "{paket} : « {satz} » figure dans deux parties, dont « {teil} ».",
    "«{trenner}» steht nicht in jeder Sprache gleich – dafür eine Vorlage.":
        (
            "« {trenner} » ne s’écrit pas de la même façon dans toutes les langues – utiliser "
            "[Vorlage:un]."),
    "in|einheit": "en",
    "berechnet": "calculé",
    "vom Benutzer überschrieben": "remplacé par l’utilisateur",
    "durch Halbieren": "par dichotomie",
    "mit dem Illinois-Verfahren, einer Sekante, die abwechselnd von beiden Seiten herankommt":
        "avec [Verfahren:le] Illinois, une sécante qui s’approche alternativement des deux côtés",
    "Massgebend: {fall} (kleinster Erfüllungsgrad).":
        "Déterminant : {fall} ([Erfüllungsgrad:le] le plus faible).",
    "1 Nachweis, nicht erfüllt": "1 [Nachweis:sg], non satisfaite",
    "1 Nachweis, nicht geführt": "1 [Nachweis:sg], non effectuée",
}
