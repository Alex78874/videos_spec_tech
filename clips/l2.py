"""L2 : brigades."""
from base import *


def pale(c, w, h, op=.18):
    return box(w, h, c, c, 0, .12, op)


def bubble(s, color=C):
    t = T(s, 26, INK)
    b = pale(color, t.width + .4, .56, .22)
    return G(b, t.move_to(b))


def speech(color=R, s=1.0):
    """Pictogramme du chat."""
    return G(m.Polygon(P(-.35, -.3), P(0, -.3), P(-.4, -.7), fill_color=color, fill_opacity=1, stroke_width=0),
             box(1.3, .85, color, color, 0, .2),
             *[m.Dot(P(x, 0), radius=.09, color="#FFFFFF") for x in (-.3, 0, .3)]).scale(s)


def give(clip, t, i, p, label):
    """Une copie de la ligne i, lue, part vers l'écran p (même si la table a trois lignes)."""
    clip.read(t, i)
    k = clip._tok(label, R, P(t.x + t.w, t.ry(i)))
    clip.play(k.animate(path_arc=.3).move_to(p.at), run_time=.7)
    clip.play(m.FadeOut(k), run_time=.2)


class Bri(Clip):
    def ring(self, x=0, n=6, rad=1.55):
        """Une brigade : ses membres en cercle. Rend (cercle, membres)."""
        c = m.Circle(radius=rad, color=LINE, stroke_width=5).move_to(P(x, -.05))
        ps = []
        for k in range(n):
            a = m.PI / 2 + k * 2 * m.PI / n
            ps.append(person(C, 1.5).move_to(P(x + rad * np.cos(a), -.05 + rad * np.sin(a))))
        self.play(*[m.FadeIn(o) for o in (c, *ps)], run_time=.5)
        return c, ps

    def bells(self, ps):
        """Chaque membre reçoit une cloche."""
        bs = [bell(U, 1.0).move_to(p.get_center() + P(.62, .35)) for p in ps]
        self.play(m.LaggedStart(*[m.FadeIn(b, scale=.4) for b in bs], lag_ratio=.2), run_time=1.0)
        self.wait(.5)
        return bs

    def crowd(self, n=4, y=0):
        ps = [person(C, 2.2).move_to(P((k - (n - 1) / 2) * 2.2, y)) for k in range(n)]
        self.play(*[m.FadeIn(p, shift=m.UP * .12) for p in ps], run_time=.45)
        return ps


class UC_BRI_01(Bri):
    uc, titre, api = "UC-BRI-01", "Rejoindre une brigade", "POST /brigades/{id}/membership"

    def story(self):
        self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa choisit une brigade")
        x, y = p.at[0], p.at[1] + .65
        land = box(2.6, 2.4, "#E4EEDD", LINE, 0, .05).move_to(P(x, y))
        sea = m.Polygon(P(x - 1.3, y - 1.2), P(x + 1.3, y - 1.2), P(x + .5, y - .5), P(x - .4, y - .1), P(x - 1.3, y + .7),
                        fill_color="#BBD7EE", fill_opacity=1, stroke_width=0)
        self.play(m.FadeIn(land), m.FadeIn(sea), run_time=.35)
        pins = [pin(C, 1.2).move_to(P(x + .75, y + .75)), pin(C, 1.2).move_to(P(x + .1, y + .3)),
                pin(R, 1.2).move_to(P(x - .5, y - .65))]
        self.play(m.LaggedStart(*[m.FadeIn(q, shift=m.DOWN * .3) for q in pins], lag_ratio=.3), run_time=.7)
        self.play(m.Indicate(pins[1], color=C, scale_factor=1.6), run_time=.6)
        t = T("Endoume", 30, bold=True).move_to(p.at + P(0, -.98))
        self.play(m.FadeIn(t), run_time=.3)
        self.button(p, "Rejoindre")
        self.tap(p)
        self.wipe()

        self.offline("rejoindre", ("users_brigades_join", [("membre", 2.2), ("brigade", 2.6)]), [["Noé", "Endoume"]],
                     lambda t: (self.cap("Léa rejoint la brigade Endoume", "C"), self.add_row(t, ["Léa", "Endoume"])))
        self.wipe()

        self.actor("Léa")
        p = self.device("phone")
        self.cap("Le chat de la brigade s'ouvre")
        self.line(p, "Endoume", bold=True)
        self.line(p, bubble("Bienvenue !"))
        self.line(p, bubble("Salut Léa !", R))
        self.wipe()

        self.actor("Sam")
        p = self.device("phone")
        self.cap("Sam lit les arrivées du jour", "R")
        self.line(p, "Arrivées", bold=True)
        self.line(p, "chartes validées", MUTED, size=26)
        for n, ic in (("Léa", check(C, .18, 8)), ("Noé", cross(D, .14, 8))):
            self.line(p, G(T(n, 30), ic).arrange(m.RIGHT, buff=.5))
        self.wipe()

        t = self.table("brigades", [("nom", 2.5), ("statut", 3.0)], [["Montredon", ("en fermeture", U)]])
        a = self.actor("Léa")
        self.cap("Une brigade qui ferme ne recrute plus", "X")
        self.refuse(a, t, "rejoindre")


