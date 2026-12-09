"""Lot 3 : ramassages (14 cas)."""
from base import *


def wifi(color=C, s=1.0):
    return G(m.Dot(P(0, -.2), radius=.07, color=color),
             *[m.Arc(radius=r, start_angle=m.PI / 4, angle=m.PI / 2, arc_center=P(0, -.2), color=color, stroke_width=6)
               for r in (.22, .4, .58)]).scale(s)


def no_wifi(s=1.0):
    g = wifi(GREY, s)
    return G(g, cross(X, .3 * s, 9).move_to(g))


def bubble(s, color):
    t = T(s, 28, "#FFFFFF")
    return G(box(t.width + .6, .7, color, color, 0, .25), t)


def moon(color=SQL, s=1.0):
    a, b = m.Circle(radius=.4), m.Circle(radius=.36).move_to(P(.2, .12))
    return m.Difference(a, b, fill_color=color, fill_opacity=1, stroke_width=0).scale(s)


def lock(color=INK, s=1.0):
    a = m.VMobject(stroke_color=color, stroke_width=7, fill_opacity=0)
    th = np.linspace(m.PI, 0, 13)
    a.set_points_as_corners([P(-.15, .1), *[P(.15 * np.cos(x), .28 + .15 * np.sin(x)) for x in th], P(.15, .1)])
    return G(a, box(.48, .4, color, color, 0, .06).move_to(P(0, -.08)), m.Dot(P(0, -.08), radius=.06, color=BG)).scale(s)


def case(s):
    return G(box(.36, .36, CARD, MUTED, 3, .06), T(s, 28)).arrange(m.RIGHT, buff=.22)


class Ram(Clip):
    """Outils propres au lot : cases à cocher, groupe de personnes, file d'attente vue dans le téléphone."""

    def table(self, name, cols, rows=(), side="R", show=True):
        """Comme la base, mais un nom de table très long est réduit et recalé dans la marge droite."""
        t = super().table(name, cols, rows, side, False)
        if t.title.get_right()[0] > MX:
            c = t.title.get_center()
            t.title.scale(22 / 25).move_to(c).align_to(P(MX, 0), m.RIGHT)
        if show:
            self.play(m.FadeIn(t.everything(), shift=m.UP * .12), run_time=.45)
        return t

    def show1(self, *xs, rt=.45):
        self.play(*[m.FadeIn(x, shift=m.UP * .12) for x in xs], run_time=rt)

    def boxes(self, p, items):
        """Liste à cocher alignée à gauche de l'écran du téléphone."""
        out = []
        for s in items:
            g = case(s).move_to(p.line_at(len(p.items))).align_to(P(p.at[0] - 1.1, 0), m.LEFT)
            p.items.append(g)
            out.append(g)
        self.play(*[m.FadeIn(g) for g in out], run_time=.4)
        return out

    def tick(self, g):
        k = check(C, .2, 8).move_to(g[0])
        self.play(m.Create(k), run_time=.3)
        self.remove(k)
        g.add(k)
        self.wait(.15)

    def group(self, n=3, side="R", colors=(C, GREY, GREY), label=None):
        g = G(*[person(colors[i % len(colors)], 1.9) for i in range(n)]).arrange(m.RIGHT, buff=.4)
        if label:
            g = G(g, T(label, 28, MUTED)).arrange(m.DOWN, buff=.3)
        g.move_to(P(SIDE[side], .1))
        self.show1(g)
        return g

    def bells(self, src, people):
        bs = [bell(INK, 1.1).move_to(self._at(src)) for _ in people]
        self.play(*[m.FadeIn(b, scale=.6) for b in bs], run_time=.25)
        self.play(*[b.animate(path_arc=-.3).move_to(q.get_top() + P(0, .5)) for b, q in zip(bs, people)], run_time=.9)
        self.play(*[m.Indicate(b, color=INK, scale_factor=1.2) for b in bs], run_time=.45)
        self.wait(.3)

    def pocket(self, p, action, server, rows, apply, keep):
        """Hors ligne, vu du téléphone (à gauche) : l'action attend dans SQLite, puis part vers la table."""
        self.blank(p)
        t = self.table(*server, rows=rows, show=False)
        zb = T("serveur", 28, MUTED, bold=True).move_to(P(0, 2.15)).align_to(P(t.x, 0), m.LEFT)
        w = no_wifi(1.1).move_to(P(-.75, 1.3))
        self.show1(t.everything(), zb, w)
        self.cap(keep, "Q")
        self.line(p, "file SQLite", SQL, True)
        k = self.line(p, pill(action, SQL, 26))
        self.line(p, "en attente", MUTED)
        self.cap("Le réseau revient, le téléphone envoie", "U")
        on = wifi(C, 1.1).move_to(w)
        self.play(m.FadeOut(w), m.FadeIn(on), run_time=.4)
        tok = k.copy()
        self.add(tok)
        dst = t.slot() if len(t.rows) < 3 else P(-.6, t.ry(1))
        self.play(tok.animate(path_arc=-.3).move_to(dst), run_time=.9)
        self.play(m.FadeOut(tok), run_time=.2)
        self.rewrite(p, 2, "envoyé", C, True)
        apply(t)
        return t


