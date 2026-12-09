"""Lot 4 : messagerie (12 clips)."""
from base import *

PALE, GREENISH, RED_PALE, YELLOW = "#EFECE6", "#D5ECE1", "#F6DCD9", "#FBEBCB"
TEAM = {"Léa": C, "Sam": U, "Max": "#8A5A44", "Inès": "#C2577E", "Noé": R}


def badge(s, p):
    return G(m.Circle(radius=.27, fill_color=D, fill_opacity=1, stroke_width=0), T(s, 27, "#FFFFFF", bold=True)).move_to(p)


def lock(color=INK, s=1.0):
    """Cadenas à anse haute."""
    a = m.RoundedRectangle(corner_radius=.14, width=.3, height=.5, color=color, stroke_width=6 * s, fill_opacity=0).move_to(P(0, .2))
    return G(a, box(.52, .42, color, color, 0, .06).move_to(P(0, 0))).scale(s)


class Chat:
    """Une conversation : un cadre, un titre, des bulles."""

    def __init__(self, x, title):
        self.x, self.w, self.y0, self.n = x, 4.9, 1.0, 0
        self.body = box(self.w, 4.5, CARD, INK, 3, .22).move_to(P(x, 0))
        self.title = T(title, 28, bold=True).move_to(P(x, 1.88))
        self.rule = m.Line(P(x - 2.45, 1.52), P(x + 2.45, 1.52), color=INK, stroke_width=3)
        self.items = []

    @property
    def at(self):
        return self.body.get_center()

    def all(self):
        return G(self.body, self.title, self.rule, *self.items)

    def y(self, i):
        return self.y0 - .85 * i