class UC_BRI_02(Bri):
    uc, titre, api = "UC-BRI-02", "Quitter une brigade", "POST /brigades/{id}/departure"

    def story(self):
        self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa quitte sa brigade")
        self.line(p, "Pourquoi ?", bold=True)
        i = self.line(p, "Déménagement", size=26)
        self.line(p, "Autre", MUTED, size=26)
        hl = pale(U, 2.6, .55, .3).move_to(i)
        self.play(m.FadeIn(hl), run_time=.3)
        self.button(p, "Quitter", D)
        self.tap(p)
        self.wipe()

        self.offline("quitter", ("users_brigades_join", [("membre", 1.8), ("départ", 3.4)]), [["Léa", ""]],
                     lambda t: self.change(t, 0, 1, "déménagement"))
        self.wipe()

        c, ps = self.ring(x=-3.6, rad=1.5)
        ch = speech(R, 1.1).move_to(c)
        self.play(m.FadeIn(ch), run_time=.3)
        t = self.table("users_cleanups_register", [("sortie", 2.3), ("inscription", 2.8)],
                       [["3 mai", ("présente", C)], ["20 juin", ("inscrite", C)]])
        self.cap("Léa perd l'accès au chat", "U")
        self.play(ps[5].animate.set_color(GREY).shift(P(1.2, .4)), run_time=.8)
        self.play(m.FadeOut(ps[5], shift=m.RIGHT * .4), run_time=.4)
        self.cap("Ses sorties à venir s'annulent", "U")
        self.change(t, 1, 1, ("annulée", D))
        self.wipe()

        t = self.table("brigades", [("nom", 2.5), ("référent·e", 2.5)], [["Endoume", "Sam"]])
        a = self.actor("Sam")
        self.cap("Sam doit d'abord être remplacé·e", "X")
        self.refuse(a, t, "quitter")
        self.wipe()

        a = self.actor("Sam")
        w = self.device("web")
        self.cap("Alex reçoit l'alerte au back-office")
        self.notify(a, w, D)
        self.line(w, "Référent·e à remplacer", D, True)
        self.line(w, "Sam, Endoume")