class UC_RAM_01(Ram):
    uc, titre, api = "UC-RAM-01", "Créer un ramassage", "POST /cleanups"

    def story(self):
        a = self.actor("Sam")
        p = self.device()
        self.cap("Sam crée un ramassage", "C")
        self.line(p, "Endoume", C, True)
        self.line(p, "dimanche")
        self.line(p, "10 h – 12 h")
        self.line(p, "à la plage")
        self.button(p, "Publier")
        self.tap(p)
        self.slide(p, "L", a)
        t = self.table("cleanups", [("ramassage", 2.5), ("statut", 2.4)])
        self.add_row(t, ["Endoume", ("à venir", C)], P(-.6, 0), "Endoume")
        self.wipe()
        ch = self.table("conversations", [("chat", 4.2)], side="L")
        g = self.group(label="la brigade")
        self.cap("Le chat s'ouvre, la brigade est prévenue", "C")
        self.add_row(ch, ["sortie Endoume"])
        self.bells(P(-1, 0), g[0])
        self.wipe()
        a = self.actor("Léa")
        t = self.table("cleanups", [("ramassage", 2.5), ("statut", 2.4)])
        self.cap("Léa, bénévole, envoie une demande", "C")
        self.add_row(t, ["Prado", ("proposé", U)], a, "Prado")
        self.cap("Une date passée est refusée", "X")
        self.refuse(a, t, "hier")


class UC_RAM_02(Ram):
    uc, titre, api = "UC-RAM-02", "Consulter un ramassage", "GET /cleanups/{id}"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.cap("Léa consulte les ramassages", "R")
        self.play(m.FadeOut(a.g), run_time=.3)
        t = self.table("cleanups", [("ramassage", 2.6), ("statut", 2.4)],
                       [["Endoume", ("à venir", C)], ["Prado", ("à venir", C)]], side="L")
        self.line(p, "À venir", MUTED)
        for i, n in enumerate(("Endoume", "Prado")):
            self.read(t, i)
            self.line(p, n, R, True)
        self.cap("Léa ouvre la fiche", "R")
        self.blank(p)
        self.line(p, "Endoume", R, True)
        self.line(p, "dimanche 10 h")
        self.line(p, "8 inscrit·es")
        self.button(p, "S'inscrire")
        self.wipe()
        t = self.table("cleanups", [("sortie", 2.5), ("type", 2.5)],
                       [["Endoume", "brigade"], ["Littoral", "événement"]], side="L")
        p = self.device()
        self.line(p, "sans compte", MUTED)
        self.cap("Sans compte, on voit les grands événements", "X")
        lk = lock(X, 1.2).move_to(P(t.x + t.w + .5, t.ry(0)))
        self.play(m.FadeIn(lk, scale=1.4), run_time=.4)
        self.read(t, 1)
        self.line(p, "Littoral", R, True)


class UC_RAM_03(Ram):
    uc, titre, api = "UC-RAM-03", "Modifier un ramassage", "PATCH /cleanups/{id}"

    def story(self):
        self.actor("Sam", role="organise")
        p = self.device()
        self.line(p, "Endoume", bold=True)
        self.line(p, "dimanche")
        self.cap("Sam change la date", "U")
        self.rewrite(p, 1, "samedi", U, True)
        self.button(p, "Enregistrer")
        self.tap(p)
        self.wipe()
        _, t = self.offline("samedi", ("cleanups", [("ramassage", 2.4), ("jour", 2.4)]), [["Endoume", "dimanche"]],
                            lambda t: self.change(t, 0, 1, "samedi"), keep="Sans réseau, le téléphone garde l'action")
        self.audit(t)
        self.wipe()
        t = self.table("users_cleanups_register", [("bénévole", 2.4), ("statut", 2.4)],
                       [["Léa", ("inscrite", C)], ["Noé", ("inscrit", C)]], side="L")
        g = self.group(2, colors=(C, GREY))
        self.cap("Les inscrit·es reçoivent la nouvelle date", "U")
        self.bells(P(.1, 0), g)
        self.wipe()
        a = self.actor("Sam", role="organise")
        t = self.table("cleanups", [("ramassage", 2.4), ("statut", 2.4)], [["Endoume", ("en cours", U)]])
        self.cap("Le ramassage a commencé : trop tard", "X")
        self.refuse(a, t, "lundi")


