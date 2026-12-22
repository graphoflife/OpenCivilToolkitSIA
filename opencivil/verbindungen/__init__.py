"""
opencivil/verbindungen -- Verbindungen: wie Träger, Stützen und Bleche zusammenhängen.

VERANTWORTUNG:
Die Verbindungsmittel mit ihren Tabellen (:mod:`.mittel`), das Schraubenbild
(:mod:`.gruppe`), die Bausteine (:mod:`.bausteine`) und die Nachweise, die nur
sie kennen (:mod:`.nachweise`), und je Art ein Modul, das sie zusammenstellt
(:mod:`.arten`). Was ein Anschluss im Rechenwerk ist, steht in :mod:`.bauteil`.

Eine neue Art ist ein Modul in :mod:`.arten`; ein neuer Nachweis fragt einen
Baustein, nie die Art.
"""
