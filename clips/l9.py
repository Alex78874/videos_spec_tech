"""L9 : FAQ."""
from base import *


def card(s, color=R, w=2.5):
    t = T(s, 26, INK)
    b = box(w, .54, color, color, 0, .12, .18)
    return G(b, t.move_to(b))


def field(s=""):
    """Champ de recherche, avec sa loupe."""
    b = box(2.55, .58, CARD, MUTED, 3, .12)
    lp = G(m.Circle(radius=.12, color=MUTED, stroke_width=4), m.Line(P(.08, -.08), P(.21, -.21), color=MUTED, stroke_width=5))
    g = G(b, lp.move_to(b.get_left() + P(.35, 0)))
    if s:
        g.add(T(s, 28).move_to(P(.2, 0)))
    return g


def signed(clip, p):
    """Mention sous la réponse."""
    g = G(*[T(x, 26, MUTED) for x in ("Réponse", "apportée par", "l'administrateur")]).arrange(m.DOWN, buff=.14)
    g.move_to(p.at + P(0, -1.05))
    p.items.append(g)
    clip.play(m.FadeIn(g), run_time=.35)
    clip.wait(.8)


def give(clip, t, i, p, label):
    """Une copie de la ligne i, lue, part vers l'écran p (même si la table a trois lignes)."""
    clip.read(t, i)
    k = clip._tok(label, R, P(t.x + (t.w if p.at[0] > t.x else 0), t.ry(i)))
    clip.play(k.animate(path_arc=.3).move_to(p.at), run_time=.7)
    clip.play(m.FadeOut(k), run_time=.2)


FAQ = [("sujet", 2.8), ("statut", 2.4)]


class UC_FAQ_01(Clip):
    uc, titre, api = "UC-FAQ-01", "Consulter la FAQ", "GET /faq-questions"

    def story(self):
        a = self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa ouvre la FAQ", "R")
        self.line(p, "FAQ", bold=True)
        self.play(m.FadeOut(a.g), run_time=.3)
        t = self.table("faq_questions", FAQ,
                       [["#43 Gants", ("publié", C)], ["#42 Sacs", ("dépublié", GREY)], ["#41 Points", ("publié", C)]], side="L")
        for i, s in ((0, "#43 Gants"), (2, "#41 Points")):
            give(self, t, i, p, s)
            self.line(p, card(s))
        self.cap("Léa lit une réponse", "R")
        self.blank(p)
        self.line(p, "#43 Gants", bold=True)
        self.line(p, card("En faut-il ?"))
        self.line(p, card("Oui, fournis", C))
        signed(self, p)
        self.wipe()

        a = G(person(GREY, 2.6), T("Sans compte", 34, bold=True)).arrange(m.DOWN, buff=.18).move_to(P(-3.3, .1))
        p = self.device("phone")
        self.play(m.FadeIn(a), run_time=.4)
        self.line(p, "FAQ", bold=True)
        self.play(m.FadeIn(lock(INK, 2).move_to(p.at)), run_time=.3)
        self.cap("Sans compte, personne ne lit la FAQ", "X")
        self.refuse(a[0], p, "lire")


class UC_FAQ_02(Clip):
    uc, titre, api = "UC-FAQ-02", "Rechercher une FAQ par mot-clé", "GET /faq-questions"

    def find(self, p, t, words, keep):
        """Tape la recherche, puis voile les lignes qui ne correspondent pas."""
        for w in words:
            self.rewrite(p, 0, field(w))
        new = [box(t.w + .1, kit.ROW, BG, BG, 0, .06, .8).move_to(t.slot(i)) for i in range(len(t.rows)) if i not in keep]
        if self.veil or new:
            self.play(*[m.FadeOut(v) for v in self.veil], *[m.FadeIn(v) for v in new], run_time=.5)
        self.veil = new

    def story(self):
        self.veil = []
        a = self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa cherche un mot", "R")
        self.line(p, field())
        self.slide(p, "L", a)
        t = self.table("faq_questions", [("n°", 1.5), ("sujet", 3.0)], [["#125", "Les points"], ["#124", "Les sacs"], ["#123", "Les gants"]])
        self.find(p, t, ["ga", "gants"], [2])
        give(self, t, 2, p, "#123")
        self.line(p, card("#123 Gants"))
        self.wait(.4)
        self.cap("Léa efface et retrouve tout", "R")
        self.play(m.FadeOut(p.items.pop()), run_time=.2)
        self.find(p, t, [""], [0, 1, 2])
        self.cap("Léa tape un numéro", "R")
        self.find(p, t, ["#124"], [1])
        give(self, t, 1, p, "#124")
        self.line(p, card("#124 Sacs"))
        self.cap("Un ticket non publié reste introuvable", "X")
        self.play(m.FadeOut(p.items.pop()), run_time=.2)
        self.find(p, t, ["#130"], [])
        self.play(m.FadeIn(cross(X, .35, 12).move_to(p.at + P(0, .3)), scale=1.5), run_time=.3)
        self.play(m.FadeIn(T("Aucun résultat", 26, X).move_to(p.at + P(0, -.5))), run_time=.3)


