"""
opencivil/core/sprache/fr/woerter.py -- die Fachbegriffe auf Französisch.

VERANTWORTUNG:
Zu jedem Begriff des Lexikons (:mod:`opencivil.core.sprache.lexikon`) sein
Wort, mit Quelle; was unsicher ist, sagt ``unsicher``. Die Seite «Lexikon»
im Notizbuch zeigt sie.
"""

from __future__ import annotations

from typing import Dict

from opencivil.core.sprache.formen import Wort

#: Die Begriffe des Lexikons, je nach ihrer deutschen Einzahl.
WOERTER: Dict[str, Wort] = {
    "Beton": Wort(
        "béton", "bétons", "m",
        quelle=(
                   "https://www.dlubal.com/fr/solutions/normes/normes-suisses-sia («en béton armé "
                   "selon la SIA 262»); https://www.astra.admin.ch/astra/fr/home/services/dokument"
                   "e-nationalstrassen/standards-pour-les-routes-nationales/2--ouvrages-d-art0.htm"
                   "l («Ponts mixtes acier-béton»); Wikidata (wbgetentities) Q22657")),
    "Betonstahl": Wort(
        "acier d’armature", "aciers d’armature", "m",
        quelle=(
                   "https://www.dlubal.com/fr/support-et-formation/support/fonctionnalites-de-prod"
                   "uit/000139 («types de bétons et d’armatures suisses»); Wikidata "
                   "(wbgetentities) Q150425 (armature)"),
        unsicher=(
                     "Die Wendung «acier d’armature» nur in Suchauszügen (EPFL, PDF nicht "
                     "geöffnet) gesehen; die gelesene Dlubal-Seite schreibt nur «armatures».")),
    "Baustahl": Wort(
        "acier de construction", "aciers de construction", "m",
        quelle=(
                   "Wikidata (wbgetentities) Q725158 (frwiki «Acier de construction»; Label «acier"
                   " de structure»)"),
        unsicher=(
                     "Wikidata-Label «acier de structure»; frwiki-Titel «Acier de construction» – "
                     "dieser bleibt.")),
    "Spannstahl": Wort(
        "acier de précontrainte", "aciers de précontrainte", "m",
        quelle=(
                   "https://www.astra.admin.ch/astra/fr/home/services/dokumente-nationalstrassen/s"
                   "tandards-pour-les-routes-nationales/2--ouvrages-d-art0.html («câbles de "
                   "précontrainte», «précontrainte externe»)"),
        unsicher=(
                     "Die ganze Wendung nur im Suchauszug eines EPFL-Kurses (PDF, nicht geöffnet) "
                     "gesehen; ASTRA belegt nur «précontrainte».")),
    "Holz": Wort(
        "bois", "bois", "m",
        quelle=(
                   "https://www.dlubal.com/fr/solutions/normes/normes-suisses-sia («Vérification "
                   "du bois selon la SIA 265»); Wikidata (wbgetentities) Q287"),
        unsicher=(
                     "SIA-265-Titel «Construction en bois» nur im Suchauszug (CRB, Lignum; PDF "
                     "nicht geöffnet).")),
    "Profilblechstahl": Wort(
        "acier pour tôles profilées", "aciers pour tôles profilées", "m",
        quelle=(
                   "https://www.boutique.afnor.org/en-gb/standard/p22391/composite-construction-eu"
                   "rocode-4-design-of-composite-steel-and-concrete-st/fa038515/56414 («Dalles "
                   "mixtes avec tôles profilées en acier»)"),
        unsicher=(
                     "Belegt ist nur «tôles profilées en acier» (EN 1994 fr, AFNOR); die "
                     "Zusammensetzung «acier pour …» nicht.")),
    "Flüssigkeit": Wort(
        "liquide", "liquides", "m",
        quelle="Wikidata (wbgetentities) Q11435",
        unsicher="Keine Schweizer Quelle; allgemeiner Wortschatz."),
    "Mauerwerk": Wort(
        "maçonnerie", "maçonneries", "f",
        quelle=(
                   "https://www.dlubal.com/fr/produits/rfem-calcul-par-elements-finis/modules-pour"
                   "-rfem-6/verification/verification-de-la-maconnerie («Vérification de la "
                   "maçonnerie»); Wikidata (wbgetentities) Q272999"),
        unsicher=(
                     "SIA-266-Titel «Construction en maçonnerie» nur im Suchauszug (CRB; PDF nicht"
                     " geöffnet).")),
    "Boden": Wort(
        "sol", "sols", "m",
        quelle="SIA 267:2013, 1.1, S. 9 («Boden»: sol, terreno sciolto, soil, ground)"),

    # Nachgeschlagen in öffentlichen Quellen (Schritt 6.8); die Seite «Lexikon» zeigt sie.
    "Wand": Wort(
        "paroi", "parois", "f",
        quelle="BAFU/OFEV (bafu.admin.ch, Erdbeben, «parois porteuses»)",
        unsicher=(
                     "Schweizer Fachsprache «paroi» (Beton); Wikidata-Label «mur», üblich für "
                     "Mauerwerk (SIA 266)")),
    "Platte": Wort(
        "dalle", "dalles", "f",
        quelle="EPFL/Muttoni, Poinçonnement des dalles (infoscience-Suche)"),
    "Decke": Wort(
        "plancher", "planchers", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; in der Schweiz oft auch «dalle»;"
                     " «plancher» trennt von Platte")),
    "Stütze": Wort(
        "colonne", "colonnes", "f",
        quelle="Schweizer Sprachgebrauch (Schöck CH, EPFL Poinçonnement: «tête de colonne»)",
        unsicher="in Frankreich und EN 1992 FR «poteau» (m)"),
    "Stab": Wort("barre", "barres", "f", quelle="Wikipedia fr «Barre (statique)» via Wikidata"),
    "Balken": Wort(
        "poutre", "poutres", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikidata verlinkt «Poutrelle» "
                     "(Walzträger), nicht gemeint")),
    "Träger": Wort(
        "poutre", "poutres", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; gleich wie Balken; zur "
                     "Unterscheidung «poutre maîtresse» oder «sommier»")),
    "Pfeiler": Wort(
        "pilier", "piliers", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Label «pilier»)",
        unsicher="Wandpfeiler zwischen Öffnungen auch «trumeau» (m)"),
    "Fundament": Wort(
        "fondation", "fondations", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; Einzelfundament: «semelle» (f)"),
    "Pfahl": Wort(
        "pieu", "pieux", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Pieu (construction))"),
    "Knoten": Wort(
        "nœud", "nœuds", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Nœud (statique))"),
    "Lager": Wort(
        "appareil d’appui", "appareils d’appui", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Appareil d’appui)"),
    "Auflager": Wort(
        "appui", "appuis", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Appui (statique))"),
    "Gelenk": Wort(
        "articulation", "articulations", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Einspannung": Wort(
        "encastrement", "encastrements", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Kragarm": Wort(
        "porte-à-faux", "porte-à-faux", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)",
        unsicher="auch «console» (f)"),
    "Durchlaufträger": Wort(
        "poutre continue", "poutres continues", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Rahmen": Wort(
        "cadre", "cadres", "m",
        quelle="Schweizer Sprachgebrauch (EPFL), nicht online bestätigt",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; in Frankreich üblich «portique» "
                     "(m); Schweizer Quelle nicht gelesen")),
    "Fachwerk": Wort(
        "treillis", "treillis", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Fachwerkmodell": Wort(
        "modèle bielles-tirants", "modèles bielles-tirants", "m",
        quelle="EPFL-Sprachgebrauch (Muttoni), EN 1992 FR; nicht online gelesen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «modèle de treillis» (m), "
                     "näher am deutschen Wort; keine gelesene Quelle")),
    "Scheibe": Wort(
        "voile", "voiles", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Alternativen «paroi» (Schweiz, "
                     "Wandscheibe), «poutre-cloison» (wandartiger Träger); «voile» auch Schale")),
    "Schubwand": Wort(
        "paroi de contreventement", "parois de contreventement", "f",
        quelle="BAFU/OFEV-Dokumentation Erdbeben (Suchergebnisse: parois, contreventement)",
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; in Frankreich «voile de "
                     "contreventement» (m)")),
    "Kern": Wort(
        "noyau", "noyaux", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff; voll «noyau de contreventement»")),
    "Geschoss": Wort("étage", "étages", "m", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Gebäude": Wort(
        "bâtiment", "bâtiments", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it); BAFU/OFEV"),
    "Bauwerk": Wort("ouvrage", "ouvrages", "m", quelle="BAFU/OFEV (classe d’ouvrage, SIA 261)"),
    "Tragwerk": Wort(
        "structure porteuse", "structures porteuses", "f",
        quelle=(
                   "SIA 260/261 fr/it-Titel (structures porteuses / strutture portanti), "
                   "Suchergebnisse hes-so, dinmedia"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Bauteil": Wort(
        "élément de construction", "éléments de construction", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «élément structural»; "
                     "Schweizer Gebrauch nicht online bestätigt")),
    "Querschnitt": Wort(
        "section", "sections", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; voll «section transversale»"),
    "Profil": Wort(
        "profilé", "profilés", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Acier profilé)"),
    "Rohr": Wort(
        "tube", "tubes", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; als Querschnitt «profil creux» (m)"),
    "Blech": Wort("tôle", "tôles", "f", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Flansch": Wort(
        "aile", "ailes", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikidata nennt «bride» "
                     "(Rohrflansch, nicht gemeint); Alternative «semelle» (f)")),
    "Steg": Wort(
        "âme", "âmes", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Fahnenblech": Wort(
        "plat d’attache", "plats d’attache", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen; auch «éclisse d’âme» oder «gousset»"),
    "Stirnplatte": Wort(
        "platine d’about", "platines d’about", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «plaque d’about»"),
    "Ausklinkung": Wort(
        "grugeage", "grugeages", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «entaille»"),
    "Rahmenknoten": Wort(
        "nœud de cadre", "nœuds de cadre", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; in Frankreich «nœud de portique»"),
    "Trägerstoss": Wort(
        "joint de poutre", "joints de poutre", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «éclissage», «aboutage»"),
    "Stützenstoss": Wort(
        "joint de colonne", "joints de colonne", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; in Frankreich «joint de poteau»"),
    "Schubfeld": Wort(
        "panneau d’âme", "panneaux d’âme", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «panneau de cisaillement»"),
    "Stegblech": Wort(
        "doublure d’âme", "doublures d’âme", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «plat de renfort d’âme»"),
    "Steife": Wort(
        "raidisseur", "raidisseurs", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; die Rippe im Stahlbau"),
    "Knotenblech": Wort(
        "gousset", "goussets", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Winkelprofil": Wort(
        "cornière", "cornières", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schwerachse": Wort(
        "axe de gravité", "axes de gravité", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «axe neutre»"),
    "Systemlinie": Wort(
        "ligne de système", "lignes de système", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «ligne d’épure»"),
    "Schraube": Wort(
        "boulon", "boulons", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; «vis» meint die Schraube ohne Mutter"),
    "Schraubenbild": Wort(
        "groupe de boulons", "groupes de boulons", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Lochleibung": Wort(
        "pression latérale", "pressions latérales", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen; in Frankreich «pression diamétrale»"),
    "Naht": Wort(
        "soudure", "soudures", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «cordon de soudure»"),
    "Kehlnaht": Wort(
        "soudure d’angle", "soudures d’angle", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «cordon d’angle»"),
    "Lasche": Wort(
        "couvre-joint", "couvre-joints", "m",
        quelle="gängige Fachsprache, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «éclisse»"),
    "Stabdübel": Wort(
        "broche", "broches", "f",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch (EN 1995: broches)"),
    "Schlitzblech": Wort(
        "tôle insérée", "tôles insérées", "f",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen; auch «plaque en âme» oder «ferrure intérieure»"),
    "Vollgewindeschraube": Wort(
        "vis à filetage total", "vis à filetage total", "f",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Balkenschuh": Wort(
        "sabot de charpente", "sabots de charpente", "m",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Winkelverbinder": Wort(
        "équerre", "équerres", "f",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Hirnholz": Wort(
        "bois de bout", "bois de bout", "m",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Querzug": Wort(
        "traction perpendiculaire au fil", "tractions perpendiculaires au fil", "f",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Querdruck": Wort(
        "compression perpendiculaire au fil", "compressions perpendiculaires au fil", "f",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schwelle": Wort(
        "sablière basse", "sablières basses", "f",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «semelle», «lisse basse»"),
    "Versatz": Wort(
        "embrèvement", "embrèvements", "m",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «assemblage par embrèvement»"),
    "Stützenfuss": Wort(
        "pied de colonne", "pieds de colonne", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen; in Frankreich «pied de poteau»"),
    "Köcher": Wort(
        "encuvement", "encuvements", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen"),
    "Konsole": Wort(
        "console courte", "consoles courtes", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen"),
    "Zugband": Wort(
        "tirant", "tirants", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen"),
    "Ankerplatte": Wort(
        "plaque d’ancrage", "plaques d’ancrage", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen"),
    "Lagerplatte": Wort(
        "plaque d’appui", "plaques d’appui", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen"),
    "Fussplatte": Wort(
        "plaque d’assise", "plaques d’assise", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen; auch «platine»; aus Stahl, die einer Stützmauer heisst «semelle»"),
    "Betonierfuge": Wort(
        "joint de bétonnage", "joints de bétonnage", "m",
        quelle="gängige Fachsprache im Betonbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «reprise de bétonnage»"),
    "Anschlussbewehrung": Wort(
        "armature en attente", "armatures en attente", "f",
        quelle="gängige Fachsprache im Betonbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «fers en attente»"),
    "Ankerschraube": Wort(
        "tige d’ancrage", "tiges d’ancrage", "f",
        quelle="gängige Fachsprache im Stahlbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «boulon d’ancrage»"),
    "Knagge": Wort(
        "bêche", "bêches", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen; auch «bêche d’ancrage»"),
    "Rippe": Wort(
        "nervure", "nervures", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikidata verlinkt die "
                     "anatomische Rippe; «nervure» ist der Baubegriff")),
    "Gewölbe": Wort("voûte", "voûtes", "f", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Sturz": Wort(
        "linteau", "linteaux", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Öffnung": Wort(
        "ouverture", "ouvertures", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Aussparung": Wort(
        "évidement", "évidements", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; EN 1992 FR «ouverture»; «trémie»"
                     " (f) für Deckendurchbrüche")),
    "Verbundstütze": Wort(
        "colonne mixte", "colonnes mixtes", "f",
        quelle="wie Stütze; SIA 264 fr «construction mixte»",
        unsicher="EN 1994 FR «poteau mixte» (m)"),
    "Blechverbunddecke": Wort(
        "dalle mixte", "dalles mixtes", "f",
        quelle="EPFL Infoscience 115794, Crisinel «Dalles mixtes acier-béton» (SIA D 0127)"),
    "Stützstreifen": Wort(
        "bande d’appui", "bandes d’appui", "f",
        quelle="Graitec FR, méthode des bandes",
        unsicher="EN 1992 FR (Febelcem) «bande sur appuis»; keine Schweizer Quelle gelesen"),
    "Plattenrand": Wort(
        "bord de dalle", "bords de dalle", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Spannweite": Wort(
        "portée", "portées", "f",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Feld": Wort(
        "travée", "travées", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Achse": Wort(
        "axe", "axes", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Rand": Wort(
        "bord", "bords", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Ecke": Wort(
        "angle", "angles", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «coin» (m); «angle» wie in "
                     "«colonne d’angle»")),
    "Kante": Wort(
        "arête", "arêtes", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Stahlbeton": Wort(
        "béton armé", "bétons armés", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Spannbeton": Wort(
        "béton précontraint", "bétons précontraints", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Label)"),
    "Einwirkung": Wort(
        "action", "actions", "f",
        quelle="SIA 261 Titel fr/it (Einwirkungen / Actions / Azioni)"),
    "Last": Wort(
        "charge", "charges", "f",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Lastfall": Wort(
        "cas de charge", "cas de charge", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Lastkombination": Wort(
        "combinaison de charges", "combinaisons de charges", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; SIA und Eurocode sprechen meist "
                     "von «combinaison d’actions»; für eine Kombination von Lastfällen in der "
                     "Software passt «combinaison de charges».")),
    "Eigengewicht": Wort(
        "poids propre", "poids propres", "m",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Nutzlast": Wort(
        "charge utile", "charges utiles", "f",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikipedia-Link nennt «charge "
                     "vive» (kanadisch); Schweiz und Eurocode: «charge utile».")),
    "Auflast": Wort(
        "surcharge", "surcharges", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Einflussbreite": Wort(
        "largeur d’influence", "largeurs d’influence", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Flächenlast": Wort(
        "charge surfacique", "charges surfaciques", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Alternative «charge répartie» "
                     "(aber ohne Bezug auf die Fläche).")),
    "Linienlast": Wort(
        "charge linéique", "charges linéiques", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Einzellast": Wort(
        "charge ponctuelle", "charges ponctuelles", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Alternative «charge concentrée» "
                     "(Eurocode-Wortlaut).")),
    "Raumlast": Wort(
        "charge volumique", "charges volumiques", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Querlast": Wort(
        "charge transversale", "charges transversales", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Wind": Wort(
        "vent", "vents", "m",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schnee": Wort(
        "neige", "neiges", "f",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schneelast": Wort(
        "charge de neige", "charges de neige", "f",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Dach": Wort(
        "toiture", "toitures", "f",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; Auch «toit» (m)."),
    "Flachdach": Wort(
        "toiture plate", "toitures plates", "f",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Satteldach": Wort(
        "toiture à deux versants", "toitures à deux versants", "f",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; In der Schweiz auch «toit à deux pans»."),
    "Pultdach": Wort(
        "toiture à un versant", "toitures à un versant", "f",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; In der Schweiz auch «toit à un pan»."),
    "First": Wort(
        "faîte", "faîtes", "m",
        quelle="Fachgebrauch Hochbau (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; Auch «faîtage»."),
    "Schneefang": Wort(
        "pare-neige", "pare-neige", "m",
        quelle="Fachgebrauch Hochbau (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; Auch «arrêt de neige»."),
    "Staudruck": Wort(
        "pression dynamique", "pressions dynamiques", "f",
        quelle="EN 1991-1-4, Titel und Begriffe (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Windlast": Wort(
        "charge de vent", "charges de vent", "f",
        quelle="EN 1991-1-4, Titel und Begriffe (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Geländekategorie": Wort(
        "catégorie de terrain", "catégories de terrain", "f",
        quelle="EN 1991-1-4, Titel und Begriffe (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Giebel": Wort(
        "mur pignon", "murs pignons", "m",
        quelle="Fachgebrauch Hochbau (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Meereshöhe": Wort(
        "altitude", "altitudes", "f",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Erdbeben": Wort(
        "séisme", "séismes", "m",
        quelle="https://www.bafu.admin.ch/fr/nouvelles-constructions"),
    "Ersatzkraft": Wort(
        "force de remplacement", "forces de remplacement", "f",
        quelle="BAFU/EPFL/Lignum-Dokumente zu SIA 261 (Suchtreffer)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Ersatzkraftverfahren": Wort(
        "méthode des forces de remplacement", "méthodes des forces de remplacement", "f",
        quelle="BAFU/EPFL/Lignum-Dokumente zu SIA 261 (Suchtreffer)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Brand": Wort(
        "incendie", "incendies", "m",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Moment": Wort(
        "moment", "moments", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Biegemoment": Wort(
        "moment de flexion", "moments de flexion", "m",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Auch «moment fléchissant» "
                     "gebräuchlich.")),
    "Normalkraft": Wort(
        "effort normal", "efforts normaux", "m",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Querkraft": Wort(
        "effort tranchant", "efforts tranchants", "m",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Torsion": Wort(
        "torsion", "torsion", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Torsionsmoment": Wort(
        "moment de torsion", "moments de torsion", "m",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Biegung": Wort(
        "flexion", "flexion", "f",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schub": Wort(
        "cisaillement", "cisaillement", "m",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schubfluss": Wort(
        "flux de cisaillement", "flux de cisaillement", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Längsschub": Wort(
        "cisaillement longitudinal", "cisaillement longitudinal", "m",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schnittgrösse": Wort(
        "effort intérieur", "efforts intérieurs", "m",
        quelle="Kursunterlagen Mechanik fr (Suchtreffer)",
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; Auch «sollicitation» (f) gebräuchlich, "
                     "besonders für die Bemessungswerte.")),
    "Auflagerkraft": Wort(
        "réaction d’appui", "réactions d’appui", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Druckkraft": Wort(
        "force de compression", "forces de compression", "f",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Zugkraft": Wort(
        "force de traction", "forces de traction", "f",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Spannung": Wort(
        "contrainte", "contraintes", "f",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Schubspannung": Wort(
        "contrainte de cisaillement", "contraintes de cisaillement", "f",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Dehnung": Wort(
        "déformation spécifique", "déformations spécifiques", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Eurocode-Französisch "
                     "«déformation relative»; im Schweizer Betonbau für Zug auch «allongement», "
                     "für Druck «raccourcissement». «déformation spécifique» grenzt von "
                     "«déformation» (Verformung) ab.")),
    "Krümmung": Wort("courbure", "courbures", "f", quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Verformung": Wort(
        "déformation", "déformations", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Durchbiegung": Wort("flèche", "flèches", "f", quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Verschiebung": Wort(
        "déplacement", "déplacements", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Verdrehung": Wort(
        "rotation", "rotations", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Setzung": Wort(
        "tassement", "tassements", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Vorspannung": Wort(
        "précontrainte", "précontraintes", "f",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Zwängung": Wort(
        "déformation imposée", "déformations imposées", "f",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Trifft eher die Ursache; für die"
                     " Kräfte auch «efforts de contrainte» bzw. «sollicitation due aux "
                     "déformations empêchées». Kein Schweizer Beleg gefunden.")),
    "Kriechen": Wort(
        "fluage", "fluage", "m",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Kriechzahl": Wort(
        "coefficient de fluage", "coefficients de fluage", "m",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schwinden": Wort("retrait", "retrait", "m", quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Grundschwingzeit": Wort(
        "période fondamentale de vibration", "périodes fondamentales de vibration", "f",
        quelle="Eurocode-Terminologie EN 1998-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Ausmitte": Wort(
        "excentricité", "excentricités", "f",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Querschnittskern": Wort(
        "noyau central", "noyaux centraux", "m",
        quelle="Fachgebrauch (fr.); nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Ersatzimperfektion": Wort(
        "imperfection équivalente", "imperfections équivalentes", "f",
        quelle="EN 1993-1-1 fr (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Gleichgewicht": Wort(
        "équilibre", "équilibres", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Erddruck": Wort(
        "pression des terres", "pressions des terres", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Der aktive Erddruck heisst "
                     "«poussée des terres», der passive «butée»; «pression des terres» ist der "
                     "Oberbegriff.")),
    "Nachweis": Wort(
        "vérification", "vérifications", "f",
        quelle=(
                   "https://iate.europa.eu/entry/result/1399504; EPFL IBETON, Kursbeschreibungen "
                   "und «Introduction à la norme SIA 262» (Suchauszug)")),
    "Tragsicherheit": Wort(
        "sécurité structurale", "sécurité structurale", "f",
        quelle=(
                   "EPFL IBETON, Kursbeschreibungen und «Introduction à la norme SIA 262» "
                   "(Suchauszug); SIA 462 fr. Titel"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Gebrauchstauglichkeit": Wort(
        "aptitude au service", "aptitude au service", "f",
        quelle=(
                   "https://iate.europa.eu/entry/result/1452358; EPFL IBETON, Kursbeschreibungen "
                   "und «Introduction à la norme SIA 262» (Suchauszug)")),
    "Widerstand": Wort(
        "résistance", "résistances", "f",
        quelle="https://iate.europa.eu/entry/result/1406084"),
    "Biegewiderstand": Wort(
        "résistance à la flexion", "résistances à la flexion", "f",
        quelle=(
                   "https://edu.epfl.ch/coursebook/fr/structures-en-metal-CIVIL-235 (flexion); "
                   "keine öffentliche Quelle gelesen, übliche Fachsprache"),
        unsicher=(
                     "IATE 1486635 nennt «force d’inertie à la flexion» – offensichtlich falsch; "
                     "gewählt die übliche Form.")),
    "Querkraftwiderstand": Wort(
        "résistance à l’effort tranchant", "résistances à l’effort tranchant", "f",
        quelle=(
                   "https://edu.epfl.ch/coursebook/fr/structures-en-metal-CIVIL-235 (effort "
                   "tranchant)")),
    "Durchstanzwiderstand": Wort(
        "résistance au poinçonnement", "résistances au poinçonnement", "f",
        quelle=(
                   "https://www.dlubal.com/fr/support-et-formation/support/base-de-connaissance/00"
                   "2045")),
    "Normalkraftwiderstand": Wort(
        "résistance à l’effort normal", "résistances à l’effort normal", "f",
        quelle="https://edu.epfl.ch/coursebook/fr/structures-en-metal-CIVIL-235 (effort normal)"),
    "Bemessungswert": Wort(
        "valeur de dimensionnement", "valeurs de dimensionnement", "f",
        quelle=(
                   "EPFL IBETON, Kursbeschreibungen und «Introduction à la norme SIA 262» "
                   "(Suchauszug); ETH-Vergleich SIA 260/EN 1990 (Suchauszug)"),
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; Schweizer Form aus Suchauszügen; "
                     "Eurocode: «valeur de calcul».")),
    "Mittelwert": Wort(
        "valeur moyenne", "valeurs moyennes", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher=(
                     "Kein eigener Beleg gelesen (Allgemeinsprache, z. B. f_ctm «valeur moyenne de"
                     " la résistance à la traction»).")),
    "charakteristischer Wert": Wort(
        "valeur caractéristique", "valeurs caractéristiques", "f",
        quelle="https://iate.europa.eu/entry/result/1452367"),
    "Widerstandsbeiwert": Wort(
        "coefficient de résistance", "coefficients de résistance", "m",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher=(
                     "SIA-Wortlaut für γ_M nicht an einer lesbaren Seite bestätigt; IATE führt "
                     "«coefficient de résistance» nur für den Strömungswiderstand. Alternative: "
                     "«facteur de résistance».")),
    "Partialfaktor": Wort(
        "facteur partiel", "facteurs partiels", "m",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache (SIA 260 fr)",
        unsicher=(
                     "SIA-Form nicht an lesbarer Seite bestätigt; Eurocode/IATE 1452360: "
                     "«coefficient partiel (de sécurité)».")),
    "Erfüllungsgrad": Wort(
        "degré de conformité", "degrés de conformité", "m",
        quelle="BAFU/OFEV-Dokumente zu SIA 269/8, fr (Suchauszüge)",
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; Belegt nur für α_eff (SIA 269/8), dort "
                     "auch «facteur de conformité»; nicht für den Erfüllungsgrad der SIA 269 "
                     "allgemein.")),
    "Durchstanzen": Wort(
        "poinçonnement", "poinçonnement", "m",
        quelle=(
                   "EPFL IBETON, Kursbeschreibungen und «Introduction à la norme SIA 262» "
                   "(Suchauszug); https://www.dlubal.com/fr/support-et-formation/support/base-de-c"
                   "onnaissance/002045")),
    "Nachweisschnitt": Wort(
        "section de contrôle", "sections de contrôle", "f",
        quelle="hilti.ch, Leitfaden Durchstanzen SIA 262 fr/it (Suchauszug)",
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; Eurocode/Dlubal: «périmètre de "
                     "contrôle» – das ist bei SIA der Umfang u des Schnitts.")),
    "Knicken": Wort(
        "flambage", "flambage", "m",
        quelle="https://edu.epfl.ch/coursebook/fr/structures-en-metal-CIVIL-235",
        unsicher=(
                     "IATE 1401959 nennt auch «flambement»; Schweizer Lehre (EPFL) schreibt "
                     "«flambage».")),
    "Knicklänge": Wort(
        "longueur de flambage", "longueurs de flambage", "f",
        quelle=(
                   "https://edu.epfl.ch/coursebook/fr/structures-en-metal-CIVIL-235 (flambage); "
                   "https://iate.europa.eu/entry/result/1405815"),
        unsicher="IATE 1405815: «longueur de flambement»."),
    "Schlankheit": Wort(
        "élancement", "élancements", "m",
        quelle="https://iate.europa.eu/entry/result/1154517"),
    "Kippen": Wort(
        "déversement", "déversement", "m",
        quelle=(
                   "https://iate.europa.eu/entry/result/1405826; "
                   "https://edu.epfl.ch/coursebook/fr/structures-en-metal-CIVIL-235")),
    "Kipplänge": Wort(
        "longueur de déversement", "longueurs de déversement", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Kein Beleg; gebildet aus «déversement»."),
    "Beulen": Wort(
        "voilement", "voilement", "m",
        quelle="https://iate.europa.eu/entry/result/1405830"),
    "Gleiten": Wort(
        "glissement", "glissement", "m",
        quelle=(
                   "https://iate.europa.eu/entry/result/1244451; "
                   "https://iate.europa.eu/entry/result/1400133")),
    "Grundbruch": Wort(
        "rupture du sol de fondation", "ruptures du sol de fondation", "f",
        quelle="TERMDAT https://www.termdat.bk.admin.ch/entry/531306",
        unsicher="Eurocode 7 fr auch «rupture par défaut de portance»."),
    "Riss": Wort("fissure", "fissures", "f", quelle="https://iate.europa.eu/entry/result/1240698"),
    "Rissbreite": Wort(
        "ouverture des fissures", "ouvertures des fissures", "f",
        quelle=(
                   "EPFL IBETON, Kursbeschreibungen und «Introduction à la norme SIA 262» "
                   "(Suchauszug)"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Rissmoment": Wort(
        "moment de fissuration", "moments de fissuration", "m",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache"),
    "Mindestbewehrung": Wort(
        "armature minimale", "armatures minimales", "f",
        quelle=(
                   "EPFL IBETON, Kursbeschreibungen und «Introduction à la norme SIA 262» "
                   "(Suchauszug)"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Duktilität": Wort(
        "ductilité", "ductilité", "f",
        quelle="https://iate.europa.eu/entry/result/1425628"),
    "Verformungsvermögen": Wort(
        "capacité de déformation", "capacités de déformation", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Kein Beleg gelesen."),
    "Bruch": Wort(
        "rupture", "ruptures", "f",
        quelle=(
                   "https://iate.europa.eu/entry/result/1621748; "
                   "https://iate.europa.eu/entry/result/1404818")),
    "Fliessgrenze": Wort(
        "limite d’écoulement", "limites d’écoulement", "f",
        quelle=(
                   "https://iate.europa.eu/entry/result/1145590; EPFL IBETON, Kursbeschreibungen "
                   "und «Introduction à la norme SIA 262» (Suchauszug)"),
        unsicher="Schweizer Form; Eurocode/Frankreich: «limite d’élasticité»."),
    "Fliessdehnung": Wort(
        "déformation d’écoulement", "déformations d’écoulement", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher=(
                     "Kein Beleg; gebildet nach «limite d’écoulement». Alternative: «allongement à"
                     " la limite d’écoulement».")),
    "Bruchdehnung": Wort(
        "allongement à la rupture", "allongements à la rupture", "m",
        quelle="https://iate.europa.eu/entry/result/1580579",
        unsicher="IATE 1452575: «déformation à la rupture» (beim Beton passender)."),
    "Druckfestigkeit": Wort(
        "résistance à la compression", "résistances à la compression", "f",
        quelle="https://iate.europa.eu/entry/result/1401627"),
    "Zugfestigkeit": Wort(
        "résistance à la traction", "résistances à la traction", "f",
        quelle=(
                   "EPFL IBETON, Kursbeschreibungen und «Introduction à la norme SIA 262» "
                   "(Suchauszug)"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Scherfestigkeit": Wort(
        "résistance au cisaillement", "résistances au cisaillement", "f",
        quelle="https://iate.europa.eu/entry/result/1401628"),
    "Elastizitätsmodul": Wort(
        "module d’élasticité", "modules d’élasticité", "m",
        quelle="https://iate.europa.eu/entry/result/1420798"),
    "Steifigkeit": Wort(
        "rigidité", "rigidités", "f",
        quelle="https://iate.europa.eu/entry/result/1400402"),
    "Biegesteifigkeit": Wort(
        "rigidité à la flexion", "rigidités à la flexion", "f",
        quelle="https://iate.europa.eu/entry/result/1486577"),
    "Trägheitsmoment": Wort(
        "moment d’inertie", "moments d’inertie", "m",
        quelle="https://iate.europa.eu/entry/result/1622908"),
    "Widerstandsmoment": Wort(
        "module de résistance", "modules de résistance", "m",
        quelle="https://iate.europa.eu/entry/result/1452638",
        unsicher="Wikipedia fr verlinkt «module d’inertie»."),
    "Schwerpunkt": Wort(
        "centre de gravité", "centres de gravité", "m",
        quelle="https://iate.europa.eu/entry/result/1329368",
        unsicher="Geometrisch auch «centroïde» (IATE 3508097)."),
    "Nulllinie": Wort(
        "axe neutre", "axes neutres", "m",
        quelle="https://iate.europa.eu/entry/result/1400344"),
    "Druckzone": Wort(
        "zone comprimée", "zones comprimées", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Kein Beleg gelesen."),
    "Druckzonenhöhe": Wort(
        "hauteur de la zone comprimée", "hauteurs de la zone comprimée", "f",
        anlaut="konsonant",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Kein Beleg gelesen."),
    "Hebelarm": Wort(
        "bras de levier", "bras de levier", "m",
        quelle="https://iate.europa.eu/entry/result/1562082"),
    "Druckdiagonale": Wort(
        "bielle de compression", "bielles de compression", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache (EPFL-Lehre)",
        unsicher="Kein Beleg gelesen; deckt sich fast mit «bielle» (Druckstrebe)."),
    "Druckstrebe": Wort(
        "bielle", "bielles", "f",
        quelle=(
                   "keine öffentliche Quelle gelesen, übliche Fachsprache (Fachwerkmodell, "
                   "EPFL-Lehre)"),
        unsicher="Kein Beleg gelesen; IATE führt «bielle» nur als «bielle de contreventement»."),
    "statische Höhe": Wort(
        "hauteur statique", "hauteurs statiques", "f",
        anlaut="konsonant",
        quelle=(
                   "EPFL IBETON, Kursbeschreibungen und «Introduction à la norme SIA 262» "
                   "(Suchauszug); Dlubal fr «hauteur utile statique»"),
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; Schweizer Form; Eurocode/Frankreich: "
                     "«hauteur utile».")),
    "Spannungsblock": Wort(
        "diagramme rectangulaire des contraintes", "diagrammes rectangulaires des contraintes", "m",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Kein Beleg gelesen; auch «bloc de contraintes rectangulaire»."),
    "Werkstoffgesetz": Wort(
        "loi de comportement", "lois de comportement", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher=(
                     "Kein Beleg gelesen; auch «loi constitutive» oder «diagramme "
                     "contrainte-déformation».")),
    "Bewehrung": Wort(
        "armature", "armatures", "f",
        quelle=(
                   "https://www.dlubal.com/fr/telechargements-et-informations/documents/manuels-en"
                   "-ligne/rfem-6-verification-du-beton/000538")),
    "Längsbewehrung": Wort(
        "armature longitudinale", "armatures longitudinales", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Querkraftbewehrung": Wort(
        "armature d’effort tranchant", "armatures d’effort tranchant", "f",
        quelle=(
                   "SIA 262 fr. (Schweizer Gebrauch), EN 1992-1-1 (Eurocode 2), Terminologie der "
                   "Sprachfassung; nicht online eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Schweizer Gebrauch nicht online "
                     "belegt; Eurocode Frankreich auch «armature de cisaillement»")),
    "Durchstanzbewehrung": Wort(
        "armature de poinçonnement", "armatures de poinçonnement", "f",
        quelle=(
                   "https://www.dlubal.com/fr/telechargements-et-informations/documents/manuels-en"
                   "-ligne/rfem-6-verification-du-beton/000538")),
    "Biegebewehrung": Wort(
        "armature de flexion", "armatures de flexion", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Zugbewehrung": Wort(
        "armature tendue", "armatures tendues", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Grundbewehrung": Wort(
        "armature de base", "armatures de base", "f",
        quelle=(
                   "https://www.dlubal.com/fr/telechargements-et-informations/documents/manuels-en"
                   "-ligne/fondations-en-beton/006213"),
        unsicher="kein Normbegriff; Dlubal nennt «armatures surfaciques de base»"),
    "Zulage": Wort(
        "armature complémentaire", "armatures complémentaires", "f",
        quelle=(
                   "Suchergebnisse (Fiche plancher béton, DEAL Martinique); https://www.dlubal.com"
                   "/fr/telechargements-et-informations/documents/manuels-en-ligne/fondations-en-b"
                   "eton/006213"),
        unsicher="Dlubal sagt «armature supplémentaire»"),
    "Bügel": Wort(
        "étrier", "étriers", "m",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Dlubal sagt «cadre» "
                     "(geschlossener Bügel)")),
    "Stabdurchmesser": Wort(
        "diamètre de barre", "diamètres de barre", "m",
        quelle=(
                   "https://www.dlubal.com/fr/telechargements-et-informations/documents/manuels-en"
                   "-ligne/rfem-6-verification-du-beton/000538")),
    "Teilung": Wort(
        "espacement", "espacements", "m",
        quelle=(
                   "https://www.dlubal.com/fr/telechargements-et-informations/documents/manuels-en"
                   "-ligne/rfem-6-verification-du-beton/000538")),
    "Betonüberdeckung": Wort(
        "enrobage", "enrobages", "m",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Bewehrungslage": Wort(
        "nappe d’armature", "nappes d’armature", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; nicht online belegt; auch «lit "
                     "d’armature», «couche d’armature»")),
    "Verbund": Wort(
        "adhérence", "adhérence", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; im Sinn Verbundbau: «action "
                     "mixte», SIA 264 «construction mixte»")),
    "Verankerung": Wort(
        "ancrage", "ancrages", "m",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Verankerungslänge": Wort(
        "longueur d’ancrage", "longueurs d’ancrage", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Übergreifungsstoss": Wort(
        "jonction par recouvrement", "jonctions par recouvrement", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; oft kurz «recouvrement» (m)"),
    "Litze": Wort(
        "toron", "torons", "m",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Spannglied": Wort(
        "câble de précontrainte", "câbles de précontrainte", "m",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; EC2 fr. auch «armature de "
                     "précontrainte»")),
    "Dübel": Wort(
        "connecteur", "connecteurs", "m",
        quelle=(
                   "EN 1994-1-1 (Eurocode 4), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Kopfbolzen: «goujon à tête» "
                     "(Dlubal: «goujon»)")),
    "Verdübelung": Wort(
        "connexion", "connexions", "f",
        quelle=(
                   "EN 1994-1-1 (Eurocode 4), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Verdübelungsgrad: «degré de "
                     "connexion»")),
    "Stahlpilz": Wort(
        "tête de poinçonnement en acier", "têtes de poinçonnement en acier", "f",
        quelle=(
                   "Leviat fr-ch HSP «tête en acier»; batiproduits.com «tête de poinçonnement» "
                   "(Suchergebnisse)"),
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; kein einheitlicher Begriff gefunden; "
                     "auch «champignon en acier» (Spiegel zum it. «fungo»), Leviat kurz «tête en "
                     "acier»")),
    "Grösstkorn": Wort(
        "diamètre maximal du granulat", "diamètres maximaux du granulat", "m",
        quelle=(
                   "EPFL i-beton (ibeton.epfl.ch, Muttoni u. a.), Suchergebnisse; SIA 262 fr. "
                   "(Suchergebnis)"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Festigkeitsklasse": Wort(
        "classe de résistance", "classes de résistance", "f",
        quelle=(
                   "EPFL i-beton (ibeton.epfl.ch, Muttoni u. a.), Suchergebnisse; SIA 262 fr. "
                   "(Suchergebnis)"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Feuchteklasse": Wort(
        "classe d’humidité", "classes d’humidité", "f",
        quelle="SIA 265 fr. (Schweizer Gebrauch); nicht online belegt",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; nicht online belegt; Eurocode 5 "
                     "fr. «classe de service»")),
    "Expositionsklasse": Wort(
        "classe d’exposition", "classes d’exposition", "f",
        quelle=(
                   "https://holcim.ch/sites/switzerland/files/docs/betonnorm_sn-en-206_fr.pdf; CRB, "
                   "Anhang 315F21 («Classe d’exposition … XC2(CH)»), Suchergebnisse"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Faserrichtung": Wort(
        "direction du fil", "directions du fil", "f",
        quelle=(
                   "EN 1995-1-1 (Eurocode 5), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «direction des fibres»"),
    "Abrostung": Wort(
        "perte d’épaisseur par corrosion", "pertes d’épaisseur par corrosion", "f",
        quelle="Suchergebnisse zu NF EN 1993-5 (Palplanches)",
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; Schweizer Gebrauch (SIA 263/269/3) "
                     "nicht belegt")),
    "Mauerstein": Wort(
        "élément de maçonnerie", "éléments de maçonnerie", "m",
        quelle=(
                   "EN 1996-1-1 (Eurocode 6), Terminologie der Sprachfassung; nicht online "
                   "eingesehen; CRB-Katalog SIA 266 «Construction en maçonnerie» (crb.ch, "
                   "Suchergebnis)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Mörtel": Wort(
        "mortier", "mortiers", "m",
        quelle=(
                   "EN 1996-1-1 (Eurocode 6), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Lagerfuge": Wort(
        "joint d’assise", "joints d’assise", "m",
        quelle=(
                   "CRB-Katalog SIA 266 «Construction en maçonnerie» (crb.ch, Suchergebnis), Bases"
                   " de calcul KS-Quadro"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Stossfuge": Wort(
        "joint vertical", "joints verticaux", "m",
        quelle=(
                   "EN 1996-1-1 (Eurocode 6), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; nicht online belegt; Frankreich "
                     "auch «joint de tête»")),
    "Verputz": Wort(
        "enduit", "enduits", "m",
        quelle="Fachgebrauch (fr.); nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; Schweiz auch «crépi»"),
    "Kohäsion": Wort(
        "cohésion", "cohésion", "f",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Reibungswinkel": Wort(
        "angle de frottement interne", "angles de frottement interne", "m",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Wichte": Wort(
        "poids volumique", "poids volumiques", "m",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Bettung": Wort(
        "appui élastique", "appuis élastiques", "m",
        quelle="Fachgebrauch (fr.); nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «fondation élastique», «sol"
                     " élastique»")),
    "Bettungsmodul": Wort(
        "module de réaction", "modules de réaction", "m",
        quelle="Fachgebrauch (fr.); nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «coefficient de réaction "
                     "(du sol)»")),
    "Mantelreibung": Wort(
        "frottement latéral", "frottements latéraux", "m",
        quelle="Suchergebnisse (Cerema micropieux; CRB SIA 267)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Spitzendruck": Wort(
        "résistance de pointe", "résistances de pointe", "f",
        quelle="Suchergebnisse (Cerema micropieux)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Bohrpfahl": Wort(
        "pieu foré", "pieux forés", "m",
        quelle="Suchergebnisse (Cerema); EN 1536 fr.",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Mikropfahl": Wort(
        "micropieu", "micropieux", "m",
        quelle="CRB, SN EN 14199 / SIA 267.102 «Micropieux» (Suchergebnis)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Anker": Wort(
        "tirant d’ancrage", "tirants d’ancrage", "m",
        quelle="EN 1537 fr. «Tirants d’ancrage»; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Erdwiderstand": Wort(
        "butée", "butées", "f",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «poussée passive», "
                     "«résistance passive»")),
    "Tragfähigkeitsfaktor": Wort(
        "facteur de capacité portante", "facteurs de capacité portante", "m",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «facteur de portance»"),
    "Böschung": Wort(
        "talus", "talus", "m",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Gleitfläche": Wort(
        "surface de glissement", "surfaces de glissement", "f",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Gleitkörper": Wort(
        "masse glissante", "masses glissantes", "f",
        quelle="Fachgebrauch (fr.); nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; als Keil: «coin de glissement»"),
    "Lamelle": Wort(
        "tranche", "tranches", "f",
        quelle="Fachgebrauch (fr., méthode des tranches); nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Grundwasser": Wort(
        "eau souterraine", "eaux souterraines", "f",
        quelle="BAFU/OFEV (fr.), Fachgebrauch; nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; geotechnisch oft «nappe "
                     "(phréatique)»")),
    "Grundwasserspiegel": Wort(
        "niveau de la nappe phréatique", "niveaux de la nappe phréatique", "m",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; kurz «niveau de la nappe»"),
    "Baugrund": Wort(
        "terrain de fondation", "terrains de fondation", "m",
        quelle="https://www.bafu.admin.ch/fr/nouvelles-constructions",
        unsicher="geo.admin sagt «sol de fondation»"),
    "Lockergestein": Wort(
        "roche meuble", "roches meubles", "f",
        quelle=("SIA 267:2013, 1.1, S. 9 (in der Erklärung von «Boden») und SIA 261:2020, "
                "16.2.2, Tabelle 24; ohne Übersetzung dort"),
        unsicher=("nicht nachgeschlagen, aus dem Fachgebrauch (BAFU/OFEV, swisstopo «roches "
                  "meubles»)")),
    "Baugrundklasse": Wort(
        "classe de sol de fondation", "classes de sol de fondation", "f",
        quelle=(
                   "https://api3.geo.admin.ch/rest/services/api/MapServer?searchText=gefahren&lang"
                   "=fr (Ebenen BAFU, SIA 261)"),
        unsicher="BAFU-Seite sagt «classe de terrain de fondation»"),
    "Erdbebenzone": Wort(
        "zone sismique", "zones sismiques", "f",
        quelle=(
                   "https://api3.geo.admin.ch/rest/services/api/MapServer?searchText=gefahren&lang"
                   "=fr (Ebenen BAFU, SIA 261); "
                   "https://www.bafu.admin.ch/fr/nouvelles-constructions")),
    "Bauwerksklasse": Wort(
        "classe d’ouvrage", "classes d’ouvrage", "f",
        quelle="https://www.bafu.admin.ch/fr/nouvelles-constructions"),
    "Verhaltensbeiwert": Wort(
        "coefficient de comportement", "coefficients de comportement", "m",
        quelle="EN 1998-1 (Eurocode 8), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Fundamentsohle": Wort(
        "base de la fondation", "bases des fondations", "f",
        quelle="Fachgebrauch (fr.); nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «niveau de fondation», "
                     "«fond de fouille»; Dlubal sagt «semelle» für das Fundament selbst")),
    "Einbindetiefe": Wort(
        "profondeur d’encastrement", "profondeurs d’encastrement", "f",
        quelle="Fachgebrauch (fr.); nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; bei Wänden/Pfählen auch «fiche»"),
    "Projekt": Wort(
        "projet", "projets", "m",
        quelle=(
                   "https://www.dlubal.com/fr/solutions/normes/normes-suisses-sia («vos projets»);"
                   " Wikidata (wbgetentities, Labels/Sitelinks) Q170584")),
    "Material": Wort(
        "matériau", "matériaux", "m",
        quelle=(
                   "https://www.dlubal.com/fr/solutions/normes/normes-suisses-sia («propriétés des"
                   " matériaux»); Wikidata (wbgetentities, Labels/Sitelinks)")),
    "Eintrag": Wort(
        "entrée", "entrées", "f",
        quelle=(
                   "https://learn.microsoft.com/fr-fr/contribute/content/markdown-reference "
                   "(«Chaque entrée de la première colonne»)"),
        unsicher=(
                     "«entrée» ist Microsoft-Gebrauch für einen Listeneintrag; für ein Bauteil in "
                     "einer Liste ginge auch «élément».")),
    "Bericht": Wort(
        "rapport", "rapports", "m",
        quelle=(
                   "https://www.dlubal.com/fr/telechargements-et-informations/documents/manuels-en"
                   "-ligne/rfem-6/002454 («rapport d’impression»); Wikidata (wbgetentities, "
                   "Labels/Sitelinks) (Bericht → rapport)"),
        unsicher=(
                     "Für den Rechenbericht ist in der Westschweiz «note de calcul» (f, pl. notes "
                     "de calcul) üblich; «rapport» ist allgemeiner und in Software gebräuchlich.")),
    "Herleitung": Wort(
        "développement", "développements", "m",
        quelle="keine Fundstelle gelesen; allgemeiner Fachgebrauch",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Keine Quelle gefunden. "
                     "«dérivation» meint vor allem das Ableiten (Mathematik); Alternativen «détail"
                     " du calcul», «démonstration».")),
    "Berechnung": Wort(
        "calcul", "calculs", "m",
        quelle=(
                   "https://www.dlubal.com/fr/solutions/normes/normes-suisses-sia («un calcul "
                   "détaillé»); Wikidata (wbgetentities, Labels/Sitelinks)")),
    "Datei": Wort(
        "fichier", "fichiers", "m",
        quelle=(
                   "Wikidata (wbgetentities, Labels/Sitelinks) Q82753 (fichier informatique); "
                   "https://learn.microsoft.com/fr-fr/contribute/content/markdown-reference")),
    "Vorlage": Wort(
        "modèle", "modèles", "m",
        quelle=(
                   "https://www.dlubal.com/fr/telechargements-et-informations/documents/manuels-en"
                   "-ligne/rfem-6/002454 («Modèle type de rapport d’impression»)"),
        unsicher=(
                     "«modèle» heisst in Statiksoftware auch das Rechenmodell; Dlubal schreibt "
                     "darum «modèle type». Alternative «gabarit».")),
    "Beispiel": Wort(
        "exemple", "exemples", "m",
        quelle=(
                   "Wikidata (wbgetentities, Labels/Sitelinks) Q14944328; https://dlubal.com/fr/te"
                   "lechargements-et-informations/exemples/exemples-de-verification")),
    "Hinweis": Wort(
        "remarque", "remarques", "f",
        quelle=(
                   "https://learn.microsoft.com/fr-fr/contribute/content/markdown-reference "
                   "(«Alertes (Remarque, Conseil, …)»)"),
        unsicher="Microsoft zeigt das Etikett selbst als «Notes»; «note» (f) ist ebenso möglich."),
    "Warnung": Wort(
        "avertissement", "avertissements", "m",
        quelle=(
                   "https://learn.microsoft.com/fr-fr/contribute/content/markdown-reference (Alert"
                   " «Avertissement»); Wikidata (wbgetentities, Labels/Sitelinks) Q1759104")),
    "Annahme": Wort(
        "hypothèse", "hypothèses", "f",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q41719 (Hypothese → hypothèse)",
        unsicher=(
                     "Quelle belegt «Hypothese», nicht «Annahme»; im Ingenieurgebrauch "
                     "(«hypothèses de calcul») passt es. Alternative «supposition».")),
    "Formelsammlung": Wort(
        "recueil de formules", "recueils de formules", "m",
        quelle="keine Fundstelle gelesen; allgemeiner Fachgebrauch",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikidata Q351244 nennt "
                     "«formulaire» (m) – in Software aber zugleich das Formular (form); darum "
                     "«recueil de formules».")),
    "Querschnittsanalyse": Wort(
        "analyse de section", "analyses de section", "f",
        quelle=(
                   "https://www.dlubal.com/fr/produits/logiciel-pour-les-propriete-de-sections/rse"
                   "ction («Propriétés de sections et analyse des contraintes»)"),
        unsicher=(
                     "Die Wendung selbst nicht wörtlich gefunden (nur «section», «analyse des "
                     "contraintes»); Alternative «analyse sectionnelle».")),
    "Balkensystem": Wort(
        "système de poutres", "systèmes de poutres", "m",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q3705329 (poutre)",
        unsicher=(
                     "Zusammensetzung selbst nicht belegt; Alternativen «ossature», «structure à "
                     "barres» (Stabwerk).")),
    "Einheit": Wort(
        "unité", "unités", "f",
        quelle=(
                   "Wikidata (wbgetentities, Labels/Sitelinks) Q47574 (unité de mesure); Dlubal fr"
                   " «Unités et décimales»")),
    "Norm": Wort(
        "norme", "normes", "f",
        quelle=(
                   "https://www.dlubal.com/fr/solutions/normes/normes-suisses-sia («selon les "
                   "normes suisses SIA 260»)")),
    "Normstelle": Wort(
        "chiffre", "chiffres", "m",
        quelle=(
                   "Schweizer SIA-Gebrauch (Ziffer = chiffre, «au chiffre 4.3.9»); nur aus "
                   "Suchauszug EPFL, keine HTML-Seite gelesen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; «chiffre» nennt die Nummer der "
                     "Stelle; für die Stelle selbst auch «disposition» (f) oder «article» "
                     "(Eurocode fr).")),
    "Diagramm": Wort(
        "diagramme", "diagrammes", "m",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q959962"),
    "Zeichnung": Wort(
        "dessin", "dessins", "m",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q192521 (dessin technique)",
        unsicher="Für das Planblatt im Bau sagt man «plan» (m)."),
    "Ansicht": Wort(
        "vue", "vues", "f",
        quelle="keine Fundstelle gelesen; allgemeiner Fachgebrauch",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Keine Quelle gelesen. «vue» für "
                     "die Bildschirmansicht; für die Ansicht im Plan «élévation» oder «façade» "
                     "(Lausanne: «plans, coupes et façades»).")),
    "Grundriss": Wort(
        "vue en plan", "vues en plan", "f",
        quelle=(
                   "https://www.lausanne.ch/prestations/urbanisme/demande-permis-de-construire.htm"
                   "l («plans, coupes et façades»); Wikidata (wbgetentities, Labels/Sitelinks) "
                   "Q18965"),
        unsicher=(
                     "Im Bauplan einfach «plan» (m, Lausanne); Wikidata «plan de sol» ist nicht "
                     "schweizerisch.")),
    "Schnitt": Wort(
        "coupe", "coupes", "f",
        quelle=(
                   "https://www.lausanne.ch/prestations/urbanisme/demande-permis-de-construire.htm"
                   "l («plans, coupes et façades»)")),
    "Ergebnis": Wort(
        "résultat", "résultats", "m",
        quelle=(
                   "https://www.dlubal.com/fr/telechargements-et-informations/documents/manuels-en"
                   "-ligne/rfem-6/002454 («Résultats classés par objets»); Wikidata "
                   "(wbgetentities, Labels/Sitelinks)")),
    "Eingabe": Wort(
        "donnée d’entrée", "données d’entrée", "f",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) (Eingabe und Ausgabe → entrée-sortie)",
        unsicher=(
                     "Für den Vorgang in der Oberfläche «saisie» (f); «entrée» allein ist schon "
                     "für «Eintrag» vergeben.")),
    "Kennwert": Wort(
        "propriété", "propriétés", "f",
        quelle=(
                   "https://www.dlubal.com/fr/produits/logiciel-pour-les-propriete-de-sections/rse"
                   "ction («propriétés de matériaux», «propriétés de section»)"),
        unsicher="Alternativen «caractéristique» (f), «paramètre» (m)."),
    "Sorte": Wort(
        "classe", "classes", "f",
        quelle=(
                   "Schweizer Gebrauch «classe de résistance (à la compression) C30/37» (SN EN "
                   "206, Suchauszüge Sika/Holcim CH)"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; «sorte de béton» heisst in der "
                     "Schweiz (SN EN 206) der NPK-Typ A–G, nicht die Festigkeitsklasse; für Stahl "
                     "auch «nuance» (f).")),
    "Werkstoff": Wort(
        "matériau", "matériaux", "m",
        quelle=(
                   "https://www.dlubal.com/fr/solutions/normes/normes-suisses-sia; Wikidata "
                   "(wbgetentities, Labels/Sitelinks)")),
    "Bemessung": Wort(
        "dimensionnement", "dimensionnements", "m",
        quelle=(
                   "https://infoscience.epfl.ch/record/111688?ln=fr («Dimensionnement des "
                   "structures en béton»)"),
        unsicher=(
                     "Software schreibt oft «vérification» (Dlubal); in der Schweiz gilt "
                     "«dimensionnement».")),
    "Handrechnung": Wort(
        "calcul manuel", "calculs manuels", "m",
        quelle="keine Fundstelle gelesen; allgemeiner Fachgebrauch",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Keine Quelle gelesen; "
                     "Alternative «calcul à la main».")),
    "Näherung": Wort(
        "approximation", "approximations", "f",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q27058"),
    "Verfahren": Wort(
        "méthode", "méthodes", "f",
        quelle=(
                   "https://www.dlubal.com/fr/solutions/normes/normes-suisses-sia («la méthode "
                   "multimodale du spectre de réponse»)"),
        unsicher="Für einen Ablauf «procédure» (f)."),
}


#: Die Wörter und Wendungen einer Normstelle
#: (:mod:`opencivil.core.sprache.normstelle`), je nach dem deutschen.
NORMSTELLE: Dict[str, str] = {
    "aus zweiter Hand": "de seconde main",
    "nach Vorgabe, nicht nachgeschlagen": "par défaut, non vérifié dans la norme",
    "nach Vorgabe": "par défaut",
    "die Grenzdehnung nach Vorgabe": "la déformation limite par défaut",
    "als Grenzdehnung nach Vorgabe": "comme déformation limite par défaut",
    "die Grenzstauchung nach Vorgabe": "le raccourcissement limite par défaut",
    "die Grenze nach Vorgabe": "la limite par défaut",
    "Untergrenze 1 nach Vorgabe": "borne inférieure 1 par défaut",
    "Tabellen": "tableaux",
    "Tabelle": "tableau",
    "Figur": "figure",
    "Bild": "figure",
    "Kap.": "chap.",
    "Gl.": "éq.",
    "Anhang": "annexe",
    "Abschnitt": "section",
    "Folie": "diapositive",
    "Buch": "Livre",
    "und": "et",
    "bis": "à",
    "mit": "avec",
}