class Msg(Clip):
    def chat(self, side="R", title="Brigade Endoume"):
        ch = Chat(-3.55 if side == "L" else 3.55, title)
        self.play(m.FadeIn(ch.body), m.FadeIn(ch.title), m.FadeIn(ch.rule), run_time=.4)
        return ch

    def bub(self, ch, s, who, i=None, me=False, color=None):
        """Bulle : à gauche avec la silhouette de who, à droite (verte) si me."""
        i = ch.n if i is None else i
        t = T(s, 27)
        b = G(box(t.width + .5, .62, color or (GREENISH if me else PALE), LINE, 0, .26), t)
        if me:
            return b.move_to(P(0, ch.y(i))).align_to(P(ch.x + 2.2, 0), m.RIGHT)
        g = G(person(TEAM[who], .85), b).arrange(m.RIGHT, buff=.15)
        return g.move_to(P(0, ch.y(i))).align_to(P(ch.x - 2.25, 0), m.LEFT)

    def say(self, ch, s, who="Léa", me=False, src=None, color=None):
        b = self.bub(ch, s, who, None, me, color)
        ch.n += 1
        ch.items.append(b)
        if src is not None:
            end = b.get_center()
            b.move_to(src)
            self.play(m.FadeIn(b, scale=.5), run_time=.25)
            self.play(b.animate(path_arc=-.3).move_to(end), run_time=.7)
            self.wait(.3)
        else:
            self.play(m.FadeIn(b, shift=m.UP * .2), run_time=.4)
        return b

    def sysmsg(self, ch, s, color=MUTED):
        """Message système : centré, sans auteur."""
        t = T(s, 27, color, bold=True).move_to(P(ch.x, ch.y(ch.n)))
        ch.n += 1
        ch.items.append(t)
        self.play(m.FadeIn(t, shift=m.UP * .2), run_time=.4)
        return t

    def swap(self, ch, old, new):
        ch.items[ch.items.index(old)] = new
        self.play(m.FadeOut(old), m.FadeIn(new), run_time=.5)
        return new

    def pinbar(self, ch, s):
        g = G(pin(U, .8), T(s, 26, bold=True)).arrange(m.RIGHT, buff=.2)
        bar = box(4.5, .62, YELLOW, U, 0, .12)
        return G(bar, g.move_to(bar)).move_to(P(ch.x, 1.1))

    def pinned(self, ch, s):
        ch.y0 = .25
        p = self.pinbar(ch, s)
        ch.items.append(p)
        self.play(m.FadeIn(p), run_time=.35)
        return p

    def gone(self, ch, it):
        ch.items.remove(it)
        self.play(m.FadeOut(it), run_time=.45)

    def left(self, ch, *drop):
        """La conversation glisse à gauche : place à une table."""
        dx = -3.55 - ch.x
        ch.x = -3.55
        g = [ch.body, ch.title, ch.rule, *ch.items]
        self.play(*[m.FadeOut(self._g(k)) for k in drop], *[x.animate.shift(P(dx, 0)) for x in g], run_time=.6)

    def crowd(self, names, x=3.4, s=1.5):
        out = []
        for k, n in enumerate(names):
            g = G(person(TEAM[n], s), T(n, 28, bold=True)).arrange(m.DOWN, buff=.15)
            out.append(g.move_to(P(x + 1.6 * (k - (len(names) - 1) / 2), -.4)))
        self.play(*[m.FadeIn(g, shift=m.UP * .12) for g in out], run_time=.45)
        return out

    def ring(self, src, people):
        """Une cloche part vers chacun·e et reste au-dessus."""
        bs = [bell(U, 1.3).move_to(src) for _ in people]
        self.play(*[m.FadeIn(b, scale=.5) for b in bs], run_time=.25)
        self.play(*[b.animate(path_arc=-.3).move_to(p.get_top() + P(0, .6)) for b, p in zip(bs, people)], run_time=.8)
        self.play(*[m.Indicate(b, color=U) for b in bs], run_time=.5)
        self.wait(.4)
        return bs

    # ---------------- sondage dans une conversation
    def poll(self, ch, q, opts):
        ch.q = T(q, 28, bold=True).move_to(P(ch.x, 1.05))
        ch.items.append(ch.q)
        ch.bars, an = [], [m.FadeIn(ch.q)]
        for k, (name, n, f) in enumerate(opts):
            y = .3 - 1.15 * k
            lab = T(name, 28).move_to(P(0, y)).align_to(P(ch.x - 2.1, 0), m.LEFT)
            back = box(4.2, .24, PALE, PALE, 0, .12).move_to(P(ch.x, y - .45))
            val, bar = self.pval(ch, k, n), self.pbar(ch, k, f)
            ch.bars.append([val, bar])
            ch.items += [lab, back, bar, val]
            an += [m.FadeIn(x) for x in (lab, back, bar, val)]
        self.play(*an, run_time=.5)

    def pval(self, ch, k, s):
        return T(s, 28, R, bold=True).move_to(P(0, .3 - 1.15 * k)).align_to(P(ch.x + 2.1, 0), m.RIGHT)

    def pbar(self, ch, k, f):
        return box(max(4.2 * f, .24), .24, R, R, 0, .12, 1 if f else 0).move_to(P(0, -.15 - 1.15 * k)).align_to(P(ch.x - 2.1, 0), m.LEFT)

    def votes(self, ch, vals):
        an = []
        for k, (s, f) in enumerate(vals):
            v, b = ch.bars[k]
            nv = self.pval(ch, k, s)
            ch.items[ch.items.index(v)] = nv
            ch.bars[k][0] = nv
            an += [m.FadeOut(v), m.FadeIn(nv), m.Transform(b, self.pbar(ch, k, f))]
        self.play(*an, run_time=.8)
        self.wait(.3)

    def press(self, p):
        """Appui (long) sur un point de l'écran."""
        d = m.Circle(radius=.2, fill_color=INK, fill_opacity=.4, stroke_width=0).move_to(p)
        self.play(m.FadeIn(d, scale=2), run_time=.3)
        self.wait(.25)
        self.play(m.FadeOut(d, scale=1.8), run_time=.3)


class UC_MSG_01(Msg):
    uc, titre, api = "UC-MSG-01", "Participer à un sondage", "PUT /conversations/{id}/polls/{pollId}/vote"

    def story(self):
        a = self.actor("Léa")
        ch = self.chat()
        self.cap("Léa ouvre le sondage de sa brigade", "R")
        self.poll(ch, "Quel jour ?", [("Samedi", "1 · 33 %", .33), ("Dimanche", "2 · 67 %", .67)])
        self.wait(.5)
        self.left(ch, a)
        t = self.table("users_poll_options", [("membre", 1.7), ("réponse", 2.3)])
        self.cap("Léa vote samedi", "C")
        self.press(P(ch.x - .2, .3))
        self.add_row(t, ["Léa", "Samedi"], P(ch.x, .3), "Samedi")
        self.votes(ch, [("2 · 50 %", .5), ("2 · 50 %", .5)])
        self.cap("Léa change d'avis", "U")
        self.press(P(ch.x, -.85))
        self.change(t, 0, 1, "Dimanche", src=P(ch.x, -.85))
        self.votes(ch, [("1 · 25 %", .25), ("3 · 75 %", .75)])
        self.cap("Le sondage se ferme, Léa ne vote plus", "X")
        k = lock(X, .9).move_to(P(ch.x + 2.0, 1.02))
        self.play(m.FadeIn(k, scale=1.5), run_time=.4)
        self.refuse(P(ch.x, -1.8), t, "Samedi")


