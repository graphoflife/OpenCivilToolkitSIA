# Die Sätze aus web/js/erdbeben*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "BWK": "CO",
    "Baugrund": "[Baugrund:Sg]",
    "Bezeichnung des Geschosses": "Désignation [Geschoss:du]",
    "Das Geschoss – Name und Folge unter «Geschosse»":
        "[Geschoss:Le] – nom et succession sous « [Geschoss:Pl] »",
    (
        "Der Kern des Geschosses: alle Wände in x und in y, wie im Grundriss – y der Analyse in x "
        "des Gebäudes"):
        (
            "[Kern:Le] [Geschoss:du] : toutes [Wand:les] en x et en y, comme en [Grundriss:sg] – y"
            " de l’analyse en x [Gebäude:du]"),
    "Ein Geschoss oben anfügen – mit Kern und η_EI des obersten":
        "Ajouter [Geschoss:un] en haut – avec [Kern:le] et η_EI du plus haut",
    "Geschoss entfernen": "Supprimer [Geschoss:le]",
    "Geschosse": "[Geschoss:Pl]",
    "Grund­schwingzeit": "[Grundschwingzeit:Sg]",
    (
        "Je Geschoss sein Kern, von oben nach unten – ohne Kern in allen gilt nur T₁ von Hand, und"
        " die Kräfte bleiben ohne Verteilung"):
        (
            "Pour chaque [Geschoss:sg] son [Kern:sg], de haut en bas – sans [Kern:sg] dans tous, "
            "seul T₁ saisi à la main s’applique, et les forces restent sans répartition"),
    "Nein: das Ersatzkraftverfahren gilt nicht – Antwortspektrenverfahren (16.5.3.1)":
        (
            "Non : [Ersatzkraftverfahren:le] ne s’applique pas – [Verfahren:sg] du spectre de "
            "réponse (16.5.3.1)"),
    "Noch kein Geschoss – erst unter «Geschosse» eines anlegen.":
        "Pas encore [Geschoss:de] – en créer d’abord un sous « [Geschoss:Pl] ».",
    "Noch kein Geschoss – ohne Geschoss keine Ersatzkraft.":
        "Pas encore [Geschoss:de] – sans [Geschoss:sg], [Ersatzkraft:aucun].",
    "Regel­mässigkeit": "Régularité",
    "Standort und Bauwerk": "Site et [Bauwerk:sg]",
    "Teile": "Parties",
    "Verhaltens­beiwert": "[Verhaltensbeiwert:Sg]",
    "Verteilung": "Répartition",
    "Von oben nach unten, wie das Gebäude – gezählt ab der Einspannung":
        "De haut en bas, comme [Gebäude:le] – comptés à partir de [Einspannung:le]",
    "Woher die Grundschwingzeit T₁ kommt": "D’où provient [Grundschwingzeit:le] T₁",
    (
        "Wände, die keine Kante teilen, biegen sich je um ihren eigenen Schwerpunkt: ihre I zählen"
        " ohne Steiner-Anteil – nach Vorgabe, nicht nachgeschlagen"):
        (
            "[Wand:Les] qui ne partagent aucune [Kante:sg] fléchissent chacune autour de leur "
            "propre [Schwerpunkt:sg] : leurs I comptent sans terme de Steiner – par défaut, non "
            "vérifié dans la [Norm:sg]"),
    "am Fuss trägt jeder Teil nach seinem Anteil an I – nach Vorgabe, nicht nachgeschlagen":
        (
            "au pied, chaque partie porte selon sa part de I – par défaut, non vérifié dans la "
            "[Norm:sg]"),
    "aus der Auslenkung des Kerns (40) oder von Hand":
        "à partir [Verschiebung:du] [Kern:du] (40) ou à la main",
    "das Gewicht des Geschosses, G_k + ψ₂·Q_k: es wirkt auf der Höhe seiner Decke":
        "le poids [Geschoss:du], G_k + ψ₂·Q_k : il agit à la hauteur de son [Decke:sg]",
    "der Anteil der ungerissenen Biegesteifigkeit, der gilt":
        "la part de [Biegesteifigkeit:le] non fissurée qui s’applique",
    "der Verhaltensbeiwert je Richtung: wie duktil das Tragwerk ist":
        "[Verhaltensbeiwert:le] par direction : à quel point [Tragwerk:le] est ductile",
    "die Bauwerksklasse I bis III – sie gibt γ_f (Tabelle 25)":
        "[Bauwerksklasse:le] I à III – elle donne γ_f (tableau 25)",
    "die Erdbebenzone des Standorts – sie gibt a_gd (16.2.1)":
        "[Erdbebenzone:le] du site – elle donne a_gd (16.2.1)",
    (
        "die Klasse A bis E – sie gibt S, T_B, T_C und T_D (Tabelle 24); für F braucht es eine "
        "Standortstudie"):
        (
            "la catégorie A à E – elle donne S, T_B, T_C et T_D (tableau 24) ; pour F, il faut une"
            " étude spécifique du site"),
    "ein neues Geschoss kommt oben dazu, mit Kern und η_EI des obersten":
        "un nouvel [Geschoss:sg] s’ajoute en haut, avec [Kern:le] et η_EI du plus haut",
    "gelöscht": "supprimé",
    (
        "je Geschoss eine Querschnittsanalyse des Projekts: der ganze Kern mit allen Wänden in x "
        "und in y, gezeichnet, wie er im Grundriss liegt – y der Analyse in x des Gebäudes, z in "
        "y; der Beton gibt E_cm"):
        (
            "par [Geschoss:sg] [Querschnittsanalyse:un] [Projekt:du] : [Kern:le] entier avec "
            "toutes [Wand:les] en x et en y, dessiné tel qu’il se trouve en [Grundriss:sg] – y de "
            "l’analyse en x [Gebäude:du], z en y ; [Beton:le] donne E_cm"),
    "kein Geschoss": "[Geschoss:aucun]",
    (
        "nur dann gilt das Ersatzkraftverfahren (16.5.2.1), sonst das Antwortspektrenverfahren "
        "(16.5.3.1)"):
        (
            "seulement alors [Ersatzkraftverfahren:le] s’applique (16.5.2.1), sinon [Verfahren:le]"
            " du spectre de réponse (16.5.3.1)"),
    "ohne Kern": "sans [Kern:sg]",
    "regelmässig": "régulier",
    (
        "von oben nach unten, wie das Gebäude; gezählt ab der Einspannung – bei steifen "
        "Untergeschossen darf sie auf dem Erdgeschoss liegen (16.5.1.7)"):
        (
            "de haut en bas, comme [Gebäude:le] ; comptés à partir de [Einspannung:le] – avec des "
            "[Geschoss:pl] enterrés rigides, il peut se trouver au rez-de-chaussée (16.5.1.7)"),
    "{nr}. Geschoss über der Einspannung": "[Geschoss:Sg] {nr} au-dessus de [Einspannung:le]",
    "{n} {n:Geschoss|Geschosse}": "{n} {n:[Geschoss:sg]|[Geschoss:pl]}",
    "{wort}: nein": "{wort} : non",
}