class UC_RAM_04(Ram):
    uc, titre, api = "UC-RAM-04", "Annuler un ramassage", "POST /cleanups/{id}/cancellation"

    def story(self):
        a = self.actor("Sam", role="organise")
        p = self.device()
        self.line(p, "dimanche 10 h")
        self.button(p, "Annuler", D)
        self.cap("Sam annule le ramassage", "U")
        self.line(p, "motif : orage", D, True)
        self.tap(p)
        self.slide(p, "L", a)
        t = self.table("cleanups", [("ramassage", 2.5), ("statut", 2.4)], [["Endoume", ("à venir", C)]])
        self.change(t, 0, 1, ("annulé", D), U, P(-.8, 0), "orage")
        self.wipe()
        self.actor("Léa", role="inscrite")
        p = self.device()
        self.cap("Léa reçoit le motif", "R")
        b = bell(INK, 1.5).move_to(p.line_at(0) + P(0, -.1))
        self.play(m.FadeIn(b, shift=m.DOWN * .4), run_time=.4)
        self.play(m.Rotate(b, .35, rate_func=m.there_and_back), run_time=.5)
        pop = G(box(2.2, 1.5, "#FBEDEB", D, 4, .12),
                G(T("Annulé", 32, D, bold=True), T("orage", 28)).arrange(m.DOWN, buff=.28)).move_to(p.at + P(0, -.1))
        self.play(m.FadeIn(pop, scale=.7), run_time=.5)
        self.wipe()
        q = self.table("users_cleanups_equipment_lend", [("matériel", 2.5), ("prévu", 1.7)], [["pinces", "5"]])
        chat = G(bubble("On prend quoi ?", GREY), bubble("Des gants !", C)).arrange(m.DOWN, buff=.3)
        chat[0].shift(P(-.4, 0)), chat[1].shift(P(.4, 0))
        chat.move_to(P(-3.6, .5))
        self.show1(chat)
        self.cap("Le matériel prévu est libéré", "D")
        self.delete(q, 0)
        self.cap("Le chat passe en lecture seule", "U")
        lk = lock(U, 1.5).move_to(P(-3.6, -1.2))
        self.play(m.FadeIn(lk, scale=1.4), run_time=.5)
        self.cap("48 h plus tard, il disparaît", "D")
        self.play(m.FadeOut(chat, shift=m.DOWN * .3), m.FadeOut(lk), run_time=.8)
        self.wipe()
        a = self.actor("Sam", role="organise")
        t = self.table("cleanups", [("ramassage", 2.4), ("statut", 2.4)], [["Prado", ("à venir", C)]])
        self.cap("Sans motif, Sam ne peut pas annuler", "X")
        self.refuse(a, t, "motif vide")


class UC_RAM_05(Ram):
    uc, titre, api = "UC-RAM-05", "Passer l'organisation", "POST /cleanups/{id}/handover"

    def duo(self):
        a = self.actor("Sam")
        b = self.actor("Léa", "R", role="inscrite")
        st = star(U, .38).move_to(P(a.x, 1.85))
        self.play(m.FadeIn(st, scale=.5), run_time=.3)
        return a, b, st

    def ghost(self, st):
        g = star("#E9D3A8", .38).move_to(st)
        self.remove(st)
        self.add(g, st)
        return g

    def story(self):
        a, b, st = self.duo()
        self.cap("Sam propose l'organisation à Léa", "C")
        self.play(self.ghost(st).animate(path_arc=-.2).move_to(P(b.x, 1.85)), run_time=1)
        self.cap("Sam garde les droits en attendant", "U")
        self.play(m.Indicate(st, color=U, scale_factor=1.3), run_time=.6)
        self.wipe()
        h = self.table("handovers", [("vers", 2.0), ("statut", 2.6)], [["Léa", ("proposé", U)]], side="L")
        c = self.table("cleanups", [("ramassage", 2.5), ("organise", 2.1)], [["Endoume", "Sam"]])
        self.cap("Léa accepte", "U")
        self.change(h, 0, 1, ("accepté", C), C)
        self.change(c, 0, 1, "Léa", U)
        self.wipe()
        a, b, st = self.duo()
        self.cap("Léa organise, Sam reste inscrit·e", "U")
        self.play(st.animate(path_arc=-.2).move_to(P(b.x, 1.85)), run_time=1)
        self.wait(.3)
        self.wipe()
        e = self.icon(star(U, .8), "Léa organise", "L")
        g = self.group(label="les inscrit·es")
        self.cap("Les inscrit·es apprennent le changement", "U")
        self.bells(e[0], g[0])
        self.wipe()
        a, b, st = self.duo()
        self.cap("Si Léa refuse, Sam garde l'organisation", "X")
        tr = self.ghost(st)
        self.play(tr.animate.move_to(P(b.x - 1.7, 1.85)), run_time=.7)
        cr = cross(X, .28, 11).move_to(P(b.x - .9, 1.85))
        self.play(m.FadeIn(cr, scale=1.6), tr.animate.set_color(X), run_time=.25)
        self.play(tr.animate.move_to(st), run_time=.7)
        self.play(m.FadeOut(tr), m.Indicate(st, color=U, scale_factor=1.3), run_time=.5)


