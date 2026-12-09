"""Lot 6 : commerçant·es."""
from base import *

AUVENT = "#C9512F"


def boutique(color=AUVENT, s=1.0):
    """Une devanture : auvent rayé, vitrine, porte."""
    mur = box(2.0, 1.3, CARD, INK, 4, .04)
    n = 6
    auv = G(*[m.Polygon(P(-1.0 + 2 * i / n, .65), P(-1.0 + 2 * (i + 1) / n, .65), P(-1.2 + 2.4 * (i + 1) / n, .2),
                        P(-1.2 + 2.4 * i / n, .2), fill_color=color if i % 2 == 0 else "#FFFFFF", fill_opacity=1,
                        stroke_color=color, stroke_width=2) for i in range(n)])
    vit = box(.95, .5, "#DCEAF5", INK, 3, .04).move_to(P(-.35, -.2))
    porte = box(.45, .75, color, INK, 3, .04).move_to(P(.6, -.27))
    return G(mur, auv, vit, porte).scale(s)


def carte(x=0.0, w=5.2, h=4.2):
    """Un plan de ville : terre, rues, mer."""
    terre = box(w, h, "#E9EFE2", LINE, 3, .15)
    mer = m.Polygon(P(-w / 2 + .05, -h / 2 + .05), P(w / 2 - .05, -h / 2 + .05), P(w / 2 - .05, -h / 2 + .45), P(.4, -h / 2 + .7),
                    P(-.9, -h / 2 + .5), P(-w / 2 + .05, -h / 2 + 1.1), fill_color="#BFD9EA", fill_opacity=1, stroke_width=0)
    rue = lambda a, b: m.Line(a, b, color="#FFFFFF", stroke_width=10)
    return G(terre, rue(P(-w / 2 + .1, .75), P(w / 2 - .1, 1.05)), rue(P(-w / 2 + .1, -.55), P(w / 2 - .1, -.3)),
             rue(P(-1.1, -h / 2 + .8), P(-.8, h / 2 - .1)), rue(P(1.2, -h / 2 + .7), P(1.0, h / 2 - .1)), mer).move_to(P(x, 0))


def deux_quartiers(x=0.0, w=8.4, h=4.2):
    """Deux quartiers voisins, Endoume et Vauban."""
    a = box(w / 2 - .1, h, "#E3EFE6", C, 3, .15).move_to(P(x - w / 4, 0))
    b = box(w / 2 - .1, h, "#E6EDF6", R, 3, .15).move_to(P(x + w / 4, 0))
    na = T("Endoume", 32, C, bold=True).move_to(a.get_center() + P(0, 1.5))
    nb = T("Vauban", 32, R, bold=True).move_to(b.get_center() + P(0, 1.5))
    return G(a, b, na, nb)


def viseur(w=1.9, color=C):
    k, g = w / 2, G()
    for sx in (-1, 1):
        for sy in (-1, 1):
            v = m.VMobject(stroke_color=color, stroke_width=7, fill_opacity=0)
            v.set_points_as_corners([P(sx * k, sy * (k - .45)), P(sx * k, sy * k), P(sx * (k - .45), sy * k)])
            g.add(v)
    return g


def photo(s=1.0):
    return G(box(.9, .68, "#DCEAF5", INK, 3, .05), m.Dot(P(.2, .14), radius=.08, color=U),
             m.Polygon(P(-.38, -.27), P(-.1, .08), P(.18, -.27), fill_color=C, fill_opacity=1, stroke_width=0)).scale(s)


def cookie(s=1.0):
    return G(m.Circle(radius=.45, fill_color="#C98F4E", fill_opacity=1, stroke_color="#8A5A2B", stroke_width=4),
             *[m.Dot(P(x, y), radius=.07, color="#5A3719") for x, y in ((-.18, .15), (.15, .2), (.02, -.08), (-.2, -.2), (.24, -.16))]).scale(s)