class UC_FAQ_03(Clip):
    uc, titre, api = "UC-FAQ-03", "Poser une question à l'association", "opération à définir"

    def story(self):
        a = self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa pose une question", "C")
        self.line(p, "Les gants", bold=True)
        self.line(p, card("En faut-il ?"))
        self.button(p, "Envoyer")
        self.tap(p)
        self.slide(p, "L", a)
        t = self.table("support_tickets", [("ticket", 1.7), ("statut", 2.5)])
        self.add_row(t, ["#130", ("non traité", GREY)], p)
        self.audit(t)
        self.cap("Léa reçoit un mail de confirmation")
        self.play(m.FadeOut(p.all()), run_time=.3)
        a = self.actor("Léa")
        self.mail(t, a)
        self.wipe()

        self.actor("Léa")
        p = self.device("phone")
        self.line(p, "Message", bold=True)
        lines, k = [], None
        for i, (w, v) in enumerate(((2.2, 120), (2.2, 240), (2.0, 360), (2.2, 480), (1.4, 512))):
            x, y = p.at[0] - 1.1, p.at[1] + 1.0 - .34 * i
            lines.append(m.Line(P(x, y), P(x + w, y), color=GREY, stroke_width=8))
            n = T(f"{v} / 500", 32, X if v > 500 else MUTED, bold=v > 500).move_to(p.at + P(0, -.95))
            if k is not None:
                self.remove(k)
            self.add(n)
            k = n
            self.play(m.Create(lines[i]), run_time=.3)
        self.cap("Léa dépasse 500 caractères", "X")
        self.button(p, "Envoyer", GREY)
        self.tap(p)
        self.play(m.FadeIn(cross(X, .35, 12).move_to(p.at + P(0, .32)), scale=1.6),
                  *[l.animate.set_color("#E3B5B1") for l in lines], run_time=.4)


class UC_FAQ_04(Clip):
    uc, titre, api = "UC-FAQ-04", "Afficher dans l'application une FAQ publiée", "PUT /faq-questions/{id}/publication"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex republie une FAQ", "U")
        self.line(w, "#130 Gants", bold=True)
        self.button(w, "Republier")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("faq_questions", FAQ, [["#130 Gants", ("dépublié", GREY)]])
        self.change(t, 0, 1, ("publié", C), C, src=w)
        self.wipe()

        t = self.table("faq_questions", FAQ, [["#130 Gants", ("publié", C)]], side="L")
        p = self.device("phone")
        self.line(p, "FAQ", bold=True)
        self.line(p, card("#129 Sacs"))
        self.line(p, card("#128 Points"))
        self.cap("La FAQ arrive en tête de liste", "R")
        self.play(*[o.animate.shift(P(0, -.62)) for o in p.items[1:]], run_time=.5)
        tok = card("#130 Gants", C).move_to(t.slot(0))
        self.play(m.FadeIn(tok), run_time=.2)
        self.play(tok.animate(path_arc=-.4).move_to(p.line_at(1)), run_time=.9)
        self.wait(.4)
        self.wipe()

        self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa la lit, sans aucun nom", "R")
        self.line(p, "#130 Gants", bold=True)
        self.line(p, card("En faut-il ?"))
        self.line(p, card("Oui, fournis", C))
        signed(self, p)
        self.wipe()

        a = self.actor("Alex")
        t = self.table("support_tickets", [("ticket", 1.7), ("statut", 2.5)], [["#131", ("non traité", GREY)]])
        self.cap("Si le mail échoue, rien n'est publié", "X")
        e = envelope(R, 1.6).move_to(a.at)
        self.play(m.FadeIn(e, scale=.6), run_time=.25)
        self.play(e.animate.move_to(P(-.8, 1.2)), run_time=.7)
        red = envelope(X, 1.6).move_to(e)
        self.play(m.FadeOut(e), m.FadeIn(red), m.FadeIn(cross(X, .3, 11).move_to(P(-.8, 1.95)), scale=1.6), run_time=.4)
        self.wait(.6)


class UC_FAQ_05(Clip):
    uc, titre, api = "UC-FAQ-05", "Retirer de l'application une FAQ dépubliée", "PUT /faq-questions/{id}/publication"

    def story(self):
        self.actor("Alex")
        w = self.device("web")
        self.cap("Alex dépublie une FAQ", "U")
        self.line(w, "#130 Gants", bold=True)
        self.button(w, "Dépublier", U)
        self.tap(w)
        self.wipe()

        t = self.table("faq_questions", FAQ, [["#130 Gants", ("publié", C)]], side="L")
        p = self.device("phone")
        self.line(p, "FAQ", bold=True)
        for s in ("#130 Gants", "#129 Sacs", "#128 Points"):
            self.line(p, card(s))
        self.cap("La FAQ quitte l'application", "U")
        self.change(t, 0, 1, ("dépublié", GREY))
        self.play(m.FadeOut(p.items.pop(1), shift=m.RIGHT * .5), run_time=.6)
        self.play(*[o.animate.shift(P(0, .62)) for o in p.items[1:]], run_time=.5)
        self.wait(.4)
        self.cap("Léa ne la trouve plus", "R")
        self.blank(p)
        self.line(p, field("#130"))
        self.line(p, "Aucun résultat", MUTED, size=26)
        self.wait(.7)
        self.wipe()

        t = self.table("faq_questions", FAQ, [["#130 Gants", ("dépublié", GREY)]])
        a = self.actor("Alex")
        self.cap("Personne ne supprime une FAQ", "X")
        self.refuse(a, t, "supprimer")