class UC_RAM_06(Ram):
    uc, titre, api = "UC-RAM-06", "Gérer les thématiques", "POST /themes"

    def story(self):
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex crée une thématique", "C")
        self.line(w, "Bouteilles", C, True)
        self.line(w, "à compter : verte, brune")
        self.button(w, "Enregistrer")
        self.tap(w)
        self.slide(w, "L", a)
        t = self.table("themes", [("nom", 2.5), ("statut", 2.6)])
        self.add_row(t, ["Bouteilles", ("active", C)], w, "Bouteilles")
        self.wipe()
        t = self.table("themes", [("nom", 2.5), ("statut", 2.5)], [["Bouteilles", ("active", C)]], side="L")
        e = self.table("theme_items", [("à compter", 3.2)])
        self.cap("Elle liste les déchets à compter", "C")
        for i, n in enumerate(("verte", "brune")):
            self.add_row(e, [n])
            self.link(t, 0, e, i)
        self.wipe()
        t = self.table("themes", [("nom", 2.5), ("statut", 2.5)], [["Bouteilles", ("active", C)]], side="L")
        p = self.device()
        self.line(p, "Thématique ?", MUTED)
        self.cap("Sam la choisit pour son ramassage", "R")
        self.read(t, 0, p, "Bouteilles")
        self.line(p, "Bouteilles", C, True)
        self.wipe()
        a = self.actor("Alex")
        t = self.table("themes", [("nom", 2.5), ("statut", 2.6)], [["Bouteilles", ("active", C)]])
        self.cap("Une thématique utilisée ne se supprime pas", "X")
        self.refuse(a, t, "supprimer")
        self.wipe()
        a = self.actor("Alex")
        t = self.table("themes", [("nom", 2.5), ("statut", 2.6)], [["Bouteilles", ("active", C)]])
        self.cap("Alex la désactive, ses chiffres restent", "U")
        self.change(t, 0, 1, ("inactive", GREY), U)


class UC_RAM_07(Ram):
    uc, titre, api = "UC-RAM-07", "Valider la demande d'un·e bénévole", "POST /cleanups/{id}/approval"
    COLS = [("demande", 2.3), ("statut", 2.5)]

    def story(self):
        a = self.actor("Sam")
        p = self.device()
        self.line(p, "Léa propose", MUTED)
        self.line(p, "Prado", bold=True)
        self.line(p, "dimanche 10 h")
        self.button(p, "Valider")
        self.cap("Sam valide la demande de Léa", "U")
        self.tap(p)
        self.slide(p, "L", a)
        t = self.table("cleanups", self.COLS, [["Prado", ("proposé", U)]])
        self.change(t, 0, 1, ("à venir", C), C, P(-.8, 0), "valider")
        self.wipe()
        b = self.actor("Léa", role="bénévole")
        g = self.group(label="la brigade")
        self.cap("Léa devient référente de ce ramassage", "U")
        st = star(U, .38).move_to(P(b.x, 1.85))
        self.play(m.FadeIn(st, scale=2), run_time=.5)
        self.cap("Le chat s'ouvre, la brigade est prévenue", "C")
        bu = bubble("Bienvenue !", C).move_to(P(-.6, 1.85))
        self.play(m.FadeIn(bu, scale=.6), run_time=.4)
        self.bells(P(-.6, .9), g[0])
        self.wipe()
        a = self.actor("Sam")
        t = self.table("cleanups", self.COLS, [["Prado", ("proposé", U)]])
        self.cap("Sam peut refuser, avec un motif", "X")
        self.change(t, 0, 1, ("refusé", X), X, a, "trop loin")
        self.wipe()
        ck = self.icon(clock(), "heure de début", "L", 3)
        t = self.table("cleanups", self.COLS, [["Prado", ("proposé", U)]])
        self.cap("Sans réponse, la demande expire", "U")
        self.play(m.Rotate(ck[0][1], -2 * m.PI, about_point=ck[0][0].get_center()), run_time=.9)
        self.change(t, 0, 1, ("expiré", GREY), GREY)


