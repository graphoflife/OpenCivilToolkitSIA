# Die Sätze aus web/js/mauerwerk*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Anforderung": "Exigence",
    "Anforderung {anforderung}": "Exigence {anforderung}",
    "Brand": "[Brand:Sg]",
    "Die Dichte des Mauerwerks mal g = 10 m/s² mal die Dicke der Wand, je m² Ansicht":
        (
            "La masse volumique de [Mauerwerk:le] fois g = 10 m/s² fois l’épaisseur de [Wand:le], "
            "par m² de [Ansicht:sg]"),
    "Gehaltene Ränder links und rechts tragen nur Querlast ab, über ein waagrechtes Gewölbe.":
        (
            "Des [Rand:pl] retenus à gauche et à droite ne reprennent que [Querlast:le], par "
            "[Gewölbe:un] horizontale."),
    "Gemauert": "Maçonné",
    "Kopf und Fuss": "Tête et pied",
    "Kopf {kopf}, Fuss {fuss}; links {links}, rechts {rechts}":
        "Tête {kopf}, pied {fuss} ; gauche {links}, droite {rechts}",
    "Lasten im Brand": "[Last:Pl] en cas [Brand:de]",
    "Links": "Gauche",
    "Links und rechts": "Gauche et droite",
    "Noch keine Wand.": "Pas encore [Wand:de].",
    "Ob auch die Stossfugen ganz mit Mörtel gefüllt sind":
        "Si [Stossfuge:les] aussi sont entièrement remplis [Mörtel:de]",
    "Ob die Wand auf beiden Seiten verputzt ist":
        "Si [Wand:le] est revêtue [Verputz:de] des deux côtés",
    "Ob die Wand zwei Brandabschnitte trennt": "Si [Wand:le] sépare deux compartiments [Brand:de]",
    "Ob eine Querwand den linken Rand hält": "Si [Wand:un] transversale retient [Rand:le] gauche",
    "Ob eine Querwand den rechten Rand hält": "Si [Wand:un] transversale retient [Rand:le] droit",
    "Raumabschliessend": "Séparant",
    "Rechts": "Droite",
    "So dick sind die Steine der Sorte {sorte} meist, in mm":
        "Épaisseur usuelle [Mauerstein:des] de [Sorte:le] {sorte}, en mm",
    (
        "Stockwerksverschiebung und Randdehnung je Pfeiler, wo eine Kombination des Gebrauchs in "
        "der Wandebene schiebt"):
        (
            "[Verschiebung:Sg] relatif [Geschoss:de] et [Dehnung:sg] [Rand:du] pour chaque "
            "[Pfeiler:sg], là où une combinaison de service pousse dans le plan de [Wand:le]"),
    "Stossfugen": "[Stossfuge:Pl]",
    "Tragend": "Porteur",
    "Verputz": "[Verputz:Sg]",
    "Wie die Wand oben gehalten ist": "Comment [Wand:le] est retenue en tête",
    "Wie die Wand unten gehalten ist": "Comment [Wand:le] est retenue au pied",
    "Wie die Wand über ihre Dicke gemauert ist": "Comment [Wand:le] est maçonnée sur son épaisseur",
    "Wie lange die Wand einem Brand widerstehen muss, in Minuten – SIA 266:2015, Tabelle 10":
        (
            "Combien de temps [Wand:le] doit résister à [Brand:un], en minutes – SIA 266:2015, "
            "tableau 10"),
    "Wie streng Rissbreite und Verformungen begrenzt sind, SIA 266:2015, Tabelle 8":
        (
            "Sévérité de la limitation de [Rissbreite:le] et [Verformung:des], SIA 266:2015, "
            "tableau 8"),
    "Wo die Wand steht und wie eine Decke auf ihr liegt, SIA 266:2015, 5.1.3.4":
        "Où se trouve [Wand:le] et comment [Decke:un] repose sur elle, SIA 266:2015, 5.1.3.4",
    "Woraus die Wand gemauert ist": "En quoi [Wand:le] est maçonnée",
    "Zeichnen im Fenster mit «Wand».": "À dessiner dans la fenêtre avec « [Wand:Sg] ».",
    "an einem Knoten, etwa ein Träger; ebenso mit Ausmitte":
        "à [Knoten:un], par exemple [Träger:un] ; de même avec [Ausmitte:sg]",
    (
        "das Mauerwerk zwischen zwei Öffnungen und zwischen einer Öffnung und dem Ende der Wand – "
        "Öffnungen übereinander bilden zusammen eine Lücke"):
        (
            "[Mauerwerk:le] entre deux [Öffnung:pl] et entre [Öffnung:un] et l’extrémité de "
            "[Wand:le] – des [Öffnung:pl] superposées forment ensemble un seul vide"),
    "die Höhe einer Lage, Stein und Lagerfuge":
        "la hauteur d’une assise, [Mauerstein:sg] et [Lagerfuge:sg]",
    (
        "die Lasten gehören zu dem, der in der Leiste über der Zeichnung gewählt ist – wie sie zu "
        "den Pfeilern kommen, sagt die Herleitung"):
        (
            "[Last:les] appartiennent à celui choisi dans le bandeau au-dessus [Zeichnung:du] – "
            "comment elles parviennent [Pfeiler:aux], [Herleitung:le] le dit"),
    "die Wand in der Ansicht: x nach rechts, y nach oben, in m":
        "[Wand:le] en [Ansicht:sg] : x vers la droite, y vers le haut, en m",
    (
        "die einer Kombination des Gebrauchs, quasi-ständig – ist eine tragende Wand stark "
        "ausgenutzt, muss sie dicker sein"):
        (
            "celles d’une combinaison de service, quasi permanente – si [Wand:un] porteuse est "
            "fortement sollicitée, elle doit être plus épaisse"),
    "ein Pfeiler unter 1 m Breite muss zudem breit genug sein":
        "[Pfeiler:un] de moins de 1 m de largeur doit en outre être assez large",
    (
        "ein Standardmauerwerk der SIA 266 oder ein eigenes, etwa ein deklariertes – angelegt "
        "unter «Materialien»"):
        (
            "[Mauerwerk:un] standard de la SIA 266 ou une propre, par exemple une déclarée – créée"
            " sous « [Material:Pl] »"),
    (
        "eine Türe oder ein Fenster, ebenso ein Rechteck; über jeder liegt ein Sturz, so breit wie"
        " sie und auf jeder Seite um a länger"):
        (
            "une porte ou une fenêtre, également un rectangle ; au-dessus de chacune se trouve "
            "[Sturz:un], aussi large qu’elle et plus long de a de chaque côté"),
    "eine Wand, die ausser ihrem Eigengewicht Lasten trägt: das sagen ihre Lasten, kein Schalter":
        (
            "[Wand:un] qui porte des [Last:pl] en plus de son [Eigengewicht:sg] : ce sont ses "
            "[Last:pl] qui le disent, pas un interrupteur"),
    "frei oder gehalten – gehaltene Ränder tragen nur Querlast ab":
        "libres ou retenus – des [Rand:pl] retenus ne reprennent que [Querlast:le]",
    "gelenkig oder eingespannt": "articulé ou encastré",
    (
        "geprüft für eine tragende Wand – eine, die ausser ihrem Eigengewicht Lasten trägt –, "
        "strenger, wo eine Last sie in ihrer Ebene schiebt (SIA 266:2015, 5.1.3.1)"):
        (
            "vérifiée pour [Wand:un] porteuse – qui porte des [Last:pl] en plus de son "
            "[Eigengewicht:sg] –, plus sévère là où [Last:un] la pousse dans son plan (SIA "
            "266:2015, 5.1.3.1)"),
    (
        "gerechnet wird mit jeder Kombination der Art «Gebrauch», quasi-ständig – eine neue Wand "
        "hat «GZG quasi-ständig» mit g + 0.3 · q"):
        (
            "chaque combinaison du type « [Gebrauchstauglichkeit:Sg] » est calculée, quasi "
            "permanente – [Wand:un] nouvelle a « ELS quasi permanent » avec g + 0.3 · q"),
    (
        "ihr Umriss, ein Rechteck aus zwei Ecken – eine schräge Krone, etwa die eines Giebels, "
        "rechnet das Werkzeug noch nicht"):
        (
            "son contour, un rectangle défini par deux [Ecke:pl] – un couronnement incliné, par "
            "exemple celui d’un pignon, l’outil ne le calcule pas encore"),
    "in der Ansicht, x nach rechts, y nach oben, m":
        "en [Ansicht:sg], x vers la droite, y vers le haut, m",
    "je Pfeiler, wo die Lagerfuge unter der Last aufgeht":
        "pour chaque [Pfeiler:sg], là où [Lagerfuge:le] s’ouvre sous [Last:le]",
    (
        "jeder Pfeiler und jedes Sturzauflager in der Farbe seines Urteils, mit dem Erfüllungsgrad"
        " der ungünstigsten Kombination"):
        (
            "chaque [Pfeiler:sg] et chaque [Auflager:sg] [Sturz:de] dans la couleur de son "
            "verdict, avec [Erfüllungsgrad:le] de la combinaison la plus défavorable"),
    "keine Anforderung": "aucune exigence",
    "keine Kombination des Gebrauchs": "aucune combinaison de service",
    (
        "meist so dick, wie die Steine der Sorte sind; eine andere Dicke geht auch, ein grauer "
        "Hinweis sagt es"):
        (
            "le plus souvent aussi épaisse que [Mauerstein:les] de [Sorte:le] ; une autre "
            "épaisseur est possible, [Hinweis:un] gris le signale"),
    (
        "nur bei einer Aussenwand, auf der eine Decke teilweise liegt: wie tief diese einbindet "
        "(5.1.3.4)"):
        (
            "seulement pour [Wand:un] extérieure sur laquelle [Decke:un] repose en partie : "
            "[Einbindetiefe:sg] (5.1.3.4)"),
    "nur bei gelenkigem Fuss: so weit neben der Mitte der Wand steht die Normalkraft an ihm":
        (
            "seulement avec un pied articulé : distance [Normalkraft:du] au milieu de [Wand:le] en"
            " ce point"),
    (
        "quer zur Wand über ihre ganze Ansicht, angelegt unter «Querlasten» – im Bild Kreise auf "
        "der Wand: mit Punkt, wo sie zum Betrachter drückt, mit Kreuz, wo von ihm weg, beides im "
        "Wechsel beim Erdbeben; ihre Werte stehen unter der Wand"):
        (
            "perpendiculaire à [Wand:le] sur toute sa [Ansicht:sg], créée sous « [Querlast:Pl] » –"
            " sur l’image, des cercles sur [Wand:le] : avec un point là où elle pousse vers "
            "l’observateur, avec une croix là où elle s’en éloigne, les deux en alternance pour "
            "[Erdbeben:le] ; ses valeurs figurent sous [Wand:le]"),
    (
        "um wie viel die Stossfugen zweier Lagen längs der Wand versetzt sind, gemessen an der "
        "Länge der Steine (5.1.1.2); im Verband auch quer zur Wand (5.1.1.3)"):
        (
            "décalage [Stossfuge:des] de deux assises le long de [Wand:le], rapporté à la longueur"
            " [Mauerstein:des] (5.1.1.2) ; en appareil également perpendiculairement à [Wand:le] "
            "(5.1.1.3)"),
    "waagrecht von Punkt zu Punkt, etwa eine Decke; mit ihrer Ausmitte e quer zur Wand":
        (
            "horizontale de point à point, par exemple [Decke:un] ; avec son [Ausmitte:sg] e "
            "perpendiculaire à [Wand:le]"),
    (
        "wie lange die Wand einem Brand widerstehen muss, in Minuten – geprüft wird ihre Dicke "
        "nach SIA 266:2015, Tabelle 10"):
        (
            "combien de temps [Wand:le] doit résister à [Brand:un], en minutes – son épaisseur est"
            " vérifiée selon SIA 266:2015, tableau 10"),
    "Übliche Dicken, {sorte}": "Épaisseurs usuelles, {sorte}",
}
