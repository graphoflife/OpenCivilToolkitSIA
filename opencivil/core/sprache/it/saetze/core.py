# Die Sätze aus opencivil/core/, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "und": "e",
    "oder": "o",
    (
        "'{berechnung.id}' liest den Befund von '{bezug.berechnung_id}', die es im Rechenwerk "
        "nicht gibt."):
        (
            "«{berechnung.id}» legge il riscontro di «{bezug.berechnung_id}», che non esiste nel "
            "motore di [Berechnung:sg]."),
    (
        "'{berechnung.id}' liest den Befund von '{bezug.berechnung_id}', die in diesem Lauf keinen"
        " hinterlassen hat – ihre Ausgaben waren schon bekannt, oder sie haelt keinen fest."):
        (
            "«{berechnung.id}» legge il riscontro di «{bezug.berechnung_id}», che in questa "
            "esecuzione non ne ha lasciato nessuno – i suoi valori in uscita erano già noti, "
            "oppure non ne registra nessuno."),
    "Alle geführten Nachweise sind erfüllt.": "Tutte [Nachweis:i] eseguite sono soddisfatte.",
    "Annahme": "[Annahme:Sg]",
    "Berechnung '{b.id}' ist bereits registriert.": "[Berechnung:Il] «{b.id}» è già registrato.",
    "Ein Zusammenhang ist ein Name aus Kleinbuchstaben, nicht «{name}».":
        "Un contesto è un nome in lettere minuscole, non «{name}».",
    "Eingabe": "[Eingabe:Sg]",
    "Erfüllungsgrad": "[Erfüllungsgrad:Sg]",
    "Gewählte Variante '{berechnung.id}': {grund}": "Variante scelta «{berechnung.id}»: {grund}",
    "Hinweis": "[Hinweis:Sg]",
    "Kein Nachweis liess sich führen.": "Non è stato possibile eseguire [Nachweis:nessun].",
    "Keine Einwirkung → kein Nachweis.": "[Einwirkung:Nessun] → [Nachweis:nessun].",
    "Mindestens ein Nachweis ist nicht erfüllt.": "Almeno una [Nachweis:sg] non è soddisfatta.",
    "NICHT erfüllt": "NON soddisfatto",
    "Nicht alle Nachweise liessen sich führen; die übrigen sind erfüllt.":
        "Non è stato possibile eseguire tutte [Nachweis:i]; le altre sono soddisfatte.",
    "Vorgabe": "Valore predefinito",
    "Warnung": "[Warnung:Sg]",
    "Wert '{d.id}' ist bereits mit abweichender Definition bekannt.":
        "Il valore «{d.id}» è già noto con una definizione diversa.",
    (
        "Wert '{wert_id}' ist unbekannt. Bitte zuerst mit definiere(...) bekannt machen oder eine "
        "WertDef uebergeben."):
        (
            "Il valore «{wert_id}» è sconosciuto. Dichiararlo prima con definiere(...) oppure "
            "passare una WertDef."),
    "erfüllt": "soddisfatto",
    "grösser als {grenze}": "maggiore di {grenze}",
    "höchstens {grenze}": "al massimo {grenze}",
    "kann nicht negativ sein": "non può assumere un valore negativo",
    "kein Nachweis": "[Nachweis:nessun]",
    "kleiner als {grenze}": "minore di {grenze}",
    "mindestens {grenze}": "almeno {grenze}",
    "muss {grenzen} sein": "deve essere {grenzen}",
    "nicht erfüllt": "non soddisfatto",
    "nicht geführt": "non eseguito",
    "null": "zero",
    "{a}: {b}": "{a}: {b}",
    "{a}; {b}": "{a}; {b}",
    "{faktor:g} · {heisst}": "{faktor:g} · {heisst}",
    "{heisst} darf nicht grösser sein als {grenze}, angegeben sind {a} und {b}.":
        "{heisst} non può essere maggiore di {grenze}; valori indicati: {a} e {b}.",
    "{heisst} muss eine ganze Zahl sein, angegeben ist {zahl}.":
        "{heisst} deve essere un numero intero; valore indicato: {zahl}.",
    "{heisst} muss kleiner sein als {grenze}, angegeben sind {a} und {b}.":
        "{heisst} deve essere minore di {grenze}; valori indicati: {a} e {b}.",
    (
        "{heisst} muss um mindestens {abstand} von {anderer} abweichen – 0° und 180° sind dieselbe"
        " Linie; angegeben sind {a} und {b}."):
        (
            "{heisst} deve scostarsi di almeno {abstand} da {anderer} – 0° e 180° sono la stessa "
            "linea; valori indicati: {a} e {b}."),
    "{heisst} {verlangt}, angegeben ist {zahl}.": "{heisst} {verlangt}; valore indicato: {zahl}.",
    "{name}: {urteil} (Erfüllungsgrad {grad})": "{name}: {urteil} ([Erfüllungsgrad:sg] {grad})",
    "{paket}: «{satz}» steht in zwei Teilen, einer davon «{teil}».":
        "{paket}: «{satz}» compare in due parti, una delle quali «{teil}».",
    "«{trenner}» steht nicht in jeder Sprache gleich – dafür eine Vorlage.":
        "«{trenner}» non si scrive allo stesso modo in tutte le lingue – usare [Vorlage:un].",
    "in|einheit": "in",
    "berechnet": "calcolato",
    "vom Benutzer überschrieben": "sovrascritto dall’utente",
    "durch Halbieren": "per bisezione",
    "mit dem Illinois-Verfahren, einer Sekante, die abwechselnd von beiden Seiten herankommt":
        "con [Verfahren:il] Illinois, una secante che si avvicina alternativamente dai due lati",
    "Massgebend: {fall} (kleinster Erfüllungsgrad).":
        "Determinante: {fall} ([Erfüllungsgrad:il] minimo).",
    "1 Nachweis, nicht erfüllt": "1 [Nachweis:sg], non soddisfatta",
    "1 Nachweis, nicht geführt": "1 [Nachweis:sg], non eseguita",
}
