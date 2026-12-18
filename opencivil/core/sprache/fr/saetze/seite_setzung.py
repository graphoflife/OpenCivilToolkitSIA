# Die Sätze aus web/js/setzung*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bezeichnung der Schicht": "Désignation de la couche",
    "Modul der Erstbelastung – rechnet mit q_E": "Module de premier chargement – calcule avec q_E",
    "Pressung aus Erstbelastung: was darüber hinausgeht":
        "Pression due au premier chargement : ce qui va au-delà",
    (
        "Pressung aus Wiederbelastung: bis zu der Spannung, die der Boden schon getragen hat – "
        "etwa bis zum Gewicht des Aushubs"):
        (
            "Pression due au rechargement : jusqu’à [Spannung:le] que [Boden:le] a déjà supportée – "
            "par exemple jusqu’au poids de l’excavation"),
    "Starr: im Punkt K, die mittlere Setzung – schlaff: unter der Mitte, die grösste":
        "Rigide : au point K, [Setzung:le] moyen – souple : sous le centre, le plus grand",
    "die Seiten der Lastfläche": "les côtés de la surface chargée",
    "gerechnet im Punkt K, 0.13 L und 0.13 B von einer Ecke (Bild 8.15): die mittlere Setzung":
        "calculé au point K, à 0.13 L et 0.13 B d’[Ecke:un] (figure 8.15) : [Setzung:le] moyen",
    "jede Schicht wird in gleich dicke Teilschichten geteilt, höchstens so dick":
        "chaque couche est divisée en sous-couches d’égale épaisseur, au plus de cette épaisseur",
    "schlaff": "souple",
    "starr": "rigide",
    "von der Sohle an nach unten; unter der letzten gilt der Baugrund als unzusammendrückbar":
        (
            "depuis [Fundamentsohle:le] vers le bas ; sous la dernière, [Baugrund:le] est "
            "considéré comme incompressible"),
    "{nummer}. Schicht unter der Sohle": "Couche {nummer} sous [Fundamentsohle:le]",
    "Modul der Wiederbelastung – rechnet mit q_W; grob das 8- bis 10-Fache von M_E (Kap. 5.3)":
        "Module de rechargement – calcule avec q_W ; grossièrement 8 à 10 fois M_E (chap. 5.3)",
    "gerechnet unter der Mitte: die grösste Setzung (Kap. 8.10)":
        "calculé sous le centre : [Setzung:le] le plus grand (chap. 8.10)",
    (
        "je Bauwerk festzulegen, eine allgemeine Zahl gibt es nicht (SIA 267:2013, 8.5.4.1; Kap. "
        "8.12)"):
        (
            "à fixer pour chaque [Bauwerk:sg], il n’existe pas de valeur générale (SIA 267:2013, "
            "8.5.4.1 ; chap. 8.12)"),
    "Der Boden der Schicht – seine M_E-Werte gelten für sie":
        "[Boden:Le] de la couche – ses valeurs M_E valent pour elle",
    "je Schicht ein Boden aus den Materialien: seine M_E-Werte gelten für die Schicht":
        (
            "par couche [Boden:un] choisi parmi [Material:les] : ses valeurs M_E valent pour la "
            "couche"),
    "Rechteck L × B, oder ein Streifen ohne Länge":
        "Rectangle L × B, ou une semelle filante sans longueur",
    (
        "so lang, dass die Enden nicht zählen: ohne L, der Einflussfaktor der Eckformel mit a → ∞ "
        "(Kap. 3.5)"):
        (
            "si longue que les extrémités ne comptent pas : sans L, le facteur d’influence de la "
            "formule [Ecke:du] avec a → ∞ (chap. 3.5)"),
}
