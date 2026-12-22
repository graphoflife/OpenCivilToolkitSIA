# Die Sätze aus web/js/schnee*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Der Schnee auf dem Dach": "[Schnee:Il] [Dach:sul]",
    "Die Form des Dachs im Schnitt": "La forma [Dach:del] in [Schnitt:sg]",
    "Höherer Bau daneben": "[Gebäude:Sg] più alto accanto",
    "In der Karte der Norm, Anhang D, am Standort ablesen":
        "Da leggere sulla carta [Norm:del], allegato D, nel punto del sito",
    "Lage zum Wind": "Posizione rispetto [Wind:al]",
    "Ob das Dach an einen höheren Bau stösst": "Se [Dach:il] confina con [Gebäude:un] più alto",
    "Ob etwas den Schnee auf dem geneigten Dach hält":
        "Se qualcosa trattiene [Schnee:il] [Dach:sul] in pendenza",
    "Wie der Wind das Dach trifft": "Come [Wind:il] colpisce [Dach:il]",
    "Zuschlag aus der Karte": "Supplemento dalla carta",
    "Beiwerte aus Tabelle": "Coefficienti della tabella",
    "Gelände {gelaende}": "Terreno {gelaende}",
    "Geländekategorie": "[Geländekategorie:Sg]",
    "In der Karte der Norm, Anhang E, am Standort ablesen":
        "Da leggere per il luogo sulla carta [Norm:del], appendice E",
    "Ob zum Gebäude auch die Windlast gerechnet wird":
        "Se per [Gebäude:il] si calcola anche [Windlast:il]",
    "Staudruck aus der Karte, kN/m²": "[Staudruck:Sg] dalla carta, kN/m²",
    "Welche Tabelle des Anhangs C gilt": "Quale tabella dell’appendice C vale",
    "Wie rauh der Boden rundherum ist": "Quanto è scabro il terreno intorno",
    "Wo Luft in das Gebäude dringt – danach richtet sich der Innendruck":
        "Da dove l’aria entra [Gebäude:nel] – ne dipende la pressione interna",
}
