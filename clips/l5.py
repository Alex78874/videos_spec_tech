"""Lot 5 : gamification (badges, points, tirage au sort, classements)."""
from base import *

GOLD = "#D9A21B"


def medal(color=C, s=1.0, locked=False):
    """Un badge : ruban, médaille, étoile (ou cadenas si verrouillé)."""
    c = GREY if locked else color
    rub = G(m.Polygon(P(-.42, -.2), P(-.05, -.35), P(-.25, -.95), P(-.4, -.75), P(-.62, -.82), fill_color=c, fill_opacity=.6, stroke_width=0),
            m.Polygon(P(.42, -.2), P(.05, -.35), P(.25, -.95), P(.4, -.75), P(.62, -.82), fill_color=c, fill_opacity=.6, stroke_width=0))
    d = m.Circle(radius=.55, fill_color=c, fill_opacity=1, stroke_color="#FFFFFF", stroke_width=5)
    return G(rub, d, lock("#FFFFFF", .9).move_to(P(0, .02)) if locked else star("#FFFFFF", .34)).scale(s)


def ticket(s="n° 7", color=U):
    b = box(1.7, .8, color, color, 0, .1)
    holes = [m.Dot(P(x, 0), radius=.13, color=BG) for x in (-.85, .85)]
    return G(b, *holes, T(s, 28, "#FFFFFF", bold=True))


class Jeu(Clip):
    def counter(self, v, at, fmt="{}", size=64, color=INK):
        """Nombre qui suit le ValueTracker v."""
        t = m.always_redraw(lambda: T(fmt.format(int(round(v.get_value()))), size, color, bold=True).move_to(at))
        self.add(t)
        return t


class UC_GAM_01(Jeu):
    uc, titre, api = "UC-GAM-01", "Attribuer des badges", "GET /me/points"

    def story(self):
        a = self.actor("Sam")
        p = self.device("phone")
        self.cap("Sam valide la présence de Léa", "U")
        self.line(p, "Ramassage", bold=True)
        ok = check(C, .22, 9)
        self.line(p, G(T("Léa", 30), ok).arrange(m.RIGHT, buff=.4))
        self.wipe()

        # la jauge
        v = m.ValueTracker(400)
        x0, w = -3.4, 6.0
        rail = box(w, .7, "#EFECE6", LINE, 2, .35).move_to(P(x0 + w / 2, -.3))
        fill = box(w * .8, .7, C, C, 0, .35).move_to(P(x0 + w * .4, -.3))
        niv = G(m.Circle(radius=.75, fill_color=GREY, fill_opacity=1, stroke_width=0), T("4", 60, "#FFFFFF", bold=True))
        niv.move_to(P(4.1, -.3))
        lab = T("niveau", 28, MUTED).move_to(P(4.1, .85))
        self.play(*[m.FadeIn(x) for x in (rail, fill, niv, lab)], run_time=.5)
        n = self.counter(v, P(x0 + w / 2, 1.1), "{} XP")
        self.cap("Léa gagne 100 XP", "U")
        tok = pill("+100 XP", C, 28).move_to(P(x0 + w / 2, -1.7))
        self.play(m.FadeIn(tok, scale=.6), run_time=.25)
        self.play(tok.animate.move_to(fill.get_right()), run_time=.6)
        full = box(w, .7, C, C, 0, .35).move_to(rail)
        self.play(m.FadeOut(tok), m.Transform(fill, full), v.animate.set_value(500), run_time=1.1)
        self.cap("Elle atteint le niveau 5", "U")
        five = G(m.Circle(radius=.85, fill_color=GOLD, fill_opacity=1, stroke_width=0), T("5", 66, "#FFFFFF", bold=True)).move_to(niv)
        n.clear_updaters()
        rays = G(*[m.Line(P(4.1, -.3) + .98 * P(np.cos(k), np.sin(k)), P(4.1, -.3) + 1.3 * P(np.cos(k), np.sin(k)), color=GOLD, stroke_width=7)
                   for k in np.arange(12) * np.pi / 6])
        self.play(m.FadeOut(lab), m.FadeOut(niv, scale=.5), m.FadeIn(five, scale=.5), m.FadeIn(rays, scale=.6), run_time=.6)
        goal = T("0 / 200", 30, MUTED).move_to(rail)
        self.play(m.FadeOut(rays, scale=1.15), m.FadeOut(fill, shift=m.LEFT * .6), m.FadeIn(goal), run_time=.6)
        self.wait(.7)

        self.wipe()
        b = medal(GOLD, 1.7).move_to(P(-3.6, .2))
        self.play(m.GrowFromCenter(b), run_time=.5)
        t = self.table("users_badges", [("bénévole", 1.9), ("badge", 3.0)])
        self.cap("Léa débloque le badge du niveau", "C")
        self.add_row(t, ["Léa", "Petite Sardine"], b, "Petite Sardine", GOLD)
        self.play(m.FadeOut(b), run_time=.3)
        l = self.actor("Léa")
        self.cap("L'application prévient Léa")
        self.notify(t, l)
        self.play(m.FadeOut(l.g), run_time=.3)
        x = self.actor("Alex")
        self.cap("Alex récompense aussi un événement", "C")
        self.add_row(t, ["Léa", "Halloween"], x, "Halloween")
        self.cap("Pas deux fois pour la même édition", "X")
        self.refuse(x, t, "Halloween")

        # correction d'une présence annulée : l'XP baisse, jamais sous le seuil du niveau
        self.wipe(x)
        v = m.ValueTracker(560)
        lvl = G(m.Circle(radius=.8, fill_color=GOLD, fill_opacity=1, stroke_width=0), T("5", 62, "#FFFFFF", bold=True)).move_to(P(3.6, -.2))
        self.play(m.FadeIn(lvl), run_time=.3)
        self.counter(v, P(.4, -.2), "{} XP", 72)
        self.cap("Alex annule une présence de Léa", "D")
        tok = pill("−100 XP", D, 28).move_to(P(-2.4, -1.75))
        self.play(m.FadeIn(tok, scale=.6), run_time=.25)
        self.play(tok.animate.move_to(P(.4, -1.75)), run_time=.6)
        self.play(m.FadeOut(tok), v.animate.set_value(500), run_time=.9)
        self.cap("Jamais sous le seuil du niveau 5", "U")
        self.play(m.Indicate(lvl, color=GOLD, scale_factor=1.15), run_time=.6)
        self.wait(.4)


