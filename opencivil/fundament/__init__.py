"""
opencivil/fundament -- Einzel- und Streifenfundamente aus Stahlbeton.

VERANTWORTUNG:
Der Rechenkern der Apps «Einzelfundamente» und «Streifenfundamente»: die
Form (:mod:`.geometrie`), die Sohlpressung eines steifen Fundaments
(:mod:`.pressung`), die Schnitte für Biegung, Querkraft und Durchstanzen
(:mod:`.schnitte`), das Bauteil im Rechenwerk mit seinen Vorgaben und
Lastkombinationen (:mod:`.bauteil`), die Nachweise (:mod:`.nachweise`) und
was ihre Herleitung gemeinsam schreibt (:mod:`.herleitung`).

Grundbruch, Gleiten und Setzung rechnet das Fundament nicht selbst: es
gibt je Kombination die Kräfte an der Sohle weiter (:class:`.bauteil.Sohlkraefte`),
mit denen die Apps der Geotechnik rechnen sollen.
"""
