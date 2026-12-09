from clip import *


class UCCPT14(Clip):
    uc, titre = "UC-CPT-14", "Supprimer mon compte"

    def story(self):
        us = Table("users", [("nom", 1.2), ("e-mail", 1.6), ("xp", 1.0)], -1.6, 2.7)
        dv = Table("devices", [("appareil", 1.9), ("session", 1.9)], -1.6, .4)
        rp = Table("reports", [("auteur·ice", 1.8), ("kilos", 1.3)], 3.2, 2.7)
        us.rows.append(us.make(["Léa", "lea@…", "500"]))
        dv.rows.append(dv.make(["téléphone", ("ouverte", C)]))
        rp.rows.append(rp.make(["Léa", "12 kg"]))
        self.actor("Léa", "bénévole", R)
        ph = phone(4.4).move_to(P(-3.6, 0))
        b = btn("Supprimer", D).move_to(P(-3.6, -1.3))
        self.play(m.FadeIn(ph), *[m.FadeIn(t.everything()) for t in (us, dv, rp)], run_time=.5)
        self.play(m.FadeIn(b), run_time=.2)
        self.cap("Léa demande la suppression", "D")
        self.tap(b)
        pw = G(box(1.75, .5, CARD, LINE, 2), T("••••••", 26)).move_to(P(-3.6, .3))
        self.cap("Léa confirme avec son mot de passe", "D")
        self.play(m.FadeIn(pw), run_time=.3)
        self.wait(.3)
        key = pw[1].copy()
        self.play(key.animate(path_arc=-.4).move_to(us.slot(0)), run_time=.7)
        self.play(m.FadeOut(key), m.FadeOut(us.flash(0, R)), run_time=.5)
        self.cap("Le système efface tout, ou rien", "D")
        links = [m.DashedLine(us.slot(0) + P(1.9, 0), rp.slot(0) - P(1.55, 0), color=D, stroke_width=4),
                 m.DashedLine(us.slot(0) - P(0, .3), P(us.x + us.w / 2, dv.y + .25), color=D, stroke_width=4)]
        self.play(*[m.Create(x) for x in links], run_time=.4)
        self.play(*self.put(us, 0, 0, "—", D), *self.put(us, 0, 1, "—", D), *self.put(rp, 0, 0, "—", D),
                  *self.put(dv, 0, 1, ("fermée", D), D), *[m.FadeOut(x) for x in links], run_time=1.1)
        out = T("accueil", 24, MUTED).move_to(ph)
        self.play(m.FadeOut(pw), m.FadeOut(b), m.FadeIn(out), run_time=.4)
        self.cap("L'association garde les kilos, sans le nom")
        self.play(m.Create(m.SurroundingRectangle(rp.rows[0].bg, color=C, buff=.08, stroke_width=5)), run_time=.5)
