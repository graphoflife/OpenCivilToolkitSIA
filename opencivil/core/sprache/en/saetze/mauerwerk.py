# Die Sätze aus opencivil/mauerwerk/, Sprache «en»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Bemessungswerte": "[Bemessungswert:Pl]",
    "Länge eines Steins": "Length of a [Mauerstein:sg]",
    "Längs der Wand": "Along the [Wand:sg]",
    "Masse": "Dimensions",
    "Mauerwerk «{befund.mauerwerk}»": "[Mauerwerk:Sg] “{befund.mauerwerk}”",
    "Meist so dick, wie die Steine der Sorte sind – eine andere Dicke geht auch.":
        "Usually as thick as the [Mauerstein:pl] of this type – another thickness also works.",
    "Menge": "Quantity",
    "Mindestdicke einer Schubwand": "Minimum thickness of a [Schubwand:sg]",
    "Mindestdicke einer tragenden Wand": "Minimum thickness of a loadbearing [Wand:sg]",
    "Mindestdicke im Brand": "Minimum thickness in [Brand:sg]",
    "Moment in der Wandebene {ende.wo}, Betrag":
        "In-plane [Moment:sg] of the [Wand:sg] {ende.wo}, magnitude",
    (
        "Murinox gibt es für Wände von {murinox_dicken:.0f} bis {murinox_dicken2:.0f} mm "
        "(Ancotech), nicht für t_w = {t:.0f} mm."):
        (
            "Murinox is available for [Wand:pl] from {murinox_dicken:.0f} to {murinox_dicken2:.0f}"
            " mm (Ancotech), not for t_w = {t:.0f} mm."),
    "Noch keine Wand – ihren Umriss mit dem Werkzeug «Wand» zeichnen.":
        "No [Wand:sg] yet – draw its outline with the “[Wand:Sg]” tool.",
    "Normalkraft am Fuss des Pfeilers": "[Normalkraft:Sg] at the base of the [Pfeiler:sg]",
    "Normalkraft {ende.wo} des Pfeilers": "[Normalkraft:Sg] {ende.wo} of the [Pfeiler:sg]",
    "Normalkraft {ende.wo} des Pfeilers, aus dem Lastabtrag":
        "[Normalkraft:Sg] {ende.wo} of the [Pfeiler:sg], from the [Last:sg] path",
    "Normalkraftniveau": "[Normalkraft:Sg] level",
    "Normalkraftniveau des Pfeilers": "[Normalkraft:Sg] level of the [Pfeiler:sg]",
    "Normalkraftwiderstand des Pfeilers": "[Normalkraftwiderstand:Sg] of the [Pfeiler:sg]",
    "Pfeiler": "[Pfeiler:Sg]",
    "Produkt": "Product",
    "Produkte": "Products",
    "Quelle": "Source",
    "Quer zur Wand": "Across the [Wand:sg]",
    "Quer zur Wand, im Verband": "Across the [Wand:sg], bonded",
    "Querkraft in der Wandebene, Betrag": "In-plane [Querkraft:sg] of the [Wand:sg], magnitude",
    "Querlast der Kombination, Betrag": "[Querlast:Sg] of the combination, magnitude",
    "Querlast der Kombination, {seite}": "[Querlast:Sg] of the combination, {seite}",
    "Querlast der Kombination, {seite} – die massgebende Richtung":
        "[Querlast:Sg] of the combination, {seite} – the governing direction",
    "Randdehnung": "[Dehnung:Sg] at the [Rand:sg]",
    "Randzugdehnung {ende.wo}": "Tensile [Dehnung:sg] at the [Rand:sg] {ende.wo}",
    "Rechnerische Rissbreite": "Calculated [Rissbreite:sg]",
    "Rissbreite": "[Rissbreite:Sg]",
    "Ränder": "[Rand:Pl]",
    "Schichthöhe": "Course height",
    "Schubwand": "[Schubwand:Sg]",
    (
        "Steht die Normalkraft quer zur Wand ausmittig, rechnet das Werkzeug den einfachen "
        "Nachweis der Gl. (13) mit der Dicke t_nom nach 4.3.3.1 statt mit Figur 9: der erweiterte "
        "Nachweis nach 4.3.2.3 legt der Strebe nur Druck zu – nach Vorgabe, nicht nachgeschlagen, "
        "auf der sicheren Seite."):
        (
            "If the [Normalkraft:sg] acts eccentrically across the [Wand:sg], the tool uses the "
            "simple [Nachweis:sg] of Eq. (13) with the thickness t_nom according to 4.3.3.1 "
            "instead of Figure 9: the extended [Nachweis:sg] according to 4.3.2.3 only adds "
            "compression to the [Druckstrebe:sg] – by default, not looked up, on the safe side."),
    "Steinlänge": "[Mauerstein:Sg] length",
    "Stockwerksverschiebung": "[Geschoss:Sg] drift",
    "Stockwerksverschiebung, Betrag": "[Geschoss:Sg] drift, magnitude",
    "Sturz": "[Sturz:Sg]",
    "Teilflächenpressung": "Partial area pressure",
    "Teilweise eingebunden": "Partially embedded",
    (
        "Tragend ist eine Wand, die ausser ihrem Eigengewicht Lasten trägt; als Stockwerkshöhe "
        "gilt die Höhe der Wand h_w – nach Vorgabe, nicht nachgeschlagen."):
        (
            "A [Wand:sg] is loadbearing if it carries [Last:pl] besides its [Eigengewicht:sg]; the"
            " height of the [Wand:sg] h_w is taken as the [Geschoss:sg] height – by default, not "
            "looked up."),
    "Tragende Wand": "Loadbearing [Wand:sg]",
    "Tragsicherheit": "[Tragsicherheit:Sg]",
    "Um wie viel die Stossfugen zweier Lagen längs der Wand versetzt sind.":
        "How far the [Stossfuge:pl] of two courses are offset along the [Wand:sg].",
    "Verbandmauerwerk": "Bonded [Mauerwerk:sg]",
    "Wandende": "[Wand:Sg] end",
    "Widerstand der Druckstrebe": "[Widerstand:Sg] of the [Druckstrebe:sg]",
    "Widerstand des Auflagers": "[Widerstand:Sg] of the [Auflager:sg]",
    "Widerstand des lotrechten Gewölbes": "[Widerstand:Sg] of the vertical [Gewölbe:sg]",
    "Widerstand gegen Gleiten": "[Widerstand:Sg] to [Gleiten:sg]",
    "Widerstand gegen Querlast": "[Widerstand:Sg] to [Querlast:sg]",
    "Wie lang ein Stein längs der Wand ist.": "How long a [Mauerstein:sg] is along the [Wand:sg].",
    "Wie tief die Decke von innen in die Wand greift.":
        "How deep the [Decke:sg] reaches into the [Wand:sg] from the inside.",
    "Wie weit sich die Steine zweier Lagen quer zur Wand überdecken.":
        "How far the [Mauerstein:pl] of two courses overlap across the [Wand:sg].",
    "Zeichen": "Symbol",
    "am Fuss": "at the base",
    "am Kopf": "at the top",
    "trägt Lasten": "carries [Last:pl]",
    "trägt ausser ihrem Eigengewicht nichts": "carries nothing but its [Eigengewicht:sg]",
    "zur Seite, von der aus man die Ansicht sieht":
        "towards the side from which the [Ansicht:sg] is viewed",
    "zur anderen Seite": "towards the other side",
    "{ANKER_JE_RAND} Stück": "{ANKER_JE_RAND} pieces",
    "{len_formate} Stück": "{len_formate} pieces",
    (
        "{o.name}: Das Sturzbrett liegt je Seite nur a = {o_a:.0f} mm auf; verlangt sind "
        "{auflager:.0f} mm (Handbuch, S. 21)."):
        (
            "{o.name}: The [Sturz:sg] board bears only a = {o_a:.0f} mm on each side; "
            "{auflager:.0f} mm are required (manual, p. 21)."),
    "{o.name}: Kein Sturzbrett ist {erforderlich:.2f} m lang – b + 2·a mit b = {b:.2f} m.":
        (
            "{o.name}: No [Sturz:sg] board is {erforderlich:.2f} m long – b + 2·a with b = {b:.2f}"
            " m."),
    "{o.name}: {L:.2f} m lang gibt es das Sturzbrett nur auf schriftliche Bestellung (AGZ).":
        "{o.name}: A [Sturz:sg] board {L:.2f} m long is only available on written order (AGZ).",
    (
        "{q.name}: in {wo} braucht das Mauerwerk ein erhöhtes Verformungsvermögen "
        "({REFERENZ_VERFORMUNG}) – das prüft das Werkzeug nicht."):
        (
            "{q.name}: in {wo} the [Mauerwerk:sg] needs an increased [Verformungsvermögen:sg] "
            "({REFERENZ_VERFORMUNG}) – the tool does not check this."),
    (
        "{q.name}: mit q = 2.5 muss das erhöhte Verformungsvermögen durch Versuche an Schubwänden "
        "nachgewiesen sein (SIA 266:2015, 4.7.2) – das prüft das Werkzeug nicht."):
        (
            "{q.name}: with q = 2.5 the increased [Verformungsvermögen:sg] must be proven by tests"
            " on [Schubwand:pl] (SIA 266:2015, 4.7.2) – the tool does not check this."),
    "{steine} sind meist {liste} mm dick – eine Wand von {t_mm:g} mm ist unüblich.":
        "{steine} are usually {liste} mm thick – a [Wand:sg] of {t_mm:g} mm is unusual.",
    (
        "Über den Sturzbrettern trägt das Mauerwerk mit: dort auch die Stossfugen voll vermörteln "
        "(SIA 266:2015, 5.3.4; Handbuch, S. 21) und die Bretter, bis die Übermauerung trägt, "
        "höchstens alle {UNTERSTELLEN:.2f} m unterstellen (Handbuch, S. 21)."):
        (
            "Above the [Sturz:sg] boards the [Mauerwerk:sg] contributes to carrying: there, also "
            "fill the [Stossfuge:pl] fully with [Mörtel:sg] (SIA 266:2015, 5.3.4; manual, p. 21) "
            "and prop the boards at most every {UNTERSTELLEN:.2f} m until the [Mauerwerk:sg] above"
            " carries (manual, p. 21)."),
    "Überbindemass": "Overlap",
    "Überbindemass quer": "Overlap across",
    "Überbindemass quer zur Wand": "Overlap across the [Wand:sg]",
    "ü": "ü",
    " und schliesst einen Raum ab": " and is separating",
    "Angaben zur Wand": "[Wand:Sg] data",
    (
        "Anker braucht ein Rand, der an eine schon stehende Wand oder Stütze stösst; ist er mit "
        "ihr im Verband gemauert, braucht es keine. Zulässig sind je Anker: {typen} – Lasten des "
        "Gebrauchs, kein Widerstand der Bemessung; die Anker sind nicht nachgewiesen."):
        (
            "Anchors are needed at [Rand:a] that abuts an existing [Wand:sg] or [Stütze:sg]; if it"
            " is bonded into it, none are needed. Permissible per anchor: {typen} – service "
            "[Last:pl], not [Bemessung:sg] [Widerstand:pl]; the anchors are not verified."),
    "Anschlussanker AM, AB oder AS": "Connection anchor AM, AB or AS",
    "Ausmitte am Fuss": "[Ausmitte:Sg] at the base",
    "Ausmitte der Normalkraft am Fuss": "[Ausmitte:Sg] of the [Normalkraft:sg] at the base",
    (
        "B_yd = E_xd · I_y wie in Gl. (8) und Figur 5, ohne den Faktor √(1 − N_x/(2 · A_x · f_xk))"
        " der Figur 3; die Normalkraft über die ganze Höhe so gross wie am Fuss; ein Gelenk, das "
        "sich bei e_z = 0.375 · t_w weiter drehen könnte, zählt nicht – nach Vorgabe, nicht "
        "nachgeschlagen, die beiden letzten auf der sicheren Seite."):
        (
            "B_yd = E_xd · I_y as in Eq. (8) and Figure 5, without the factor √(1 − N_x/(2 · A_x ·"
            " f_xk)) of Figure 3; the [Normalkraft:sg] over the full height as large as at the "
            "base; [Gelenk:a] that could rotate further at e_z = 0.375 · t_w does not count – by "
            "default, not looked up, the last two on the safe side."),
    "Bemessungswerte, für den Gebrauch die kennzeichnenden Moduln und φ":
        "[Bemessungswert:Pl], for [Gebrauchstauglichkeit:sg] the characteristic moduli and φ",
    "Betonsturz": "[Beton:Sg] [Sturz:sg]",
    "Breite des Pfeilers, Gl. (25)": "Width of the [Pfeiler:sg], Eq. (25)",
    (
        "Das Mauerwerk «{name}» hat {kurz} = {werte_kurz:g} N/mm² – {REFERENZ_MINDESTWERTE} "
        "verlangt mindestens {mindest:g} N/mm²."):
        (
            "The [Mauerwerk:sg] “{name}” has {kurz} = {werte_kurz:g} N/mm² – "
            "{REFERENZ_MINDESTWERTE} requires at least {mindest:g} N/mm²."),
    (
        "Das lotrechte Gewölbe rechnet über die ganze Höhe mit der Normalkraft in halber Höhe, "
        "N_m; ein Pfeiler bekommt die Querlast bis zur Mitte der Öffnungen neben ihm, am Ende der "
        "Wand bis zu diesem; das waagrechte Gewölbe ist ein Bogen mit drei Gelenken, an jedem über"
        " t_w/2 gedrückt, und zählt nur ohne Öffnungen; es gilt das stärkere Gewölbe, nicht beide "
        "zusammen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The vertical [Gewölbe:sg] uses the [Normalkraft:sg] at mid-height, N_m, over the full"
            " height; [Pfeiler:a] receives the [Querlast:sg] up to the middle of the [Öffnung:pl] "
            "beside it, and at the end of the [Wand:sg] up to the end itself; the horizontal "
            "[Gewölbe:sg] is an arch with three [Gelenk:pl], compressed over t_w/2 at each, and "
            "counts only without [Öffnung:pl]; the stronger [Gewölbe:sg] applies, not both "
            "together – by default, not looked up."),
    "Deckeneinbindung": "[Decke:Sg] embedment",
    "Der Rand endet frei.": "The [Rand:sg] is free.",
    (
        "Der Sturz ist so breit wie die Wand, und sein Auflager endet am Rand der Öffnung: die "
        "Fläche A_1 mit demselben Schwerpunkt ist A_0 selbst – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The [Sturz:sg] is as wide as the [Wand:sg], and its [Auflager:sg] ends at the "
            "[Rand:sg] of the [Öffnung:sg]: the area A_1 with the same [Schwerpunkt:sg] is A_0 "
            "itself – by default, not looked up."),
    "Der Sturz über {o.name} reicht in die Öffnung {x.name}.":
        "The [Sturz:sg] over {o.name} extends into the [Öffnung:sg] {x.name}.",
    "Der Sturz über {o.name} reicht über die Wand hinaus: {_wohin_wand_sturz}.":
        "The [Sturz:sg] over {o.name} extends beyond the [Wand:sg]: {_wohin_wand_sturz}.",
    (
        "Der Verputz zählt nicht, denn die Stossfugen sind nicht vollfugig (4.6.2.4): Tabelle 10 "
        "ohne Verputz."):
        (
            "The [Verputz:sg] does not count, because the [Stossfuge:pl] are not fully filled "
            "(4.6.2.4): Table 10 without [Verputz:sg]."),
    "Dicke der Wand": "Thickness of the [Wand:sg]",
    "Dicke der Wand, Gl. (24)": "Thickness of the [Wand:sg], Eq. (24)",
    (
        "Die Breite des Pfeilers gilt als l_w, seine Höhe bis zum starren Teil über den Öffnungen "
        "als h; die Verschiebung misst sich an der Höhe der Wand h_w – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "The width of the [Pfeiler:sg] is taken as l_w, its height up to the rigid part above "
            "the [Öffnung:pl] as h; the [Verschiebung:sg] is measured against the height of the "
            "[Wand:sg] h_w – by default, not looked up."),
    (
        "Die Breite des Pfeilers gilt als l_w. Gl. (23) nennt nur den Fuss, mit dem Moment M_z1 + "
        "V · h; am Kopf gilt sie mit M_z1 und der Normalkraft dort – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "The width of the [Pfeiler:sg] is taken as l_w. Eq. (23) covers only the base, with "
            "the [Moment:sg] M_z1 + V · h; at the top it is applied with M_z1 and the "
            "[Normalkraft:sg] there – by default, not looked up."),
    "Die Lagerfuge bleibt ganz gedrückt, kein Riss.":
        "The [Lagerfuge:sg] remains fully in compression, no [Riss:sg].",
    (
        "Die Lagerfugenbewehrung liegt in der Lagerfuge unter jeder Brüstung und reicht "
        "{UEBERSTAND:.1f} m beidseitig über die Öffnung hinaus, die Stäbe ohne Übergreifen gezählt"
        " – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The [Bewehrung:sg] of the [Lagerfuge:pl] lies in the [Lagerfuge:sg] below each "
            "parapet and extends {UEBERSTAND:.1f} m beyond the [Öffnung:sg] on both sides, the "
            "bars counted without lapping – by default, not looked up."),
    "Die Last {last.name} liegt in der Öffnung {o.name}.":
        "The [Last:sg] {last.name} lies in the [Öffnung:sg] {o.name}.",
    "Die Last {last.name} liegt nicht ganz auf der Wand.":
        "The [Last:sg] {last.name} does not lie entirely on the [Wand:sg].",
    (
        "Die Last {last.name} schiebt waagrecht tiefer als der obere Rand der Öffnung "
        "{hoechste.name} – das Werkzeug rechnet waagrechte Lasten nur über den Öffnungen, wo die "
        "Wand zusammenhält, etwa an der Decke."):
        (
            "The [Last:sg] {last.name} pushes horizontally below the top [Rand:sg] of the "
            "[Öffnung:sg] {hoechste.name} – the tool handles horizontal [Last:pl] only above the "
            "[Öffnung:pl], where the [Wand:sg] holds together, for example at the [Decke:sg]."),
    (
        "Die Lasten im Brand sind die einer Kombination des Gebrauchs: quasi-ständig, wie im Brand"
        " nach {REFERENZ_LASTEN}, ohne den Brand selbst. R_d ist der Widerstand bei "
        "Normaltemperatur, gerechnet wie im Nachweis der Normalkraft mit den Ausmitten dieser "
        "Kombination. Ein Pfeiler unter 1 m Breite gilt als Pfeiler nach 4.6.1.3 – Zeile R, auch "
        "in einer raumabschliessenden Wand –, und Gl. (25) und (26) gelten mit dem t_F, das nach "
        "4.6.2.2 gilt; ein verputzter Pfeiler gilt als allseitig verputzt – nach Vorgabe, nicht "
        "nachgeschlagen."):
        (
            "The [Last:pl] in [Brand:sg] are those of a service combination: quasi-permanent, as "
            "in [Brand:sg] according to {REFERENZ_LASTEN}, without the [Brand:sg] itself. R_d is "
            "the [Widerstand:sg] at normal temperature, computed as in the [Nachweis:sg] of the "
            "[Normalkraft:sg] with the [Ausmitte:pl] of this combination. [Pfeiler:A] less than 1 "
            "m wide counts as [Pfeiler:a] according to 4.6.1.3 – row R, even in a separating "
            "[Wand:sg] –, and Eq. (25) and (26) apply with the t_F that applies according to "
            "4.6.2.2; a plastered [Pfeiler:sg] is taken as plastered on all sides – by default, "
            "not looked up."),
    (
        "Die Normalkraft in halber Höhe gilt über die ganze Höhe; eine Drehung, die eine Decke der"
        " Wand aufzwingt, zählt nicht (4.4.1.2); über 0.375 · t_w, wo Figur 3 endet, lässt sich "
        "der Nachweis nicht führen – nach Vorgabe, nicht nachgeschlagen."):
        (
            "The [Normalkraft:sg] at mid-height applies over the full height; a [Verdrehung:sg] "
            "imposed on the [Wand:sg] by [Decke:a] does not count (4.4.1.2); beyond 0.375 · t_w, "
            "where Figure 3 ends, the [Nachweis:sg] cannot be carried out – by default, not looked"
            " up."),
    (
        "Die Stossfugen sind nicht ganz mit Mörtel gefüllt, etwa knirsch vermauert – f_yd der "
        "Tabelle 7."):
        (
            "The [Stossfuge:pl] are not completely filled with [Mörtel:sg], for example "
            "butt-jointed – f_yd from Table 7."),
    "Die Sturzbretter decken {gedeckt:.0f} der {t:.0f} mm der Wand.":
        "The [Sturz:sg] planks cover {gedeckt:.0f} of the {t:.0f} mm of the [Wand:sg].",
    "Die Stürze über {a.name} und {b.name} überschneiden sich.":
        "The [Sturz:pl] over {a.name} and {b.name} overlap.",
    "Die Wand ist nicht verputzt, oder der Verputz zählt nicht.":
        "The [Wand:sg] is not plastered, or the [Verputz:sg] does not count.",
    "Die Wand ist so dick, wie ein Stein breit oder lang ist.":
        "The [Wand:sg] is as thick as [Mauerstein:a] is wide or long.",
    (
        "Die Wand ist vor Regen und Frost weitgehend sicher, ein Riss schadet nichts und darf zu "
        "sehen sein"):
        (
            "The [Wand:sg] is largely protected from rain and frost, [Riss:a] does no harm and may"
            " be visible"),
    "Die Wand kann sich hier drehen, etwa unter einer Decke, die nur aufliegt.":
        "The [Wand:sg] can rotate here, for example below [Decke:a] that merely rests on it.",
    "Die Wand kann sich hier nicht drehen.": "The [Wand:sg] cannot rotate here.",
    "Die Wand steht im Gebäude – wie weit eine Decke in sie einbindet, regelt die Norm nicht.":
        (
            "The [Wand:sg] is inside the [Gebäude:sg] – how far [Decke:a] extends into it is not "
            "governed by the [Norm:sg]."),
    (
        "Die Wand steht in rauem Wetter, ein Riss zöge Schäden nach sich, oder er soll fürs Auge "
        "schmal bleiben"):
        (
            "The [Wand:sg] is exposed to harsh weather, [Riss:a] would lead to damage, or it "
            "should remain narrow for appearance"),
    "Die Wand trennt keine Brandabschnitte: im Brand muss sie nur tragen – R.":
        (
            "The [Wand:sg] does not separate [Brand:sg] compartments: in [Brand:sg] it only has to"
            " carry – R."),
    (
        "Die Wand trennt zwei Brandabschnitte: sie hält Flammen und Hitze zurück – EI, und trägt "
        "sie Lasten, REI."):
        (
            "The [Wand:sg] separates two [Brand:sg] compartments: it holds back flames and heat – "
            "EI, and if it carries [Last:pl], REI."),
    "Die Wand widersteht einem Brand {self.value} Minuten lang.":
        "The [Wand:sg] resists [Brand:a] for {self.value} minutes.",
    (
        "Die Wand {erste.name} {KEIN_RECHTECK} – eine schräge Krone, etwa die eines Giebels, "
        "rechnet das Werkzeug noch nicht."):
        (
            "The [Wand:sg] {erste.name} {KEIN_RECHTECK} – the tool cannot yet handle a sloping "
            "top, such as that of a gable."),
    (
        "Die Wand {tragend} und schliesst keinen Raum ab: für sie nennt Tabelle 10 keine Dicke – "
        "kein Nachweis."):
        (
            "The [Wand:sg] {tragend} and is not separating: Table 10 gives no thickness for it – "
            "no [Nachweis:sg]."),
    "Die Wand {tragend}{abschluss}: {b} {minuten} nach Tabelle 10.":
        "The [Wand:sg] {tragend}{abschluss}: {b} {minuten} according to Table 10.",
    (
        "Die gedrückte Länge gilt an Fuss und Kopf, je mit ihrem N_xd und M_z2d; es zählt die "
        "kürzere, mit N_xd am Fuss – nach Vorgabe, nicht nachgeschlagen, auf der sicheren Seite."):
        (
            "The compressed length is determined at the base and the top, each with its N_xd and "
            "M_z2d; the shorter one counts, with N_xd at the base – by default, not looked up, on "
            "the safe side."),
    "Die Öffnung {o.name} reicht über die Wand hinaus.":
        "The [Öffnung:sg] {o.name} extends beyond the [Wand:sg].",
    "Die Öffnung {o.name} {KEIN_RECHTECK}.": "The [Öffnung:sg] {o.name} {KEIN_RECHTECK}.",
    "Die Öffnungen {a.name} und {b.name} überschneiden sich.":
        "The [Öffnung:pl] {a.name} and {b.name} overlap.",
    "Druckstrebe {ende.wo}": "[Druckstrebe:Sg] {ende.wo}",
    (
        "Edelstahl, weil die Wand mit hoher Anforderung im Gebrauch als bewittert gilt – nach "
        "Vorgabe, nicht nachgeschlagen; dort rät SIA 266:2015, 5.2.2.2 zu nicht rostendem Stahl."):
        (
            "Stainless steel, because the [Wand:sg] with high requirements for "
            "[Gebrauchstauglichkeit:sg] is considered exposed to the weather – by default, not "
            "looked up; in that case SIA 266:2015, 5.2.2.2 recommends stainless steel."),
    "Ein Sturz aus Stahlbeton, an Ort gegossen oder versetzt.":
        "[Sturz:A] of [Stahlbeton:sg], cast in place or precast.",
    "Ein vorfabrizierter Sturz, etwa ein Sturzbrett mit Mauerwerk darüber.":
        "A prefabricated [Sturz:sg], for example a [Sturz:sg] plank with [Mauerwerk:sg] above.",
    "Einbindetiefe der Decke": "[Einbindetiefe:Sg] of the [Decke:sg]",
    "Eine Aussenwand: eine Decke liegt über ihre ganze Dicke auf, oder es liegt keine auf ihr.":
        "An external [Wand:sg]: [Decke:a] bears on its full thickness, or none rests on it.",
    (
        "Eine Last quer zur Wand, je m² Ansicht, etwa Wind – positiv zur Seite, von der aus man "
        "die Ansicht sieht."):
        (
            "[Last:A] transverse to the [Wand:sg], per m² of [Ansicht:sg], for example [Wind:sg] –"
            " positive towards the side from which the [Ansicht:sg] is seen."),
    (
        "Eine Querwand oder ein Pfeiler hält den Rand quer zur Wand: er trägt Querlast über ein "
        "waagrechtes Gewölbe ab."):
        (
            "A cross [Wand:sg] or [Pfeiler:a] holds the [Rand:sg] transversely to the [Wand:sg]: "
            "it carries [Querlast:sg] via a horizontal [Gewölbe:sg]."),
    "Eine Wand hat einen Umriss: {u.name} ist einer zu viel.":
        "[Wand:A] has one outline: {u.name} is one too many.",
    "Einheit": "[Einheit:Sg]",
    "Einsteinmauerwerk": "Single-wythe [Mauerwerk:sg]",
    "Endkriechwert": "Final [Kriechzahl:sg]",
    "Erfüllungsgrad {self.LANGNAME}": "[Erfüllungsgrad:Sg] {self.LANGNAME}",
    "Feuerwiderstand": "[Brand:Sg] [Widerstand:sg]",
    "Fläche des Pfeilers, Gl. (26)": "Area of the [Pfeiler:sg], Eq. (26)",
    (
        "Für t_w = {t:.0f} mm gibt es kein Sturzbrett: das schmalste ist {sturzbretter_breite:.0f}"
        " mm breit."):
        (
            "There is no [Sturz:sg] plank for t_w = {t:.0f} mm: the narrowest is "
            "{sturzbretter_breite:.0f} mm wide."),
    (
        "Für t_w = {t:.0f} mm ist Murfor zu breit: neben dem Stab braucht es je Seite "
        "{deckung:.0f} mm Mörtel (SIA 266:2015, 5.2.2.3)."):
        (
            "For t_w = {t:.0f} mm, Murfor is too wide: beside the bar, {deckung:.0f} mm of "
            "[Mörtel:sg] are needed on each side (SIA 266:2015, 5.2.2.3)."),
    "Ganz eingebunden": "Fully embedded",
    "Gebrauch": "[Gebrauchstauglichkeit:Sg]",
    "Gewicht": "Weight",
    "Gleiten": "[Gleiten:Sg]",
    "Gleiten {ende.wo}": "[Gleiten:Sg] {ende.wo}",
    "Grenze des Normalkraftniveaus": "Limit of the [Normalkraft:sg] level",
    "Grösste Randzugdehnung": "Maximum tensile [Dehnung:sg] at the extreme fibre",
    "Grösste Rissbreite": "Maximum [Rissbreite:sg]",
    "Grösste Stockwerksverschiebung": "Maximum [Verschiebung:sg] per [Geschoss:sg]",
    "Höhe des Gebäudes": "Height of the [Gebäude:sg]",
    "Im Allgemeinen.": "In general.",
    "Innenwand": "Internal [Wand:sg]",
    (
        "Je Rand {ANKER_JE_RAND} Anker, {ankerlaenge:.0f} mm lang, weil die Wand als ein Geschoss "
        "gilt – nach Vorgabe, nicht nachgeschlagen."):
        (
            "{ANKER_JE_RAND} anchors per [Rand:sg], {ankerlaenge:.0f} mm long, because the "
            "[Wand:sg] counts as one [Geschoss:sg] – by default, not looked up."),
    "Kein Feuerwiderstand gefordert – das Werkzeug prüft keinen.":
        "No [Brand:sg] [Widerstand:sg] required – the tool checks none.",
    "Kleinste Einbindetiefe der Decke": "Minimum [Einbindetiefe:sg] of the [Decke:sg]",
    "Kleinstes Überbindemass": "Minimum overlap",
    "Kleinstes Überbindemass quer zur Wand": "Minimum overlap transverse to the [Wand:sg]",
    "Konstruktion": "Detailing",
    "Kraft des Sturzauflagers": "Force at the [Sturz:sg] [Auflager:sg]",
    "Lager- und Stossfugen sind ganz mit Mörtel gefüllt – das grössere f_yd der Tabelle 7.":
        (
            "[Lagerfuge:Pl] and [Stossfuge:pl] are completely filled with [Mörtel:sg] – the larger"
            " f_yd from Table 7."),
    "Bauwerksklasse {klasse}": "[Bauwerksklasse:sg] {klasse}",
    "Bauwerksklasse {klasse} und Zone {zone}":
        "[Bauwerksklasse:sg] {klasse} and [Erdbebenzone:sg] {zone}",
    (
        "Am Kopf des Pfeilers {pf.name} drücken die Lasten nicht: unbewehrtes Mauerwerk trägt "
        "keinen Zug (SIA 266:2015, 4.1.2) – nicht erfüllt."):
        (
            "At the top of the [Pfeiler:sg] {pf.name} the [Last:pl] do not compress: unreinforced "
            "[Mauerwerk:sg] carries no tension (SIA 266:2015, 4.1.2) – not satisfied."),
    (
        "Auf beiden Seiten mindestens 10 mm mineralischer Verputz – er zählt im Brand nur, wo auch"
        " die Stossfugen vollfugig sind."):
        (
            "At least 10 mm of mineral [Verputz:sg] on both sides – in [Brand:sg] it counts only "
            "where the [Stossfuge:pl] are also fully filled."),
    "Breite, von der der Pfeiler Querlast bekommt":
        "Width from which the [Pfeiler:sg] receives [Querlast:sg]",
    (
        "Das Gebäude ist regelmässig nach SIA 261, und jede Wand erfüllt Gl. (27) – das Werkzeug "
        "prüft Gl. (27) an jedem Pfeiler."):
        (
            "The [Gebäude:sg] is regular according to SIA 261, and every [Wand:sg] satisfies Eq. "
            "(27) – the tool checks Eq. (27) at every [Pfeiler:sg]."),
    (
        "Die Ersatzkraft des Erdbebens quer zur Wand aus ihrem Eigengewicht, nach SIA 261:2020, "
        "Gl. (49) – in beiden Richtungen."):
        (
            "The seismic [Ersatzkraft:sg] transverse to the [Wand:sg] from its [Eigengewicht:sg], "
            "according to SIA 261:2020, Eq. (49) – in both directions."),
    (
        "Eine Aussenwand: die Decke liegt nur auf einem Teil ihrer Dicke, etwa hinter einer "
        "Dämmung am Rand – wie tief, sagt die Einbindetiefe a_D (5.1.3.4)."):
        (
            "An exterior [Wand:sg]: the [Decke:sg] rests on only part of its thickness, e.g. "
            "behind insulation at the [Rand:sg] – how deep is given by the [Einbindetiefe:sg] a_D "
            "(5.1.3.4)."),
    (
        "Mauerwerk mit erhöhtem Verformungsvermögen, durch Versuche nachgewiesen (4.7.2) – das "
        "prüft das Werkzeug nicht."):
        (
            "[Mauerwerk:Sg] with increased [Verformungsvermögen:sg], demonstrated by tests (4.7.2)"
            " – the tool does not check this."),
    (
        "Mit den Bemessungswerten der Lasten, etwa 1.35 · g + 1.5 · q: Normalkraft, Teilflächen, "
        "Schub, Querlast und Erdbeben."):
        (
            "With the [Bemessungswert:pl] of the [Last:pl], e.g. 1.35 · g + 1.5 · q: "
            "[Normalkraft:sg], partial areas, [Schub:sg], [Querlast:sg] and [Erdbeben:sg]."),
    (
        "Quasi-ständig, etwa g + 0.3 · q: Rissbreite, Stockwerksverschiebung und Randdehnung nach "
        "Tabelle 8, dazu die Lasten im Brand."):
        (
            "Quasi-permanent, e.g. g + 0.3 · q: [Rissbreite:sg], [Geschoss:sg] drift and [Rand:sg]"
            " [Dehnung:sg] according to Table 8, plus the [Last:pl] in [Brand:sg]."),
    (
        "Quer zur Wand, positiv zur Seite, von der aus man die Ansicht sieht – etwa wenn die Wand "
        "nicht mittig auf der Decke darunter steht."):
        (
            "Transverse to the [Wand:sg], positive towards the side from which the [Ansicht:sg] is"
            " viewed – e.g. when the [Wand:sg] does not stand centred on the [Decke:sg] below."),
    (
        "Wie hoch eine Lage ist, Stein und Lagerfuge: über sie summiert sich die Dehnung des "
        "gezogenen Randes zur Rissbreite."):
        (
            "How high one course is, [Mauerstein:sg] and [Lagerfuge:sg]: over it, the [Dehnung:sg]"
            " of the tensioned [Rand:sg] adds up to the [Rissbreite:sg]."),
    (
        "Über die Dicke liegen mehrere Steine, die sich quer und längs überlappen – alle "
        "Bemessungswerte der Tabelle 7 mal 0.85."):
        (
            "Several [Mauerstein:pl] lie across the thickness, overlapping transversely and "
            "longitudinally – all [Bemessungswert:pl] of Table 7 times 0.85."),
    "{wann}: r ≤ {r:.2f} mm, v ≤ {v:g} · h_w, ε ≤ {epsilon:.1f} ‰.":
        "{wann}: r ≤ {r:.2f} mm, v ≤ {v:g} · h_w, ε ≤ {epsilon:.1f} ‰.",
    "an Mauerwerk": "to [Mauerwerk:sg]",
    "an eine Betonwand, gedübelt": "to [Wand:a] of [Beton:sg], fixed with plugs",
    "an eine Betonwand, die Schiene einbetoniert": "to [Wand:a] of [Beton:sg], rail cast in",
    "{typ} {wo}, V = {v:.1f} kN, Z = {z:.1f} kN": "{typ} {wo}, V = {v:.1f} kN, Z = {z:.1f} kN",
    "Quellen: {quellen}.": "Sources: {quellen}.",
    "Mauerwerk: {name}": "[Mauerwerk:Sg]: {name}",
    ", Zeile {zeile}": ", row {zeile}",
    "Am Fuss des Pfeilers wirkt keine Normalkraft: E_d/R_d = 0.":
        "No [Normalkraft:sg] acts at the base of the [Pfeiler:sg]: E_d/R_d = 0.",
    "Am Kopf greifen keine Lasten an, nur das Eigengewicht, mittig: e_o = 0.":
        "No [Last:pl] act at the top, only the [Eigengewicht:sg], centrically: e_o = 0.",
    "Am Kopf ist der Pfeiler nicht gedrückt: dort trägt er nichts.":
        "At the top the [Pfeiler:sg] is not in compression: it carries nothing there.",
    (
        "Auf der Länge l_2 findet die Wand unter N_xd kein Gleichgewicht – siehe den Nachweis der "
        "Normalkraft: vereinfacht t_nom = 0.25 · t_w (4.3.3.1)."):
        (
            "Over the length l_2 the [Wand:sg] finds no [Gleichgewicht:sg] under N_xd – see the "
            "[Nachweis:sg] of the [Normalkraft:sg]: simplified t_nom = 0.25 · t_w (4.3.3.1)."),
    "Auflagerlänge des Sturzes": "[Auflager:Sg] length of the [Sturz:sg]",
    "Ausmitte am Fuss, Vorgabe der Wand":
        "[Ausmitte:Sg] at the base, as specified for the [Wand:sg]",
    "Ausmitte am Kopf": "[Ausmitte:Sg] at the top",
    "Ausmitte am Kopf – sie bleibt, wenn die Lasten wachsen":
        "[Ausmitte:Sg] at the top – it stays the same when the [Last:pl] increase",
    "Ausmitte der Wand unter Normalkraft und Querlast, w(x) nach Figur 3":
        (
            "[Ausmitte:Sg] of the [Wand:sg] under [Normalkraft:sg] and [Querlast:sg], w(x) "
            "according to Figure 3"),
    "Ausnutzungsgrad im Brand": "Utilisation ratio in [Brand:sg]",
    (
        "Bei k_N = {k} erreicht die Ausmitte {wo} mit {e_max:.0f} mm die Grenze nach Gl. (6) und "
        "Figur 4."):
        (
            "At k_N = {k} the [Ausmitte:sg] {wo} reaches the limit according to Eq. (6) and Figure"
            " 4 with {e_max:.0f} mm."),
    "Beide Enden": "Both ends",
    "Beiwert der Normalkraft nach Theorie 2. Ordnung":
        "[Normalkraft:Sg] coefficient according to second-order theory",
    "Beiwert der Normalkraft, gerechnet nach Theorie 2. Ordnung":
        "[Normalkraft:Sg] coefficient, calculated according to second-order theory",
    "Beiwert der Rissbreite": "[Rissbreite:Sg] coefficient",
    "Beiwert der Teilflächenpressung": "Coefficient for partially loaded areas",
    "Bemessungswert des Reibungsbeiwerts in den Lagerfugen, aus dem Mauerwerk":
        (
            "[Bemessungswert:Sg] of the friction coefficient in the [Lagerfuge:pl], from the "
            "[Mauerwerk:sg]"),
    "Bezugsbreite eines Pfeilers aus {befund.sorte}, allseitig verputzt":
        "Reference width of [Pfeiler:a] of {befund.sorte}, plastered on all sides",
    "Bezugsbreite eines Pfeilers aus {befund.sorte}, unverputzt":
        "Reference width of [Pfeiler:a] of {befund.sorte}, unplastered",
    "Bezugsbreite im Brand": "Reference width in [Brand:sg]",
    "Bezugswert der Knicklänge": "Reference value of the [Knicklänge:sg]",
    "Breite des Pfeilers": "Width of the [Pfeiler:sg]",
    (
        "Breite, von der der Pfeiler Querlast bekommt: von {links:.2f} m bis {rechts:.2f} m, bis "
        "zur Mitte der Öffnungen neben ihm, am Ende der Wand bis zu diesem"):
        (
            "Width from which the [Pfeiler:sg] receives [Querlast:sg]: from {links:.2f} m to "
            "{rechts:.2f} m, up to the middle of the [Öffnung:pl] next to it, at the end of the "
            "[Wand:sg] up to that end"),
    (
        "Das Erdbeben wirkt in beiden Richtungen. {richtungen}. Massgebend ist die erste, sie "
        "steht hier."):
        (
            "The [Erdbeben:sg] acts in both directions. {richtungen}. The first one governs and is"
            " shown here."),
    (
        "Das Moment in der Wandebene dehnt einen Rand des Pfeilers, die Normalkraft drückt ihn "
        "zusammen. Bleibt mehr Dehnung, als Tabelle 8 zulässt, reisst die Lagerfuge dort auf."):
        (
            "The in-plane [Moment:sg] stretches one [Rand:sg] of the [Pfeiler:sg], the "
            "[Normalkraft:sg] compresses it. If more [Dehnung:sg] remains than Table 8 permits, "
            "the [Lagerfuge:sg] opens there."),
    (
        "Den Lastabtrag in der Wand regelt die Norm nicht; so verteilt das Werkzeug die Lasten "
        "nach Vorgabe, nicht nachgeschlagen."):
        (
            "The [Norm:sg] does not govern the [Last:sg] path in the [Wand:sg]; this is how the "
            "tool distributes the [Last:pl], by default, not looked up."),
    "Der Kopf ist eingespannt: das Moment der Ausmitten der Lasten nimmt die Einspannung auf.":
        (
            "The top is fixed: the [Einspannung:sg] takes the [Moment:sg] of the [Ausmitte:pl] of "
            "the [Last:pl]."),
    (
        "Der Pfeiler trägt auch Schub, und die Normalkraft steht quer zur Wand ausmittig: statt "
        "Gl. (11) gilt Gl. (17), mit der gedrückten Länge l_2 statt l_w (4.3.3.1)."):
        (
            "The [Pfeiler:sg] also carries [Schub:sg], and the [Normalkraft:sg] acts eccentrically"
            " across the [Wand:sg]: Eq. (17) applies instead of Eq. (11), with the compressed "
            "length l_2 instead of l_w (4.3.3.1)."),
    (
        "Der Pfeiler {pf.name} ist {ende.wo} nicht gedrückt: ohne Normalkraft trägt unbewehrtes "
        "Mauerwerk keinen Schub (SIA 266:2015, 4.1.2) – nicht erfüllt."):
        (
            "The [Pfeiler:sg] {pf.name} is not in compression {ende.wo}: without [Normalkraft:sg],"
            " unreinforced [Mauerwerk:sg] carries no [Schub:sg] (SIA 266:2015, 4.1.2) – not "
            "satisfied."),
    "Der Rand bleibt an beiden Enden gedrückt, keine Zugdehnung.":
        "The [Rand:sg] remains in compression at both ends, no tensile [Dehnung:sg].",
    "Der Rand bleibt {ende.wo} gedrückt.": "The [Rand:sg] remains in compression {ende.wo}.",
    "Dicke, auf der die Strebe trägt": "Thickness over which the [Druckstrebe:sg] carries",
    "Die Ausmitte der verformten Wand, nirgends grösser":
        "The [Ausmitte:sg] of the deformed [Wand:sg], nowhere larger",
    (
        "Die Ausmitte liegt über 0.375 · t_w = {grenze:.0f} mm, wo Figur 3 endet: die Rissbreite "
        "lässt sich nicht rechnen."):
        (
            "The [Ausmitte:sg] exceeds 0.375 · t_w = {grenze:.0f} mm, where Figure 3 ends: the "
            "[Rissbreite:sg] cannot be calculated."),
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
            "The [Last:pl] go vertically downwards. What lies above [Pfeiler:a] is carried by it, "
            "together with its own weight. What lies above [Öffnung:a] is carried by its "
            "[Sturz:sg]: above one of its [Auflager:pl] entirely by that one, above the "
            "[Öffnung:sg] as a simple [Balken:sg] between the centres of the [Auflager:pl]. Its "
            "[Auflagerkraft:pl] go further down, into the [Pfeiler:sg] below or onto the next "
            "[Sturz:sg]. What lies below [Öffnung:a], such as a parapet, goes to the base beside "
            "the [Pfeiler:pl]. The [Ausmitte:sg] of [Last:a] acts at the top of the [Pfeiler:pl] "
            "carrying it; [Sturz:a] weighs like [Mauerwerk:sg]. The [Ausmitte:sg] at the top is "
            "that of the [Last:pl] alone: the [Eigengewicht:sg] is only added below."),
    "Die Lastfälle charakteristisch, die Kombinationen mit ihren Beiwerten.":
        "The [Lastfall:pl] characteristic, the combinations with their factors.",
    (
        "Die Querkraft geht mit der Normalkraft als geneigte Druckstrebe durch den Pfeiler. "
        "Geneigt trägt Mauerwerk nur f_yd (Figur 7), und an seinen Enden nur auf der gedrückten "
        "Länge l_2, wo die Resultierende hinkommt. Darum vergleicht der Nachweis Normalkräfte: je "
        "schräger die Strebe, desto weniger Normalkraft trägt sie."):
        (
            "The [Querkraft:sg] passes through the [Pfeiler:sg] together with the [Normalkraft:sg]"
            " as an inclined [Druckstrebe:sg]. When inclined, [Mauerwerk:sg] carries only f_yd "
            "(Figure 7), and at its ends only over the compressed length l_2 where the resultant "
            "arrives. The [Nachweis:sg] therefore compares [Normalkraft:pl]: the more inclined the"
            " [Druckstrebe:sg], the less [Normalkraft:sg] it carries."),
    (
        "Die Querlast p = {p_q:.2f} kN/m² auf der Breite b_q = {b_q:.2f} m, von der der Pfeiler "
        "sie bekommt, gibt in halber Höhe die Ausmitte p · b_q · h_w²/(8 · N_m) = {e_1:.1f} mm "
        "nach Theorie 1. Ordnung; die Rechnung nimmt sie in die verformte Wand mit (4.4.4)."):
        (
            "The [Querlast:sg] p = {p_q:.2f} kN/m² over the width b_q = {b_q:.2f} m from which the"
            " [Pfeiler:sg] receives it gives at mid-height the [Ausmitte:sg] p · b_q · h_w²/(8 · "
            "N_m) = {e_1:.1f} mm according to first-order theory; the [Berechnung:sg] includes it "
            "in the deformed [Wand:sg] (4.4.4)."),
    (
        "Die Steine zweier Lagen müssen sich überdecken, damit die Stossfugen nicht übereinander "
        "liegen und die Wand als Ganzes trägt: längs der Wand um einen Teil der Länge eines "
        "Steins, im Verband auch quer zur Wand."):
        (
            "The [Mauerstein:pl] of two courses must overlap so that the [Stossfuge:pl] do not lie"
            " above one another and the [Wand:sg] acts as a whole: along the [Wand:sg] by part of "
            "the length of [Mauerstein:a], in bonded [Mauerwerk:sg] also across the [Wand:sg]."),
    (
        "Die Stossfugen sind nicht vollfugig vermauert: ein waagrechtes Gewölbe ginge durch sie "
        "({REFERENZ_VOLLFUGIG}) und zählt nicht."):
        (
            "The [Stossfuge:pl] are not fully filled: a horizontal [Gewölbe:sg] would pass through"
            " them ({REFERENZ_VOLLFUGIG}) and does not count."),
    "Die Wand hat Öffnungen: das waagrechte Gewölbe zählt nur ohne – nach Vorgabe.":
        (
            "The [Wand:sg] has [Öffnung:pl]: the horizontal [Gewölbe:sg] only counts without them "
            "– by default."),
    "Die Wand ist nicht links und rechts gehalten: kein waagrechtes Gewölbe.":
        "The [Wand:sg] is not held on the left and right: no horizontal [Gewölbe:sg].",
    "Die Wand rechnet nicht: {erste.text}": "The [Wand:sg] does not calculate: {erste.text}",
    (
        "Die Wand schwingt so wie das Gebäude, T_a = T_1: dann ist die Klammer der Gl. (49) am "
        "grössten, und ihre untere Grenze gilt nie – nach Vorgabe, nicht nachgeschlagen, auch für "
        "eine tragende Wand. Die Kraft wirkt in beiden Richtungen."):
        (
            "The [Wand:sg] vibrates like the [Gebäude:sg], T_a = T_1: then the bracket of Eq. (49)"
            " is largest, and its lower limit never applies – by default, not looked up, also for "
            "a loadbearing [Wand:sg]. The force acts in both directions."),
    "Die Wand trägt ausser ihrem Eigengewicht Lasten":
        "The [Wand:sg] carries [Last:pl] besides its [Eigengewicht:sg]",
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
            "The [Wand:sg] takes the horizontal [Last:pl] as [Scheibe:a]. Above the [Öffnung:pl] "
            "it is rigid – [Sturz:pl], [Mauerwerk:sg] and [Decke:sg] –, and the [Last:pl] act "
            "there. Each [Pfeiler:sg] is fixed at the base of the [Wand:sg] and connected at the "
            "top to the rigid part, at the upper [Rand:sg] of the highest [Öffnung:sg] next to it;"
            " parapets do not count. It acts uncracked, with E_xd · I in [Biegung:sg], G_d · A / "
            "1.2 in [Schub:sg] and E_xd · A axially. If there is only one [Pfeiler:sg], it is "
            "[Kragarm:a]; with several, the [Wand:sg] overturns and the [Pfeiler:pl] also receive "
            "[Normalkraft:pl] – they are already included in the [Normalkraft:sg] at the base. The"
            " vertical [Last:pl] do not always stand above the centre of the [Pfeiler:pl] carrying"
            " them; their [Moment:sg] M_v about these centres is balanced by the rigid part, which"
            " distributes it to the [Pfeiler:pl] according to their [Biegesteifigkeit:sg], "
            "proportional to b³, at base and top. At the top the [Moment:sg] is that at the base "
            "minus V · h_P. The [Normalkraft:sg] at the top is what enters the [Pfeiler:sg] from "
            "above: its own weight is only added below, as is what the [Sturz:sg] of a lower "
            "[Öffnung:sg] transfers."),
    "Druckfestigkeit der Wand": "[Druckfestigkeit:Sg] of the [Wand:sg]",
    "Druckfestigkeit der Wand parallel zu den Lagerfugen":
        "[Druckfestigkeit:Sg] of the [Wand:sg] parallel to the [Lagerfuge:pl]",
    (
        "Durchbiegung der Wand als waagrechter Streifen zwischen den Rändern, elastisch und "
        "ungerissen, mit E_xd"):
        (
            "[Durchbiegung:Sg] of the [Wand:sg] as a horizontal strip between the [Rand:pl], "
            "elastic and uncracked, with E_xd"),
    "Durchbiegung des waagrechten Streifens": "[Durchbiegung:Sg] of the horizontal strip",
    "E_d/R_d < {AUSNUTZUNG}: t_F gilt, wie es in der Tabelle steht.":
        "E_d/R_d < {AUSNUTZUNG}: t_F applies as given in the table.",
    (
        "E_d/R_d lässt sich nicht bestimmen – {aus.begruendung} Das Werkzeug nimmt an, der Grad "
        "liege nicht unter {AUSNUTZUNG}."):
        (
            "E_d/R_d cannot be determined – {aus.begruendung} The tool assumes the ratio is not "
            "below {AUSNUTZUNG}."),
    "E_d/R_d ≥ {AUSNUTZUNG} und keine höhere Klasse: t_F + 25 mm.":
        "E_d/R_d ≥ {AUSNUTZUNG} and no higher class: t_F + 25 mm.",
    "E_d/R_d ≥ {AUSNUTZUNG}: die nächsthöhere Klasse oder 25 mm mehr – das Kleinere genügt":
        "E_d/R_d ≥ {AUSNUTZUNG}: the next higher class or 25 mm more – the smaller suffices",
    "Eigengewicht der Wand je m² Ansicht":
        "[Eigengewicht:Sg] of the [Wand:sg] per m² of [Ansicht:sg]",
    "Eigengewicht der Wand je m² Ansicht, aus der Dichte ihres Mauerwerks":
        (
            "[Eigengewicht:Sg] of the [Wand:sg] per m² of [Ansicht:sg], from the density of its "
            "[Mauerwerk:sg]"),
    (
        "Ein Sturz liegt an seinen Enden auf dem Mauerwerk auf und drückt es dort auf der Fläche "
        "A_0 = a · t_w. Liegt die Fläche mitten in einer grösseren, verteilt sich der Druck, und "
        "das Mauerwerk trägt mehr; am Rand der Öffnung kann er das nicht."):
        (
            "[Sturz:A] rests at its ends on the [Mauerwerk:sg] and presses on it there over the "
            "area A_0 = a · t_w. If the area lies within a larger one, the pressure spreads and "
            "the [Mauerwerk:sg] carries more; at the [Rand:sg] of the [Öffnung:sg] it cannot "
            "spread."),
    (
        "Ein eingespannter Rand dreht sich nicht: dort ist w' = 0, und seine Ausmitte folgt aus "
        "dem Gleichgewicht. Die Wand ist in {knicken.TEILE} gleiche Stücke geteilt; die "
        "Normalkraft wächst in Schritten, die Ausmitten der Lasten bleiben, bis die Wand kein "
        "Gleichgewicht mehr findet oder ihre Ausmitte die Grenze erreicht."):
        (
            "A fixed [Rand:sg] does not rotate: there w' = 0, and its [Ausmitte:sg] follows from "
            "[Gleichgewicht:sg]. The [Wand:sg] is divided into {knicken.TEILE} equal pieces; the "
            "[Normalkraft:sg] increases in steps while the [Ausmitte:pl] of the [Last:pl] stay the"
            " same, until the [Wand:sg] no longer finds [Gleichgewicht:sg] or its [Ausmitte:sg] "
            "reaches the limit."),
    "Eine Last schiebt die Wand in ihrer Ebene: eine Schubwand":
        "[Last:A] pushes the [Wand:sg] in its plane: [Schubwand:a]",
    (
        "Eine Querlast wirkt gleichmässig über die ganze Wand, je m² Ansicht. Die von Hand ist "
        "positiv zur Seite, von der aus man die Ansicht sieht; die des Erdbebens wirkt in beiden "
        "Richtungen und steht als Betrag da. Was sie bewirkt, sagt der Nachweis «Querlast»."):
        (
            "[Querlast:A] acts uniformly over the whole [Wand:sg], per m² of [Ansicht:sg]. The "
            "manual one is positive towards the side from which the [Ansicht:sg] is seen; that of "
            "the [Erdbeben:sg] acts in both directions and is given as a magnitude. Its effect is "
            "shown by the “[Querlast:Sg]” [Nachweis:sg]."),
    (
        "Eine Wand aus unbewehrtem Mauerwerk nach SIA 266:2015, gezeichnet in der Ansicht. "
        "Kohäsion und Zugfestigkeit des Mauerwerks zählen nicht (4.1.2), und quer zu ihrer Ebene "
        "ist die Wand gehalten (4.1.4). Die Zeichen der Norm: x steht senkrecht zu den Lagerfugen,"
        " also lotrecht, y längs der Wand (Figur 1)."):
        (
            "[Wand:A] of unreinforced [Mauerwerk:sg] according to SIA 266:2015, drawn in "
            "[Ansicht:sg]. [Kohäsion:Sg] and [Zugfestigkeit:sg] of the [Mauerwerk:sg] do not count"
            " (4.1.2), and the [Wand:sg] is held perpendicular to its plane (4.1.4). The symbols "
            "of the [Norm:sg]: x is perpendicular to the [Lagerfuge:pl], i.e. vertical, y along "
            "the [Wand:sg] (Figure 1)."),
    (
        "Eine tragende Wand aus Mauerwerk braucht eine kleinste Dicke, absolut und im Verhältnis "
        "zur Höhe des Stockwerks; eine, die Schub in ihrer Ebene trägt, eine grössere."):
        (
            "A loadbearing [Wand:sg] of [Mauerwerk:sg] needs a minimum thickness, absolute and "
            "relative to the height of the [Geschoss:sg]; one carrying [Schub:sg] in its plane "
            "needs a larger one."),
    "Elastizitätsmodul der Wand": "[Elastizitätsmodul:Sg] of the [Wand:sg]",
    "Erdbeben quer zur Wand – {q.name}": "[Erdbeben:Sg] perpendicular to the [Wand:sg] – {q.name}",
    "Ersatzkraft des Erdbebens je m² Wand":
        "[Ersatzkraft:Sg] of the [Erdbeben:sg] per m² of [Wand:sg]",
    "Ersatzkraft des Erdbebens je m² Wand, mit T_a = T_1":
        "[Ersatzkraft:Sg] of the [Erdbeben:sg] per m² of [Wand:sg], with T_a = T_1",
    "Es trägt das stärkere der beiden Gewölbe": "The stronger of the two [Gewölbe:pl] carries",
    "Es zählt die kürzere gedrückte Länge, die {ende.wo}.":
        "The shorter compressed length counts, the one {ende.wo}.",
    "Fläche des Auflagers": "Area of the [Auflager:sg]",
    "Fläche des Pfeilers": "Area of the [Pfeiler:sg]",
    "Fläche mit demselben Schwerpunkt": "Area with the same [Schwerpunkt:sg]",
    "Fläche mit demselben Schwerpunkt: am Rand der Öffnung A_0 selbst":
        "Area with the same [Schwerpunkt:sg]: at the [Rand:sg] of the [Öffnung:sg], A_0 itself",
    (
        "Für Verbandmauerwerk gelten alle Werte der Tabelle 7 mal {faktor} ({REFERENZ_VERBAND}); "
        "μ_d bleibt."):
        (
            "For bonded [Mauerwerk:sg], all values of Table 7 are multiplied by {faktor} "
            "({REFERENZ_VERBAND}); μ_d stays."),
    "Für den Gebrauch ebenso E_xk und G_k – nach Vorgabe, nicht nachgeschlagen; φ bleibt.":
        (
            "For [Gebrauchstauglichkeit:sg] likewise E_xk and G_k – by default, not looked up; φ "
            "stays."),
    "Gedrückte Länge am Kopf": "Compressed length at the top",
    "Gedrückte Länge {ende.wo}": "Compressed length {ende.wo}",
    (
        "Gefordert: {klasse}, nach der Zeile «{bauteil}» ({REFERENZ_BAUTEILE}). Mauerwerk "
        "{befund.mauerwerk}{wo}, {verputz}."):
        (
            "Required: {klasse}, according to the row “{bauteil}” ({REFERENZ_BAUTEILE}). "
            "[Mauerwerk:Sg] {befund.mauerwerk}{wo}, {verputz}."),
    (
        "Geprüft wird am Fuss und am Kopf des Pfeilers, je mit ihrer Normalkraft und ihrem Moment:"
        " am Kopf fehlt der Normalkraft das Gewicht des Pfeilers, und im Rahmen mit dem starren "
        "Teil über den Öffnungen ist das Moment dort oft fast so gross wie am Fuss. Das strengere "
        "Ende urteilt."):
        (
            "The check is made at the base and at the top of the [Pfeiler:sg], each with its own "
            "[Normalkraft:sg] and [Moment:sg]: at the top the [Normalkraft:sg] lacks the weight of"
            " the [Pfeiler:sg], and in the [Rahmen:sg] with the rigid part above the [Öffnung:pl] "
            "the [Moment:sg] there is often almost as large as at the base. The more severe end "
            "decides."),
    (
        "Gerechnet wird immer nach Theorie 2. Ordnung, wie bei der Normalkraft: Gl. (19) und (20) "
        "erlaubten sonst, ihre Effekte zu vernachlässigen – so liegt die Rechnung auf der sicheren"
        " Seite. Dass Kopf, Fuss und gehaltene Ränder die Kräfte der Gewölbe aufnehmen und "
        "weiterleiten (4.3.4.5), prüft das Werkzeug nicht."):
        (
            "The [Berechnung:sg] always uses second-order theory, as for the [Normalkraft:sg]: Eq."
            " (19) and (20) would otherwise allow its effects to be neglected – this keeps the "
            "[Berechnung:sg] on the safe side. The tool does not check that the top, the base and "
            "held [Rand:pl] take up and transmit the forces of the [Gewölbe:pl] (4.3.4.5)."),
    "Gleichgewicht der verformten Wand: Ausmitte der Last und Auslenkung w":
        (
            "[Gleichgewicht:Sg] of the deformed [Wand:sg]: [Ausmitte:sg] of the [Last:sg] and "
            "lateral [Verschiebung:sg] w"),
    (
        "Grösste Ausmitte der verformten Wand unter N_xd, auf der Länge l_2 nach Theorie 2. "
        "Ordnung gerechnet"):
        (
            "Largest [Ausmitte:sg] of the deformed [Wand:sg] under N_xd, calculated over the "
            "length l_2 according to second-order theory"),
    "Grösste Ausmitte der verformten Wand, {wo}, nach Theorie 2. Ordnung":
        "Largest [Ausmitte:sg] of the deformed [Wand:sg], {wo}, according to second-order theory",
    "Grösste Ausmitte quer zur Wand unter N_xd":
        "Largest [Ausmitte:sg] across the [Wand:sg] under N_xd",
    "Grösste Ausmitte, Betrag": "Largest [Ausmitte:sg], magnitude",
    (
        "Grösste Querlast, die das lotrechte Gewölbe unter N_m trägt, nach Theorie 2. Ordnung "
        "gerechnet"):
        (
            "Largest [Querlast:sg] that the vertical [Gewölbe:sg] carries under N_m, calculated "
            "according to second-order theory"),
    "Grösste Stockwerksverschiebung, {anteil:g} · h_w mit h_w = {r.hoehe:.2f} m":
        "Largest [Geschoss:sg] drift, {anteil:g} · h_w with h_w = {r.hoehe:.2f} m",
    "Höhe der Wand": "Height of the [Wand:sg]",
    "Höhe der Wand über dem Fundament": "Height of the [Wand:sg] above the [Fundament:sg]",
    "Höhe des Pfeilers": "Height of the [Pfeiler:sg]",
    "Höhe des Pfeilers bis zum starren Teil über den Öffnungen":
        "Height of the [Pfeiler:sg] up to the rigid part above the [Öffnung:pl]",
    (
        "Ihr Widerstand, gerechnet wie im Nachweis der Normalkraft, mit den Ausmitten dieser "
        "Kombination"):
        (
            "Its [Widerstand:sg], calculated as in the [Nachweis:sg] of the [Normalkraft:sg], with"
            " the [Ausmitte:pl] of this combination"),
    (
        "Im Brand erwärmt sich die Wand von einer Seite oder von beiden. Wie dick sie sein muss, "
        "damit sie die geforderte Zeit trägt oder Flammen und Hitze zurückhält, nennt Tabelle 10 "
        "je Art der Steine, mit und ohne Verputz."):
        (
            "In a [Brand:sg] the [Wand:sg] heats up from one side or from both. How thick it must "
            "be to carry for the required time or to hold back flames and heat is given in Table "
            "10 for each type of [Mauerstein:sg], with and without [Verputz:sg]."),
    "In der Ebene der Wand": "In the plane of the [Wand:sg]",
    "Kleinste Dicke einer tragenden Wand": "Minimum thickness of a loadbearing [Wand:sg]",
    "Kleinstes Überbindemass längs der Wand": "Minimum overlap along the [Wand:sg]",
    "Kleinstes Überbindemass quer zur Wand, im Verband":
        "Minimum overlap across the [Wand:sg], bonded",
    (
        "Kopf {w.kopf.beschriftung}, Fuss {w.fuss.beschriftung}; links {w.links.beschriftung}, "
        "rechts {w.rechts.beschriftung}."):
        (
            "Top {w.kopf.beschriftung}, base {w.fuss.beschriftung}; left {w.links.beschriftung}, "
            "right {w.rechts.beschriftung}."),
    "Kraft des Sturzauflagers, aus dem Lastabtrag":
        "Force at the [Auflager:sg] of the [Sturz:sg], from the [Last:sg] path",
    "Kräfte der Sturzauflager, in kN": "Forces at the [Auflager:pl] of the [Sturz:pl], in kN",
    "Krümmung der Wand unter der Ausmitte e_z, bis e_z = 0.375 · t_w":
        "[Krümmung:Sg] of the [Wand:sg] under the [Ausmitte:sg] e_z, up to e_z = 0.375 · t_w",
    (
        "L/t_w = {schlankheit:.2f} > 15: Gl. (19) gilt nicht, das waagrechte Gewölbe zählt nicht –"
        " nach Vorgabe, nicht nachgeschlagen."):
        (
            "L/t_w = {schlankheit:.2f} > 15: Eq. (19) does not apply, the horizontal [Gewölbe:sg] "
            "does not count – by default, not looked up."),
    (
        "L/t_w = {schlankheit:.2f} ≤ 15 ({REFERENZ_GL_19}) und w_d ≤ 0.002 · L = {grenze:.2f} mm: "
        "die Effekte 2. Ordnung bleiben weg (4.3.4.1)."):
        (
            "L/t_w = {schlankheit:.2f} ≤ 15 ({REFERENZ_GL_19}) and w_d ≤ 0.002 · L = {grenze:.2f} "
            "mm: second-order effects are neglected (4.3.4.1)."),
    "Lastabtrag": "[Last:Sg] path",
    (
        "Liegt eine Decke nur auf einem Teil einer Aussenwand, etwa hinter einer Dämmung am Rand, "
        "drückt sie die Wand ausmittig. Eine dünne Aussenwand muss die Decke darum über ihre ganze"
        " Dicke tragen, eine dickere genügend tief."):
        (
            "If [Decke:a] rests on only part of an external [Wand:sg], for instance behind "
            "insulation at the [Rand:sg], it presses on the [Wand:sg] eccentrically. A thin "
            "external [Wand:sg] must therefore carry the [Decke:sg] over its full thickness, a "
            "thicker one to a sufficient depth."),
    "MURINOX für {t:.0f} mm, Edelstahl": "MURINOX for {t:.0f} mm, stainless steel",
    "Massgebend ist «{b.titel}».": "“{b.titel}” governs.",
    "Mauerwerkswand": "[Mauerwerk:Sg] [Wand:sg]",
    "Mindestbreite des Pfeilers im Brand": "Minimum width of the [Pfeiler:sg] in [Brand:sg]",
    "Mindestdicke der nächsthöheren Klasse": "Minimum thickness of the next higher class",
    "Mindestdicke für {zeile} {minuten}, Zeile {tabellenzeile}, {verputz}":
        "Minimum thickness for {zeile} {minuten}, row {tabellenzeile}, {verputz}",
    "Mindestdicke für {zeile} {naechste}, die nächsthöhere Klasse":
        "Minimum thickness for {zeile} {naechste}, the next higher class",
    "Mindestdicke im Brand, ausgenutzt": "Minimum thickness in [Brand:sg], highly utilised",
    "Mindestfläche des Pfeilers im Brand": "Minimum area of the [Pfeiler:sg] in [Brand:sg]",
    "Moment der Ausmitten am Kopf": "[Moment:Sg] of the [Ausmitte:pl] at the top",
    "Moment der Ausmitten am Kopf der Pfeiler, in kNm":
        "[Moment:Sg] of the [Ausmitte:pl] at the top of the [Pfeiler:pl], in kNm",
    "Moment der Ausmitten der Lasten am Kopf, aus dem Lastabtrag":
        "[Moment:Sg] of the [Ausmitte:pl] of the [Last:pl] at the top, from the [Last:sg] path",
    (
        "Moment der lotrechten Lasten um die Mitten der Pfeiler, die sie tragen, positiv, wenn sie"
        " rechts davon stehen, in kNm"):
        (
            "[Moment:Sg] of the vertical [Last:pl] about the centres of the [Pfeiler:pl] carrying "
            "them, positive if they are to the right of them, in kNm"),
    (
        "Moment in der Wandebene am Fuss der Pfeiler, positiv, wenn es die Resultierende nach "
        "rechts schiebt, in kNm"):
        (
            "In-plane [Moment:sg] at the base of the [Pfeiler:pl], positive if it shifts the "
            "resultant to the right, in kNm"),
    "Moment in der Wandebene am Kopf der Pfeiler, ebenso gezählt, in kNm":
        "In-plane [Moment:sg] at the top of the [Pfeiler:pl], same sign convention, in kNm",
    "Moment in der Wandebene am Kopf des Pfeilers":
        "In-plane [Moment:sg] at the top of the [Pfeiler:sg]",
    (
        "Moment in der Wandebene am Kopf des Pfeilers, M_z − V · h, aus der Scheibe – positiv, "
        "wenn es die Resultierende nach rechts schiebt"):
        (
            "In-plane [Moment:sg] at the top of the [Pfeiler:sg], M_z − V · h, from the "
            "[Scheibe:sg] – positive if it shifts the resultant to the right"),
    "Moment in der Wandebene {ende.wo} des Pfeilers, M_z1 + V · h, aus der Scheibe – sein Betrag":
        (
            "In-plane [Moment:sg] {ende.wo} of the [Pfeiler:sg], M_z1 + V · h, from the "
            "[Scheibe:sg] – its magnitude"),
    "Moment in der Wandebene {ende.wo} des Pfeilers, M_z1, aus der Scheibe – sein Betrag":
        (
            "In-plane [Moment:sg] {ende.wo} of the [Pfeiler:sg], M_z1, from the [Scheibe:sg] – its"
            " magnitude"),
    "Moment in der Wandebene {ende.wo} des Pfeilers, aus dem Lastabtrag – sein Betrag":
        (
            "In-plane [Moment:sg] {ende.wo} of the [Pfeiler:sg], from the [Last:sg] path – its "
            "magnitude"),
    "Neigung der Druckstrebe": "Inclination of the [Druckstrebe:sg]",
    "Neigung der Druckstrebe gegen die Lotrechte, in Grad":
        "Inclination of the [Druckstrebe:sg] from the vertical, in degrees",
    (
        "Noch keine Kombination des Gebrauchs – Rissbreite und Verformungen bleiben ungeprüft. "
        "Unter «Lastkombinationen» bei einer die Art «Gebrauch» wählen."):
        (
            "No [Gebrauchstauglichkeit:sg] combination yet – [Rissbreite:sg] and [Verformung:pl] "
            "remain unchecked. Under “[Lastkombination:Pl]”, choose the type "
            "“[Gebrauchstauglichkeit:Sg]” for one of them."),
    (
        "Noch keine Kombination des Gebrauchs – sie gibt die Lasten im Brand. Unter "
        "«Lastkombinationen» bei einer die Art «Gebrauch» wählen."):
        (
            "No [Gebrauchstauglichkeit:sg] combination yet – it provides the [Last:pl] in "
            "[Brand:sg]. Under “[Lastkombination:Pl]”, choose the type "
            "“[Gebrauchstauglichkeit:Sg]” for one of them."),
    "Normalkraft am Fuss der Pfeiler, Druck positiv, in kN":
        "[Normalkraft:Sg] at the base of the [Pfeiler:pl], compression positive, in kN",
    "Normalkraft am Fuss des Pfeilers in dieser Kombination, aus dem Lastabtrag":
        (
            "[Normalkraft:Sg] at the base of the [Pfeiler:sg] in this combination, from the "
            "[Last:sg] path"),
    "Normalkraft am Fuss des Pfeilers, aus dem Lastabtrag":
        "[Normalkraft:Sg] at the base of the [Pfeiler:sg], from the [Last:sg] path",
    "Normalkraft am Kopf der Pfeiler, Druck positiv, in kN":
        "[Normalkraft:Sg] at the top of the [Pfeiler:pl], compression positive, in kN",
    "Normalkraft am Kopf des Pfeilers": "[Normalkraft:Sg] at the top of the [Pfeiler:sg]",
    "Normalkraft am Kopf des Pfeilers, aus dem Lastabtrag":
        "[Normalkraft:Sg] at the top of the [Pfeiler:sg], from the [Last:sg] path",
    "Normalkraft aus den Lasten allein, ohne das Eigengewicht der Wand, aus dem Lastabtrag":
        (
            "[Normalkraft:Sg] from the [Last:pl] alone, without the [Eigengewicht:sg] of the "
            "[Wand:sg], from the [Last:sg] path"),
    "Normalkraft aus den Lasten am Kopf der Pfeiler, ohne Eigengewicht, in kN":
        (
            "[Normalkraft:Sg] from the [Last:pl] at the top of the [Pfeiler:pl], without "
            "[Eigengewicht:sg], in kN"),
    "Normalkraft aus den Lasten am Kopf, ohne Eigengewicht":
        "[Normalkraft:Sg] from the [Last:pl] at the top, without [Eigengewicht:sg]",
    "Normalkraft aus den Lasten, ohne Eigengewicht":
        "[Normalkraft:Sg] from the [Last:pl], without [Eigengewicht:sg]",
    (
        "Normalkraft aus den waagrechten Lasten, Druck positiv, in kN – schon in der Normalkraft "
        "am Fuss"):
        (
            "[Normalkraft:Sg] from the horizontal [Last:pl], compression positive, in kN – already"
            " included in the [Normalkraft:sg] at the base"),
    "Normalkraft im Brand am Fuss des Pfeilers":
        "[Normalkraft:Sg] in [Brand:sg] at the base of the [Pfeiler:sg]",
    "Normalkraft in halber Höhe": "[Normalkraft:Sg] at mid-height",
    (
        "Normalkraft in halber Höhe: die Lasten am Kopf und die Hälfte des Eigengewichts, das bis "
        "zum Fuss dazukommt"):
        (
            "[Normalkraft:Sg] at mid-height: the [Last:pl] at the top and half of the "
            "[Eigengewicht:sg] added down to the base"),
    "Ohne Normalkraft in halber Höhe trägt das lotrechte Gewölbe nichts.":
        "Without [Normalkraft:sg] at mid-height, the vertical [Gewölbe:sg] carries nothing.",
    "Pfeiler der Scheibe – h_P vom Fuss der Wand bis zum starren Teil, dazu ihr Anteil an M_v":
        (
            "[Pfeiler:Pl] of the [Scheibe:sg] – h_P from the base of the [Wand:sg] to the rigid "
            "part, plus their share of M_v"),
    "Pfeiler – zwischen den Öffnungen und an den Enden der Wand":
        "[Pfeiler:Pl] – between the [Öffnung:pl] and at the ends of the [Wand:sg]",
    (
        "Quer zu ihrer Ebene trägt eine Wand aus unbewehrtem Mauerwerk über Druckgewölbe: lotrecht"
        " zwischen Kopf und Fuss mit ihrer Normalkraft, und waagrecht zwischen gehaltenen Rändern "
        "(Figur 11). Das lotrechte Gewölbe ist die verformte Wand: die Querlast gibt ihr eine "
        "Ausmitte dazu, und wie bei der Normalkraft darf diese nirgends über die Grenze der Figur "
        "4."):
        (
            "Perpendicular to its plane, [Wand:a] of unreinforced [Mauerwerk:sg] carries by "
            "compression [Gewölbe:pl]: vertically between top and base with its [Normalkraft:sg], "
            "and horizontally between held [Rand:pl] (Figure 11). The vertical [Gewölbe:sg] is the"
            " deformed [Wand:sg]: the [Querlast:sg] adds [Ausmitte:a] to it, and as for the "
            "[Normalkraft:sg] this may nowhere exceed the limit of Figure 4."),
    (
        "Quer zur Wand steht die Normalkraft mittig: die Strebe trägt auf der ganzen Dicke, t_nom "
        "= t_w (4.3.2)."):
        (
            "Across the [Wand:sg] the [Normalkraft:sg] is centric: the [Druckstrebe:sg] carries "
            "over the full thickness, t_nom = t_w (4.3.2)."),
    "Querkraft des Pfeilers": "[Querkraft:Sg] of the [Pfeiler:sg]",
    "Querkraft des Pfeilers in der Wandebene, aus dem Lastabtrag – ihr Betrag":
        "In-plane [Querkraft:sg] of the [Pfeiler:sg], from the [Last:sg] path – its magnitude",
    "Querkraft des Pfeilers, aus der Scheibe – nach rechts positiv":
        "[Querkraft:Sg] of the [Pfeiler:sg], from the [Scheibe:sg] – positive to the right",
    "Querkraft in der Wandebene, positiv nach rechts, in kN":
        "In-plane [Querkraft:sg], positive to the right, in kN",
    "Querlast aus dem Erdbeben in der Kombination":
        "[Querlast:Sg] from the [Erdbeben:sg] in the combination",
    (
        "Querlast aus dem Erdbeben in der Kombination, in beiden Richtungen – hergeleitet bei der "
        "Wand"):
        (
            "[Querlast:Sg] from the [Erdbeben:sg] in the combination, in both directions – derived"
            " for the [Wand:sg]"),
    "Querlast je m² Wand, in kN/m²": "[Querlast:Sg] per m² of [Wand:sg], in kN/m²",
    "Querlast von Hand in der Kombination": "Manual [Querlast:sg] in the combination",
    "Querlast von Hand in der Kombination, positiv zur Seite, von der aus man die Ansicht sieht":
        (
            "Manual [Querlast:sg] in the combination, positive towards the side from which the "
            "[Ansicht:sg] is seen"),
    "R_d = 0: der Pfeiler trägt diese Last nicht – E_d/R_d liegt über {AUSNUTZUNG}.":
        (
            "R_d = 0: the [Pfeiler:sg] does not carry this [Last:sg] – E_d/R_d is above "
            "{AUSNUTZUNG}."),
    (
        "Rechnet das Gebäude im Erdbeben mit q = 2.0, darf jede Wand, die zur Tragsicherheit "
        "zählt, nur mässig gedrückt sein. Dazu muss das Gebäude regelmässig sein nach SIA 261 – "
        "das prüft das Werkzeug hier nicht."):
        (
            "If the [Gebäude:sg] is designed for [Erdbeben:sg] with q = 2.0, every [Wand:sg] that "
            "contributes to [Tragsicherheit:sg] may only be moderately compressed. In addition, "
            "the [Gebäude:sg] must be regular according to SIA 261 – the tool does not check this "
            "here."),
    "Reibungsbeiwert der Lagerfugen": "Friction coefficient of the [Lagerfuge:pl]",
    (
        "Schon die Ausmitte der Lasten liegt über der Grenze der Figur 4: der Pfeiler trägt keine "
        "Normalkraft."):
        (
            "The [Ausmitte:sg] of the [Last:pl] alone already exceeds the limit of Figure 4: the "
            "[Pfeiler:sg] carries no [Normalkraft:sg]."),
    (
        "Schon ohne Querlast hält die Wand N_m nicht – siehe den Nachweis der Normalkraft: das "
        "lotrechte Gewölbe trägt nichts."):
        (
            "Even without [Querlast:sg] the [Wand:sg] cannot hold N_m – see the [Nachweis:sg] of "
            "the [Normalkraft:sg]: the vertical [Gewölbe:sg] carries nothing."),
    "Schon unter der kleinsten Last findet die Wand kein Gleichgewicht.":
        "Even under the smallest [Last:sg] the [Wand:sg] finds no [Gleichgewicht:sg].",
    "Schubmodul der Wand": "[Schub:Sg] modulus of the [Wand:sg]",
    "So stark darf ein Pfeiler höchstens gedrückt sein, wenn das Gebäude mit q = 2.0 rechnet":
        "Maximum compression of [Pfeiler:a] when the [Gebäude:sg] is designed with q = 2.0",
    "Spannweite des waagrechten Gewölbes": "[Spannweite:Sg] of the horizontal [Gewölbe:sg]",
    "Spannweite des waagrechten Gewölbes, von Rand zu Rand":
        "[Spannweite:Sg] of the horizontal [Gewölbe:sg], from [Rand:sg] to [Rand:sg]",
    (
        "Steht die Normalkraft ausserhalb des Kerns, öffnet sich die Lagerfuge auf der anderen "
        "Seite. Die rechnerische Rissbreite ist die Dehnung dieses Randes, über eine Lage "
        "summiert: aus der Krümmung, wo die Wand am stärksten ausweicht, und einer Druckzone, in "
        "der die Spannung linear wächst."):
        (
            "If the [Normalkraft:sg] lies outside the [Kern:sg], the [Lagerfuge:sg] opens on the "
            "other side. The calculated [Rissbreite:sg] is the [Dehnung:sg] of this [Rand:sg], "
            "summed over one course: from the [Krümmung:sg] where the [Wand:sg] deflects most, and"
            " [Druckzone:a] in which the [Spannung:sg] increases linearly."),
    (
        "Steiler als arctan μ_d kann die Druckstrebe nicht stehen: sonst gleitet der Pfeiler in "
        "einer Lagerfuge. Die Reibung trägt μ_d · N_xd."):
        (
            "The [Druckstrebe:sg] cannot be steeper than arctan μ_d: otherwise the [Pfeiler:sg] "
            "slides in [Lagerfuge:a]. Friction carries μ_d · N_xd."),
    "Unter N_xd ist die Ausmitte {wo} am grössten, {e_max:.0f} mm.":
        "Under N_xd the [Ausmitte:sg] is largest {wo}, {e_max:.0f} mm.",
    (
        "Unter der Last des Gebrauchs findet die Wand kein Gleichgewicht: die Rissbreite lässt "
        "sich nicht rechnen – siehe den Nachweis der Normalkraft."):
        (
            "Under the [Gebrauchstauglichkeit:sg] [Last:sg] the [Wand:sg] finds no "
            "[Gleichgewicht:sg]: the [Rissbreite:sg] cannot be calculated – see the [Nachweis:sg] "
            "of the [Normalkraft:sg]."),
    (
        "Unter der Normalkraft biegt sich eine Wand aus, und die Ausmitte wächst. Der Pfeiler "
        "hält, solange er sich im Gleichgewicht verformen kann, ohne dass die Ausmitte irgendwo "
        "die Grenze der Figur 4 überschreitet. Die grösste Normalkraft, bei der das gerade noch "
        "gilt, ist k_N · l_w · t_w · f_xd."):
        (
            "Under the [Normalkraft:sg], [Wand:a] deflects laterally and the [Ausmitte:sg] grows. "
            "The [Pfeiler:sg] holds as long as it can deform in [Gleichgewicht:sg] without the "
            "[Ausmitte:sg] exceeding the limit of Figure 4 anywhere. The largest [Normalkraft:sg] "
            "for which this still holds is k_N · l_w · t_w · f_xd."),
    (
        "Unter p_Rd,v erreicht die Ausmitte {wo} mit {e_max:.0f} mm die Grenze nach Gl. (6) und "
        "Figur 4."):
        (
            "Under p_Rd,v the [Ausmitte:sg] {wo} reaches the limit according to Eq. (6) and Figure"
            " 4 with {e_max:.0f} mm."),
    "Verhaltensbeiwert der Wand": "[Verhaltensbeiwert:Sg] of the [Wand:sg]",
    "Vollfugig vermauert gilt das grössere f_yd der Tabelle 7.":
        "With fully filled joints the larger f_yd of Table 7 applies.",
    (
        "Was die Wand in ihrer Ebene schiebt, verschiebt ihre Krone gegen den Fuss: jeder Pfeiler "
        "biegt sich unter der Querkraft und dem Moment an seinem Kopf, und er verformt sich auf "
        "Schub."):
        (
            "What pushes the [Wand:sg] in its plane displaces its crown relative to the base: each"
            " [Pfeiler:sg] bends under the [Querkraft:sg] and the [Moment:sg] at its top, and it "
            "deforms in [Schub:sg]."),
    "Widerstand des waagrechten Gewölbes": "[Widerstand:Sg] of the horizontal [Gewölbe:sg]",
    (
        "Widerstand des waagrechten Gewölbes: ein Bogen mit drei Gelenken, an jedem über t_w/2 mit"
        " f_yd gedrückt"):
        (
            "[Widerstand:Sg] of the horizontal [Gewölbe:sg]: a three-hinged arch, compressed with "
            "f_yd over t_w/2 at each [Gelenk:sg]"),
    "Widerstand gegen Gleiten: Gl. (14), V_d / N_xd ≤ μ_d, nach V_d aufgelöst":
        "[Widerstand:Sg] to [Gleiten:sg]: Eq. (14), V_d / N_xd ≤ μ_d, solved for V_d",
    (
        "Wie die Wand als Scheibe trägt, regelt die Norm nicht; so verteilt das Werkzeug die "
        "waagrechten Lasten nach Vorgabe, nicht nachgeschlagen."):
        (
            "The [Norm:sg] does not govern how the [Wand:sg] acts as [Scheibe:a]; this is how the "
            "tool distributes the horizontal [Last:pl], by default, not looked up."),
    "Zuschlag zur Dicke": "Addition to the thickness",
    (
        "a_D = {a_D} mm ist grösser als die Wand dick ist, t_w = {t_w} mm – so tief kann die Decke"
        " nicht einbinden."):
        (
            "a_D = {a_D} mm is larger than the thickness of the [Wand:sg], t_w = {t_w} mm – the "
            "[Decke:sg] cannot bear that deep."),
    "aussen, ganz": "external, full",
    "aussen, teilweise": "external, partial",
    "beidseitig": "both sides",
    "frei": "free",
    "ganze Wand": "whole [Wand:sg]",
    "h_w / h_Ed = {schlankheit:.2f} – die Schlankheit, nach der Figur 19 ordnet.":
        "h_w / h_Ed = {schlankheit:.2f} – the [Schlankheit:sg] by which Figure 19 is arranged.",
    (
        "h_w = {h:.2f} m > {grenze:g} · t_w = {grenze_t:.2f} m: für so schlanke Wände gilt Tabelle"
        " 10 nicht ({REFERENZ_SCHLANKHEIT}) – der Feuerwiderstand ist anders nachzuweisen, etwa "
        "mit einer Prüfung."):
        (
            "h_w = {h:.2f} m > {grenze:g} · t_w = {grenze_t:.2f} m: Table 10 does not apply to "
            "such slender [Wand:pl] ({REFERENZ_SCHLANKHEIT}) – the [Brand:sg] [Widerstand:sg] must"
            " be verified otherwise, for instance by a test."),
    "hoch": "high",
    "ist kein Rechteck mit waagrechten und senkrechten Seiten":
        "is not a rectangle with horizontal and vertical sides",
    (
        "k_N = 1: bis zur vollen Druckfestigkeit des Querschnitts findet die Wand ein "
        "Gleichgewicht (Gl. (7))."):
        (
            "k_N = 1: up to the full [Druckfestigkeit:sg] of the [Querschnitt:sg] the [Wand:sg] "
            "finds [Gleichgewicht:sg] (Eq. (7))."),
    "keiner": "none",
    (
        "l_2 ≤ 0: die Resultierende liegt ausserhalb des Pfeilers – er kippt, und die Strebe trägt"
        " nichts."):
        (
            "l_2 ≤ 0: the resultant lies outside the [Pfeiler:sg] – it overturns, and the "
            "[Druckstrebe:sg] carries nothing."),
    "l_2 ≤ 0: die Resultierende liegt ausserhalb des Pfeilers – er kippt.":
        "l_2 ≤ 0: the resultant lies outside the [Pfeiler:sg] – it overturns.",
    "mit Verputz": "with [Verputz:sg]",
    "neben den Pfeilern": "beside the [Pfeiler:pl]",
    "nicht vollfugig": "not fully filled",
    "ohne Verputz": "without [Verputz:sg]",
    "ohne Verputz – er zählt nur mit vollfugigen Stossfugen ({REFERENZ_VERPUTZ})":
        (
            "without [Verputz:sg] – it only counts with fully filled [Stossfuge:pl] "
            "({REFERENZ_VERPUTZ})"),
    "ohne|verputz": "none",
    "t_w > {ganz_bis:.0f} mm: so tief bindet die Decke in der Regel mindestens ein":
        "t_w > {ganz_bis:.0f} mm: the [Decke:sg] usually bears at least this deep",
    (
        "t_w ≤ {ganz_bis:.0f} mm: die Decke bindet über die ganze Dicke der Wand ein "
        "({REFERENZ_DECKE})."):
        (
            "t_w ≤ {ganz_bis:.0f} mm: the [Decke:sg] bears over the full thickness of the "
            "[Wand:sg] ({REFERENZ_DECKE})."),
    "tragend, nicht raumabschliessend": "loadbearing, non-separating",
    "tragend, raumabschliessend": "loadbearing, separating",
    "unbelastet, raumabschliessend": "non-loadbearing, separating",
    "unter {namen}": "below {namen}",
    "vollfugig": "fully filled",
    "vorfabriziert": "prefabricated",
    (
        "w_d > 0.002 · L = {grenze:.2f} mm: Gl. (20) gilt nicht, das waagrechte Gewölbe zählt "
        "nicht – nach Vorgabe, nicht nachgeschlagen."):
        (
            "w_d > 0.002 · L = {grenze:.2f} mm: Eq. (20) does not apply, the horizontal "
            "[Gewölbe:sg] does not count – by default, not looked up."),
    "{hoehe:.2f} m über dem Fuss": "{hoehe:.2f} m above the base",
    (
        "{pf.name} ist {pf_b:.0f} mm breit, schmaler als 1 m: ein Pfeiler, Zeile R "
        "({REFERENZ_PFEILER})."):
        (
            "{pf.name} is {pf_b:.0f} mm wide, narrower than 1 m: [Pfeiler:a], row R "
            "({REFERENZ_PFEILER})."),
    "{stueck} {stueck:Stab|Stäbe} à {STAB:.2f} m": "{stueck} {stueck:bar|bars} of {STAB:.2f} m",
    "{titel}; Festigkeiten und Moduln in N/mm²": "{titel}; strengths and moduli in N/mm²",
    "{w.mauerung.beschriftung}, die Stossfugen {w.stossfugen.beschriftung} vermauert.":
        "{w.mauerung.beschriftung}, the [Stossfuge:pl] {w.stossfugen.beschriftung}.",
    "{was}, Anforderung {befund.wand.anforderung.beschriftung}":
        "{was}, requirement {befund.wand.anforderung.beschriftung}",
    "Öffnungen – über jeder ein Sturz, a ist seine Auflagerlänge":
        "[Öffnung:Pl] – above each [Sturz:a], a is its [Auflager:sg] length",
    "Über k_N = {k} findet die Wand kein Gleichgewicht mehr: sie knickt.":
        "Above k_N = {k} the [Wand:sg] no longer finds [Gleichgewicht:sg]: it buckles.",
    "Über p_Rd,v findet die Wand kein Gleichgewicht mehr.":
        "Above p_Rd,v the [Wand:sg] no longer finds [Gleichgewicht:sg].",
    "AGZ; Handbuch, S. 21": "AGZ; manual, p. 21",
    "Ancotech; Handbuch, S. 35": "Ancotech; manual, p. 35",
    "Handbuch, S. 30 und 67": "manual, pp. 30 and 67",
    "Handbuch, S. 33–34; SIA 266:2015, 5.2.2.3": "manual, pp. 33–34; SIA 266:2015, 5.2.2.3",
    (
        "Mauerwerk {befund.mauerwerk}, {w.mauerung.beschriftung} – f, E und G mal {faktor:.2f}, "
        "Stossfugen {w.stossfugen.beschriftung}"):
        (
            "[Mauerwerk:Sg] {befund.mauerwerk}, {w.mauerung.beschriftung} – f, E and G times "
            "{faktor:.2f}, [Stossfuge:pl] {w.stossfugen.beschriftung}"),
    (
        "Mauerwerk {befund.mauerwerk}, {w.mauerung.beschriftung}, Stossfugen "
        "{w.stossfugen.beschriftung}"):
        (
            "[Mauerwerk:Sg] {befund.mauerwerk}, {w.mauerung.beschriftung}, [Stossfuge:pl] "
            "{w.stossfugen.beschriftung}"),
    "Murfor {draht:.0f}/{breite:.0f}, feuerverzinkt":
        "Murfor {draht:.0f}/{breite:.0f}, hot-dip galvanised",
    "Stahlton-Sturzbrett {formate}": "Stahlton [Sturz:sg] board {formate}",
    "links – rechts [m]": "left – right [m]",
    "unten – oben [m]": "bottom – top [m]",
    "zwischen": "between",
    "{links} | {rechts}": "{links} | {rechts}",
    "{oeffnung} links": "{oeffnung} left",
    "{oeffnung} rechts": "{oeffnung} right",
    "|e_z| ≤ t_w/6 = {grenze:.1f} mm – die Lagerfuge bleibt ganz gedrückt, kein Riss.":
        (
            "|e_z| ≤ t_w/6 = {grenze:.1f} mm – the [Lagerfuge:sg] remains fully in compression, no"
            " [Riss:sg]."),
    "Rand links": "Left [Rand:sg]",
    "Rand rechts": "Right [Rand:sg]",
}