def billet(s=1.0):
    return G(box(1.1, .6, "#DFF0E6", C, 4, .06), m.Circle(radius=.17, color=C, stroke_width=4)).scale(s)


class Commerce(Clip):
    def pop(self, *ms, rt=.45):
        self.play(*[m.FadeIn(x, shift=m.UP * .12) for x in ms], run_time=rt)

    def poser(self, p, rt=.6):
        """Une épingle tombe sur la carte."""
        self.play(m.FadeIn(p, shift=m.DOWN * .7), run_time=rt)

    def toucher(self, p):
        dot = m.Circle(radius=.2, fill_color=INK, fill_opacity=.4, stroke_width=0).move_to(p)
        self.play(m.FadeIn(dot), run_time=.2)
        self.play(m.FadeOut(dot, scale=2), run_time=.4)

    def scan(self, capt, seed=4):
        """Léa montre son QR code, Rose le scanne. Rend les deux téléphones et le QR code de Léa."""
        a, b = self.device("phone", "L"), self.device("phone", "R")
        self.line(a, "Léa", C, True, 32)
        q = qr(1.7, seed).move_to(a.at + P(0, -.2))
        self.pop(q)
        self.cap(capt)
        self.line(b, "Rose", SQL, True, 32)
        v = viseur(2.1).move_to(b.at + P(0, -.2))
        self.pop(v)
        cp = q.copy()
        self.play(cp.animate.move_to(v), run_time=.9)
        ray = m.Line(P(-.95, 0), P(.95, 0), color=C, stroke_width=7).move_to(v.get_center() + P(0, .9))
        self.play(m.FadeIn(ray), run_time=.15)
        self.play(ray.animate.shift(P(0, -1.8)), run_time=.7)
        self.play(m.FadeOut(ray), m.FadeOut(v), m.FadeOut(cp), run_time=.3)
        return a, b, q


class UC_COM_01(Commerce):
    uc, titre, api = "UC-COM-01", "Créer un commerce", "POST /shops"

    def story(self):
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex ajoute un commerce", "C")
        self.line(w, "Le Fournil", AUVENT, True)
        self.line(w, "12, rue d'Endoume")
        self.line(w, "rose@mail.fr")
        self.button(w, "Enregistrer")
        self.tap(w)
        self.wipe()
        q = deux_quartiers()
        self.pop(q)
        self.cap("L'adresse donne le quartier")
        p = pin(AUVENT, 2.2).move_to(P(-2.1, -.2))
        self.poser(p)
        self.play(m.Indicate(q[2], color=C), run_time=.6)
        self.wipe()
        b = self.icon(boutique(), "Le Fournil", "L", 1.2)
        t = self.table("shops", [("nom", 1.8), ("quartier", 2.05), ("statut", 1.6)])
        self.cap("Le commerce devient actif", "C")
        self.add_row(t, ["Fournil", "Endoume", ("actif", C)], b)
        self.wipe()
        t = self.table("verification_tokens", [("e-mail", 2.8), ("pour", 2.4)], side="L")
        r = self.actor("Rose", "R")
        self.cap("Rose reçoit une invitation", "C")
        self.add_row(t, ["rose@mail.fr", ("invitation", C)])
        self.mail(t, r)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("shops", [("nom", 2.2), ("e-mail", 2.8)], [["Le Fournil", "rose@mail.fr"]])
        self.cap("Cet e-mail a déjà un commerce", "X")
        self.refuse(a, t, "rose@mail.fr")


