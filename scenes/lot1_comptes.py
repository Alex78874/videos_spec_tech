from kit import *


class Lot1(Lot):
    num, titre = 1, "Comptes"

    def story(self):
        ph = phone(4.2).move_to(P(-5.1, 0))
        self.play(m.FadeIn(ph, shift=m.UP * .3), run_time=.5)

        # 1. L'inscription : rien dans users tant que l'e-mail n'est pas prouvé
        users = Table("users", [("nom", 1.4), ("e-mail", 2.2), ("majeur·e", 1.5)], -2.2, 2.7)
        tok = Table("verification_tokens", [("e-mail", 2.2), ("code", 1.8)], -2.2, -.1)
        self.show(users, tok)
        self.cap("Pas de compte sans e-mail vérifié", "C")
        self.insert(tok, ["lea@…", "••••••"], ph, "lea@…")
        env = envelope(s=1.5).move_to(tok.slot(0) + P(2.6, 0))
        code = T("482 913", 34, INK, bold=True)
        self.play(m.FadeIn(env, scale=.5), run_time=.3)
        self.play(env.animate(path_arc=-1).move_to(ph), run_time=1)
        self.play(m.ReplacementTransform(env, code.move_to(ph)), run_time=.5)
        self.wait(.5)
        self.play(code.animate(path_arc=.5).scale(.75).move_to(P(tok.cx(1) + .7, tok.ry(0))), run_time=.8)
        ok = check(C, .2, 8).move_to(P(tok.x + tok.w + .4, tok.ry(0)))
        self.play(m.FadeOut(code), m.Create(ok), run_time=.4)

        # 2. La date de naissance ne survit pas au contrôle
        self.cap("La date de naissance n'est pas gardée", "C")
        birth = T("12/05/1998", 23, INK, bold=True).move_to(ph)
        self.play(m.FadeIn(birth), run_time=.3)
        mid = P(-2.9, users.ry(0))
        self.play(birth.animate.move_to(P(-3.6, users.ry(0)) + P(.3, 0)).scale(.7), run_time=.8)
        yes = pill("18+ oui", C).move_to(birth)
        self.play(m.ReplacementTransform(birth, yes), run_time=.6)
        self.play(yes.animate.move_to(P(users.cx(2) + .5, users.ry(0))), run_time=.8)
        self.play(m.FadeOut(yes), *self.insert_now(users, ["Léa", "lea@…", check()]), run_time=.6)
        cons = Table("consents", [("texte", 1.6), ("version", 1.2), ("oui", .9)], 3.0, -.1)
        self.play(m.FadeOut(tok.everything()), m.FadeOut(ok), m.FadeIn(cons.frame), run_time=.5)
        self.cap("Chaque accord est daté et versionné", "C")
        self.insert(cons, ["CGU", "v3", check()], ph, "CGU", rt=.6)
        self.insert(cons, ["Charte", "v2", check()], ph, "Charte", rt=.6)
        self.wait(.3)

        # 3. Une session par appareil
        dev = Table("devices", [("appareil", 2.2), ("session", 2.0)], -2.2, -.1)
        self.play(m.FadeIn(dev.frame), m.FadeOut(cons.everything()), run_time=.5)
        self.cap("Un appareil = une session", "C")
        ph2 = phone(2.6).move_to(P(5.6, -.8))
        self.play(m.FadeIn(ph2), run_time=.3)
        self.insert(dev, ["téléphone 1", ("ouverte", C)], ph, "connexion", rt=.6)
        self.insert(dev, ["téléphone 2", ("ouverte", C)], ph2, "connexion", rt=.6)
        lit = [check(C, .3, 10).move_to(ph), check(C, .25, 10).move_to(ph2)]
        self.play(*[m.Create(x) for x in lit], run_time=.4)

        # 4. Nouveau mot de passe : les autres sessions tombent
        self.cap("Nouveau mot de passe : les autres sortent", "U")
        key = pill("nouveau mot de passe", U).move_to(ph)
        self.play(m.FadeIn(key), run_time=.2)
        self.play(key.animate(path_arc=-.4).move_to(users.slot(0)), run_time=.8)
        self.play(m.FadeOut(key), m.FadeOut(users.flash(0, U)), run_time=.5)
        x = cross(D, .25, 10).move_to(ph2)
        self.play(*self.put(dev, 1, 1, ("fermée", D), D), m.FadeOut(lit[1]), m.Create(x),
                  ph2[0].animate.set_fill(GREY, 1), run_time=.9)
        self.wait(.4)

        # 5. Suppression : la personne disparaît, les kilos restent
        rep = Table("reports", [("auteur·ice", 1.8), ("kilos", 1.3)], 3.4, 2.7)
        r = rep.make(["Léa", "12 kg"])
        rep.rows.append(r)
        self.play(m.FadeOut(ph2), m.FadeOut(x), m.FadeIn(rep.frame), m.FadeIn(r.g), run_time=.5)
        self.cap("Compte supprimé : anonyme", "D")
        req = pill("supprimer", D).move_to(ph)
        self.play(m.FadeOut(lit[0]), m.FadeIn(req), run_time=.3)
        self.play(req.animate(path_arc=-.4).move_to(users.slot(0)), run_time=.7)
        self.play(m.FadeOut(req), *self.put(users, 0, 0, "—", D), *self.put(users, 0, 1, "—", D),
                  *self.put(rep, 0, 0, "—", D), *self.put(dev, 0, 1, ("fermée", D), D),
                  ph[0].animate.set_fill(GREY, 1), run_time=1)
        self.wait(.5)
        kg = m.SurroundingRectangle(rep.rows[0].cells[1], color=C, buff=.1, stroke_width=5)
        self.cap("Les kilos ramassés restent")
        self.play(m.Create(kg), run_time=.5)