class UC_MSG_02(Msg):
    uc, titre, api = "UC-MSG-02", "Création de messagerie par brigade", "POST /brigades"

    def story(self):
        b = self.table("brigades", [("nom", 3.4)], side="L")
        self.cap("Alex crée une brigade", "C")
        a = self.actor("Alex", "R")
        self.add_row(b, ["Endoume"], P(1.6, 0))
        self.play(m.FadeOut(a.g), run_time=.3)
        self.cap("Son chat naît avec elle", "C")
        t = self.table("conversations", [("chat", 4.2)])
        self.add_row(t, ["Brigade Endoume"], b, "chat")
        self.link(b, 0, t, 0)
        self.wipe()
        ch = self.chat("L")
        t = self.table("users_conversations", [("membre", 2.0), ("alertes", 2.8)])
        self.cap("Les membres entrent dans le chat", "C")
        pp = []
        for k, n in enumerate(("Léa", "Sam")):
            g = G(person(TEAM[n], 1.5), T(n, 28, bold=True)).arrange(m.DOWN, buff=.12).move_to(P(ch.x - 1 + 2 * k, .6))
            pp.append(g)
            self.play(m.FadeIn(g, shift=m.UP * .5), run_time=.4)
            self.add_row(t, [n, ("important", U)], g, n)
        st = star(U, .24).move_to(pp[1].get_corner(m.UR) + P(.2, 0))
        self.play(m.FadeIn(st, scale=2), run_time=.4)
        self.cap("Le système souhaite la bienvenue", "C")
        ch.n, ch.y0 = 2, .65
        self.sysmsg(ch, "Bienvenue dans le chat !")
        self.cap("Les membres sont notifié·es")
        bs = [bell(U, .8).move_to(P(ch.x, -1.05)) for _ in pp]
        self.play(*[m.FadeIn(x, scale=.5) for x in bs], run_time=.25)
        self.play(*[x.animate.move_to(p.get_center() + P(-.8, .2)) for x, p in zip(bs, pp)], run_time=.8)
        self.play(*[m.Indicate(x, color=U) for x in bs], run_time=.5)
        self.wipe()
        b = self.table("brigades", [("nom", 2.6)], [["Endoume"]], side="L")
        t = self.table("conversations", [("chat", 4.2)], [["Brigade Endoume"]])
        self.cap("Une brigade n'a qu'un seul chat", "X")
        self.refuse(P(-4.8, b.ry(1)), t, "2e chat")


class UC_MSG_06(Msg):
    uc, titre, api = "UC-MSG-06", "Échanger dans le chat de brigade", "POST /conversations/{id}/messages"

    def story(self):
        a = self.actor("Léa")
        ch = self.chat()
        self.pinned(ch, "Ramassage dimanche")
        self.say(ch, "Qui a des sacs ?", "Sam")
        self.cap("Léa écrit à sa brigade", "C")
        self.say(ch, "Moi, j'en ai dix", me=True, src=a.at)
        self.left(ch, a)
        t = self.table("messages", [("auteur·rice", 2.1), ("message", 3.2)])
        self.add_row(t, ["Léa", "Moi, j'en ai dix"], P(ch.x + 1, -.6), "message")
        self.wipe(ch.all())
        pp = self.crowd(["Sam", "Inès", "Noé"])
        self.cap("Toute la brigade voit le message", "R")
        bs = [badge("1", p.get_top() + P(0, .5)) for p in pp]
        self.play(*[m.FadeIn(x, scale=.3) for x in bs], run_time=.5)
        self.cap("Par défaut, aucune alerte ne sonne")
        g = bell(GREY, 1.6).move_to(P(3.4, 1.75))
        sl = m.Line(P(3.0, 1.35), P(3.8, 2.15), color=INK, stroke_width=7)
        self.play(m.FadeIn(g), run_time=.3)
        self.play(m.Create(sl), run_time=.4)
        self.wipe()
        a = self.actor("Léa")
        ch = self.chat()
        self.cap("Au-delà de 500 caractères, l'envoi bloque", "X")
        inp = box(4.4, 2.0, PALE, LINE, 2, .15).move_to(P(ch.x, .2))
        ls = [m.Line(P(ch.x - 1.9, .85 - .33 * i), P(ch.x + (1.9 if i < 4 else .4), .85 - .33 * i), color=GREY, stroke_width=6)
              for i in range(5)]
        num = T("320 / 500", 30, MUTED, bold=True).move_to(P(ch.x, -1.45))
        self.play(m.FadeIn(inp), m.FadeIn(num), run_time=.3)
        for i, l in enumerate(ls):
            s = ("360", "400", "440", "480", "512")[i]
            n2 = T(s + " / 500", 30, X if i == 4 else MUTED, bold=True).move_to(num)
            self.play(m.Create(l), m.FadeOut(num), m.FadeIn(n2), run_time=.3)
            num = n2
        cr = cross(X, .3, 11).move_to(P(ch.x + 1.7, -1.45))
        self.play(inp.animate.set_stroke(X, 5), m.FadeIn(cr, scale=1.6), run_time=.4)
        self.wait(.6)