class UC_BRI_03(Bri):
    uc, titre, api = "UC-BRI-03", "Ajouter ou retirer un membre", "POST /brigades/{id}/members"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex ajoute Léa à une brigade", "C")
        self.line(w, "Membres d'Endoume", bold=True)
        self.line(w, "Recherche : lé")
        self.rewrite(w, 1, "Recherche : léa")
        self.button(w, "Ajouter")
        self.tap(w)
        self.slide(w, "L", a)
        cols = [("membre", 1.7), ("arrivée", 1.9), ("départ", 1.9)]
        t = self.table("users_brigades_join", cols, [["Noé", "3 mars", ""]])
        self.add_row(t, ["Léa", "8 mai", ""], w)
        self.audit(t)
        self.wipe()

        a = self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa reçoit une notification")
        b = bell(U, 1.8).move_to(p.at + P(0, 1.3))
        self.play(m.FadeIn(b, scale=.5), run_time=.3)
        self.play(m.Rotate(b, .35), run_time=.12)
        self.play(m.Rotate(b, -.7), run_time=.2)
        self.play(m.Rotate(b, .35), run_time=.12)
        n = G(T("Te voilà dans", 28), T("la brigade", 28), T("Endoume", 30, bold=True)).arrange(m.DOWN, buff=.2).move_to(p.at + P(0, -.2))
        self.play(m.FadeIn(n), run_time=.3)
        self.wait(.8)
        self.wipe()

        t = self.table("users_brigades_join", cols, [["Noé", "3 mars", ""], ["Léa", "8 mai", ""]])
        a = self.actor("Alex")
        self.cap("Alex retire Noé", "U")
        self.change(t, 0, 2, "9 mai", D, src=a, label="retirer")
        self.audit(t)
        self.cap("Léa est déjà membre", "X")
        self.refuse(a, t, "Léa")


class UC_BRI_04(Bri):
    uc, titre, api = "UC-BRI-04", "Créer une brigade", "POST /brigades"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex crée une brigade verte", "C")
        ty = G(pill("verte", C, 28), pill("bleue", R, 28)).arrange(m.RIGHT, buff=.4)
        self.line(w, ty)
        self.play(ty[1].animate.set_opacity(.25), run_time=.4)
        self.line(w, "Nom : Endoume")
        self.line(w, "Quartier : Endoume")
        self.button(w, "Enregistrer")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("brigades", [("nom", 2.3), ("statut", 2.8)])
        self.add_row(t, ["Endoume", ("en création", U)], w, "Endoume")
        self.audit(t)
        self.cap("Son chat naît avec elle", "C")
        self.play(m.FadeOut(w.all()), run_time=.3)
        ch = self.table("conversations", [("chat", 3.9)], side="L")
        self.add_row(ch, ["Brigade Endoume"], t, "chat")
        self.link(ch, 0, t, 0)
        self.wipe()

        self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa ne la voit pas encore")
        self.line(p, "Brigades", bold=True)
        self.line(p, bubble("Vieux-Port"))
        self.line(p, bubble("Le Roucas"))
        self.wipe()

        t = self.table("brigades", [("quartier", 2.3), ("statut", 2.8)], [["Endoume", ("active", C)]])
        a = self.actor("Alex")
        self.cap("Un quartier n'a qu'une brigade verte", "X")
        self.refuse(a, t, "Endoume")


class UC_BRI_05(Bri):
    uc, titre, api = "UC-BRI-05", "Modifier une brigade", "PATCH /brigades/{id}"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex renomme la brigade", "U")
        self.line(w, "Nom : Endoume")
        self.line(w, "Statut : en création")
        self.rewrite(w, 0, "Nom : Le Roucas", U, True)
        self.button(w, "Enregistrer", U)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("brigades", [("nom", 2.5), ("statut", 2.8)], [["Endoume", ("en création", U)]])
        self.change(t, 0, 0, "Le Roucas", src=w)
        self.audit(t)
        self.cap("Alex ouvre la brigade", "U")
        self.rewrite(w, 1, "Statut : active", C, True)
        self.tap(w)
        self.change(t, 0, 1, ("active", C), C, src=w)
        self.wipe()

        self.cap("Les membres reçoivent une notification")
        self.bells(self.crowd())
        self.wipe()

        self.cap("Le statut suit toujours ce cycle")
        ps = [pill(s, c, 28) for s, c in (("en création", U), ("active", C), ("en fermeture", U), ("fermée", GREY))]
        G(*ps).arrange(m.RIGHT, buff=1.05).move_to(P(0, .1))
        self.play(m.FadeIn(ps[0]), run_time=.3)
        for i in range(3):
            ar = m.Arrow(ps[i].get_right(), ps[i + 1].get_left(), color=INK, stroke_width=5, buff=.12)
            self.play(m.GrowArrow(ar), m.FadeIn(ps[i + 1]), run_time=.45)
        b1 = m.CurvedArrow(ps[2].get_top() + P(0, .12), ps[1].get_top() + P(0, .12), angle=m.PI / 2, color=MUTED, stroke_width=5)
        b2 = m.CurvedArrow(ps[3].get_bottom() + P(0, -.12), ps[0].get_bottom() + P(0, -.12), angle=-m.PI / 3.2, color=MUTED, stroke_width=5)
        self.play(m.Create(b1), run_time=.5)
        self.play(m.Create(b2), run_time=.7)
        self.wait(.4)
        self.wipe()

        t = self.table("brigades", [("nom", 2.5), ("référent·e", 2.5)], [["Le Roucas", "aucun·e"]])
        a = self.actor("Alex")
        self.cap("Sans référent·e, la brigade n'ouvre pas", "X")
        self.refuse(a, t, "active")


