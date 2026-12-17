# Die Sätze aus opencivil/erdbeben/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Richtung": "Direction",
    "0.5 nach Vorgabe – verlangt ist eine mittlere Steifigkeit bis zum Fliessbeginn":
        "0.5 by default – required is a mean [Steifigkeit:sg] up to the onset of yielding",
    "5 bis 20 m Lockergestein wie C oder D über steiferem Grund":
        "5 to 20 m of loose soil like C or D over a stiffer substratum",
    "Angaben zum Gebäude": "[Gebäude:Sg] data",
    "Anteil der ungerissenen Biegesteifigkeit": "Share of the uncracked [Biegesteifigkeit:sg]",
    "Aufriss regelmässig": "Regular in elevation",
    "Auslenkung des Dachs, die Gewichte waagrecht in {r} auf den Kern":
        "[Verschiebung:Sg] of the roof, the weights acting horizontally in {r} on the [Kern:sg]",
    "Beiwert der Nutzlast, quasi-ständig": "Coefficient of the [Nutzlast:sg], quasi-permanent",
    "Erfüllungsgrad Ersatzkraftverfahren in {r}":
        "[Erfüllungsgrad:Sg] of the [Ersatzkraftverfahren:sg] in {r}",
    "Erfüllungsgrad Regelmässigkeit": "[Erfüllungsgrad:Sg] of regularity",
    "Ersatzkraft in {r}": "[Ersatzkraft:Sg] in {r}",
    "Ersatzkraft in {r} mit q = 1.0": "[Ersatzkraft:Sg] in {r} with q = 1.0",
    "Ersatzkraftverfahren": "[Ersatzkraftverfahren:Sg]",
    "Ersatzkraftverfahren – {gebaeude.name}": "[Ersatzkraftverfahren:Sg] – {gebaeude.name}",
    "Ersatzkräfte": "[Ersatzkraft:Pl]",
    "Fels, darüber höchstens 5 m Lockergestein": "Rock, with at most 5 m of loose soil above",
    "Gewichte der Geschosse": "Weights of the [Geschoss:pl]",
    "Grenze der Grundschwingzeit": "Limit of the [Grundschwingzeit:sg]",
    "Grundriss regelmässig": "Regular in plan",
    "Grundschwingzeit": "[Grundschwingzeit:Sg]",
    "Grundschwingzeit in {r}": "[Grundschwingzeit:Sg] in {r}",
    "Grundschwingzeit in {r}, von Hand": "[Grundschwingzeit:Sg] in {r}, by hand",
    "Höhe des Geschosses": "[Geschoss:Sg] height",
    (
        "In {richtungen} ist q grösser als {q}, das Tragwerk also duktil bemessen (SIA 262:2025, "
        "4.3.9.3, Tabelle 15). Für schlanke Tragwände (h_w/l_w > 2) gilt dann 4.3.9.4: das Moment "
        "linear zwischen Fuss und Kopf, die Querkraft vergrössert für Überfestigkeit und höhere "
        "Eigenformen (95) – hier nicht gerechnet."):
        (
            "In {richtungen}, q is greater than {q}, so the [Tragwerk:sg] is designed to be "
            "ductile (SIA 262:2025, 4.3.9.3, Table 15). For slender structural [Wand:pl] (h_w/l_w "
            "> 2), 4.3.9.4 then applies: the [Moment:sg] linear between base and top, the "
            "[Querkraft:sg] increased for overstrength and higher modes (95) – not calculated "
            "here."),
    "Kern": "[Kern:Sg]",
    "Kippmoment am Fuss in {r} mit q = 1.0":
        "Overturning [Moment:sg] at the base in {r} with q = 1.0",
    (
        "Nicht gerechnet: die Torsion (16.5.2.7), die vertikale Komponente (16.5.4) und sekundäre "
        "Bauteile (16.7)."):
        (
            "Not calculated: [Torsion:sg] (16.5.2.7), the vertical component (16.5.4) and "
            "secondary [Bauteil:pl] (16.7)."),
    "Nutzlast des Geschosses": "[Nutzlast:Sg] of the [Geschoss:sg]",
    "Polygone": "Polygons",
    "Querschnittsanalyse «{self_gebaeude_kerne_g}»":
        "[Querschnittsanalyse:Sg] “{self_gebaeude_kerne_g}”",
    "Regelmässigkeit": "Regularity",
    "Richtung {r}": "Direction {r}",
    "Steifigkeit und Masse sind in zwei rechtwinkligen Richtungen etwa symmetrisch verteilt":
        (
            "[Steifigkeit:Sg] and mass are distributed roughly symmetrically in two orthogonal "
            "directions"),
    "Ständige Last des Geschosses": "Permanent [Last:sg] of the [Geschoss:sg]",
    (
        "T₁ = 2·√u: u ist die Auslenkung des Dachs, wenn die Gewichte der Geschosse waagrecht auf "
        "den Kern wirken (40)"):
        (
            "T₁ = 2·√u: u is the [Verschiebung:sg] of the roof when the weights of the "
            "[Geschoss:pl] act horizontally on the [Kern:sg] (40)"),
    "T₁ je Richtung selbst angeben, etwa nach Rayleigh (16.5.2.3)":
        "Enter T₁ per direction yourself, e.g. according to Rayleigh (16.5.2.3)",
    "Verhaltensbeiwert": "[Verhaltensbeiwert:Sg]",
    "Verhaltensbeiwert in {r}": "[Verhaltensbeiwert:Sg] in {r}",
    "Wohn- und Büroflächen 0.3; Versammlung und Verkauf 0.6; Lager 0.8; Dächer 0":
        "Residential and office areas 0.3; assembly and retail 0.6; storage 0.8; roofs 0",
    "Wohn-, Büro- und Gewerbebauten, Industrie, Parkhäuser – alle übrigen Bauwerke":
        (
            "Residential, office and commercial [Gebäude:pl], industry, car parks – all other "
            "[Bauwerk:pl]"),
    "Zone {s.zone.value}, Baugrund {s.baugrund.value}, BWK {s.bauwerksklasse.value}":
        (
            "Zone {s.zone.value}, [Baugrundklasse:sg] {s.baugrund.value}, [Bauwerksklasse:sg] "
            "{s.bauwerksklasse.value}"),
    "Zone {self.value}: a_gd = {self.a_gd:.1f} m/s²":
        "Zone {self.value}: a_gd = {self.a_gd:.1f} m/s²",
    "aus dem Kern": "from the [Kern:sg]",
    "das Gewicht nimmt nach oben zu, in {namen} (16.5.1.4)":
        "the weight increases upwards, in {namen} (16.5.1.4)",
    "den Kern": "the [Kern:sg]",
    "der Grundriss ist nicht regelmässig (16.5.1.3)":
        "the [Gebäude:sg] is not regular in plan (16.5.1.3)",
    "des Kerns «{daten.analyse}»": "of the [Kern:sg] “{daten.analyse}”",
    "dichter bis mitteldichter Kies oder Sand, steifer Ton – mächtig":
        "dense to medium-dense gravel or sand, stiff clay – thick",
    "die Decken sind in ihrer Ebene viel steifer als Wände und Stützen waagrecht":
        (
            "the [Decke:pl] are much stiffer in their own plane than [Wand:pl] and [Stütze:pl] "
            "horizontally"),
    "grössere Gebäude, viele Personen, Schulen, Spitäler ohne lebenswichtige Aufgabe":
        "larger [Gebäude:pl], many people, schools, hospitals without a vital function",
    (
        "jede Wand, jeder Kern und Rahmen, der waagrechte Kräfte trägt, läuft ohne Unterbruch vom "
        "Fundament bis oben"):
        (
            "every [Wand:sg], [Kern:sg] and [Rahmen:sg] carrying horizontal forces runs without "
            "interruption from the [Fundament:sg] to the top"),
    "lebenswichtige Infrastruktur: Akutspitäler, Feuerwehr, Versorgung":
        "vital infrastructure: acute-care hospitals, firefighting services, utilities",
    "lockere bis mitteldichte oder weiche bis steife Ablagerungen":
        "loose to medium-dense or soft to stiff deposits",
    "nicht zulässig – Antwortspektrenverfahren (16.5.3.1)":
        "not permitted – response spectrum [Verfahren:sg] (16.5.3.1)",
    "sehr dichter Kies oder Sand, sehr steifer Ton – einige zehn Meter mächtig":
        "very dense gravel or sand, very stiff clay – several tens of metres thick",
    "von Decke zu Decke, das unterste ab der Einspannung":
        "from [Decke:sg] to [Decke:sg], the lowest from the [Einspannung:sg]",
    "was mit seiner Decke schwingt: Decke, halbe Wände darüber und darunter, Ausbau":
        (
            "what vibrates with its [Decke:sg]: the [Decke:sg], half the [Wand:pl] above and "
            "below, finishes"),
    "{_was_kurz} von Teil {t.nummer} {wo}": "{_was_kurz} of part {t.nummer} {wo}",
    (
        "Je Teil des Kerns am Fuss in {r} – nach seinem Anteil an der Biegesteifigkeit; E_cm und "
        "η_EI gelten für alle gleich ({NACH_VORGABE})"):
        (
            "Per part of the [Kern:sg] at the base in {r} – according to its share of the "
            "[Biegesteifigkeit:sg]; E_cm and η_EI are the same for all ({NACH_VORGABE})"),
    (
        "Kräfte je Geschoss in {r} – V und M: Querkraft und Moment unter dem Geschoss, auf der "
        "Höhe der Decke darunter"):
        (
            "Forces per [Geschoss:sg] in {r} – V and M: [Querkraft:sg] and [Moment:sg] below the "
            "[Geschoss:sg], at the level of the [Decke:sg] beneath"),
    (
        "Stahlbeton nicht duktil: 1.5 mit Betonstahl A, 2.0 mit B oder C (SIA 262:2025, Tab. 14); "
        "duktil: 3.0 mit B, 4.0 mit C (Tab. 15). Stahlbau: SIA 263:2013, 4.9.1"):
        (
            "[Stahlbeton:Sg] non-ductile: 1.5 with [Betonstahl:sg] A, 2.0 with B or C (SIA "
            "262:2025, Table 14); ductile: 3.0 with B, 4.0 with C (Table 15). Steel construction: "
            "SIA 263:2013, 4.9.1"),
    (
        "Steifigkeit, Widerstand und Masse der Geschosse bleiben nach oben gleich oder nehmen "
        "allmählich ab, ohne Sprung – Untergeschosse ausgenommen. Nimmt das Gewicht nach oben zu, "
        "sagt es die Rechnung selbst"):
        (
            "[Steifigkeit:Sg], [Widerstand:sg] and mass of the [Geschoss:pl] remain constant "
            "upwards or decrease gradually, without a jump – basements excepted. If the weight "
            "increases upwards, the [Berechnung:sg] itself says so"),
    (
        "der Grundriss ist kompakt: Einsprünge und Aussparungen messen zusammen höchstens 25 % der"
        " äusseren Abmessung in ihrer Richtung"):
        (
            "the [Grundriss:sg] is compact: setbacks and [Aussparung:pl] together measure at most "
            "25 % of the outer dimension in their direction"),
    "in {r} ist T₁ > 4·T_C (39)": "in {r}, T₁ > 4·T_C (39)",
    "{was}: {gruende}": "{was}: {gruende}",
    "der Aufriss ist nicht regelmässig (16.5.1.4)":
        "the [Gebäude:sg] is not regular in elevation (16.5.1.4)",
    "{gruende}.": "{gruende}.",
    "Erdbeben: {name}": "[Erdbeben:Sg]: {name}",
}