class UC_MSG_07(Msg):
    uc, titre, api = "UC-MSG-07", "Créer un sondage", "POST /conversations/{id}/polls"

    def story(self):
        cols = [("question", 2.7), ("statut", 2.2)]
        a = self.actor("Sam")
        p = self.device("phone")
        self.cap("Sam crée un sondage", "C")
        self.line(p, "Quel jour ?", bold=True)
        self.line(p, "Samedi", R)
        self.line(p, "Dimanche", R)
        self.line(p, "Fin : 7 jours", MUTED)
        self.button(p, "Publier")
        self.tap(p)
        self.slide(p, "L", a)
        t = self.table("polls", cols)
        self.add_row(t, ["Quel jour ?", ("ouvert", C)], p, "sondage")
        self.play(m.FadeOut(p.all()), run_time=.3)
        o = self.table("poll_options", [("réponse", 3.2)], side="L")
        self.play(*self.insert_now(o, ["Samedi"]), run_time=.35)
        self.play(*self.insert_now(o, ["Dimanche"]), run_time=.35)
        self.link(o, 0, t, 0)
        self.link(o, 1, t, 0)
        self.wipe()
        ch = self.chat("L")
        self.poll(ch, "Quel jour ?", [("Samedi", "0", 0), ("Dimanche", "0", 0)])
        self.cap("La brigade reçoit le sondage")
        pp = self.crowd(["Léa", "Inès", "Noé"])
        bs = self.ring(ch.at, pp)
        self.votes(ch, [("2 · 67 %", .67), ("1 · 33 %", .33)])
        self.play(*[m.FadeOut(x) for x in bs + pp], run_time=.3)
        self.cap("Sept jours passent, le sondage se ferme", "U")
        days = [G(box(.62, .72, CARD, LINE, 3, .1), T(str(k + 1), 28)).move_to(P(1.4 + .68 * k, .2)) for k in range(7)]
        self.play(*[m.FadeIn(d) for d in days], run_time=.3)
        for d in days:
            self.play(d[0].animate.set_fill(YELLOW).set_stroke(U), run_time=.12)
        self.play(m.FadeIn(lock(U, .9).move_to(P(ch.x + 2.0, 1.02)), scale=1.5), run_time=.4)
        self.wipe()
        ch = self.chat("L")
        t = self.table("polls", cols, [["Quel jour ?", ("ouvert", C)]])
        self.change(t, 0, 1, ("clos", GREY))
        self.cap("Le système publie le résultat", "C")
        self.sysmsg(ch, "Samedi gagne : 67 %", INK)
        self.wait(.5)
        self.wipe()
        a = self.actor("Léa")
        t = self.table("polls", cols, [["Quel jour ?", ("clos", GREY)]])
        self.cap("Seul·es les référent·es créent un sondage", "X")
        self.refuse(a, t, "sondage")


class UC_MSG_08(Msg):
    uc, titre, api = "UC-MSG-08", "Épingler une annonce", "PUT /conversations/{id}/pinned-announcement"

    def story(self):
        cols = [("chat", 2.2), ("épinglé", 3.1)]
        a = self.actor("Sam")
        ch = self.chat()
        old = self.pinned(ch, "Réunion mardi")
        self.say(ch, "On part quand ?", "Léa")
        b = self.say(ch, "Départ à 9 h", me=True)
        self.cap("Sam épingle son message", "U")
        self.press(b.get_center())
        new = self.pinbar(ch, "Départ à 9 h")
        cp = b.copy()
        ch.items[ch.items.index(old)] = new
        self.play(cp.animate.move_to(new), m.FadeOut(old, shift=m.UP * .3), run_time=.8)
        self.play(m.FadeOut(cp), m.FadeIn(new), run_time=.3)
        self.left(ch, a)
        t = self.table("conversations", cols, [["Endoume", "Réunion mardi"]])
        self.cap("La nouvelle annonce remplace l'ancienne", "U")
        self.change(t, 0, 1, "Départ à 9 h", src=ch.at + P(0, 1.1))
        self.play(m.FadeOut(t.everything()), run_time=.3)
        self.cap("Les membres sont notifié·es")
        pp = self.crowd(["Léa", "Inès", "Noé"])
        bs = self.ring(ch.at + P(0, 1.1), pp)
        self.play(*[m.FadeOut(x) for x in bs + pp], run_time=.3)
        t = self.table("conversations", cols, [["Endoume", "Départ à 9 h"]])
        self.cap("Sam désépingle, le message reste", "U")
        self.gone(ch, new)
        self.change(t, 0, 1, "—")
        self.play(m.Indicate(b, color=GREENISH), run_time=.5)
        self.wipe()
        a = self.actor("Léa")
        ch = self.chat()
        self.pinned(ch, "Départ à 9 h")
        self.cap("Seul·es les référent·es épinglent", "X")
        self.refuse(a, ch.body, "annonce")


