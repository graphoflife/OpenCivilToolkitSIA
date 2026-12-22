# Die Sätze aus web/js/bs*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "A und I nach den Formeln der Vorlage, Masse in mm":
        "A et I selon les formules [Vorlage:du], dimensions en mm",
    "A und I von Hand": "A et I à la main",
    "A und I_y des Bruttoquerschnitts der gewählten Querschnittsanalyse":
        "A et I_y de [Querschnitt:le] brute de [Querschnittsanalyse:le] choisie",
    (
        "A, I_y und I_z des Bruttoquerschnitts der gewählten Querschnittsanalyse, y waagrecht bei "
        "β = 0; I_T rechnet sie dafür numerisch, ohne Bewehrung. I_yz bleibt aussen vor; ist es "
        "gross, sagt es ein Hinweis"):
        (
            "A, I_y et I_z de [Querschnitt:le] brute de [Querschnittsanalyse:le] choisie, y "
            "horizontal pour β = 0 ; elle calcule I_T numériquement, sans [Bewehrung:sg]. I_yz est"
            " ignoré ; s’il est grand, [Hinweis:un] le signale"),
    "A, I_y, I_z und I_T nach den Formeln der Vorlage, Masse in mm":
        "A, I_y, I_z et I_T selon les formules [Vorlage:du], dimensions en mm",
    "A, I_y, I_z und I_T von Hand": "A, I_y, I_z et I_T à la main",
    "Angeschrieben": "Valeurs indiquées",
    "Anlegen unter «Statik-Analyse» mit «+ Diagramm».":
        "À créer sous « Analyse statique » avec « + [Diagramm:Sg] ».",
    "Ansicht": "[Ansicht:Sg]",
    "Auf eine Linie oder einen Knoten klicken.": "Cliquer sur une ligne ou [Knoten:un].",
    "Aus welcher Richtung das Diagramm das System zeigt":
        "Direction depuis laquelle [Diagramm:le] montre le système",
    "Bettung · gesetzt": "[Bettung:Sg] · défini",
    "Bettungsziffer je Meter Stab": "[Bettungsmodul:Sg] par mètre de [Stab:sg]",
    "Diagramm wird gerechnet …": "[Diagramm:Sg] en cours de [Berechnung:sg] …",
    (
        "Die Materialien: Knopf «Material» unter der Zeichnung – «gemäss Querschnitt»: der Beton "
        "der Platte oder Analyse"):
        (
            "[Material:Les] : bouton « [Material:Sg] » sous [Zeichnung:le] – « selon "
            "[Querschnitt:le] » : [Beton:le] de [Platte:le] ou de l’analyse"),
    "Die Querschnitte: Knopf «Querschnitte» unter der Zeichnung":
        "[Querschnitt:Les] : bouton « [Querschnitt:Pl] » sous [Zeichnung:le]",
    "Die Richtungen darunter passen zu keiner Vorwahl":
        "Les directions ci-dessous ne correspondent à aucun préréglage",
    "Die gestrichelte Faser: dort zieht ein positives Moment":
        "La fibre en traitillé : [Moment:un] positif y produit de la traction",
    "Diese Richtung bezieht sich auf einen Stab – auf eine Linie klicken.":
        "Cette direction se rapporte à [Stab:un] – cliquer sur une ligne.",
    "Drehachse": "[Achse:Sg] de [Verdrehung:sg]",
    "Drehung": "[Verdrehung:Sg]",
    "Drehung im Rechtssinn": "[Verdrehung:Sg] main droite",
    "Drehwinkel β": "[Verdrehung:Sg] β",
    "E und ρ von Hand, etwa für Holz": "E et ρ à la main, p. ex. pour [Holz:le]",
    "E, ρ und G von Hand, etwa für Holz": "E, ρ et G à la main, p. ex. pour [Holz:le]",
    (
        "EA, EI am Bruttoquerschnitt, beim Beton ungerissen und ohne Bewehrung (SIA 262:2025, "
        "4.1.4.1.3); Theorie 1. Ordnung"):
        (
            "EA, EI sur [Querschnitt:le] brute, pour [Beton:le] non fissuré et sans [Bewehrung:sg]"
            " (SIA 262:2025, 4.1.4.1.3) ; théorie du 1er ordre"),
    (
        "EA, EI_y, EI_z und GI_T am Bruttoquerschnitt, beim Beton ungerissen und ohne Bewehrung "
        "(SIA 262:2025, 4.1.4.1.3); Theorie 1. Ordnung, Torsion nach St. Venant ohne "
        "Wölbkrafttorsion"):
        (
            "EA, EI_y, EI_z et GI_T sur [Querschnitt:le] brute, pour [Beton:le] non fissuré et "
            "sans [Bewehrung:sg] (SIA 262:2025, 4.1.4.1.3) ; théorie du 1er ordre, [Torsion:sg] de"
            " Saint-Venant sans [Torsion:sg] gênée"),
    "Ein Moment positiv im Gegenuhrzeigersinn": "[Moment:Un] est positif dans le sens antihoraire",
    "Ein Moment positiv im Rechtssinn um seine Drehachse":
        (
            "[Moment:Un] est positif selon la règle de la main droite autour de son [Achse:sg] de "
            "[Verdrehung:sg]"),
    "Eine verteilte Last gehört auf eine Linie – dort klicken.":
        "[Last:Un] répartie se place sur une ligne – cliquer là.",
    "Faser": "Fibre",
    "Faser auf der Seite von z": "Fibre du côté de z",
    "Federsteifigkeit in {richtung}": "[Steifigkeit:Sg] du ressort en {richtung}",
    "Grenzwerte je Fall": "Valeurs extrêmes par cas",
    "Halt in {richtung}": "Blocage en {richtung}",
    (
        "In einer Richtung des Systems je Meter Projektion statt je Meter Stab – wie Schnee auf "
        "einem geneigten Dach"):
        (
            "Dans une direction du système, par mètre de projection au lieu de par mètre de "
            "[Stab:sg] – comme [Schnee:le] sur [Dach:un] inclinée"),
    "Kein Lager": "[Auflager:Aucun]",
    "Kein Lastfall gewählt – oben neben «Last» einen wählen.":
        "[Lastfall:Aucun] choisi – en choisir un en haut, à côté de « [Last:Sg] ».",
    "Kein Lastfall.": "[Lastfall:Aucun].",
    "Kein Moment": "[Moment:Aucun]",
    "Keine Momente, wie ein Kugelgelenk": "[Moment:Aucun], comme une rotule sphérique",
    "Knoten {knoten}": "[Knoten:Sg] {knoten}",
    (
        "Lager des Knotens – gelenkig hält jede Verschiebung, verschieblich nur die lotrechte, "
        "eingespannt alles; darunter jede Richtung für sich"):
        (
            "[Auflager:Sg] [Knoten:du] – articulé retient tout [Verschiebung:sg], glissant "
            "seulement le vertical, encastré tout ; en dessous, chaque direction séparément"),
    "Lagerkraft nach oben positiv": "[Auflagerkraft:Sg] positive vers le haut",
    "Lagerkraft positiv entlang der Achsen des Systems":
        "[Auflagerkraft:Sg] positive selon [Achse:les] du système",
    "Lagerkräfte auf das Tragwerk": "[Auflagerkraft:Pl] sur [Tragwerk:le]",
    "Last – auf eine Linie klicken, eine Einzellast oder ein Moment auch an einen Knoten":
        (
            "[Last:Sg] – cliquer sur une ligne ; [Einzellast:un] ou [Moment:un] aussi sur "
            "[Knoten:un]"),
    "Last ↓ positiv": "[Last:Sg] ↓ positive",
    "Linie – ein Stab, sobald sie einen Querschnitt hat":
        "Ligne – [Stab:un] dès qu’elle a [Querschnitt:un]",
    "Linienlager {lager}: fest oder gebettet":
        "[Auflager:Pl] linéaires {lager} : fixes ou sur [Bettung:sg]",
    "M > 0 zieht dort · N > 0 ist Zug": "M > 0 tend cette fibre · N > 0 est une traction",
    "M_y > 0 zieht dort": "M_y > 0 tend cette fibre",
    (
        "Mit dem Material «gemäss Querschnitt» stehen nur Querschnitte aus einer Platte oder "
        "Querschnittsanalyse zur Wahl – nur sie bringen einen Beton mit."):
        (
            "Avec [Material:le] « selon [Querschnitt:le] », seules [Querschnitt:les] issues "
            "d’[Platte:un] ou d’[Querschnittsanalyse:un] sont proposées – elles seules apportent "
            "[Beton:un]."),
    (
        "N > 0 Zug; M_y > 0 zieht an der gestrichelten Faser, auf der Seite von z; M_z > 0 an der "
        "Seite von y; T dreht im Rechtssinn um x"):
        (
            "N > 0 traction ; M_y > 0 tend la fibre en traitillé, du côté de z ; M_z > 0 du côté "
            "de y ; T tourne selon la règle de la main droite autour de x"),
    "N > 0 ist Zug": "N > 0 est une traction",
    "Noch kein Diagramm.": "Pas encore [Diagramm:de].",
    "Noch nicht gerechnet.": "Pas encore calculé.",
    "Positiv in Pfeilrichtung": "Positif dans le sens indiqué",
    (
        "Positiv in Pfeilrichtung: senkrecht nach unten, in x, y oder z des Systems, längs vom "
        "Anfang zum Ende, quer in y oder z des Stabs"):
        (
            "Positif dans le sens indiqué : verticalement vers le bas, en x, y ou z du système, "
            "longitudinalement du début à la fin, transversalement en y ou z de [Stab:le]"),
    (
        "Positiv in Pfeilrichtung: senkrecht nach unten, quer zur gestrichelten Faser, längs vom "
        "Anfang zum Ende"):
        (
            "Positif dans le sens indiqué : verticalement vers le bas, transversalement vers la "
            "fibre en traitillé, longitudinalement du début à la fin"),
    "Senkrecht und waagrecht je Meter Projektion statt je Meter Stab":
        (
            "Verticalement et horizontalement par mètre de projection au lieu de par mètre de "
            "[Stab:sg]"),
    "Stab {stab}": "[Stab:Sg] {stab}",
    (
        "Um welche Achse das Moment dreht: senkrecht nach unten, x, y oder z des Systems, längs – "
        "ein Torsionsmoment – oder quer in y oder z des Stabs"):
        (
            "Autour de quel [Achse:sg] tourne [Moment:le] : verticalement vers le bas, x, y ou z "
            "du système, longitudinal – [Torsionsmoment:un] – ou transversal en y ou z de "
            "[Stab:le]"),
    "Unter «Statik-Analyse» einen Lastfall oder eine Kombination wählen.":
        "Choisir [Lastfall:un] ou une combinaison sous « Analyse statique ».",
    "Verschiedene Arten – ihre Werte einzeln bearbeiten.":
        "Types différents – modifier leurs valeurs une à une.",
    "Wert am Ende der Linie – leer: wie am Anfang":
        "Valeur à la fin de la ligne – vide : comme au début",
    (
        "Wie weit der Querschnitt um die Achse des Stabs gedreht ist – er dreht y und z des Stabs,"
        " die gestrichelte Faser und die Linienlager quer"):
        (
            "De combien [Querschnitt:le] est tournée autour de [Achse:le] de [Stab:le] – elle fait"
            " tourner y et z de [Stab:le], la fibre en traitillé et [Auflager:les] linéaires "
            "transversaux"),
    "Wo die Last steht: in % der Linie ab ihrem Anfang":
        "Position de [Last:le] : en % de la ligne depuis son début",
    "Zu welchem Lastfall die Lasten gehören": "[Lastfall:Le] auquel appartiennent [Last:les]",
    "Zugseite": "Côté tendu",
    (
        "auf der Seite von z: an einem Stab, der waagrecht liegt, unten – «Umkehren» tauscht "
        "Anfang und Ende und dreht β so, dass der Querschnitt bleibt, wie er steht"):
        (
            "du côté de z : en bas pour [Stab:un] horizontale – « Inverser » échange début et fin "
            "et tourne β de sorte que [Querschnitt:le] reste telle quelle"),
    (
        "der Schubmodul für die Torsion: G_cm = E_cm / (2 · (1 + ν_c)) des Betons, G_a des "
        "Baustahls (SIA 263:2013, 3.2.2.1)"):
        (
            "le module de [Schub:sg] pour [Torsion:le] : G_cm = E_cm / (2 · (1 + ν_c)) [Beton:du],"
            " G_a [Baustahl:du] (SIA 263:2013, 3.2.2.1)"),
    "der Stab mit dem Wert steht klein daneben": "[Stab:le] correspondante figure en petit à côté",
    "die Lagerkräfte auf das Tragwerk": "[Auflagerkraft:les] sur [Tragwerk:le]",
    "die Lagerkräfte und -momente auf das Tragwerk":
        "[Auflagerkraft:les] et [Moment:les] de réaction sur [Tragwerk:le]",
    "die Werte an den Enden und je Stab die grössten, mit Punkt und Stelle":
        "les valeurs aux extrémités et les plus grandes par [Stab:sg], avec point et position",
    (
        "die Zugseite: an einer neuen Linie unten, an einer senkrechten links – im Fenster des "
        "Stabs umzuschalten; die Lasten bleiben dabei, wo sie wirken"):
        (
            "le côté tendu : en bas d’une nouvelle ligne, à gauche d’une ligne verticale – à "
            "changer dans la fenêtre de [Stab:le] ; [Last:les] restent là où elles agissent"),
    (
        "drehen: mit der rechten Maustaste ziehen, oder mit der linken bei gedrückter Alt-Taste – "
        "Alt mit einem Klick setzt einen Punkt ohne Fangen; oder ein Knopf: 3D, x-y, x-z, y-z; E "
        "legt die Arbeitsebene durch den gefangenen Punkt"):
        (
            "tourner : glisser avec le bouton droit de la souris, ou avec le gauche en maintenant "
            "Alt – Alt avec un clic place un point sans accrochage ; ou un bouton : 3D, x-y, x-z, "
            "y-z ; E fait passer le plan de travail par le point accroché"),
    "ein Lastfall oder eine Kombination – gerechnet wird jeder Fall":
        "[Lastfall:un] ou une combinaison – chaque cas est calculé",
    (
        "ein Stahlprofil aus der Tabelle – A und I_y oder I_z aus seinen Massen, in cm² und cm⁴; y"
        " ist die starke Achse, der Steg liegt dann in der Ebene des Rahmens"):
        (
            "[Profil:un] en acier tiré du tableau – A et I_y ou I_z selon ses dimensions, en cm² "
            "et cm⁴ ; y est [Achse:le] fort, [Steg:le] est alors dans le plan [Rahmen:du]"),
    (
        "ein Stahlprofil aus der Tabelle – y ist die starke Achse; bei β = 0 steht der Steg in der"
        " lotrechten Ebene des Stabs, gedreht wird mit dem Drehwinkel β der Linie"):
        (
            "[Profil:un] en acier tiré du tableau – y est [Achse:le] fort ; pour β = 0, [Steg:le] "
            "est dans le plan vertical de [Stab:le], on le tourne avec [Verdrehung:le] β de la "
            "ligne"),
    "ein Streifen b × h der gewählten Platte": "une bande b × h de [Platte:le] choisie",
    (
        "ein Streifen b × h der gewählten Platte – b waagrecht bei β = 0: I_y = b · h³ / 12, I_z ="
        " h · b³ / 12, I_T des Rechtecks"):
        (
            "une bande b × h de [Platte:le] choisie – b horizontal pour β = 0 : I_y = b · h³ / 12,"
            " I_z = h · b³ / 12, I_T du rectangle"),
    "einer aus dem Projekt: E = E_a und ρ_a (SIA 263:2013, 3.2.2.1)":
        "issu [Projekt:du] : E = E_a et ρ_a (SIA 263:2013, 3.2.2.1)",
    (
        "einer aus dem Projekt: E = E_cm und ρ des Stahlbetons, die Bewehrung steckt darin – zu "
        "ändern in der App «Materialien»"):
        (
            "issu [Projekt:du] : E = E_cm et ρ [Stahlbeton:du], [Bewehrung:le] y est incluse – à "
            "modifier dans l’app « [Material:Pl] »"),
    "eingespannt": "encastré",
    "für das Eigengewicht ρ · g · A, mit g = 10 m/s²":
        "pour [Eigengewicht:le] ρ · g · A, avec g = 10 m/s²",
    "gelenkig": "articulé",
    "gestrichelte Faser: die Zugseite": "fibre en traitillé : le côté tendu",
    "grösste Verschiebung {u} mm · überhöht {faktor}-fach":
        "plus grand [Verschiebung:sg] {u} mm · amplifié {faktor} fois",
    "im Gegenuhrzeigersinn positiv, ebenso Momentlasten":
        "positive dans le sens antihoraire, de même que [Moment:les] appliqués",
    "im Rechtssinn um ihre Achse, ebenso Momentlasten":
        (
            "selon la règle de la main droite autour de son [Achse:sg], de même que [Moment:les] "
            "appliqués"),
    "je Richtung": "par direction",
    "je Stab der Verlauf, positiv auf der Seite der gestrichelten Faser":
        "la distribution par [Stab:sg], positive du côté de la fibre en traitillé",
    (
        "je Stab der Verlauf: M_y und V_z zur Seite von z des Stabs, M_z und V_y zur Seite von y; "
        "N und T dort, wo man sie besser sieht"):
        (
            "la distribution par [Stab:sg] : M_y et V_z vers le côté z de [Stab:le], M_z et V_y "
            "vers le côté y ; N et T là où on les voit le mieux"),
    "je Stab die Verdrehung φ des Querschnitts in mrad, im Gegenuhrzeigersinn positiv":
        (
            "par [Stab:sg], [Verdrehung:le] φ de [Querschnitt:le] en mrad, positive dans le sens "
            "antihoraire"),
    "je m Projektion": "par m de projection",
    "kein": "aucun",
    "keine Verschiebung": "[Verschiebung:aucun]",
    "links": "gauche",
    "nach Baustatik: N > 0 Zug, M > 0 zieht an der gestrichelten Faser, dM/dx = V − m":
        "selon la statique : N > 0 traction, M > 0 tend la fibre en traitillé, dM/dx = V − m",
    "oben": "haut",
    (
        "positiv in Pfeilrichtung: senkrecht nach unten, in x, y oder z des Systems, längs vom "
        "Anfang zum Ende, quer in y oder z des Stabs"):
        (
            "positif dans le sens indiqué : verticalement vers le bas, en x, y ou z du système, "
            "longitudinalement du début à la fin, transversalement en y ou z de [Stab:le]"),
    (
        "positiv in Pfeilrichtung: senkrecht nach unten, waagrecht nach rechts, quer zur "
        "gestrichelten Faser, längs vom Anfang zum Ende"):
        (
            "positif dans le sens indiqué : verticalement vers le bas, horizontalement vers la "
            "droite, transversalement vers la fibre en traitillé, longitudinalement du début à la "
            "fin"),
    "projiziert": "projeté",
    "rechts": "droite",
    "unten": "bas",
    "verschieblich": "glissant",
    (
        "vom Material des Stabs – «gemäss Querschnitt» E₀ = E_cm des Betons der Platte oder "
        "Analyse, auf Wunsch E_eq bei N und M, für EA und EI (für EA eine Näherung)"):
        (
            "selon [Material:le] de [Stab:le] – « selon [Querschnitt:le] » E₀ = E_cm [Beton:du] de"
            " [Platte:le] ou de l’analyse, sur demande E_eq pour N et M, pour EA et EI (pour EA, "
            "[Näherung:un])"),
    (
        "vom Material des Stabs – «gemäss Querschnitt» E₀ = E_cm des Betons der Platte oder "
        "Analyse, auf Wunsch E_eq bei N und M, für EA, EI_y und EI_z (für EA und EI_z eine "
        "Näherung); GI_T bleibt bei G_cm"):
        (
            "selon [Material:le] de [Stab:le] – « selon [Querschnitt:le] » E₀ = E_cm [Beton:du] de"
            " [Platte:le] ou de l’analyse, sur demande E_eq pour N et M, pour EA, EI_y et EI_z "
            "(pour EA et EI_z, [Näherung:un]) ; GI_T reste à G_cm"),
    "wie Anfang": "comme début",
    (
        "wie die Linie M–E_eq der Spannung-Dehnung-Analyse: ungerissen bis zum Rissmoment, darüber"
        " gerissen; M > 0 zieht unten – bei einer Platte immer in x-Richtung, Zug unten"):
        (
            "comme la ligne M–E_eq de l’analyse [Spannung:sg]-[Dehnung:sg] : non fissuré "
            "jusqu’[Rissmoment:au], fissuré au-delà ; M > 0 tend le bas – pour [Platte:un] "
            "toujours dans la direction x, traction en bas"),
    "wählt man an der Linie: der Beton ihrer Platte oder Analyse":
        "se choisit sur la ligne : [Beton:le] de sa [Platte:sg] ou de son analyse",
    "wählt man an der Linie: der Beton ihrer Platte oder Analyse, mit E_cm und G_cm":
        (
            "se choisit sur la ligne : [Beton:le] de sa [Platte:sg] ou de son analyse, avec E_cm "
            "et G_cm"),
    "x nach rechts, z nach oben, m": "x vers la droite, z vers le haut, m",
    "x nach rechts, z nach oben; Verschiebungen positiv entlang der Achsen":
        "x vers la droite, z vers le haut ; [Verschiebung:les] positifs selon [Achse:les]",
    "x und y waagrecht, z nach oben, ein Rechtssystem; Verschiebungen positiv entlang der Achsen":
        (
            "x et y horizontaux, z vers le haut, un système direct ; [Verschiebung:les] positifs "
            "selon [Achse:les]"),
    "x und y waagrecht, z nach oben, m": "x et y horizontaux, z vers le haut, m",
    (
        "x vom Anfang zum Ende, z nach unten in der lotrechten Ebene durch den Stab, y = z × x; an"
        " einem lotrechten Stab ist y die Achse −y des Systems. Der Drehwinkel β dreht y und z im "
        "Rechtssinn um x"):
        (
            "x du début à la fin, z vers le bas dans le plan vertical passant par [Stab:le], y = z"
            " × x ; pour [Stab:un] verticale, y est [Achse:le] −y du système. [Verdrehung:Le] β "
            "tourne y et z selon la règle de la main droite autour de x"),
    "{art} in {einheit}": "{art} en {einheit}",
    "{fall} (Kombination)": "{fall} (combinaison)",
    "{gelenk} am Anfang": "{gelenk} au début",
    "{gelenk} am Ende": "{gelenk} à la fin",
    "{groessen} in {einheit}": "{groessen} en {einheit}",
    "{n} Knoten": "{n} [Knoten:pl]",
    "{n} Lasten": "{n} [Last:pl]",
    "{stab} bei x = {x} m": "{stab} à x = {x} m",
    "über jedem Diagramm: 3D, x-y, x-z oder y-z – nur fürs Auge, sie wird nicht gespeichert":
        (
            "au-dessus de chaque [Diagramm:sg] : 3D, x-y, x-z ou y-z – pour l’affichage seulement,"
            " elle n’est pas enregistrée"),
    "– Material wählen –": "– choisir [Material:un] –",
    "– kein Stab –": "– [Stab:aucun] –",
    "– kein Stab: noch kein Querschnitt –": "– [Stab:aucun] : pas encore [Querschnitt:de] –",
    "– noch kein Material im System –": "– pas encore [Material:de] dans le système –",
    "Ein Lager, das sich verschiebt oder dreht, gehört an einen Knoten – dort klicken.":
        "[Auflager:Un] qui se déplace ou tourne se place sur [Knoten:un] – y cliquer.",
    "Eine Lagerverdrehung positiv im Gegenuhrzeigersinn":
        "Une [Verdrehung:sg] [Auflager:de] est positive dans le sens antihoraire",
    "Eine Lagerverdrehung positiv im Rechtssinn um ihre Drehachse":
        (
            "Une [Verdrehung:sg] [Auflager:de] est positive selon la règle de la main droite "
            "autour de son [Achse:sg] de [Verdrehung:sg]"),
    (
        "Verteilt liegt eine Last auf der ganzen Linie; einzeln dort, wo geklickt wird, oder an "
        "einem Knoten. Ein Lager, das sich verschiebt oder dreht, an seinem Knoten."):
        (
            "[Last:Un] répartie couvre toute la ligne ; une isolée se place là où l’on clique, ou "
            "sur [Knoten:un]. [Auflager:Un] qui se déplace ou tourne, sur son [Knoten:sg]."),
    "{was}: auf eine Linie klicken": "{was} : cliquer sur une ligne",
    "{was}: auf eine Linie oder einen Knoten klicken":
        "{was} : cliquer sur une ligne ou [Knoten:un]",
    "{was}: auf einen Knoten mit Lager klicken":
        "{was} : cliquer sur [Knoten:un] avec [Auflager:un]",
    "Ein Vielfaches von EA, etwa 2 oder 1/3 – ∞, getippt auch «inf»: der Stab dehnt sich nicht":
        (
            "Un multiple de EA, par exemple 2 ou 1/3 – ∞, tapé aussi « inf » : [Stab:le] ne "
            "s’allonge pas"),
    "Ein Vielfaches von EI, etwa 2 oder 1/3 – ∞, getippt auch «inf»: der Stab biegt sich nicht":
        (
            "Un multiple de EI, par exemple 2 ou 1/3 – ∞, tapé aussi « inf » : [Stab:le] ne "
            "fléchit pas"),
    "Ein neuer Stab hat 1 · EI und 1 · EA – zu ändern, wenn er gewählt ist.":
        "Une nouvelle [Stab:sg] a 1 · EI et 1 · EA – modifiable une fois sélectionnée.",
    (
        "L die Bezugslänge, EI und EA die Steifigkeiten, k und k_φ die Federn, q, F und M die "
        "Lasten – jede Zahl ist ein Vielfaches davon, genau als Bruch: 1/3, 0.25, ∞"):
        (
            "L la longueur de référence, EI et EA [Steifigkeit:les], k et k_φ les ressorts, q, F "
            "et M [Last:les] – chaque nombre en est un multiple, exact sous forme de fraction : "
            "1/3, 0.25, ∞"),
    "Senkrecht und waagrecht je Länge der Projektion statt je Länge des Stabs":
        (
            "Verticalement et horizontalement par longueur de projection au lieu de par longueur "
            "de [Stab:sg]"),
    "Stab – mit 1 · EI und 1 · EA, zu ändern, wenn er gewählt ist":
        "[Stab:Sg] – avec 1 · EI et 1 · EA, modifiable une fois sélectionnée",
    "Wo die Last steht: als Anteil der Stablänge ℓ ab ihrem Anfang, etwa 1/3":
        (
            "Position de [Last:le] : en fraction de la longueur ℓ [Stab:du] depuis son début, par "
            "exemple 1/3"),
    "alle Lasten in diesem einen Zeichen, etwa F = q · L":
        "toutes [Last:les] dans ce seul symbole, par exemple F = q · L",
    "alle Steifigkeiten in diesem einen Zeichen, etwa EA = 1000 · EI/L²":
        "toutes [Steifigkeit:les] dans ce seul symbole, par exemple EA = 1000 · EI/L²",
    "das verschobene System, überhöht – je Stab der grösste Ausschlag":
        "le système déplacé, amplifié – par [Stab:sg] le plus grand [Verschiebung:sg]",
    (
        "die Bilder brauchen Zahlen: sie zeichnen mit L, EI und q gleich 1 und den Verhältnissen "
        "hier – auch wo die Formeln allgemein bleiben"):
        (
            "les images ont besoin de nombres : elles sont tracées avec L, EI et q égaux à 1 et "
            "les quotients d’ici – même là où les formules restent générales"),
    "die Lagerkräfte auf das Tragwerk, als Formel":
        "[Auflagerkraft:les] sur [Tragwerk:le], sous forme de formule",
    (
        "die Zugseite: an einem neuen Stab unten, an einem senkrechten links – im Fenster des "
        "Stabs umzuschalten"):
        (
            "le côté tendu : en bas d’une nouvelle [Stab:sg], à gauche d’une verticale – à changer"
            " dans la fenêtre [Stab:du]"),
    "in EI oder EA": "en EI ou EA",
    "in q, F oder M": "en q, F ou M",
    "je Länge der Projektion": "par longueur de projection",
    "je Stab der Verlauf als Formel, positiv auf der Seite der gestrichelten Faser":
        (
            "la distribution par [Stab:sg] sous forme de formule, positive du côté de la fibre en "
            "traitillé"),
    (
        "je Stab die Verschiebung in x und z des Systems und die Verdrehung, als Formel – u_x und "
        "u_z quer zum Stab zu der Seite, in die ihre Achse zeigt"):
        (
            "par [Stab:sg] [Verschiebung:le] en x et z du système et [Verdrehung:le], sous forme "
            "de formule – u_x et u_z perpendiculaires à [Stab:le], du côté vers lequel pointe leur"
            " [Achse:sg]"),
    "jede Formel behält EI, EA, k, k_φ und q, F, M – bei grossen Systemen werden sie lang":
        (
            "chaque formule garde EI, EA, k, k_φ et q, F, M – dans les grands systèmes, elles "
            "deviennent longues"),
    (
        "wo ein grösster oder kleinster Wert liegt, als Vielfaches von L ab dem Anfang des Stabs –"
        " nur, wo sie nicht davon abhängt, wie die Zeichen zueinander stehen"):
        (
            "où se trouve une valeur maximale ou minimale, en multiple de L depuis le début "
            "[Stab:du] – seulement là où cette position ne dépend pas de la relation entre les "
            "symboles"),
    "x nach rechts, z nach oben, in Vielfachen von L":
        "x vers la droite, z vers le haut, en multiples de L",
    "{art} als Vielfaches von {zeichen}": "{art} en multiple de {zeichen}",
    (
        "das verschobene System, überhöht – je Stab die grösste Durchbiegung gegenüber den "
        "Auflagern (SIA 262:2025, 4.4.3.1.1), kurzzeitig und ungerissen"):
        (
            "le système déplacé, amplifié – par [Stab:sg], [Durchbiegung:le] la plus grande "
            "mesurée depuis [Auflager:les] (SIA 262:2025, 4.4.3.1.1), à court terme et non fissuré"),
    (
        "das verschobene System, überhöht – je Stab die grössten Durchbiegungen f_y und f_z "
        "gegenüber den Auflagern, kurzzeitig und ungerissen"):
        (
            "le système déplacé, amplifié – par [Stab:sg], [Durchbiegung:les] les plus grandes f_y"
            " et f_z mesurées depuis [Auflager:les], à court terme et non fissuré"),
    "kurzzeitig und ungerissen, mit dem eingesetzten E; beim Kragarm ist L die doppelte Länge":
        (
            "à court terme et non fissuré, avec le E introduit ; pour [Kragarm:un], L est le "
            "double de la longueur"),
    "{durchbiegung} gegenüber den Auflagern": "{durchbiegung} depuis [Auflager:les]",
    "{groessen} in {einheit} gegenüber den Auflagern":
        "{groessen} en {einheit}, mesurés depuis [Auflager:les]",
    (
        "Aus {n} {n:Kombination|Kombinationen}. Werte aus verschiedenen Kombinationen wirken nicht"
        " gleichzeitig."):
        (
            "Parmi {n} {n:combinaison|combinaisons}. Des valeurs de combinaisons différentes "
            "n’agissent pas en même temps."),
    "Grösster Wert: {wert}, {stab} bei x = {x} m, aus «{fall}»":
        "Plus grande valeur : {wert}, {stab} à x = {x} m, de « {fall} »",
    "Kleinster Wert: {wert}, {stab} bei x = {x} m, aus «{fall}»":
        "Plus petite valeur : {wert}, {stab} à x = {x} m, de « {fall} »",
    "Im Bild je Wert der grösste Betrag.":
        "L’image montre, pour chaque valeur, la plus grande en valeur absolue.",
    "Keine Kombination dafür.": "Aucune combinaison pour cela.",
    "Noch keine Kombination gewählt.": "Aucune combinaison choisie pour l’instant.",
    "Unter «Statik-Analyse» die Kombinationen anklicken, die zählen.":
        "Sous « Analyse statique », cliquer sur les combinaisons qui comptent.",
    "aus «{fall}»": "de « {fall} »",
    "{name}, grösst": "{name}, maximum",
    "{name}, kleinst": "{name}, minimum",
    "{stab} bei x = {x} m, aus «{fall}»": "{stab} à x = {x} m, de « {fall} »",
    "{wert} aus «{fall}»": "{wert} de « {fall} »",
}
