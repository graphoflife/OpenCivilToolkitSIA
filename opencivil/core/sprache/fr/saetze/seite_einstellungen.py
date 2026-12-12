# Die Sätze aus web/js/einstellungen*.js, Sprache «fr»
# (opencivil/core/sprache/teile.py). Neue trägt werkzeug/sprache_eintragen.py ein.

from typing import Dict

SAETZE: Dict[str, str] = {
    "Einstellungen": "Paramètres",
    "Fassung": "Version",
    "Sprache": "Langue",
    "In dieser Sprache spricht die Seite, und in ihr schreibt sie die Berichte.":
        "La page parle cette langue et rédige ses [Bericht:pl] dans celle-ci.",
    "Auch Claude antwortet in ihr.": "Claude y répond aussi.",
    "Ein Wechsel lädt die Seite neu; dein Stand bleibt.":
        "Un changement recharge la page ; votre travail reste.",
    "Massgebend ist die deutsche Fassung; die anderen Sprachen sind Übersetzungen.":
        "La version allemande fait foi ; les autres langues sont des traductions.",
    "Die Sprache der Seite – ein Wechsel lädt sie neu":
        "La langue de la page – un changement la recharge",
    "Sprache wechseln": "Changer de langue",
    (
        "Der jetzige Stand lässt sich in diesem Browser nicht ablegen. Was nicht als Datei "
        "gespeichert ist, wäre nach dem Wechsel weg."):
        (
            "L’état actuel ne peut pas être conservé dans ce navigateur. Ce qui n’est pas "
            "enregistré dans [Datei:un] serait perdu après le changement."),
    "Trotzdem wechseln": "Changer quand même",
    "Die Seite lädt neu, in der gewählten Sprache.": "La page se recharge dans la langue choisie.",
    "Dieser Browser kann sich keine Wahl merken – die Sprache bleibt.":
        "Ce navigateur ne peut retenir aucun choix – la langue reste.",
    "Darstellung": "Affichage",
    "Die Seite hell oder dunkel. Die Wahl bleibt in diesem Browser, bis du sie änderst.":
        (
            "La page claire ou sombre. Le choix reste dans ce navigateur jusqu’à ce que vous le "
            "changiez."),
    "hell": "clair",
    "dunkel": "sombre",
    "Die Seite hell oder dunkel – Klicken schaltet um":
        "La page claire ou sombre – un clic bascule",
    "Programm": "Programme",
    "Updates": "Mises à jour",
    "Alles zurücksetzen": "Tout réinitialiser",
    (
        "Was die Seite für den Betrieb ohne Netz geladen hat, bleibt. Wer etwas behalten will, "
        "speichert es vorher als Datei; «Öffnen» holt es zurück."):
        (
            "Ce que la page a chargé pour fonctionner hors ligne reste. Qui veut garder quelque "
            "chose l’enregistre d’abord dans [Datei:un] ; « Ouvrir » le récupère."),
    "Alle Projekte speichern": "Enregistrer tous [Projekt:les]",
    "Alles zurücksetzen …": "Tout réinitialiser …",
    "«{name}»": "« {name} »",
    "alle Projekte mit ihren Sandboxen": "tous [Projekt:les] avec leurs sandboxes",
    "das Projekt {name} mit seinen Sandboxen": "[Projekt:le] {name} avec ses sandboxes",
    "die {n} Projekte {namen} mit ihren Sandboxen":
        "les {n} [Projekt:pl] {namen} avec leurs sandboxes",
    "einen aufbewahrten Stand": "un état conservé",
    "{n} aufbewahrte Stände": "{n} états conservés",
    (
        "die Einstellungen der Oberfläche, etwa die Darstellung, wo die Werkzeuge im "
        "Zeichenfenster stehen und welche Bereiche zugeklappt sind"):
        (
            "les réglages de l’interface, par exemple l’affichage, l’emplacement des outils dans "
            "la fenêtre de [Zeichnung:sg] et les parties repliées"),
    (
        "Löscht den Arbeitsstand in {datei}: {projekte}. Dazu alles, was diese Seite in deinem "
        "Browser abgelegt hat: {rest}."):
        (
            "Supprime l’état de travail dans {datei} : {projekte}. Ainsi que tout ce que cette "
            "page a conservé dans votre navigateur : {rest}."),
    "Löscht alles, was diese Seite in deinem Browser abgelegt hat: {alles}.":
        "Supprime tout ce que cette page a conservé dans votre navigateur : {alles}.",
    "Danach beginnt die Seite wie beim ersten Besuch, hell und mit dem Beispiel.":
        "Ensuite, la page recommence comme à la première visite, claire et avec [Beispiel:le].",
    (
        "Der jetzige Stand ist noch nicht als Datei gespeichert. Zurücksetzen lässt sich nicht "
        "zurücknehmen."):
        (
            "L’état actuel n’est pas encore enregistré dans [Datei:un]. La réinitialisation est "
            "irréversible."),
    "Zurücksetzen lässt sich nicht zurücknehmen.": "La réinitialisation est irréversible.",
    "Zurücksetzen": "Réinitialiser",
    "Der Arbeitsstand und alles im Browser gehen weg; die Seite beginnt neu, mit dem Beispiel.":
        (
            "L’état de travail et tout ce qui est dans le navigateur disparaissent ; la page "
            "recommence, avec [Beispiel:le]."),
    "Alles im Browser geht weg; die Seite beginnt neu, mit dem Beispiel.":
        "Tout ce qui est dans le navigateur disparaît ; la page recommence, avec [Beispiel:le].",
}