class UC_GAM_02(Jeu):
    uc, titre, api = "UC-GAM-02", "Équiper un badge", "PUT /me/equipped-badge"

    def story(self):
        a = self.actor("Léa")
        self.cap("Léa ouvre sa galerie de badges", "R")
        cols = [C, GOLD, U, None, None, None]
        g = G(*[medal(c or GREY, 1.0, c is None) for c in cols]).arrange_in_grid(rows=2, cols=3, buff=(.75, .6))
        g.move_to(P(2.8, .1))
        self.play(m.LaggedStart(*[m.FadeIn(x, scale=.6) for x in g], lag_ratio=.15), run_time=1.1)
        tick = G(m.Circle(radius=.24, fill_color=C, fill_opacity=1, stroke_color=BG, stroke_width=4), check("#FFFFFF", .11, 5))
        tick.move_to(g[0].get_corner(m.UR) + P(-.05, -.1))
        self.play(m.FadeIn(tick, scale=.5), run_time=.3)
        self.cap("Elle choisit Halloween", "U")
        self.play(m.Indicate(g[2], color=U, scale_factor=1.25), run_time=.7)
        self.wipe()

        t = self.table("users_badges", [("badge", 3.0), ("équipé", 2.1)],
                       [["Petite Sardine", ("oui", C)], ["Halloween", ("non", GREY)]])
        h = medal(U, 1.7).move_to(P(-3.3, .2))
        self.play(m.FadeIn(h, scale=.6), run_time=.4)
        self.cap("Halloween remplace l'ancien badge", "U")
        self.change(t, 1, 1, ("oui", C), C, h, "équiper")
        self.change(t, 0, 1, ("non", GREY))
        self.wipe()

        self.cap("Sa brigade voit le nouveau badge", "R")
        ps = G(*[person(c, 2.3) for c in (GREY, C, GREY, GREY)]).arrange(m.RIGHT, buff=.9).move_to(P(0, .3))
        nm = T("Léa", 32, bold=True).next_to(ps[1], m.DOWN, buff=.25)
        self.play(m.FadeIn(ps), m.FadeIn(nm), run_time=.4)
        b = medal(U, .75).move_to(ps[1].get_top() + P(.15, 1.5))
        self.play(m.FadeIn(b), run_time=.2)
        self.play(b.animate.move_to(ps[1].get_corner(m.DR) + P(.1, .75)), run_time=.6)
        self.wipe()

        l = medal(GREY, 1.7, True).move_to(P(-3.6, .2))
        a = self.actor("Léa", "R")
        self.play(m.FadeIn(l), run_time=.4)
        self.cap("Un badge verrouillé ne s'équipe pas", "X")
        self.refuse(l, a, "équiper")


