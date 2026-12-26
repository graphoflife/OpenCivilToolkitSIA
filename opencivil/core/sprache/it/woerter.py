"""
opencivil/core/sprache/it/woerter.py -- die Fachbegriffe auf Italienisch.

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
        "calcestruzzo", "calcestruzzi", "m",
        quelle=(
                   "https://www.dlubal.com/it/soluzioni/normativa/norme-svizzere-sia («per il "
                   "calcestruzzo secondo la norma svizzera SIA 262»); https://www.astra.admin.ch/a"
                   "stra/it/home/servizi/dokumente-nationalstrassen/standards/2--manufatti0.html "
                   "(«acciaio-calcestruzzo»); Wikidata (wbgetentities) Q22657")),
    "Betonstahl": Wort(
        "acciaio d’armatura", "acciai d’armatura", "m",
        quelle=(
                   "https://www.dlubal.com/it/assistenza-e-formazione/supporto-tecnico/caratterist"
                   "iche-del-prodotto/000139 («calcestruzzo e acciaio di armatura»); Wikidata "
                   "(wbgetentities) Q150425 (armatura)"),
        unsicher=(
                     "Dlubal schreibt «acciaio di armatura»; «acciai d’armatura» nur im Suchauszug"
                     " eines Tessiner Dokuments (ti.ch, PDF nicht geöffnet). Beides geht; die "
                     "Schweizer Form ist «d’armatura».")),
    "Baustahl": Wort(
        "acciaio da costruzione", "acciai da costruzione", "m",
        quelle="nur Suchauszüge (Datenblatt S355 nach EN 10025-2, CRB CH), PDF nicht geöffnet",
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; Wikidata und itwiki: «acciaio "
                     "strutturale» (m). «acciaio da costruzione» ist der Produktname nach EN "
                     "10025; Schweizer Beleg fehlt. Ich bliebe bei «acciaio da costruzione», "
                     "«acciaio strutturale» ist gleichwertig.")),
    "Spannstahl": Wort(
        "acciaio da precompressione", "acciai da precompressione", "m",
        quelle="Wikidata (wbgetentities) Q465444 (calcestruzzo armato precompresso)",
        unsicher=(
                     "Die Wendung nicht belegt; Wikidata Q1305293 hat «Acciaio Pre-testo» "
                     "(unbrauchbar). Alternative «acciaio per precompressione».")),
    "Holz": Wort(
        "legno", "legni", "m",
        quelle=(
                   "https://www.dlubal.com/it/soluzioni/normativa/norme-svizzere-sia («Verifica di"
                   " strutture in legno secondo SIA 265»); Wikidata (wbgetentities) Q287"),
        unsicher=(
                     "SIA-265-Titel «Costruzioni di legno» nur im Suchauszug (CRB; PDF nicht "
                     "geöffnet). Plural «legni» selten.")),
    "Profilblechstahl": Wort(
        "acciaio per lamiere grecate", "acciai per lamiere grecate", "m",
        quelle=(
                   "https://www.ingenio-web.it/articoli/realizzare-solai-in-acciaio-scegliere-tra-"
                   "le-varie-tipologie/ («una lamiera grecata di acciaio»)"),
        unsicher=(
                     "Belegt ist «lamiera grecata» (Italien, nicht Schweiz); «acciaio per …» "
                     "nicht. Alternative «lamiere profilate».")),
    "Flüssigkeit": Wort(
        "liquido", "liquidi", "m",
        quelle="Wikidata (wbgetentities) Q11435",
        unsicher="Keine Schweizer Quelle; allgemeiner Wortschatz."),
    "Mauerwerk": Wort(
        "muratura", "murature", "f",
        quelle=(
                   "https://www.dlubal.com/it/prodotti/rfem-software-fem/add-on-per-rfem-6/verific"
                   "a/progettazione-muratura («Verifica muratura»); Wikidata (wbgetentities) "
                   "Q272999"),
        unsicher=(
                     "SIA-266-Titel «Costruzioni di muratura» nur im Suchauszug (CRB; PDF nicht "
                     "geöffnet).")),
    "Boden": Wort(
        "terreno sciolto", "terreni sciolti", "m",
        quelle="SIA 267:2013, 1.1, S. 9 («Boden»: sol, terreno sciolto, soil, ground)",
        unsicher="Im Fachgebrauch meist «terreno» allein."),

    # Nachgeschlagen in öffentlichen Quellen (Schritt 6.8); die Seite «Lexikon» zeigt sie.
    "Wand": Wort("parete", "pareti", "f", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Platte": Wort(
        "piastra", "piastre", "f",
        quelle="Dlubal IT, Wissensdatenbank 001949 (striscia di colonna, piastra)",
        unsicher=(
                     "Schweizer Praxis oft «soletta»; «piastra» = Platte im mechanischen Sinn, "
                     "trennt von Decke")),
    "Decke": Wort(
        "solaio", "solai", "m",
        quelle="Suchergebnisse IT (solaio composto, solaio a fungo)",
        unsicher="nur aus Auszügen einer Suche belegt; im Tessin auch «soletta»"),
    "Stütze": Wort(
        "pilastro", "pilastri", "m",
        quelle="Dlubal IT / Suchergebnisse Punzonamento (pilastro)",
        unsicher="nur aus Auszügen einer Suche belegt; auch «colonna» (f), etwa in EN 1994 IT"),
    "Stab": Wort(
        "asta", "aste", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff; Alternative «elemento»")),
    "Balken": Wort(
        "trave", "travi", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Träger": Wort(
        "trave", "travi", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; gleich wie Balken; zur "
                     "Unterscheidung «trave principale»")),
    "Pfeiler": Wort(
        "maschio murario", "maschi murari", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikidata nennt «pilastro», das "
                     "schon für Stütze steht; «maschio murario» ist der Mauerwerksbegriff für den "
                     "Wandpfeiler")),
    "Fundament": Wort(
        "fondazione", "fondazioni", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; Einzelfundament: «plinto» (m)"),
    "Pfahl": Wort(
        "palo", "pali", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Palo di fondazione)"),
    "Knoten": Wort(
        "nodo", "nodi", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Lager": Wort(
        "apparecchio d’appoggio", "apparecchi d’appoggio", "m",
        quelle="Suchergebnisse IT (CNR 10018, apparecchi di appoggio)",
        unsicher="nur aus Auszügen einer Suche belegt; auch «apparecchio di appoggio»"),
    "Auflager": Wort(
        "appoggio", "appoggi", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikidata-Label irreführend; "
                     "«appoggio» ist der gängige Statikbegriff")),
    "Gelenk": Wort(
        "cerniera", "cerniere", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Einspannung": Wort(
        "incastro", "incastri", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Kragarm": Wort(
        "sbalzo", "sbalzi", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «mensola» (f); Wikidata "
                     "ohne it-Artikel")),
    "Durchlaufträger": Wort(
        "trave continua", "travi continue", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Rahmen": Wort(
        "telaio", "telai", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Fachwerk": Wort(
        "travatura reticolare", "travature reticolari", "f",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Fachwerkmodell": Wort(
        "modello tirante-puntone", "modelli tirante-puntone", "m",
        quelle="EN 1992 IT; nicht online gelesen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «modello a traliccio» (m); "
                     "keine gelesene Quelle")),
    "Scheibe": Wort(
        "lastra", "lastre", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; «lastra» (in der Ebene belastet)"
                     " gegenüber «piastra» (Biegung) ist Lehrbuchgebrauch; keine gelesene Quelle")),
    "Schubwand": Wort(
        "parete di taglio", "pareti di taglio", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «parete di "
                     "controventamento»; keine Schweizer Quelle gelesen")),
    "Kern": Wort(
        "nucleo", "nuclei", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff; voll «nucleo di controventamento»")),
    "Geschoss": Wort("piano", "piani", "m", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Gebäude": Wort(
        "edificio", "edifici", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Bauwerk": Wort(
        "opera", "opere", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff (classe d’opera, SIA 261)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «opera di costruzione», "
                     "«costruzione»")),
    "Tragwerk": Wort(
        "struttura portante", "strutture portanti", "f",
        quelle=(
                   "SIA 260/261 fr/it-Titel (structures porteuses / strutture portanti), "
                   "Suchergebnisse hes-so, dinmedia"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Bauteil": Wort(
        "elemento costruttivo", "elementi costruttivi", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «elemento strutturale»; "
                     "Schweizer Gebrauch nicht online bestätigt")),
    "Querschnitt": Wort(
        "sezione", "sezioni", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; voll «sezione trasversale»"),
    "Profil": Wort(
        "profilato", "profilati", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Label)"),
    "Rohr": Wort(
        "tubo", "tubi", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; als Querschnitt «profilo cavo» (m)"),
    "Blech": Wort("lamiera", "lamiere", "f", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Flansch": Wort(
        "ala", "ali", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikidata nennt «flangia» "
                     "(Rohrflansch, nicht gemeint); Alternative «piattabanda» (f)")),
    "Steg": Wort(
        "anima", "anime", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Fahnenblech": Wort(
        "piatto d’attacco", "piatti d’attacco", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen; auch «piastra a taglio» oder «fazzoletto»"),
    "Stirnplatte": Wort(
        "piastra di testa", "piastre di testa", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «flangia»"),
    "Ausklinkung": Wort(
        "scantonatura", "scantonature", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «intaglio», das heisst hier der Schlitz"),
    "Rahmenknoten": Wort(
        "nodo di telaio", "nodi di telaio", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Trägerstoss": Wort(
        "giunto di trave", "giunti di trave", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Stützenstoss": Wort(
        "giunto di pilastro", "giunti di pilastro", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schubfeld": Wort(
        "pannello d’anima", "pannelli d’anima", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «pannello nodale»"),
    "Stegblech": Wort(
        "piatto di rinforzo dell’anima", "piatti di rinforzo dell’anima", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Steife": Wort(
        "irrigidimento", "irrigidimenti", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; die Rippe im Stahlbau"),
    "Knotenblech": Wort(
        "fazzoletto", "fazzoletti", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «piastra di nodo»"),
    "Winkelprofil": Wort(
        "profilo angolare", "profili angolari", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schwerachse": Wort(
        "asse baricentrico", "assi baricentrici", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Systemlinie": Wort(
        "linea di sistema", "linee di sistema", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schraube": Wort(
        "bullone", "bulloni", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «vite»"),
    "Schraubenbild": Wort(
        "gruppo di bulloni", "gruppi di bulloni", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «bullonatura»"),
    "Lochleibung": Wort(
        "rifollamento", "rifollamenti", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Naht": Wort(
        "saldatura", "saldature", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Kehlnaht": Wort(
        "saldatura d’angolo", "saldature d’angolo", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «cordone d’angolo»"),
    "Lasche": Wort(
        "coprigiunto", "coprigiunti", "m",
        quelle="gängige Fachsprache, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Stabdübel": Wort(
        "spinotto", "spinotti", "m",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch (EN 1995: spinotti); vor «sp» lo, uno, gli"),
    "Schlitzblech": Wort(
        "lamiera interna", "lamiere interne", "f",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen; auch «piastra a scomparsa»"),
    "Vollgewindeschraube": Wort(
        "vite a tutto filetto", "viti a tutto filetto", "f",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Balkenschuh": Wort(
        "scarpa metallica", "scarpe metalliche", "f",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Winkelverbinder": Wort(
        "angolare", "angolari", "m",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Hirnholz": Wort(
        "legno di testa", "legni di testa", "m",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Querzug": Wort(
        "trazione perpendicolare alla fibratura", "trazioni perpendicolari alla fibratura", "f",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Querdruck": Wort(
        "compressione perpendicolare alla fibratura", "compressioni perpendicolari alla fibratura", "f",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schwelle": Wort(
        "dormiente", "dormienti", "m",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «banchina», «cordolo»"),
    "Versatz": Wort(
        "giunto a dente", "giunti a dente", "m",
        quelle="gängige Fachsprache im Holzbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «dente», «incastro a dente»"),
    "Stützenfuss": Wort(
        "piede di pilastro", "piedi di pilastro", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen; auch «base della colonna»"),
    "Köcher": Wort(
        "bicchiere", "bicchieri", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen; das ganze Fundament heisst «plinto a bicchiere»"),
    "Konsole": Wort(
        "mensola", "mensole", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen"),
    "Zugband": Wort(
        "tirante", "tiranti", "m",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen"),
    "Ankerplatte": Wort(
        "piastra d’ancoraggio", "piastre d’ancoraggio", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen"),
    "Lagerplatte": Wort(
        "piastra d’appoggio", "piastre d’appoggio", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen"),
    "Fussplatte": Wort(
        "piastra di base", "piastre di base", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen; aus Stahl, die einer Stützmauer heisst «soletta di base»"),
    "Betonierfuge": Wort(
        "giunto di ripresa", "giunti di ripresa", "m",
        quelle="gängige Fachsprache im Betonbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «ripresa di getto»"),
    "Anschlussbewehrung": Wort(
        "armatura di ripresa", "armature di ripresa", "f",
        quelle="gängige Fachsprache im Betonbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «ferri di ripresa»"),
    "Ankerschraube": Wort(
        "tirafondo", "tirafondi", "m",
        quelle="gängige Fachsprache im Stahlbau, keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «barra di ancoraggio», «bullone di ancoraggio»"),
    "Knagge": Wort(
        "chiave di taglio", "chiavi di taglio", "f",
        quelle="gängige Fachsprache (Eurocode-Terminologie), keine Online-Quelle gelesen",
        unsicher="nicht nachgeschlagen; auch «dente di taglio»"),
    "Rippe": Wort(
        "nervatura", "nervature", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikidata verlinkt die "
                     "anatomische Rippe; «nervatura» ist der Baubegriff")),
    "Gewölbe": Wort("volta", "volte", "f", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Sturz": Wort(
        "architrave", "architravi", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (Label)"),
    "Öffnung": Wort(
        "apertura", "aperture", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Aussparung": Wort(
        "foro", "fori", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «incavo» (Vertiefung) oder "
                     "«apertura»")),
    "Verbundstütze": Wort(
        "pilastro misto", "pilastri misti", "m",
        quelle="wie Stütze; SIA 264 it «costruzioni miste»",
        unsicher="EN 1994 IT «colonna composta» (f); auch «colonna mista»"),
    "Blechverbunddecke": Wort(
        "soletta mista", "solette miste", "f",
        quelle="Suchergebnisse IT (soletta mista su lamiera grecata)",
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; auch «solaio composto» (m) mit «lamiera"
                     " grecata»")),
    "Stützstreifen": Wort(
        "striscia di colonna", "strisce di colonna", "f",
        quelle="Dlubal IT, Wissensdatenbank 001949",
        unsicher=(
                     "zur Wahl «pilastro» passend wäre «striscia sui pilastri»; keine Schweizer "
                     "Quelle gelesen")),
    "Plattenrand": Wort(
        "bordo della piastra", "bordi della piastra", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff; folgt der Wahl «piastra», sonst «bordo della soletta»")),
    "Spannweite": Wort("luce", "luci", "f", quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)"),
    "Feld": Wort(
        "campata", "campate", "f",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Achse": Wort(
        "asse", "assi", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Rand": Wort(
        "bordo", "bordi", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Ecke": Wort(
        "angolo", "angoli", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Kante": Wort(
        "spigolo", "spigoli", "m",
        quelle="keine gelesene Quelle, gängiger Fachbegriff",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; keine gelesene Quelle, gängiger "
                     "Fachbegriff")),
    "Stahlbeton": Wort(
        "calcestruzzo armato", "calcestruzzi armati", "m",
        quelle="Wikidata/Wikipedia-Sprachlinks (de→en/fr/it)",
        unsicher="in Italien auch «cemento armato»; Schweiz «calcestruzzo» (SIA 262 it)"),
    "Spannbeton": Wort(
        "calcestruzzo precompresso", "calcestruzzi precompressi", "m",
        quelle=(
                   "Wikidata/Wikipedia-Sprachlinks (de→en/fr/it) (it: calcestruzzo armato "
                   "precompresso)"),
        unsicher="Wikipedia it: «calcestruzzo armato precompresso»"),
    "Einwirkung": Wort(
        "azione", "azioni", "f",
        quelle="SIA 261 Titel fr/it (Einwirkungen / Actions / Azioni)"),
    "Last": Wort(
        "carico", "carichi", "m",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Lastfall": Wort(
        "caso di carico", "casi di carico", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Lastkombination": Wort(
        "combinazione di carico", "combinazioni di carico", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Normsprache auch «combinazione "
                     "delle azioni»; «combinazione di carichi» ebenfalls gebräuchlich.")),
    "Eigengewicht": Wort(
        "peso proprio", "pesi propri", "m",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Nutzlast": Wort(
        "carico utile", "carichi utili", "m",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Auflast": Wort(
        "sovraccarico", "sovraccarichi", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Einflussbreite": Wort(
        "larghezza d’influenza", "larghezze d’influenza", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Flächenlast": Wort(
        "carico superficiale", "carichi superficiali", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Alternative «carico distribuito»"
                     " oder «carico per unità di superficie»; kein Schweizer Beleg gefunden.")),
    "Linienlast": Wort(
        "carico lineare", "carichi lineari", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Auch «carico distribuito "
                     "lineare» oder «carico lineico»; kein Schweizer Beleg gefunden.")),
    "Einzellast": Wort(
        "carico concentrato", "carichi concentrati", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Raumlast": Wort(
        "carico volumico", "carichi volumici", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Alternative «forza di volume»; "
                     "kein Schweizer Beleg gefunden.")),
    "Querlast": Wort(
        "carico trasversale", "carichi trasversali", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Wind": Wort(
        "vento", "venti", "m",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schnee": Wort(
        "neve", "nevi", "f",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schneelast": Wort(
        "carico da neve", "carichi da neve", "m",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; Auch «carico di neve»."),
    "Dach": Wort(
        "tetto", "tetti", "m",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; Auch «copertura»."),
    "Flachdach": Wort(
        "tetto piano", "tetti piani", "m",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Satteldach": Wort(
        "tetto a due falde", "tetti a due falde", "m",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Pultdach": Wort(
        "tetto a una falda", "tetti a una falda", "m",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "First": Wort(
        "colmo", "colmi", "m",
        quelle="Fachgebrauch Hochbau (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schneefang": Wort(
        "paraneve", "paraneve", "m",
        quelle="Fachgebrauch Hochbau (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; Auch «fermaneve»."),
    "Staudruck": Wort(
        "pressione dinamica", "pressioni dinamiche", "f",
        quelle="EN 1991-1-4, Titel und Begriffe (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Windlast": Wort(
        "carico del vento", "carichi del vento", "m",
        quelle="EN 1991-1-4, Titel und Begriffe (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Geländekategorie": Wort(
        "categoria di terreno", "categorie di terreno", "f",
        quelle="EN 1991-1-4, Titel und Begriffe (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Giebel": Wort(
        "parete di testata", "pareti di testata", "f",
        quelle="Fachgebrauch Hochbau (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Meereshöhe": Wort(
        "altitudine", "altitudini", "f",
        quelle="EN 1991-1-3, Titel und Dachformen (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Erdbeben": Wort(
        "terremoto", "terremoti", "m",
        quelle="https://www.bafu.admin.ch/it/protezione-dai-terremoti",
        unsicher="Fachtexte auch «sisma» (m, pl. «sismi»); die BAFU-Seite braucht «terremoto»."),
    "Ersatzkraft": Wort(
        "forza sostitutiva", "forze sostitutive", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Kein Schweizer Beleg gefunden; "
                     "gebildet wie das französische SIA-Wort. Alternative nach EN 1998-1: «forza "
                     "laterale» bzw. «forza statica equivalente».")),
    "Ersatzkraftverfahren": Wort(
        "metodo delle forze sostitutive", "metodi delle forze sostitutive", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Kein Schweizer Beleg gefunden. "
                     "Alternativen: «metodo di analisi con forze laterali» (EN 1998-1) oder "
                     "«analisi statica lineare» (NTC Italien).")),
    "Brand": Wort(
        "incendio", "incendi", "m",
        quelle=(
                   "Eurocode-Terminologie EN 1990/1991 fr/it (aus Fachgebrauch, nicht online "
                   "gelesen)"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Moment": Wort(
        "momento", "momenti", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Biegemoment": Wort(
        "momento flettente", "momenti flettenti", "m",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Normalkraft": Wort(
        "sforzo normale", "sforzi normali", "m",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Querkraft": Wort(
        "forza di taglio", "forze di taglio", "f",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Oft nur «taglio» (m, pl. "
                     "«tagli») oder «sforzo di taglio»; kein Schweizer Beleg gefunden.")),
    "Torsion": Wort(
        "torsione", "torsione", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Torsionsmoment": Wort(
        "momento torcente", "momenti torcenti", "m",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Biegung": Wort(
        "flessione", "flessione", "f",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schub": Wort(
        "taglio", "taglio", "m",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schubfluss": Wort(
        "flusso di taglio", "flussi di taglio", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Längsschub": Wort(
        "taglio longitudinale", "taglio longitudinale", "m",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Für die Fuge zwischen "
                     "Betonierabschnitten auch «scorrimento» (m).")),
    "Schnittgrösse": Wort(
        "sollecitazione", "sollecitazioni", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Auch «caratteristica di "
                     "sollecitazione» oder «forza interna»; kein Schweizer Beleg gefunden.")),
    "Auflagerkraft": Wort(
        "reazione vincolare", "reazioni vincolari", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Alternative «reazione "
                     "d’appoggio»; kein Schweizer Beleg gefunden.")),
    "Druckkraft": Wort(
        "forza di compressione", "forze di compressione", "f",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Zugkraft": Wort(
        "forza di trazione", "forze di trazione", "f",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Spannung": Wort("tensione", "tensioni", "f", quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Schubspannung": Wort(
        "tensione tangenziale", "tensioni tangenziali", "f",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; Auch «tensione di taglio»."),
    "Dehnung": Wort(
        "deformazione specifica", "deformazioni specifiche", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Eurocode-Italienisch meist nur "
                     "«deformazione»; auch «dilatazione». «deformazione specifica» grenzt von "
                     "Verformung ab.")),
    "Krümmung": Wort(
        "curvatura", "curvature", "f",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Verformung": Wort(
        "deformazione", "deformazioni", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Durchbiegung": Wort(
        "freccia", "frecce", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Auch «inflessione»; kein "
                     "Schweizer Beleg gefunden.")),
    "Verschiebung": Wort(
        "spostamento", "spostamenti", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Verdrehung": Wort(
        "rotazione", "rotazioni", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Setzung": Wort(
        "cedimento", "cedimenti", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Vorspannung": Wort(
        "precompressione", "precompressioni", "f",
        quelle=(
                   "https://de.wikipedia.org (Sprachlinks) (Spannbeton: calcestruzzo armato "
                   "precompresso)")),
    "Zwängung": Wort(
        "coazione", "coazioni", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; «coazione» ist der italienische "
                     "Fachbegriff; kein Schweizer Beleg gefunden. Alternative «deformazione "
                     "impressa».")),
    "Kriechen": Wort(
        "viscosità", "viscosità", "f",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Auch «fluage» als Lehnwort in "
                     "Fachtexten; Eurocode-Italienisch «viscosità».")),
    "Kriechzahl": Wort(
        "coefficiente di viscosità", "coefficienti di viscosità", "m",
        quelle="Eurocode-Terminologie EN 1992-1-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Schwinden": Wort("ritiro", "ritiro", "m", quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Grundschwingzeit": Wort(
        "periodo fondamentale di vibrazione", "periodi fondamentali di vibrazione", "m",
        quelle="Eurocode-Terminologie EN 1998-1 fr/it (aus Fachgebrauch, nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Ausmitte": Wort(
        "eccentricità", "eccentricità", "f",
        quelle="https://de.wikipedia.org (Sprachlinks)"),
    "Querschnittskern": Wort(
        "nocciolo centrale d’inerzia", "noccioli centrali d’inerzia", "m",
        quelle="Fachgebrauch (it.); nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «nucleo centrale d’inerzia»"),
    "Ersatzimperfektion": Wort(
        "imperfezione equivalente", "imperfezioni equivalenti", "f",
        quelle="EN 1993-1-1 it (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Gleichgewicht": Wort(
        "equilibrio", "equilibri", "m",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Erddruck": Wort(
        "spinta delle terre", "spinte delle terre", "f",
        quelle="Fachgebrauch Baustatik (nicht online gelesen)",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Auch «pressione del terreno»; "
                     "«spinta» steht oft für den aktiven Erddruck.")),
    "Nachweis": Wort(
        "verifica", "verifiche", "f",
        quelle="https://iate.europa.eu/entry/result/1399504"),
    "Tragsicherheit": Wort(
        "sicurezza strutturale", "sicurezza strutturale", "f",
        quelle=(
                   "https://shop.sia.ch/normenwerk/ingenieur/sia%20269/i/2011/I/Product (Titel der"
                   " Vorgängerin SIA 462)")),
    "Gebrauchstauglichkeit": Wort(
        "efficienza funzionale", "efficienza funzionale", "f",
        quelle=(
                   "sia.ch, Inhaltsverzeichnis SIA 260:2003 it; BAFU-Merkblatt Erdbeben it "
                   "(Suchauszüge)"),
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; Schweizer SIA-Fassung nur aus "
                     "Suchauszügen (PDF nicht geöffnet). Eurocode/Italien: «funzionalità» (IATE "
                     "1452358) bzw. «idoneità al servizio»; Grenzzustand «stato limite di "
                     "esercizio».")),
    "Widerstand": Wort(
        "resistenza", "resistenze", "f",
        quelle="https://iate.europa.eu/entry/result/1406084"),
    "Biegewiderstand": Wort(
        "resistenza alla flessione", "resistenze alla flessione", "f",
        quelle="https://iate.europa.eu/entry/result/1486635"),
    "Querkraftwiderstand": Wort(
        "resistenza al taglio", "resistenze al taglio", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher=(
                     "Gleich lautend wie Scherfestigkeit des Bodens («resistenza al taglio»); kein"
                     " Schweizer Beleg gelesen.")),
    "Durchstanzwiderstand": Wort(
        "resistenza al punzonamento", "resistenze al punzonamento", "f",
        quelle=(
                   "EPFL/SUPSI, Muttoni/Guandalini «Commento sul punzonamento secondo norma SIA "
                   "262» (Suchauszug)"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Normalkraftwiderstand": Wort(
        "resistenza allo sforzo normale", "resistenze allo sforzo normale", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher=(
                     "Kein Beleg gelesen; «sforzo normale» ist die übliche italienische "
                     "Bezeichnung der Normalkraft.")),
    "Bemessungswert": Wort(
        "valore di dimensionamento", "valori di dimensionamento", "m",
        quelle=(
                   "EPFL/SUPSI, Muttoni/Guandalini «Commento sul punzonamento secondo norma SIA "
                   "262» (Suchauszug); BABS TWK 2017 Beispiele it, babs.admin.ch (Suchauszug)"),
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; Schweizer Form aus Suchauszügen; "
                     "Eurocode/Italien: «valore di progetto» (IATE 1712110).")),
    "Mittelwert": Wort(
        "valore medio", "valori medi", "m",
        quelle=(
                   "keine öffentliche Quelle gelesen, übliche Fachsprache; IATE 1350502 nennt "
                   "«media»")),
    "charakteristischer Wert": Wort(
        "valore caratteristico", "valori caratteristici", "m",
        quelle="https://iate.europa.eu/entry/result/1552437"),
    "Widerstandsbeiwert": Wort(
        "coefficiente di resistenza", "coefficienti di resistenza", "m",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher=(
                     "Nicht bestätigt; IATE nur im Sinn Strömungswiderstand. Alternative: «fattore"
                     " di resistenza».")),
    "Partialfaktor": Wort(
        "fattore parziale", "fattori parziali", "m",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache (SIA 260 it)",
        unsicher=(
                     "SIA-Form nicht bestätigt; Eurocode/Italien: «coefficiente parziale (di "
                     "sicurezza)».")),
    "Erfüllungsgrad": Wort(
        "grado di conformità", "gradi di conformità", "m",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher=(
                     "Kein Beleg gefunden; gebildet nach dem Französischen. Alternativen: «fattore"
                     " di conformità», «grado di adempimento».")),
    "Durchstanzen": Wort(
        "punzonamento", "punzonamento", "m",
        quelle=(
                   "EPFL/SUPSI, Muttoni/Guandalini «Commento sul punzonamento secondo norma SIA "
                   "262» (Suchauszug)"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Nachweisschnitt": Wort(
        "sezione di controllo", "sezioni di controllo", "f",
        quelle="hilti.ch, Leitfaden Durchstanzen SIA 262 fr/it (Suchauszug)",
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; Muttoni/Guandalini schreiben auch "
                     "«perimetro di controllo» (für u).")),
    "Knicken": Wort(
        "instabilità flessionale", "instabilità flessionale", "f",
        quelle="https://iate.europa.eu/entry/result/1405812",
        unsicher=(
                     "Allgemeiner auch «instabilità a carico di punta» (Wikipedia it); kein "
                     "Schweizer Beleg.")),
    "Knicklänge": Wort(
        "lunghezza di libera inflessione", "lunghezze di libera inflessione", "f",
        quelle=(
                   "dlubal.com/it, Handbücher und Wissensdatenbank (Suchauszug); "
                   "https://iate.europa.eu/entry/result/1405815")),
    "Schlankheit": Wort(
        "snellezza", "snellezze", "f",
        quelle="https://iate.europa.eu/entry/result/1154517"),
    "Kippen": Wort(
        "svergolamento", "svergolamento", "m",
        quelle="Vorlesungen Stahlbau units.it/unibs.it (Suchauszüge)",
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; IATE 1405826 und Dlubal: «instabilità "
                     "flesso-torsionale»; kein Schweizer Beleg.")),
    "Kipplänge": Wort(
        "lunghezza di svergolamento", "lunghezze di svergolamento", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher=(
                     "Kein Beleg; Dlubal: «lunghezza di libera inflessione» für das "
                     "Biegedrillknicken (L_cr,LT).")),
    "Beulen": Wort(
        "imbozzamento", "imbozzamento", "m",
        quelle="https://iate.europa.eu/entry/result/1405830"),
    "Gleiten": Wort(
        "scorrimento", "scorrimento", "m",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache (EN 1997 it)",
        unsicher=(
                     "IATE 1244451 nennt «resistenza allo scivolamento»; der Eurocode 7 "
                     "italienisch schreibt «scorrimento».")),
    "Grundbruch": Wort(
        "rottura del terreno di fondazione", "rotture del terreno di fondazione", "f",
        quelle="TERMDAT https://www.termdat.bk.admin.ch/entry/531306",
        unsicher="TERMDAT nennt daneben «cedimento del terreno di fondazione»."),
    "Riss": Wort("fessura", "fessure", "f", quelle="https://iate.europa.eu/entry/result/1698303"),
    "Rissbreite": Wort(
        "ampiezza delle fessure", "ampiezze delle fessure", "f",
        quelle="dlubal.com/it, Handbücher und Wissensdatenbank (Suchauszug); ideastatica.com/it",
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; Eurocode-Form; Schweizer Form nicht "
                     "belegt, möglich auch «apertura delle fessure».")),
    "Rissmoment": Wort(
        "momento di fessurazione", "momenti di fessurazione", "m",
        quelle="dlubal.com/it, Handbücher und Wissensdatenbank (Suchauszug)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Mindestbewehrung": Wort(
        "armatura minima", "armature minime", "f",
        quelle="dlubal.com/it, Handbücher und Wissensdatenbank (Suchauszug)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Duktilität": Wort(
        "duttilità", "duttilità", "f",
        quelle="https://iate.europa.eu/entry/result/1425628"),
    "Verformungsvermögen": Wort(
        "capacità di deformazione", "capacità di deformazione", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Kein Beleg gelesen; auch «capacità deformativa»."),
    "Bruch": Wort(
        "rottura", "rotture", "f",
        quelle=(
                   "https://iate.europa.eu/entry/result/1621748; "
                   "https://iate.europa.eu/entry/result/1404818")),
    "Fliessgrenze": Wort(
        "limite di snervamento", "limiti di snervamento", "m",
        quelle=(
                   "https://iate.europa.eu/entry/result/765988; "
                   "https://iate.europa.eu/entry/result/1490034")),
    "Fliessdehnung": Wort(
        "deformazione di snervamento", "deformazioni di snervamento", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Kein Beleg gelesen; in der Lehre üblich."),
    "Bruchdehnung": Wort(
        "allungamento a rottura", "allungamenti a rottura", "m",
        quelle="https://iate.europa.eu/entry/result/1580579",
        unsicher="Für Beton eher «deformazione ultima»."),
    "Druckfestigkeit": Wort(
        "resistenza alla compressione", "resistenze alla compressione", "f",
        quelle="https://iate.europa.eu/entry/result/1401627",
        unsicher="Eurocode it auch «resistenza a compressione» (IATE 1401627)."),
    "Zugfestigkeit": Wort(
        "resistenza alla trazione", "resistenze alla trazione", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Kein eigener Eintrag gelesen; auch «resistenza a trazione»."),
    "Scherfestigkeit": Wort(
        "resistenza al taglio", "resistenze al taglio", "f",
        quelle="https://iate.europa.eu/entry/result/1401628"),
    "Elastizitätsmodul": Wort(
        "modulo di elasticità", "moduli di elasticità", "m",
        quelle="https://iate.europa.eu/entry/result/1420798"),
    "Steifigkeit": Wort(
        "rigidezza", "rigidezze", "f",
        quelle="https://iate.europa.eu/entry/result/1400402"),
    "Biegesteifigkeit": Wort(
        "rigidezza flessionale", "rigidezze flessionali", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher=(
                     "IATE 1486577 nennt «resistenza alla flessione» – fachlich falsch; gewählt "
                     "die übliche Form, auch «rigidezza a flessione».")),
    "Trägheitsmoment": Wort(
        "momento d’inerzia", "momenti d’inerzia", "m",
        quelle="https://iate.europa.eu/entry/result/1622908"),
    "Widerstandsmoment": Wort(
        "modulo di resistenza", "moduli di resistenza", "m",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Kein Beleg gelesen."),
    "Schwerpunkt": Wort(
        "baricentro", "baricentri", "m",
        quelle=(
                   "https://iate.europa.eu/entry/result/1329368; "
                   "https://iate.europa.eu/entry/result/3508097")),
    "Nulllinie": Wort(
        "asse neutro", "assi neutri", "m",
        quelle="https://iate.europa.eu/entry/result/1400344"),
    "Druckzone": Wort(
        "zona compressa", "zone compresse", "f",
        quelle="Vorlesungen Stahlbeton unipd.it/units.it (Suchauszüge)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Druckzonenhöhe": Wort(
        "altezza della zona compressa", "altezze della zona compressa", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Kein Beleg; Italien sagt oft «profondità dell’asse neutro»."),
    "Hebelarm": Wort(
        "braccio di leva", "bracci di leva", "m",
        quelle=(
                   "BABS TWK 2017 Beispiele it, babs.admin.ch (Suchauszug); "
                   "https://iate.europa.eu/entry/result/1562082"),
        unsicher="Eurocode it: «braccio della coppia interna»."),
    "Druckdiagonale": Wort(
        "diagonale compressa", "diagonali compresse", "f",
        quelle="keine öffentliche Quelle gelesen, übliche Fachsprache",
        unsicher="Kein Beleg gelesen; Eurocode it auch «puntone di calcestruzzo»."),
    "Druckstrebe": Wort(
        "puntone", "puntoni", "m",
        quelle="Wikipedia en «Strut» → it «Puntone»; https://iate.europa.eu/entry/result/1592028"),
    "statische Höhe": Wort(
        "altezza statica", "altezze statiche", "f",
        quelle=(
                   "EPFL/SUPSI, Muttoni/Guandalini «Commento sul punzonamento secondo norma SIA "
                   "262» (Suchauszug); BABS TWK 2017 Beispiele it, babs.admin.ch (Suchauszug)"),
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; Schweizer Form; Eurocode/Italien: "
                     "«altezza utile».")),
    "Spannungsblock": Wort(
        "diagramma rettangolare delle tensioni", "diagrammi rettangolari delle tensioni", "m",
        quelle="Vorlesungen Stahlbeton unipd.it/unica.it (Suchauszüge)",
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; In der italienischen Lehre oft "
                     "unübersetzt «stress block».")),
    "Werkstoffgesetz": Wort(
        "legame costitutivo", "legami costitutivi", "m",
        quelle="Vorlesungen Stahlbeton units.it/unipd.it (Suchauszüge)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Bewehrung": Wort(
        "armatura", "armature", "f",
        quelle=(
                   "https://www.dlubal.com/it/download-e-info/documentazione/manuali-online/rfem-6"
                   "-verifica-calcestruzzo/000538")),
    "Längsbewehrung": Wort(
        "armatura longitudinale", "armature longitudinali", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Querkraftbewehrung": Wort(
        "armatura a taglio", "armature a taglio", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «armatura per il taglio»"),
    "Durchstanzbewehrung": Wort(
        "armatura a punzonamento", "armature a punzonamento", "f",
        quelle=(
                   "https://www.dlubal.com/it/download-e-info/documentazione/manuali-online/rfem-6"
                   "-verifica-calcestruzzo/000538"),
        unsicher="auch «armatura di punzonamento» / «armatura antipunzonamento»"),
    "Biegebewehrung": Wort(
        "armatura a flessione", "armature a flessione", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; nicht online belegt; auch "
                     "«armatura flessionale»")),
    "Zugbewehrung": Wort(
        "armatura tesa", "armature tese", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Grundbewehrung": Wort(
        "armatura di base", "armature di base", "f",
        quelle="Dlubal RFEM (it.), Fachgebrauch; nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; kein Normbegriff, nicht online "
                     "belegt")),
    "Zulage": Wort(
        "armatura aggiuntiva", "armature aggiuntive", "f",
        quelle="Dlubal RFEM (it.), Fachgebrauch; nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; kein Normbegriff; auch «armatura"
                     " integrativa», «ferri aggiuntivi»")),
    "Bügel": Wort(
        "staffa", "staffe", "f",
        quelle=(
                   "https://www.dlubal.com/it/download-e-info/documentazione/manuali-online/rfem-6"
                   "-verifica-calcestruzzo/000538")),
    "Stabdurchmesser": Wort(
        "diametro della barra", "diametri delle barre", "m",
        quelle=(
                   "https://www.dlubal.com/it/download-e-info/documentazione/manuali-online/rfem-6"
                   "-verifica-calcestruzzo/000538 («diametro barra»)")),
    "Teilung": Wort(
        "interasse", "interassi", "m",
        quelle="Fachgebrauch (it.); nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Dlubal sagt «distanza»; auch "
                     "«passo»")),
    "Betonüberdeckung": Wort(
        "copriferro", "copriferri", "m",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Bewehrungslage": Wort(
        "strato di armatura", "strati di armatura", "m",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; nicht online belegt; auch "
                     "«ordine di armatura»")),
    "Verbund": Wort(
        "aderenza", "aderenza", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; im Sinn Verbundbau: "
                     "«collaborazione», SIA 264 «costruzione mista»")),
    "Verankerung": Wort(
        "ancoraggio", "ancoraggi", "m",
        quelle=(
                   "https://www.dlubal.com/it/download-e-info/documentazione/manuali-online/rfem-6"
                   "-verifica-calcestruzzo/000538")),
    "Verankerungslänge": Wort(
        "lunghezza di ancoraggio", "lunghezze di ancoraggio", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Übergreifungsstoss": Wort(
        "giunzione per sovrapposizione", "giunzioni per sovrapposizione", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; oft kurz «sovrapposizione»"),
    "Litze": Wort(
        "trefolo", "trefoli", "m",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Spannglied": Wort(
        "cavo di precompressione", "cavi di precompressione", "m",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Dübel": Wort(
        "connettore", "connettori", "m",
        quelle=(
                   "EN 1994-1-1 (Eurocode 4), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Kopfbolzen: «piolo» / «piolo a "
                     "testa» (Dlubal)")),
    "Verdübelung": Wort(
        "connessione", "connessioni", "f",
        quelle=(
                   "EN 1994-1-1 (Eurocode 4), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Verdübelungsgrad: «grado di "
                     "connessione»")),
    "Stahlpilz": Wort(
        "fungo in acciaio", "funghi in acciaio", "m",
        quelle="Leviat it-CH, Produktinfo HSP (Suchergebnis)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Grösstkorn": Wort(
        "diametro massimo dell’aggregato", "diametri massimi dell’aggregato", "m",
        quelle="Fachgebrauch (it.); nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Schweizer Fassung nicht belegt; "
                     "vermutlich «diametro massimo dei granuli» (SIA 262 it.) – prüfen")),
    "Festigkeitsklasse": Wort(
        "classe di resistenza", "classi di resistenza", "f",
        quelle=(
                   "EN 1992-1-1 (Eurocode 2), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Feuchteklasse": Wort(
        "classe di umidità", "classi di umidità", "f",
        quelle=(
                   "Lignum Compact (lignum.ch, it.), Suchergebnis («classi di umidità 1 e 2 "
                   "secondo SIA 265»)"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Expositionsklasse": Wort(
        "classe di esposizione", "classi di esposizione", "f",
        quelle=(
                   "https://holcim.ch/sites/switzerland/files/docs/betonnorm_sn-en-206_it.pdf; CRB, "
                   "Merkblatt 14 (2017, it.) («classe di esposizione XC2(CH)»), Suchergebnisse"),
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Faserrichtung": Wort(
        "direzione della fibratura", "direzioni della fibratura", "f",
        quelle=(
                   "EN 1995-1-1 (Eurocode 5), Terminologie der Sprachfassung; nicht online "
                   "eingesehen"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «direzione delle fibre»"),
    "Abrostung": Wort(
        "perdita di spessore per corrosione", "perdite di spessore per corrosione", "f",
        quelle="Suchergebnisse (polimi/polito, Korrosion Stahl)",
        unsicher="nur aus Auszügen einer Suche belegt; Schweizer Gebrauch nicht belegt"),
    "Mauerstein": Wort(
        "elemento per muratura", "elementi per muratura", "m",
        quelle="Suchergebnisse (laterizio.it, ediltecnico.it, EC6/NTC)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Mörtel": Wort(
        "malta", "malte", "f",
        quelle="Suchergebnisse (laterizio.it, ediltecnico.it, EC6/NTC)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Lagerfuge": Wort(
        "giunto orizzontale", "giunti orizzontali", "m",
        quelle="Suchergebnisse (ediltecnico.it, EC6/NTC)",
        unsicher="nur aus Auszügen einer Suche belegt; auch «giunto di letto»"),
    "Stossfuge": Wort(
        "giunto verticale", "giunti verticali", "m",
        quelle="Suchergebnisse (ediltecnico.it, EC6/NTC)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Verputz": Wort(
        "intonaco", "intonaci", "m",
        quelle="Fachgebrauch (it.); nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Kohäsion": Wort(
        "coesione", "coesione", "f",
        quelle="Suchergebnisse (va.mite.gov.it, Stabilità pendii)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Reibungswinkel": Wort(
        "angolo di attrito interno", "angoli di attrito interno", "m",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «angolo di resistenza al "
                     "taglio» (NTC)")),
    "Wichte": Wort(
        "peso di volume", "pesi di volume", "m",
        quelle="Fachgebrauch Geotecnica (it.); nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «peso specifico», «peso "
                     "dell’unità di volume»")),
    "Bettung": Wort(
        "fondazione elastica", "fondazioni elastiche", "f",
        quelle="Suchergebnisse (Dlubal it., Units: modello di Winkler)",
        unsicher="nur aus Auszügen einer Suche belegt; auch «suolo elastico», «letto di molle»"),
    "Bettungsmodul": Wort(
        "coefficiente di sottofondo", "coefficienti di sottofondo", "m",
        quelle="Units/Unina Kursunterlagen Fondazioni (Suchergebnisse)",
        unsicher=(
                     "nur aus Auszügen einer Suche belegt; auch «costante di Winkler», «modulo di "
                     "reazione del terreno»")),
    "Mantelreibung": Wort(
        "attrito laterale", "attriti laterali", "m",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Spitzendruck": Wort(
        "resistenza alla punta", "resistenze alla punta", "f",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Bohrpfahl": Wort(
        "palo trivellato", "pali trivellati", "m",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Mikropfahl": Wort(
        "micropalo", "micropali", "m",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Anker": Wort(
        "tirante d’ancoraggio", "tiranti d’ancoraggio", "m",
        quelle="EN 1537 it.; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; oft kurz «tirante»"),
    "Erdwiderstand": Wort(
        "spinta passiva", "spinte passive", "f",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «resistenza passiva»"),
    "Tragfähigkeitsfaktor": Wort(
        "fattore di capacità portante", "fattori di capacità portante", "m",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch"),
    "Böschung": Wort(
        "scarpata", "scarpate", "f",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; natürlich: «pendio»"),
    "Gleitfläche": Wort(
        "superficie di scorrimento", "superfici di scorrimento", "f",
        quelle="Suchergebnisse (va.mite.gov.it, Stabilità pendii)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Gleitkörper": Wort(
        "massa scivolante", "masse scivolanti", "f",
        quelle="Fachgebrauch (it.); nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; als Keil: «cuneo di "
                     "scorrimento»; auch «corpo di frana»")),
    "Lamelle": Wort(
        "concio", "conci", "m",
        quelle="Suchergebnisse (va.mite.gov.it, «metodo dei conci»)",
        unsicher="nur aus Auszügen einer Suche belegt; auch «striscia» («metodo delle strisce»)"),
    "Grundwasser": Wort(
        "acqua sotterranea", "acque sotterranee", "f",
        quelle="UFAM (it.), Fachgebrauch; nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; geotechnisch oft «falda»"),
    "Grundwasserspiegel": Wort(
        "livello della falda", "livelli della falda", "m",
        quelle="EN 1997-1 (Eurocode 7), Terminologie der Sprachfassung; nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; auch «livello di falda», «quota "
                     "della falda»")),
    "Baugrund": Wort(
        "terreno di fondazione", "terreni di fondazione", "m",
        quelle=(
                   "https://api3.geo.admin.ch/rest/services/api/MapServer?searchText=gefahren&lang"
                   "=it (Ebenen UFAM, SIA 261) («Carta dei terreni di fondazione»)")),
    "Lockergestein": Wort(
        "roccia sciolta", "rocce sciolte", "f",
        quelle=("SIA 267:2013, 1.1, S. 9 (in der Erklärung von «Boden») und SIA 261:2020, "
                "16.2.2, Tabelle 24; ohne Übersetzung dort"),
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch (UFAM, swisstopo «rocce sciolte»)"),
    "Baugrundklasse": Wort(
        "classe del suolo di fondazione", "classi del suolo di fondazione", "f",
        quelle=(
                   "https://api3.geo.admin.ch/rest/services/api/MapServer?searchText=gefahren&lang"
                   "=it (Ebenen UFAM, SIA 261)"),
        unsicher="Kartentitel UFAM «classe dei terreni di fondazione»"),
    "Erdbebenzone": Wort(
        "zona sismica", "zone sismiche", "f",
        quelle=(
                   "https://api3.geo.admin.ch/rest/services/api/MapServer?searchText=gefahren&lang"
                   "=it (Ebenen UFAM, SIA 261)")),
    "Bauwerksklasse": Wort(
        "classe d’opera", "classi d’opera", "f",
        quelle="UFAM-Faltblatt it. «classe d’opera III» (Suchergebnis)",
        unsicher="nur aus Auszügen einer Suche belegt"),
    "Verhaltensbeiwert": Wort(
        "fattore di comportamento", "fattori di comportamento", "m",
        quelle="NTC 2018 / Fachgebrauch (it.); nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; EC8 it. und NTC 2008: «fattore "
                     "di struttura»; Schweizer Fassung nicht belegt")),
    "Fundamentsohle": Wort(
        "piano di posa della fondazione", "piani di posa delle fondazioni", "m",
        quelle="Fachgebrauch (it.); nicht online eingesehen",
        unsicher="nicht nachgeschlagen, aus dem Fachgebrauch; auch «base della fondazione»"),
    "Einbindetiefe": Wort(
        "profondità di incastro", "profondità di incastro", "f",
        quelle="Fachgebrauch (it.); nicht online eingesehen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Fundament: «profondità del piano"
                     " di posa»; Wand: «profondità di infissione»")),
    "Projekt": Wort(
        "progetto", "progetti", "m",
        quelle=(
                   "https://www.dlubal.com/it/soluzioni/normativa/norme-svizzere-sia («Progetto di"
                   " aste e superfici»); Wikidata (wbgetentities, Labels/Sitelinks) Q170584")),
    "Material": Wort(
        "materiale", "materiali", "m",
        quelle=(
                   "https://www.dlubal.com/it/soluzioni/normativa/norme-svizzere-sia "
                   "(«materiali»); Wikidata (wbgetentities, Labels/Sitelinks)")),
    "Eintrag": Wort(
        "voce", "voci", "f",
        quelle=(
                   "https://learn.microsoft.com/it-it/contribute/content/markdown-reference («Ogni"
                   " voce della prima colonna»); https://www.dlubal.com/it/download-e-info/documen"
                   "tazione/manuali-online/rfem-6/002454 («Voci della relazione»)")),
    "Bericht": Wort(
        "relazione", "relazioni", "f",
        quelle=(
                   "https://www.dlubal.com/it/download-e-info/documentazione/manuali-online/rfem-6"
                   "/002454 («Relazioni di calcolo»); Wikidata (wbgetentities, Labels/Sitelinks) "
                   "(Bericht → relazione)"),
        unsicher=(
                     "Vollform «relazione di calcolo» (Dlubal); in der Schweizer Verwaltung ist "
                     "«rapporto» (m) für Bericht häufig, für den Rechenbericht aber «relazione».")),
    "Herleitung": Wort(
        "sviluppo", "sviluppi", "m",
        quelle="keine Fundstelle gelesen; allgemeiner Fachgebrauch",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Keine Quelle gefunden. "
                     "Alternativen «passaggi di calcolo», «derivazione» (eher mathematisch).")),
    "Berechnung": Wort(
        "calcolo", "calcoli", "m",
        quelle=(
                   "https://www.dlubal.com/it/soluzioni/normativa/norme-svizzere-sia («un calcolo "
                   "dettagliato»); Wikidata (wbgetentities, Labels/Sitelinks)")),
    "Datei": Wort(
        "file", "file", "m",
        quelle=(
                   "Wikidata (wbgetentities, Labels/Sitelinks) Q82753; "
                   "https://learn.microsoft.com/it-it/contribute/content/markdown-reference («il "
                   "file»)")),
    "Vorlage": Wort(
        "modello", "modelli", "m",
        quelle=(
                   "https://www.dlubal.com/it/download-e-info/documentazione/manuali-online/rfem-6"
                   "/002454 («Modelli di relazione di calcolo»)"),
        unsicher=(
                     "«modello» heisst auch das Rechenmodell; Alternative «template» (m, "
                     "invariabel).")),
    "Beispiel": Wort(
        "esempio", "esempi", "m",
        quelle=(
                   "Wikidata (wbgetentities, Labels/Sitelinks) Q14944328; Dlubal it «esempi di "
                   "verifica»")),
    "Hinweis": Wort(
        "nota", "note", "f",
        quelle=(
                   "https://learn.microsoft.com/it-it/contribute/content/markdown-reference (Alert"
                   " «Nota»)")),
    "Warnung": Wort(
        "avviso", "avvisi", "m",
        quelle=(
                   "https://learn.microsoft.com/it-it/contribute/content/markdown-reference (Alert"
                   " «Avviso»)"),
        unsicher="Wikidata Q1759104 nennt «avvertimento» (m); in Software ist «avviso» üblich."),
    "Annahme": Wort(
        "ipotesi", "ipotesi", "f",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q41719 (Hypothese → ipotesi)",
        unsicher=(
                     "Quelle belegt «Hypothese»; im Ingenieurgebrauch «ipotesi di calcolo». "
                     "Alternative «assunzione» (f).")),
    "Formelsammlung": Wort(
        "raccolta di formule", "raccolte di formule", "f",
        quelle="keine Fundstelle gelesen; allgemeiner Fachgebrauch",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Wikidata Q351244 nennt "
                     "«formulario» (m) – im Tessin heisst so aber das amtliche Formular (ti.ch "
                     "«formulari»); darum «raccolta di formule».")),
    "Querschnittsanalyse": Wort(
        "analisi della sezione", "analisi delle sezioni", "f",
        quelle=(
                   "Dlubal it, RSECTION («Definizione proprietà di sezioni e analisi di tensioni»,"
                   " https://www.dlubal.com/it/img/046453)"),
        unsicher="Die Wendung selbst nicht wörtlich gefunden; Alternative «analisi sezionale»."),
    "Balkensystem": Wort(
        "sistema di travi", "sistemi di travi", "m",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q3705329 (trave)",
        unsicher=(
                     "Zusammensetzung selbst nicht belegt; Alternativen «telaio», «struttura "
                     "intelaiata» (Dlubal it: «strutture intelaiate»).")),
    "Einheit": Wort(
        "unità", "unità", "f",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q47574 (unità di misura)"),
    "Norm": Wort(
        "norma", "norme", "f",
        quelle=(
                   "https://www.dlubal.com/it/soluzioni/normativa/norme-svizzere-sia («secondo le "
                   "norme svizzere SIA 260»)")),
    "Normstelle": Wort(
        "cifra", "cifre", "f",
        quelle="Schweizer Gebrauch (Ziffer = cifra); keine HTML-Seite gelesen",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Schweizer Dokumente schreiben "
                     "auch «punto» («SN EN 206, punto 6.2.2»); für die Stelle selbst "
                     "«disposizione» (f).")),
    "Diagramm": Wort(
        "diagramma", "diagrammi", "m",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q959962",
        unsicher="Für ein Datendiagramm auch «grafico» (m), Wikidata (Chart)."),
    "Zeichnung": Wort(
        "disegno", "disegni", "m",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q192521 (disegno tecnico)",
        unsicher="Im Tessin heisst das Planblatt «piano» (m) oder «tavola» (f)."),
    "Ansicht": Wort(
        "vista", "viste", "f",
        quelle="keine Fundstelle gelesen; allgemeiner Fachgebrauch",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Keine Quelle gelesen; für die "
                     "Ansicht im Plan «prospetto» (m) oder «facciata» (f).")),
    "Grundriss": Wort(
        "pianta", "piante", "f",
        quelle=(
                   "Wikidata (wbgetentities, Labels/Sitelinks) Q18965 (itwiki «Pianta "
                   "(architettura)»)")),
    "Schnitt": Wort(
        "sezione", "sezioni", "f",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) (Cross section → sezione)"),
    "Ergebnis": Wort(
        "risultato", "risultati", "m",
        quelle=(
                   "https://www.dlubal.com/it/download-e-info/documentazione/manuali-online/rfem-6"
                   "/002454 («Risultati ordinati per oggetti»); Wikidata (wbgetentities, "
                   "Labels/Sitelinks)")),
    "Eingabe": Wort(
        "dato di input", "dati di input", "m",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) (Eingabe und Ausgabe → input/output)",
        unsicher=(
                     "Alternativen «immissione» (f, Vorgang), «input» (m, invariabel), «dati "
                     "d’ingresso».")),
    "Kennwert": Wort(
        "proprietà", "proprietà", "f",
        quelle=(
                   "Dlubal it, RSECTION («Definizione proprietà di sezioni e analisi di tensioni»,"
                   " https://www.dlubal.com/it/img/046453)"),
        unsicher="Alternativen «caratteristica» (f), «parametro» (m)."),
    "Sorte": Wort(
        "classe", "classi", "f",
        quelle=(
                   "https://biblus.acca.it/classe-di-resistenza-calcestruzzo/; Schweizer Gebrauch "
                   "«classe di resistenza a compressione C30/37» (ti.ch, Suchauszug)"),
        unsicher=(
                     "«tipo di calcestruzzo» heisst in der Schweiz der NPK-Typ; für Stahl auch "
                     "«tipo» (m) oder «qualità» (f).")),
    "Werkstoff": Wort(
        "materiale", "materiali", "m",
        quelle=(
                   "https://www.dlubal.com/it/soluzioni/normativa/norme-svizzere-sia; Wikidata "
                   "(wbgetentities, Labels/Sitelinks)")),
    "Bemessung": Wort(
        "dimensionamento", "dimensionamenti", "m",
        quelle=(
                   "https://www.dlubal.com/it/soluzioni/normativa/norme-svizzere-sia («il "
                   "dimensionamento preciso e conforme alla norma»)"),
        unsicher=(
                     "Software schreibt oft «verifica» oder «progettazione» (Dlubal); Schweizer "
                     "Gebrauch «dimensionamento» (BABS ITC 2017).")),
    "Handrechnung": Wort(
        "calcolo manuale", "calcoli manuali", "m",
        quelle="keine Fundstelle gelesen; allgemeiner Fachgebrauch",
        unsicher=(
                     "nicht nachgeschlagen, aus dem Fachgebrauch; Keine Quelle gelesen; "
                     "Alternative «calcolo a mano».")),
    "Näherung": Wort(
        "approssimazione", "approssimazioni", "f",
        quelle="Wikidata (wbgetentities, Labels/Sitelinks) Q27058"),
    "Verfahren": Wort(
        "metodo", "metodi", "m",
        quelle=(
                   "https://www.dlubal.com/it/soluzioni/normativa/norme-svizzere-sia («il metodo "
                   "multimodale dello spettro di risposta»)"),
        unsicher="Für einen Ablauf «procedimento» (m) oder «procedura» (f)."),
}


#: Die Wörter und Wendungen einer Normstelle
#: (:mod:`opencivil.core.sprache.normstelle`), je nach dem deutschen.
NORMSTELLE: Dict[str, str] = {
    "aus zweiter Hand": "di seconda mano",
    "nach Vorgabe, nicht nachgeschlagen": "per impostazione, non verificato nella norma",
    "nach Vorgabe": "per impostazione",
    "die Grenzdehnung nach Vorgabe": "la deformazione limite per impostazione",
    "als Grenzdehnung nach Vorgabe": "come deformazione limite per impostazione",
    "die Grenzstauchung nach Vorgabe": "l’accorciamento limite per impostazione",
    "die Grenze nach Vorgabe": "il limite per impostazione",
    "Untergrenze 1 nach Vorgabe": "limite inferiore 1 per impostazione",
    "Tabellen": "tabelle",
    "Tabelle": "tabella",
    "Figur": "figura",
    "Bild": "figura",
    "Kap.": "cap.",
    "Gl.": "eq.",
    "Anhang": "allegato",
    "Abschnitt": "sezione",
    "Folie": "diapositiva",
    "Buch": "Libro",
    "und": "e",
    "bis": "a",
    "mit": "con",
}