class UC_RAM_09(Ram):
    uc, titre, api = "UC-RAM-09", "S'inscrire à un ramassage", "POST /cleanups/{id}/registration"

    def story(self):
        self.actor("Léa", role="hors brigade")
        p = self.device()
        self.line(p, "dimanche 10 h", bold=True)
        self.cap("Léa s'inscrit, même hors de la brigade", "C")
        c = self.boxes(p, ["gants", "chasuble", "pince"])
        self.tick(c[0])
        self.tick(c[2])
        self.button(p, "S'inscrire")
        self.tap(p)
        self.wipe()
        self.offline("inscription", ("users_cleanups_register", [("bénévole", 2.4), ("statut", 2.4)]), [],
                     lambda t: self.add_row(t, ["Léa", ("inscrite", C)]),
                     keep="Sans réseau, le téléphone garde l'inscription")
        self.wipe()
        v = G(*[case(x) for x in ("gants", "chasuble", "pince")]).arrange(m.DOWN, buff=.35, aligned_edge=m.LEFT)
        v.move_to(P(-3.3, .2))
        for i in (0, 2):
            v[i].add(check(C, .2, 8).move_to(v[i][0]))
        self.show1(v)
        s = self.actor("Sam", "R", role="organise")
        self.cap("Sam fournira la chasuble", "R")
        tok = pill("chasuble", U, 26).move_to(P(-.9, v[1].get_center()[1]))
        self.play(m.FadeIn(tok), run_time=.2)
        self.play(tok.animate.move_to(P(s.x, 1.9)), run_time=.9)
        self.wipe()

        # refus tardif : la sortie a commencé pendant la coupure
        za = T("téléphone (SQLite)", 28, SQL, bold=True).move_to(P(0, 2.15)).align_to(P(-MX, 0), m.LEFT)
        q = self.table("file d'attente", [("action", 2.5), ("statut", 2.5)], [["inscription", ("en attente", GREY)]],
                       side="L", show=False)
        t = self.table("cleanups", [("ramassage", 2.4), ("statut", 2.3)], [["Endoume", ("à venir", C)]], show=False)
        zb = T("serveur", 28, MUTED, bold=True).move_to(P(0, 2.15)).align_to(P(t.x, 0), m.LEFT)
        wall = m.DashedLine(P(-.15, 1.2), P(-.15, -2.1), color=GREY, stroke_width=4)
        w = no_wifi(1.1).move_to(P(-.15, 1.75))
        self.play(*[m.FadeIn(x) for x in (za, zb, wall, w, q.everything(), t.everything())], run_time=.5)
        self.cap("Le ramassage commence, toujours sans réseau", "U")
        ck = clock(MUTED, 1.6).move_to(P(t.x + t.w / 2, -1.5))
        self.play(m.FadeIn(ck), run_time=.2)
        self.play(m.Rotate(ck[2], -2 * m.PI, about_point=ck[0].get_center()),
                  m.Rotate(ck[1], -6 * m.PI, about_point=ck[0].get_center()), run_time=1.1)
        self.change(t, 0, 1, ("en cours", U))
        self.cap("Le réseau revient : le serveur refuse", "X")
        self.play(m.FadeOut(w), m.FadeIn(wifi(C, 1.1).move_to(w)), wall.animate.set_stroke(C, opacity=.4),
                  m.FadeOut(ck), run_time=.4)
        home = P(-3.6, q.ry(1))
        tok = pill("inscription", GREY, 26).move_to(home)
        self.play(m.FadeIn(tok), run_time=.2)
        hit = P(t.x - tok.width / 2 - .1, q.ry(1))
        self.play(tok.animate.move_to(hit), run_time=.6)
        red = pill("inscription", X, 26).move_to(hit)
        cr = cross(X, .28, 11).move_to(P(t.x + .5, q.ry(1)))
        self.play(m.FadeOut(tok), m.FadeIn(red), m.FadeIn(cr, scale=1.6), run_time=.2)
        self.play(red.animate.move_to(home), run_time=.5)
        self.play(m.FadeOut(red), *self.put(q, 0, 1, ("refusé", X), X), run_time=.6)
        self.wipe()
        self.actor("Léa", role="hors brigade")
        p = self.device()
        self.cap("Léa lit ses « saisies refusées »", "R")
        self.line(p, "Saisies refusées", X, True, 26)
        self.line(p, cross(X, .22, 9))
        self.line(p, "inscription", bold=True)
        self.line(p, "déjà commencé", MUTED)


class UC_RAM_10(Ram):
    uc, titre, api = "UC-RAM-10", "Se désinscrire", "POST /cleanups/{id}/registration/cancellation"

    def story(self):
        self.actor("Léa", role="inscrite")
        p = self.device()
        self.line(p, "dimanche 10 h", bold=True)
        self.line(p, "Inscrite", C)
        self.button(p, "Se désinscrire", D)
        self.cap("Léa se désinscrit", "U")
        self.tap(p)
        self.wipe()
        self.offline("départ", ("users_cleanups_register", [("bénévole", 2.4), ("statut", 2.4)]),
                     [["Noé", ("inscrit", C)], ["Léa", ("inscrite", C)]],
                     lambda t: self.change(t, 1, 1, ("retirée", D), U),
                     keep="Sans réseau, le téléphone garde l'action")
        self.wipe()
        pts = [P(-3.6, .65), P(-1.9, .65), P(-1.9, -1.0), P(-3.6, -1.0)]
        ring = box(4.0, 3.9, "#F3F0EA", LINE, 3, .5).move_to(P(-2.75, -.3))
        ppl = [person(c, 1.8).move_to(q) for c, q in zip((GREY, GREY, C, GREY), pts)]
        lab = T("chat", 28, MUTED, bold=True).move_to(P(-2.75, 2.05))
        self.show1(ring, lab, *ppl)
        self.cap("Léa sort du chat", "U")
        self.play(ppl[2].animate.move_to(P(3.3, -1.0)), run_time=1)
        self.play(m.FadeOut(ppl[2], shift=m.RIGHT * .5), run_time=.4)
        self.wipe()
        n = T("3", 120, INK, bold=True).move_to(P(-3.3, .5))
        l = T("chasubles à fournir", 30, MUTED).move_to(P(-3.3, -.8))
        self.show1(n, l)
        s = self.actor("Sam", "R", role="organise")
        self.cap("Sam a une chasuble de moins à fournir", "U")
        n2 = T("2", 120, U, bold=True).move_to(n)
        self.play(m.FadeOut(n, shift=m.UP * .3), m.FadeIn(n2, shift=m.UP * .3), run_time=.5)
        self.notify(P(-1.8, .5), P(s.x, 1.95))
        self.wipe()
        self.actor("Léa", role="inscrite")
        p = self.device()
        self.line(p, "Mon matériel", bold=True)
        c = self.boxes(p, ["gants", "chasuble"])
        self.cap("Léa peut aussi changer son matériel", "U")
        self.tick(c[1])
        self.wipe()
        a = self.actor("Sam", role="organise")
        t = self.table("users_cleanups_register", [("bénévole", 2.4), ("statut", 2.4)], [["Sam", ("inscrit·e", C)]])
        self.cap("Qui organise ne peut pas se désinscrire", "X")
        self.refuse(a, t, "départ")