class UC_COM_11(Commerce):
    uc, titre, api = "UC-COM-11", "Modifier un commerce (back-office)", "PATCH /shops/{id}"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.line(w, "Le Fournil", AUVENT, True)
        self.line(w, "12, rue d'Endoume")
        self.cap("Alex change l'adresse du commerce", "U")
        self.rewrite(w, 1, "3, rue Vauban", U, True)
        self.button(w, "Enregistrer", U)
        self.tap(w)
        self.wipe()
        q = deux_quartiers()
        p = pin(AUVENT, 2.2).move_to(P(-2.1, -.2))
        self.pop(q, p)
        self.cap("Le commerce change de quartier", "U")
        self.play(p.animate(path_arc=-1.0).move_to(P(2.1, -.2)), run_time=1.1)
        self.play(m.Indicate(q[3], color=R), run_time=.6)
        self.wipe()
        b = self.icon(boutique(), "Le Fournil", "L", 1.2)
        t = self.table("shops", [("adresse", 2.9), ("quartier", 2.2)], [["r. d'Endoume", "Endoume"]])
        self.cap("L'historique garde la modification", "U")
        self.play(*self.put(t, 0, 0, "rue Vauban"), *self.put(t, 0, 1, "Vauban"), run_time=.8)
        self.audit(t)
        self.wipe()
        t = self.table("shops", [("nom", 2.2), ("e-mail", 2.8)], [["Le Fournil", "rose@mail.fr"]], side="L")
        n = self.icon(person(SQL, 2.6), "nouvel e-mail", "R")
        self.cap("Alex change l'e-mail : nouvelle invitation", "U")
        self.change(t, 0, 1, "rose@pro.fr")
        self.mail(t, n)
        self.wipe()
        q = deux_quartiers()
        self.pop(q)
        self.cap("L'adresse est introuvable", "X")
        p = pin(GREY, 2.2).move_to(P(-2.1, -.2))
        self.poser(p)
        self.play(p.animate.move_to(P(2.1, -.2)), run_time=.6)
        self.play(p.animate.move_to(P(0, -.2)), run_time=.5)
        red = pin(X, 2.2).move_to(p)
        self.play(m.FadeOut(p), m.FadeIn(red), m.FadeIn(cross(X, .24, 10).move_to(P(.9, .2)), scale=1.6), run_time=.4)
        self.wait(.5)


class UC_COM_12(Commerce):
    uc, titre, api = "UC-COM-12", "Suspendre ou réactiver un commerce", "POST /shops/{id}/suspension"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex suspend un commerce", "U")
        self.line(w, "Le Fournil", AUVENT, True)
        self.line(w, "Motif : fin du partenariat")
        self.button(w, "Suspendre", U)
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("shops", [("nom", 2.3), ("statut", 2.5)], [["Le Fournil", ("actif", C)]])
        self.change(t, 0, 1, ("suspendu", U), src=w, label="suspendu")
        self.wipe()
        k, p, autres = self.ville()
        tel = self.device("phone", "R")
        self.line(tel, "Léa", C, True, 32)
        e = G(cookie(1.5), T("Cookie offert", 28, bold=True)).arrange(m.DOWN, buff=.3).move_to(tel.at + P(0, -.2))
        self.pop(e)
        self.cap("Le commerce et ses offres disparaissent", "U")
        self.play(m.FadeOut(p, shift=m.UP * .5), run_time=.7)
        self.play(m.FadeOut(e, shift=m.UP * .3), run_time=.7)
        self.wipe()
        b = self.icon(boutique(GREY), "suspendu", "L", 1.2)
        r = self.actor("Rose", "R")
        self.cap("Rose reçoit le motif par e-mail", "U")
        self.mail(b, r)
        self.audit(b)
        self.wipe()
        q = self.icon(qr(2.2), side="L")
        ph = self.device("phone", "R")
        self.line(ph, "Le Fournil", GREY, True)
        ph_l = lock(X, 2.4).move_to(ph.at + P(0, -.2))
        self.pop(ph_l)
        self.cap("Le commerce suspendu ne scanne plus", "X")
        self.refuse(q, ph, "QR code")
        self.wipe()
        k, p, autres = self.ville(False)
        t = self.table("shops", [("nom", 2.3), ("statut", 2.5)], [["Le Fournil", ("suspendu", U)]])
        self.cap("Alex le réactive, tout revient", "U")
        self.change(t, 0, 1, ("actif", C), C)
        self.poser(p)

    def ville(self, avec=True):
        k = carte(-3.3)
        p = pin(AUVENT, 2.2).move_to(P(-3.3, .6))
        o = G(pin(GREY, 1.6).move_to(P(-5.0, .1)), pin(GREY, 1.6).move_to(P(-1.6, -.6)))
        self.pop(k, o, *([p] if avec else []))
        return k, p, o