class UC_GAM_03(Jeu):
    uc, titre, api = "UC-GAM-03", "Créditer des points", "PUT /cleanups/{id}/attendance"

    def story(self):
        a = self.actor("Sam")
        p = self.device("phone")
        self.cap("Sam valide les présences", "U")
        self.line(p, G(T("Léa", 30), check(C, .22, 9)).arrange(m.RIGHT, buff=.5))
        self.line(p, G(T("Tom", 30), cross(D, .18, 8)).arrange(m.RIGHT, buff=.5))
        self.button(p, "Valider")
        self.tap(p)
        self.slide(p, "L", a)
        t = self.table("users_cleanups_register", [("bénévole", 2.3), ("présence", 2.6)],
                       [["Léa", ("inscrite", GREY)], ["Tom", ("inscrit", GREY)]])
        self.change(t, 0, 1, ("présente", C), C, p, "Léa")
        self.change(t, 1, 1, ("absent", D), D)
        self.wipe()

        # la pluie de pièces
        v = m.ValueTracker(40)
        purse = box(3.2, 1.9, CARD, GOLD, 6, .3).move_to(P(-3.6, -.5))
        lab = T("points de Léa", 28, MUTED).move_to(P(-3.6, -1.8))
        self.play(m.FadeIn(purse), m.FadeIn(lab), run_time=.4)
        n = self.counter(v, P(-3.6, -.5), size=80, color=GOLD)
        t = self.table("point_operations", [("motif", 2.3), ("points", 1.4), ("solde", 1.3)])
        self.cap("Léa gagne dix points", "C")
        coins = [coin("", GOLD, .22).move_to(P(-4.9 + 2.6 * (k * 37 % 10) / 9, 2.0)) for k in range(10)]
        self.play(m.LaggedStart(*[m.Succession(m.FadeIn(c, run_time=.1), c.animate(run_time=.5).move_to(P(c.get_center()[0], .2)),
                                               m.FadeOut(c, run_time=.1)) for c in coins], lag_ratio=.12),
                  v.animate.set_value(50), run_time=1.8)
        n.clear_updaters()
        self.add_row(t, ["ramassage", "+10", "50"], P(-3.6, 1.2), "+10", GOLD)
        self.wipe()

        self.cap("Elle gagne aussi 100 XP", "C")
        out = []
        for x, col, big, small in ((-2.6, GOLD, "50 points", "se dépensent"), (2.6, C, "500 XP", "ne baissent jamais")):
            out.append(G(T(big, 60, col, bold=True), T(small, 30, MUTED)).arrange(m.DOWN, buff=.3).move_to(P(x, .9)))
        self.play(m.FadeIn(out[0]), run_time=.4)
        self.play(m.FadeIn(out[1], shift=m.UP * .3), run_time=.5)
        pe = person(C, 1.8).move_to(P(0, -1.4))
        self.play(m.FadeIn(pe), run_time=.3)
        self.notify(P(0, 1.2), pe)
        self.wipe()

        a = self.actor("Alex")
        t = self.table("point_operations", [("motif", 2.3), ("points", 1.4), ("solde", 1.3)], [["tirage", "−50", "0"]])
        self.cap("Alex annule une présence déjà dépensée", "U")
        self.add_row(t, ["annulation", "−10", "−10"], a, "−10", D)
        self.cap("Le solde passe sous zéro, puis remonte", "U")
        self.add_row(t, ["ramassage", "+10", "0"])
        self.wipe()

        a = self.actor("Sam")
        t = self.table("point_operations", [("motif", 2.3), ("points", 1.4), ("solde", 1.3)], [["ramassage", "+10", "50"]])
        self.cap("Une sortie ne rapporte qu'une fois", "X")
        self.refuse(a, t, "+10")


