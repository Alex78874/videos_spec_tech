from kit import *


class Lot6(Lot):
    num, titre = 6, "Commerçants"

    def story(self):
        # 1. Création du commerce puis de l'offre
        shop = Table("shops", [("commerce", 2.2), ("statut", 2.0)], 2.2, 2.6)
        perk = Table("perks", [("offre", 1.6), ("points", 1.4), ("stock", 1.2)], 2.2, -.4)
        win = window(2.8, 1.8).move_to(P(-4.8, 1.5))
        wl = T("association", 24, MUTED).next_to(win, m.UP, buff=.15)
        mer = G(person(U, 1.8), T("commerçante", 24, MUTED)).arrange(m.DOWN, buff=.1).move_to(P(-4.8, -1.6))
        self.play(m.FadeIn(win), m.FadeIn(wl), run_time=.4)
        self.show(shop)
        self.cap("L'association invite un commerce", "C")
        self.insert(shop, ["Café Rose", ("actif", C)], win, "Café Rose")
        env = envelope(R, 1.4).move_to(shop.slot(0))
        self.play(m.FadeIn(env, scale=.4), m.FadeIn(mer), run_time=.4)
        self.play(env.animate(path_arc=.5).move_to(mer), run_time=.9)
        self.play(m.FadeOut(env), m.FadeIn(perk.frame), run_time=.4)
        self.cap("La commerçante publie son offre", "C")
        self.insert(perk, ["café", "30", "10"], mer, "café")
        self.wait(.3)
        self.play(*[m.FadeOut(x) for x in (win, wl, mer)], m.FadeOut(shop.everything()), run_time=.5)

        # 2. La commande : rien n'est pris avant le scan
        ph = phone(4.6).move_to(P(-5.2, 0))

        def pts(v):
            return T(f"{v} pts", 34, U, bold=True).move_to(ph.get_center() + P(0, 1.5))
        p80 = pts(80)
        tr = Table("transactions", [("échange", 1.9), ("statut", 2.3)], 2.2, 2.6)
        self.play(m.FadeIn(ph), m.FadeIn(p80), m.FadeIn(tr.frame), run_time=.5)
        self.cap("Commander ne débite rien", "C")
        self.insert(tr, ["1 café", ("en attente", GREY)], ph, "1 café")
        at = ph.get_center() + P(0, -.2)
        code = qr(1.4).move_to(at)
        ring = m.Circle(radius=1.05, color=C, stroke_width=8).move_to(P(-2.3, 0))
        lab = T("5 min", 34, C, bold=True).move_to(ring)
        self.play(m.FadeIn(code), m.FadeIn(ring), m.FadeIn(lab), run_time=.4)
        self.cap("Trop tard : rien n'est pris", "U")
        self.play(m.Uncreate(ring), run_time=1.2)
        self.play(*self.put(tr, 0, 1, ("expiré", D), D), m.FadeOut(code), m.FadeOut(lab), run_time=.7)
        self.play(m.Indicate(p80, color=U), run_time=.6)

        # 3. Le scan : tout d'un coup
        self.cap("Le scan débite tout d'un coup", "U")
        code = qr(1.4, 9).move_to(at)
        self.play(*self.insert_now(tr, ["1 café", ("en attente", GREY)]), m.FadeIn(code), run_time=.5)
        ph2 = phone(2.8, U).move_to(P(-1.4, 0))
        self.play(m.FadeIn(ph2, shift=m.LEFT * .5), run_time=.4)
        beam = m.Polygon(ph2.get_left(), code.get_corner(m.UR), code.get_corner(m.DR), fill_color=U, fill_opacity=.3,
                         stroke_width=0)
        self.play(m.FadeIn(beam), run_time=.3)
        p50 = pts(50)
        self.play(m.FadeOut(beam), *self.put(tr, 1, 1, ("validé", C)), *self.put(perk, 0, 2, "9"),
                  m.FadeOut(p80, shift=m.UP * .2), m.FadeIn(p50, shift=m.UP * .2), m.FadeOut(code), run_time=1)
        self.play(m.FadeIn(check(C, .3, 10).move_to(ph)), m.FadeIn(check(C, .25, 10).move_to(ph2)), run_time=.3)
        self.wait(.4)
        self.clear()

        # 4. Le prix change, le passé non
        con = Table("contains", [("échange", 2.0), ("points payés", 2.4)], -5.8, 1.3)
        con.rows.append(con.make(["1 café", "30"]))
        pk = Table("perks", [("offre", 1.8), ("points", 1.6)], 1.8, 1.3)
        pk.rows.append(pk.make(["café", "30"]))
        a, b = con.everything(), pk.everything()
        self.play(m.FadeIn(a), m.FadeIn(b), run_time=.5)
        self.cap("Le prix change, l'achat passé non", "U")
        self.play(*self.put(pk, 0, 1, "40"), run_time=.9)
        k = lock(INK, 1).move_to(P(con.x + con.w + .45, con.ry(0)))
        self.play(m.FadeIn(k), run_time=.4)
        self.wait(.6)
        self.clear()

        # 5. Suspendre
        sh = Table("shops", [("commerce", 2.2), ("statut", 2.2)], 1.2, 1.3)
        sh.rows.append(sh.make(["Café Rose", ("actif", C)]))
        mp = box(4, 3, "#E8F1EC", LINE, 2, .2).move_to(P(-3.6, .2))
        pn = [pin(C, 1.5).move_to(P(-4.6, .6)), pin(U, 1.5).move_to(P(-3, -.2))]
        self.play(m.FadeIn(mp), m.FadeIn(sh.everything()), run_time=.4)
        self.play(*[m.FadeIn(x) for x in pn], run_time=.3)
        self.cap("Suspendu : hors carte, jamais effacé", "U")
        self.play(*self.put(sh, 0, 1, ("suspendu", U)), m.FadeOut(pn[1], shift=m.DOWN * .3), run_time=1)
        self.wait(.4)