class UC_COM_02(Commerce):
    uc, titre, api = "UC-COM-02", "Modifier son commerce", "PUT /shops/{id}/storefront"

    def story(self):
        a = self.actor("Rose")
        ph = self.device("phone")
        self.line(ph, boutique(s=.45))
        self.line(ph, "Pain au levain", size=26)
        self.line(ph, "7 h - 18 h")
        self.cap("Rose met sa vitrine à jour", "U")
        self.rewrite(ph, 2, "8 h - 20 h", U, True)
        self.line(ph, photo(.8))
        self.button(ph, "Confirmer", U)
        self.tap(ph)
        self.slide(ph, "L", a)
        t = self.table("shops", [("nom", 2.3), ("horaires", 2.5)], [["Le Fournil", "7 h - 18 h"]])
        self.change(t, 0, 1, "8 h - 20 h", src=ph, label="horaires")
        self.cap("Sa photo rejoint la vitrine", "C")
        self.play(m.FadeOut(t.everything()), run_time=.3)
        t = self.table("shop_photos", [("commerce", 2.4), ("photo", 1.8)], [["Le Fournil", photo(.7)]])
        self.add_row(t, ["Le Fournil", photo(.7)], ph, "photo")
        self.wipe()
        a = self.actor("Rose")
        t = self.table("shops", [("nom", 2.2), ("adresse", 2.8)], [["Le Fournil", G(lock(INK, .8), T("Endoume", 30)).arrange(m.RIGHT, buff=.2)]])
        self.cap("Seul·e l'admin change l'adresse", "X")
        self.refuse(a, t, "adresse")


class UC_COM_03(Commerce):
    uc, titre, api = "UC-COM-03", "Afficher les informations d'un·e commerçant·e", "GET /shops/{id}"

    def story(self):
        a = self.actor("Léa")
        k = carte(3.3)
        ps = [pin(AUVENT, 2).move_to(P(x, y)) for x, y in ((1.8, .2), (3.6, .9), (4.9, -.4))]
        self.pop(k)
        self.cap("Léa choisit un commerce sur la carte", "R")
        self.play(*[m.FadeIn(p, shift=m.DOWN * .7) for p in ps], run_time=.5)
        self.toucher(ps[1].get_center())
        self.play(*[m.FadeOut(x) for x in (a.g, k, ps[0], ps[2])], ps[1].animate.move_to(P(-3.3, 0)), run_time=.6)
        ph = Device("phone", SIDE["L"])
        self.play(m.FadeOut(ps[1]), m.FadeIn(ph.body), run_time=.4)
        t = self.table("shops", [("nom", 2.3), ("horaires", 2.5)], [["Le Fournil", "8 h - 20 h"]])
        self.cap("La fiche montre la vitrine", "R")
        self.read(t, 0, ph, "Le Fournil")
        fiche = [boutique(s=.45), T("Pain au levain", 26), T("8 h - 20 h", 28), T("rue d'Endoume", 26)]
        for i, x in enumerate(fiche):
            ph.items.append(x.move_to(ph.line_at(i)))
        self.pop(*fiche)
        self.wait(.4)
        self.play(m.FadeOut(t.everything()), run_time=.3)
        o = self.table("perks", [("offre", 2.3), ("points", 1.8)], [["Cookie", coin("50")]])
        self.cap("Les offres s'affichent aussi", "R")
        self.read(o, 0)
        o2 = G(cookie(.8), coin("50")).arrange(m.RIGHT, buff=.3).move_to(ph.at + P(0, -1.3))
        self.pop(o2)


