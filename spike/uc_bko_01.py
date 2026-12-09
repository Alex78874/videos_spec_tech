from clip import *


class UCBKO01(Clip):
    uc, titre = "UC-BKO-01", "Rechercher et filtrer les membres"

    def story(self):
        us = Table("users", [("nom", 1.6), ("statut", 2.0)], 3.1, 2.4)
        data = [("Léa", "actif", C), ("Sam", "actif", C), ("Noé", "bloqué", D)]
        for n, s, c in data:
            us.rows.append(us.make([n, (s, c)]))
        self.actor("Alex", "admin", INK)
        w = window(5.2, 4.4).move_to(P(-2.1, .1))
        self.play(m.FadeIn(w), m.FadeIn(us.everything()), run_time=.5)
        self.cap("Alex ouvre la page Membres", "R", .3)
        rows = []
        for i, (n, s, c) in enumerate(data):
            r = G(box(4.4, .6, CARD, LINE, 2), T(n, 26).move_to(P(-1.6, 0)), pill(s, c).move_to(P(1.3, 0)))
            rows.append(r.move_to(P(-2.1, .25 - .75 * i)))
        toks = [pill(d[0], R).move_to(us.slot(i)) for i, d in enumerate(data)]
        self.play(*[m.FadeOut(us.flash(i, R)) for i in range(3)],
                  *[t.animate(path_arc=.3).move_to(r) for t, r in zip(toks, rows)], run_time=.9)
        self.play(*[m.FadeOut(t) for t in toks], *[m.FadeIn(r) for r in rows], run_time=.3)
        self.cap("Alex filtre : comptes actifs", "R", .2)
        f = pill("actif", C).move_to(P(-3.7, 1.3))
        self.play(m.FadeIn(f, scale=.5), m.FadeOut(rows[2], shift=m.RIGHT * .4), run_time=.5)
        self.cap("Alex cherche « Léa »", "R", .2)
        q = G(box(2.4, .46, CARD, INK, 2), T("Léa", 24)).move_to(P(-1.1, 1.3))
        self.play(m.FadeIn(q), m.FadeOut(rows[1], shift=m.RIGHT * .4), run_time=.5)
        self.wait(.3)
        self.cap("Alex ouvre sa fiche. La base n'a pas bougé.", "R", .1)
        self.tap(rows[0])
        self.play(rows[0][0].animate.set_stroke(R, 5), run_time=.3)