class UC_MSG_03(Msg):
    uc, titre, api = "UC-MSG-03", "Échanger avec le groupe d'un ramassage", "POST /conversations/{id}/messages"

    def story(self):
        cols = [("auteur·rice", 2.1), ("message", 3.2)]
        a = self.actor("Léa", role="inscrite")
        ch = self.chat(title="Ramassage Catalans")
        info = T("Dimanche 10 h · gants", 27, C, bold=True).move_to(P(ch.x, 1.1))
        ch.items.append(info)
        ch.y0 = .25
        self.play(m.FadeIn(info), run_time=.3)
        self.say(ch, "Où se garer ?", "Noé")
        self.cap("Léa écrit au groupe du ramassage", "C")
        self.say(ch, "Près du port", me=True, src=a.at)
        self.left(ch, a)
        t = self.table("messages", cols, [["Noé", "Où se garer ?"]])
        self.add_row(t, ["Léa", "Près du port"], P(ch.x + 1, -.6), "message")
        self.wipe(ch.all())
        self.cap("Tout le groupe est notifié")
        self.ring(ch.at, self.crowd(["Noé", "Inès"]))
        self.wipe()
        t = self.table("messages", cols, [["Noé", "Où se garer ?"], ["Léa", "Près du port"]])
        self.cap("Le système annonce la fin du chat")
        c0 = P(-3.4, .4)
        ck = m.Circle(radius=1.1, color=LINE, stroke_width=10).move_to(c0)
        arc = m.Arc(radius=1.1, start_angle=m.PI / 2, angle=-m.TAU * 46 / 48, color=U, stroke_width=12, arc_center=c0)
        n = T("46 h", 44, bold=True).move_to(c0)
        w = T("après le ramassage", 28, MUTED).move_to(c0 + P(0, -1.6))
        self.play(m.FadeIn(ck), m.FadeIn(w), run_time=.3)
        self.play(m.Create(arc), run_time=1.2)
        self.play(m.FadeIn(n), run_time=.3)
        w2 = T("fin dans 2 h", 30, U, bold=True).move_to(c0 + P(0, -2.2))
        self.play(m.FadeIn(w2, shift=m.UP * .12), run_time=.4)
        self.cap("Après 48 h, le chat disparaît", "D")
        n2 = T("48 h", 44, D, bold=True).move_to(c0)
        end = m.Circle(radius=1.1, color=D, stroke_width=12).move_to(c0)
        self.play(m.FadeOut(n), m.FadeIn(n2), m.FadeIn(end), m.FadeOut(arc), m.FadeOut(w2), run_time=.5)
        self.delete(t, 0)
        self.delete(t, 0)
        self.wipe()
        a = self.actor("Sam", role="non inscrit·e")
        ch = self.chat(title="Ramassage Catalans")
        self.say(ch, "Où se garer ?", "Noé")
        self.cap("Sans inscription, Sam n'entre pas", "X")
        self.refuse(a, ch.body, "Sam")