class UC_COM_04(Commerce):
    uc, titre, api = "UC-COM-04", "Créer une offre", "POST /shops/{id}/perks"

    def story(self):
        g = G(box(4.6, 3.4, CARD, LINE, 3, .2), cookie(1.8), T("produit offert", 34, bold=True))
        d = G(box(4.6, 3.4, CARD, LINE, 3, .2), T("−20 %", 80, U, bold=True), T("remise", 34, bold=True))
        for x, c in ((-3.0, g), (3.0, d)):
            c[1].move_to(P(0, .4)), c[2].move_to(P(0, -1.15))
            c.move_to(P(x, 0))
        self.pop(g, d)
        self.cap("Rose choisit un type d'offre")
        self.toucher(g.get_center())
        self.play(g[0].animate.set_stroke(C, 8), d.animate.set_opacity(.25), run_time=.4)
        self.wait(.3)
        self.wipe()
        a = self.actor("Rose")
        ph = self.device("phone")
        self.cap("Rose crée son offre", "C")
        self.line(ph, "Cookie offert", C, True)
        self.line(ph, "50 points")
        self.line(ph, "Stock : 20")
        self.line(ph, "Gluten, lait", U)
        self.button(ph, "Publier")
        self.tap(ph)
        self.slide(ph, "L", a)
        t = self.table("perks", [("offre", 1.9), ("stock", 1.4), ("statut", 1.8)])
        self.add_row(t, ["Cookie", "20", ("active", C)], ph)
        self.wipe()
        t = self.table("perks", [("offre", 2.2), ("statut", 2.2)], [["Cookie", ("active", C)]], side="L")
        p2 = self.device("phone", "R")
        self.cap("L'offre paraît aussitôt, sans validation", "C")
        self.read(t, 0, p2, "Cookie")
        self.line(p2, "Léa", C, True, 32)
        self.pop(G(cookie(1.5), coin("50")).arrange(m.DOWN, buff=.3).move_to(p2.at + P(0, -.2)))
        self.wait(.8)
        self.wipe()
        a = self.actor("Rose")
        t = self.table("perks", [("offre", 2.2), ("allergènes", 2.5)])
        self.cap("Rose oublie les allergènes : refus", "X")
        self.refuse(a, t, "Cookie")


class UC_COM_05(Commerce):
    uc, titre, api = "UC-COM-05", "Mettre à jour les offres", "PUT /perks/{id}"

    def story(self):
        a = self.actor("Rose")
        ph = self.device("phone")
        self.line(ph, cookie(.6))
        self.line(ph, "Cookie offert", INK, True)
        self.line(ph, "50 points")
        self.cap("Rose change le prix d'une offre", "U")
        self.rewrite(ph, 2, "80 points", U, True)
        self.button(ph, "Confirmer", U)
        self.tap(ph)
        self.slide(ph, "L", a)
        t = self.table("perks", [("offre", 2.2), ("points", 2.0)], [["Cookie", "50"]])
        self.change(t, 0, 1, "80", src=ph, label="80")
        self.wipe()
        t1 = self.table("contains", [("échange passé", 3.0), ("points", 2.0)], [["Cookie de Léa", "50"]], side="L")
        t2 = self.table("perks", [("offre", 2.2), ("points", 2.0)], [["Cookie", "80"]])
        self.cap("L'échange passé garde son prix", "R")
        lk = lock(INK, 1.1).move_to(P(t1.cx(1) + 1.25, t1.ry(0)))
        self.play(m.FadeIn(lk, scale=1.6), run_time=.5)
        self.read(t1, 0)
        self.wipe()
        a = self.actor("Rose")
        t = self.table("perks", [("offre", 2.2), ("statut", 2.5)], [["Café", ("archivée", GREY)]])
        self.cap("L'offre archivée ne change plus", "X")
        self.refuse(a, t, "prix")