class UC_GAM_04(Jeu):
    uc, titre, api = "UC-GAM-04", "Consulter ses points", "GET /me/points"

    def story(self):
        a = self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa ouvre son portefeuille", "R")
        self.line(p, "50 points", GOLD, True, 36)
        self.slide(p, "L", a)
        t = self.table("point_operations", [("motif", 2.4), ("date", 1.5), ("points", 1.4)],
                       [["ramassage", "10 mai", "+10"], ["commerce", "8 mai", "−20"], ["ramassage", "3 mai", "+10"]])
        self.cap("Les dernières opérations arrivent d'abord", "R")
        for i, (s, c) in enumerate((("10 mai    +10", C), ("8 mai    −20", D), ("3 mai    +10", C))):
            self.read(t, i)
            self.line(p, s, c, True)
        self.cap("Léa filtre ses dépenses", "R")
        g1, g2 = p.items[1], p.items[3]
        self.play(m.FadeOut(g1), m.FadeOut(g2), p.items[2].animate.move_to(p.line_at(1)), run_time=.6)
        p.items = [p.items[0], p.items[2]]
        self.wait(.5)


class UC_GAM_05(Jeu):
    uc, titre, api = "UC-GAM-05", "Créer ou programmer un tirage", "POST /draws"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex crée le tirage de mai", "C")
        self.line(w, "Mai : un kayak", C, True)
        self.line(w, "Ticket : 20 points")
        self.line(w, "Fin : 31 mai")
        self.button(w, "Publier")
        self.tap(w)
        self.slide(w, "L", a)
        cols = [("mois", 1.2), ("lot", 1.6), ("statut", 2.7)]
        t = self.table("draws", cols)
        self.add_row(t, ["mai", "kayak", ("ouvert", C)], w.at + P(0, -.85), "mai")
        self.cap("Les bénévoles l'apprennent aussitôt")
        self.play(m.FadeOut(w.all()), run_time=.3)
        ps = G(*[person(C, 1.7) for _ in range(3)]).arrange(m.RIGHT, buff=.4).move_to(P(-3.6, -.2))
        self.play(m.FadeIn(ps), run_time=.3)
        self.notify(t, ps)
        self.play(m.FadeOut(ps), run_time=.3)

        x = self.actor("Alex")
        self.cap("Alex programme aussi juin", "C")
        self.add_row(t, ["juin", "palmes", ("programmé", GREY)], x, "juin")
        self.cap("Avant l'ouverture, Alex peut le modifier", "U")
        self.change(t, 1, 1, "tuba", U, x, "tuba")
        self.play(m.FadeOut(x.g), run_time=.3)
        # l'éphéméride
        def page(d, mo):
            return G(box(2.6, 2.7, CARD, LINE, 3, .15), box(2.6, .75, D, D, 0, .15).move_to(P(0, .98)),
                     T(mo, 32, "#FFFFFF", bold=True).move_to(P(0, .98)), T(d, 90, INK, bold=True).move_to(P(0, -.3))).move_to(P(-3.3, 0))
        p1, p2 = page("31", "mai"), page("1er", "juin")
        self.play(m.FadeIn(p1), run_time=.3)
        self.cap("Le 1er juin, il s'ouvre seul", "U")
        self.play(m.FadeOut(p1, shift=P(-.6, .5)), m.FadeIn(p2), run_time=.7)
        self.play(*self.put(t, 0, 2, ("clos", GREY), GREY), run_time=.5)
        self.change(t, 1, 2, ("ouvert", C), C)
        self.play(m.FadeOut(p2), run_time=.3)
        x = self.actor("Alex")
        self.cap("Juin a déjà son tirage", "X")
        self.refuse(x, t, "juin")


