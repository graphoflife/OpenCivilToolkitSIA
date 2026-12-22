# Die Sätze aus web/js/nachweise*.js, Sprache «it»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "% der Tragsicherheitseinwirkungen": "% [Einwirkung:dei] della [Tragsicherheit:sg]",
    "Ableitung": "Derivazione",
    "Analyse entfernen": "Rimuovere l’analisi",
    "Anteil der Tragsicherheitseinwirkungen als häufig, in %":
        "Quota [Einwirkung:dei] della [Tragsicherheit:sg] assunta come frequente, in %",
    "Anteil der Tragsicherheitseinwirkungen als quasi-ständig, in %":
        "Quota [Einwirkung:dei] della [Tragsicherheit:sg] assunta come quasi permanente, in %",
    "Begrenzung auf 500 mm": "Limitazione a 500 mm",
    (
        "Beiwert k der Grenze x/d ≤ k · 435 N/mm² / f_yd (SIA 262:2025, 4.1.4.2.5); Vorgabe "
        "{vorgabe}, höchstens {hoechstens}"):
        (
            "Coefficiente k del limite x/d ≤ k · 435 N/mm² / f_yd (SIA 262:2025, 4.1.4.2.5); "
            "predefinito {vorgabe}, al massimo {hoechstens}"),
    "Bestimmt": "Determina",
    "Bestimmt σ_s,adm (Tab. 17)": "Determina σ_s,adm (tab. 17)",
    "Bezeichnung der Analyse": "Denominazione dell’analisi",
    "Bezeichnung des Knicknachweises": "Denominazione [Nachweis:del] all’[Knicken:sg]",
    "Bezeichnung des häufigen Lastfalls": "Denominazione [Lastfall:del] frequente",
    "Bezeichnung des quasi-ständigen Lastfalls": "Denominazione [Lastfall:del] quasi permanente",
    "Der Kern sucht die Materialien …": "Il motore di [Berechnung:sg] cerca [Material:i] …",
    "Duktilitätsnachweis": "[Nachweis:Sg] di [Duktilität:sg]",
    "Fliessen häufig": "Snervamento, frequente",
    "Gilt für": "Vale per",
    "Häufig": "Frequente",
    "Häufigen Lastfall entfernen": "Rimuovere [Lastfall:il] frequente",
    "Je Material": "Per [Material:sg]",
    "Knicknachweis entfernen": "Rimuovere [Nachweis:il] all’[Knicken:sg]",
    "Kriechzahl φ der Zwängung auf Biegung: E_c,eff = E_cm / (1 + φ)":
        "[Kriechzahl:Sg] φ [Zwängung:del] a [Biegung:sg]: E_c,eff = E_cm / (1 + φ)",
    "Kriechzahl φ – wirkt auf den ungerissenen Teil, präzise auch auf den gerissenen":
        (
            "[Kriechzahl:Sg] φ – agisce sulla parte non fessurata, con preciso anche su quella "
            "fessurata"),
    "Kriechzahl φ – wirkt nur präzise": "[Kriechzahl:Sg] φ – agisce solo con preciso",
    "Moment in {einheit}": "[Moment:Sg] in {einheit}",
    "Moment in {einheit}, festgehalten": "[Moment:Sg] in {einheit}, mantenuto fisso",
    "Nachweis gegen sprödes Versagen": "[Nachweis:Sg] contro [Bruch:il] fragile",
    "Noch kein Material im Querschnitt.": "Ancora nessun [Material:sg] [Querschnitt:nel].",
    "Noch kein häufiger Lastfall.": "Ancora [Lastfall:nessun] frequente.",
    "Noch kein quasi-ständiger Lastfall.": "Ancora [Lastfall:nessun] quasi permanente.",
    "Noch keine eingeschaltete Einwirkung der Tragsicherheit – abgeleitet wird nichts.":
        "Ancora [Einwirkung:nessun] della [Tragsicherheit:sg] attivata – non si deriva nulla.",
    "Normalkraft in {einheit} – Zug positiv": "[Normalkraft:Sg] in {einheit} – trazione positiva",
    "Nur die abgeleiteten Fälle.": "Solo i casi derivati.",
    "Quasi-ständig": "Quasi permanente",
    "Quasi-ständigen Lastfall entfernen": "Rimuovere [Lastfall:il] quasi permanente",
    "Randdehnung {rand} in {einheit} – Zug positiv":
        "[Dehnung:Sg] [Rand:al] {rand} in {einheit} – trazione positiva",
    "Riss bei Zwang": "[Riss:Sg] per [Zwängung:sg]",
    "Rissanforderung": "Requisito di fessurazione",
    (
        "Rissanforderung «{name}» → Tab. 17: kein Nachweis. Für den Nachweis oben «{erhoeht}» oder"
        " «{hoch}» wählen."):
        (
            "Requisito di fessurazione «{name}» → tab. 17: nessuna [Nachweis:sg]. Per "
            "[Nachweis:il] scegliere sopra «{erhoeht}» o «{hoch}»."),
    "Rissbreitenbegrenzung bei Zwang": "Limitazione [Rissbreite:del] per [Zwängung:sg]",
    "Risskraft (Zug)": "Forza di fessurazione (trazione)",
    "Rissmoment (Biegung)": "[Rissmoment:Sg] ([Biegung:sg])",
    "Spannung-Dehnung-Analyse · {bezug}": "Analisi [Spannung:sg]-[Dehnung:sg] · {bezug}",
    "Stahlspannung quasi-ständig": "[Spannung:Sg] nell’acciaio, quasi permanente",
    "Stahlspannungsbegrenzung bei quasi-ständigen Lastfällen":
        "Limitazione della [Spannung:sg] nell’acciaio per [Lastfall:i] quasi permanenti",
    "Verformung (e_2d)": "[Verformung:Sg] (e_2d)",
    "Verhindern des Fliessens für häufige Lastfälle":
        "Prevenzione dello snervamento per [Lastfall:i] frequenti",
    "Widerstand (N_Rd)": "[Widerstand:Sg] (N_Rd)",
    "Wie das Holz rechnet – immer mit Bemessungswerten":
        "Come viene calcolato [Holz:il] – sempre con [Bemessungswert:i]",
    "Wie der Beton gerechnet wird": "Come viene calcolato [Beton:il]",
    "Zwängung": "[Zwängung:Sg]",
    "Zwängung auf Normalkraft": "[Zwängung:Sg] a [Normalkraft:sg]",
    (
        "alle Rissnachweise: Riss bei Zwang, Stahlspannung quasi-ständig und Fliessen häufig. Hier"
        " geändert, ändert sie sich in allen dreien."):
        (
            "tutte [Nachweis:i] a fessurazione: [Riss:sg] per [Zwängung:sg], [Spannung:sg] "
            "nell’acciaio quasi permanente e snervamento frequente. Modificato qui, cambia in "
            "tutte e tre."),
    "auf {was}": "a {was}",
    "entfällt": "non richiesto",
    "unter {was}": "con {was}",
    "wirkt nur mit der Zwängung auf Normalkraft":
        "agisce solo con [Zwängung:il] a [Normalkraft:sg]",
    "σ_s,adm nach Tab. 17 und ob «Fliessen häufig» gefordert ist":
        "σ_s,adm secondo la tab. 17 e se «Snervamento, frequente» è richiesto",
    (
        "Dazu {n:kommt|kommen} {n} {n:Stelle|Stellen} aus dem Balkensystem, mit seinen eigenen "
        "Kombinationen gerechnet. Der Anteil gilt nur für die Lastfälle dieser Analyse."):
        (
            "Si {n:aggiunge|aggiungono} {n} {n:posizione|posizioni} [Balkensystem:del], "
            "{n:calcolata|calcolate} con le sue combinazioni. La quota vale solo per [Lastfall:i] "
            "di questa analisi."),
    "Kein eigener Lastfall.": "Nessun [Lastfall:sg] proprio.",
}
