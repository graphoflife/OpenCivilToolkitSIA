# Die Sätze aus opencivil/erdbeben/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Richtung": "Direction",
    "0.5 nach Vorgabe – verlangt ist eine mittlere Steifigkeit bis zum Fliessbeginn":
        "0.5 par défaut – est exigée [Steifigkeit:un] moyenne jusqu’au début de l’écoulement",
    "5 bis 20 m Lockergestein wie C oder D über steiferem Grund":
        "5 à 20 m de sol meuble comme C ou D sur un substratum plus rigide",
    "Angaben zum Gebäude": "Données [Gebäude:du]",
    "Anteil der ungerissenen Biegesteifigkeit": "Part de [Biegesteifigkeit:le] non fissurée",
    "Aufriss regelmässig": "Régulier en élévation",
    "Auslenkung des Dachs, die Gewichte waagrecht in {r} auf den Kern":
        (
            "[Verschiebung:Sg] de la toiture, les poids agissant horizontalement en {r} sur "
            "[Kern:le]"),
    "Beiwert der Nutzlast, quasi-ständig": "Coefficient de [Nutzlast:le], quasi permanent",
    "Erfüllungsgrad Ersatzkraftverfahren in {r}":
        "[Erfüllungsgrad:Sg] de [Ersatzkraftverfahren:le] en {r}",
    "Erfüllungsgrad Regelmässigkeit": "[Erfüllungsgrad:Sg] de la régularité",
    "Ersatzkraft in {r}": "[Ersatzkraft:Sg] en {r}",
    "Ersatzkraft in {r} mit q = 1.0": "[Ersatzkraft:Sg] en {r} avec q = 1.0",
    "Ersatzkraftverfahren": "[Ersatzkraftverfahren:Sg]",
    "Ersatzkraftverfahren – {gebaeude.name}": "[Ersatzkraftverfahren:Sg] – {gebaeude.name}",
    "Ersatzkräfte": "[Ersatzkraft:Pl]",
    "Fels, darüber höchstens 5 m Lockergestein": "Rocher, surmonté d’au plus 5 m de sol meuble",
    "Gewichte der Geschosse": "Poids [Geschoss:des]",
    "Grenze der Grundschwingzeit": "Limite de [Grundschwingzeit:le]",
    "Grundriss regelmässig": "Régulier en plan",
    "Grundschwingzeit": "[Grundschwingzeit:Sg]",
    "Grundschwingzeit in {r}": "[Grundschwingzeit:Sg] en {r}",
    "Grundschwingzeit in {r}, von Hand": "[Grundschwingzeit:Sg] en {r}, saisie à la main",
    "Höhe des Geschosses": "Hauteur de [Geschoss:le]",
    (
        "In {richtungen} ist q grösser als {q}, das Tragwerk also duktil bemessen (SIA 262:2025, "
        "4.3.9.3, Tabelle 15). Für schlanke Tragwände (h_w/l_w > 2) gilt dann 4.3.9.4: das Moment "
        "linear zwischen Fuss und Kopf, die Querkraft vergrössert für Überfestigkeit und höhere "
        "Eigenformen (95) – hier nicht gerechnet."):
        (
            "En {richtungen}, q est supérieur à {q}, [Tragwerk:le] est donc dimensionnée de "
            "manière ductile (SIA 262:2025, 4.3.9.3, tableau 15). Pour les [Wand:pl] porteuses "
            "élancées (h_w/l_w > 2), 4.3.9.4 s’applique alors : [Moment:le] linéaire entre pied et"
            " tête, [Querkraft:le] majoré pour la surrésistance et les modes propres supérieurs "
            "(95) – non calculé ici."),
    "Kern": "[Kern:Sg]",
    "Kippmoment am Fuss in {r} mit q = 1.0":
        "[Moment:Sg] de renversement au pied en {r} avec q = 1.0",
    (
        "Nicht gerechnet: die Torsion (16.5.2.7), die vertikale Komponente (16.5.4) und sekundäre "
        "Bauteile (16.7)."):
        (
            "Non calculés : [Torsion:le] (16.5.2.7), la composante verticale (16.5.4) et "
            "[Bauteil:les] secondaires (16.7)."),
    "Nutzlast des Geschosses": "[Nutzlast:Sg] de [Geschoss:le]",
    "Polygone": "Polygones",
    "Querschnittsanalyse «{self_gebaeude_kerne_g}»":
        "[Querschnittsanalyse:Sg] « {self_gebaeude_kerne_g} »",
    "Regelmässigkeit": "Régularité",
    "Richtung {r}": "Direction {r}",
    "Steifigkeit und Masse sind in zwei rechtwinkligen Richtungen etwa symmetrisch verteilt":
        (
            "[Steifigkeit:Le] et la masse sont réparties de façon à peu près symétrique dans deux "
            "directions orthogonales"),
    "Ständige Last des Geschosses": "[Last:Sg] permanente de [Geschoss:le]",
    (
        "T₁ = 2·√u: u ist die Auslenkung des Dachs, wenn die Gewichte der Geschosse waagrecht auf "
        "den Kern wirken (40)"):
        (
            "T₁ = 2·√u : u est [Verschiebung:le] de la toiture lorsque les poids [Geschoss:des] "
            "agissent horizontalement sur [Kern:le] (40)"),
    "T₁ je Richtung selbst angeben, etwa nach Rayleigh (16.5.2.3)":
        "Saisir soi-même T₁ par direction, p. ex. selon Rayleigh (16.5.2.3)",
    "Verhaltensbeiwert": "[Verhaltensbeiwert:Sg]",
    "Verhaltensbeiwert in {r}": "[Verhaltensbeiwert:Sg] en {r}",
    "Wohn- und Büroflächen 0.3; Versammlung und Verkauf 0.6; Lager 0.8; Dächer 0":
        (
            "Surfaces d’habitation et de bureaux 0.3 ; réunion et vente 0.6 ; entrepôts 0.8 ; "
            "toitures 0"),
    "Wohn-, Büro- und Gewerbebauten, Industrie, Parkhäuser – alle übrigen Bauwerke":
        (
            "[Gebäude:Pl] d’habitation, de bureaux et commerciaux, industrie, parkings – tous les "
            "autres [Bauwerk:pl]"),
    "Zone {s.zone.value}, Baugrund {s.baugrund.value}, BWK {s.bauwerksklasse.value}":
        (
            "Zone {s.zone.value}, [Baugrundklasse:sg] {s.baugrund.value}, [Bauwerksklasse:sg] "
            "{s.bauwerksklasse.value}"),
    "Zone {self.value}: a_gd = {self.a_gd:.1f} m/s²":
        "Zone {self.value} : a_gd = {self.a_gd:.1f} m/s²",
    "aus dem Kern": "à partir [Kern:du]",
    "das Gewicht nimmt nach oben zu, in {namen} (16.5.1.4)":
        "le poids augmente vers le haut, dans {namen} (16.5.1.4)",
    "den Kern": "[Kern:le]",
    "der Grundriss ist nicht regelmässig (16.5.1.3)":
        "[Gebäude:le] n’est pas régulier en plan (16.5.1.3)",
    "des Kerns «{daten.analyse}»": "[Kern:du] « {daten.analyse} »",
    "dichter bis mitteldichter Kies oder Sand, steifer Ton – mächtig":
        "gravier ou sable dense à moyennement dense, argile raide – de forte épaisseur",
    "die Decken sind in ihrer Ebene viel steifer als Wände und Stützen waagrecht":
        (
            "[Decke:les] sont, dans leur plan, beaucoup plus rigides que [Wand:les] et "
            "[Stütze:les] horizontalement"),
    "grössere Gebäude, viele Personen, Schulen, Spitäler ohne lebenswichtige Aufgabe":
        "[Gebäude:pl] plus grands, nombreuses personnes, écoles, hôpitaux sans fonction vitale",
    (
        "jede Wand, jeder Kern und Rahmen, der waagrechte Kräfte trägt, läuft ohne Unterbruch vom "
        "Fundament bis oben"):
        (
            "chaque [Wand:sg], [Kern:sg] et [Rahmen:sg] reprenant des forces horizontales est "
            "continu depuis [Fundament:le] jusqu’en haut"),
    "lebenswichtige Infrastruktur: Akutspitäler, Feuerwehr, Versorgung":
        "infrastructures vitales : hôpitaux de soins aigus, pompiers, approvisionnement",
    "lockere bis mitteldichte oder weiche bis steife Ablagerungen":
        "dépôts meubles à moyennement denses ou mous à raides",
    "nicht zulässig – Antwortspektrenverfahren (16.5.3.1)":
        "non admis – [Verfahren:sg] du spectre de réponse (16.5.3.1)",
    "sehr dichter Kies oder Sand, sehr steifer Ton – einige zehn Meter mächtig":
        (
            "gravier ou sable très dense, argile très raide – épaisseur de plusieurs dizaines de "
            "mètres"),
    "von Decke zu Decke, das unterste ab der Einspannung":
        "de [Decke:sg] à [Decke:sg], le plus bas depuis [Einspannung:le]",
    "was mit seiner Decke schwingt: Decke, halbe Wände darüber und darunter, Ausbau":
        (
            "ce qui vibre avec son [Decke:sg] : [Decke:le], la moitié [Wand:des] au-dessus et en "
            "dessous, second œuvre"),
    "{_was_kurz} von Teil {t.nummer} {wo}": "{_was_kurz} de la partie {t.nummer} {wo}",
    (
        "Je Teil des Kerns am Fuss in {r} – nach seinem Anteil an der Biegesteifigkeit; E_cm und "
        "η_EI gelten für alle gleich ({NACH_VORGABE})"):
        (
            "Par partie [Kern:du] au pied en {r} – selon sa part [Biegesteifigkeit:du] ; E_cm et "
            "η_EI sont les mêmes pour toutes ({NACH_VORGABE})"),
    (
        "Kräfte je Geschoss in {r} – V und M: Querkraft und Moment unter dem Geschoss, auf der "
        "Höhe der Decke darunter"):
        (
            "Forces par [Geschoss:sg] en {r} – V et M : [Querkraft:sg] et [Moment:sg] sous "
            "[Geschoss:le], au niveau [Decke:du] en dessous"),
    (
        "Stahlbeton nicht duktil: 1.5 mit Betonstahl A, 2.0 mit B oder C (SIA 262:2025, Tab. 14); "
        "duktil: 3.0 mit B, 4.0 mit C (Tab. 15). Stahlbau: SIA 263:2013, 4.9.1"):
        (
            "[Stahlbeton:Sg] non ductile : 1.5 avec [Betonstahl:sg] A, 2.0 avec B ou C (SIA "
            "262:2025, tab. 14) ; ductile : 3.0 avec B, 4.0 avec C (tab. 15). Construction "
            "métallique : SIA 263:2013, 4.9.1"),
    (
        "Steifigkeit, Widerstand und Masse der Geschosse bleiben nach oben gleich oder nehmen "
        "allmählich ab, ohne Sprung – Untergeschosse ausgenommen. Nimmt das Gewicht nach oben zu, "
        "sagt es die Rechnung selbst"):
        (
            "[Steifigkeit:Sg], [Widerstand:sg] et masse [Geschoss:des] restent constantes vers le "
            "haut ou diminuent progressivement, sans saut – sous-sols exceptés. Si le poids "
            "augmente vers le haut, [Berechnung:le] le signale lui-même"),
    (
        "der Grundriss ist kompakt: Einsprünge und Aussparungen messen zusammen höchstens 25 % der"
        " äusseren Abmessung in ihrer Richtung"):
        (
            "le plan est compact : retraits et [Aussparung:pl] mesurent ensemble au plus 25 % de "
            "la dimension extérieure dans leur direction"),
    "in {r} ist T₁ > 4·T_C (39)": "en {r}, T₁ > 4·T_C (39)",
    "{was}: {gruende}": "{was} : {gruende}",
    "der Aufriss ist nicht regelmässig (16.5.1.4)":
        "[Gebäude:le] n’est pas régulier en élévation (16.5.1.4)",
    "{gruende}.": "{gruende}.",
    "Erdbeben: {name}": "[Erdbeben:Sg] : {name}",
}
