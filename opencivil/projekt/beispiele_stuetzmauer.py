"""
opencivil/projekt/beispiele_stuetzmauer.py -- die Stützmauern des Prüfprojekts.

VERANTWORTUNG:
Die Stützmauern, die «Jeder Nachweis»
(:func:`opencivil.projekt.beispiele.jeder_nachweis`) einmal laut führt, und
aus denen die Sandbox ihre Beispiele lädt -- in einer eigenen Datei wie die
Fundamente (:mod:`opencivil.projekt.beispiele_fundament`). Ihre Böden legen
sie selbst an, nach allen anderen Materialien.
"""

from __future__ import annotations

from opencivil.core.sprache import T
from opencivil.projekt.projekt import Projekt


def stuetzmauern(p: Projekt) -> None:
    """
    Was die Mauer des Beispiels nie zeigt.

    Eine Mauer von 5 m am Hang, der um 10° steigt, mit Wasser: 2.5 m unter
    ihrer Oberkante, vorn auf der Höhe von 0.4 m unter dem Gelände, zwei
    Schichten hinter ihr, eine Wand mit geneigter Vorderseite, ein Geländer
    am Kopf und eine ständige Auflast. Der Erdwiderstand vor dem Fuss zählt,
    mit Δa = 0.50 m. Die Resultierende liegt im Gebrauch im Kern. Ihre
    Längseisen liegen aussen, und die Anforderung an die Risse ist erhöht.

    Eine niedrige Mauer mit kurzer, dünner Platte auf steifem Lehm, der
    undrainiert trägt: sie ist gegenüber dem Boden nicht starr genug, die
    Setzung rechnet schlaff, und im Ruhedruck. Eine Schwergewichtsmauer, die
    sich an den Boden lehnt, mit Wasser, das auch in ihre Fugen drückt, und
    einer Last am Kopf. Und eine Mauer ohne Schicht, die sagt, was fehlt.
    """
    kies = p.eigener_boden(name=T("Kies hinter der Mauer"), gamma=20.0, gamma_g=21.0, phi_k=34.0,
                           M_E=50.0, M_E_strich=150.0).kennung
    schutt = p.eigener_boden(name=T("Hangschutt, dicht"), gamma=21.0, gamma_g=22.0, phi_k=35.0,
                             c_k=4.0, M_E=60.0, M_E_strich=180.0).kennung
    ton = p.eigener_boden(name=T("Ton unter der Mauer"), gamma=20.0, gamma_g=21.0, phi_k=25.0,
                          c_k=5.0, s_u=90.0, M_E=80.0, M_E_strich=200.0).kennung

    hang = p.stuetzmauer(T("Mauer am Hang mit Wasser"), H=5.0, d_o=0.3, d_u=0.5, h_F=0.6, l_V=1.2,
                         l_H=3.0, beta=10.0, q_G=2.0, q_Q=5.0, t=1.2, grundwasser="mit", t_w=2.5,
                         t1=0.4, N_G=5.0, H_Q=1.0, M_Q=1.0, erdwiderstand=True,
                         laengs="aussen", rissanforderung="erhoeht", phi_wh=20.0, phi_wv=20.0,
                         phi_po=20.0, phi_pu=20.0, phi_l=20.0)
    hang.schicht(T("Kies"), d=3.5, boden=kies)
    hang.schicht(T("Hangschutt"), d=9.0, boden=schutt)

    lehm = p.stuetzmauer(T("Mauer auf Ton"), H=2.5, d_o=0.25, d_u=0.25, h_F=0.25, l_V=0.5,
                         l_H=1.6, q_Q=5.0, t=0.8, druck="ruhe", druck_gebrauch="ruhe",
                         verhalten="undrainiert")
    lehm.schicht(T("Kies"), d=1.9, boden=kies)
    lehm.schicht(T("Ton"), d=6.0, boden=ton)

    lehnt = p.stuetzmauer(T("Mauer, an den Boden gelehnt"), bauart="gewicht", H=3.5, d_o=1.3,
                          a_V=0.9, a_H=-0.3, q_Q=5.0, t=0.8, grundwasser="mit", t_w=2.0, t1=0.4,
                          N_Q=5.0, H_Q=1.0, fuge="rau")
    lehnt.schicht(T("Kies"), d=2.8, boden=kies)
    lehnt.schicht(T("Hangschutt"), d=6.0, boden=schutt)

    p.stuetzmauer(T("Mauer ohne Schicht"))
    p.gebundene_vergeben()
