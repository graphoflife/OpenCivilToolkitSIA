# Die Sätze aus web/js/nachweise*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "% der Tragsicherheitseinwirkungen": "% [Einwirkung:des] de [Tragsicherheit:le]",
    "Ableitung": "Dérivation",
    "Analyse entfernen": "Retirer l’analyse",
    "Anteil der Tragsicherheitseinwirkungen als häufig, in %":
        "Part [Einwirkung:des] de [Tragsicherheit:le] prise comme fréquente, en %",
    "Anteil der Tragsicherheitseinwirkungen als quasi-ständig, in %":
        "Part [Einwirkung:des] de [Tragsicherheit:le] prise comme quasi permanente, en %",
    "Begrenzung auf 500 mm": "Limitation à 500 mm",
    (
        "Beiwert k der Grenze x/d ≤ k · 435 N/mm² / f_yd (SIA 262:2025, 4.1.4.2.5); Vorgabe "
        "{vorgabe}, höchstens {hoechstens}"):
        (
            "Coefficient k de la limite x/d ≤ k · 435 N/mm² / f_yd (SIA 262:2025, 4.1.4.2.5) ; par"
            " défaut {vorgabe}, au plus {hoechstens}"),
    "Bestimmt": "Détermine",
    "Bestimmt σ_s,adm (Tab. 17)": "Détermine σ_s,adm (tab. 17)",
    "Bezeichnung der Analyse": "Désignation de l’analyse",
    "Bezeichnung des Knicknachweises": "Désignation [Nachweis:du] au [Knicken:sg]",
    "Bezeichnung des häufigen Lastfalls": "Désignation [Lastfall:du] fréquent",
    "Bezeichnung des quasi-ständigen Lastfalls": "Désignation [Lastfall:du] quasi permanent",
    "Der Kern sucht die Materialien …": "Le moteur de [Berechnung:sg] cherche [Material:les] …",
    "Duktilitätsnachweis": "[Nachweis:Sg] de [Duktilität:le]",
    "Fliessen häufig": "Écoulement, fréquent",
    "Gilt für": "Vaut pour",
    "Häufig": "Fréquent",
    "Häufigen Lastfall entfernen": "Retirer [Lastfall:le] fréquent",
    "Je Material": "Par [Material:sg]",
    "Knicknachweis entfernen": "Retirer [Nachweis:le] au [Knicken:sg]",
    "Kriechzahl φ der Zwängung auf Biegung: E_c,eff = E_cm / (1 + φ)":
        "[Kriechzahl:Sg] φ de [Zwängung:le] en [Biegung:sg] : E_c,eff = E_cm / (1 + φ)",
    "Kriechzahl φ – wirkt auf den ungerissenen Teil, präzise auch auf den gerissenen":
        (
            "[Kriechzahl:Sg] φ – agit sur la partie non fissurée, en précis aussi sur la partie "
            "fissurée"),
    "Kriechzahl φ – wirkt nur präzise": "[Kriechzahl:Sg] φ – n’agit qu’en précis",
    "Moment in {einheit}": "[Moment:Sg] en {einheit}",
    "Moment in {einheit}, festgehalten": "[Moment:Sg] en {einheit}, maintenu fixe",
    "Nachweis gegen sprödes Versagen": "[Nachweis:Sg] vis-à-vis [Bruch:du] fragile",
    "Noch kein Material im Querschnitt.": "Pas encore [Material:de] dans [Querschnitt:le].",
    "Noch kein häufiger Lastfall.": "Pas encore [Lastfall:de] fréquent.",
    "Noch kein quasi-ständiger Lastfall.": "Pas encore [Lastfall:de] quasi permanent.",
    "Noch keine eingeschaltete Einwirkung der Tragsicherheit – abgeleitet wird nichts.":
        "Pas encore [Einwirkung:de] de [Tragsicherheit:le] activée – rien n’est dérivé.",
    "Normalkraft in {einheit} – Zug positiv": "[Normalkraft:Sg] en {einheit} – traction positive",
    "Nur die abgeleiteten Fälle.": "Seulement les cas dérivés.",
    "Quasi-ständig": "Quasi permanent",
    "Quasi-ständigen Lastfall entfernen": "Retirer [Lastfall:le] quasi permanent",
    "Randdehnung {rand} in {einheit} – Zug positiv":
        "[Dehnung:Sg] [Rand:au] {rand} en {einheit} – traction positive",
    "Riss bei Zwang": "[Riss:Sg] sous [Zwängung:sg]",
    "Rissanforderung": "Exigence de fissuration",
    (
        "Rissanforderung «{name}» → Tab. 17: kein Nachweis. Für den Nachweis oben «{erhoeht}» oder"
        " «{hoch}» wählen."):
        (
            "Exigence de fissuration « {name} » → tab. 17 : pas [Nachweis:de]. Pour [Nachweis:le],"
            " choisir « {erhoeht} » ou « {hoch} » ci-dessus."),
    "Rissbreitenbegrenzung bei Zwang": "Limitation de [Rissbreite:le] sous [Zwängung:sg]",
    "Risskraft (Zug)": "Force de fissuration (traction)",
    "Rissmoment (Biegung)": "[Rissmoment:Sg] ([Biegung:sg])",
    "Spannung-Dehnung-Analyse · {bezug}": "Analyse [Spannung:sg]-[Dehnung:sg] · {bezug}",
    "Stahlspannung quasi-ständig": "[Spannung:Sg] de l’acier, quasi permanent",
    "Stahlspannungsbegrenzung bei quasi-ständigen Lastfällen":
        "Limitation de [Spannung:le] de l’acier pour [Lastfall:les] quasi permanents",
    "Verformung (e_2d)": "[Verformung:Sg] (e_2d)",
    "Verhindern des Fliessens für häufige Lastfälle":
        "Prévention de l’écoulement pour [Lastfall:les] fréquents",
    "Widerstand (N_Rd)": "[Widerstand:Sg] (N_Rd)",
    "Wie das Holz rechnet – immer mit Bemessungswerten":
        "Comment [Holz:le] est calculé – toujours avec [Bemessungswert:des]",
    "Wie der Beton gerechnet wird": "Comment [Beton:le] est calculé",
    "Zwängung": "[Zwängung:Sg]",
    "Zwängung auf Normalkraft": "[Zwängung:Sg] en [Normalkraft:sg]",
    (
        "alle Rissnachweise: Riss bei Zwang, Stahlspannung quasi-ständig und Fliessen häufig. Hier"
        " geändert, ändert sie sich in allen dreien."):
        (
            "toutes [Nachweis:les] [Riss:des] : [Riss:sg] sous [Zwängung:sg], [Spannung:sg] de "
            "l’acier quasi permanent et écoulement fréquent. Modifiée ici, elle change dans les "
            "trois."),
    "auf {was}": "en {was}",
    "entfällt": "sans objet",
    "unter {was}": "sous {was}",
    "wirkt nur mit der Zwängung auf Normalkraft":
        "n’agit qu’avec [Zwängung:le] en [Normalkraft:sg]",
    "σ_s,adm nach Tab. 17 und ob «Fliessen häufig» gefordert ist":
        "σ_s,adm selon le tab. 17 et si « Écoulement, fréquent » est exigé",
    (
        "Dazu {n:kommt|kommen} {n} {n:Stelle|Stellen} aus dem Balkensystem, mit seinen eigenen "
        "Kombinationen gerechnet. Der Anteil gilt nur für die Lastfälle dieser Analyse."):
        (
            "S’y {n:ajoute|ajoutent} {n} {n:position|positions} [Balkensystem:du], "
            "{n:calculée|calculées} avec ses propres combinaisons. La part ne vaut que pour "
            "[Lastfall:les] de cette analyse."),
    "Kein eigener Lastfall.": "Aucun [Lastfall:sg] propre.",
}
