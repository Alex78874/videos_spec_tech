"""Clips de référence (exemples à imiter, pas livrés)."""
from base import *


class UC_BRI_04(Clip):
    uc, titre, api = "UC-BRI-04", "Créer une brigade", "POST /brigades"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex crée une brigade verte", "C")
        self.line(w, "Brigade verte", C, True)
        self.line(w, "Quartier : Endoume")
        self.button(w, "Enregistrer")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("brigades", [("nom", 2.3), ("statut", 2.8)])
        self.add_row(t, ["Endoume", ("en création", U)], w, "Endoume")
        self.cap("Son chat naît avec elle", "C")
        self.play(m.FadeOut(w.all()), run_time=.3)
        ch = self.table("conversations", [("chat", 3.9)], side="L")
        self.add_row(ch, ["Brigade Endoume"], t, "chat")
        self.link(ch, 0, t, 0)
        self.wipe()
        d = self.table("brigades", [("nom", 2.3), ("statut", 2.8)], [["Endoume", ("active", C)]])
        a = self.actor("Alex")
        self.cap("Une seule brigade verte par quartier", "X")
        self.refuse(a, d, "Endoume")


class UC_RAM_09(Clip):
    uc, titre, api = "UC-RAM-09", "S'inscrire à un ramassage", "PUT /cleanups/{id}/registration"

    def story(self):
        a = self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa s'inscrit au ramassage", "C")
        self.line(p, "Dimanche 10 h")
        self.line(p, "J'ai des gants", C)
        self.button(p, "S'inscrire")
        self.tap(p)
        self.wipe()
        self.offline("inscription", ("users_cleanups_register", [("bénévole", 2.4), ("statut", 2.4)]), [],
                     lambda t: self.add_row(t, ["Léa", ("inscrite", C)]))