class UC_COM_06(Commerce):
    uc, titre, api = "UC-COM-06", "Archiver ou mettre en pause une offre", "PUT /perks/{id}/status"

    def etal(self, *noms):
        """Le téléphone de Léa, avec les offres proposées."""
        ph = self.device("phone", "L")
        self.line(ph, "Léa", C, True, 32)
        out = {}
        for i, n in enumerate(noms):
            y = .45 - 1.2 * i
            c = G(box(2.2, .95, "#F4F1EB", LINE, 2, .15), T(n, 30, bold=True)).move_to(ph.at + P(0, y))
            out[n] = c
        self.pop(*out.values())
        return out

    def story(self):
        a = self.actor("Rose")
        ph = self.device("phone")
        self.cap("Rose retire une offre")
        self.line(ph, "Cookie offert", INK, True)
        self.line(ph, "Mettre en pause", U, size=26)
        self.line(ph, "Archiver", X, size=26)
        self.button(ph, "Confirmer", U)
        self.tap(ph)
        self.wipe()
        e = self.etal("Cookie", "Café")
        t = self.table("perks", [("offre", 2.0), ("statut", 2.5)], [["Cookie", ("active", C)], ["Café", ("active", C)]])
        self.cap("En pause, l'offre se cache", "U")
        self.change(t, 0, 1, ("en pause", U))
        self.play(m.FadeOut(e["Cookie"], shift=m.RIGHT * .3), run_time=.5)
        self.cap("Rose la réactive, elle revient", "U")
        self.change(t, 0, 1, ("active", C), C)
        self.play(m.FadeIn(e["Cookie"], shift=m.RIGHT * .3), run_time=.5)
        self.cap("Archivée, l'offre part pour toujours", "U")
        self.change(t, 1, 1, ("archivée", GREY))
        self.play(m.FadeOut(e["Café"], shift=m.DOWN * .4), run_time=.6)
        self.wipe()
        a = self.actor("Rose")
        t = self.table("perks", [("offre", 2.0), ("statut", 2.5)], [["Café", ("archivée", GREY)]])
        self.cap("Une offre archivée ne revient pas", "X")
        self.refuse(a, t, "réactiver")


class UC_COM_07(Commerce):
    uc, titre, api = "UC-COM-07", "Réaliser une transaction - produit offert", "POST /transactions/{id}/validation"

    def story(self):
        a, b, q = self.scan("Rose scanne le QR code de Léa")
        self.line(b, cookie(.55))
        self.line(b, "Cookie offert", size=26)
        self.line(b, "50 points", U, True)
        self.cap("Rose valide l'échange", "U")
        self.button(b, "Valider")
        self.tap(b)
        self.play(m.FadeOut(a.all()), m.FadeOut(q), run_time=.3)
        self.slide(b, "L")
        t1 = self.table("transactions", [("échange", 2.2), ("statut", 2.6)], [["Léa", ("en attente", GREY)]])
        self.change(t1, 0, 1, ("validée", C), C)
        self.wipe()
        t3 = self.table("point_operations", [("bénévole", 2.2), ("points", 1.8)], side="L")
        t2 = self.table("perks", [("offre", 2.2), ("stock", 2.0)], [["Cookie", "20"]])
        self.cap("Points et stock changent ensemble", "U")
        row = self._make(t3, ["Léa", ("−50", U)])
        fl = t3.flash(0, C)
        t3.rows.append(row)
        self.play(m.FadeIn(row.g), m.FadeOut(fl), *self.put(t2, 0, 1, "19", U), run_time=.9)
        self.wait(.5)
        self.wipe()
        t = self.icon(boutique(), "Le Fournil", "L", 1.2)
        l = self.actor("Léa", "R")
        self.cap("Léa reçoit une confirmation", "C")
        self.notify(t, l)
        self.wipe()
        ph = self.device("phone", "L")
        self.line(ph, "Léa", C, True, 32)
        q = qr(1.7).move_to(ph.at + P(0, -.1))
        n = T("5:00", 34, MUTED, bold=True).move_to(ph.at + P(0, -1.55))
        b = self.device("phone", "R")
        self.line(b, "Rose", SQL, True, 32)
        v = viseur(2.1).move_to(b.at + P(0, -.2))
        self.pop(q, n, v)
        self.cap("Le QR code expire après cinq minutes", "X")
        for s in ("3:00", "1:00", "0:00"):
            k = T(s, 34, X if s == "0:00" else MUTED, bold=True).move_to(n)
            self.play(m.FadeOut(n), m.FadeIn(k), run_time=.3)
            n = k
        self.play(q.animate.set_fill(X), run_time=.4)
        self.refuse(ph, b, "QR code")