class UC_BRI_06(Bri):
    uc, titre, api = "UC-BRI-06", "Supprimer une brigade", "POST /brigades/{id}/deletion"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex recopie le nom pour supprimer", "U")
        self.line(w, "Raison : doublon")
        self.button(w, "Supprimer", GREY)
        self.line(w, "Nom : …")
        self.rewrite(w, 1, "Nom : Endoume", C, True)
        self.play(w.btn[0].animate.set_fill(D), run_time=.4)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("brigades", [("nom", 2.3), ("statut", 2.5)], [["Endoume", ("active", C)]])
        self.change(t, 0, 1, ("supprimée", D), D, src=w, label="supprimer")
        self.audit(t)
        self.wipe()

        c, ps = self.ring()
        ch = speech(R, 1.2).move_to(c)
        self.play(m.FadeIn(ch), run_time=.3)
        self.cap("Son chat disparaît", "D")
        self.play(m.FadeOut(ch, scale=.3), run_time=.6)
        self.cap("Les membres reçoivent une notification")
        bs = self.bells(ps)
        c0 = c.get_center()
        self.play(m.FadeOut(c), *[m.FadeOut(o, shift=(p.get_center() - c0) * .35)
                                  for p, b in zip(ps, bs) for o in (p, b)], run_time=.9)
        self.wipe()

        t = self.table("cleanups", [("sortie", 2.0), ("brigade", 3.9), ("statut", 2.5)],
                       [["20 juin", "Endoume", ("publiée", C)], ["3 mai", "Endoume", ("terminée", GREY)]], side="M")
        self.cap("Les sorties à venir s'annulent", "U")
        self.change(t, 0, 2, ("annulée", D))
        self.cap("Les sorties passées restent comptées", "U")
        self.change(t, 1, 1, "Brigade supprimée")
        self.wipe()

        a = self.actor("Alex")
        w = self.device("web")
        self.line(w, "Nom : …")
        self.button(w, "Supprimer", GREY)
        self.cap("Un nom mal recopié bloque tout", "X")
        self.refuse(a, w, "Endoum")