class UC_GAM_06(Jeu):
    uc, titre, api = "UC-GAM-06", "Participer au tirage au sort", "POST /draws/{id}/tickets"

    def story(self):
        a = self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa tente de gagner un kayak", "C")
        self.line(p, "Tirage de mai", bold=True)
        self.line(p, "Ticket : 20")
        self.line(p, "Solde : 50", GOLD, True)
        self.button(p, "Participer")
        self.tap(p)
        self.wipe()

        d = self.table("draw_tickets", [("ticket", 1.9), ("bénévole", 2.1)], side="L", show=False)
        o = self.table("point_operations", [("motif", 1.6), ("points", 1.5), ("solde", 1.4)], show=False)
        self.play(m.FadeIn(d.frame), m.FadeIn(o.frame), run_time=.4)
        self.cap("Léa échange 20 points contre un ticket", "C")
        k = ticket().move_to(P(d.x + d.w / 2, -1.6))
        c = coin("−20", GOLD, .5).move_to(P(o.x + o.w / 2, -1.6))
        self.play(m.FadeIn(k, scale=.6), m.FadeIn(c, scale=.6), run_time=.4)
        self.wait(.4)
        self.play(k.animate.move_to(d.slot(0)), c.animate.move_to(o.slot(0)), run_time=.8)
        r1 = self.insert_now(d, ["n° 7", "Léa"], C)
        r2 = self.insert_now(o, ["tirage", "−20", "30"], C)
        self.play(m.FadeOut(k), m.FadeOut(c), *r1, *r2, run_time=.7)
        self.link(d, 0, o, 0)
        self.cap("Les deux s'enregistrent, ou aucun")
        self.wait(.4)
        self.wipe()

        p = self.device("phone", "L")
        self.line(p, "Tom", bold=True)
        self.line(p, "Ticket : 20")
        self.line(p, "Solde : 10", D, True)
        b = self.button(p, "Participer", GREY)
        t = self.table("draw_tickets", [("ticket", 1.9), ("bénévole", 2.1)], [["n° 7", "Léa"]])
        self.cap("Il manque dix points à Tom", "X")
        self.refuse(P(-.9, t.ry(0)), t, "ticket")


class UC_GAM_07(Jeu):
    uc, titre, api = "UC-GAM-07", "Clore le tirage, désigner qui gagne", "POST /draws/{id}/closure"

    def story(self):
        ck = self.icon(clock(U), "31 mai", "L", 3.2)
        t = self.table("draws", [("mois", 1.6), ("statut", 1.9)], [["mai", ("ouvert", C)]])
        self.cap("Le tirage ferme à la date prévue", "U")
        self.play(m.Indicate(ck[0], color=U, scale_factor=1.1), run_time=.5)
        self.play(m.FadeOut(ck), run_time=.3)
        x = self.actor("Alex")
        self.cap("Alex peut le fermer plus tôt", "U")
        self.change(t, 0, 1, ("clos", GREY), U, x, "clore")
        self.wipe()

        # la roue
        names = ["n° %d" % k for k in range(1, 9)]
        cols = [C, GOLD, R, SQL] * 2
        o, rad, n = P(-1.6, -.05), 2.15, 8
        st = 2 * np.pi / n
        wheel = G()
        for k in range(n):
            s = m.Sector(radius=rad, angle=st, start_angle=k * st, fill_color=cols[k], fill_opacity=1, stroke_color=BG, stroke_width=4, arc_center=o)
            mid = (k + .5) * st
            tx = T(names[k], 30, "#FFFFFF", bold=True).move_to(o + 1.4 * P(np.cos(mid), np.sin(mid)))
            tx.rotate(mid)
            wheel.add(s, tx)
        hub = m.Dot(o, radius=.22, color=BG)
        arrow = m.Polygon(o + P(rad - .1, 0), o + P(rad + .55, .28), o + P(rad + .55, -.28), fill_color=INK, fill_opacity=1, stroke_width=0)
        self.play(m.FadeIn(wheel, scale=.9), m.FadeIn(hub), m.FadeIn(arrow), run_time=.6)
        self.cap("Chaque ticket a la même chance")
        # le secteur 7 (indice 6) s'arrête en face de la flèche (angle 0)
        self.play(m.Rotate(wheel, angle=-(6.5 * st) - 4 * 2 * np.pi, about_point=o), run_time=3, rate_func=lambda t: 1 - (1 - t) ** 3)
        self.cap("Léa gagne le kayak avec le ticket 7", "U")

        def win(name, lot, y, c):
            g = G(person(c, 1.4), G(T(name, 34, bold=True), T(lot, 28, MUTED)).arrange(m.DOWN, buff=.15, aligned_edge=m.LEFT))
            return g.arrange(m.RIGHT, buff=.35).move_to(P(3.9, y))
        self.play(m.Indicate(wheel[12], color=GOLD, scale_factor=1.06), m.FadeIn(win("Léa", "kayak", 1.2, C), scale=.6), run_time=.8)
        self.wait(.4)
        self.cap("Second lot : le ticket de Léa s'écarte")
        self.play(wheel[12].animate.set_fill(GREY, .35), wheel[13].animate.set_opacity(.35), run_time=.5)
        self.play(m.Rotate(wheel, angle=-3 * np.pi, about_point=o), run_time=2.2, rate_func=lambda t: 1 - (1 - t) ** 3)
        self.cap("Tom gagne les palmes avec le ticket 3", "U")
        self.play(m.Indicate(wheel[4], color=GOLD, scale_factor=1.06), m.FadeIn(win("Tom", "palmes", -1.2, U), scale=.6), run_time=.8)
        self.wait(.4)
        self.wipe()

        t = self.table("prizes", [("lot", 2.1), ("ticket", 1.9)], [["kayak", ""], ["palmes", ""]], side="L")
        self.cap("Le résultat ne change plus jamais", "U")
        self.change(t, 0, 1, "n° 7")
        self.change(t, 1, 1, "n° 3")
        lk = lock(INK, 1.3).move_to(P(t.x + t.w / 2, -1.6))
        self.play(m.FadeIn(lk, scale=.6), run_time=.4)
        self.cap("Léa, Tom et Alex l'apprennent")
        ps = [G(person(c, 1.9), T(s, 30, bold=True)).arrange(m.DOWN, buff=.15).move_to(P(x, 0)) for c, s, x in ((C, "Léa", 1.3), (U, "Tom", 3.3), (R, "Alex", 5.3))]
        self.play(*[m.FadeIn(q) for q in ps], run_time=.3)
        bs = [bell(U, 1.5).move_to(t.slot(0)) for _ in ps]
        self.play(*[m.FadeIn(b) for b in bs], run_time=.2)
        self.play(*[b.animate(path_arc=-.4).move_to(q.get_top() + P(0, .5)) for b, q in zip(bs, ps)], run_time=.8)
        self.wait(.4)
        self.play(*[m.FadeOut(q) for q in (*ps, *bs)], run_time=.3)
        self.cap("Les participant·es voient leurs prénoms", "R")
        crowd = G(*[person(GREY, 1.4) for _ in range(6)]).arrange_in_grid(rows=2, cols=3, buff=.5).move_to(P(3.5, -.6))
        bub = G(box(3.2, .9, C, C, 0, .25), T("Léa et Tom", 36, "#FFFFFF", bold=True)).move_to(P(3.5, 1.5))
        self.play(m.FadeIn(crowd), m.FadeIn(bub, shift=m.DOWN * .2), run_time=.5)
        self.wipe()

        t = self.table("draws", [("mois", 1.6), ("statut", 2.1)], [["mai", ("clos", GREY)]], side="M")
        self.cap("Sans ticket, le tirage est annulé", "X")
        self.change(t, 0, 1, ("annulé", X), X)