class UC_COM_08(Commerce):
    uc, titre, api = "UC-COM-08", "Réaliser une transaction avec une remise", "POST /transactions/{id}/validation"

    def story(self):
        a, b, q = self.scan("Rose scanne le QR code de Léa", 9)
        self.wipe()
        tk = box(4.4, 4.3, CARD, LINE, 3, .08)
        L = [("Panier", "20 €", INK), ("Remise", "−5 €", C), ("À payer", "15 €", INK)]
        rows = []
        for i, (x, y, c) in enumerate(L):
            yy = 1.3 - 1.1 * i - (.35 if i == 2 else 0)
            rows.append(G(T(x, 36, c, bold=i > 0).move_to(P(0, yy)).align_to(P(-1.8, 0), m.LEFT),
                          T(y, 40, c, bold=True).move_to(P(0, yy)).align_to(P(1.8, 0), m.RIGHT)))
        sep = m.DashedLine(P(-1.8, -.5), P(1.8, -.5), color=GREY, stroke_width=4)
        g = G(tk, *rows, sep).move_to(P(-3.3, 0))
        self.pop(tk)
        self.cap("La remise réduit le prix", "R")
        for x in (rows[0], rows[1], sep, rows[2]):
            self.pop(x, rt=.4)
        r = self.actor("Rose", "R")
        self.cap("Rose encaisse le reste en caisse")
        bl = billet(1.6).move_to(P(-.2, -.9))
        self.play(m.FadeIn(bl), run_time=.3)
        self.play(bl.animate(path_arc=-.5).move_to(P(1.75, .5)), run_time=.8)
        ck = check(C, .4, 12).move_to(P(1.75, 1.4))
        self.play(m.Create(ck), run_time=.4)
        self.wait(.3)
        self.wipe()
        t1 = self.table("transactions", [("échange", 2.2), ("statut", 2.6)], [["Léa", ("en attente", GREY)]], side="L")
        t3 = self.table("point_operations", [("bénévole", 2.2), ("points", 1.8)])
        self.cap("Rose valide, Léa paie 30 points", "U")
        row = t3.make(["Léa", ("−30", U)])
        fl = t3.flash(0, C)
        t3.rows.append(row)
        self.play(*self.put(t1, 0, 1, ("validée", C), C), m.FadeIn(row.g), m.FadeOut(fl), run_time=.9)
        self.wait(.5)
        self.wipe()
        b = self.icon(boutique(), "Le Fournil", "L", 1.2)
        l = self.actor("Léa", "R")
        self.cap("Léa reçoit une confirmation", "C")
        self.notify(b, l)
        self.wipe()
        l = self.actor("Léa", role="niveau 2")
        rem = G(T("−5 €", 70, U, bold=True), T("dès le niveau 3", 32, INK, bold=True),
                G(*[star(U, .28) for _ in range(3)]).arrange(m.RIGHT, buff=.15)).arrange(m.DOWN, buff=.35)
        cadre = G(box(4.4, 3.6, CARD, LINE, 3, .2), rem.move_to(P(0, 0))).move_to(P(3.3, 0))
        self.pop(cadre)
        self.cap("Léa n'a pas le niveau", "X")
        self.refuse(l, cadre, "remise")


