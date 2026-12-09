"""Lot L8, premier tiers : back-office (membres, quartiers, commerces, catalogue, événements)."""
from base import *


# ------------------------------------------------ dessins et gestes propres à ce fichier
def cube(s, src):
    """Deuxième trace dans audit_logs, après un premier audit()."""
    c = box(.36, .36, INK, INK, 0, .06).move_to(s._at(src))
    s.play(c.animate(path_arc=.4).move_to(P(MX - .25, -2.05)), run_time=.7)
    s.wait(.3)


def show(s, *mobs, rt=.45):
    s.play(*[m.FadeIn(x, shift=m.UP * .12) for x in mobs], run_time=rt)


def hide(s, *mobs, rt=.35):
    s.play(*[m.FadeOut(s._g(x)) for x in mobs], run_time=rt)


def big(txt, color=INK, size=60):
    return T(txt, size, color, bold=True)


def plan(x, y=.1, w=5.0, h=3.8):
    """Un plan de ville simple : terre, mer en bas, rues."""
    land = box(w, h, "#EEF2E6", LINE, 2, .15).move_to(P(x, y))
    sea = box(w, h * .26, "#CFE1F2", "#CFE1F2", 0, .15).move_to(P(x, y - h * .37))
    st = [m.Line(P(x - w / 2 + .1, y + a), P(x + w / 2 - .1, y + b), color="#FFFFFF", stroke_width=9)
          for a, b in ((1.1, .7), (-.2, .25))]
    st += [m.Line(P(x + a, y + h / 2 - .1), P(x + b, y - h * .24), color="#FFFFFF", stroke_width=9)
           for a, b in ((-1.2, -.8), (.9, .5))]
    return G(land, sea, *st)


def bag(color=INK, s=1.0):
    b = m.Ellipse(width=.8, height=.9, fill_color=color, fill_opacity=1, stroke_width=0)
    k = m.Polygon(P(-.18, .62), P(.18, .62), P(.06, .38), P(-.06, .38), fill_color=color, fill_opacity=1, stroke_width=0)
    return G(b, k).scale(s)


def who(name, color, x, y, s=1.7):
    return G(person(color, s), T(name, 26, INK, bold=True)).arrange(m.DOWN, buff=.1).move_to(P(x, y))


def switch(on, color=C):
    b = box(1.0, .5, color if on else GREY, color if on else GREY, 0, .25)
    return G(b, m.Dot(P(.25 if on else -.25, 0), radius=.19, color="#FFFFFF"))


def gauche(g, w=2.6):
    """Cale g à gauche d'une ligne d'écran, pour aligner les cases entre elles."""
    b = box(w, .02, CARD, CARD, 0, .01, 0)
    return G(b, g.move_to(b).align_to(b, m.LEFT))


