# Die Sätze aus web/js/setzung*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bezeichnung der Schicht": "Designazione dello strato",
    "Modul der Erstbelastung – rechnet mit q_E": "Modulo di primo caricamento – calcola con q_E",
    "Pressung aus Erstbelastung: was darüber hinausgeht":
        "Pressione da primo caricamento: ciò che va oltre",
    (
        "Pressung aus Wiederbelastung: bis zu der Spannung, die der Boden schon getragen hat – "
        "etwa bis zum Gewicht des Aushubs"):
        (
            "Pressione da ricarico: fino alla [Spannung:sg] che il terreno ha già sopportato – ad "
            "esempio fino al peso dello scavo"),
    "Starr: im Punkt K, die mittlere Setzung – schlaff: unter der Mitte, die grösste":
        "Rigido: nel punto K, [Setzung:il] medio – flessibile: sotto il centro, il massimo",
    "die Seiten der Lastfläche": "i lati della superficie caricata",
    "gerechnet im Punkt K, 0.13 L und 0.13 B von einer Ecke (Bild 8.15): die mittlere Setzung":
        "calcolato nel punto K, a 0.13 L e 0.13 B da [Ecke:un] (figura 8.15): [Setzung:il] medio",
    "jede Schicht wird in gleich dicke Teilschichten geteilt, höchstens so dick":
        (
            "ogni strato viene diviso in sottostrati di uguale spessore, al massimo di questo "
            "spessore"),
    "schlaff": "flessibile",
    "starr": "rigido",
    "von der Sohle an nach unten; unter der letzten gilt der Baugrund als unzusammendrückbar":
        (
            "[Fundamentsohle:dal] verso il basso; sotto l’ultimo, [Baugrund:il] è considerato "
            "incomprimibile"),
    "{nummer}. Schicht unter der Sohle": "Strato {nummer} sotto [Fundamentsohle:il]",
    "Modul der Wiederbelastung – rechnet mit q_W; grob das 8- bis 10-Fache von M_E (Kap. 5.3)":
        "Modulo di ricarico – calcola con q_W; circa 8–10 × M_E (cap. 5.3)",
    "gerechnet unter der Mitte: die grösste Setzung (Kap. 8.10)":
        "calcolato sotto il centro: [Setzung:il] massimo (cap. 8.10)",
    (
        "je Bauwerk festzulegen, eine allgemeine Zahl gibt es nicht (SIA 267:2013, 8.5.4.1; Kap. "
        "8.12)"):
        (
            "da fissare per ogni [Bauwerk:sg], non esiste un valore generale (SIA 267:2013, "
            "8.5.4.1; cap. 8.12)"),
    "Der Boden der Schicht – seine M_E-Werte gelten für sie":
        "[Boden:Il] dello strato – i suoi valori M_E valgono per esso",
    "je Schicht ein Boden aus den Materialien: seine M_E-Werte gelten für die Schicht":
        "per strato [Boden:un] scelto tra [Material:i]: i suoi valori M_E valgono per lo strato",
    "Rechteck L × B, oder ein Streifen ohne Länge":
        "Rettangolo L × B, oppure [Fundament:un] nastriforme senza lunghezza",
    (
        "so lang, dass die Enden nicht zählen: ohne L, der Einflussfaktor der Eckformel mit a → ∞ "
        "(Kap. 3.5)"):
        (
            "così lunga che le estremità non contano: senza L, il fattore d’influenza della "
            "formula [Ecke:del] con a → ∞ (cap. 3.5)"),
}
