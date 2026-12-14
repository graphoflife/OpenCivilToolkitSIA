# Die Sätze aus web/js/material*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abgeleitete Kennwerte": "[Kennwert:Pl] derivate",
    "Den Namen «{name}» trägt schon ein anderes Material":
        "Un altro [Material:sg] porta già il nome «{name}»",
    "Die Kennwerte sind änderbar und entsprechen nicht zwingend der Norm.":
        "[Kennwert:I] sono modificabili e non sono necessariamente conformi alla [Norm:sg].",
    "Eigenes Material": "[Material:Sg] proprio",
    "Eine Normsorte trägt zwingend ihre Sortenbezeichnung":
        "[Sorte:Un] normata porta obbligatoriamente la sua designazione di [Sorte:sg]",
    "Eine feste Sorte trägt zwingend ihre Sortenbezeichnung":
        "[Sorte:Un] fissa porta obbligatoriamente la sua designazione di [Sorte:sg]",
    "Erzeugnisse": "Prodotti",
    "Feste Sorte": "[Sorte:Sg] fissa",
    "Feste Sorte anlegen": "Creare [Sorte:un] fissa",
    "Feste Sorte oder eigenes Material": "[Sorte:Sg] fissa o [Material:sg] proprio",
    "Feste Sorte {sorte}": "[Sorte:Sg] fissa {sorte}",
    "Feste Sorte {sorte} angelegt.": "[Sorte:Sg] fissa {sorte} creata.",
    "Feste Sorte – nicht änderbar": "[Sorte:Sg] fissa – non modificabile",
    "Gerechnet oder von Hand überschrieben – Klicken schaltet um":
        "Calcolato o sovrascritto a mano – cliccare per commutare",
    "Grundwerte": "Valori di base",
    "Jede Normsorte steht schon im Projekt – es braucht sie nur einmal.":
        "Ogni [Sorte:sg] normata è già [Projekt:nel] – ne basta una.",
    "Jede feste Sorte steht schon im Projekt – es braucht sie nur einmal.":
        "Ogni [Sorte:sg] fissa è già [Projekt:nel] – ne basta una.",
    "Noch kein gerechneter Wert – überschreiben lässt er sich, sobald er gerechnet ist":
        "Ancora nessun valore calcolato – si può sovrascrivere appena è calcolato",
    "Normsorte anlegen": "Creare [Sorte:un] normata",
    "Normsorte nach SIA": "[Sorte:Sg] normata SIA",
    "Normsorte nach SIA oder eigenes Material": "[Sorte:Sg] normata SIA o [Material:sg] proprio",
    "Normsorte nach SIA – nicht änderbar": "[Sorte:Sg] normata SIA – non modificabile",
    "Normsorte {sorte}": "[Sorte:Sg] normata {sorte}",
    "Normsorte {sorte} angelegt.": "[Sorte:Sg] normata {sorte} creata.",
    "Sorte, nach Vorgabe": "[Sorte:Sg], per impostazione predefinita",
    "Sortentabelle, Norm": "Tabella delle [Sorte:pl], [Norm:sg]",
    "Sortenwert zurücksetzen": "Ripristinare il valore della [Sorte:sg]",
    "Wird gerechnet – zum Überschreiben daneben «von Hand» wählen":
        "Viene calcolato – per sovrascriverlo scegliere «a mano» accanto",
    "eigenes Material": "[Material:sg] proprio",
    "fest|sorte": "fissa",
    "gerechnet": "calcolato",
    "gesperrt": "bloccato",
    "{grundlage}; nicht änderbar. Abweichen: links «+» → eigenes Material.":
        "{grundlage}; non modificabile. Per scostarsene: «+» a sinistra → [Material:sg] proprio.",
    "{n} überschrieben — zurücksetzen": "{n} {n:sovrascritta|sovrascritte} — reimpostare",
}