class UC_RAM_11(Ram):
    uc, titre, api = "UC-RAM-11", "Suivre les inscrit·es et le matériel", "PUT /cleanups/{id}/lent-equipment"

    def story(self):
        a = self.actor("Sam", role="organise")
        p = self.device()
        self.cap("Sam regarde qui vient", "R")
        self.play(m.FadeOut(a.g), run_time=.3)
        t = self.table("users_cleanups_register", [("bénévole", 2.4), ("statut", 2.4)],
                       [["Léa", ("inscrite", C)], ["Noé", ("inscrit", C)]], side="L")
        self.line(p, "à fournir", MUTED)
        for i, s in enumerate(("Léa : pince", "Noé : pince")):
            self.read(t, i)
            self.line(p, s, R, True)
        self.wipe()
        self.actor("Sam", role="organise")
        p = self.device()
        self.line(p, "pinces à prêter", MUTED)
        self.line(p, T("0", 60, INK, bold=True))
        self.cap("Sam prévoit deux pinces", "U")
        for v in "12":
            self.rewrite(p, 1, T(v, 60, U, bold=True))
        self.button(p, "Enregistrer")
        self.tap(p)
        self.wipe()
        self.offline("2 pinces", ("users_cleanups_equipment_lend", [("matériel", 2.3), ("prévu", 1.8)]), [["pinces", "0"]],
                     lambda t: self.change(t, 0, 1, "2"), keep="Sans réseau, le téléphone garde l'action")
        self.wipe()
        mo = self.icon(moon(), "la veille", "L", 2.2)
        p = self.device()
        self.cap("La veille, Sam reçoit un rappel", "R")
        b = bell(INK, 1.0).move_to(mo[0])
        self.play(m.FadeIn(b, scale=.6), run_time=.25)
        self.play(b.animate(path_arc=-.4).move_to(p.line_at(0) + P(0, .1)), run_time=.9)
        self.play(m.Rotate(b, .35, rate_func=m.there_and_back), run_time=.5)
        p.items.append(b)
        self.line(p, "À apporter", bold=True)
        self.line(p, "2 pinces", U, True)
        self.wipe()
        a = self.actor("Léa", role="inscrite")
        k = self.icon(lock(), "Gérer", "R", 3)
        self.cap("Léa n'accède pas à la gestion", "X")
        self.refuse(a, k, "ouvrir")


class UC_RAM_12(Ram):
    uc, titre, api = "UC-RAM-12", "Valider les présences", "PUT /cleanups/{id}/attendance"

    def story(self):
        a = self.actor("Sam", role="organise")
        p = self.device()
        c = self.boxes(p, ["Léa", "Noé", "Inès"])
        self.cap("Sam coche les personnes présentes", "U")
        self.tick(c[0])
        self.tick(c[1])
        self.line(p, "+ 3 sans compte", MUTED, size=26)
        self.button(p, "Valider")
        self.tap(p)
        self.slide(p, "L", a)
        E = ("inscrit·e", GREY)
        self.pocket(p, "présences", ("users_cleanups_register", [("bénévole", 2.3), ("présence", 2.5)]),
                    [["Léa", E], ["Noé", E], ["Inès", E]],
                    lambda t: [self.change(t, i, 1, v, v[1]) for i, v in
                               enumerate((("présent·e", C), ("présent·e", C), ("absent·e", D)))],
                    "Sans réseau, le téléphone garde les présences")
        self.wipe()
        l = self.actor("Léa")
        o = self.table("point_operations", [("bénévole", 2.4), ("points", 1.9)])
        self.cap("Léa gagne 10 points et 100 XP", "C")
        self.add_row(o, ["Léa", "+10"], l, "présente")
        x = pill("+100 XP", U, 30).move_to(P(l.x, 1.8))
        self.play(m.FadeIn(x, shift=m.UP * .4), run_time=.5)
        self.wipe()
        a = self.actor("Sam", role="organise")
        t = self.table("cleanups", [("ramassage", 2.4), ("statut", 2.3)], [["Prado", ("à venir", C)]])
        self.cap("Sam doit attendre le début du ramassage", "X")
        self.refuse(a, t, "présences")


