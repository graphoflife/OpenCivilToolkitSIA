# Die Sätze aus web/js/lastfaelle*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "+ Kombination": "+ Combinazione",
    "+ Lastfall": "+ [Lastfall:Sg]",
    "Beiwert für «{name}» – 0: zählt nicht": "Coefficiente per «{name}» – 0: non conta",
    "Dessen Lasten zeigt und bearbeitet die Zeichnung":
        "[Zeichnung:Il] mostra e modifica i suoi [Last:pl]",
    "Diagramm löschen": "Eliminare [Diagramm:il]",
    "Eine Punktlast an diesem Knoten im Lastfall «{name}»":
        "[Einzellast:Un] in questo [Knoten:sg] [Lastfall:nel] «{name}»",
    "Für Lasten zuerst unter «Lastfälle» einen Lastfall anlegen.":
        "Per [Last:i], creare prima [Lastfall:un] sotto «[Lastfall:Pl]».",
    "Für eine Last zuerst oben in der Leiste einen Lastfall wählen.":
        "Per [Last:un], scegliere prima [Lastfall:un] nella barra in alto.",
    "Kein Fall gewählt.": "Nessun caso scelto.",
    "Kein Lastfall gewählt – oben in der Leiste einen wählen.":
        "[Lastfall:Nessun] scelto – sceglierne uno nella barra in alto.",
    "Kombination löschen": "Eliminare la combinazione",
    "Lastfall löschen": "Eliminare [Lastfall:il]",
    "Lastfall «{name}»": "[Lastfall:Sg] «{name}»",
    "Lastkombinationen": "[Lastkombination:Pl]",
    "Lastkombi­nationen": "[Lastkombination:Pl]",
    "Name des Lastfalls – so steht er im Bericht":
        "Nome [Lastfall:del] – come compare [Bericht:nel]",
    "Nicht angelegt: {meldung}": "Non creato: {meldung}",
    "Nicht gelöscht: {meldung}": "Non eliminato: {meldung}",
    "Noch keine Kombination.": "Ancora nessuna combinazione.",
    "Was das Diagramm zeigt": "Cosa mostra [Diagramm:il]",
    "Welcher Lastfall oder welche Kombination": "Quale [Lastfall:sg] o quale combinazione",
    "Wofür die Kombination gilt": "A cosa si applica la combinazione",
    "Zuerst einen Lastfall anlegen.": "Creare prima [Lastfall:un].",
    "von selbst, {formel}": "automatico, {formel}",
    "von selbst, {formel} · dazu {n} {n:Last|Lasten}":
        "automatico, {formel} · più {n} {n:carico|carichi}",
    "{n} {n:Lastfall|Lastfälle}": "{n} {n:caso di carico|casi di carico}",
    "– Fall wählen –": "– scegliere un caso –",
    "– kein Lastfall –": "– [Lastfall:nessun] –",
    (
        "Alle Kombinationen bilden sich selbst, aus der Einwirkung jedes Lastfalls. Die von Hand "
        "zählen dazu."):
        (
            "Tutte le combinazioni si formano da sole, [Einwirkung:dal] di ogni [Lastfall:sg]. "
            "Contano anche quelle fatte a mano."),
    "Als eigene Kombination übernehmen, zum Ändern":
        "Riprendere come combinazione propria, da modificare",
    "Automatisch nach SIA 260": "Automatico secondo SIA 260",
    "Automatisch, {gruppe}: {n}": "Automatico, {gruppe}: {n}",
    "Den gewählten Fall gibt es nicht mehr.": "Il caso scelto non esiste più.",
    "Der gewählte Fall ist noch nicht gerechnet.": "Il caso scelto non è ancora calcolato.",
    "Kategorie": "Categoria",
    "Noch wählen, welche Einwirkung es ist.":
        "Ancora da scegliere: di quale [Einwirkung:sg] si tratta.",
    "Sie bilden sich, sobald das Bauteil rechnet.":
        "Si formano appena [Bauteil:il] viene calcolato.",
    "Von Hand": "A mano",
    "Welche Einwirkung der Lastfall ist": "Quale [Einwirkung:sg] è [Lastfall:il]",
    "Wofür die Fläche genutzt wird": "A che cosa serve la superficie",
    "– gibt es nicht mehr, einen Fall wählen –": "– non esiste più, scegliere un caso –",
    "Umhüllende": "Inviluppo",
    "Aus der Wahl nehmen": "Togliere dalla scelta",
    "{n} {n:gewählte Kombination gibt es|gewählte Kombinationen gibt es} nicht mehr.":
        "{n} {n:combinazione scelta non esiste|combinazioni scelte non esistono} più.",
    "Welcher Lastfall, welche Kombination oder welche Umhüllende":
        "Scegliere [Lastfall:un], una combinazione o un inviluppo",
}
