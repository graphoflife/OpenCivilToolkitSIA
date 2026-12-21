# Die Sätze aus opencivil/bericht/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Angaben zur Platte": "Données de [Platte:le]",
    "Bewehrung von oben nach unten": "[Bewehrung:Sg] de haut en bas",
    "Bezeichnung": "Désignation",
    "Höhe ab UK [mm]": "Hauteur depuis la face inférieure [mm]",
    "Kein Nachweis geführt.": "[Nachweis:Aucun] effectuée.",
    "Kein Nachweis: {grund}.": "[Nachweis:Aucun] : {grund}.",
    "Kennzahl": "Indicateur",
    "Lastfall «{name}»: kein Schubfluss. {grund}":
        "[Lastfall:Sg] « {name} » : pas de [Schubfluss:sg]. {grund}",
    "Nachweise": "[Nachweis:Pl]",
    "{nachweis}: nicht erfüllt.": "{nachweis} : non satisfaite.",
    "{nachweis}: nicht erfüllt. {begruendung}": "{nachweis} : non satisfaite. {begruendung}",
    "{name}: nicht erfüllt (α_eff = {grad}), ausgeschaltet.":
        "{name} : non satisfaite (α_eff = {grad}), désactivée.",
    "{name}: nicht erfüllt, ausgeschaltet.": "{name} : non satisfaite, désactivée.",
    "Beton {name}": "[Beton:Sg] {name}",
    "Betonstahl {namen}": "[Betonstahl:Sg] {namen}",
    "Herkunft": "Origine",
    "Nicht berechenbare Ziele:": "Objectifs non calculables :",
    "Querkraftbewehrung": "[Querkraftbewehrung:Sg]",
    "Symbol": "Symbole",
    "Variante «{bid}»: {grund}": "Variante « {bid} » : {grund}",
    "Verwendete Formeln": "Formules utilisées",
    "{n} {n:Berechnung|Berechnungen} ausgeführt, {m} {m:Wert|Werte} bestimmt.":
        (
            "{n} {n:calcul effectué|calculs effectués}, {m} {m:valeur déterminée|valeurs "
            "déterminées}."),
    "{satz} – benötigt für {pfad}": "{satz} – nécessaire pour {pfad}",
    "Damit weitergerechnet werden kann, werden gebraucht:":
        "Pour poursuivre [Berechnung:le], il faut :",
    "Hinweise:": "[Hinweis:Pl] :",
    "PDF erzeugt mit {maschine}: {pfad}": "PDF créé avec {maschine} : {pfad}",
    "LaTeX geschrieben: {pfad} ({meldung})": "LaTeX écrit : {pfad} ({meldung})",
    (
        "keine TeX-Maschine gefunden (gesucht wurde nach {maschinen}); das .tex lässt sich "
        "unverändert in Overleaf einfügen"):
        (
            "aucun moteur TeX trouvé (recherchés : {maschinen}) ; le .tex peut être collé tel quel"
            " dans Overleaf"),
    "{name} nicht ausführbar: {fehler}": "{name} ne peut pas être exécuté : {fehler}",
    "{name} lieferte kein PDF: {zeile}": "{name} n’a produit aucun PDF : {zeile}",
    "{name} lieferte kein PDF: keine Ausgabe": "{name} n’a produit aucun PDF : aucune sortie",
    "PDF war nicht verlangt.": "Aucun PDF n’était demandé.",
    "{n} {n:Eingabe fehlt|Eingaben fehlen}": "{n} {n:[Eingabe:sg] manque|[Eingabe:pl] manquent}",
    "{n} {n:Eintrag ist falsch|Einträge sind falsch}":
        "{n} {n:[Eintrag:sg] est erronée|[Eintrag:pl] sont erronées}",
    "{n} {n:Eintrag ist unvollständig|Einträge sind unvollständig}":
        "{n} {n:[Eintrag:sg] est incomplète|[Eintrag:pl] sont incomplètes}",
}
