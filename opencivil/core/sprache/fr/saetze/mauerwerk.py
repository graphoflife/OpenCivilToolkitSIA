# Die Sätze aus opencivil/mauerwerk/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bemessungswerte": "[Bemessungswert:Pl]",
    "Länge eines Steins": "Longueur d’[Mauerstein:un]",
    "Längs der Wand": "Le long de [Wand:le]",
    "Masse": "Dimensions",
    (
        "Mauerwerk {befund.mauerwerk}, {w.mauerung.beschriftung}{verband}, Stossfugen "
        "{w.stossfugen.beschriftung}"):
        (
            "[Mauerwerk:Sg] {befund.mauerwerk}, {w.mauerung.beschriftung}{verband}, [Stossfuge:pl]"
            " {w.stossfugen.beschriftung}"),
    "Mauerwerk «{befund.mauerwerk}»": "[Mauerwerk:Sg] « {befund.mauerwerk} »",
    "Meist so dick, wie die Steine der Sorte sind – eine andere Dicke geht auch.":
        (
            "Le plus souvent aussi épaisse que [Mauerstein:les] de ce type – une autre épaisseur "
            "est aussi possible."),
    "Menge": "Quantité",
    "Mindestdicke einer Schubwand": "Épaisseur minimale d’[Schubwand:un]",
    "Mindestdicke einer tragenden Wand": "Épaisseur minimale d’[Wand:un] porteuse",
    "Mindestdicke im Brand": "Épaisseur minimale en cas d’[Brand:sg]",
    "Moment in der Wandebene {ende.wo}, Betrag":
        "[Moment:Sg] dans le plan de [Wand:le] {ende.wo}, valeur absolue",
    (
        "Murinox gibt es für Wände von {murinox_dicken:.0f} bis {murinox_dicken2:.0f} mm "
        "(Ancotech), nicht für t_w = {t:.0f} mm."):
        (
            "Murinox existe pour [Wand:des] de {murinox_dicken:.0f} à {murinox_dicken2:.0f} mm "
            "(Ancotech), pas pour t_w = {t:.0f} mm."),
    "Noch keine Wand – ihren Umriss mit dem Werkzeug «Wand» zeichnen.":
        "Pas encore [Wand:de] – dessiner son contour avec l’outil « [Wand:Sg] ».",
    "Normalkraft am Fuss des Pfeilers": "[Normalkraft:Sg] au pied [Pfeiler:du]",
    "Normalkraft {ende.wo} des Pfeilers": "[Normalkraft:Sg] {ende.wo} [Pfeiler:du]",
    "Normalkraft {ende.wo} des Pfeilers, aus dem Lastabtrag":
        "[Normalkraft:Sg] {ende.wo} [Pfeiler:du], de la descente des [Last:pl]",
    "Normalkraftniveau": "Niveau d’[Normalkraft:sg]",
    "Normalkraftniveau des Pfeilers": "Niveau d’[Normalkraft:sg] [Pfeiler:du]",
    "Normalkraftwiderstand des Pfeilers": "[Normalkraftwiderstand:Sg] [Pfeiler:du]",
    "Pfeiler": "[Pfeiler:Sg]",
    "Produkt": "Produit",
    "Produkte": "Produits",
    "Quelle": "Source",
    "Quer zur Wand": "Perpendiculairement à [Wand:le]",
    "Quer zur Wand, im Verband": "Perpendiculairement à [Wand:le], [Mauerwerk:sg] appareillée",
    "Querkraft in der Wandebene, Betrag":
        "[Querkraft:Sg] dans le plan de [Wand:le], valeur absolue",
    "Querlast der Kombination, Betrag": "[Querlast:Sg] de la combinaison, valeur absolue",
    "Querlast der Kombination, {seite}": "[Querlast:Sg] de la combinaison, {seite}",
    "Querlast der Kombination, {seite} – die massgebende Richtung":
        "[Querlast:Sg] de la combinaison, {seite} – la direction déterminante",
    "Rand {seite}": "[Rand:Sg] {seite}",
    "Randdehnung": "[Dehnung:Sg] [Rand:au]",
    "Randzugdehnung {ende.wo}": "[Dehnung:Sg] de traction [Rand:au] {ende.wo}",
    "Rechnerische Rissbreite": "[Rissbreite:Sg] calculée",
    "Rissbreite": "[Rissbreite:Sg]",
    "Ränder": "[Rand:Pl]",
    "Schichthöhe": "Hauteur d’assise",
    "Schubwand": "[Schubwand:Sg]",
    (
        "Steht die Normalkraft quer zur Wand ausmittig, rechnet das Werkzeug den einfachen "
        "Nachweis der Gl. (13) mit der Dicke t_nom nach 4.3.3.1 statt mit Figur 9: der erweiterte "
        "Nachweis nach 4.3.2.3 legt der Strebe nur Druck zu – nach Vorgabe, nicht nachgeschlagen, "
        "auf der sicheren Seite."):
        (
            "Si [Normalkraft:le] est excentré perpendiculairement à [Wand:le], l’outil effectue "
            "[Nachweis:le] simple de l’éq. (13) avec l’épaisseur t_nom selon 4.3.3.1 au lieu de la"
            " figure 9 : [Nachweis:le] étendue selon 4.3.2.3 ne fait qu’ajouter de la compression "
            "à [Druckstrebe:le] – par défaut, non vérifié dans [Norm:le], du côté de la sécurité."),
    "Steinlänge": "Longueur [Mauerstein:du]",
    "Stockwerksverschiebung": "[Verschiebung:Sg] relatif d’[Geschoss:sg]",
    "Stockwerksverschiebung, Betrag": "[Verschiebung:Sg] relatif d’[Geschoss:sg], valeur absolue",
    "Sturz": "[Sturz:Sg]",
    "Teilflächenpressung": "Pression localisée",
    "Teilweise eingebunden": "Partiellement engagé",
    (
        "Tragend ist eine Wand, die ausser ihrem Eigengewicht Lasten trägt; als Stockwerkshöhe "
        "gilt die Höhe der Wand h_w – nach Vorgabe, nicht nachgeschlagen."):
        (
            "Est porteuse [Wand:un] qui porte [Last:des] en plus de son [Eigengewicht:sg] ; la "
            "hauteur de [Wand:le] h_w est prise comme hauteur d’[Geschoss:sg] – par défaut, non "
            "vérifié dans [Norm:le]."),
    "Tragende Wand": "[Wand:Sg] porteuse",
    "Tragsicherheit": "[Tragsicherheit:Sg]",
    "Um wie viel die Stossfugen zweier Lagen längs der Wand versetzt sind.":
        "De combien [Stossfuge:les] de deux assises sont décalés le long de [Wand:le].",
    "Verbandmauerwerk": "[Mauerwerk:Sg] appareillée",
    "Wandende": "Extrémité de [Wand:le]",
    "Widerstand der Druckstrebe": "[Widerstand:Sg] de [Druckstrebe:le]",
    "Widerstand des Auflagers": "[Widerstand:Sg] [Auflager:du]",
    "Widerstand des lotrechten Gewölbes": "[Widerstand:Sg] de [Gewölbe:le] verticale",
    "Widerstand gegen Gleiten": "[Widerstand:Sg] [Gleiten:au]",
    "Widerstand gegen Querlast": "[Widerstand:Sg] [Querlast:au]",
    "Wie lang ein Stein längs der Wand ist.": "Longueur d’[Mauerstein:un] le long de [Wand:le].",
    "Wie tief die Decke von innen in die Wand greift.":
        "Profondeur sur laquelle [Decke:le] pénètre dans [Wand:le] depuis l’intérieur.",
    "Wie weit sich die Steine zweier Lagen quer zur Wand überdecken.":
        (
            "De combien [Mauerstein:les] de deux assises se chevauchent perpendiculairement à "
            "[Wand:le]."),
    "Zeichen": "Symbole",
    "am Fuss": "au pied",
    "am Kopf": "en tête",
    "trägt Lasten": "porte [Last:des]",
    "trägt ausser ihrem Eigengewicht nichts": "ne porte rien d’autre que son [Eigengewicht:sg]",
    "zur Seite, von der aus man die Ansicht sieht": "vers le côté d’où l’on regarde [Ansicht:le]",
    "zur anderen Seite": "vers l’autre côté",
    "{ANKER_JE_RAND} Stück": "{ANKER_JE_RAND} pièces",
    "{len_formate} Stück": "{len_formate} pièces",
    (
        "{o.name}: Das Sturzbrett liegt je Seite nur a = {o_a:.0f} mm auf; verlangt sind "
        "{auflager:.0f} mm (Handbuch, S. 21)."):
        (
            "{o.name} : La planche [Sturz:de] ne repose que sur a = {o_a:.0f} mm de chaque côté ; "
            "{auflager:.0f} mm sont exigés (manuel, p. 21)."),
    "{o.name}: Kein Sturzbrett ist {erforderlich:.2f} m lang – b + 2·a mit b = {b:.2f} m.":
        (
            "{o.name} : Aucune planche [Sturz:de] ne mesure {erforderlich:.2f} m – b + 2·a avec b "
            "= {b:.2f} m."),
    "{o.name}: {L:.2f} m lang gibt es das Sturzbrett nur auf schriftliche Bestellung (AGZ).":
        (
            "{o.name} : Une planche [Sturz:de] de {L:.2f} m n’est livrée que sur commande écrite "
            "(AGZ)."),
    (
        "{q.name}: in {wo} braucht das Mauerwerk ein erhöhtes Verformungsvermögen "
        "({REFERENZ_VERFORMUNG}) – das prüft das Werkzeug nicht."):
        (
            "{q.name} : en {wo}, [Mauerwerk:le] requiert [Verformungsvermögen:un] accrue "
            "({REFERENZ_VERFORMUNG}) – l’outil ne le vérifie pas."),
    (
        "{q.name}: mit q = 2.5 muss das erhöhte Verformungsvermögen durch Versuche an Schubwänden "
        "nachgewiesen sein (SIA 266:2015, 4.7.2) – das prüft das Werkzeug nicht."):
        (
            "{q.name} : avec q = 2.5, [Verformungsvermögen:le] accrue doit être démontrée par des "
            "essais sur [Schubwand:des] (SIA 266:2015, 4.7.2) – l’outil ne le vérifie pas."),
    "{steine} sind meist {liste} mm dick – eine Wand von {t_mm:g} mm ist unüblich.":
        (
            "{steine} ont le plus souvent une épaisseur de {liste} mm – [Wand:un] de {t_mm:g} mm "
            "est inhabituelle."),
    (
        "Über den Sturzbrettern trägt das Mauerwerk mit: dort auch die Stossfugen voll vermörteln "
        "(SIA 266:2015, 5.3.4; Handbuch, S. 21) und die Bretter, bis die Übermauerung trägt, "
        "höchstens alle {UNTERSTELLEN:.2f} m unterstellen (Handbuch, S. 21)."):
        (
            "Au-dessus des planches [Sturz:de], [Mauerwerk:le] participe à la portance : y remplir"
            " aussi entièrement [Stossfuge:les] de [Mörtel:sg] (SIA 266:2015, 5.3.4 ; manuel, p. "
            "21) et étayer les planches au plus tous les {UNTERSTELLEN:.2f} m jusqu’à ce que "
            "[Mauerwerk:le] au-dessus porte (manuel, p. 21)."),
    "Überbindemass": "Recouvrement",
    "Überbindemass quer": "Recouvrement transversal",
    "Überbindemass quer zur Wand": "Recouvrement perpendiculaire à [Wand:le]",
    "ü": "ü",
    " und schliesst einen Raum ab": " et a une fonction séparante",
    "Angaben zur Wand": "Données relatives [Wand:au]",
    (
        "Anker braucht ein Rand, der an eine schon stehende Wand oder Stütze stösst; ist er mit "
        "ihr im Verband gemauert, braucht es keine. Zulässig sind je Anker: {typen} – Lasten des "
        "Gebrauchs, kein Widerstand der Bemessung; die Anker sind nicht nachgewiesen."):
        (
            "Il faut des ancres à [Rand:un] qui bute contre [Wand:un] ou [Stütze:un] déjà en "
            "place ; s’il y est maçonné en liaison, il n’en faut pas. Admissible par ancre : "
            "{typen} – [Last:pl] de service, pas [Widerstand:pl] de [Bemessung:sg] ; les ancres ne"
            " sont pas vérifiées."),
    "Anschlussanker AM, AB oder AS": "Ancre de raccordement AM, AB ou AS",
    "Ausmitte am Fuss": "[Ausmitte:Sg] au pied",
    "Ausmitte der Normalkraft am Fuss": "[Ausmitte:Sg] [Normalkraft:du] au pied",
    (
        "B_yd = E_xd · I_y wie in Gl. (8) und Figur 5, ohne den Faktor √(1 − N_x/(2 · A_x · f_xk))"
        " der Figur 3; die Normalkraft über die ganze Höhe so gross wie am Fuss; ein Gelenk, das "
        "sich bei e_z = 0.375 · t_w weiter drehen könnte, zählt nicht – nach Vorgabe, nicht "
        "nachgeschlagen, die beiden letzten auf der sicheren Seite."):
        (
            "B_yd = E_xd · I_y comme dans l’éq. (8) et la figure 5, sans le facteur √(1 − N_x/(2 ·"
            " A_x · f_xk)) de la figure 3 ; [Normalkraft:le] sur toute la hauteur aussi grand "
            "qu’au pied ; [Gelenk:un] qui pourrait encore tourner pour e_z = 0.375 · t_w ne compte"
            " pas – par défaut, non vérifié dans [Norm:le], les deux derniers points du côté de la"
            " sécurité."),
    "Bemessungswerte, für den Gebrauch die kennzeichnenden Moduln und φ":
        "[Bemessungswert:Pl], pour [Gebrauchstauglichkeit:le] les modules caractéristiques et φ",
    "Betonsturz": "[Sturz:Sg] en [Beton:sg]",
    "Breite des Pfeilers, Gl. (25)": "Largeur [Pfeiler:du], éq. (25)",
    (
        "Das Mauerwerk «{name}» hat {kurz} = {werte_kurz:g} N/mm² – {REFERENZ_MINDESTWERTE} "
        "verlangt mindestens {mindest:g} N/mm²."):
        (
            "[Mauerwerk:Le] « {name} » a {kurz} = {werte_kurz:g} N/mm² – {REFERENZ_MINDESTWERTE} "
            "exige au moins {mindest:g} N/mm²."),
    (
        "Das lotrechte Gewölbe rechnet über die ganze Höhe mit der Normalkraft in halber Höhe, "
        "N_m; ein Pfeiler bekommt die Querlast bis zur Mitte der Öffnungen neben ihm, am Ende der "
        "Wand bis zu diesem; das waagrechte Gewölbe ist ein Bogen mit drei Gelenken, an jedem über"
        " t_w/2 gedrückt, und zählt nur ohne Öffnungen; es gilt das stärkere Gewölbe, nicht beide "
        "zusammen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Gewölbe:Le] verticale est calculée sur toute la hauteur avec [Normalkraft:le] à "
            "mi-hauteur, N_m ; [Pfeiler:un] reçoit [Querlast:le] jusqu’au milieu [Öffnung:des] "
            "voisines, et à l’extrémité [Wand:du] jusqu’à celle-ci ; [Gewölbe:le] horizontale est "
            "un arc à trois [Gelenk:pl], comprimé sur t_w/2 à chacune, et ne compte que sans "
            "[Öffnung:pl] ; c’est [Gewölbe:le] la plus forte qui s’applique, pas les deux ensemble"
            " – par défaut, non vérifié dans [Norm:le]."),
    "Deckeneinbindung": "Insertion [Decke:du]",
    "Der Rand endet frei.": "[Rand:Le] est libre.",
    (
        "Der Sturz ist so breit wie die Wand, und sein Auflager endet am Rand der Öffnung: die "
        "Fläche A_1 mit demselben Schwerpunkt ist A_0 selbst – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Sturz:Le] est aussi large que [Wand:le], et son [Auflager:sg] s’arrête [Rand:au] "
            "[Öffnung:du] : l’aire A_1 de même [Schwerpunkt:sg] est A_0 elle-même – par défaut, "
            "non vérifié dans [Norm:le]."),
    "Der Sturz über {o.name} reicht in die Öffnung {x.name}.":
        "[Sturz:Le] au-dessus de {o.name} empiète sur [Öffnung:le] {x.name}.",
    "Der Sturz über {o.name} reicht über die Wand hinaus: {_wohin_wand_sturz}.":
        "[Sturz:Le] au-dessus de {o.name} dépasse [Wand:le] : {_wohin_wand_sturz}.",
    (
        "Der Verputz zählt nicht, denn die Stossfugen sind nicht vollfugig (4.6.2.4): Tabelle 10 "
        "ohne Verputz."):
        (
            "[Verputz:Le] ne compte pas, car [Stossfuge:les] ne sont pas entièrement remplis "
            "(4.6.2.4) : tableau 10 sans [Verputz:sg]."),
    "Dicke der Wand": "Épaisseur [Wand:du]",
    "Dicke der Wand, Gl. (24)": "Épaisseur [Wand:du], éq. (24)",
    (
        "Die Breite des Pfeilers gilt als l_w, seine Höhe bis zum starren Teil über den Öffnungen "
        "als h; die Verschiebung misst sich an der Höhe der Wand h_w – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "La largeur [Pfeiler:du] est prise comme l_w, sa hauteur jusqu’à la partie rigide "
            "au-dessus [Öffnung:des] comme h ; [Verschiebung:le] se mesure à la hauteur [Wand:du] "
            "h_w – par défaut, non vérifié dans [Norm:le]."),
    (
        "Die Breite des Pfeilers gilt als l_w. Gl. (23) nennt nur den Fuss, mit dem Moment M_z1 + "
        "V · h; am Kopf gilt sie mit M_z1 und der Normalkraft dort – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "La largeur [Pfeiler:du] est prise comme l_w. L’éq. (23) ne vise que le pied, avec "
            "[Moment:le] M_z1 + V · h ; en tête, elle s’applique avec M_z1 et [Normalkraft:le] à "
            "cet endroit – par défaut, non vérifié dans [Norm:le]."),
    "Die Lagerfuge bleibt ganz gedrückt, kein Riss.":
        "[Lagerfuge:Le] reste entièrement comprimé, pas [Riss:de].",
    (
        "Die Lagerfugenbewehrung liegt in der Lagerfuge unter jeder Brüstung und reicht "
        "{UEBERSTAND:.1f} m beidseitig über die Öffnung hinaus, die Stäbe ohne Übergreifen gezählt"
        " – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Bewehrung:Le] [Lagerfuge:des] se trouve dans [Lagerfuge:le] sous chaque allège et "
            "dépasse [Öffnung:le] de {UEBERSTAND:.1f} m de chaque côté, [Stab:les] comptées sans "
            "recouvrement – par défaut, non vérifié dans [Norm:le]."),
    "Die Last {last.name} liegt in der Öffnung {o.name}.":
        "[Last:Le] {last.name} se trouve dans [Öffnung:le] {o.name}.",
    "Die Last {last.name} liegt nicht ganz auf der Wand.":
        "[Last:Le] {last.name} ne se trouve pas entièrement sur [Wand:le].",
    (
        "Die Last {last.name} schiebt waagrecht tiefer als der obere Rand der Öffnung "
        "{hoechste.name} – das Werkzeug rechnet waagrechte Lasten nur über den Öffnungen, wo die "
        "Wand zusammenhält, etwa an der Decke."):
        (
            "[Last:Le] {last.name} pousse horizontalement plus bas que [Rand:le] supérieur "
            "[Öffnung:du] {hoechste.name} – l’outil ne traite [Last:les] horizontales qu’au-dessus"
            " [Öffnung:des], là où [Wand:le] est solidaire, par exemple au niveau [Decke:du]."),
    (
        "Die Lasten im Brand sind die einer Kombination des Gebrauchs: quasi-ständig, wie im Brand"
        " nach {REFERENZ_LASTEN}, ohne den Brand selbst. R_d ist der Widerstand bei "
        "Normaltemperatur, gerechnet wie im Nachweis der Normalkraft mit den Ausmitten dieser "
        "Kombination. Ein Pfeiler unter 1 m Breite gilt als Pfeiler nach 4.6.1.3 – Zeile R, auch "
        "in einer raumabschliessenden Wand –, und Gl. (25) und (26) gelten mit dem t_F, das nach "
        "4.6.2.2 gilt; ein verputzter Pfeiler gilt als allseitig verputzt – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "[Last:Les] en cas [Brand:de] sont celles d’une combinaison de service : quasi "
            "permanente, comme en cas [Brand:de] selon {REFERENZ_LASTEN}, sans [Brand:le] "
            "lui-même. R_d est [Widerstand:le] à température normale, calculée comme dans "
            "[Nachweis:le] [Normalkraft:du] avec [Ausmitte:les] de cette combinaison. [Pfeiler:Un]"
            " de moins de 1 m de largeur est considéré comme [Pfeiler:un] selon 4.6.1.3 – ligne R,"
            " même dans [Wand:un] à fonction séparante –, et les éq. (25) et (26) s’appliquent "
            "avec le t_F valable selon 4.6.2.2 ; [Pfeiler:un] revêtu [Verputz:de] est considéré "
            "comme revêtu sur toutes ses faces – par défaut, non vérifié dans [Norm:le]."),
    (
        "Die Normalkraft in halber Höhe gilt über die ganze Höhe; eine Drehung, die eine Decke der"
        " Wand aufzwingt, zählt nicht (4.4.1.2); über 0.375 · t_w, wo Figur 3 endet, lässt sich "
        "der Nachweis nicht führen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Normalkraft:Le] à mi-hauteur s’applique sur toute la hauteur ; [Verdrehung:un] "
            "imposée [Wand:au] par [Decke:un] ne compte pas (4.4.1.2) ; au-delà de 0.375 · t_w, où"
            " s’arrête la figure 3, [Nachweis:le] ne peut pas être menée – par défaut, non vérifié"
            " dans [Norm:le]."),
    (
        "Die Stossfugen sind nicht ganz mit Mörtel gefüllt, etwa knirsch vermauert – f_yd der "
        "Tabelle 7."):
        (
            "[Stossfuge:Les] ne sont pas entièrement remplis [Mörtel:de], par exemple maçonnés à "
            "joints secs – f_yd du tableau 7."),
    "Die Sturzbretter decken {gedeckt:.0f} der {t:.0f} mm der Wand.":
        "Les planches de [Sturz:sg] couvrent {gedeckt:.0f} des {t:.0f} mm [Wand:du].",
    "Die Stürze über {a.name} und {b.name} überschneiden sich.":
        "[Sturz:Les] au-dessus de {a.name} et de {b.name} se chevauchent.",
    "Die Wand ist nicht verputzt, oder der Verputz zählt nicht.":
        "[Wand:Le] n’est pas enduite, ou [Verputz:le] ne compte pas.",
    "Die Wand ist so dick, wie ein Stein breit oder lang ist.":
        "[Wand:Le] est aussi épaisse que la largeur ou la longueur [Mauerstein:du].",
    (
        "Die Wand ist vor Regen und Frost weitgehend sicher, ein Riss schadet nichts und darf zu "
        "sehen sein"):
        (
            "[Wand:Le] est en grande partie à l’abri de la pluie et du gel, [Riss:un] ne nuit pas "
            "et peut être visible"),
    "Die Wand kann sich hier drehen, etwa unter einer Decke, die nur aufliegt.":
        "[Wand:Le] peut tourner ici, par exemple sous [Decke:un] simplement posé.",
    "Die Wand kann sich hier nicht drehen.": "[Wand:Le] ne peut pas tourner ici.",
    "Die Wand steht im Gebäude – wie weit eine Decke in sie einbindet, regelt die Norm nicht.":
        (
            "[Wand:Le] se trouve à l’intérieur [Gebäude:du] – [Norm:le] ne règle pas jusqu’où "
            "[Decke:un] y pénètre."),
    (
        "Die Wand steht in rauem Wetter, ein Riss zöge Schäden nach sich, oder er soll fürs Auge "
        "schmal bleiben"):
        (
            "[Wand:Le] est exposée aux intempéries, [Riss:un] entraînerait des dommages, ou elle "
            "doit rester fine pour l’aspect"),
    "Die Wand trennt keine Brandabschnitte: im Brand muss sie nur tragen – R.":
        (
            "[Wand:Le] ne sépare pas de compartiments [Brand:de] : en cas [Brand:de], elle doit "
            "seulement porter – R."),
    (
        "Die Wand trennt zwei Brandabschnitte: sie hält Flammen und Hitze zurück – EI, und trägt "
        "sie Lasten, REI."):
        (
            "[Wand:Le] sépare deux compartiments [Brand:de] : elle retient les flammes et la "
            "chaleur – EI, et si elle porte [Last:des], REI."),
    "Die Wand widersteht einem Brand {self.value} Minuten lang.":
        "[Wand:Le] résiste à [Brand:un] pendant {self.value} minutes.",
    (
        "Die Wand {erste.name} {KEIN_RECHTECK} – eine schräge Krone, etwa die eines Giebels, "
        "rechnet das Werkzeug noch nicht."):
        (
            "[Wand:Le] {erste.name} {KEIN_RECHTECK} – l’outil ne traite pas encore un couronnement"
            " incliné, comme celui d’un pignon."),
    (
        "Die Wand {tragend} und schliesst keinen Raum ab: für sie nennt Tabelle 10 keine Dicke – "
        "kein Nachweis."):
        (
            "[Wand:Le] {tragend} et n’a pas de fonction séparante : le tableau 10 n’indique pas "
            "d’épaisseur pour elle – pas [Nachweis:de]."),
    "Die Wand {tragend}{abschluss}: {b} {minuten} nach Tabelle 10.":
        "[Wand:Le] {tragend}{abschluss} : {b} {minuten} selon le tableau 10.",
    (
        "Die gedrückte Länge gilt an Fuss und Kopf, je mit ihrem N_xd und M_z2d; es zählt die "
        "kürzere, mit N_xd am Fuss – nach Vorgabe, nicht nachgeschlagen, auf der sicheren Seite."):
        (
            "La longueur comprimée se détermine au pied et en tête, chacune avec ses N_xd et "
            "M_z2d ; c’est la plus courte qui compte, avec N_xd au pied – par défaut, non vérifié "
            "dans [Norm:le], du côté de la sécurité."),
    "Die Öffnung {o.name} reicht über die Wand hinaus.": "[Öffnung:Le] {o.name} dépasse [Wand:le].",
    "Die Öffnung {o.name} {KEIN_RECHTECK}.": "[Öffnung:Le] {o.name} {KEIN_RECHTECK}.",
    "Die Öffnungen {a.name} und {b.name} überschneiden sich.":
        "[Öffnung:Les] {a.name} et {b.name} se chevauchent.",
    "Druckstrebe {ende.wo}": "[Druckstrebe:Sg] {ende.wo}",
    (
        "Edelstahl, weil die Wand mit hoher Anforderung im Gebrauch als bewittert gilt – nach "
        "Vorgabe, nicht nachgeschlagen; dort rät SIA 266:2015, 5.2.2.2 zu nicht rostendem Stahl."):
        (
            "Acier inoxydable, car [Wand:le] à exigences élevées [Gebrauchstauglichkeit:de] est "
            "considérée comme exposée aux intempéries – par défaut, non vérifié dans [Norm:le] ; "
            "dans ce cas, SIA 266:2015, 5.2.2.2 recommande l’acier inoxydable."),
    "Ein Sturz aus Stahlbeton, an Ort gegossen oder versetzt.":
        "[Sturz:Un] en [Stahlbeton:sg], coulé en place ou posé.",
    "Ein vorfabrizierter Sturz, etwa ein Sturzbrett mit Mauerwerk darüber.":
        "[Sturz:Un] préfabriqué, par exemple une planche de [Sturz:sg] surmontée [Mauerwerk:de].",
    "Einbindetiefe der Decke": "[Einbindetiefe:Sg] [Decke:du]",
    "Eine Aussenwand: eine Decke liegt über ihre ganze Dicke auf, oder es liegt keine auf ihr.":
        (
            "[Wand:Un] extérieure : [Decke:un] repose sur toute son épaisseur, ou aucun ne repose "
            "sur elle."),
    (
        "Eine Last quer zur Wand, je m² Ansicht, etwa Wind – positiv zur Seite, von der aus man "
        "die Ansicht sieht."):
        (
            "[Last:Un] perpendiculaire [Wand:au], par m² de [Ansicht:sg], par exemple [Wind:le] – "
            "positive vers le côté d’où l’on regarde [Ansicht:le]."),
    (
        "Eine Querwand oder ein Pfeiler hält den Rand quer zur Wand: er trägt Querlast über ein "
        "waagrechtes Gewölbe ab."):
        (
            "[Wand:Un] transversale ou [Pfeiler:un] retient [Rand:le] perpendiculairement "
            "[Wand:au] : il reprend [Querlast:le] par [Gewölbe:un] horizontale."),
    "Eine Wand hat einen Umriss: {u.name} ist einer zu viel.":
        "[Wand:Un] a un seul contour : {u.name} est en trop.",
    "Einheit": "[Einheit:Sg]",
    "Einsteinmauerwerk": "[Mauerwerk:Sg] simple",
    "Endkriechwert": "[Kriechzahl:Sg] final",
    "Erfüllungsgrad {self.LANGNAME}": "[Erfüllungsgrad:Sg] {self.LANGNAME}",
    "Feuerwiderstand": "[Widerstand:Sg] au feu",
    "Fläche des Pfeilers, Gl. (26)": "Aire [Pfeiler:du], éq. (26)",
    (
        "Für t_w = {t:.0f} mm gibt es kein Sturzbrett: das schmalste ist {sturzbretter_breite:.0f}"
        " mm breit."):
        (
            "Pour t_w = {t:.0f} mm, il n’existe pas de planche de [Sturz:sg] : la plus étroite "
            "mesure {sturzbretter_breite:.0f} mm de large."),
    (
        "Für t_w = {t:.0f} mm ist Murfor zu breit: neben dem Stab braucht es je Seite "
        "{deckung:.0f} mm Mörtel (SIA 266:2015, 5.2.2.3)."):
        (
            "Pour t_w = {t:.0f} mm, Murfor est trop large : à côté [Stab:du], il faut "
            "{deckung:.0f} mm [Mörtel:de] de chaque côté (SIA 266:2015, 5.2.2.3)."),
    "Ganz eingebunden": "Entièrement inséré",
    "Gebrauch": "[Gebrauchstauglichkeit:Sg]",
    "Gewicht": "Poids",
    "Gleiten": "[Gleiten:Sg]",
    "Gleiten {ende.wo}": "[Gleiten:Sg] {ende.wo}",
    "Grenze des Normalkraftniveaus": "Limite du niveau [Normalkraft:de]",
    "Grösste Randzugdehnung": "[Dehnung:Sg] maximale de traction en fibre extrême",
    "Grösste Rissbreite": "[Rissbreite:Sg] maximale",
    "Grösste Stockwerksverschiebung": "[Verschiebung:Sg] maximal [Geschoss:de]",
    "Höhe des Gebäudes": "Hauteur [Gebäude:du]",
    "Im Allgemeinen.": "En général.",
    "Innenwand": "[Wand:Sg] intérieure",
    (
        "Je Rand {ANKER_JE_RAND} Anker, {ankerlaenge:.0f} mm lang, weil die Wand als ein Geschoss "
        "gilt – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{ANKER_JE_RAND} ancres par [Rand:sg], de {ankerlaenge:.0f} mm de long, car [Wand:le] "
            "compte comme un seul [Geschoss:sg] – par défaut, non vérifié dans [Norm:le]."),
    "Kein Feuerwiderstand gefordert – das Werkzeug prüft keinen.":
        "[Widerstand:Aucun] au feu exigée – l’outil n’en vérifie aucune.",
    "Kleinste Einbindetiefe der Decke": "[Einbindetiefe:Sg] minimale [Decke:du]",
    "Kleinstes Überbindemass": "Recouvrement minimal",
    "Kleinstes Überbindemass quer zur Wand": "Recouvrement minimal perpendiculaire [Wand:au]",
    "Konstruktion": "Dispositions constructives",
    "Kraft des Sturzauflagers": "Force sur [Auflager:le] [Sturz:du]",
    "Lager- und Stossfugen sind ganz mit Mörtel gefüllt – das grössere f_yd der Tabelle 7.":
        (
            "[Lagerfuge:Les] et [Stossfuge:les] sont entièrement remplis [Mörtel:de] – le f_yd le "
            "plus grand du tableau 7."),
    "Bauwerksklasse {klasse}": "[Bauwerksklasse:sg] {klasse}",
    "Bauwerksklasse {klasse} und Zone {zone}":
        "[Bauwerksklasse:sg] {klasse} et [Erdbebenzone:sg] {zone}",
    (
        "Am Kopf des Pfeilers {pf.name} drücken die Lasten nicht: unbewehrtes Mauerwerk trägt "
        "keinen Zug (SIA 266:2015, 4.1.2) – nicht erfüllt."):
        (
            "En tête [Pfeiler:du] {pf.name}, [Last:les] ne compriment pas : [Mauerwerk:le] non "
            "armée ne reprend aucune traction (SIA 266:2015, 4.1.2) – non satisfait."),
    (
        "Auf beiden Seiten mindestens 10 mm mineralischer Verputz – er zählt im Brand nur, wo auch"
        " die Stossfugen vollfugig sind."):
        (
            "Au moins 10 mm [Verputz:de] minéral des deux côtés – en cas [Brand:de], il ne compte "
            "que là où [Stossfuge:les] sont aussi entièrement remplis."),
    "Breite, von der der Pfeiler Querlast bekommt":
        "Largeur dont [Pfeiler:le] reprend [Querlast:le]",
    (
        "Das Gebäude ist regelmässig nach SIA 261, und jede Wand erfüllt Gl. (27) – das Werkzeug "
        "prüft Gl. (27) an jedem Pfeiler."):
        (
            "[Gebäude:Le] est régulier selon SIA 261 et chaque [Wand:sg] satisfait l’éq. (27) – "
            "l’outil vérifie l’éq. (27) à chaque [Pfeiler:sg]."),
    (
        "Die Ersatzkraft des Erdbebens quer zur Wand aus ihrem Eigengewicht, nach SIA 261:2020, "
        "Gl. (49) – in beiden Richtungen."):
        (
            "[Ersatzkraft:Le] sismique perpendiculaire [Wand:au] due à son [Eigengewicht:sg], "
            "selon SIA 261:2020, éq. (49) – dans les deux directions."),
    (
        "Eine Aussenwand: die Decke liegt nur auf einem Teil ihrer Dicke, etwa hinter einer "
        "Dämmung am Rand – wie tief, sagt die Einbindetiefe a_D (5.1.3.4)."):
        (
            "[Wand:Un] extérieure : [Decke:le] ne repose que sur une partie de son épaisseur, par "
            "exemple derrière une isolation [Rand:au] – la profondeur est donnée par "
            "[Einbindetiefe:le] a_D (5.1.3.4)."),
    (
        "Mauerwerk mit erhöhtem Verformungsvermögen, durch Versuche nachgewiesen (4.7.2) – das "
        "prüft das Werkzeug nicht."):
        (
            "[Mauerwerk:Sg] à [Verformungsvermögen:sg] accrue, démontrée par des essais (4.7.2) – "
            "l’outil ne le vérifie pas."),
    (
        "Mit den Bemessungswerten der Lasten, etwa 1.35 · g + 1.5 · q: Normalkraft, Teilflächen, "
        "Schub, Querlast und Erdbeben."):
        (
            "Avec [Bemessungswert:les] [Last:des], p. ex. 1.35 · g + 1.5 · q : [Normalkraft:sg], "
            "surfaces partielles, [Schub:sg], [Querlast:sg] et [Erdbeben:sg]."),
    (
        "Quasi-ständig, etwa g + 0.3 · q: Rissbreite, Stockwerksverschiebung und Randdehnung nach "
        "Tabelle 8, dazu die Lasten im Brand."):
        (
            "Quasi permanente, p. ex. g + 0.3 · q : [Rissbreite:sg], [Verschiebung:sg] entre "
            "[Geschoss:pl] et [Dehnung:sg] [Rand:au] selon le tableau 8, ainsi que [Last:les] en "
            "cas [Brand:de]."),
    (
        "Quer zur Wand, positiv zur Seite, von der aus man die Ansicht sieht – etwa wenn die Wand "
        "nicht mittig auf der Decke darunter steht."):
        (
            "Perpendiculairement [Wand:au], positif vers le côté d’où est regardée [Ansicht:le] – "
            "par exemple si [Wand:le] n’est pas centrée sur [Decke:le] en dessous."),
    (
        "Wie hoch eine Lage ist, Stein und Lagerfuge: über sie summiert sich die Dehnung des "
        "gezogenen Randes zur Rissbreite."):
        (
            "Hauteur d’une assise, [Mauerstein:sg] et [Lagerfuge:sg] : sur celle-ci, [Dehnung:le] "
            "[Rand:du] tendu s’additionne pour donner [Rissbreite:le]."),
    (
        "Über die Dicke liegen mehrere Steine, die sich quer und längs überlappen – alle "
        "Bemessungswerte der Tabelle 7 mal 0.85."):
        (
            "Plusieurs [Mauerstein:pl] se trouvent dans l’épaisseur et se chevauchent "
            "transversalement et longitudinalement – toutes [Bemessungswert:les] du tableau 7 "
            "multipliées par 0.85."),
    "{wann}: r ≤ {r:.2f} mm, v ≤ {v:g} · h_w, ε ≤ {epsilon:.1f} ‰.":
        "{wann} : r ≤ {r:.2f} mm, v ≤ {v:g} · h_w, ε ≤ {epsilon:.1f} ‰.",
    "an eine Betonwand, gedübelt": "à [Wand:un] en [Beton:sg], chevillé",
    "{typ} {wo}, V = {v:.1f} kN, Z = {z:.1f} kN": "{typ} {wo}, V = {v:.1f} kN, Z = {z:.1f} kN",
    "an Mauerwerk": "à [Mauerwerk:le]",
    "an eine Betonwand, die Schiene einbetoniert": "à [Wand:un] en [Beton:sg], rail noyé",
    "Quellen: {quellen}.": "Sources : {quellen}.",
    "Mauerwerk: {name}": "[Mauerwerk:Sg] : {name}",
}
