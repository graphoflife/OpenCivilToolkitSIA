# Die Sätze aus opencivil/mauerwerk/, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bemessungswerte": "[Bemessungswert:Pl]",
    "Länge eines Steins": "Longueur d’[Mauerstein:un]",
    "Längs der Wand": "Le long de [Wand:le]",
    "Masse": "Dimensions",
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
    ", Zeile {zeile}": ", ligne {zeile}",
    "Am Fuss des Pfeilers wirkt keine Normalkraft: E_d/R_d = 0.":
        "Aucun [Normalkraft:sg] n’agit au pied [Pfeiler:du] : E_d/R_d = 0.",
    "Am Kopf greifen keine Lasten an, nur das Eigengewicht, mittig: e_o = 0.":
        "Aucune [Last:sg] n’agit en tête, seul [Eigengewicht:le], centré : e_o = 0.",
    "Am Kopf ist der Pfeiler nicht gedrückt: dort trägt er nichts.":
        "En tête, [Pfeiler:le] n’est pas comprimé : il n’y porte rien.",
    (
        "Auf der Länge l_2 findet die Wand unter N_xd kein Gleichgewicht – siehe den Nachweis der "
        "Normalkraft: vereinfacht t_nom = 0.25 · t_w (4.3.3.1)."):
        (
            "Sur la longueur l_2, [Wand:le] ne trouve pas d’[Gleichgewicht:sg] sous N_xd – voir "
            "[Nachweis:le] [Normalkraft:du] : simplifié t_nom = 0.25 · t_w (4.3.3.1)."),
    "Auflagerlänge des Sturzes": "Longueur d’appui [Sturz:du]",
    "Ausmitte am Fuss, Vorgabe der Wand": "[Ausmitte:Sg] au pied, donnée [Wand:du]",
    "Ausmitte am Kopf": "[Ausmitte:Sg] en tête",
    "Ausmitte am Kopf – sie bleibt, wenn die Lasten wachsen":
        "[Ausmitte:Sg] en tête – elle reste la même quand [Last:les] augmentent",
    "Ausmitte der Wand unter Normalkraft und Querlast, w(x) nach Figur 3":
        "[Ausmitte:Sg] [Wand:du] sous [Normalkraft:sg] et [Querlast:sg], w(x) selon la figure 3",
    "Ausnutzungsgrad im Brand": "Taux d’utilisation en cas d’[Brand:sg]",
    (
        "Bei k_N = {k} erreicht die Ausmitte {wo} mit {e_max:.0f} mm die Grenze nach Gl. (6) und "
        "Figur 4."):
        (
            "Pour k_N = {k}, [Ausmitte:le] {wo} atteint la limite selon l’éq. (6) et la figure 4 "
            "avec {e_max:.0f} mm."),
    "Beide Enden": "Les deux extrémités",
    "Beiwert der Normalkraft nach Theorie 2. Ordnung":
        "Coefficient [Normalkraft:du] selon la théorie du second ordre",
    "Beiwert der Normalkraft, gerechnet nach Theorie 2. Ordnung":
        "Coefficient [Normalkraft:du], calculé selon la théorie du second ordre",
    "Beiwert der Rissbreite": "Coefficient d’[Rissbreite:sg]",
    "Beiwert der Teilflächenpressung": "Coefficient de pression localisée",
    "Bemessungswert des Reibungsbeiwerts in den Lagerfugen, aus dem Mauerwerk":
        (
            "[Bemessungswert:Sg] du coefficient de frottement dans [Lagerfuge:les], de "
            "[Mauerwerk:le]"),
    "Bezugsbreite eines Pfeilers aus {befund.sorte}, allseitig verputzt":
        (
            "Largeur de référence d’[Pfeiler:un] en {befund.sorte}, avec [Verputz:sg] sur toutes "
            "les faces"),
    "Bezugsbreite eines Pfeilers aus {befund.sorte}, unverputzt":
        "Largeur de référence d’[Pfeiler:un] en {befund.sorte}, sans [Verputz:sg]",
    "Bezugsbreite im Brand": "Largeur de référence en cas d’[Brand:sg]",
    "Bezugswert der Knicklänge": "Valeur de référence de la [Knicklänge:sg]",
    "Breite des Pfeilers": "Largeur [Pfeiler:du]",
    (
        "Breite, von der der Pfeiler Querlast bekommt: von {links:.2f} m bis {rechts:.2f} m, bis "
        "zur Mitte der Öffnungen neben ihm, am Ende der Wand bis zu diesem"):
        (
            "Largeur dont [Pfeiler:le] reçoit de la [Querlast:sg] : de {links:.2f} m à "
            "{rechts:.2f} m, jusqu’au milieu des [Öffnung:pl] voisines, à l’extrémité [Wand:du] "
            "jusqu’à celle-ci"),
    (
        "Das Erdbeben wirkt in beiden Richtungen. {richtungen}. Massgebend ist die erste, sie "
        "steht hier."):
        (
            "[Erdbeben:Le] agit dans les deux directions. {richtungen}. La première est "
            "déterminante, elle figure ici."),
    (
        "Das Moment in der Wandebene dehnt einen Rand des Pfeilers, die Normalkraft drückt ihn "
        "zusammen. Bleibt mehr Dehnung, als Tabelle 8 zulässt, reisst die Lagerfuge dort auf."):
        (
            "[Moment:Le] dans le plan [Wand:du] allonge [Rand:un] [Pfeiler:du], [Normalkraft:le] "
            "le comprime. S’il reste plus de [Dehnung:sg] que le tableau 8 ne l’admet, "
            "[Lagerfuge:le] s’y ouvre."),
    (
        "Den Lastabtrag in der Wand regelt die Norm nicht; so verteilt das Werkzeug die Lasten "
        "nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Norm:Le] ne règle pas la descente des [Last:pl] dans [Wand:le] ; l’outil répartit "
            "ainsi [Last:les] par défaut, non vérifié dans [Norm:le]."),
    "Der Kopf ist eingespannt: das Moment der Ausmitten der Lasten nimmt die Einspannung auf.":
        (
            "La tête est encastrée : [Einspannung:le] reprend [Moment:le] des [Ausmitte:pl] des "
            "[Last:pl]."),
    (
        "Der Pfeiler trägt auch Schub, und die Normalkraft steht quer zur Wand ausmittig: statt "
        "Gl. (11) gilt Gl. (17), mit der gedrückten Länge l_2 statt l_w (4.3.3.1)."):
        (
            "[Pfeiler:Le] porte aussi du [Schub:sg], et [Normalkraft:le] est excentré "
            "perpendiculairement à [Wand:le] : l’éq. (17) s’applique au lieu de l’éq. (11), avec "
            "la longueur comprimée l_2 au lieu de l_w (4.3.3.1)."),
    (
        "Der Pfeiler {pf.name} ist {ende.wo} nicht gedrückt: ohne Normalkraft trägt unbewehrtes "
        "Mauerwerk keinen Schub (SIA 266:2015, 4.1.2) – nicht erfüllt."):
        (
            "[Pfeiler:Le] {pf.name} n’est pas comprimé {ende.wo} : sans [Normalkraft:sg], "
            "[Mauerwerk:le] non armée ne porte aucun [Schub:sg] (SIA 266:2015, 4.1.2) – non "
            "satisfait."),
    "Der Rand bleibt an beiden Enden gedrückt, keine Zugdehnung.":
        "[Rand:Le] reste comprimé aux deux extrémités, aucune [Dehnung:sg] de traction.",
    "Der Rand bleibt {ende.wo} gedrückt.": "[Rand:Le] reste comprimé {ende.wo}.",
    "Dicke, auf der die Strebe trägt": "Épaisseur sur laquelle porte [Druckstrebe:le]",
    "Die Ausmitte der verformten Wand, nirgends grösser":
        "[Ausmitte:Le] [Wand:du] déformée, nulle part plus grande",
    (
        "Die Ausmitte liegt über 0.375 · t_w = {grenze:.0f} mm, wo Figur 3 endet: die Rissbreite "
        "lässt sich nicht rechnen."):
        (
            "[Ausmitte:Le] dépasse 0.375 · t_w = {grenze:.0f} mm, où s’arrête la figure 3 : "
            "[Rissbreite:le] ne peut pas être calculée."),
    (
        "Die Lasten gehen lotrecht nach unten. Was über einem Pfeiler liegt, trägt er, samt seinem"
        " eigenen Gewicht. Was über einer Öffnung liegt, trägt ihr Sturz: über einem seiner "
        "Auflager ganz dieses, über der Öffnung als einfacher Balken zwischen den Mitten der "
        "Auflager. Seine Auflagerkräfte gehen weiter nach unten, in den Pfeiler darunter oder auf "
        "den nächsten Sturz. Was unter einer Öffnung liegt, etwa eine Brüstung, geht neben den "
        "Pfeilern in den Fuss. Die Ausmitte einer Last wirkt am Kopf der Pfeiler, die sie tragen; "
        "ein Sturz wiegt wie Mauerwerk. Die Ausmitte am Kopf ist die der Lasten allein: das "
        "Eigengewicht kommt erst darunter dazu."):
        (
            "[Last:Les] descendent verticalement. Ce qui se trouve au-dessus d’[Pfeiler:un] est "
            "porté par lui, avec son propre poids. Ce qui se trouve au-dessus d’[Öffnung:un] est "
            "porté par son [Sturz:sg] : au-dessus de l’un de ses [Auflager:pl] entièrement par "
            "celui-ci, au-dessus de [Öffnung:le] comme [Balken:un] simple entre les milieux des "
            "[Auflager:pl]. Ses [Auflagerkraft:pl] descendent plus bas, dans [Pfeiler:le] en "
            "dessous ou sur [Sturz:le] suivant. Ce qui se trouve sous [Öffnung:un], par exemple "
            "une allège, descend au pied à côté des [Pfeiler:pl]. [Ausmitte:Le] d’[Last:un] agit "
            "en tête des [Pfeiler:pl] qui la portent ; [Sturz:un] pèse comme de la [Mauerwerk:sg]."
            " [Ausmitte:Le] en tête est celle des seules [Last:pl] : [Eigengewicht:le] ne s’ajoute"
            " qu’en dessous."),
    "Die Lastfälle charakteristisch, die Kombinationen mit ihren Beiwerten.":
        (
            "[Lastfall:Les] avec leurs [charakteristischer Wert:pl], les combinaisons avec leurs "
            "coefficients."),
    (
        "Die Querkraft geht mit der Normalkraft als geneigte Druckstrebe durch den Pfeiler. "
        "Geneigt trägt Mauerwerk nur f_yd (Figur 7), und an seinen Enden nur auf der gedrückten "
        "Länge l_2, wo die Resultierende hinkommt. Darum vergleicht der Nachweis Normalkräfte: je "
        "schräger die Strebe, desto weniger Normalkraft trägt sie."):
        (
            "[Querkraft:Le] traverse [Pfeiler:le] avec [Normalkraft:le] sous forme de "
            "[Druckstrebe:sg] inclinée. Inclinée, [Mauerwerk:le] ne porte que f_yd (figure 7), et "
            "à ses extrémités seulement sur la longueur comprimée l_2, où arrive la résultante. "
            "[Nachweis:Le] compare donc des [Normalkraft:pl] : plus [Druckstrebe:le] est inclinée,"
            " moins elle porte d’[Normalkraft:sg]."),
    (
        "Die Querlast p = {p_q:.2f} kN/m² auf der Breite b_q = {b_q:.2f} m, von der der Pfeiler "
        "sie bekommt, gibt in halber Höhe die Ausmitte p · b_q · h_w²/(8 · N_m) = {e_1:.1f} mm "
        "nach Theorie 1. Ordnung; die Rechnung nimmt sie in die verformte Wand mit (4.4.4)."):
        (
            "[Querlast:Le] p = {p_q:.2f} kN/m² sur la largeur b_q = {b_q:.2f} m dont [Pfeiler:le] "
            "la reçoit donne à mi-hauteur [Ausmitte:le] p · b_q · h_w²/(8 · N_m) = {e_1:.1f} mm "
            "selon la théorie du premier ordre ; [Berechnung:le] l’intègre dans [Wand:le] déformée"
            " (4.4.4)."),
    (
        "Die Steine zweier Lagen müssen sich überdecken, damit die Stossfugen nicht übereinander "
        "liegen und die Wand als Ganzes trägt: längs der Wand um einen Teil der Länge eines "
        "Steins, im Verband auch quer zur Wand."):
        (
            "[Mauerstein:Les] de deux assises doivent se recouvrir, afin que [Stossfuge:les] ne "
            "soient pas superposés et que [Wand:le] porte comme un tout : le long [Wand:du] d’une "
            "partie de la longueur d’[Mauerstein:un], en [Mauerwerk:sg] appareillée aussi "
            "perpendiculairement à [Wand:le]."),
    (
        "Die Stossfugen sind nicht vollfugig vermauert: ein waagrechtes Gewölbe ginge durch sie "
        "({REFERENZ_VOLLFUGIG}) und zählt nicht."):
        (
            "[Stossfuge:Les] ne sont pas entièrement remplis : [Gewölbe:un] horizontale les "
            "traverserait ({REFERENZ_VOLLFUGIG}) et ne compte pas."),
    "Die Wand hat Öffnungen: das waagrechte Gewölbe zählt nur ohne – nach Vorgabe.":
        (
            "[Wand:Le] a des [Öffnung:pl] : [Gewölbe:le] horizontale ne compte que sans elles – "
            "par défaut."),
    "Die Wand ist nicht links und rechts gehalten: kein waagrechtes Gewölbe.":
        "[Wand:Le] n’est pas tenue à gauche et à droite : [Gewölbe:aucun] horizontale.",
    "Die Wand rechnet nicht: {erste.text}": "[Wand:Le] ne se calcule pas : {erste.text}",
    (
        "Die Wand schwingt so wie das Gebäude, T_a = T_1: dann ist die Klammer der Gl. (49) am "
        "grössten, und ihre untere Grenze gilt nie – nach Vorgabe, nicht nachgeschlagen, auch für "
        "eine tragende Wand. Die Kraft wirkt in beiden Richtungen."):
        (
            "[Wand:Le] vibre comme [Gebäude:le], T_a = T_1 : la parenthèse de l’éq. (49) est alors"
            " maximale, et sa limite inférieure ne s’applique jamais – par défaut, non vérifié "
            "dans [Norm:le], aussi pour [Wand:un] porteuse. La force agit dans les deux "
            "directions."),
    "Die Wand trägt ausser ihrem Eigengewicht Lasten":
        "[Wand:Le] porte [Last:des] en plus de son [Eigengewicht:sg]",
    (
        "Die waagrechten Lasten nimmt die Wand als Scheibe auf. Über den Öffnungen ist sie starr –"
        " Stürze, Mauerwerk und Decke –, und dort greifen die Lasten an. Jeder Pfeiler ist am Fuss"
        " der Wand eingespannt und oben an den starren Teil angeschlossen, am oberen Rand der "
        "höchsten Öffnung neben ihm; Brüstungen zählen nicht. Er wirkt ungerissen, mit E_xd · I "
        "auf Biegung, G_d · A / 1.2 auf Schub und E_xd · A längs. Steht nur ein Pfeiler da, ist er"
        " ein Kragarm; mit mehreren kippt die Wand, und die Pfeiler bekommen dazu Normalkräfte – "
        "sie stehen schon in der Normalkraft am Fuss. Die lotrechten Lasten stehen nicht immer "
        "über der Mitte der Pfeiler, die sie tragen; ihr Moment M_v um diese Mitten gleicht der "
        "starre Teil aus und gibt es den Pfeilern nach ihrer Biegesteifigkeit, je b³, an Fuss und "
        "Kopf. Am Kopf ist das Moment das am Fuss weniger V · h_P. Die Normalkraft am Kopf ist, "
        "was von oben in den Pfeiler geht: sein eigenes Gewicht kommt erst darunter dazu, ebenso, "
        "was der Sturz einer tieferen Öffnung abgibt."):
        (
            "[Wand:Le] reprend [Last:les] horizontales comme [Scheibe:un]. Au-dessus des "
            "[Öffnung:pl], elle est rigide – [Sturz:pl], [Mauerwerk:sg] et [Decke:sg] –, et "
            "[Last:les] y agissent. Chaque [Pfeiler:sg] est encastré au pied [Wand:du] et relié en"
            " haut à la partie rigide, au [Rand:sg] supérieur de la plus haute [Öffnung:sg] "
            "voisine ; les allèges ne comptent pas. Il agit non fissuré, avec E_xd · I en "
            "[Biegung:sg], G_d · A / 1.2 en [Schub:sg] et E_xd · A axialement. S’il n’y a qu’un "
            "[Pfeiler:sg], c’est [Kragarm:un] ; avec plusieurs, [Wand:le] bascule et [Pfeiler:les]"
            " reçoivent en plus des [Normalkraft:pl] – ils figurent déjà dans [Normalkraft:le] au "
            "pied. [Last:Les] verticales ne se trouvent pas toujours au-dessus du milieu des "
            "[Pfeiler:pl] qui les portent ; leur [Moment:sg] M_v autour de ces milieux est "
            "équilibré par la partie rigide, qui le répartit entre [Pfeiler:les] selon leur "
            "[Biegesteifigkeit:sg], proportionnelle à b³, au pied et en tête. En tête, [Moment:le]"
            " est celui du pied moins V · h_P. [Normalkraft:Le] en tête est ce qui entre d’en haut"
            " dans [Pfeiler:le] : son propre poids ne s’ajoute qu’en dessous, de même que ce que "
            "transmet [Sturz:le] d’une [Öffnung:sg] plus basse."),
    "Druckfestigkeit der Wand": "[Druckfestigkeit:Sg] [Wand:du]",
    "Druckfestigkeit der Wand parallel zu den Lagerfugen":
        "[Druckfestigkeit:Sg] [Wand:du] parallèlement aux [Lagerfuge:pl]",
    (
        "Durchbiegung der Wand als waagrechter Streifen zwischen den Rändern, elastisch und "
        "ungerissen, mit E_xd"):
        (
            "[Durchbiegung:Sg] [Wand:du] comme bande horizontale entre [Rand:les], élastique et "
            "non fissurée, avec E_xd"),
    "Durchbiegung des waagrechten Streifens": "[Durchbiegung:Sg] de la bande horizontale",
    "E_d/R_d < {AUSNUTZUNG}: t_F gilt, wie es in der Tabelle steht.":
        "E_d/R_d < {AUSNUTZUNG} : t_F s’applique tel qu’il figure dans le tableau.",
    (
        "E_d/R_d lässt sich nicht bestimmen – {aus.begruendung} Das Werkzeug nimmt an, der Grad "
        "liege nicht unter {AUSNUTZUNG}."):
        (
            "E_d/R_d ne peut pas être déterminé – {aus.begruendung} L’outil admet que le taux "
            "n’est pas inférieur à {AUSNUTZUNG}."),
    "E_d/R_d ≥ {AUSNUTZUNG} und keine höhere Klasse: t_F + 25 mm.":
        "E_d/R_d ≥ {AUSNUTZUNG} et pas de durée supérieure : t_F + 25 mm.",
    "E_d/R_d ≥ {AUSNUTZUNG}: die nächsthöhere Klasse oder 25 mm mehr – das Kleinere genügt":
        (
            "E_d/R_d ≥ {AUSNUTZUNG} : la durée immédiatement supérieure ou 25 mm de plus – la plus"
            " petite valeur suffit"),
    "Eigengewicht der Wand je m² Ansicht": "[Eigengewicht:Sg] [Wand:du] par m² de [Ansicht:sg]",
    "Eigengewicht der Wand je m² Ansicht, aus der Dichte ihres Mauerwerks":
        (
            "[Eigengewicht:Sg] [Wand:du] par m² de [Ansicht:sg], d’après la masse volumique de sa "
            "[Mauerwerk:sg]"),
    (
        "Ein Sturz liegt an seinen Enden auf dem Mauerwerk auf und drückt es dort auf der Fläche "
        "A_0 = a · t_w. Liegt die Fläche mitten in einer grösseren, verteilt sich der Druck, und "
        "das Mauerwerk trägt mehr; am Rand der Öffnung kann er das nicht."):
        (
            "[Sturz:Un] repose à ses extrémités sur [Mauerwerk:le] et la comprime sur la surface "
            "A_0 = a · t_w. Si la surface se trouve au milieu d’une plus grande, la pression se "
            "répartit et [Mauerwerk:le] porte davantage ; au [Rand:sg] de [Öffnung:le], elle ne le"
            " peut pas."),
    (
        "Ein eingespannter Rand dreht sich nicht: dort ist w' = 0, und seine Ausmitte folgt aus "
        "dem Gleichgewicht. Die Wand ist in {knicken.TEILE} gleiche Stücke geteilt; die "
        "Normalkraft wächst in Schritten, die Ausmitten der Lasten bleiben, bis die Wand kein "
        "Gleichgewicht mehr findet oder ihre Ausmitte die Grenze erreicht."):
        (
            "[Rand:Un] encastré ne tourne pas : là, w' = 0, et son [Ausmitte:sg] découle de "
            "l’[Gleichgewicht:sg]. [Wand:Le] est divisée en {knicken.TEILE} morceaux égaux ; "
            "[Normalkraft:le] croît par paliers, [Ausmitte:les] des [Last:pl] restent les mêmes, "
            "jusqu’à ce que [Wand:le] ne trouve plus d’[Gleichgewicht:sg] ou que son [Ausmitte:sg]"
            " atteigne la limite."),
    "Eine Last schiebt die Wand in ihrer Ebene: eine Schubwand":
        "[Last:Un] pousse [Wand:le] dans son plan : [Schubwand:un]",
    (
        "Eine Querlast wirkt gleichmässig über die ganze Wand, je m² Ansicht. Die von Hand ist "
        "positiv zur Seite, von der aus man die Ansicht sieht; die des Erdbebens wirkt in beiden "
        "Richtungen und steht als Betrag da. Was sie bewirkt, sagt der Nachweis «Querlast»."):
        (
            "[Querlast:Un] agit uniformément sur toute [Wand:le], par m² de [Ansicht:sg]. Celle "
            "saisie à la main est positive vers le côté d’où l’on voit [Ansicht:le] ; celle du "
            "[Erdbeben:sg] agit dans les deux directions et figure en valeur absolue. Ce qu’elle "
            "produit, [Nachweis:le] « [Querlast:Sg] » le dit."),
    (
        "Eine Wand aus unbewehrtem Mauerwerk nach SIA 266:2015, gezeichnet in der Ansicht. "
        "Kohäsion und Zugfestigkeit des Mauerwerks zählen nicht (4.1.2), und quer zu ihrer Ebene "
        "ist die Wand gehalten (4.1.4). Die Zeichen der Norm: x steht senkrecht zu den Lagerfugen,"
        " also lotrecht, y längs der Wand (Figur 1)."):
        (
            "[Wand:Un] en [Mauerwerk:sg] non armée selon SIA 266:2015, dessinée en [Ansicht:sg]. "
            "[Kohäsion:Le] et [Zugfestigkeit:le] de la [Mauerwerk:sg] ne comptent pas (4.1.2), et "
            "[Wand:le] est tenue perpendiculairement à son plan (4.1.4). Les symboles de "
            "[Norm:le] : x est perpendiculaire aux [Lagerfuge:pl], donc vertical, y le long "
            "[Wand:du] (figure 1)."),
    (
        "Eine tragende Wand aus Mauerwerk braucht eine kleinste Dicke, absolut und im Verhältnis "
        "zur Höhe des Stockwerks; eine, die Schub in ihrer Ebene trägt, eine grössere."):
        (
            "[Wand:Un] porteuse en [Mauerwerk:sg] requiert une épaisseur minimale, absolue et "
            "rapportée à la hauteur de l’[Geschoss:sg] ; celle qui porte du [Schub:sg] dans son "
            "plan, une plus grande."),
    "Elastizitätsmodul der Wand": "[Elastizitätsmodul:Sg] [Wand:du]",
    "Erdbeben quer zur Wand – {q.name}": "[Erdbeben:Sg] perpendiculairement à [Wand:le] – {q.name}",
    "Ersatzkraft des Erdbebens je m² Wand": "[Ersatzkraft:Sg] du [Erdbeben:sg] par m² de [Wand:sg]",
    "Ersatzkraft des Erdbebens je m² Wand, mit T_a = T_1":
        "[Ersatzkraft:Sg] du [Erdbeben:sg] par m² de [Wand:sg], avec T_a = T_1",
    "Es trägt das stärkere der beiden Gewölbe": "La plus résistante des deux [Gewölbe:pl] porte",
    "Es zählt die kürzere gedrückte Länge, die {ende.wo}.":
        "C’est la longueur comprimée la plus courte qui compte, celle {ende.wo}.",
    "Fläche des Auflagers": "Surface de l’[Auflager:sg]",
    "Fläche des Pfeilers": "Surface [Pfeiler:du]",
    "Fläche mit demselben Schwerpunkt": "Surface de même [Schwerpunkt:sg]",
    "Fläche mit demselben Schwerpunkt: am Rand der Öffnung A_0 selbst":
        "Surface de même [Schwerpunkt:sg] : au [Rand:sg] de l’[Öffnung:sg], A_0 elle-même",
    (
        "Für Verbandmauerwerk gelten alle Werte der Tabelle 7 mal {faktor} ({REFERENZ_VERBAND}); "
        "μ_d bleibt."):
        (
            "Pour la [Mauerwerk:sg] appareillée, toutes les valeurs du tableau 7 sont multipliées "
            "par {faktor} ({REFERENZ_VERBAND}) ; μ_d reste."),
    "Für den Gebrauch ebenso E_xk und G_k – nach Vorgabe, nicht nachgeschlagen; φ bleibt.":
        (
            "Pour l’[Gebrauchstauglichkeit:sg] de même E_xk et G_k – par défaut, non vérifié dans "
            "[Norm:le] ; φ reste."),
    "Gedrückte Länge am Kopf": "Longueur comprimée en tête",
    "Gedrückte Länge {ende.wo}": "Longueur comprimée {ende.wo}",
    (
        "Gefordert: {klasse}, nach der Zeile «{bauteil}» ({REFERENZ_BAUTEILE}). Mauerwerk "
        "{befund.mauerwerk}{wo}, {verputz}."):
        (
            "Exigé : {klasse}, selon la ligne « {bauteil} » ({REFERENZ_BAUTEILE}). [Mauerwerk:Sg] "
            "{befund.mauerwerk}{wo}, {verputz}."),
    (
        "Geprüft wird am Fuss und am Kopf des Pfeilers, je mit ihrer Normalkraft und ihrem Moment:"
        " am Kopf fehlt der Normalkraft das Gewicht des Pfeilers, und im Rahmen mit dem starren "
        "Teil über den Öffnungen ist das Moment dort oft fast so gross wie am Fuss. Das strengere "
        "Ende urteilt."):
        (
            "On vérifie au pied et en tête [Pfeiler:du], chacun avec son [Normalkraft:sg] et son "
            "[Moment:sg] : en tête, il manque à [Normalkraft:le] le poids [Pfeiler:du], et dans "
            "[Rahmen:le] formé avec la partie rigide au-dessus des [Öffnung:pl], [Moment:le] y est"
            " souvent presque aussi grand qu’au pied. L’extrémité la plus sévère décide."),
    (
        "Gerechnet wird immer nach Theorie 2. Ordnung, wie bei der Normalkraft: Gl. (19) und (20) "
        "erlaubten sonst, ihre Effekte zu vernachlässigen – so liegt die Rechnung auf der sicheren"
        " Seite. Dass Kopf, Fuss und gehaltene Ränder die Kräfte der Gewölbe aufnehmen und "
        "weiterleiten (4.3.4.5), prüft das Werkzeug nicht."):
        (
            "On calcule toujours selon la théorie du second ordre, comme pour [Normalkraft:le] : "
            "les éq. (19) et (20) permettraient sinon d’en négliger les effets – ainsi "
            "[Berechnung:le] reste du côté de la sécurité. L’outil ne vérifie pas que la tête, le "
            "pied et [Rand:les] tenus reprennent et transmettent les forces des [Gewölbe:pl] "
            "(4.3.4.5)."),
    "Gleichgewicht der verformten Wand: Ausmitte der Last und Auslenkung w":
        (
            "[Gleichgewicht:Sg] de la [Wand:sg] déformée : [Ausmitte:sg] de la [Last:sg] et "
            "[Verschiebung:sg] latéral w"),
    (
        "Grösste Ausmitte der verformten Wand unter N_xd, auf der Länge l_2 nach Theorie 2. "
        "Ordnung gerechnet"):
        (
            "Plus grande [Ausmitte:sg] de la [Wand:sg] déformée sous N_xd, calculée sur la "
            "longueur l_2 selon la théorie du second ordre"),
    "Grösste Ausmitte der verformten Wand, {wo}, nach Theorie 2. Ordnung":
        (
            "Plus grande [Ausmitte:sg] de la [Wand:sg] déformée, {wo}, selon la théorie du second "
            "ordre"),
    "Grösste Ausmitte quer zur Wand unter N_xd":
        "Plus grande [Ausmitte:sg] perpendiculairement à [Wand:le] sous N_xd",
    "Grösste Ausmitte, Betrag": "Plus grande [Ausmitte:sg], valeur absolue",
    (
        "Grösste Querlast, die das lotrechte Gewölbe unter N_m trägt, nach Theorie 2. Ordnung "
        "gerechnet"):
        (
            "Plus grande [Querlast:sg] que porte [Gewölbe:le] verticale sous N_m, calculée selon "
            "la théorie du second ordre"),
    "Grösste Stockwerksverschiebung, {anteil:g} · h_w mit h_w = {r.hoehe:.2f} m":
        (
            "Plus grand [Verschiebung:sg] relatif d’[Geschoss:sg], {anteil:g} · h_w avec h_w = "
            "{r.hoehe:.2f} m"),
    "Höhe der Wand": "Hauteur [Wand:du]",
    "Höhe der Wand über dem Fundament": "Hauteur [Wand:du] au-dessus de la [Fundament:sg]",
    "Höhe des Pfeilers": "Hauteur [Pfeiler:du]",
    "Höhe des Pfeilers bis zum starren Teil über den Öffnungen":
        "Hauteur [Pfeiler:du] jusqu’à la partie rigide au-dessus des [Öffnung:pl]",
    (
        "Ihr Widerstand, gerechnet wie im Nachweis der Normalkraft, mit den Ausmitten dieser "
        "Kombination"):
        (
            "Sa [Widerstand:sg], calculée comme dans [Nachweis:le] [Normalkraft:du], avec "
            "[Ausmitte:les] de cette combinaison"),
    (
        "Im Brand erwärmt sich die Wand von einer Seite oder von beiden. Wie dick sie sein muss, "
        "damit sie die geforderte Zeit trägt oder Flammen und Hitze zurückhält, nennt Tabelle 10 "
        "je Art der Steine, mit und ohne Verputz."):
        (
            "En cas d’[Brand:sg], [Wand:le] s’échauffe d’un côté ou des deux. L’épaisseur "
            "nécessaire pour qu’elle porte pendant la durée exigée ou retienne flammes et chaleur "
            "est donnée par le tableau 10 selon le type d’[Mauerstein:sg], avec et sans "
            "[Verputz:sg]."),
    "In der Ebene der Wand": "Dans le plan [Wand:du]",
    "Kleinste Dicke einer tragenden Wand": "Épaisseur minimale d’[Wand:un] porteuse",
    "Kleinstes Überbindemass längs der Wand": "Recouvrement minimal le long [Wand:du]",
    "Kleinstes Überbindemass quer zur Wand, im Verband":
        "Recouvrement minimal perpendiculairement à [Wand:le], [Mauerwerk:sg] appareillée",
    (
        "Kopf {w.kopf.beschriftung}, Fuss {w.fuss.beschriftung}; links {w.links.beschriftung}, "
        "rechts {w.rechts.beschriftung}."):
        (
            "Tête {w.kopf.beschriftung}, pied {w.fuss.beschriftung} ; à gauche "
            "{w.links.beschriftung}, à droite {w.rechts.beschriftung}."),
    "Kraft des Sturzauflagers, aus dem Lastabtrag":
        "Force à l’[Auflager:sg] [Sturz:du], de la descente des [Last:pl]",
    "Kräfte der Sturzauflager, in kN": "Forces aux [Auflager:pl] des [Sturz:pl], en kN",
    "Krümmung der Wand unter der Ausmitte e_z, bis e_z = 0.375 · t_w":
        "[Krümmung:Sg] [Wand:du] sous [Ausmitte:le] e_z, jusqu’à e_z = 0.375 · t_w",
    (
        "L/t_w = {schlankheit:.2f} > 15: Gl. (19) gilt nicht, das waagrechte Gewölbe zählt nicht –"
        " nach Vorgabe, nicht nachgeschlagen."):
        (
            "L/t_w = {schlankheit:.2f} > 15 : l’éq. (19) ne s’applique pas, [Gewölbe:le] "
            "horizontale ne compte pas – par défaut, non vérifié dans [Norm:le]."),
    (
        "L/t_w = {schlankheit:.2f} ≤ 15 ({REFERENZ_GL_19}) und w_d ≤ 0.002 · L = {grenze:.2f} mm: "
        "die Effekte 2. Ordnung bleiben weg (4.3.4.1)."):
        (
            "L/t_w = {schlankheit:.2f} ≤ 15 ({REFERENZ_GL_19}) et w_d ≤ 0.002 · L = {grenze:.2f} "
            "mm : les effets du second ordre sont négligés (4.3.4.1)."),
    "Lastabtrag": "Descente des [Last:pl]",
    (
        "Liegt eine Decke nur auf einem Teil einer Aussenwand, etwa hinter einer Dämmung am Rand, "
        "drückt sie die Wand ausmittig. Eine dünne Aussenwand muss die Decke darum über ihre ganze"
        " Dicke tragen, eine dickere genügend tief."):
        (
            "Si [Decke:un] ne repose que sur une partie d’[Wand:un] extérieure, par exemple "
            "derrière une isolation au [Rand:sg], il sollicite [Wand:le] de manière excentrée. "
            "[Wand:Un] extérieure mince doit donc porter [Decke:le] sur toute son épaisseur, une "
            "plus épaisse sur une profondeur suffisante."),
    "MURINOX für {t:.0f} mm, Edelstahl": "MURINOX pour {t:.0f} mm, acier inoxydable",
    "Massgebend ist «{b.titel}».": "« {b.titel} » est déterminant.",
    "Mauerwerkswand": "[Wand:Sg] en [Mauerwerk:sg]",
    "Mindestbreite des Pfeilers im Brand": "Largeur minimale [Pfeiler:du] en cas d’[Brand:sg]",
    "Mindestdicke der nächsthöheren Klasse":
        "Épaisseur minimale de la durée immédiatement supérieure",
    "Mindestdicke für {zeile} {minuten}, Zeile {tabellenzeile}, {verputz}":
        "Épaisseur minimale pour {zeile} {minuten}, ligne {tabellenzeile}, {verputz}",
    "Mindestdicke für {zeile} {naechste}, die nächsthöhere Klasse":
        "Épaisseur minimale pour {zeile} {naechste}, la durée immédiatement supérieure",
    "Mindestdicke im Brand, ausgenutzt":
        "Épaisseur minimale en cas d’[Brand:sg], fortement sollicitée",
    "Mindestfläche des Pfeilers im Brand": "Surface minimale [Pfeiler:du] en cas d’[Brand:sg]",
    "Moment der Ausmitten am Kopf": "[Moment:Sg] des [Ausmitte:pl] en tête",
    "Moment der Ausmitten am Kopf der Pfeiler, in kNm":
        "[Moment:Sg] des [Ausmitte:pl] en tête des [Pfeiler:pl], en kNm",
    "Moment der Ausmitten der Lasten am Kopf, aus dem Lastabtrag":
        "[Moment:Sg] des [Ausmitte:pl] des [Last:pl] en tête, de la descente des [Last:pl]",
    (
        "Moment der lotrechten Lasten um die Mitten der Pfeiler, die sie tragen, positiv, wenn sie"
        " rechts davon stehen, in kNm"):
        (
            "[Moment:Sg] des [Last:pl] verticales autour des milieux des [Pfeiler:pl] qui les "
            "portent, positif si elles se trouvent à droite de ceux-ci, en kNm"),
    (
        "Moment in der Wandebene am Fuss der Pfeiler, positiv, wenn es die Resultierende nach "
        "rechts schiebt, in kNm"):
        (
            "[Moment:Sg] dans le plan [Wand:du] au pied des [Pfeiler:pl], positif s’il déplace la "
            "résultante vers la droite, en kNm"),
    "Moment in der Wandebene am Kopf der Pfeiler, ebenso gezählt, in kNm":
        (
            "[Moment:Sg] dans le plan [Wand:du] en tête des [Pfeiler:pl], même convention de "
            "signe, en kNm"),
    "Moment in der Wandebene am Kopf des Pfeilers":
        "[Moment:Sg] dans le plan [Wand:du] en tête [Pfeiler:du]",
    (
        "Moment in der Wandebene am Kopf des Pfeilers, M_z − V · h, aus der Scheibe – positiv, "
        "wenn es die Resultierende nach rechts schiebt"):
        (
            "[Moment:Sg] dans le plan [Wand:du] en tête [Pfeiler:du], M_z − V · h, du [Scheibe:sg]"
            " – positif s’il déplace la résultante vers la droite"),
    "Moment in der Wandebene {ende.wo} des Pfeilers, M_z1 + V · h, aus der Scheibe – sein Betrag":
        (
            "[Moment:Sg] dans le plan [Wand:du] {ende.wo} [Pfeiler:du], M_z1 + V · h, du "
            "[Scheibe:sg] – sa valeur absolue"),
    "Moment in der Wandebene {ende.wo} des Pfeilers, M_z1, aus der Scheibe – sein Betrag":
        (
            "[Moment:Sg] dans le plan [Wand:du] {ende.wo} [Pfeiler:du], M_z1, du [Scheibe:sg] – sa"
            " valeur absolue"),
    "Moment in der Wandebene {ende.wo} des Pfeilers, aus dem Lastabtrag – sein Betrag":
        (
            "[Moment:Sg] dans le plan [Wand:du] {ende.wo} [Pfeiler:du], de la descente des "
            "[Last:pl] – sa valeur absolue"),
    "Neigung der Druckstrebe": "Inclinaison de la [Druckstrebe:sg]",
    "Neigung der Druckstrebe gegen die Lotrechte, in Grad":
        "Inclinaison de la [Druckstrebe:sg] sur la verticale, en degrés",
    (
        "Noch keine Kombination des Gebrauchs – Rissbreite und Verformungen bleiben ungeprüft. "
        "Unter «Lastkombinationen» bei einer die Art «Gebrauch» wählen."):
        (
            "Pas encore de combinaison d’[Gebrauchstauglichkeit:sg] – [Rissbreite:le] et "
            "[Verformung:les] ne sont pas vérifiées. Sous « [Lastkombination:Pl] », choisir pour "
            "l’une d’elles le type « [Gebrauchstauglichkeit:Sg] »."),
    (
        "Noch keine Kombination des Gebrauchs – sie gibt die Lasten im Brand. Unter "
        "«Lastkombinationen» bei einer die Art «Gebrauch» wählen."):
        (
            "Pas encore de combinaison d’[Gebrauchstauglichkeit:sg] – elle fournit [Last:les] en "
            "cas d’[Brand:sg]. Sous « [Lastkombination:Pl] », choisir pour l’une d’elles le type "
            "« [Gebrauchstauglichkeit:Sg] »."),
    "Normalkraft am Fuss der Pfeiler, Druck positiv, in kN":
        "[Normalkraft:Sg] au pied des [Pfeiler:pl], compression positive, en kN",
    "Normalkraft am Fuss des Pfeilers in dieser Kombination, aus dem Lastabtrag":
        (
            "[Normalkraft:Sg] au pied [Pfeiler:du] dans cette combinaison, de la descente des "
            "[Last:pl]"),
    "Normalkraft am Fuss des Pfeilers, aus dem Lastabtrag":
        "[Normalkraft:Sg] au pied [Pfeiler:du], de la descente des [Last:pl]",
    "Normalkraft am Kopf der Pfeiler, Druck positiv, in kN":
        "[Normalkraft:Sg] en tête des [Pfeiler:pl], compression positive, en kN",
    "Normalkraft am Kopf des Pfeilers": "[Normalkraft:Sg] en tête [Pfeiler:du]",
    "Normalkraft am Kopf des Pfeilers, aus dem Lastabtrag":
        "[Normalkraft:Sg] en tête [Pfeiler:du], de la descente des [Last:pl]",
    "Normalkraft aus den Lasten allein, ohne das Eigengewicht der Wand, aus dem Lastabtrag":
        (
            "[Normalkraft:Sg] dû aux seules [Last:pl], sans [Eigengewicht:le] [Wand:du], de la "
            "descente des [Last:pl]"),
    "Normalkraft aus den Lasten am Kopf der Pfeiler, ohne Eigengewicht, in kN":
        (
            "[Normalkraft:Sg] dû aux [Last:pl] en tête des [Pfeiler:pl], sans [Eigengewicht:sg], "
            "en kN"),
    "Normalkraft aus den Lasten am Kopf, ohne Eigengewicht":
        "[Normalkraft:Sg] dû aux [Last:pl] en tête, sans [Eigengewicht:sg]",
    "Normalkraft aus den Lasten, ohne Eigengewicht":
        "[Normalkraft:Sg] dû aux [Last:pl], sans [Eigengewicht:sg]",
    (
        "Normalkraft aus den waagrechten Lasten, Druck positiv, in kN – schon in der Normalkraft "
        "am Fuss"):
        (
            "[Normalkraft:Sg] dû aux [Last:pl] horizontales, compression positive, en kN – déjà "
            "compris dans [Normalkraft:le] au pied"),
    "Normalkraft im Brand am Fuss des Pfeilers":
        "[Normalkraft:Sg] en cas d’[Brand:sg] au pied [Pfeiler:du]",
    "Normalkraft in halber Höhe": "[Normalkraft:Sg] à mi-hauteur",
    (
        "Normalkraft in halber Höhe: die Lasten am Kopf und die Hälfte des Eigengewichts, das bis "
        "zum Fuss dazukommt"):
        (
            "[Normalkraft:Sg] à mi-hauteur : [Last:les] en tête et la moitié du [Eigengewicht:sg] "
            "qui s’ajoute jusqu’au pied"),
    "Ohne Normalkraft in halber Höhe trägt das lotrechte Gewölbe nichts.":
        "Sans [Normalkraft:sg] à mi-hauteur, [Gewölbe:le] verticale ne porte rien.",
    "Pfeiler der Scheibe – h_P vom Fuss der Wand bis zum starren Teil, dazu ihr Anteil an M_v":
        (
            "[Pfeiler:Pl] du [Scheibe:sg] – h_P du pied [Wand:du] jusqu’à la partie rigide, avec "
            "leur part de M_v"),
    "Pfeiler – zwischen den Öffnungen und an den Enden der Wand":
        "[Pfeiler:Pl] – entre [Öffnung:les] et aux extrémités [Wand:du]",
    (
        "Quer zu ihrer Ebene trägt eine Wand aus unbewehrtem Mauerwerk über Druckgewölbe: lotrecht"
        " zwischen Kopf und Fuss mit ihrer Normalkraft, und waagrecht zwischen gehaltenen Rändern "
        "(Figur 11). Das lotrechte Gewölbe ist die verformte Wand: die Querlast gibt ihr eine "
        "Ausmitte dazu, und wie bei der Normalkraft darf diese nirgends über die Grenze der Figur "
        "4."):
        (
            "Perpendiculairement à son plan, [Wand:un] en [Mauerwerk:sg] non armée porte par des "
            "[Gewölbe:pl] comprimées : verticalement entre tête et pied avec son [Normalkraft:sg],"
            " et horizontalement entre [Rand:pl] tenus (figure 11). [Gewölbe:Le] verticale est "
            "[Wand:le] déformée : [Querlast:le] lui ajoute [Ausmitte:un], et comme pour "
            "[Normalkraft:le], celle-ci ne doit nulle part dépasser la limite de la figure 4."),
    (
        "Quer zur Wand steht die Normalkraft mittig: die Strebe trägt auf der ganzen Dicke, t_nom "
        "= t_w (4.3.2)."):
        (
            "Perpendiculairement à [Wand:le], [Normalkraft:le] est centré : [Druckstrebe:le] porte"
            " sur toute l’épaisseur, t_nom = t_w (4.3.2)."),
    "Querkraft des Pfeilers": "[Querkraft:Sg] [Pfeiler:du]",
    "Querkraft des Pfeilers in der Wandebene, aus dem Lastabtrag – ihr Betrag":
        (
            "[Querkraft:Sg] [Pfeiler:du] dans le plan [Wand:du], de la descente des [Last:pl] – sa"
            " valeur absolue"),
    "Querkraft des Pfeilers, aus der Scheibe – nach rechts positiv":
        "[Querkraft:Sg] [Pfeiler:du], du [Scheibe:sg] – positif vers la droite",
    "Querkraft in der Wandebene, positiv nach rechts, in kN":
        "[Querkraft:Sg] dans le plan [Wand:du], positif vers la droite, en kN",
    "Querlast aus dem Erdbeben in der Kombination":
        "[Querlast:Sg] due au [Erdbeben:sg] dans la combinaison",
    (
        "Querlast aus dem Erdbeben in der Kombination, in beiden Richtungen – hergeleitet bei der "
        "Wand"):
        (
            "[Querlast:Sg] due au [Erdbeben:sg] dans la combinaison, dans les deux directions – "
            "développée pour [Wand:le]"),
    "Querlast je m² Wand, in kN/m²": "[Querlast:Sg] par m² de [Wand:sg], en kN/m²",
    "Querlast von Hand in der Kombination": "[Querlast:Sg] saisie à la main dans la combinaison",
    "Querlast von Hand in der Kombination, positiv zur Seite, von der aus man die Ansicht sieht":
        (
            "[Querlast:Sg] saisie à la main dans la combinaison, positive vers le côté d’où l’on "
            "voit [Ansicht:le]"),
    "R_d = 0: der Pfeiler trägt diese Last nicht – E_d/R_d liegt über {AUSNUTZUNG}.":
        "R_d = 0 : [Pfeiler:le] ne porte pas cette [Last:sg] – E_d/R_d dépasse {AUSNUTZUNG}.",
    (
        "Rechnet das Gebäude im Erdbeben mit q = 2.0, darf jede Wand, die zur Tragsicherheit "
        "zählt, nur mässig gedrückt sein. Dazu muss das Gebäude regelmässig sein nach SIA 261 – "
        "das prüft das Werkzeug hier nicht."):
        (
            "Si [Gebäude:le] est calculé au [Erdbeben:sg] avec q = 2.0, chaque [Wand:sg] qui "
            "contribue à la [Tragsicherheit:sg] ne doit être que modérément comprimée. De plus, "
            "[Gebäude:le] doit être régulier selon SIA 261 – l’outil ne le vérifie pas ici."),
    "Reibungsbeiwert der Lagerfugen": "Coefficient de frottement des [Lagerfuge:pl]",
    (
        "Schon die Ausmitte der Lasten liegt über der Grenze der Figur 4: der Pfeiler trägt keine "
        "Normalkraft."):
        (
            "[Ausmitte:Le] des [Last:pl] dépasse déjà la limite de la figure 4 : [Pfeiler:le] ne "
            "porte aucun [Normalkraft:sg]."),
    (
        "Schon ohne Querlast hält die Wand N_m nicht – siehe den Nachweis der Normalkraft: das "
        "lotrechte Gewölbe trägt nichts."):
        (
            "Même sans [Querlast:sg], [Wand:le] ne supporte pas N_m – voir [Nachweis:le] "
            "[Normalkraft:du] : [Gewölbe:le] verticale ne porte rien."),
    "Schon unter der kleinsten Last findet die Wand kein Gleichgewicht.":
        "Même sous la plus petite [Last:sg], [Wand:le] ne trouve pas d’[Gleichgewicht:sg].",
    "Schubmodul der Wand": "Module [Schub:de] [Wand:du]",
    "So stark darf ein Pfeiler höchstens gedrückt sein, wenn das Gebäude mit q = 2.0 rechnet":
        (
            "Compression maximale admise pour [Pfeiler:un] lorsque [Gebäude:le] est calculé avec q"
            " = 2.0"),
    "Spannweite des waagrechten Gewölbes": "[Spannweite:Sg] de la [Gewölbe:sg] horizontale",
    "Spannweite des waagrechten Gewölbes, von Rand zu Rand":
        "[Spannweite:Sg] de la [Gewölbe:sg] horizontale, de [Rand:sg] à [Rand:sg]",
    (
        "Steht die Normalkraft ausserhalb des Kerns, öffnet sich die Lagerfuge auf der anderen "
        "Seite. Die rechnerische Rissbreite ist die Dehnung dieses Randes, über eine Lage "
        "summiert: aus der Krümmung, wo die Wand am stärksten ausweicht, und einer Druckzone, in "
        "der die Spannung linear wächst."):
        (
            "Si [Normalkraft:le] se trouve hors du [Kern:sg], [Lagerfuge:le] s’ouvre de l’autre "
            "côté. [Rissbreite:Le] calculée est la [Dehnung:sg] de ce [Rand:sg], sommée sur une "
            "assise : à partir de la [Krümmung:sg] là où [Wand:le] fléchit le plus, et "
            "d’[Druckzone:un] dans laquelle la [Spannung:sg] croît linéairement."),
    (
        "Steiler als arctan μ_d kann die Druckstrebe nicht stehen: sonst gleitet der Pfeiler in "
        "einer Lagerfuge. Die Reibung trägt μ_d · N_xd."):
        (
            "[Druckstrebe:Le] ne peut pas être plus inclinée que arctan μ_d : sinon [Pfeiler:le] "
            "glisse dans [Lagerfuge:un]. Le frottement reprend μ_d · N_xd."),
    "Unter N_xd ist die Ausmitte {wo} am grössten, {e_max:.0f} mm.":
        "Sous N_xd, [Ausmitte:le] est maximale {wo}, {e_max:.0f} mm.",
    (
        "Unter der Last des Gebrauchs findet die Wand kein Gleichgewicht: die Rissbreite lässt "
        "sich nicht rechnen – siehe den Nachweis der Normalkraft."):
        (
            "Sous la [Last:sg] d’[Gebrauchstauglichkeit:sg], [Wand:le] ne trouve pas "
            "d’[Gleichgewicht:sg] : [Rissbreite:le] ne peut pas être calculée – voir [Nachweis:le]"
            " [Normalkraft:du]."),
    (
        "Unter der Normalkraft biegt sich eine Wand aus, und die Ausmitte wächst. Der Pfeiler "
        "hält, solange er sich im Gleichgewicht verformen kann, ohne dass die Ausmitte irgendwo "
        "die Grenze der Figur 4 überschreitet. Die grösste Normalkraft, bei der das gerade noch "
        "gilt, ist k_N · l_w · t_w · f_xd."):
        (
            "Sous [Normalkraft:le], [Wand:un] fléchit latéralement et [Ausmitte:le] croît. "
            "[Pfeiler:Le] tient tant qu’il peut se déformer en [Gleichgewicht:sg] sans que "
            "[Ausmitte:le] ne dépasse nulle part la limite de la figure 4. Le plus grand "
            "[Normalkraft:sg] pour lequel cela vaut encore est k_N · l_w · t_w · f_xd."),
    (
        "Unter p_Rd,v erreicht die Ausmitte {wo} mit {e_max:.0f} mm die Grenze nach Gl. (6) und "
        "Figur 4."):
        (
            "Sous p_Rd,v, [Ausmitte:le] {wo} atteint la limite selon l’éq. (6) et la figure 4 avec"
            " {e_max:.0f} mm."),
    "Verhaltensbeiwert der Wand": "[Verhaltensbeiwert:Sg] de la [Wand:sg]",
    "Vollfugig vermauert gilt das grössere f_yd der Tabelle 7.":
        "Avec des joints entièrement remplis, le plus grand f_yd du tableau 7 s’applique.",
    (
        "Was die Wand in ihrer Ebene schiebt, verschiebt ihre Krone gegen den Fuss: jeder Pfeiler "
        "biegt sich unter der Querkraft und dem Moment an seinem Kopf, und er verformt sich auf "
        "Schub."):
        (
            "Ce qui pousse [Wand:le] dans son plan déplace son couronnement relativement au pied :"
            " chaque [Pfeiler:sg] fléchit sous [Querkraft:le] et [Moment:le] en sa tête, et il se "
            "déforme en [Schub:sg]."),
    "Widerstand des waagrechten Gewölbes": "[Widerstand:Sg] de la [Gewölbe:sg] horizontale",
    (
        "Widerstand des waagrechten Gewölbes: ein Bogen mit drei Gelenken, an jedem über t_w/2 mit"
        " f_yd gedrückt"):
        (
            "[Widerstand:Sg] de la [Gewölbe:sg] horizontale : un arc à trois [Gelenk:pl], comprimé"
            " à chacune sur t_w/2 avec f_yd"),
    "Widerstand gegen Gleiten: Gl. (14), V_d / N_xd ≤ μ_d, nach V_d aufgelöst":
        "[Widerstand:Sg] au [Gleiten:sg] : éq. (14), V_d / N_xd ≤ μ_d, résolue pour V_d",
    (
        "Wie die Wand als Scheibe trägt, regelt die Norm nicht; so verteilt das Werkzeug die "
        "waagrechten Lasten nach Vorgabe, nicht nachgeschlagen."):
        (
            "[Norm:Le] ne règle pas comment [Wand:le] porte comme [Scheibe:un] ; l’outil répartit "
            "ainsi [Last:les] horizontales par défaut, non vérifié dans [Norm:le]."),
    "Zuschlag zur Dicke": "Supplément d’épaisseur",
    (
        "a_D = {a_D} mm ist grösser als die Wand dick ist, t_w = {t_w} mm – so tief kann die Decke"
        " nicht einbinden."):
        (
            "a_D = {a_D} mm est plus grand que l’épaisseur [Wand:du], t_w = {t_w} mm – [Decke:le] "
            "ne peut pas pénétrer aussi profondément."),
    "aussen, ganz": "extérieur, entier",
    "aussen, teilweise": "extérieur, partiel",
    "beidseitig": "des deux côtés",
    "frei": "libre",
    "ganze Wand": "toute [Wand:le]",
    "h_w / h_Ed = {schlankheit:.2f} – die Schlankheit, nach der Figur 19 ordnet.":
        (
            "h_w / h_Ed = {schlankheit:.2f} – l’[Schlankheit:sg] selon lequel la figure 19 est "
            "ordonnée."),
    (
        "h_w = {h:.2f} m > {grenze:g} · t_w = {grenze_t:.2f} m: für so schlanke Wände gilt Tabelle"
        " 10 nicht ({REFERENZ_SCHLANKHEIT}) – der Feuerwiderstand ist anders nachzuweisen, etwa "
        "mit einer Prüfung."):
        (
            "h_w = {h:.2f} m > {grenze:g} · t_w = {grenze_t:.2f} m : le tableau 10 ne s’applique "
            "pas à des [Wand:pl] aussi élancées ({REFERENZ_SCHLANKHEIT}) – la [Widerstand:sg] au "
            "feu est à justifier autrement, par exemple par un essai."),
    "hoch": "élevée",
    "ist kein Rechteck mit waagrechten und senkrechten Seiten":
        "n’est pas un rectangle à côtés horizontaux et verticaux",
    (
        "k_N = 1: bis zur vollen Druckfestigkeit des Querschnitts findet die Wand ein "
        "Gleichgewicht (Gl. (7))."):
        (
            "k_N = 1 : jusqu’à la pleine [Druckfestigkeit:sg] de la [Querschnitt:sg], [Wand:le] "
            "trouve un [Gleichgewicht:sg] (éq. (7))."),
    "keiner": "aucune",
    (
        "l_2 ≤ 0: die Resultierende liegt ausserhalb des Pfeilers – er kippt, und die Strebe trägt"
        " nichts."):
        (
            "l_2 ≤ 0 : la résultante se trouve hors du [Pfeiler:sg] – il bascule, et "
            "[Druckstrebe:le] ne porte rien."),
    "l_2 ≤ 0: die Resultierende liegt ausserhalb des Pfeilers – er kippt.":
        "l_2 ≤ 0 : la résultante se trouve hors du [Pfeiler:sg] – il bascule.",
    "mit Verputz": "avec [Verputz:sg]",
    "neben den Pfeilern": "à côté des [Pfeiler:pl]",
    "nicht vollfugig": "non entièrement remplis",
    "ohne Verputz": "sans [Verputz:sg]",
    "ohne Verputz – er zählt nur mit vollfugigen Stossfugen ({REFERENZ_VERPUTZ})":
        (
            "sans [Verputz:sg] – il ne compte qu’avec des [Stossfuge:pl] entièrement remplis "
            "({REFERENZ_VERPUTZ})"),
    "ohne|verputz": "sans",
    "t_w > {ganz_bis:.0f} mm: so tief bindet die Decke in der Regel mindestens ein":
        (
            "t_w > {ganz_bis:.0f} mm : [Decke:le] pénètre en règle générale au moins aussi "
            "profondément"),
    (
        "t_w ≤ {ganz_bis:.0f} mm: die Decke bindet über die ganze Dicke der Wand ein "
        "({REFERENZ_DECKE})."):
        (
            "t_w ≤ {ganz_bis:.0f} mm : [Decke:le] pénètre sur toute l’épaisseur [Wand:du] "
            "({REFERENZ_DECKE})."),
    "tragend, nicht raumabschliessend": "porteur, non séparant",
    "tragend, raumabschliessend": "porteur, séparant",
    "unbelastet, raumabschliessend": "non porteur, séparant",
    "unter {namen}": "sous {namen}",
    "vollfugig": "entièrement remplis",
    "vorfabriziert": "préfabriqué",
    (
        "w_d > 0.002 · L = {grenze:.2f} mm: Gl. (20) gilt nicht, das waagrechte Gewölbe zählt "
        "nicht – nach Vorgabe, nicht nachgeschlagen."):
        (
            "w_d > 0.002 · L = {grenze:.2f} mm : l’éq. (20) ne s’applique pas, [Gewölbe:le] "
            "horizontale ne compte pas – par défaut, non vérifié dans [Norm:le]."),
    "{hoehe:.2f} m über dem Fuss": "{hoehe:.2f} m au-dessus du pied",
    (
        "{pf.name} ist {pf_b:.0f} mm breit, schmaler als 1 m: ein Pfeiler, Zeile R "
        "({REFERENZ_PFEILER})."):
        (
            "{pf.name} a une largeur de {pf_b:.0f} mm, moins de 1 m : [Pfeiler:un], ligne R "
            "({REFERENZ_PFEILER})."),
    "{stueck} {stueck:Stab|Stäbe} à {STAB:.2f} m":
        "{stueck} {stueck:élément|éléments} de {STAB:.2f} m",
    "{titel}; Festigkeiten und Moduln in N/mm²": "{titel} ; [Widerstand:pl] et modules en N/mm²",
    "{w.mauerung.beschriftung}, die Stossfugen {w.stossfugen.beschriftung} vermauert.":
        "{w.mauerung.beschriftung}, [Stossfuge:les] {w.stossfugen.beschriftung}.",
    "{was}, Anforderung {befund.wand.anforderung.beschriftung}":
        "{was}, exigence {befund.wand.anforderung.beschriftung}",
    "Öffnungen – über jeder ein Sturz, a ist seine Auflagerlänge":
        "[Öffnung:Pl] – au-dessus de chacune [Sturz:un], a est sa longueur d’appui",
    "Über k_N = {k} findet die Wand kein Gleichgewicht mehr: sie knickt.":
        "Au-delà de k_N = {k}, [Wand:le] ne trouve plus d’[Gleichgewicht:sg] : elle flambe.",
    "Über p_Rd,v findet die Wand kein Gleichgewicht mehr.":
        "Au-delà de p_Rd,v, [Wand:le] ne trouve plus d’[Gleichgewicht:sg].",
    "AGZ; Handbuch, S. 21": "AGZ ; manuel, p. 21",
    "Ancotech; Handbuch, S. 35": "Ancotech ; manuel, p. 35",
    "Handbuch, S. 30 und 67": "manuel, p. 30 et 67",
    "Handbuch, S. 33–34; SIA 266:2015, 5.2.2.3": "manuel, p. 33–34 ; SIA 266:2015, 5.2.2.3",
    (
        "Mauerwerk {befund.mauerwerk}, {w.mauerung.beschriftung} – f, E und G mal {faktor:.2f}, "
        "Stossfugen {w.stossfugen.beschriftung}"):
        (
            "[Mauerwerk:Sg] {befund.mauerwerk}, {w.mauerung.beschriftung} – f, E et G multipliés "
            "par {faktor:.2f}, [Stossfuge:pl] {w.stossfugen.beschriftung}"),
    (
        "Mauerwerk {befund.mauerwerk}, {w.mauerung.beschriftung}, Stossfugen "
        "{w.stossfugen.beschriftung}"):
        (
            "[Mauerwerk:Sg] {befund.mauerwerk}, {w.mauerung.beschriftung}, [Stossfuge:pl] "
            "{w.stossfugen.beschriftung}"),
    "Murfor {draht:.0f}/{breite:.0f}, feuerverzinkt":
        "Murfor {draht:.0f}/{breite:.0f}, galvanisé à chaud",
    "Stahlton-Sturzbrett {formate}": "Planche [Sturz:de] Stahlton {formate}",
    "links – rechts [m]": "gauche – droite [m]",
    "unten – oben [m]": "bas – haut [m]",
    "zwischen": "entre",
    "{links} | {rechts}": "{links} | {rechts}",
    "{oeffnung} links": "{oeffnung} gauche",
    "{oeffnung} rechts": "{oeffnung} droite",
    "|e_z| ≤ t_w/6 = {grenze:.1f} mm – die Lagerfuge bleibt ganz gedrückt, kein Riss.":
        (
            "|e_z| ≤ t_w/6 = {grenze:.1f} mm – [Lagerfuge:le] reste entièrement comprimé, pas "
            "[Riss:de]."),
    "Rand links": "[Rand:Sg] gauche",
    "Rand rechts": "[Rand:Sg] droit",
}
