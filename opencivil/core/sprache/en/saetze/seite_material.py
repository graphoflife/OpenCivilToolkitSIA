# Die Sätze aus web/js/material*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abgeleitete Kennwerte": "Derived [Kennwert:pl]",
    "Den Namen «{name}» trägt schon ein anderes Material":
        "Another [Material:sg] already has the name “{name}”",
    "Die Kennwerte sind änderbar und entsprechen nicht zwingend der Norm.":
        "The [Kennwert:pl] can be changed and do not necessarily comply with the [Norm:sg].",
    "Eigenes Material": "Own [Material:sg]",
    "Eine Normsorte trägt zwingend ihre Sortenbezeichnung":
        "[Norm:A] [Sorte:sg] always carries its [Sorte:sg] designation",
    "Eine feste Sorte trägt zwingend ihre Sortenbezeichnung":
        "A fixed [Sorte:sg] always carries its [Sorte:sg] designation",
    "Erzeugnisse": "Products",
    "Feste Sorte": "Fixed [Sorte:sg]",
    "Feste Sorte anlegen": "Create fixed [Sorte:sg]",
    "Feste Sorte oder eigenes Material": "Fixed [Sorte:sg] or own [Material:sg]",
    "Feste Sorte {sorte}": "Fixed [Sorte:sg] {sorte}",
    "Feste Sorte {sorte} angelegt.": "Fixed [Sorte:sg] {sorte} created.",
    "Feste Sorte – nicht änderbar": "Fixed [Sorte:sg] – cannot be changed",
    "Gerechnet oder von Hand überschrieben – Klicken schaltet um":
        "Computed or overwritten by hand – click to switch",
    "Grundwerte": "Basic values",
    "Jede Normsorte steht schon im Projekt – es braucht sie nur einmal.":
        "Every [Norm:sg] [Sorte:sg] is already in the [Projekt:sg] – each is needed only once.",
    "Jede feste Sorte steht schon im Projekt – es braucht sie nur einmal.":
        "Every fixed [Sorte:sg] is already in the [Projekt:sg] – each is needed only once.",
    "Noch kein gerechneter Wert – überschreiben lässt er sich, sobald er gerechnet ist":
        "No computed value yet – it can be overwritten once it is computed",
    "Normsorte anlegen": "Create [Norm:sg] [Sorte:sg]",
    "Normsorte nach SIA": "SIA [Norm:sg] [Sorte:sg]",
    "Normsorte nach SIA oder eigenes Material": "SIA [Norm:sg] [Sorte:sg] or own [Material:sg]",
    "Normsorte nach SIA – nicht änderbar": "SIA [Norm:sg] [Sorte:sg] – cannot be changed",
    "Normsorte {sorte}": "[Norm:Sg] [Sorte:sg] {sorte}",
    "Normsorte {sorte} angelegt.": "[Norm:Sg] [Sorte:sg] {sorte} created.",
    "Sorte, nach Vorgabe": "[Sorte:Sg], by default",
    "Sortentabelle, Norm": "[Sorte:Sg] table, [Norm:sg]",
    "Sortenwert zurücksetzen": "Reset to the [Sorte:sg] value",
    "Wird gerechnet – zum Überschreiben daneben «von Hand» wählen":
        "Is computed – to overwrite, choose “by hand” next to it",
    "eigenes Material": "own [Material:sg]",
    "fest|sorte": "fixed",
    "gerechnet": "computed",
    "gesperrt": "locked",
    "{grundlage}; nicht änderbar. Abweichen: links «+» → eigenes Material.":
        "{grundlage}; cannot be changed. To deviate: “+” on the left → own [Material:sg].",
    "{n} überschrieben — zurücksetzen": "{n} overwritten — reset",
}