class UC_GAM_08(Jeu):
    uc, titre, api = "UC-GAM-08", "Consulter son classement", "GET /me/ranking"

    def story(self):
        a = self.actor("Léa")
        t = self.table("users_cleanups_register", [("bénévole", 2.3), ("présence", 2.5)],
                       [["Léa", ("présente", C)], ["Léa", ("présente", C)], ["Léa", ("présente", C)]])
        self.cap("Léa consulte son classement", "R")
        self.read(t, 0, a, "3 fois")
        self.wipe()

        # 40 bénévoles, du plus présent au moins présent
        self.cap("L'application compare les participations", "R")
        rng = np.random.default_rng(3)
        ps = [person(GREY, .95) for _ in range(40)]
        spot = [P(-5.4 + .78 * (k % 8), 1.5 - .78 * (k // 8)) for k in range(40)]
        mix = rng.permutation(40)
        for q, k in zip(ps, mix):
            q.move_to(spot[k])
        self.play(m.FadeIn(G(*ps)), run_time=.5)
        self.wait(.3)
        lea = ps[3]
        self.play(*[q.animate(path_arc=.5).move_to(s) for q, s in zip(ps, spot)], run_time=1.2)
        self.play(*[c.animate.set_fill(C) for c in lea], run_time=.4)
        self.cap("Léa ne voit que son pourcentage", "R")
        fr = box(.78 * 4, .84, C, C, 4, .15, .15).move_to((spot[0] + spot[3]) / 2)

        def big(s, per):
            return G(T(per, 32, MUTED), T("top " + s, 80, C, bold=True)).arrange(m.DOWN, buff=.3).move_to(P(3.5, -.1))
        g = big("10 %", "ce mois-ci")
        self.play(m.FadeIn(fr), m.FadeIn(g, shift=m.UP * .2), run_time=.6)
        self.wait(.5)
        self.cap("Elle regarde aussi l'année", "R")
        g2 = big("25 %", "cette année")
        fr2 = G(box(.78 * 8, .84, C, C, 4, .15, .15).move_to((spot[0] + spot[7]) / 2),
                box(.78 * 2, .84, C, C, 4, .15, .15).move_to((spot[8] + spot[9]) / 2))
        o = lea.get_center()
        self.play(m.FadeOut(g), run_time=.25)
        self.play(m.FadeIn(g2), m.FadeOut(fr), m.FadeIn(fr2),
                  lea.animate(path_arc=.6).move_to(spot[9]), ps[9].animate(path_arc=.6).move_to(o), run_time=.9)
        self.wait(.4)


class UC_GAM_09(Jeu):
    uc, titre, api = "UC-GAM-09", "Consulter le classement des brigades", "GET /brigade-rankings"

    def story(self):
        a = self.actor("Léa")
        t = self.table("reports", [("brigade", 2.2), ("kilos", 1.3), ("bilan", 1.9)],
                       [["Endoume", "120", ("validé", C)], ["Panier", "90", ("validé", C)], ["Estaque", "60", ("validé", C)]])
        self.cap("Léa consulte le classement des brigades", "R")
        self.play(*[m.FadeOut(t.flash(i, R)) for i in range(3)], run_time=.8)
        self.wipe()

        data = {"Endoume": (120, 4), "Panier": (90, 7), "Estaque": (60, 5)}
        x0, ys = -2.6, (1.7, .65, -.4)

        def bars(j, unit):
            order = sorted(data, key=lambda b: -data[b][j])
            mx = max(d[j] for d in data.values())
            return {b: (i, 6.6 * data[b][j] / mx, f"{data[b][j]} {unit}") for i, b in enumerate(order)}
        B = bars(0, "kg")
        mob = {}
        for b, (i, w, s) in B.items():
            col = C if b == "Panier" else "#B9B2A7"
            bar = box(w, .8, col, col, 0, .1).move_to(P(x0 + w / 2, ys[i]))
            name = T(b, 32, INK, bold=b == "Panier").move_to(P(0, ys[i])).align_to(P(x0 - .3, 0), m.RIGHT)
            val = T(s, 30, "#FFFFFF" if b == "Panier" else INK, bold=True).move_to(P(0, ys[i])).align_to(P(x0 + w - .25, 0), m.RIGHT)
            mob[b] = [bar, name, val]
        ranks = [T(str(i + 1), 44, GOLD, bold=True).move_to(P(-5.6, y)) for i, y in enumerate(ys)]
        self.cap("Les kilos ramassés font le rang", "R")
        self.play(*[m.FadeIn(x) for x in ranks], *[m.FadeIn(v[1]) for v in mob.values()], run_time=.4)
        self.play(*[m.GrowFromEdge(v[0], m.LEFT) for v in mob.values()], run_time=.9)
        self.play(*[m.FadeIn(v[2]) for v in mob.values()], run_time=.3)
        self.cap("Sa brigade ressort en vert", "R")
        self.play(m.Indicate(mob["Panier"][0], color=C, scale_factor=1.04), run_time=.6)
        self.cap("Léa trie par nombre de ramassages", "R")
        N = bars(1, "ramassages")
        self.play(*[m.FadeOut(v[2]) for v in mob.values()], run_time=.25)
        an = []
        for b, (i, w, s) in N.items():
            bar, name, _ = mob[b]
            col = bar.get_fill_color()
            an += [m.Transform(bar, box(w, .8, col, col, 0, .1).move_to(P(x0 + w / 2, ys[i]))),
                   name.animate.shift(P(0, ys[i] - ys[B[b][0]]))]
            mob[b][2] = T(s, 30, "#FFFFFF" if b == "Panier" else INK, bold=True).move_to(P(0, ys[i])).align_to(P(x0 + w - .25, 0), m.RIGHT)
        self.play(*an, run_time=1)
        self.play(*[m.FadeIn(v[2]) for v in mob.values()], run_time=.3)
        self.wait(.4)
        self.cap("Sans bilan validé, pas de rang", "X")
        g = G(cross(X, .18, 9).move_to(P(-5.6, -1.5)), T("Vallon", 32, GREY).move_to(P(0, -1.5)).align_to(P(x0 - .3, 0), m.RIGHT))
        self.play(m.FadeIn(g), run_time=.5)
        self.wait(.4)