class UC_RAM_13(Ram):
    uc, titre, api = "UC-RAM-13", "Signaler une présence oubliée", "POST /cleanups/{id}/attendance-claims"

    def story(self):
        a = self.actor("Léa")
        p = self.device()
        self.line(p, "Endoume", bold=True)
        self.line(p, "terminé", MUTED)
        self.line(p, "0 présence", D)
        self.button(p, "J'étais là")
        self.cap("Léa signale une présence oubliée", "C")
        self.tap(p)
        self.slide(p, "L", a)
        self.pocket(p, "oubli", ("users_cleanups_report_absence", [("bénévole", 2.2), ("oubli", 2.6)]), [],
                    lambda t: self.add_row(t, ["Léa", ("en attente", U)]), "Sans réseau, le téléphone garde le signalement")
        self.wipe()
        s = self.actor("Sam", role="organise")
        t = self.table("users_cleanups_register", [("bénévole", 2.2), ("présence", 2.5)], [["Léa", ("oubliée", GREY)]])
        self.cap("Sam confirme la présence de Léa", "U")
        self.change(t, 0, 1, ("présente", C), C, s, "confirmer")
        self.wipe()
        l = self.actor("Léa")
        o = self.table("point_operations", [("bénévole", 2.4), ("points", 1.9)])
        self.cap("Léa gagne ses points", "C")
        self.add_row(o, ["Léa", "+10"])
        self.notify(P(.2, 1.9), P(l.x, 1.9))
        self.wipe()
        l = self.actor("Léa")
        s = self.actor("Sam", "R", role="organise")
        self.cap("Sam peut refuser, Léa est prévenue", "X")
        self.refuse(l, s, "oubli")


class UC_RAM_14(Ram):
    uc, titre, api = "UC-RAM-14", "Saisir le bilan", "PUT /cleanups/{id}/report"

    def story(self):
        # ---- Sam et son téléphone, sans réseau
        sam = self.actor("Sam")
        p = Device("phone", .7)
        self.play(m.FadeIn(p.body), run_time=.35)
        no = G(no_wifi(1.3), T("pas de réseau", 28, X, bold=True)).arrange(m.DOWN, buff=.25).move_to(P(4.5, 1.2))
        self.play(m.FadeIn(no), run_time=.4)
        self.cap("Sam pèse les déchets", "C")
        self.line(p, "verre  7 kg")
        self.line(p, "plastique  5 kg")
        tot = T("12 kg", 48, C, bold=True).move_to(p.line_at(2) + P(0, -.1))
        self.play(m.FadeIn(tot, scale=.6), run_time=.4)
        p.items.append(tot)
        self.wait(.4)
        self.cap("Sam saisit le matériel", "C")
        ma = T("4 pinces sur 5", 28).move_to(p.line_at(3) + P(0, -.25))
        self.play(m.FadeIn(ma), run_time=.35)
        p.items.append(ma)
        self.wait(.4)
        self.button(p, "Envoyer")
        self.cap("Sam envoie le bilan", "C")
        self.tap(p)
        self.wipe()

        # ---- le téléphone à gauche, le serveur à droite
        za = T("téléphone (SQLite)", 28, SQL, bold=True).move_to(P(0, 2.15)).align_to(P(-MX, 0), m.LEFT)
        q = self.table("file d'attente", [("action", 2.5), ("statut", 2.6)], side="L", show=False)
        eq = self.table("equipment", [("matériel", 2.3), ("stock", 1.8)], [["pinces", "20"]], show=False)
        zb = T("serveur", 28, MUTED, bold=True).move_to(P(0, 2.15)).align_to(P(eq.x, 0), m.LEFT)
        gap = (-1.0 + eq.x) / 2
        wall = m.DashedLine(P(gap, 1.2), P(gap, -2.2), color=GREY, stroke_width=4)
        w = no_wifi(1.1).move_to(P(gap, 1.75))
        self.play(*[m.FadeIn(x) for x in (za, zb, wall, w, q.frame, eq.everything())], run_time=.6)
        self.cap("Le téléphone garde tout", "Q")
        for s in ("−5 pinces", "+4 pinces", "bilan"):
            self.play(*self.insert_now(q, [s, ("en attente", GREY)], SQL), run_time=.6)
        self.wait(.4)
        self.cap("Sam éteint son téléphone : rien ne se perd")
        off = box(5.1, 4.65, INK, INK, 0, .25).move_to(P(-3.55, 0))
        scr = G(za, q.frame, *[x.g for x in q.rows])
        self.play(m.FadeOut(scr), m.FadeIn(off), run_time=.5)
        self.wait(.6)
        self.play(m.FadeOut(off), m.FadeIn(scr), run_time=.5)
        self.cap("Le réseau revient", "U")
        on = wifi(C, 1.1).move_to(w)
        self.play(m.FadeOut(w), m.FadeIn(on), wall.animate.set_stroke(C, opacity=.4), run_time=.5)

        def send(i, t, lab, col):
            k = pill(lab, col, 26).move_to(P(gap, q.ry(i)))
            self.play(m.FadeIn(k, scale=.6), run_time=.25)
            self.play(k.animate.move_to(t.slot(len(t.rows))), run_time=.9)
            return k
        self.cap("Le téléphone envoie, dans l'ordre", "U")
        for i, (lab, v) in enumerate((("−5", "15"), ("+4", "19"))):
            k = send(i, eq, lab, U)
            self.play(m.FadeOut(k), *self.put(eq, 0, 1, v), *self.put(q, i, 1, ("envoyé", C), C), run_time=.8)
            self.wait(.35)
        rp = self.table("reports", [("total", 1.8), ("statut", 2.3)], show=False)
        self.play(m.FadeOut(eq.everything()), run_time=.35)
        self.play(m.FadeIn(rp.frame), run_time=.35)
        k = send(2, rp, "bilan", C)
        self.play(m.FadeOut(k), *self.insert_now(rp, ["12 kg", ("à vérifier", U)]),
                  *self.put(q, 2, 1, ("envoyé", C), C), run_time=.8)
        self.wait(.4)
        self.cap("L'association reçoit le bilan", "R")
        self.play(m.FadeOut(rp.flash(0, R)), run_time=.9)


