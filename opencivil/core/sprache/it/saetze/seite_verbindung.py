# Die Sätze aus web/js/verbindung*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Abstände": "Distanze",
    "Angeschlossen an": "Collegato a",
    "Bauteile": "[Bauteil:Pl]",
    "Der Durchmesser der Schrauben": "Il diametro [Schraube:dei]",
    "Der Stahl der Stütze oder des Hauptträgers":
        "L’acciaio [Stütze:del] o [Träger:del] principale",
    "Der Stahl des Blechs": "L’acciaio [Blech:del]",
    "Der Stahl des Trägers": "L’acciaio [Träger:del]",
    "Die Festigkeitsklasse der Schrauben": "[Festigkeitsklasse:Il] [Schraube:dei]",
    "Festigkeitsklasse": "[Festigkeitsklasse:Sg]",
    "Gelenk|fahnenblech": "[Gelenk:Sg]",
    "Lage am Träger": "Posizione [Träger:sul]",
    "Normalkraft im Träger, Zug positiv": "[Normalkraft:Sg] [Träger:nel], positivo in trazione",
    "Querkraft am Ende des Trägers": "[Querkraft:Sg] all’estremità [Träger:del]",
    "Welcher Teil der Schraube abschert": "Quale parte [Schraube:del] viene tranciata",
    "Wie hoch das Blech am Träger sitzt": "A quale altezza [Blech:il] si trova [Träger:sul]",
    "Wie viele Schrauben nebeneinander stehen": "Quanti [Schraube:pl] sono affiancati",
    "Wo sich der Träger verdreht: danach tragen Schrauben, Naht oder beide das Moment V · z":
        (
            "Dove [Träger:il] ruota: a seconda del caso, [Schraube:i], [Naht:il] o entrambi "
            "portano [Moment:il] V · z"),
    "Woran das Blech geschweisst ist": "A che cosa è saldata [Blech:il]",
    "{traeger} an {tragend}": "{traeger} su {tragend}",
    "Übliche oder eigene Abstände": "Distanze usuali o proprie",
    "In der Scherfuge": "Nella superficie di [Schub:sg]",
    "Lochreihen nebeneinander": "Serie di [Aussparung:pl] affiancate",
}
