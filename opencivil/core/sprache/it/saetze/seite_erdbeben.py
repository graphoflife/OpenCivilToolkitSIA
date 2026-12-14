# Die Sätze aus web/js/erdbeben*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "BWK": "CO",
    "Baugrund": "[Baugrund:Sg]",
    "Bezeichnung des Geschosses": "Designazione [Geschoss:del]",
    "Das Geschoss – Name und Folge unter «Geschosse»":
        "[Geschoss:Il] – nome e successione sotto «[Geschoss:Pl]»",
    (
        "Der Kern des Geschosses: alle Wände in x und in y, wie im Grundriss – y der Analyse in x "
        "des Gebäudes"):
        (
            "[Kern:Il] [Geschoss:del]: tutte [Wand:i] in x e in y, come in [Grundriss:sg] – y "
            "dell’analisi in x [Gebäude:del]"),
    "Ein Geschoss oben anfügen – mit Kern und η_EI des obersten":
        "Aggiungere [Geschoss:un] in alto – con [Kern:il] e η_EI di quello più alto",
    "Geschoss entfernen": "Rimuovi [Geschoss:sg]",
    "Geschosse": "[Geschoss:Pl]",
    "Grund­schwingzeit": "[Grundschwingzeit:Sg]",
    (
        "Je Geschoss sein Kern, von oben nach unten – ohne Kern in allen gilt nur T₁ von Hand, und"
        " die Kräfte bleiben ohne Verteilung"):
        (
            "Per ogni [Geschoss:sg] il suo [Kern:sg], dall’alto in basso – senza [Kern:sg] in "
            "tutti vale solo T₁ immesso a mano, e le forze restano senza ripartizione"),
    "Nein: das Ersatzkraftverfahren gilt nicht – Antwortspektrenverfahren (16.5.3.1)":
        (
            "No: [Ersatzkraftverfahren:il] non vale – [Verfahren:sg] dello spettro di risposta "
            "(16.5.3.1)"),
    "Noch kein Geschoss – erst unter «Geschosse» eines anlegen.":
        "Ancora [Geschoss:nessun] – crearne prima uno sotto «[Geschoss:Pl]».",
    "Noch kein Geschoss – ohne Geschoss keine Ersatzkraft.":
        "Ancora [Geschoss:nessun] – senza [Geschoss:sg] [Ersatzkraft:nessun].",
    "Regel­mässigkeit": "Regolarità",
    "Standort und Bauwerk": "Sito e [Bauwerk:sg]",
    "Teile": "Parti",
    "Verhaltens­beiwert": "[Verhaltensbeiwert:Sg]",
    "Verteilung": "Ripartizione",
    "Von oben nach unten, wie das Gebäude – gezählt ab der Einspannung":
        "Dall’alto in basso, come [Gebäude:il] – contati a partire [Einspannung:dal]",
    "Woher die Grundschwingzeit T₁ kommt": "Da dove proviene [Grundschwingzeit:il] T₁",
    (
        "Wände, die keine Kante teilen, biegen sich je um ihren eigenen Schwerpunkt: ihre I zählen"
        " ohne Steiner-Anteil – nach Vorgabe, nicht nachgeschlagen"):
        (
            "[Wand:I] che non condividono alcuno [Kante:sg] si flettono ciascuna attorno al "
            "proprio [Schwerpunkt:sg]: i loro I contano senza termine di Steiner – per "
            "impostazione, non verificato"),
    "am Fuss trägt jeder Teil nach seinem Anteil an I – nach Vorgabe, nicht nachgeschlagen":
        "al piede ogni parte porta secondo la sua quota di I – per impostazione, non verificato",
    "aus der Auslenkung des Kerns (40) oder von Hand":
        "[Verschiebung:dal] [Kern:del] (40) o a mano",
    "das Gewicht des Geschosses, G_k + ψ₂·Q_k: es wirkt auf der Höhe seiner Decke":
        "il peso [Geschoss:del], G_k + ψ₂·Q_k: agisce all’altezza del suo [Decke:sg]",
    "der Anteil der ungerissenen Biegesteifigkeit, der gilt":
        "la quota [Biegesteifigkeit:del] non fessurata che vale",
    "der Verhaltensbeiwert je Richtung: wie duktil das Tragwerk ist":
        "[Verhaltensbeiwert:il] per direzione: quanto è duttile [Tragwerk:il]",
    "die Bauwerksklasse I bis III – sie gibt γ_f (Tabelle 25)":
        "[Bauwerksklasse:il] da I a III – fornisce γ_f (tabella 25)",
    "die Erdbebenzone des Standorts – sie gibt a_gd (16.2.1)":
        "[Erdbebenzone:il] del sito – fornisce a_gd (16.2.1)",
    (
        "die Klasse A bis E – sie gibt S, T_B, T_C und T_D (Tabelle 24); für F braucht es eine "
        "Standortstudie"):
        (
            "la categoria da A a E – fornisce S, T_B, T_C e T_D (tabella 24); per F occorre uno "
            "studio specifico del sito"),
    "ein neues Geschoss kommt oben dazu, mit Kern und η_EI des obersten":
        "un nuovo [Geschoss:sg] si aggiunge in alto, con [Kern:il] e η_EI di quello più alto",
    "gelöscht": "eliminato",
    (
        "je Geschoss eine Querschnittsanalyse des Projekts: der ganze Kern mit allen Wänden in x "
        "und in y, gezeichnet, wie er im Grundriss liegt – y der Analyse in x des Gebäudes, z in "
        "y; der Beton gibt E_cm"):
        (
            "per [Geschoss:sg] [Querschnittsanalyse:un] [Projekt:del]: [Kern:il] intero con tutte "
            "[Wand:i] in x e in y, disegnato come si trova in [Grundriss:sg] – y dell’analisi in x"
            " [Gebäude:del], z in y; [Beton:il] fornisce E_cm"),
    "kein Geschoss": "[Geschoss:nessun]",
    (
        "nur dann gilt das Ersatzkraftverfahren (16.5.2.1), sonst das Antwortspektrenverfahren "
        "(16.5.3.1)"):
        (
            "solo allora vale [Ersatzkraftverfahren:il] (16.5.2.1), altrimenti [Verfahren:il] "
            "dello spettro di risposta (16.5.3.1)"),
    "ohne Kern": "senza [Kern:sg]",
    "regelmässig": "regolare",
    (
        "von oben nach unten, wie das Gebäude; gezählt ab der Einspannung – bei steifen "
        "Untergeschossen darf sie auf dem Erdgeschoss liegen (16.5.1.7)"):
        (
            "dall’alto in basso, come [Gebäude:il]; contati a partire [Einspannung:dal] – con "
            "interrati rigidi può trovarsi al pianterreno (16.5.1.7)"),
    "{nr}. Geschoss über der Einspannung": "[Geschoss:Sg] {nr} sopra [Einspannung:il]",
    "{n} {n:Geschoss|Geschosse}": "{n} {n:[Geschoss:sg]|[Geschoss:pl]}",
    "{wort}: nein": "{wort}: no",
}
