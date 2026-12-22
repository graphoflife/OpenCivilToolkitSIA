# Die Sätze aus web/js/nachweise*.js, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "% der Tragsicherheitseinwirkungen": "% of the [Tragsicherheit:sg] [Einwirkung:pl]",
    "Ableitung": "Derived",
    "Analyse entfernen": "Remove analysis",
    "Anteil der Tragsicherheitseinwirkungen als häufig, in %":
        "Share of the [Tragsicherheit:sg] [Einwirkung:pl] taken as frequent, in %",
    "Anteil der Tragsicherheitseinwirkungen als quasi-ständig, in %":
        "Share of the [Tragsicherheit:sg] [Einwirkung:pl] taken as quasi-permanent, in %",
    "Begrenzung auf 500 mm": "Limit to 500 mm",
    (
        "Beiwert k der Grenze x/d ≤ k · 435 N/mm² / f_yd (SIA 262:2025, 4.1.4.2.5); Vorgabe "
        "{vorgabe}, höchstens {hoechstens}"):
        (
            "Factor k of the limit x/d ≤ k · 435 N/mm² / f_yd (SIA 262:2025, 4.1.4.2.5); default "
            "{vorgabe}, at most {hoechstens}"),
    "Bestimmt": "Determines",
    "Bestimmt σ_s,adm (Tab. 17)": "Determines σ_s,adm (Table 17)",
    "Bezeichnung der Analyse": "Name of the analysis",
    "Bezeichnung des Knicknachweises": "Name of the [Knicken:sg] [Nachweis:sg]",
    "Bezeichnung des häufigen Lastfalls": "Name of the frequent [Lastfall:sg]",
    "Bezeichnung des quasi-ständigen Lastfalls": "Name of the quasi-permanent [Lastfall:sg]",
    "Der Kern sucht die Materialien …":
        "The [Berechnung:sg] engine is looking up the [Material:pl] …",
    "Duktilitätsnachweis": "[Duktilität:Sg] [Nachweis:sg]",
    "Fliessen häufig": "Yielding, frequent",
    "Gilt für": "Applies to",
    "Häufig": "Frequent",
    "Häufigen Lastfall entfernen": "Remove frequent [Lastfall:sg]",
    "Je Material": "Per [Material:sg]",
    "Knicknachweis entfernen": "Remove [Knicken:sg] [Nachweis:sg]",
    "Kriechzahl φ der Zwängung auf Biegung: E_c,eff = E_cm / (1 + φ)":
        "[Kriechzahl:Sg] φ of the [Zwängung:sg] in [Biegung:sg]: E_c,eff = E_cm / (1 + φ)",
    "Kriechzahl φ – wirkt auf den ungerissenen Teil, präzise auch auf den gerissenen":
        "[Kriechzahl:Sg] φ – acts on the uncracked part, with precise also on the cracked part",
    "Kriechzahl φ – wirkt nur präzise": "[Kriechzahl:Sg] φ – acts only with precise",
    "Moment in {einheit}": "[Moment:Sg] in {einheit}",
    "Moment in {einheit}, festgehalten": "[Moment:Sg] in {einheit}, held fixed",
    "Nachweis gegen sprödes Versagen": "[Nachweis:Sg] against brittle [Bruch:sg]",
    "Noch kein Material im Querschnitt.": "No [Material:sg] in the [Querschnitt:sg] yet.",
    "Noch kein häufiger Lastfall.": "No frequent [Lastfall:sg] yet.",
    "Noch kein quasi-ständiger Lastfall.": "No quasi-permanent [Lastfall:sg] yet.",
    "Noch keine eingeschaltete Einwirkung der Tragsicherheit – abgeleitet wird nichts.":
        "No [Tragsicherheit:sg] [Einwirkung:sg] switched on yet – nothing is derived.",
    "Normalkraft in {einheit} – Zug positiv": "[Normalkraft:Sg] in {einheit} – tension positive",
    "Nur die abgeleiteten Fälle.": "Only the derived cases.",
    "Quasi-ständig": "Quasi-permanent",
    "Quasi-ständigen Lastfall entfernen": "Remove quasi-permanent [Lastfall:sg]",
    "Randdehnung {rand} in {einheit} – Zug positiv":
        "[Rand:Sg] [Dehnung:sg] {rand} in {einheit} – tension positive",
    "Riss bei Zwang": "[Riss:Sg] under [Zwängung:sg]",
    "Rissanforderung": "[Riss:Sg] requirement",
    (
        "Rissanforderung «{name}» → Tab. 17: kein Nachweis. Für den Nachweis oben «{erhoeht}» oder"
        " «{hoch}» wählen."):
        (
            "[Riss:Sg] requirement “{name}” → Table 17: no [Nachweis:sg]. For the [Nachweis:sg], "
            "choose “{erhoeht}” or “{hoch}” above."),
    "Rissbreitenbegrenzung bei Zwang": "Limitation of [Rissbreite:sg] under [Zwängung:sg]",
    "Risskraft (Zug)": "Cracking force (tension)",
    "Rissmoment (Biegung)": "[Rissmoment:Sg] ([Biegung:sg])",
    "Spannung-Dehnung-Analyse · {bezug}": "[Spannung:Sg]-[Dehnung:sg] analysis · {bezug}",
    "Stahlspannung quasi-ständig": "Steel [Spannung:sg], quasi-permanent",
    "Stahlspannungsbegrenzung bei quasi-ständigen Lastfällen":
        "Limitation of steel [Spannung:sg] for quasi-permanent [Lastfall:pl]",
    "Verformung (e_2d)": "[Verformung:Sg] (e_2d)",
    "Verhindern des Fliessens für häufige Lastfälle":
        "Prevention of yielding for frequent [Lastfall:pl]",
    "Widerstand (N_Rd)": "[Widerstand:Sg] (N_Rd)",
    "Wie das Holz rechnet – immer mit Bemessungswerten":
        "How the [Holz:sg] is computed – always with [Bemessungswert:pl]",
    "Wie der Beton gerechnet wird": "How the [Beton:sg] is computed",
    "Zwängung": "[Zwängung:Sg]",
    "Zwängung auf Normalkraft": "[Zwängung:Sg] in [Normalkraft:sg]",
    (
        "alle Rissnachweise: Riss bei Zwang, Stahlspannung quasi-ständig und Fliessen häufig. Hier"
        " geändert, ändert sie sich in allen dreien."):
        (
            "all [Riss:sg] [Nachweis:pl]: [Riss:sg] under [Zwängung:sg], steel [Spannung:sg] "
            "quasi-permanent and yielding frequent. Changed here, it changes in all three."),
    "auf {was}": "in {was}",
    "entfällt": "not required",
    "unter {was}": "under {was}",
    "wirkt nur mit der Zwängung auf Normalkraft":
        "acts only with the [Zwängung:sg] in [Normalkraft:sg]",
    "σ_s,adm nach Tab. 17 und ob «Fliessen häufig» gefordert ist":
        "σ_s,adm per Table 17 and whether “Yielding, frequent” is required",
    (
        "Dazu {n:kommt|kommen} {n} {n:Stelle|Stellen} aus dem Balkensystem, mit seinen eigenen "
        "Kombinationen gerechnet. Der Anteil gilt nur für die Lastfälle dieser Analyse."):
        (
            "In addition, {n} {n:position comes|positions come} from the [Balkensystem:sg], "
            "computed with its own combinations. The share applies only to the [Lastfall:pl] of "
            "this analysis."),
    "Kein eigener Lastfall.": "No own [Lastfall:sg].",
}
