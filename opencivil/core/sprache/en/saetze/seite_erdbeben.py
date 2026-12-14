# Die Sätze aus web/js/erdbeben*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "BWK": "SC",
    "Baugrund": "[Baugrund:Sg]",
    "Bezeichnung des Geschosses": "Designation of the [Geschoss:sg]",
    "Das Geschoss – Name und Folge unter «Geschosse»":
        "The [Geschoss:sg] – name and sequence under “[Geschoss:Pl]”",
    (
        "Der Kern des Geschosses: alle Wände in x und in y, wie im Grundriss – y der Analyse in x "
        "des Gebäudes"):
        (
            "The [Kern:sg] of the [Geschoss:sg]: all [Wand:pl] in x and in y, as in [Grundriss:sg]"
            " – y of the analysis in x of the [Gebäude:sg]"),
    "Ein Geschoss oben anfügen – mit Kern und η_EI des obersten":
        "Add a [Geschoss:sg] on top – with the [Kern:sg] and η_EI of the topmost one",
    "Geschoss entfernen": "Remove [Geschoss:sg]",
    "Geschosse": "[Geschoss:Pl]",
    "Grund­schwingzeit": "[Grundschwingzeit:Sg]",
    (
        "Je Geschoss sein Kern, von oben nach unten – ohne Kern in allen gilt nur T₁ von Hand, und"
        " die Kräfte bleiben ohne Verteilung"):
        (
            "For each [Geschoss:sg] its [Kern:sg], from top to bottom – without a [Kern:sg] in all"
            " of them only T₁ by hand applies, and the forces remain undistributed"),
    "Nein: das Ersatzkraftverfahren gilt nicht – Antwortspektrenverfahren (16.5.3.1)":
        (
            "No: the [Ersatzkraftverfahren:sg] does not apply – response spectrum [Verfahren:sg] "
            "(16.5.3.1)"),
    "Noch kein Geschoss – erst unter «Geschosse» eines anlegen.":
        "No [Geschoss:sg] yet – first create one under “[Geschoss:Pl]”.",
    "Noch kein Geschoss – ohne Geschoss keine Ersatzkraft.":
        "No [Geschoss:sg] yet – without a [Geschoss:sg] no [Ersatzkraft:sg].",
    "Regel­mässigkeit": "Regularity",
    "Standort und Bauwerk": "Site and [Bauwerk:sg]",
    "Teile": "Parts",
    "Verhaltens­beiwert": "[Verhaltensbeiwert:Sg]",
    "Verteilung": "Distribution",
    "Von oben nach unten, wie das Gebäude – gezählt ab der Einspannung":
        "From top to bottom, like the [Gebäude:sg] – counted from the [Einspannung:sg]",
    "Woher die Grundschwingzeit T₁ kommt": "Where the [Grundschwingzeit:sg] T₁ comes from",
    (
        "Wände, die keine Kante teilen, biegen sich je um ihren eigenen Schwerpunkt: ihre I zählen"
        " ohne Steiner-Anteil – nach Vorgabe, nicht nachgeschlagen"):
        (
            "[Wand:Pl] that share no [Kante:sg] each bend about their own [Schwerpunkt:sg]: their "
            "I count without the Steiner term – by default, not looked up"),
    "am Fuss trägt jeder Teil nach seinem Anteil an I – nach Vorgabe, nicht nachgeschlagen":
        "at the base each part carries according to its share of I – by default, not looked up",
    "aus der Auslenkung des Kerns (40) oder von Hand":
        "from the [Verschiebung:sg] of the [Kern:sg] (40) or by hand",
    "das Gewicht des Geschosses, G_k + ψ₂·Q_k: es wirkt auf der Höhe seiner Decke":
        "the weight of the [Geschoss:sg], G_k + ψ₂·Q_k: it acts at the level of its [Decke:sg]",
    "der Anteil der ungerissenen Biegesteifigkeit, der gilt":
        "the share of the uncracked [Biegesteifigkeit:sg] that applies",
    "der Verhaltensbeiwert je Richtung: wie duktil das Tragwerk ist":
        "the [Verhaltensbeiwert:sg] per direction: how ductile the [Tragwerk:sg] is",
    "die Bauwerksklasse I bis III – sie gibt γ_f (Tabelle 25)":
        "the [Bauwerksklasse:sg] I to III – it gives γ_f (Table 25)",
    "die Erdbebenzone des Standorts – sie gibt a_gd (16.2.1)":
        "the [Erdbebenzone:sg] of the site – it gives a_gd (16.2.1)",
    (
        "die Klasse A bis E – sie gibt S, T_B, T_C und T_D (Tabelle 24); für F braucht es eine "
        "Standortstudie"):
        (
            "the class A to E – it gives S, T_B, T_C and T_D (Table 24); F requires a "
            "site-specific study"),
    "ein neues Geschoss kommt oben dazu, mit Kern und η_EI des obersten":
        "a new [Geschoss:sg] is added on top, with the [Kern:sg] and η_EI of the topmost one",
    "gelöscht": "deleted",
    (
        "je Geschoss eine Querschnittsanalyse des Projekts: der ganze Kern mit allen Wänden in x "
        "und in y, gezeichnet, wie er im Grundriss liegt – y der Analyse in x des Gebäudes, z in "
        "y; der Beton gibt E_cm"):
        (
            "per [Geschoss:sg] one [Querschnittsanalyse:sg] of the [Projekt:sg]: the whole "
            "[Kern:sg] with all [Wand:pl] in x and in y, drawn as it lies in [Grundriss:sg] – y of"
            " the analysis in x of the [Gebäude:sg], z in y; the [Beton:sg] gives E_cm"),
    "kein Geschoss": "no [Geschoss:sg]",
    (
        "nur dann gilt das Ersatzkraftverfahren (16.5.2.1), sonst das Antwortspektrenverfahren "
        "(16.5.3.1)"):
        (
            "only then does the [Ersatzkraftverfahren:sg] apply (16.5.2.1), otherwise the response"
            " spectrum [Verfahren:sg] (16.5.3.1)"),
    "ohne Kern": "without [Kern:sg]",
    "regelmässig": "regular",
    (
        "von oben nach unten, wie das Gebäude; gezählt ab der Einspannung – bei steifen "
        "Untergeschossen darf sie auf dem Erdgeschoss liegen (16.5.1.7)"):
        (
            "from top to bottom, like the [Gebäude:sg]; counted from the [Einspannung:sg] – with "
            "stiff basement [Geschoss:pl] it may lie at the street-level [Geschoss:sg] (16.5.1.7)"),
    "{nr}. Geschoss über der Einspannung": "[Geschoss:Sg] {nr} above the [Einspannung:sg]",
    "{n} {n:Geschoss|Geschosse}": "{n} {n:[Geschoss:sg]|[Geschoss:pl]}",
    "{wort}: nein": "{wort}: no",
}