# ------------------------------------------------ membres
class UC_BKO_01(Clip):
    uc, titre, api = "UC-BKO-01", "Rechercher et filtrer les membres", "GET /users"

    def story(self):
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex ouvre la page « Membres »", "R")
        self.line(w, "Membres", INK, True)
        self.wipe()
        ps = [person(R, 1.7).move_to(P(-5.2 + 1.155 * (i % 10), .65 - 1.5 * (i // 10))) for i in range(20)]
        self.play(m.LaggedStart(*[m.FadeIn(p, scale=.6) for p in ps], lag_ratio=.05), run_time=1.1)
        self.cap("Alex filtre par brigade", "R")
        f1 = pill("Endoume", R, 28).move_to(P(-1.5, 1.95))
        ok = {2, 5, 7, 11, 13, 18}
        show(self, f1)
        self.play(*[p.animate.set_opacity(.15) for i, p in enumerate(ps) if i not in ok], run_time=.6)
        self.cap("Les filtres se cumulent", "R")
        f2 = pill("référent·e", U, 28).move_to(P(1.5, 1.95))
        show(self, f2)
        self.play(*[ps[i].animate.set_opacity(.15) for i in ok - {13}], ps[13].animate.set_color(U), run_time=.6)
        self.play(m.Indicate(ps[13], color=U, scale_factor=1.3), run_time=.6)
        self.wipe()
        g = G(person(U, 2.6), T("Sam", 34, bold=True)).arrange(m.DOWN, buff=.18).move_to(P(SIDE["L"], .1))
        show(self, g)
        self.cap("Alex ouvre la fiche de Sam", "R")
        t = self.table("users", [("nom", 1.15), ("e-mail", 2.65), ("statut", 1.7)], [["Sam", "sam@mail.fr", ("actif", C)]])
        self.read(t, 0)


class UC_BKO_02(Clip):
    uc, titre, api = "UC-BKO-02", "Consulter et modifier une fiche", "PATCH /users/{id}"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex ouvre la fiche de Léa", "R")
        self.line(w, "Léa Martin", INK, True)
        self.line(w, "lea@mail.fr", MUTED)
        self.line(w, "Niveau 4 · 2 badges", U)
        self.slide(w, "L", a)
        self.cap("Chaque consultation laisse une trace", "C")
        self.audit(w)
        self.cap("Alex corrige le nom de Léa", "U")
        t = self.table("users", [("nom", 2.4), ("e-mail", 2.6)], [["Léa Martin", "lea@mail.fr"]])
        self.rewrite(w, 0, "Léa Martini", U, True)
        self.button(w, "Enregistrer", U)
        self.tap(w)
        self.change(t, 0, 0, "Léa Martini", U, w, "Martini")
        self.cap("Le journal garde l'avant et l'après", "C")
        cube(self, t.slot(0))
        self.wipe()
        a = self.actor("Alex")
        c = self.table("consents", [("membre", 1.7), ("accord", 2.2)], [["Léa", ("accepté", C)]])
        self.cap("Seule Léa change ses consentements", "X")
        self.refuse(a, c, "modifier")


class UC_BKO_03(Clip):
    uc, titre, api = "UC-BKO-03", "Désactiver / réactiver un compte", "POST /users/{id}/deactivation"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex désactive le compte de Léa", "U")
        self.line(w, "Léa Martin", INK, True)
        self.line(w, "Motif : propos injurieux")
        self.button(w, "Désactiver", D)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("users", [("nom", 1.7), ("statut", 2.6)], [["Léa", ("actif", C)]])
        self.change(t, 0, 1, ("désactivé", D), U, w, "désactivé")
        self.audit(w)
        self.wipe()
        l = self.actor("Léa")
        p = self.device("phone")
        self.line(p, "Connectée", C, True)
        self.cap("Les sessions de Léa se ferment", "U")
        self.blank(p)
        show(self, lock(D, 2.4).move_to(p.at))
        self.mail(P(0, 1.8), l)
        self.wipe()
        r = self.table("users_cleanups_register", [("sortie", 2.4), ("statut", 2.6)], [["Dimanche", ("inscrite", C)]], side="L")
        self.table("users_brigades_join", [("membre", 1.7), ("brigade", 2.4)], [["Léa", "Endoume"]])
        self.cap("Léa perd ses inscriptions, garde sa brigade", "U")
        self.change(r, 0, 1, ("annulée", D))
        self.wipe()
        a = self.actor("Alex")
        t = self.table("users", [("qui", 2.7), ("statut", 2.6)], [["Léa", ("désactivé", D)], ["super admin", ("actif", C)]])
        self.cap("Alex réactive le compte", "U")
        self.change(t, 0, 1, ("actif", C), U, a, "réactiver")
        self.cap("Les inscriptions annulées ne reviennent pas")
        self.cap("Personne ne désactive le super admin", "X")
        self.refuse(a, t, "désactiver")


class UC_BKO_04(Clip):
    uc, titre, api = "UC-BKO-04", "Supprimer un compte", "POST /users/{id}/deletion"

    def story(self):
        l = self.actor("Léa")
        a = self.actor("Alex", "R")
        self.cap("Léa demande par écrit la suppression")
        self.mail(l, a)
        self.wipe()
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex retape l'e-mail de Léa", "D")
        self.line(w, "Supprimer Léa Martin ?", D, True)
        self.line(w, "lea", MUTED)
        for s in ("lea@mail", "lea@mail.fr"):
            self.rewrite(w, 1, s)
        self.button(w, "Supprimer", D)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("users", [("nom", 2.4), ("e-mail", 2.6)], [["Léa Martin", "lea@mail.fr"]])
        self.cap("Ses données personnelles s'effacent", "D")
        self.play(*self.put(t, 0, 0, ("effacé", D), D), *self.put(t, 0, 1, ("effacé", D), D), run_time=.9)
        self.wait(.4)
        self.wipe()
        r = self.table("users_cleanups_register", [("qui", 2.5), ("sortie", 2.1), ("statut", 2.6)],
                       [["Léa", "passée", ("présente", C)], ["Léa", "à venir", ("inscrite", C)]], side="M")
        self.cap("Ses participations deviennent anonymes", "U")
        self.play(*self.put(r, 0, 0, ("anonyme", GREY)), *self.put(r, 1, 0, ("anonyme", GREY)), run_time=.9)
        self.cap("Léa quitte les sorties à venir", "U")
        self.change(r, 1, 2, ("annulée", D), U)
        self.wipe()
        self.icon(cross(D, .4, 14), "Compte supprimé", "L", 1.5)
        l = self.actor("Léa", "R")
        self.cap("Léa reçoit une confirmation")
        self.mail(P(-3.3, 1.7), l)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("users", [("nom", 1.6), ("rôle", 2.0)], [["Nour", ("admin", R)]])
        self.cap("Seul·e un·e super admin supprime un·e admin", "X")
        self.refuse(a, t, "supprimer")


class UC_BKO_05(Clip):
    uc, titre, api = "UC-BKO-05", "Renvoyer l'e-mail de vérification", ""

    def story(self):
        t = T("Sans objet", 96, GREY, bold=True)
        self.play(m.FadeIn(t, scale=.95), run_time=.4)
        self.wait(1.1)


class UC_BKO_06(Clip):
    uc, titre, api = "UC-BKO-06", "Exporter la liste des membres", "POST /users/exports"

    def story(self):
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex exporte les membres d'Endoume", "R")
        self.line(w, "Brigade : Endoume", R, True)
        self.line(w, "2 membres", MUTED)
        self.button(w, "Exporter (CSV)", R)
        self.tap(w)
        self.wipe()
        t = self.table("users", [("nom", 1.4), ("e-mail", 2.8)], [["Léa", "lea@mail.fr"], ["Sam", "sam@mail.fr"]], side="L")
        f = self.icon(doc(R), "membres.csv", "R", 2.4)
        self.cap("Les lignes filtrées remplissent le fichier", "R")
        for i, n in enumerate(("Léa", "Sam")):
            self.read(t, i, f[0], n)
        self.cap("Le journal note qui exporte", "C")
        self.audit(f[0])
        self.wipe(f)
        w = self.device("web", "L")
        self.cap("Alex télécharge le fichier", "R")
        self.bring_to_front(f)
        self.play(f.animate.scale(.8).move_to(w.at + P(0, -.1)), run_time=.8)


class UC_BKO_07(Clip):
    uc, titre, api = "UC-BKO-07", "Attribuer / retirer un rôle", "PATCH /users/{id}"

    def story(self):
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex nomme Léa référente", "U")
        self.line(w, "Léa Martin", INK, True)
        self.line(w, "Rôle : référente", U)
        self.line(w, "Brigade : Endoume")
        self.button(w, "Confirmer", U)
        self.tap(w)
        self.wipe()
        b = self.table("users_brigades_lead_brigade", [("qui", 1.6), ("anime", 2.6)], side="L")
        t = self.table("users", [("nom", 1.6), ("rôle", 2.6)], [["Léa", ("bénévole", C)]])
        self.cap("Son rôle change tout de suite", "U")
        self.change(t, 0, 1, ("référente", U))
        self.add_row(b, ["Léa", "Endoume"], t, "Léa")
        self.link(b, 0, t, 0)
        self.audit(t.slot(0))
        self.wipe()
        a = self.actor("Alex")
        l = self.actor("Léa", "R", role="référente")
        self.cap("Léa reçoit une notification")
        self.notify(a, l)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("users", [("nom", 1.6), ("rôle", 2.6)], [["Léa", ("référente", U)]])
        self.cap("Alex peut aussi retirer le rôle", "U")
        self.change(t, 0, 1, ("bénévole", C), U, a, "retirer")
        self.wipe()
        a = self.actor("Alex")
        t = self.table("users", [("nom", 1.6), ("brigade", 2.4)], [["Noé", ("aucune", GREY)]])
        self.cap("Un·e référent·e a forcément une brigade", "X")
        self.refuse(a, t, "référent")


# ------------------------------------------------ quartiers et brigades
class UC_BKO_08(Clip):
    uc, titre, api = "UC-BKO-08", "Créer / modifier un quartier", "POST /districts"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex crée un quartier", "C")
        self.line(w, "Endoume", C, True)
        self.line(w, "7e arrondissement")
        self.button(w, "Enregistrer")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("districts", [("nom", 2.3), ("arrond.", 2.0)])
        self.add_row(t, ["Endoume", "7e"], w)
        self.wipe()
        pos = {"Endoume": (-3.6, .1), "Bompard": (-4.9, 1.6), "Vauban": (-4.6, -1.5)}
        nd = {n: G(m.Circle(radius=.3, fill_color=C if n == "Endoume" else GREY, fill_opacity=1, stroke_width=0),
                   T(n, 30, bold=True)).arrange(m.RIGHT, buff=.2) for n in pos}
        for n, (x, y) in pos.items():
            nd[n].shift(P(x, y) - nd[n][0].get_center())
        show(self, *nd.values())
        self.cap("Alex indique les quartiers voisins", "C")
        t = self.table("districts_districts", [("quartier", 2.3), ("voisin", 2.3)])
        for n in ("Bompard", "Vauban"):
            p, q = nd["Endoume"][0].get_center(), nd[n][0].get_center()
            d = (q - p) / np.linalg.norm(q - p)
            self.play(m.Create(m.Line(p + d * .36, q - d * .36, color=C, stroke_width=7)),
                      nd[n][0].animate.set_fill(C), run_time=.5)
            self.add_row(t, ["Endoume", n], q, n)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("districts", [("nom", 2.2), ("statut", 2.4)], [["Endoume", ("actif", C)]])
        self.cap("Alex archive un quartier déjà utilisé", "U")
        self.change(t, 0, 1, ("archivé", GREY), U, a, "archiver")
        self.wipe()
        a = self.actor("Alex")
        t = self.table("districts", [("nom", 2.2), ("statut", 2.0)], [["Vauban", ("actif", C)]])
        self.cap("Chaque quartier a un nom unique", "X")
        self.refuse(a, t, "Vauban")


class UC_BKO_11(Clip):
    uc, titre, api = "UC-BKO-11", "Ajouter / retirer un·e référent·e", "POST /brigades/{id}/leaders"

    def story(self):
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex cherche un·e référent·e pour Endoume", "R")
        self.line(w, "Membres de la brigade", INK, True)
        self.line(w, "Léa · Inès")
        self.line(w, "Autres membres  +", MUTED)
        self.wipe()
        o = G(m.Circle(radius=1.85, color=C, stroke_width=5).move_to(P(3.6, .35)),
              T("Brigade Endoume", 28, C, bold=True).move_to(P(3.6, -1.95)))
        s, l, i = who("Sam", U, 2.8, .95, 1.5), who("Léa", C, 4.4, .95, 1.5), who("Inès", C, 3.6, -.55, 1.5)
        show(self, o, s, l, i)
        self.cap("Alex nomme Léa référente", "C")
        t = self.table("users_brigades_lead_brigade", [("qui", 1.4), ("brigade", 2.2), ("statut", 1.9)],
                       [["Sam", "Endoume", ("actif", C)], ["Léa", "Vauban", ("active", C)]], side="L")
        self.play(l[0].animate.set_color(U), run_time=.5)
        self.add_row(t, ["Léa", "Endoume", ("active", C)], l[0], "Léa")
        self.cap("Léa garde son autre brigade", "R")
        self.read(t, 1)
        self.cap("Léa reçoit une notification")
        self.notify(P(5.6, 1.9), l[0])
        self.cap("Alex retire Sam et le notifie", "U")
        self.change(t, 0, 2, ("retiré", D))
        self.play(s[0].animate.set_color(C), run_time=.4)
        self.notify(P(1.2, 1.9), s[0])
        self.wipe()
        b = self.table("brigades", [("nom", 2.2), ("référent·e", 2.4), ("statut", 2.0)],
                       [["Endoume", "Léa", ("active", C)]], side="M")
        self.cap("Sans référent·e, la brigade reste active", "U")
        self.change(b, 0, 1, ("aucun·e", D))
        self.wipe()
        a = self.actor("Alex")
        t = self.table("users", [("nom", 1.6), ("statut", 2.6)], [["Noé", ("désactivé", D)]])
        self.cap("Un compte désactivé ne peut être nommé", "X")
        self.refuse(a, t, "référent")


# ------------------------------------------------ commerces (mêmes faits que UC-COM-01 et UC-COM-11)
class UC_BKO_13(Clip):
    uc, titre, api = "UC-BKO-13", "Inviter un commerce partenaire", "POST /shops"

    def story(self):
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex ajoute le commerce de Rose", "C")
        self.line(w, "Le Fournil", SQL, True)
        self.line(w, "12, rue d'Endoume")
        self.line(w, "rose@mail.fr", MUTED)
        self.button(w, "Inviter")
        self.tap(w)
        self.wipe()
        mp = plan(-3.3)
        show(self, mp)
        self.cap("L'adresse donne le quartier", "C")
        pn = pin(SQL, 2.0).move_to(P(-3.0, .8))
        self.play(m.FadeIn(pn, shift=m.DOWN * .8), run_time=.5)
        t = self.table("shops", [("nom", 1.8), ("quartier", 2.05), ("statut", 1.6)])
        self.add_row(t, ["Fournil", "Endoume", ("actif", C)], pn, "Le Fournil")
        self.wipe()
        a = self.actor("Alex")
        r = self.actor("Rose", "R")
        self.cap("Rose reçoit son invitation")
        self.mail(a, r)
        self.cap("Le lien dure sept jours")
        k = G(clock(U, 1.6), T("7 jours", 32, U, bold=True)).arrange(m.DOWN, buff=.2).move_to(P(0, .2))
        show(self, k)
        self.cap("Alex peut renvoyer un nouveau lien", "C")
        hide(self, k)
        self.mail(a, r, C)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("shops", [("nom", 2.3), ("e-mail", 2.8)], [["Le Fournil", "rose@mail.fr"]])
        self.cap("Cet e-mail a déjà un commerce", "X")
        self.refuse(a, t, "rose@mail.fr")


class UC_BKO_14(Clip):
    uc, titre, api = "UC-BKO-14", "Modifier la fiche d'un commerce", "PATCH /shops/{id}"

    def story(self):
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex modifie l'adresse du Fournil", "U")
        self.line(w, "Le Fournil", SQL, True)
        self.line(w, "12, rue d'Endoume")
        self.rewrite(w, 1, "3, rue Vauban", U, True)
        self.button(w, "Enregistrer", U)
        self.tap(w)
        self.wipe()
        mp = plan(-3.3)
        pn = pin(SQL, 2.0).move_to(P(-4.6, .5))
        show(self, mp, pn)
        t = self.table("shops", [("nom", 2.3), ("quartier", 2.2)], [["Le Fournil", "Endoume"]])
        self.cap("Le quartier se recalcule", "U")
        self.play(pn.animate(path_arc=-.8).move_to(P(-1.9, .9)), run_time=.9)
        self.change(t, 0, 1, "Vauban", U, pn, "Vauban")
        self.cap("L'historique garde l'avant et l'après", "C")
        self.audit(t.slot(0))
        self.wipe()
        sw = switch(False).scale(1.7).move_to(P(-3.3, -.2))
        lb = T("Mode confiance", 34, bold=True).move_to(P(-3.3, .9))
        show(self, sw, lb)
        t = self.table("shops", [("nom", 2.3), ("confiance", 2.2)], [["Le Fournil", ("non", GREY)]])
        self.cap("Alex active le mode confiance", "U")
        self.play(m.Transform(sw, switch(True).scale(1.7).move_to(sw)), run_time=.5)
        self.change(t, 0, 1, ("oui", C), U, sw, "oui")
        self.cap("Les commandes se valident sans scan")
        self.wipe()
        a = self.actor("Alex")
        t = self.table("shops", [("nom", 2.3), ("e-mail", 2.8)], [["Café Lulu", "lulu@mail.fr"]])
        self.cap("Cet e-mail a déjà un commerce", "X")
        self.refuse(a, t, "lulu@mail.fr")


# ------------------------------------------------ catalogue et réglages
class UC_BKO_17(Clip):
    uc, titre, api = "UC-BKO-17", "Gérer le catalogue d'articles", "POST /equipment"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex ajoute un article", "C")
        self.line(w, "Gants", C, True)
        self.line(w, "Réutilisable")
        self.line(w, "Alerte sous 10")
        self.button(w, "Enregistrer")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("equipment", [("article", 1.6), ("type", 2.3), ("seuil", 1.2)])
        self.add_row(t, ["Gants", "réutilisable", "10"], w.btn)
        self.wipe()
        self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa voit la question à l'inscription", "R")
        self.line(p, "Dimanche 10 h", MUTED, size=26)
        self.line(p, G(box(.34, .34, CARD, INK, 3, .06), T("J'ai mes gants", 26)).arrange(m.RIGHT, buff=.12))
        self.wipe()
        n = big("12", C, 110).move_to(P(0, .3))
        lb = T("gants en stock", 34, MUTED).move_to(P(0, -1.0))
        show(self, n, lb)
        self.cap("Sous le seuil, l'article porte un badge", "U")
        for v in ("11", "10", "9"):
            q = big(v, D if v == "9" else C, 110).move_to(P(0, .3))
            self.play(m.FadeOut(n, shift=m.UP * .2), m.FadeIn(q, shift=m.UP * .2), run_time=.35)
            n = q
        self.play(m.FadeIn(pill("stock bas", D, 30).move_to(P(2.6, .4)), scale=1.5), run_time=.35)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("equipment", [("article", 2.0), ("statut", 2.3)], [["Gants", ("actif", C)], ["Pinces", ("actif", C)]])
        self.cap("Alex archive les pinces, sans les supprimer", "U")
        self.change(t, 1, 1, ("archivé", GREY), U, a, "archiver")
        self.wipe()
        a = self.actor("Alex")
        t = self.table("equipment", [("article", 2.0), ("statut", 2.0)], [["Gants", ("actif", C)]])
        self.cap("Chaque article a un nom unique", "X")
        self.refuse(a, t, "Gants")


class UC_BKO_18(Clip):
    uc, titre, api = "UC-BKO-18", "Gérer les catégories de déchets", "POST /waste-categories"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex ajoute une catégorie", "C")
        for s in ("Verre", "Plastique"):
            self.line(w, s)
        x = self.line(w, "Mégots", C, True)
        self.cap("Alex règle l'ordre d'affichage", "U")
        v, pl = w.items[0], w.items[1]
        self.play(x.animate(path_arc=2.5).move_to(w.line_at(0)), v.animate.move_to(w.line_at(1)),
                  pl.animate.move_to(w.line_at(2)), run_time=.9)
        w.items = [x, v, pl]
        self.button(w, "Enregistrer")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("waste_categories", [("ordre", 1.3), ("nom", 2.2)], [["2", "Verre"], ["3", "Plastique"]])
        self.add_row(t, ["1", "Mégots"], w.btn, "Mégots")
        self.wipe()
        self.actor("Sam")
        p = self.device("phone")
        self.cap("Sam la voit dans son prochain bilan", "R")
        self.line(p, "Pesée", INK, True)
        self.line(p, "Mégots : 2 kg", C)
        self.line(p, "Verre : 5 kg")
        self.wipe()
        a = self.actor("Alex")
        t = self.table("waste_categories", [("nom", 2.2), ("statut", 2.6)], [["Verre", ("active", C)]])
        self.cap("Alex désactive une catégorie déjà utilisée", "U")
        self.change(t, 0, 1, ("désactivée", GREY), U, a, "désactiver")
        self.cap("Elle reste dans les bilans passés")
        self.wipe()
        a = self.actor("Alex")
        t = self.table("waste_categories", [("nom", 2.2), ("statut", 2.2)], [["Plastique", ("active", C)]])
        self.cap("Chaque catégorie a un nom unique", "X")
        self.refuse(a, t, "Plastique")


class UC_BKO_19(Clip):
    uc, titre, api = "UC-BKO-19", "Régler le poids moyen par sac", "PATCH /data-settings"

    def bags(self, y, kg, tot, col):
        b = G(*[bag(INK, .9) for _ in range(3)]).arrange(m.RIGHT, buff=.25)
        return G(b, T(f"×  {kg} kg", 44, col, bold=True), T(f"=  {tot} kg", 44, INK, bold=True)).arrange(
            m.RIGHT, buff=.6).move_to(P(0, y))

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex règle le poids d'un sac", "U")
        self.line(w, "Poids moyen par sac", INK, True)
        self.line(w, "5 kg")
        self.rewrite(w, 1, "6 kg", U, True)
        self.button(w, "Enregistrer", U)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("settings", [("réglage", 2.9), ("valeur", 1.8)], [["poids par sac", "5 kg"]])
        self.change(t, 0, 1, "6 kg", U, w)
        self.cap("Le journal garde les deux valeurs", "C")
        self.audit(t.slot(0))
        self.wipe()
        show(self, self.bags(1.2, 5, 15, MUTED))
        self.cap("Les anciens bilans ne changent pas")
        n = self.bags(-1.0, 6, 18, U)
        self.cap("Les prochains bilans estimés utilisent 6 kg", "U")
        for x in n:
            show(self, x)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("settings", [("réglage", 2.9), ("valeur", 1.8)], [["poids par sac", "6 kg"]])
        self.cap("Le poids doit être positif", "X")
        self.refuse(a, t, "-2 kg")


class UC_BKO_20(Clip):
    uc, titre, api = "UC-BKO-20", "Saisir le socle historique", "PATCH /data-settings"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex saisit les totaux d'avant l'application", "C")
        self.line(w, "Sorties : 120")
        self.line(w, "Déchets : 85 000 kg")
        self.line(w, "Jeunes : 3 000")
        self.button(w, "Enregistrer")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("historical_counters", [("sorties", 1.6), ("kg", 1.7), ("jeunes", 1.6)])
        self.add_row(t, ["120", "85 000", "3 000"], w.btn, "socle")
        self.audit(w)
        self.wipe()
        s = G(big("85 000 kg", U, 56), T("socle", 30, MUTED)).arrange(m.DOWN, buff=.2).move_to(P(-3, 1.4))
        b = G(big("1 200 kg", C, 56), T("bilans validés", 30, MUTED)).arrange(m.DOWN, buff=.2).move_to(P(3, 1.4))
        pl = big("+", INK, 56).move_to(P(0, s[0].get_center()[1]))
        show(self, s)
        self.cap("Le compteur public additionne tout", "U")
        show(self, pl, b)
        f = lambda v: big(f"{v:,} kg".replace(",", " "), INK, 84).move_to(P(0, -1.1))
        n = f(0)
        show(self, n)
        for k in range(1, 21):
            q = f(int(86200 * (1 - (1 - k / 20) ** 2)))
            self.remove(n)
            self.add(q)
            n = q
            self.wait(.07)
        self.play(m.Indicate(n, color=C, scale_factor=1.1), run_time=.5)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("historical_counters", [("sorties", 1.6), ("kg", 1.7), ("jeunes", 1.6)], [["120", "85 000", "3 000"]])
        self.cap("Le socle refuse un nombre négatif", "X")
        self.refuse(a, t, "-50 kg")


# ------------------------------------------------ sorties et grands événements
class UC_BKO_21(Clip):
    uc, titre, api = "UC-BKO-21", "Gérer la liste des présent·es", "PUT /cleanups/{id}/attendance"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex corrige les présences d'une sortie", "U")

        def li(name, ok):
            k = G(box(.4, .4, CARD, CARD, 0, .01, 0), check(C, .2, 8) if ok else cross(D, .16, 8))
            return gauche(G(k, T(name, 32, bold=True)).arrange(m.RIGHT, buff=.4), 2.0)
        self.line(w, li("Léa", False))
        self.line(w, li("Hugo", True))
        self.rewrite(w, 0, li("Léa", True))
        self.rewrite(w, 1, li("Hugo", False))
        self.button(w, "Enregistrer", U)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("users_cleanups_register", [("qui", 2.2), ("présence", 3.0)],
                       [["Léa", ("absente", GREY)], ["Hugo", ("présent", C)]])
        self.play(*self.put(t, 0, 1, ("présente", C)), *self.put(t, 1, 1, ("absent", GREY)), run_time=.9)
        self.wait(.3)
        self.audit(w)
        self.wipe()
        l, h = who("Léa", C, -4.6, .1, 2.2), who("Hugo", C, -2.2, .1, 2.2)
        show(self, l, h)
        self.cap("Léa gagne 10 points, Hugo les perd", "C")
        t = self.table("point_operations", [("qui", 1.6), ("points", 1.7)])
        self.add_row(t, ["Léa", ("+10", C)], l[0], "+10")
        self.add_row(t, ["Hugo", ("-10", D)], h[0], "-10", D)
        self.cap("Hugo garde son XP et son niveau")
        self.play(m.FadeIn(star(U, .4).move_to(h.get_top() + P(0, .55)), scale=1.6), run_time=.4)
        self.wipe()
        e = G(G(*[person(C, 1.6) for _ in range(4)]).arrange(m.RIGHT, buff=.25), T("×  2 h", 48, INK, bold=True),
              T("=  8 h", 48, U, bold=True)).arrange(m.RIGHT, buff=.6).move_to(P(0, .2))
        show(self, e[0])
        self.cap("Les heures bénévoles se recalculent", "U")
        show(self, e[1])
        show(self, e[2])
        self.wipe()
        v = self.icon(person(GREY), "Sans compte", "L", 2.6)
        t = self.table("point_operations", [("qui", 1.6), ("points", 1.7)], [["Léa", ("+10", C)]])
        self.cap("Sans compte, on ne gagne aucun point", "X")
        self.refuse(v[0], t, "+10")


class UC_BKO_22(Clip):
    uc, titre, api = "UC-BKO-22", "Dater et situer un grand événement", "POST /public-events"

    def calendar(self, x):
        g = G(box(5.0, 3.9, CARD, INK, 3, .12).move_to(P(x, 0)), T("Juin", 32, INK, bold=True).move_to(P(x, 1.5)))
        days = [T(str(k + 1), 26, MUTED).move_to(P(x - 2.0 + .667 * (k % 7), .75 - .68 * (k // 7))) for k in range(28)]
        return g, G(*days)

    def story(self):
        self.actor("Alex")
        cal, days = self.calendar(3.3)
        show(self, cal, days)
        self.cap("Alex choisit la date du grand événement", "C")
        o = m.Circle(radius=.31, color=C, stroke_width=6).move_to(days[19])
        self.play(m.Create(o), days[19].animate.set_color(C), run_time=.6)
        self.wipe()
        a = self.actor("Alex")
        mp = plan(3.3)
        show(self, mp)
        self.cap("Alex place le lieu sur la carte", "C")
        pn = pin(D, 2.2).move_to(P(3.6, -.1))
        self.play(m.FadeIn(pn, shift=m.DOWN), run_time=.5)
        self.play(m.FadeOut(a.g), mp.animate.shift(P(-6.6, 0)), pn.animate.shift(P(-6.6, 0)), run_time=.6)
        self.cap("Le système enregistre l'événement", "C")
        t = self.table("cleanups", [("événement", 2.4), ("date", 1.7), ("lieu", 1.4)])
        self.add_row(t, ["Grand jour", "20 juin", "Prado"], pn, "Grand jour")
        self.wipe()
        self.icon(qr(2.2), "QR de présence", "L")
        ps = G(*[person(C, 1.8) for _ in range(3)]).arrange(m.RIGHT, buff=.4).move_to(P(3.3, .2))
        self.cap("Chacun·e vient librement, sans inscription")
        self.play(m.LaggedStart(*[m.FadeIn(p, shift=m.LEFT) for p in ps], lag_ratio=.3), run_time=1)
        self.wipe()
        a = self.actor("Alex")
        cal, days = self.calendar(3.3)
        show(self, cal, days, m.Circle(radius=.31, color=R, stroke_width=5).move_to(days[14]))
        self.cap("La date doit être future", "X")
        self.refuse(a, P(.8, 0), "2 juin")


class UC_BKO_23(Clip):
    uc, titre, api = "UC-BKO-23", "Associer les brigades concernées", "PUT /public-events/{id}"

    def story(self):
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex coche les brigades participantes", "C")

        def li(s, on):
            b = box(.42, .42, C if on else CARD, C if on else INK, 3, .07)
            g = G(b, *([check("#FFFFFF", .13, 6).move_to(b)] if on else []))
            return gauche(G(g, T(s, 30, bold=on)).arrange(m.RIGHT, buff=.3))
        for s in ("Endoume", "Vauban", "Bompard"):
            self.line(w, li(s, False))
        self.rewrite(w, 0, li("Endoume", True))
        self.rewrite(w, 1, li("Vauban", True))
        self.button(w, "Enregistrer")
        self.tap(w)
        self.wipe()
        f = self.icon(flag(D, 3.2), "Grand jour", "L")
        t = self.table("cleanups_brigades", [("événement", 2.5), ("brigade", 2.2)])
        self.cap("L'événement note ses brigades participantes", "C")
        for n in ("Endoume", "Vauban"):
            self.add_row(t, ["Grand jour", n], f[0], n)
        self.wipe()
        w = self.device("web", "M")
        self.cap("Le système liste le matériel à préparer", "R")
        self.line(w, "À préparer", INK, True)
        self.line(w, "40 paires de gants")
        self.line(w, "15 pinces")
        self.wipe()
        show(self, G(bell(GREY, 4), cross(D, .9, 16)).move_to(P(0, .2)))
        self.cap("L'application n'envoie aucune notification")
        self.wipe()
        a = self.actor("Alex")
        t = self.table("brigades", [("nom", 2.3), ("statut", 2.7)], [["Samatan", ("en création", U)]])
        self.cap("Seules les brigades actives participent", "X")
        self.refuse(a, t, "Samatan")


class UC_BKO_24(Clip):
    uc, titre, api = "UC-BKO-24", "Consulter le stock de matériel", "GET /equipment/inventory"

    def story(self):
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex ouvre l'inventaire", "R")
        self.line(w, "Inventaire", INK, True)
        self.wipe()
        x0 = -1.9
        self.play(m.Create(m.Line(P(x0, -2.0), P(x0, 2.0), color=GREY, stroke_width=3)), run_time=.3)
        self.cap("Alex voit le stock central", "R")
        for k, (n, l, v, col) in enumerate((("Gants", 5.0, "42", C), ("Sacs", 3.3, "28", C), ("Pinces", -.6, "-3", D))):
            y = 1.3 - 1.3 * k
            lb = T(n, 34, INK, bold=True).move_to(P(0, y)).align_to(P(-5.6, 0), m.LEFT)
            b = box(abs(l), .7, col, col, 0, .06).move_to(P(x0 + l / 2, y))
            vt = T(v, 36, col, bold=True).move_to(P(x0 + max(l, 0) + .6, y))
            self.play(m.FadeIn(lb), m.GrowFromPoint(b, P(x0, y)), m.FadeIn(vt), run_time=.5)
        self.cap("Un stock négatif signale un écart", "R")
        self.play(m.Indicate(vt, color=D, scale_factor=1.5), run_time=.7)
        self.wipe()
        t = self.table("users_cleanups_equipment_lend", [("brigade", 2.4), ("sortis", 1.8), ("rendus", 1.8)],
                       [["Endoume", "20", "20"], ["Vauban", "12", "9"]], side="M")
        self.cap("Alex compare les brigades", "R")
        self.read(t, 1)
        self.cap("Vauban n'a pas rendu trois articles", "R")
        self.play(m.Indicate(t.rows[1].cells[2], color=D, scale_factor=1.4), run_time=.6)


class UC_BKO_25(Clip):
    uc, titre, api = "UC-BKO-25", "Gérer les niveaux", "PUT /levels/{number}"

    def story(self):
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex ouvre les niveaux", "R")
        self.line(w, "Niveaux", INK, True)
        self.wipe()
        pal = [C, R, U, SQL, D]
        ds = [m.Dot(P(-4.95 + 1.1 * (k // 5), -1.75 + .85 * (k % 5)), radius=.24, color=pal[(k // 5) % 5]) for k in range(50)]
        self.play(m.LaggedStart(*[m.FadeIn(d, scale=.4) for d in ds], lag_ratio=.03), run_time=1.5)
        self.cap("50 niveaux existent, cinq par espèce", "R")
        x = ds[12]
        self.play(*[d.animate.set_opacity(.2) for d in ds if d is not x], x.animate.scale(1.6), run_time=.6)
        self.wipe()
        w = self.device("web", "L")
        oct_ = m.Dot(radius=.28, color=U)
        self.line(w, "Niveau 13", MUTED)
        self.line(w, "Poulpe")
        self.line(w, oct_)
        t = self.table("levels", [("n°", .9), ("nom", 2.6), ("seuil XP", 1.8)], [["13", "Poulpe", "900"]])
        self.cap("Alex change le nom et l'illustration", "U")
        self.rewrite(w, 1, "Poulpe rusé", U, True)
        self.rewrite(w, 2, star(U, .32))
        self.button(w, "Enregistrer", U)
        self.tap(w)
        self.change(t, 0, 1, "Poulpe rusé", U, w)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("levels", [("n°", .9), ("nom", 2.6), ("seuil XP", 1.8)], [["13", "Poulpe rusé", "900"]])
        self.cap("Alex ne peut pas changer les seuils", "X")
        self.refuse(a, t, "500 XP")