class UC_MSG_04(Msg):
    uc, titre = "UC-MSG-04", "Modérer un message (référent·e et admin)"
    api = "POST /conversations/{id}/messages/{messageId}/removal"

    def removed(self, ch, b):
        t = G(T("Message supprimé", 26, MUTED), T("par la modération", 26, MUTED)).arrange(m.DOWN, buff=.1)
        g = G(box(t.width + .5, 1.15, PALE, LINE, 0, .2), t).move_to(b).align_to(b, m.UP).align_to(P(ch.x - 2.2, 0), m.LEFT)
        return self.swap(ch, b, g)

    def story(self):
        a = self.actor("Sam")
        ch = self.chat()
        b = self.say(ch, "Bande de nuls !", "Max", color=RED_PALE)
        fl = flag(D, 1.2).move_to(b.get_right() + P(.45, 0))
        ch.items.append(fl)
        self.play(m.FadeIn(fl), run_time=.3)
        self.cap("Sam supprime une insulte de Max", "U")
        self.press(b.get_center())
        ch.items.remove(fl)
        self.play(m.FadeOut(fl), run_time=.15)
        self.removed(ch, b)
        self.left(ch, a)
        t = self.table("messages", [("auteur·rice", 2.2), ("statut", 2.6)], [["Max", ("visible", C)]])
        self.change(t, 0, 1, ("supprimé", D), src=P(ch.x, -.4))
        self.play(m.FadeOut(t.everything()), run_time=.3)
        self.cap("Son signalement est clos", "U")
        t = self.table("users_messages", [("signalé par", 2.4), ("statut", 2.4)], [["Léa", ("à traiter", GREY)]])
        self.change(t, 0, 1, ("traité", C))
        self.play(m.FadeOut(ch.all()), m.FadeOut(t.everything()), run_time=.3)
        self.cap("Sam suspend Max pendant 24 h", "C")
        mx = G(person(TEAM["Max"], 2.6), T("Max", 34, bold=True)).arrange(m.DOWN, buff=.18).move_to(P(-3.3, .2))
        self.play(m.FadeIn(mx), run_time=.3)
        t = self.table("chat_suspensions", [("membre", 2.0), ("durée", 2.0)])
        self.add_row(t, ["Max", ("24 h", X)])
        self.notify(t, mx)
        self.cap("Le journal garde une trace", "C")
        self.audit(t)
        self.wipe()
        a = self.actor("Sam")
        ch = self.chat()
        g = self.say(ch, "Taisez-vous !", "Noé", color=RED_PALE)
        lab = T("référent·e", 26, MUTED).next_to(g, m.DOWN, buff=.15)
        ch.items.append(lab)
        self.play(m.FadeIn(lab), run_time=.2)
        self.cap("Sam ne modère pas les autres référent·es", "X")
        self.refuse(a, ch.body, "supprimer")
        self.wipe()
        a = self.actor("Alex")
        w = self.device("web")
        self.cap("Alex, admin, s'en charge", "U")
        self.line(w, "« Taisez-vous ! »")
        self.button(w, "Supprimer", D)
        self.tap(w)


class UC_MSG_05(Msg):
    uc, titre = "UC-MSG-05", "Signaler un message (reporting)"
    api = "POST /conversations/{id}/messages/{messageId}/report"

    def story(self):
        cols = [("par", 1.2), ("motif", 1.9), ("statut", 2.2)]
        a = self.actor("Léa")
        ch = self.chat(title="Écran de Léa")
        self.say(ch, "À dimanche !", "Inès")
        b = self.say(ch, "Achetez ici !", "Max")
        self.cap("Léa signale une publicité", "C")
        self.press(b.get_center())
        fl = flag(D, 1.4).move_to(P(ch.x + 1.9, ch.y(1)))
        ch.items.append(fl)
        self.play(m.FadeIn(fl, scale=1.6), run_time=.4)
        self.left(ch, a)
        t = self.table("users_messages", cols)
        self.add_row(t, ["Léa", "publicité", ("à traiter", U)], fl, "publicité")
        self.cap("Le message disparaît pour Léa", "U")
        self.play(m.FadeOut(fl), run_time=.2)
        ch.items.remove(fl)
        self.gone(ch, b)
        self.play(m.FadeOut(ch.all()), run_time=.3)
        self.cap("Sam, référent·e, est notifié·e")
        s = self.actor("Sam")
        self.notify(t, s, R)
        self.play(m.FadeOut(s.g), run_time=.3)
        ch = self.chat("L", "Écran de Sam")
        self.say(ch, "À dimanche !", "Inès")
        b = self.say(ch, "Achetez ici !", "Max")
        self.cap("Deux autres membres le signalent", "C")
        self.add_row(t, ["Inès", "publicité", ("à traiter", U)], P(ch.x, -1.2), "publicité")
        self.add_row(t, ["Noé", "publicité", ("à traiter", U)], P(ch.x, -1.2), "publicité")
        self.cap("Trois signalements le masquent pour tous·tes", "U")
        self.gone(ch, b)
        self.wipe()
        a = self.actor("Léa")
        t = self.table("users_messages", cols, [["Léa", "publicité", ("à traiter", U)]])
        self.cap("Léa ne signale pas deux fois", "X")
        self.refuse(a, t, "publicité")


