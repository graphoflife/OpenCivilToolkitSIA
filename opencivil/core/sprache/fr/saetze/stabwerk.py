# Die Sätze aus opencivil/stabwerk/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Stegdicke": "Épaisseur [Steg:du]",
    "Abstand des Schwerpunkts vom oberen Rand": "Distance [Schwerpunkt:du] [Rand:au] supérieur",
    "Anfang": "Début",
    "Aussendurchmesser": "Diamètre extérieur",
    "Bei Linienlagern und Bettung steht die Summe; ihr Moment um den Ursprung.":
        (
            "Pour [Auflager:les] linéaires et [Bettung:le], la somme est indiquée ; son "
            "[Moment:sg] autour de l’origine."),
    "Biegesteifigkeit um y": "[Biegesteifigkeit:Sg] autour de y",
    "Biegesteifigkeit um z": "[Biegesteifigkeit:Sg] autour de z",
    "Dehnsteifigkeit": "[Steifigkeit:Sg] axiale",
    (
        "Der Querschnitt ist vom Anfang des Stabs her gesehen, seine Unterseite auf der "
        "gestrichelten Faser: N, V_z, M_y und T sind die des Systems, M_z und V_y haben das andere"
        " Vorzeichen (nach Vorgabe, nicht nachgeschlagen)."):
        (
            "[Querschnitt:Le] est regardée depuis le début [Stab:du], sa face inférieure sur la "
            "fibre en traits interrompus : N, V_z, M_y et T sont ceux du système, M_z et V_y ont "
            "le signe opposé (par défaut, non vérifié dans [Norm:le])."),
    "Dichte": "Masse volumique",
    (
        "Die Achse des Stabs liegt im Schwerpunkt des Querschnitts, y_S = {e_g_y_s_formatiert_mm} "
        "mm und z_S = {e_g_z_s_formatiert_mm} mm: dort wirken die Schnittgrössen des Systems wie "
        "jeder Lastfall der Analyse."):
        (
            "[Achse:Le] [Stab:du] passe par [Schwerpunkt:le] [Querschnitt:du], y_S = "
            "{e_g_y_s_formatiert_mm} mm et z_S = {e_g_z_s_formatiert_mm} mm : c’est là qu’agissent"
            " [Schnittgrösse:les] du système, comme chaque [Lastfall:sg] de l’analyse."),
    "Eigengewicht je Meter, {name}, {m.name}": "[Eigengewicht:Sg] par mètre, {name}, {m.name}",
    "Einzellast": "[Einzellast:Sg]",
    "Einzelmoment": "[Moment:Sg] ponctuel",
    "Feder {halt_feder_faktor:g} {einheit}": "Ressort {halt_feder_faktor:g} {einheit}",
    "Flächenträgheitsmoment": "[Trägheitsmoment:Sg]",
    "Flächenträgheitsmoment um y": "[Trägheitsmoment:Sg] autour de y",
    "Flächenträgheitsmoment um z": "[Trägheitsmoment:Sg] autour de z",
    "Gelenk": "[Gelenk:Sg]",
    "Kreises": "cercle",
    "Kreisring": "Anneau circulaire",
    "Linienmoment": "[Moment:Sg] linéique",
    "Querschnitt «{name}»: kein E_eq – {befund.grund}":
        "[Querschnitt:Sg] « {name} » : pas d’E_eq – {befund.grund}",
    "Querschnitt «{q.name}»: {q.fehler}": "[Querschnitt:Sg] « {q.name} » : {q.fehler}",
    "Querschnittsfläche": "Aire [Querschnitt:du]",
    "Rechteckrohr": "[Rohr:Sg] rectangulaire",
    "Rechtecks": "rectangle",
    "Schubmodul": "Module [Schub:de]",
    "Steifigkeitsmatrix {teilname_e_t}, L = {t.L:.3f} m (kN, m)":
        "Matrice de [Steifigkeit:sg] {teilname_e_t}, L = {t.L:.3f} m (kN, m)",
    "Torsionssteifigkeit": "[Steifigkeit:Sg] [Torsion:de]",
    "Verdrehung nicht bestimmbar, da keine Steifigkeit":
        "[Verdrehung:Sg] indéterminable, faute de [Steifigkeit:sg]",
    "grösst": "plus grand",
    "längs zum Stab": "le long [Stab:du]",
    "massgebend für": "déterminant pour",
    "quer zum Stab": "transversalement [Stab:au]",
    "quer, in y des Stabs": "transversalement, en y [Stab:du]",
    "quer, in z des Stabs": "transversalement, en z [Stab:du]",
    "{stab}: Bettung, Summe": "{stab} : [Bettung:sg], somme",
    "{stab}: Lasten geradewegs ins Linienlager":
        "{stab} : [Last:pl] directement dans [Auflager:le] linéaire",
    (
        "{wer}: y und z sind keine Hauptachsen – |I_yz| = {_traegheit_abs_i_yz} ist {anteil} von "
        "min(I_y; I_z) = {_traegheit_kleiner}. Gerechnet wird ohne I_yz; in Wirklichkeit krümmt "
        "ein Moment um die steifere Achse {was} auch um die andere, um {anteil} davon. {folge}"):
        (
            "{wer} : y et z ne sont pas des [Achse:pl] principaux – |I_yz| = {_traegheit_abs_i_yz}"
            " vaut {anteil} de min(I_y ; I_z) = {_traegheit_kleiner}. I_yz est négligé ; en "
            "réalité, [Moment:un] autour de [Achse:le] le plus rigide {was} produit aussi "
            "[Krümmung:un] autour de l’autre, à raison de {anteil}. {folge}"),
    (
        "Das System ist beweglich – die Steifigkeitsmatrix ist singulär und lässt sich nicht "
        "invertieren. Ohne Widerstand bewegen sich: {liste}. {rat}"):
        (
            "Le système est mobile – la matrice de [Steifigkeit:sg] est singulière et ne peut pas "
            "être inversée. Se déplacent sans [Widerstand:sg] : {liste}. {rat}"),
    "Es fehlt ein Lager, ein Stab oder ein Gelenk ist zu viel.":
        "Il manque [Auflager:un], ou il y a [Stab:un] ou [Gelenk:un] de trop.",
    "Querschnitt «{q.name}»": "[Querschnitt:Sg] « {q.name} »",
    (
        "Steifigkeit: E_cm des Betons, E_a des Baustahls oder das E eines eigenen Materials; bei "
        "einem Querschnitt aus Platte oder Querschnittsanalyse wahlweise sein E_eq bei N und M, "
        "eine Sekantensteifigkeit (SIA 262:2025, 4.1.4.1.2). Gerechnet am ungerissenen "
        "Querschnitt, wie die Norm es für die Analyse in der Regel vorsieht (4.1.4.1.3), aber ohne"
        " die Bewehrung und ohne Schubverformung. Gleichgewicht am unverformten System (Theorie 1."
        " Ordnung): das gilt, solange die Wirkungen 2. Ordnung klein bleiben (4.1.3.2.2). Schlanke"
        " Druckglieder sind nach 4.3.7 nachzuweisen; eine Schiefstellung nach 4.1.3.2.3, (17) "
        "lässt sich als waagrechte Last ansetzen."):
        (
            "[Steifigkeit:Sg] : E_cm [Beton:du], E_a [Baustahl:du] ou le E d’un [Material:sg] "
            "propre ; pour une [Querschnitt:sg] issue d’une [Platte:sg] ou d’une "
            "[Querschnittsanalyse:sg], au choix son E_eq sous N et M, [Steifigkeit:un] sécante "
            "(SIA 262:2025, 4.1.4.1.2). Calculé sur [Querschnitt:le] non fissurée, comme [Norm:le]"
            " le prévoit en général pour l’analyse (4.1.4.1.3), mais sans [Bewehrung:le] et sans "
            "[Verformung:sg] [Schub:de]. [Gleichgewicht:Sg] sur le système non déformé (théorie du"
            " 1er ordre) : cela vaut tant que les effets du 2e ordre restent faibles (4.1.3.2.2). "
            "Les éléments comprimés élancés sont à vérifier selon 4.3.7 ; une inclinaison selon "
            "4.1.3.2.3, (17) peut être introduite comme [Last:un] horizontale."),
    "Verformungen und Schnittgrössen sind darum nur genähert.":
        "[Verformung:Les] et [Schnittgrösse:les] ne sont donc qu’approchés.",
    "({i}, {j}) liegt ausserhalb des Profils (Zeile {i} beginnt bei {m}).":
        "({i}, {j}) se trouve hors de la ligne de ciel (la ligne {i} commence à {m}).",
    "Alle Stäbe sind dort gelenkig angeschlossen; die Drehung ist gestrichen und null gesetzt.":
        "Toutes [Stab:les] y sont articulées ; [Verdrehung:le] est supprimée et mise à zéro.",
    "Arbeitsgleiche Knotenkräfte der Lasten auf einem Stab":
        "Forces nodales équivalentes en travail [Last:des] sur [Stab:un]",
    "Arbeitsgleiche Knotenkräfte der Lasten, je Ebene":
        "Forces nodales équivalentes en travail [Last:des], par plan",
    "Aus dem Balkensystem kommt kein Lastfall.": "[Balkensystem:Le] ne fournit [Lastfall:aucun].",
    "Bettung eines Stabs, je Ebene quer und längs":
        "[Bettung:Sg] d’[Stab:un], par plan, transversal et longitudinal",
    "Bettung eines Stabs, quer und längs": "[Bettung:Sg] d’[Stab:un], transversal et longitudinal",
    "Bettung {feder:g} {einheit}": "[Bettung:Sg] {feder:g} {einheit}",
    "Biegelinie und Längsverschiebung": "Déformée et [Verschiebung:sg] longitudinal",
    "Biegelinien, Längsverschiebung und Verdrillung":
        "Déformées, [Verschiebung:sg] longitudinal et [Verdrehung:sg] de [Torsion:sg]",
    (
        "Dabei verschiebt sich nichts: Stäbe drehen sich um ihre Achse, und nichts hält sie "
        "dagegen. Das behebt ein Lager, das diese Drehung festhält – oder ein Gelenk an beiden "
        "Enden: dann trägt der Stab keine Torsion."):
        (
            "Rien ne se déplace : des [Stab:pl] tournent autour de leur [Achse:sg], et rien ne les"
            " retient. On y remédie par [Lager:un] qui bloque cette [Verdrehung:sg] – ou par "
            "[Gelenk:un] aux deux extrémités : [Stab:le] ne reprend alors [Torsion:aucun]."),
    "Dehn- und Biegesteifigkeit müssen grösser als null sein.":
        "[Steifigkeit:Les] axiale et à [Biegung:le] doivent être supérieures à zéro.",
    "Dehn-, Biege- und Torsionssteifigkeit müssen grösser als null sein.":
        (
            "[Steifigkeit:Les] axiale, à [Biegung:le] et à [Torsion:le] doivent être supérieures à"
            " zéro."),
    (
        "Der Drehwinkel β dreht y und z des Stabs im Rechtssinn um seine x-Achse. Bei einem "
        "lotrechten Stab ist y vor der Drehung die Achse −Y des Systems."):
        (
            "L’angle β fait tourner y et z [Stab:du] dans le sens horaire autour de son [Achse:sg]"
            " x. Pour [Stab:un] verticale, y est, avant [Verdrehung:le], [Achse:le] −Y du système."),
    "Der Steg t_w ist breiter als der Flansch b.":
        "[Steg:Le] t_w est plus large que [Flansch:le] b.",
    "Die Flansche sind zusammen dicker als die Höhe h.":
        "Ensemble, [Flansch:les] sont plus épaisses que la hauteur h.",
    "Die Wand t ist zu dick: 2·t muss kleiner als D sein.":
        "L’épaisseur t est trop grande : 2·t doit être inférieur à D.",
    "Die Wand t ist zu dick: 2·t muss kleiner als b und h sein.":
        "L’épaisseur t est trop grande : 2·t doit être inférieur à b et à h.",
    "Die massgebenden Stellen": "Les endroits déterminants",
    "Die rechte Seite hat {len_f} statt {n} Zahlen.":
        "Le second membre a {len_f} nombres au lieu de {n}.",
    "Eigengewicht, «{name}» aus {m.name}": "[Eigengewicht:Sg], « {name} » en {m.name}",
    "Ein Block braucht verschiedene Unbekannte.": "Un bloc exige des inconnues distinctes.",
    (
        "Ein Gelenk gibt dem Stabende eine eigene Drehung als Unbekannte; der Knoten dreht sich "
        "unabhängig davon."):
        (
            "[Gelenk:Un] donne à l’extrémité [Stab:du] sa propre [Verdrehung:sg] comme inconnue ; "
            "[Knoten:le] tourne indépendamment."),
    (
        "Ein Gelenk löst am Stabende alle drei Momente, wie ein Kugelgelenk (nach Vorgabe, nicht "
        "nachgeschlagen): das Stabende bekommt eigene Drehungen als Unbekannte. Mit Gelenken an "
        "beiden Enden trägt ein Stab keine Torsion."):
        (
            "[Gelenk:Un] libère les trois [Moment:pl] à l’extrémité [Stab:du], comme une rotule "
            "sphérique (par défaut, non vérifié dans [Norm:le]) : l’extrémité [Stab:du] reçoit ses"
            " propres [Verdrehung:pl] comme inconnues. Avec des [Gelenk:pl] aux deux extrémités, "
            "[Stab:un] ne reprend [Torsion:aucun]."),
    "Ein Stab im Raum: drei ebene Stäbe": "[Stab:Un] dans l’espace : trois [Stab:pl] planes",
    "Eine Last im Fall «{fall.name}» liegt auf «{last.stab}», den es nicht gibt.":
        "[Last:Un] du cas « {fall.name} » se trouve sur « {last.stab} », qui n’existe pas.",
    "Eine Vorlage «{schluessel}» gibt es nicht. Möglich sind: {moeglich}.":
        "Il n’existe pas de [Vorlage:sg] « {schluessel} ». Possibles : {moeglich}.",
    "Extremwerte": "Valeurs extrêmes",
    "Gesamtsteifigkeitsmatrix (kN, m)": "Matrice de [Steifigkeit:sg] globale (kN, m)",
    "Gesamtsteifigkeitsmatrix und Gleichungssystem":
        "Matrice de [Steifigkeit:sg] globale et système d’équations",
    "Gleichgewichtsprobe (Moment um den Ursprung)":
        "Contrôle [Gleichgewicht:du] ([Moment:sg] autour de l’origine)",
    "Je Zeile eine erste Spalte.": "Une position de départ par ligne.",
    (
        "Kein Stab – es gibt nichts zu rechnen. Eine Linie wird zum Stab, sobald sie Querschnitt "
        "und Material hat."):
        (
            "[Stab:Aucun] – il n’y a rien à calculer. Une ligne devient [Stab:un] dès qu’elle a "
            "[Querschnitt:un] et [Material:un]."),
    "Keine Beiwerte – die Kombination ist leer.": "Aucun coefficient – la combinaison est vide.",
    (
        "Knotenlast am Knoten {last.knoten} (Fall «{fall.name}»): dort ist kein Stab, der sie "
        "aufnimmt."):
        (
            "[Last:Sg] nodale au [Knoten:sg] {last.knoten} (cas « {fall.name} ») : il n’y a là "
            "[Stab:aucun] pour la reprendre."),
    "Kürzere Seite": "Côté le plus court",
    "Kürzere Seite des Flanschs": "Côté le plus court [Flansch:du]",
    "Kürzere Seite des Stegs": "Côté le plus court [Steg:du]",
    "Kürzere Seite eines Flanschs": "Côté le plus court d’[Flansch:un]",
    "Lagerkräfte, auf das Tragwerk": "[Auflagerkraft:Pl], agissant sur [Tragwerk:le]",
    "Lastvektor (kN, kNm) und Lösung (m, rad)":
        "Vecteur des [Last:pl] (kN, kNm) et solution (m, rad)",
    "Längere Seite": "Côté le plus long",
    "Längere Seite des Flanschs": "Côté le plus long [Flansch:du]",
    "Längere Seite des Stegs": "Côté le plus long [Steg:du]",
    "Längere Seite eines Flanschs": "Côté le plus long d’[Flansch:un]",
    "Mittlere Breite": "Largeur moyenne",
    (
        "Moment am Knoten {last.knoten} (Fall «{fall.name}»): alle Stäbe sind dort gelenkig "
        "angeschlossen, nichts nimmt es auf."):
        (
            "[Moment:Sg] au [Knoten:sg] {last.knoten} (cas « {fall.name} ») : toutes [Stab:les] y "
            "sont articulées, rien ne le reprend."),
    "Schnittgrössen an den Stabenden": "[Schnittgrösse:Pl] aux extrémités [Stab:des]",
    "Schnittgrössen aus den Kräften an den Stabenden":
        "[Schnittgrösse:Pl] à partir des forces aux extrémités [Stab:du]",
    "Schnittgrössen in den Achsen des Stabs": "[Schnittgrösse:Pl] dans [Achse:les] [Stab:du]",
    "Stabquerschnitte": "[Querschnitt:Pl] [Stab:des]",
    (
        "Steifigkeit: E_cm und G_cm des Betons, E_a und G_a des Baustahls oder E und G eines "
        "eigenen Materials, am ungerissenen Querschnitt ohne Bewehrung und ohne Schubverformung. "
        "Bei einem Querschnitt aus einer Platte oder Querschnittsanalyse wahlweise sein E_eq bei N"
        " und M, eine Sekantensteifigkeit (SIA 262:2025, 4.1.4.1.2): es gilt für EA, EI_y und "
        "EI_z, die Torsion behält G_cm. y und z gelten als Hauptachsen des Querschnitts; das "
        "Deviationsmoment einer Querschnittsanalyse bleibt aussen vor, ab {kopplung:.0f} % von "
        "min(I_y; I_z) mit einem Hinweis (beides nach Vorgabe, nicht nachgeschlagen). Die Torsion "
        "nach St. Venant, ohne Wölbkrafttorsion und ohne den Abstand von Schubmittelpunkt und "
        "Schwerpunkt (nach Vorgabe, nicht nachgeschlagen). Beim Beton ungerissen auch die Torsion:"
        " Abminderungen für Risse und Kriechen lässt die Norm zu, sie können aber günstig oder "
        "ungünstig wirken (SIA 262:2025, 4.1.4.1.3). Gleichgewicht am unverformten System (Theorie"
        " 1. Ordnung): das gilt, solange die Wirkungen 2. Ordnung klein bleiben (4.1.3.2.2); "
        "Kippen und Knicken sind nachzuweisen."):
        (
            "[Steifigkeit:Sg] : E_cm et G_cm [Beton:du], E_a et G_a [Baustahl:du] ou E et G "
            "d’[Material:un] propre, sur [Querschnitt:le] non fissurée sans [Bewehrung:sg] et sans"
            " [Verformung:sg] due au [Schub:sg]. Pour [Querschnitt:un] issue d’[Platte:un] ou "
            "d’[Querschnittsanalyse:un], au choix son E_eq sous N et M, une [Steifigkeit:sg] "
            "sécante (SIA 262:2025, 4.1.4.1.2) : il vaut pour EA, EI_y et EI_z, [Torsion:le] garde"
            " G_cm. y et z sont pris comme [Achse:pl] principaux [Querschnitt:du] ; [Moment:le] "
            "produit d’[Querschnittsanalyse:un] est négligé, avec [Hinweis:un] dès {kopplung:.0f} "
            "% de min(I_y ; I_z) (les deux par défaut, non vérifié dans [Norm:le]). [Torsion:Le] "
            "selon Saint-Venant, sans [Torsion:sg] de gauchissement et sans la distance entre "
            "centre de [Schub:sg] et [Schwerpunkt:sg] (par défaut, non vérifié dans [Norm:le]). "
            "Pour [Beton:le], [Torsion:le] aussi est non fissurée : [Norm:le] admet des réductions"
            " pour [Riss:les] et [Kriechen:le], mais elles peuvent agir favorablement ou "
            "défavorablement (SIA 262:2025, 4.1.4.1.3). [Gleichgewicht:Sg] sur le système non "
            "déformé (théorie du 1er ordre) : cela vaut tant que les effets du 2e ordre restent "
            "faibles (4.1.3.2.2) ; [Kippen:le] et [Knicken:le] sont à vérifier."),
    "Steifigkeitsmatrix eines Stabs, in seinen Achsen":
        "Matrice de [Steifigkeit:sg] d’[Stab:un], dans ses [Achse:pl]",
    "Steifigkeitsmatrix eines ebenen Stabs, in seinen Achsen":
        "Matrice de [Steifigkeit:sg] d’[Stab:un] plane, dans ses [Achse:pl]",
    "Steifigkeitsmethode": "[Verfahren:Sg] des [Verschiebung:pl]",
    "Stellen aus dem Balkensystem": "Endroits issus [Balkensystem:du]",
    "T-Querschnitt": "[Querschnitt:Sg] en T",
    "Um mindestens eine Achse hält dort nichts die Drehung; sie ist gestrichen und null gesetzt.":
        (
            "Autour d’au moins un [Achse:sg], rien n’y retient [Verdrehung:le] ; elle est "
            "supprimée et mise à zéro."),
    "Umfang der Mittellinie": "Périmètre de la ligne moyenne",
    (
        "V_z = dM_y/dx und V_y = dM_z/dx gelten, wo kein verteiltes Moment liegt. M_z zieht wie "
        "M_y an der Faser auf der positiven Seite seiner Achse (nach Vorgabe, nicht "
        "nachgeschlagen)."):
        (
            "V_z = dM_y/dx et V_y = dM_z/dx valent là où n’agit aucun [Moment:sg] réparti. Comme "
            "M_y, M_z tend la fibre du côté positif de son [Achse:sg] (par défaut, non vérifié "
            "dans [Norm:le])."),
    "Verschiebungen der Knoten": "[Verschiebung:Pl] [Knoten:des]",
    "Von den Achsen des Systems in die des Stabs": "Des [Achse:pl] du système à ceux [Stab:du]",
    "Zeile {i}: die erste Spalte {m} liegt nicht vor der Diagonale.":
        "Ligne {i} : la position de départ {m} ne se trouve pas avant la diagonale.",
    "beide": "les deux",
    "den Stab": "[Stab:le]",
    "die Last reicht von {von:g} bis {bis:g} m, der Stab ist aber {L:.3f} m lang.":
        "[Last:le] va de {von:g} à {bis:g} m, mais [Stab:le] ne mesure que {L:.3f} m.",
    "die Last steht bei {von:g} m, der Stab ist aber {L:.3f} m lang.":
        "[Last:le] se trouve à {von:g} m, mais [Stab:le] ne mesure que {L:.3f} m.",
    "ein Teil": "une partie",
    "nicht bestimmbar": "indéterminable",
    "quer": "transversal",
    "quer y": "transversal y",
    "quer z": "transversal z",
    "von der Mittellinie umschlossene Fläche": "aire délimitée par la ligne moyenne",
    "{k.beschreibung}, «{m.name}» (von Hand)": "{k.beschreibung}, « {m.name} » (saisie manuelle)",
    "{k.beschreibung}, «{self.name}» (Bruttoquerschnitt der {self.herkunft})":
        "{k.beschreibung}, « {self.name} » ([Querschnitt:sg] brute de {self.herkunft})",
    "{k.beschreibung}, «{self.name}» (von Hand)":
        "{k.beschreibung}, « {self.name} » (saisie manuelle)",
    "{lager.name} am Knoten {lager.knoten}: dort ist kein Stab – das Lager hält nichts.":
        (
            "{lager.name} au [Knoten:sg] {lager.knoten} : il n’y a là [Stab:aucun] – [Lager:le] ne"
            " retient rien."),
    "{n} Unbekannte.": "{n} {n:inconnue|inconnues}.",
    "{n} Unbekannte: {liste}.": "{n} {n:inconnue|inconnues} : {liste}.",
    "{ort.stab} bei {ort.stelle:.3f} m": "{ort.stab} à {ort.stelle:.3f} m",
    "{s.beschreibung}, «{name}» aus {m.name}": "{s.beschreibung}, « {name} » en {m.name}",
    "{s.beschreibung}, «{name}» mit E_eq": "{s.beschreibung}, « {name} » avec E_eq",
    "{s1.name} und {s2.name} kreuzen sich ohne Knoten – sie sind dort nicht verbunden.":
        "{s1.name} et {s2.name} se croisent sans [Knoten:sg] – elles n’y sont pas reliées.",
    "{stab_.name} hat die Länge null.": "{stab_.name} a une longueur nulle.",
    (
        "{stab_.name} ist kein Stab: eine Last darauf trägt nichts. Die Linie braucht Querschnitt "
        "und Material."):
        (
            "{stab_.name} n’est pas [Stab:un] : [Last:un] qui y est appliquée ne porte rien. La "
            "ligne a besoin d’[Querschnitt:un] et d’[Material:un]."),
    (
        "{stab_.name}, Lastfall «{fall.name}»: das Moment um die Stabachse hat keinen Halt. Mit "
        "Gelenken an beiden Enden trägt der Stab keine Torsion."):
        (
            "{stab_.name}, [Lastfall:sg] « {fall.name} » : [Moment:le] autour de [Achse:le] "
            "[Stab:du] n’est pas retenu. Avec des [Gelenk:pl] aux deux extrémités, [Stab:le] ne "
            "reprend [Torsion:aucun]."),
    "{stab_.name}, Lastfall «{fall.name}»: {teil}":
        "{stab_.name}, [Lastfall:sg] « {fall.name} » : {teil}",
    "{stab_.name}: der Knoten «{knoten}» fehlt.": "{stab_.name} : [Knoten:le] « {knoten} » manque.",
    (
        "{stab_.name}: die Bettung ist so steif, dass {teile} Stücke nötig wären; gerechnet mit "
        "{hoechstens}. Die Biegelinie ist dort nur genähert."):
        (
            "{stab_.name} : [Bettung:le] est si rigide qu’il faudrait {teile} morceaux ; calculé "
            "avec {hoechstens}. La déformée n’y est qu’approchée."),
    "{stab_.name}: ein federndes Linienlager braucht einen Stab, der darauf liegt.":
        "{stab_.name} : [Auflager:un] linéaire élastique a besoin d’[Stab:un] qui y repose.",
    "→ waagrecht": "→ horizontal",
    "↓ senkrecht": "↓ vertical",
    "{kombination}, {stab} bei x = {x:.2f} m": "{kombination}, {stab} à x = {x:.2f} m",
    "{kombination}, {stab} bei x = {x:.2f} m links":
        "{kombination}, {stab} à x = {x:.2f} m à gauche",
    "{kombination}, {stab} bei x = {x:.2f} m rechts":
        "{kombination}, {stab} à x = {x:.2f} m à droite",
    "{beschreibung}, «{name}» ({herkunft})": "{beschreibung}, « {name} » ({herkunft})",
    "in z": "en z",
    (
        "Ein Lager, das sich verschiebt oder dreht, gibt diese Verschiebung u_s vor. Hält es fest,"
        " geht sie über die Steifigkeit der Stäbe als Last −K_fs · u_s ein, und die Enden der "
        "Stäbe verschieben sich um d_s mehr. An einer Feder verschiebt sich ihr Fusspunkt: sie "
        "zieht mit k_F · u_s."):
        (
            "[Auflager:Un] qui se déplace ou tourne impose ce [Verschiebung:sg] u_s. S’il est "
            "fixe, le [Verschiebung:sg] entre par [Steifigkeit:le] [Stab:des] comme [Last:sg] "
            "−K_fs · u_s, et les extrémités [Stab:des] se déplacent de d_s en plus. Sur un "
            "ressort, son pied se déplace : il tire avec k_F · u_s."),
    "Keine Unbekannte – jeder Knoten ist ganz gehalten.":
        "Aucune inconnue – chaque [Knoten:sg] est entièrement retenu.",
    "Lager, die sich verschieben oder drehen": "[Auflager:Pl] qui se déplacent ou tournent",
    (
        "Lagerverdrehung am Knoten {last.knoten} (Fall «{fall.name}»): dort hält kein Lager die "
        "Drehung, fest oder mit einer Feder."):
        (
            "[Verdrehung:Sg] [Auflager:de] au [Knoten:sg] {last.knoten} (cas « {fall.name} ») : "
            "[Auflager:aucun] n’y retient [Verdrehung:le], fixe ou avec un ressort."),
    (
        "Lagerverschiebung am Knoten {last.knoten} (Fall «{fall.name}»): dort hält kein Lager in "
        "dieser Richtung, fest oder mit einer Feder."):
        (
            "[Verschiebung:Sg] [Auflager:de] au [Knoten:sg] {last.knoten} (cas « {fall.name} ») : "
            "[Auflager:aucun] n’y retient dans cette direction, fixe ou avec un ressort."),
    (
        "Lagerverschiebung am Knoten {last.knoten} (Fall «{fall.name}»): dort ist kein Stab, den "
        "sie verschiebt."):
        (
            "[Verschiebung:Sg] [Auflager:de] au [Knoten:sg] {last.knoten} (cas « {fall.name} ») : "
            "il n’y a là [Stab:aucun] à déplacer."),
    "Vorgegebene Verschiebungen der Lager": "[Verschiebung:Pl] imposés [Auflager:des]",
    "Durchbiegung gegenüber den Auflagern": "[Durchbiegung:Sg] depuis [Auflager:les]",
    "{feld} (Kragarm)": "{feld} ([Kragarm:sg])",
    (
        "Die Durchbiegung w zählt gegenüber den Auflagern (SIA 262:2025, 4.4.3.1.1), beim Kragarm "
        "über die doppelte Länge (SIA 260:2013, 1.2.2). Knoten im Feld unterbrechen sie nicht. "
        "Hängt an einem Knoten noch ein anderer Stab, gilt das strengere: das Feld bis zu ihm oder"
        " das über ihn hinweg (nach Vorgabe, nicht nachgeschlagen). w gilt kurzzeitig, mit dem "
        "eingesetzten E und dem ungerissenen Querschnitt, beim Beton die untere Grenze (SIA "
        "262:2025, 4.4.3.2.2); Risse und Kriechen fehlen."):
        (
            "[Durchbiegung:Le] w se mesure depuis [Auflager:les] (SIA 262:2025, 4.4.3.1.1), pour "
            "[Kragarm:un] sur le double de la longueur (SIA 260:2013, 1.2.2). [Knoten:Les] dans "
            "[Feld:le] ne l’interrompent pas. Si un autre [Stab:sg] est attaché à [Knoten:un], la "
            "lecture la plus sévère vaut : [Feld:le] jusqu’à lui ou celle qui passe au-dessus de "
            "lui (par défaut, non vérifié dans [Norm:le]). w vaut à court terme, avec le E "
            "introduit et [Querschnitt:le] non fissurée, pour [Beton:le] la borne inférieure (SIA "
            "262:2025, 4.4.3.2.2) ; [Riss:les] et [Kriechen:le] ne sont pas pris en compte."),
    (
        "Die Durchbiegungen f_y und f_z zählen gegenüber den Auflagern, in y und z des Stabs (SIA "
        "262:2025, 4.4.3.1.1), beim Kragarm über die doppelte Länge (SIA 260:2013, 1.2.2). Knoten "
        "im Feld unterbrechen sie nicht. Hängt an einem Knoten noch ein anderer Stab, gilt das "
        "strengere: das Feld bis zu ihm oder das über ihn hinweg (nach Vorgabe, nicht "
        "nachgeschlagen). Sie gelten kurzzeitig, mit dem eingesetzten E und dem ungerissenen "
        "Querschnitt; Risse und Kriechen fehlen."):
        (
            "[Durchbiegung:Les] f_y et f_z se mesurent depuis [Auflager:les], en y et z [Stab:du] "
            "(SIA 262:2025, 4.4.3.1.1), pour [Kragarm:un] sur le double de la longueur (SIA "
            "260:2013, 1.2.2). [Knoten:Les] dans [Feld:le] ne les interrompent pas. Si un autre "
            "[Stab:sg] est attaché à [Knoten:un], la lecture la plus sévère vaut : [Feld:le] "
            "jusqu’à lui ou celle qui passe au-dessus de lui (par défaut, non vérifié dans "
            "[Norm:le]). Elles valent à court terme, avec le E introduit et [Querschnitt:le] non "
            "fissurée ; [Riss:les] et [Kriechen:le] ne sont pas pris en compte."),
    "aus|herkunft": "de",
    "Der grösste und der kleinste Wert aus allen Kombinationen der Tragsicherheit":
        (
            "La plus grande et la plus petite valeur parmi toutes les combinaisons pour "
            "[Tragsicherheit:le]"),
    "Der grösste und der kleinste Wert aus allen Kombinationen des Gebrauchs":
        (
            "La plus grande et la plus petite valeur parmi toutes les combinaisons pour "
            "[Gebrauchstauglichkeit:le]"),
    "Der grösste und der kleinste Wert aus den Kombinationen, die angeklickt sind":
        "La plus grande et la plus petite valeur parmi les combinaisons cochées",
    "Der grösste und der kleinste Wert aus den häufigen Kombinationen":
        "La plus grande et la plus petite valeur parmi les combinaisons fréquentes",
    "Der grösste und der kleinste Wert aus den quasi-ständigen Kombinationen":
        "La plus grande et la plus petite valeur parmi les combinaisons quasi permanentes",
    "Der grösste und der kleinste Wert aus den seltenen Kombinationen":
        "La plus grande et la plus petite valeur parmi les combinaisons rares",
    (
        "Der kleinste und der grösste Wert aus {n} Kombinationen, je mit der, aus der er kommt. "
        "Werte aus verschiedenen Kombinationen wirken nicht gleichzeitig."):
        (
            "La plus petite et la plus grande valeur parmi {n} combinaisons, chacune avec celle "
            "dont elle provient. Des valeurs de combinaisons différentes n’agissent pas en même "
            "temps."),
    "Umhüllende GZT": "Enveloppe ELU",
    "Umhüllende GZG": "Enveloppe ELS",
    "Umhüllende GZG selten": "Enveloppe ELS rare",
    "Umhüllende GZG häufig": "Enveloppe ELS fréquente",
    "Umhüllende GZG quasi-ständig": "Enveloppe ELS quasi permanente",
    "Umhüllende, eigene Wahl": "Enveloppe, choix propre",
    (
        "Ausgeschrieben sind die Lastfälle, die Kombinationen von Hand und die, die im ganzen "
        "System etwas bestimmen: den kleinsten oder den grössten Wert einer Schnittgrösse oder die"
        " strengste Durchbiegung. {n} {n:weitere steht|weitere stehen} nur in den Tabellen oben."):
        (
            "Sont détaillés [Lastfall:les], les combinaisons à la main et celles qui déterminent "
            "quelque chose dans tout le système : la plus petite ou la plus grande valeur "
            "[Schnittgrösse:de] ou [Durchbiegung:le] la plus sévère. {n} {n:autre ne figure|autres"
            " ne figurent} que dans les tableaux ci-dessus."),
    (
        "Aus dem Balkensystem «{self.system}»: {self.wahl}, {aufgezaehlt_self_staebe}. Je "
        "Kombination über diese Stäbe zusammen die Stellen mit {regel} – was überall null ist, "
        "gibt keine –, je mit den übrigen Schnittgrössen an derselben Stelle. Jede ist ein "
        "Lastfall. Wo etwas springt, sagt ihr Name die Seite – links zum Anfang des Stabs hin, "
        "rechts zu seinem Ende –, und hat eine Grösse dort ihren Extremwert auf beiden Seiten, "
        "zählen beide."):
        (
            "Tiré [Balkensystem:du] « {self.system} » : {self.wahl}, {aufgezaehlt_self_staebe}. "
            "Pour chaque combinaison, sur l’ensemble de ces [Stab:pl], les endroits avec {regel} –"
            " ce qui est nul partout n’en donne aucun –, chacun avec les autres [Schnittgrösse:pl]"
            " au même endroit. Chacun est [Lastfall:un]. Là où quelque chose saute, son nom "
            "indique le côté – gauche vers le début [Stab:du], droite vers sa fin –, et si une "
            "grandeur y atteint sa valeur extrême des deux côtés, les deux comptent."),
    (
        "Das sind die äussersten Werte über alle Kombinationen. Gerechnet sind alle {n} Stellen "
        "aus {kombinationen} Kombinationen."):
        (
            "Ce sont les valeurs extrêmes sur toutes les combinaisons. Les {n} endroits issus de "
            "{kombinationen} combinaisons sont tous calculés."),
    "Gebrauch, häufig: ihre Stellen gehen in die Stahlspannung gegen das Fliessen.":
        (
            "[Gebrauchstauglichkeit:Sg], fréquent : leurs endroits entrent dans [Spannung:le] de "
            "l’acier contre l’écoulement."),
    "Gebrauch, quasi-ständig: ihre Stellen gehen in die Stahlspannung aus der Rissbreite.":
        (
            "[Gebrauchstauglichkeit:Sg], quasi permanent : leurs endroits entrent dans "
            "[Spannung:le] de l’acier issue [Rissbreite:du]."),
    "Kombinationen unter {arten} gehen in keinen Nachweis dieser Analyse.":
        "Les combinaisons sous {arten} n’entrent dans aucune [Nachweis:sg] de cette analyse.",
    "Tragsicherheit: ihre Stellen gehen in jeden Nachweis, der je Lastfall rechnet.":
        (
            "[Tragsicherheit:Sg] : leurs endroits entrent dans chaque [Nachweis:sg] calculée par "
            "[Lastfall:sg]."),
    "«{titel}»": "« {titel} »",
    "Aus dem Balkensystem kommt keine Kombination.":
        "[Balkensystem:Le] ne fournit aucune combinaison.",
    (
        "Das Gelenk der Verbindung liegt im Knoten des Systems. Es zählen nur die Kräfte dieses "
        "Stabs: was sonst noch am Knoten zieht oder drückt, eine Last, ein Lager oder ein anderer "
        "Stab, geht nicht durch diese Verbindung."):
        (
            "[Gelenk:Le] de l’assemblage se trouve au [Knoten:sg] du système. Seules comptent les "
            "forces de cette [Stab:sg] : ce qui tire ou pousse encore au [Knoten:sg], [Last:un], "
            "[Lager:un] ou une autre [Stab:sg], ne passe pas par cet assemblage."),
    "Das sind die äussersten Werte. Gerechnet sind alle {n}.":
        "Ce sont les valeurs extrêmes. Toutes les {n} sont calculées.",
    "Die äussersten Kräfte": "Les forces extrêmes",
    "Kräfte vom Stabende": "Forces à l’extrémité [Stab:du]",
    (
        "V und M sind vom Knoten in den Stab hinein geschaut, unten ist die Seite der "
        "gestrichelten Faser: am Ende des Stabs kehrt sich V um."):
        (
            "V et M sont vus [Knoten:du] vers l’intérieur [Stab:du], le côté de la fibre en "
            "traitillé en bas : à la fin [Stab:du], V change de signe."),
    "{stab} am Anfang": "{stab} au début",
    "{stab} am Ende": "{stab} à la fin",
    (
        "Aus dem Balkensystem «{system}»: {enden}. Je Kombination der Tragsicherheit die "
        "Schnittgrössen gleich neben dem Knoten; jede ist eine Kombination dieser Verbindung."):
        (
            "Depuis [Balkensystem:le] « {system} » : {enden}. Pour chaque combinaison de "
            "[Tragsicherheit:le], [Schnittgrösse:les] juste à côté [Knoten:du] ; chacune est une "
            "combinaison de cet assemblage."),
}