class UC_COM_09(Commerce):
    uc, titre, api = "UC-COM-09", "Accéder aux transactions passées", "GET /shops/{id}/transactions"

    def story(self):
        a = self.actor("Rose")
        t = self.table("transactions", [("bénévole", 1.8), ("date", 1.55), ("statut", 2.15)],
                       [["Léa", "3 mai", ("validée", C)], ["Noé", "7 mai", ("annulée", X)], ["Inès", "9 mai", ("validée", C)]])
        self.cap("Rose ouvre son historique", "R")
        self.read(t, 0)
        self.cap("Rose filtre les échanges validés", "R")
        f = pill("validées", C, 30).move_to(P(-3.3, -2.0))
        self.pop(f)
        r = t.rows[1]
        self.play(r.bg.animate.set_opacity(.15), *[c.animate.set_opacity(.15) for c in r.cells], run_time=.6)
        self.wait(.3)
        self.play(m.FadeOut(a.g), m.FadeOut(f), run_time=.3)
        ph = self.device("phone", "L")
        self.cap("Rose ne voit que le prénom", "R")
        self.read(t, 0, ph, "Léa")
        self.line(ph, person(C, 1.1))
        self.line(ph, G(T("Léa", 30, bold=True), box(1.1, .34, GREY, GREY, 0, .06)).arrange(m.RIGHT, buff=.2))
        self.line(ph, "Cookie offert", size=26)
        self.line(ph, "50 points")


class UC_COM_10(Commerce):
    uc, titre, api = "UC-COM-10", "Demander une note de défiscalisation", "POST /shops/{id}/tax-receipts"

    def story(self):
        self.actor("Rose")
        ph = self.device("phone")
        self.cap("Rose demande son justificatif annuel", "C")
        self.line(ph, doc(s=.8))
        self.line(ph, "Année 2026", INK, True)
        self.button(ph, "Demander")
        self.tap(ph)
        self.wipe()
        ks = [cookie(1.2).move_to(P(-4 + 2 * i, 1.0)) for i in range(5)]
        ps = [T("3 €", 34, bold=True).move_to(P(-4 + 2 * i, .05)) for i in range(5)]
        self.pop(*ks, *ps)
        self.cap("Le système compte, sans les échanges annulés", "R")
        cr = cross(X, .5, 12).move_to(ks[3])
        self.play(m.FadeIn(cr, scale=1.6), run_time=.4)
        self.wait(.3)
        self.play(*[m.FadeOut(x, shift=m.DOWN * .4) for x in (cr, ks[3], ps[3])], run_time=.5)
        s = T("4 × 3 €  =  12 €", 64, C, bold=True).move_to(P(0, -1.3))
        self.pop(s)
        self.wait(.4)
        self.wipe()
        t = self.table("tax_receipts", [("année", 1.5), ("valeur", 1.5), ("statut", 2.4)])
        al = self.actor("Alex")
        self.cap("L'association reçoit la demande", "C")
        self.add_row(t, ["2026", "12 €", ("demandé", U)])
        self.cap("Alex vérifie la valeur", "U")
        self.change(t, 0, 2, ("vérifié", R), R, al, "vérifié")
        self.wipe()
        t = self.table("tax_receipts", [("année", 1.5), ("valeur", 1.5), ("statut", 2.4)], [["2026", "12 €", ("vérifié", R)]])
        su = self.actor("Alex ★", role="super admin")
        self.cap("Le ou la super admin signe", "U")
        self.change(t, 0, 2, ("signé", C), C, su, "signé")
        self.wipe()
        dd = self.icon(G(doc(s=2.4), star(C, .4).move_to(P(.5, -.7))), "signé", "L")
        r = self.actor("Rose", "R")
        self.cap("Rose obtient son justificatif", "R")
        self.play(dd.animate.move_to(P(.6, .2)), run_time=.8)
        self.wipe()
        al = self.actor("Alex")
        t = self.table("tax_receipts", [("année", 1.5), ("valeur", 1.5), ("statut", 2.4)], [["2026", "12 €", ("vérifié", R)]])
        self.cap("Un·e simple admin ne signe pas", "X")
        self.refuse(al, t, "signature")