class UC_MSG_09(Msg):
    uc, titre, api = "UC-MSG-09", "Consulter ses conversations", "GET /conversations"

    def story(self):
        a = self.actor("Léa")
        ch = self.chat(title="Messagerie")
        ic = badge("2", P(ch.x + 1.45, 1.88))
        self.play(m.FadeIn(ic, scale=.4), run_time=.3)
        self.cap("Léa retrouve ses conversations", "R")
        ch.items.append(ic)
        rows = []
        for k, (s, n) in enumerate((("Brigade Endoume", "3"), ("Ramassage 10 mai", "1"), ("Ramassage 17 mai", ""))):
            y = .85 - 1.0 * k
            l = T(s, 28, bold=bool(n)).move_to(P(0, y)).align_to(P(ch.x - 2.15, 0), m.LEFT)
            parts = [l] + ([badge(n, P(ch.x + 1.95, y))] if n else [])
            ch.items += parts
            rows.append(parts)
            self.play(*[m.FadeIn(x, shift=m.UP * .12) for x in parts], run_time=.35)
        self.left(ch, a)
        t = self.table("users_conversations", [("chat", 2.5), ("lu jusqu'à", 2.4)], [["Endoume", "hier"]])
        self.cap("Léa lit le chat de sa brigade", "U")
        self.press(rows[0][0].get_center())
        self.change(t, 0, 1, "10 h 42", src=rows[0][0], label="lu")
        new = badge("1", ic.get_center())
        self.play(m.FadeOut(rows[0][1], scale=.3), m.FadeOut(ic), m.FadeIn(new), run_time=.5)
        self.wait(.4)
        self.wipe()
        v = self.actor("Visiteur·euse", role="sans compte")
        ch = self.chat(title="Messagerie")
        self.play(m.FadeIn(lock(INK, 2.0).move_to(P(ch.x, 0))), run_time=.3)
        self.cap("Sans compte, aucune conversation", "X")
        self.refuse(v, ch.body, "ouvrir")


class UC_MSG_10(Msg):
    uc, titre, api = "UC-MSG-10", "Accepter la charte de bonne conduite", "POST /charters/{version}/acceptance"

    def story(self):
        a = self.actor("Léa")
        p = self.device("phone")
        self.cap("Léa lit la charte jusqu'en bas", "R")
        self.line(p, "Charte v1", bold=True)
        self.button(p, "J'accepte", GREY)
        x = p.at[0]
        ls = [m.Line(P(x - 1.0, y), P(x + (.8 if k % 3 else .4), y), color=LINE, stroke_width=6)
              for k, y in enumerate((1.0, .65, .3, -.05, -.4, -.75))]
        bar = m.Line(P(x + 1.12, 1.0), P(x + 1.12, -.8), color=LINE, stroke_width=6)
        th = m.Line(P(x + 1.12, 1.0), P(x + 1.12, .5), color=INK, stroke_width=8)
        self.play(*[m.FadeIn(l) for l in ls], m.FadeIn(bar), m.FadeIn(th), run_time=.3)
        self.play(th.animate(run_time=1.7).shift(P(0, -1.3)),
                  m.Succession(*[l.animate(run_time=.28).set_color(R) for l in ls]))
        self.cap("Léa accepte la charte", "C")
        self.play(p.btn[0].animate.set_fill(C), run_time=.4)
        self.tap(p)
        self.play(*[m.FadeOut(l) for l in ls], m.FadeOut(bar), m.FadeOut(th), run_time=.2)
        self.slide(p, "L", a)
        t = self.table("consents", [("membre", 1.7), ("charte", 1.6), ("date", 2.0)])
        self.add_row(t, ["Léa", "v1", "3 mars"], p, "accord")
        self.cap("La messagerie s'ouvre")
        self.blank(p)
        self.line(p, "Messagerie", C, True)
        self.line(p, "Endoume")
        self.line(p, "Ramassage")
        self.cap("Léa accepte aussi chaque nouvelle version", "C")
        self.blank(p)
        self.line(p, "Charte v2", bold=True)
        self.button(p, "J'accepte")
        self.tap(p)
        self.add_row(t, ["Léa", "v2", "9 juin"], p, "accord")
        self.wipe()
        a = self.actor("Léa")
        ch = self.chat(title="Messagerie")
        self.play(m.FadeIn(lock(INK, 2.2).move_to(P(ch.x, 0))), run_time=.3)
        self.cap("Sans son accord, la messagerie reste fermée", "X")
        self.refuse(a, ch.body, "Plus tard")