class UC_BRI_07(Bri):
    uc, titre, api = "UC-BRI-07", "Modifier les informations de sa brigade", "PATCH /brigades/{id}"

    def story(self):
        self.actor("Sam")
        p = self.device("phone")
        self.cap("Sam met à jour sa brigade", "U")
        self.line(p, "Endoume", bold=True)
        x, y = p.at[0], p.at[1] + .4

        def photo(sky, sun):
            return G(box(2.2, 1.2, sky, sky, 0, .1).move_to(P(x, y)),
                     m.Circle(radius=.18, fill_color=sun, fill_opacity=1, stroke_width=0).move_to(P(x + .6, y + .25)),
                     m.Polygon(P(x - 1, y - .56), P(x - .3, y + .3), P(x + .4, y - .56), fill_color=MUTED, fill_opacity=1, stroke_width=0))
        p1, p2 = photo("#DDD8D0", "#F2EFEA"), photo("#BBD7EE", U)
        d1 = T("Le lundi", 28).move_to(P(x, y - 1.0))
        self.play(m.FadeIn(p1), m.FadeIn(d1), run_time=.4)
        self.play(m.FadeOut(p1), m.FadeIn(p2), run_time=.5)
        d2 = T("Le dimanche", 28, U, bold=True).move_to(d1)
        self.play(m.FadeOut(d1), m.FadeIn(d2), run_time=.4)
        self.button(p, "Enregistrer", U)
        self.tap(p)
        self.wipe()

        q, t = self.offline("fiche", ("brigades", [("nom", 2.2), ("description", 3.0)]), [["Endoume", "Le lundi"]],
                            lambda t: self.change(t, 0, 1, "Le dimanche"))
        self.audit(t)
        self.wipe()

        self.cap("Les membres voient la nouvelle fiche", "R")
        ps = self.crowd(3, -1.2)
        cd = G(box(3.6, 1.5, CARD, LINE, 3, .12), G(T("Endoume", 32, bold=True), T("Le dimanche", 28, U)).arrange(m.DOWN, buff=.2))
        cd.move_to(P(0, 1.2))
        self.play(m.FadeIn(cd, shift=m.DOWN * .12), run_time=.4)
        self.play(m.LaggedStart(*[m.Indicate(o, color=R, scale_factor=1.15) for o in ps], lag_ratio=.3), run_time=1.0)
        self.wipe()

        t = self.table("brigades", [("nom", 2.5), ("statut", 2.5)], [["Endoume", ("active", C)]])
        a = self.actor("Sam")
        self.cap("Sam ne peut pas changer le nom", "X")
        self.refuse(a, t, "Le Roucas")


class UC_BRI_08(Bri):
    uc, titre, api = "UC-BRI-08", "Consulter une brigade", "GET /brigades/{id}"

    def story(self):
        a = self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa cherche une brigade", "R")
        self.line(p, "Brigades", bold=True)
        self.play(m.FadeOut(a.g), run_time=.3)
        t = self.table("brigades", [("nom", 2.5), ("statut", 3.0)],
                       [["Endoume", ("active", C)], ["Montredon", ("en fermeture", U)], ["Le Roucas", ("en création", GREY)]], side="L")
        give(self, t, 0, p, "Endoume")
        self.line(p, bubble("Endoume"))
        give(self, t, 1, p, "Montredon")
        self.line(p, bubble("Montredon", U))
        self.cap("Léa ouvre la fiche d'Endoume", "R")
        self.blank(p)
        self.line(p, "Endoume", bold=True)
        self.line(p, "Avec Sam B.", MUTED)
        self.line(p, "12 membres")
        k = None
        for v in range(0, 413, 59):
            n = T(f"{v} kg", 40, C, bold=True).move_to(p.line_at(3))
            if k is not None:
                self.remove(k)
            self.add(n)
            k = n
            self.wait(.1)
        self.button(p, "Rejoindre")
        self.wait(.6)
        self.wipe()

        t = self.table("brigades", [("nom", 2.5), ("statut", 2.3)], [["Endoume", ("active", C)]])
        a = G(person(GREY, 2.6), T("Sans compte", 34, bold=True)).arrange(m.DOWN, buff=.18).move_to(P(-3.3, .1))
        self.play(m.FadeIn(a), run_time=.4)
        self.cap("Sans compte, personne ne voit les brigades", "X")
        self.refuse(a[0], t, "lire")