class UC_RAM_15(Ram):
    uc, titre, api = "UC-RAM-15", "Valider sa présence (QR code)", "POST /cleanups/{id}/attendance-scan"

    def story(self):
        poster = G(box(3.4, 4.2, CARD, LINE, 3, .12), T("Grand événement", 28, INK, bold=True).move_to(P(0, 1.65)),
                   qr(2.2).move_to(P(0, .15)), T("7 4 2 9", 34, MUTED, bold=True).move_to(P(0, -1.6))).move_to(P(-3.3, 0))
        self.show1(poster)
        p = self.device()
        self.cap("Léa scanne le QR code sur place", "R")
        fr = G(*[m.Line(P(x, y), P(x * .6, y), color=C, stroke_width=6) for x in (-.8, .8) for y in (-.8, .8)],
               *[m.Line(P(x, y), P(x, y * .6), color=C, stroke_width=6) for x in (-.8, .8) for y in (-.8, .8)])
        fr.move_to(p.at + P(0, .3))
        self.play(m.FadeIn(fr), run_time=.3)
        cp = poster[2].copy()
        self.play(cp.animate(path_arc=-.4).scale(.55).move_to(fr), run_time=.8)
        las = m.Line(P(-.9, 0), P(.9, 0), color=D, stroke_width=6).move_to(fr.get_top())
        self.add(las)
        self.play(las.animate.move_to(fr.get_bottom()), run_time=.6)
        self.play(m.FadeOut(las), run_time=.15)
        self.cap("Sans caméra, Léa saisit le code", "R")
        self.play(m.FadeOut(cp), m.FadeOut(fr), m.Indicate(poster[3], color=R), run_time=.5)
        code = G(*[G(box(.5, .7, CARD, INK, 3, .08), T(c, 34, bold=True)) for c in "7429"]).arrange(m.RIGHT, buff=.1)
        code.move_to(p.at + P(0, .3))
        for c in code:
            self.play(m.FadeIn(c, scale=1.3), run_time=.2)
        p.items.append(code)
        self.wait(.3)
        self.slide(p, "L", poster)
        self.pocket(p, "présence", ("users_cleanups_register", [("bénévole", 2.2), ("présence", 2.5)]), [],
                    lambda t: self.add_row(t, ["Léa", ("présente", C)]), "Sans réseau, le téléphone garde la présence")
        self.wipe()
        l = self.actor("Léa")
        o = self.table("point_operations", [("bénévole", 2.4), ("points", 1.9)])
        self.cap("Léa gagne 10 points et 100 XP", "C")
        self.add_row(o, ["Léa", "+10"], l, "présente")
        x = pill("+100 XP", U, 30).move_to(P(l.x, 1.8))
        self.play(m.FadeIn(x, shift=m.UP * .4), run_time=.5)
        self.wipe()
        a = self.actor("Léa")
        k = self.icon(qr(2.2).set_opacity(.35), "événement fini", "R")
        self.cap("Après l'événement, le code ne marche plus", "X")
        self.refuse(a, k, "présence")