class UC_MSG_11(Msg):
    uc, titre, api = "UC-MSG-11", "Régler ses notifications", "PUT /conversations/{id}/notification-level"

    def story(self):
        a = self.actor("Léa")
        ch = self.chat(title="Ramassage dimanche")
        dots = []
        for k, s in enumerate(("Tous les messages", "Important seulement", "Aucune")):
            y = .85 - 1.0 * k
            c = m.Circle(radius=.2, color=INK, stroke_width=4).move_to(P(ch.x - 1.9, y))
            l = T(s, 28).move_to(P(0, y)).align_to(P(ch.x - 1.45, 0), m.LEFT)
            ch.items += [c, l]
            dots.append(c)
            self.play(m.FadeIn(c), m.FadeIn(l), run_time=.25)
        d = m.Dot(dots[0].get_center(), radius=.11, color=U)
        ch.items.append(d)
        self.play(m.FadeIn(d), run_time=.2)
        self.cap("Léa ne garde que l'important", "U")
        self.play(d.animate.move_to(dots[1]), run_time=.5)
        self.left(ch, a)
        t = self.table("users_conversations", [("chat", 2.5), ("alertes", 2.6)], [["Ramassage", ("tous", GREY)]])
        self.change(t, 0, 1, ("important", U), src=d.get_center())
        self.wipe()
        a = self.actor("Léa", "R")
        fil = m.DashedLine(P(.2, 1.9), P(.2, -1.4), color=U, stroke_width=6)
        fl = T("important", 28, U, bold=True).move_to(P(.2, -1.75))
        self.play(m.FadeIn(fil), m.FadeIn(fl), run_time=.3)

        def mk(s, y, col):
            t = T(s, 28)
            return G(box(t.width + .6, .7, col, LINE, 0, .28), t).move_to(P(-4.2, y))
        self.cap("Un message ordinaire ne sonne plus")
        b = mk("On se gare où ?", .9, PALE)
        self.play(m.FadeIn(b), run_time=.3)
        self.play(b.animate.move_to(P(-1.5, .9)), run_time=.7)
        self.play(b.animate.move_to(P(-2.6, .9)), m.FadeIn(cross(GREY, .22, 9).move_to(P(-.4, .9)), scale=1.6), run_time=.35)
        self.cap("Une annulation sonne encore")
        b2 = mk("Ramassage annulé", -.6, YELLOW)
        self.play(m.FadeIn(b2), run_time=.3)
        self.play(b2.animate.move_to(P(-2.6, -.6)), run_time=.6)
        bl = bell(U, 1.6).move_to(P(-.3, -.6))
        self.play(m.FadeIn(bl), run_time=.2)
        self.play(bl.animate.move_to(a.at + P(-1.4, 0)), run_time=.8)
        self.play(m.Indicate(bl, color=U), run_time=.5)
        self.cap("Les non-lus restent comptés")
        self.play(m.FadeIn(badge("2", a.at + P(1.3, .3)), scale=.3), run_time=.5)


class UC_MSG_12(Msg):
    uc, titre = "UC-MSG-12", "Modifier ou supprimer son message"
    api = "PATCH /conversations/{id}/messages/{messageId}"

    def story(self):
        cols = [("message", 2.1), ("mention", 2.6)]
        a = self.actor("Léa")
        ch = self.chat()
        self.say(ch, "Quelle heure ?", "Noé")
        b = self.say(ch, "À 9 h", me=True)
        self.cap("Léa corrige son message", "U")
        self.press(b.get_center())
        b = self.swap(ch, b, self.bub(ch, "À 10 h", "Léa", 1, True))
        md = T("modifié", 26, MUTED).move_to(P(0, ch.y(2) + .28)).align_to(b, m.RIGHT)
        ch.items.append(md)
        self.play(m.FadeIn(md), run_time=.3)
        self.left(ch, a)
        t = self.table("messages", cols, [["À 9 h", ""]])
        self.change(t, 0, 0, "À 10 h", src=b)
        self.change(t, 0, 1, ("modifié", U))
        self.wipe()
        t = self.table("messages", cols, [["À 10 h", ("modifié", U)]])
        self.cap("Après 15 minutes, Léa ne corrige plus", "X")
        c0 = P(-4.6, 1.1)
        ck = m.Circle(radius=.9, color=LINE, stroke_width=10).move_to(c0)
        arc = m.Arc(radius=.9, start_angle=m.PI / 2, angle=-m.TAU * .999, color=X, stroke_width=11, arc_center=c0)
        self.play(m.FadeIn(ck), m.FadeIn(T("15 min", 32, bold=True).move_to(c0)), run_time=.3)
        self.play(m.Create(arc), run_time=1.0)
        self.refuse(P(-4.6, -.8), t, "À 11 h")
        self.wipe()
        ch = self.chat("L")
        pb = self.pinned(ch, "À 10 h")
        self.say(ch, "Quelle heure ?", "Noé")
        b = self.say(ch, "À 10 h", me=True)
        t = self.table("messages", cols, [["À 10 h", ("modifié", U)]])
        self.cap("Léa supprime son message à tout moment", "U")
        self.press(b.get_center())
        g = T("Message supprimé", 26, MUTED).move_to(P(0, ch.y(1))).align_to(P(ch.x + 2.2, 0), m.RIGHT)
        self.swap(ch, b, g)
        self.change(t, 0, 0, "—")
        self.change(t, 0, 1, ("supprimé", D))
        self.cap("Son annonce épinglée disparaît aussi", "U")
        self.gone(ch, pb)
        self.wait(.4)