class UC_BRI_09(Bri):
    uc, titre, api = "UC-BRI-09", "Fermer une brigade", "POST /brigades/{id}/closure"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex annonce la fermeture de Montredon", "U")
        self.line(w, "Montredon", bold=True)
        self.line(w, "Fermeture : 30 juin")
        self.button(w, "Fermer la brigade", D)
        self.tap(w)
        self.slide(w, "L", a)
        bc = [("nom", 2.5), ("statut", 3.0)]
        t = self.table("brigades", bc, [["Montredon", ("active", C)]])
        self.change(t, 0, 1, ("en fermeture", U), src=w)
        self.wipe()

        self.cap("Les membres reçoivent une notification")
        ps = self.crowd(4, -.7)
        bn = G(box(7.2, .9, U, U, 0, .12), T("Cette brigade va fermer", 34, "#FFFFFF", bold=True)).move_to(P(0, 1.4))
        self.play(m.FadeIn(bn, shift=m.DOWN * .2), run_time=.4)
        self.bells(ps)
        self.wipe()

        cl = self.table("cleanups", [("sortie", 2.2), ("statut", 2.4)], [["20 juin", ("publiée", C)]], side="L")
        t = self.table("brigades", bc, [["Montredon", ("en fermeture", U)]])
        self.cap("Alex annule les sorties à venir", "U")
        self.change(cl, 0, 1, ("annulée", D))
        self.cap("Alex confirme la fermeture", "U")
        self.change(t, 0, 1, ("fermée", GREY))
        self.wipe()

        c, ps = self.ring()
        c0 = c.get_center()
        ch = speech(R, 1.1).move_to(c0)
        self.play(m.FadeIn(ch), run_time=.3)
        self.cap("La brigade perd tous ses membres", "U")
        self.play(m.LaggedStart(*[m.FadeOut(p, shift=(p.get_center() - c0) * .4) for p in ps], lag_ratio=.2), run_time=1.5)
        self.cap("Son chat passe en lecture seule", "U")
        grey = speech(GREY, 1.1).move_to(c0)
        lk = lock(INK, 1.3).move_to(c0 + P(.95, -.75))
        self.play(m.FadeOut(ch), m.FadeIn(grey), m.FadeIn(lk, scale=1.5), run_time=.6)
        self.wipe()

        t = self.table("cleanups", [("sortie", 2.2), ("statut", 2.4)], [["20 juin", ("publiée", C)]])
        a = self.actor("Alex")
        self.cap("Une sortie maintenue empêche la fermeture", "X")
        self.refuse(a, t, "fermer")


class UC_BRI_10(Bri):
    uc, titre, api = "UC-BRI-10", "Suivre l'activité des brigades", "GET /brigade-monitoring"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex suit l'activité des brigades", "R")
        self.line(w, "Endoume : kilos", bold=True)
        self.play(m.FadeOut(a.g), run_time=.3)
        t = self.table("reports", [("bilan", 2.2), ("statut", 2.4)], [["3 mai", ("validé", C)], ["20 juin", ("à valider", GREY)]], side="L")
        self.cap("Seuls les bilans validés comptent", "R")
        self.read(t, 0, w, "40 kg")
        bars, labs = [], []
        for k, (h, n) in enumerate(((.5, "J"), (.8, "F"), (.65, "M"), (1.0, "A"), (1.35, "M"))):
            x = w.at[0] + (k - 2) * .8
            bars.append(box(.5, h, C, C, 0, .05).move_to(P(x, -.5 + h / 2)))
            labs.append(T(n, 26, MUTED).move_to(P(x, -.8)))
        w.items += bars + labs
        self.play(*[m.FadeIn(n) for n in labs], run_time=.3)
        self.play(m.LaggedStart(*[m.GrowFromEdge(b, m.DOWN) for b in bars], lag_ratio=.2), run_time=1.2)
        self.wait(.4)
        self.cap("Alex exporte ces chiffres", "C")
        self.button(w, "Exporter")
        self.tap(w)
        self.slide(w, "L", t)
        e = self.table("data_export_requests", [("export", 2.4), ("statut", 2.2)])
        self.add_row(e, ["suivi.csv", ("prêt", C)], w)
        self.audit(e)
        self.wipe()

        a = self.actor("Sam")
        w = self.device("web")
        self.line(w, "Suivi des brigades", bold=True)
        self.cap("Sam n'accède pas au suivi", "X")
        self.refuse(a, w, "lire")
