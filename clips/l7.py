"""Lot 7 : carte (quartiers colorés, événements, commerces)."""
from base import *

DG, LG, YE, OR, RD = "#1B6B3A", "#8CC63F", "#EBC416", "#EE8A1D", "#C8321F"
SEA, LAND = "#DCE9F4", "#F3F0EA"
EV, SH = R, SQL                               # épingles : événement, commerce

# Le monde de la carte : mer à l'ouest, douze quartiers aux sommets partagés.
_V = dict(c0=(-1.9, 3.6), c1=(-2.2, 1.9), c2=(-1.5, .7), c3=(-2.1, -.6), c4=(-1.2, -1.7), c5=(-.9, -3.6),
          i1=(.3, 1.8), i2=(.2, .4), i3=(.1, -1.1), e0=(.4, 3.6), j1=(2.2, 1.5), j2=(2.4, -.2), j3=(1.9, -1.7),
          t1=(2.3, 3.6), k0=(4.4, 3.6), k1=(4.4, 1.6), k2=(4.4, -.3), k3=(4.4, -1.8), k4=(4.4, -3.6),
          b1=(.9, -3.6), b2=(2.6, -3.6))
_Z = ["c0 c1 i1 e0", "c1 c2 i2 i1", "c2 c3 i3 i2", "c3 c4 c5 b1 i3", "e0 i1 j1 t1", "i1 i2 j2 j1",
      "i2 i3 j3 j2", "i3 b1 b2 j3", "t1 j1 k1 k0", "j1 j2 k2 k1", "j2 j3 k3 k2", "j3 b2 k4 k3"]
ENDOUME = 2
_TINT = [LG, DG, YE, DG, OR, DG, LG, RD, DG, LG, DG, YE]
EVENTS = [(-.9, -.1), (1.3, .6), (.9, -2.1)]
SHOPS = [(-.7, 1.3), (1.1, -.7), (3.0, .7)]


def _edge(a, b):
    """Bord un peu irrégulier, identique pour les deux quartiers qui le partagent."""
    lo, hi = sorted((a, b))
    p, q = np.array(_V[lo]), np.array(_V[hi])
    if lo[0] in "kbte" and hi[0] in "kbtec" and (abs(p[0] - q[0]) < .01 or abs(p[1] - q[1]) < .01):
        pts = [p, q]
    else:
        rng = np.random.default_rng(sum(map(ord, lo)) * 97 + sum(map(ord, hi)) * 13)
        n = np.array([-(q - p)[1], (q - p)[0]])
        pts = [p] + [p + (q - p) * f + n * rng.uniform(-.09, .09) for f in (.25, .5, .75)] + [q]
    return pts if a == lo else pts[::-1]


ZONES = []
for _z in _Z:
    _k = _z.split()
    ZONES.append([p for a, b in zip(_k, _k[1:] + _k[:1]) for p in _edge(a, b)[:-1]])


def _clip(pts, x0, x1, y0, y1):
    """Découpe d'un polygone par un rectangle (Sutherland-Hodgman)."""
    for ax, lim, sg in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        out = []
        for a, b in zip(pts, pts[1:] + pts[:1]):
            ia, ib = sg * (a[ax] - lim) >= 0, sg * (b[ax] - lim) >= 0
            if ia:
                out.append(a)
            if ia != ib:
                out.append(a + (b - a) * (lim - a[ax]) / (b[ax] - a[ax]))
        pts = out
        if not pts:
            return []
    return pts


class Carte:
    """Une carte dans un cadre (at, w, h), centrée sur c, à l'échelle k."""

    def __init__(self, at, w, h, c=(0, 0), k=1.0, border=INK, sw=6, color=True, lw=4):
        self.at, self.w, self.h, self.c, self.k = at, w, h, np.array(c, float), k
        self.sea = m.Rectangle(width=w, height=h, fill_color=SEA, fill_opacity=1, stroke_width=0).move_to(at)
        mk = lambda fc, op, sc, s: m.Polygon(P(0, 0), P(1, 0), P(0, 1), fill_color=fc, fill_opacity=op, stroke_color=sc, stroke_width=s)
        self.land = [mk(LAND, 1, LINE, 2) for _ in ZONES]
        self.zone = [mk(t, .3, t, lw) for t in _TINT]
        self.frame = m.Rectangle(width=w, height=h, fill_opacity=0, stroke_color=border, stroke_width=sw).move_to(at)
        self.pins = []
        self.colored = color
        self.place()

    @property
    def base(self):
        return G(self.sea, *self.land, *(self.zone if self.colored else []), self.frame)

    def xy(self, p):
        q = (np.array(p) - self.c) * self.k
        return self.at + P(q[0], q[1])

    def inside(self, p, pad=.3):
        d = self.xy(p) - self.at
        return abs(d[0]) < self.w / 2 - pad and abs(d[1]) < self.h / 2 - pad

    def place(self):
        x, y = self.at[0], self.at[1]
        box_ = (x - self.w / 2, x + self.w / 2, y - self.h / 2, y + self.h / 2)
        for i, z in enumerate(ZONES):
            pts = _clip([self.xy(p) for p in z], *box_)
            if len(pts) < 3:
                o = P(box_[0], box_[2])
                pts = [o, o + P(.001, 0), o + P(0, .001)]
            for pol in (self.land[i], self.zone[i]):
                pol.set_points_as_corners([*pts, pts[0]])
        for mob, p in self.pins:
            mob.move_to(self.xy(p) + P(0, .28) if self.inside(p) else self.at)
            mob.set_opacity(1 if self.inside(p) else 0)

    def pin(self, p, color, s=1.4):
        mob = pin(color, s).move_to(self.xy(p) + P(0, .28))
        self.pins.append((mob, p))
        return mob

    def all(self):
        return G(*self.base, *[q[0] for q in self.pins])

    def go(self, c, k):
        """Animation : la vue passe à (c, k)."""
        c0, k0, c1 = self.c.copy(), self.k, np.array(c, float)

        def f(_, a):
            self.c, self.k = c0 + (c1 - c0) * a, k0 * (k / k0) ** a
            self.place()
        return m.UpdateFromAlphaFunc(self.all(), f)


def finger():
    return m.Circle(radius=.2, fill_color=INK, fill_opacity=.5, stroke_color="#FFFFFF", stroke_width=3).set_z_index(10)


class Plan(Clip):
    def carte(self, x=-2.9, w=6.0, h=4.4, **kw):
        c = Carte(P(x, 0), w, h, **kw)
        self.play(m.FadeIn(c.base), run_time=.45)
        return c

    def drop_pins(self, c, pts, color):
        out = [c.pin(p, color) for p in pts if c.inside(p)]
        self.play(m.LaggedStart(*[m.FadeIn(q, shift=m.DOWN * .4) for q in out], lag_ratio=.25), run_time=.7)
        return out

    def phone_map(self, side="R", pins=()):
        d = self.device("phone", side)
        c = Carte(d.at, 2.72, 4.2, c=(-.75, 0), k=.85, border=CARD, sw=7, lw=3)
        out = [c.pin(p, col, 1.2) for p, col in pins]
        self.play(m.FadeIn(c.all()), run_time=.4)
        return d, c, out

    def touch(self, at):
        f = finger().move_to(at + P(.5, -.6))
        self.play(m.FadeIn(f), run_time=.15)
        self.play(f.animate.move_to(at), run_time=.35)
        self.play(m.FadeOut(f, scale=2), run_time=.3)

    def sheet(self, d, h, old=None):
        """Fiche qui monte du bas du téléphone."""
        b = box(2.72, h, CARD, LINE, 3, .18)
        b.move_to(d.at + P(0, -2.1 + h / 2))
        grip = box(.6, .08, GREY, GREY, 0, .04).move_to(b.get_top() + P(0, -.18))
        g = G(b, grip)
        self.play(m.FadeIn(g, shift=m.UP * .8), *([m.FadeOut(x) for x in old] if old else []), run_time=.5)
        return g

    def put_text(self, sh, i, s, color=INK, bold=False, size=28):
        t = s if isinstance(s, m.Mobject) else T(s, size, color, bold=bold)
        if t.width > 2.55:
            raise ClipError(f"trop large pour la fiche ({t.width:.2f}) : {s!r}")
        t.move_to(sh[0].get_top() + P(0, -.55 - .56 * i))
        self.play(m.FadeIn(t), run_time=.3)
        return t

    def sheet_button(self, sh, s, color=C):
        t = T(s, 26, "#FFFFFF", bold=True)
        b = G(box(t.width + .5, .6, color, color, 0, .14), t).move_to(sh[0].get_bottom() + P(0, .5))
        self.play(m.FadeIn(b), run_time=.25)
        return b


class UC_CAR_00(Plan):
    uc, titre, api = "UC-CAR-00", "Accéder à la carte", "GET /districts"

    def story(self):
        a = self.actor("Léa")
        d = self.device("phone")
        self.cap("Léa ouvre la carte", "R")
        bar = m.Line(d.at + P(-1.3, -1.4), d.at + P(1.3, -1.4), color=LINE, stroke_width=3)
        tabs = [doc(GREY, .8), pin(GREY, 1.4), person(GREY, 1.0)]
        for q, x in zip(tabs, (-.85, 0, .85)):
            q.move_to(d.at + P(x, -1.75))
        self.play(m.FadeIn(bar), *[m.FadeIn(q) for q in tabs], run_time=.3)
        self.touch(tabs[1].get_center())
        self.wipe()

        c = self.carte(color=False)
        self.cap("Trois tables dessinent la carte", "R")
        zs = G(*c.zone)
        t = self.table("districts", [("quartier", 3.0)], [["Endoume"], ["Panier"]])
        self.play(m.FadeOut(t.flash(0, R)), m.FadeOut(t.flash(1, R)), m.FadeIn(zs), run_time=.8)
        self.add(c.frame)
        self.wait(.3)
        self.play(m.FadeOut(t.everything()), run_time=.25)
        t = self.table("cleanups", [("ramassage", 3.0)], [["dimanche"], ["samedi"]])
        self.play(m.FadeOut(t.flash(0, R)), m.FadeOut(t.flash(1, R)), run_time=.4)
        self.drop_pins(c, EVENTS, EV)
        self.wait(.2)
        self.play(m.FadeOut(t.everything()), run_time=.25)
        t = self.table("shops", [("commerce", 3.0)], [["Café Rose"], ["Épicerie"]])
        self.play(m.FadeOut(t.flash(0, R)), m.FadeOut(t.flash(1, R)), run_time=.4)
        self.drop_pins(c, [SHOPS[0], SHOPS[1]], SH)
        self.wait(.2)
        self.play(m.FadeOut(t.everything()), run_time=.25)
        self.cap("Tous les filtres démarrent actifs", "R")
        ps = G(pill("quartiers", DG, 30), pill("événements", EV, 30), pill("commerces", SH, 30)).arrange(m.DOWN, buff=.5).move_to(P(3.5, 0))
        self.play(m.LaggedStart(*[m.FadeIn(q, shift=m.LEFT * .3) for q in ps], lag_ratio=.3), run_time=.8)


class UC_CAR_10(Plan):
    uc, titre, api = "UC-CAR-10", "Ouvrir la fiche d'un quartier", "GET /districts/{id}"

    def story(self):
        a = self.actor("Léa")
        d, c, _ = self.phone_map()
        self.cap("Léa touche le quartier Endoume", "R")
        z = c.zone[ENDOUME]
        self.touch(c.xy((-.8, -.1)))
        self.play(z.animate.set_fill(opacity=.8), run_time=.3)
        sh = self.sheet(d, 3.0)
        self.play(m.FadeOut(a.g), run_time=.3)
        self.cap("Quatre tables remplissent la fiche", "R")
        src = [("districts", ("Endoume", INK, True)), ("cleanups", ("ramassé 3 mai", INK, False)),
               ("users", ("12 bénévoles", INK, False)), ("shops", ("3 commerces", INK, False))]
        g = []
        for i, (n, _) in enumerate(src):
            q = G(cylinder(MUTED, 1.5), T(n, 32, MUTED, mono=True)).arrange(m.RIGHT, buff=.25)
            g.append(q.move_to(P(0, 1.35 - .85 * i)).align_to(P(-4.6, 0), m.LEFT))
        self.play(*[m.FadeIn(q) for q in g], run_time=.4)
        tx = []
        for i, (q, (_, (s, col, b))) in enumerate(zip(g, src)):
            k = m.Dot(q.get_right() + P(.25, 0), radius=.15, color=R)
            self.play(m.Indicate(q, color=R, scale_factor=1.05), m.FadeIn(k), run_time=.3)
            self.play(k.animate.move_to(sh[0].get_top() + P(0, -.55 - .56 * i)), run_time=.45)
            self.remove(k)
            tx.append(self.put_text(sh, i, s, col, b, 27))
        self.wait(.3)
        self.play(*[m.FadeOut(q) for q in g], run_time=.3)
        a = self.actor("Léa")
        self.cap("Elle déplie la fiche", "R")
        full = self.sheet(d, 4.15, [*tx, sh])
        self.put_text(full, 0, "Endoume", bold=True, size=30)
        for i, (col, s) in enumerate(((EV, "dim. 10 h"), (SH, "Café Rose"))):
            q = G(pin(col, 1.0), T(s, 26)).arrange(m.RIGHT, buff=.15)
            self.put_text(full, 1.5 + 1.1 * i, q)
        self.sheet_button(full, "+ Événement")


class UC_CAR_11(Plan):
    uc, titre, api = "UC-CAR-11", "Mettre à jour la couleur", "GET /districts"

    def story(self):
        c = self.carte(x=-3.7, w=4.6, h=4.2, c=(-.9, .1), k=1.5, color=False)
        z = c.zone[ENDOUME]
        z.set_fill(RD, .3).set_stroke(RD, 6)
        self.play(m.FadeIn(z), run_time=.3)
        self.add(c.frame)
        self.play(m.FadeIn(T("Endoume", 30, INK, bold=True).move_to(c.xy((-.75, .15)))), run_time=.2)
        x0, w, y = .8, 5.2, -.5
        X_ = lambda p: x0 + w * p / 175
        seg = G()
        for a, b, col in ((0, 75, DG), (75, 100, LG), (100, 125, YE), (125, 150, OR), (150, 175, RD)):
            seg.add(m.Rectangle(width=X_(b) - X_(a), height=.6, fill_color=col, fill_opacity=1, stroke_color=BG, stroke_width=3).move_to(P((X_(a) + X_(b)) / 2, y)))
        mk = lambda p: m.Polygon(P(-.2, .35), P(.2, .35), P(0, 0), fill_color=INK, fill_opacity=1, stroke_width=0).move_to(P(X_(p), y + .55))
        v = m.ValueTracker(160)
        mark = m.always_redraw(lambda: mk(v.get_value()))
        num = m.always_redraw(lambda: T("{0} jour{1}".format(int(round(v.get_value() / 5)), "s" if v.get_value() >= 7.5 else ""), 56, INK, bold=True).move_to(P(x0 + w / 2, 1.1)))
        avg = T("délai moyen : 20 jours", 28, MUTED).move_to(P(x0 + w / 2, -1.4))
        self.play(m.FadeIn(seg), m.FadeIn(avg), run_time=.4)
        self.add(mark, num)
        self.cap("Endoume attend depuis 32 jours")
        self.play(*[m.FadeOut(q) for q in (seg, avg)], run_time=.01)
        self.remove(mark, num)
        s = self.icon(clock(INK), "12 h, fin de la sortie", "R", 2.4)
        self.cap("Un ramassage d'Endoume se termine", "U")
        self.wait(.4)
        self.play(m.FadeOut(s), run_time=.3)
        t = self.table("cleanups", [("quartier", 2.3), ("statut", 2.3)], [["Endoume", ("en cours", U)]])
        self.change(t, 0, 1, ("terminé", C), C)
        pk = pill("terminé", C, 28).move_to(t.slot(0))
        self.play(m.FadeIn(pk, scale=.6), run_time=.25)
        self.play(pk.animate(path_arc=.4).move_to(c.xy((-.8, -.35))), run_time=.8)
        self.play(m.FadeOut(pk, scale=1.5), z.animate.set_fill(DG, .3).set_stroke(DG, 6), run_time=.6)
        self.play(m.FadeOut(t.everything()), run_time=.3)
        v.set_value(0)
        self.play(m.FadeIn(seg), m.FadeIn(avg), run_time=.3)
        self.add(mark, num)
        self.cap("Endoume redevient vert, sans attendre le bilan", "U")
        self.wait(.2)
        self.cap("Les jours passent, la couleur change", "U")
        for p, col in ((75, LG), (100, YE), (125, OR), (155, RD)):
            self.play(v.animate.set_value(p), run_time=.9, rate_func=m.linear)
            self.play(z.animate.set_fill(col, .3).set_stroke(col, 6), run_time=.35)
            self.wait(.3)
        mark.clear_updaters()
        num.clear_updaters()


class UC_CAR_12(Plan):
    uc, titre, api = "UC-CAR-12", "Consulter un événement", "GET /cleanups/{id}"

    def story(self):
        a = self.actor("Léa")
        d, c, ps = self.phone_map(pins=[(EVENTS[0], EV), ((-.6, 1.4), EV)])
        self.cap("Léa touche un ramassage de brigade", "R")
        self.touch(ps[0].get_center())
        self.play(m.Indicate(ps[0], color=EV, scale_factor=1.3), run_time=.4)
        sh = self.sheet(d, 4.15)
        x = [sh]
        for i, (s, b) in enumerate((("dim. 10 h", True), ("au Vallon", False), ("14 inscrit·es", False), ("avec Sam", False))):
            x.append(self.put_text(sh, i, s, bold=b))
        bt = self.sheet_button(sh, "Rejoindre")
        x.append(bt)
        self.cap("Rejoindre l'inscrit au ramassage", "C")
        self.touch(bt.get_center())
        self.play(m.Indicate(bt, color=C, scale_factor=1.1), run_time=.4)
        self.play(*[m.FadeOut(o) for o in x], run_time=.4)

        self.cap("Le grand événement est en venue libre", "R")
        self.touch(ps[1].get_center())
        self.play(m.Indicate(ps[1], color=EV, scale_factor=1.3), run_time=.4)
        sh = self.sheet(d, 4.15)
        x = [sh]
        for i, (s, col, b) in enumerate((("sam. 9 h", INK, True), ("à la plage", INK, False),
                                          ("Venue libre", C, True), ("par l'asso", MUTED, False))):
            x.append(self.put_text(sh, i, s, col, bold=b))
        bt = self.sheet_button(sh, "Rejoindre")
        x.append(bt)
        self.cap("Ni inscription, ni référent·e", "R")
        self.cap("Rejoindre ouvre seulement la fiche", "R")
        self.touch(bt.get_center())
        full = self.sheet(d, 4.15, x)
        self.put_text(full, 0, "sam. 9 h", bold=True)
        self.put_text(full, 1, "Sur place :", MUTED)
        code = qr(1.3).move_to(full[0].get_center() + P(0, -.75))
        self.play(m.FadeIn(code, scale=.6), run_time=.35)
        self.cap("Elle validera sa présence par QR code", "R")
        self.wait(.4)
        self.wipe()

        c = self.carte(x=-3.5, w=5.0, h=4.2, c=(-.2, .2))
        t = self.table("cleanups", [("date", 2.2), ("statut", 2.5)],
                       [["à venir", ("validé", C)], ["à venir", ("demandé", GREY)], ["passé", ("terminé", GREY)]])
        self.cap("La carte montre les événements validés", "R")
        self.read(t, 0)
        q = pin(EV, 1.6).move_to(t.slot(0))
        self.play(q.animate(path_arc=.4).move_to(c.xy(EVENTS[0]) + P(0, .28)), run_time=.8)
        self.cap("Elle cache les demandes et le passé", "R")
        self.play(t.rows[1].g.animate.set_opacity(.25), t.rows[2].g.animate.set_opacity(.25), run_time=.6)


class UC_CAR_13(Plan):
    uc, titre, api = "UC-CAR-13", "Utiliser ses points chez un commerçant", "POST /shops/{id}/redemption"

    def story(self):
        a = self.actor("Léa")
        d, c, ps = self.phone_map(pins=[((-.7, .6), SH), ((-.9, -1.4), SH)])
        self.cap("Léa touche le Café Rose", "R")
        self.touch(ps[0].get_center())
        sh = self.sheet(d, 3.2)
        self.put_text(sh, 0, "Café Rose", bold=True)
        self.cap("Chaque offre a ses propres conditions", "R")
        self.put_text(sh, 1, G(T("Café", 28), T("niv. 1", 26, C, bold=True)).arrange(m.RIGHT, buff=.25))
        self.put_text(sh, 2, G(T("Brunch", 28), T("niv. 5", 26, D, bold=True)).arrange(m.RIGHT, buff=.25))
        self.sheet_button(sh, "Commander", GREY)
        self.cap("Rien choisi : « Commander » reste bloqué", "R")
        self.wait(.4)
        self.wipe()

        p = self.device("phone", "L")
        self.line(p, "Café Rose", SQL, True)
        self.line(p, "Solde : 50 pts")
        self.cap("Elle choisit deux cafés", "R")
        self.line(p, "2 cafés", bold=True)
        self.rewrite(p, 1, "Solde : 30 pts")
        self.button(p, "Commander")
        self.cap("Elle commande", "C")
        self.tap(p)
        t = self.table("transactions", [("bénévole", 2.1), ("statut", 2.6)])
        self.add_row(t, ["Léa", ("en attente", U)], P(-1.2, -.6), "2 cafés")
        self.wipe()

        r = self.actor("Rose")
        p = self.device("phone")
        code = qr(2.1).move_to(p.at + P(0, .1))
        self.play(m.FadeIn(code), run_time=.3)
        self.cap("QR code signé, valable cinq minutes", "R")
        self.cap("Rose le scanne une seule fois", "U")
        ln = m.Line(p.at + P(-1.2, 1.4), p.at + P(1.2, 1.4), color=C, stroke_width=8)
        self.play(m.FadeIn(ln), run_time=.15)
        self.play(ln.animate.shift(P(0, -2.6)), run_time=.9)
        gr = box(2.75, 4.2, C, C, 0, .12).move_to(p.at)
        ck = check("#FFFFFF", .6, 18).move_to(p.at)
        self.play(m.FadeOut(ln), m.FadeOut(code), m.FadeIn(gr), m.FadeIn(ck, scale=.5), run_time=.4)
        self.wait(.4)
        self.wipe()

        t = self.table("transactions", [("bénévole", 2.1), ("statut", 2.6)], [["Léa", ("en attente", U)]], side="L")
        o = self.table("point_operations", [("motif", 2.4), ("points", 1.4), ("solde", 1.3)])
        self.cap("Léa dépense vingt points", "U")
        self.change(t, 0, 1, ("validée", C), C)
        self.add_row(o, ["commerce", "−20", "30"])
        self.link(t, 0, o, 0)
        self.wipe()

        p = self.device("phone", "L")
        self.line(p, "Café Rose", SQL, True)
        self.line(p, "Solde : 30 pts")
        self.line(p, "4 cafés", bold=True)
        self.cap("Le panier peut dépasser le solde", "R")
        self.rewrite(p, 1, "Solde : −10 pts", X, True)
        self.wait(.5)
        self.rewrite(p, 2, "1 croissant", bold=True)
        self.rewrite(p, 1, "Solde : 25 pts")
        self.button(p, "Commander")
        t = self.table("transactions", [("bénévole", 2.1), ("statut", 2.6)], [["Léa", ("validée", C)]])
        self.tap(p)
        self.cap("Plus de croissants : échange refusé", "X")
        self.refuse(P(-.9, t.ry(0)), t, "croissant")
        self.line(p, "Stock épuisé", X, True, 26)


class UC_CAR_20(Plan):
    uc, titre, api = "UC-CAR-20", "Zoomer sur la carte", ""

    def story(self):
        a = self.actor("Léa")
        self.play(a.g.animate.shift(P(-1.5, 0)), run_time=.3)
        c = self.carte(x=.9, w=6.2, c=(.4, 0))
        self.drop_pins(c, [EVENTS[0], EVENTS[1], SHOPS[1]], EV)
        # l'échelle, à droite
        rail = box(.16, 3.0, "#E4DFD6", LINE, 0, .08).move_to(P(5.2, 0))
        hi, lo = T("+", 44, MUTED, bold=True).move_to(P(5.2, 1.95)), m.Line(P(5.05, -1.9), P(5.35, -1.9), color=MUTED, stroke_width=6)
        K0, K1 = .8, 2.2
        ky = lambda k: -1.25 + 2.5 * np.log(k / K0) / np.log(K1 / K0)
        knob = m.Dot(P(5.2, ky(1)), radius=.24, color=C)
        self.play(*[m.FadeIn(q) for q in (rail, hi, lo, knob)], run_time=.3)

        def pinch(k, u, v, rt=1.3):
            o = c.at
            f1, f2 = finger().move_to(o + P(-u, -u * .6)), finger().move_to(o + P(u, u * .6))
            self.play(m.FadeIn(f1), m.FadeIn(f2), run_time=.2)
            self.play(f1.animate.move_to(o + P(-v, -v * .6)), f2.animate.move_to(o + P(v, v * .6)),
                      c.go((.4, 0), k), knob.animate.move_to(P(5.2, ky(k))), run_time=rt)
            self.add(f1, f2)
            self.play(m.FadeOut(f1), m.FadeOut(f2), run_time=.2)
            self.wait(.3)
        self.cap("Léa écarte les doigts, la carte grandit")
        pinch(1.8, .3, 1.5)
        self.cap("Elle les rapproche, la carte rapetisse")
        pinch(1.0, 1.5, .3)
        self.cap("Au maximum, le zoom s'arrête", "X")
        pinch(K1, .3, 1.5, 1.1)
        self.play(knob.animate.set_color(X), run_time=.2)
        x = cross(X, .22, 9).move_to(P(5.8, ky(K1)))
        f1, f2 = finger().move_to(c.at + P(-.5, -.3)), finger().move_to(c.at + P(.5, .3))
        self.play(m.FadeIn(f1), m.FadeIn(f2), m.FadeIn(x, scale=1.6), run_time=.2)
        self.play(f1.animate.shift(P(-.8, -.5)), f2.animate.shift(P(.8, .5)), m.Wiggle(knob), run_time=.8)
        self.play(m.FadeOut(f1), m.FadeOut(f2), run_time=.2)


class UC_CAR_21(Plan):
    uc, titre, api = "UC-CAR-21", "Se déplacer sur la carte", ""

    def story(self):
        k = 1.4
        c = self.carte(x=-2.8, w=6.2, h=4.4, c=(-1.2, 0), k=k)
        pts = [EVENTS[0], EVENTS[1], (3.3, -1.1)]
        out = [c.pin(p, EV) for p in pts]
        c.place()
        self.play(*[m.FadeIn(q) for q, p in zip(out, pts) if c.inside(p)], run_time=.4)
        # la vue d'ensemble et ses limites
        mk = .41
        mini = Carte(P(4.0, .1), 8.8 * mk, 7.2 * mk, k=mk, lw=2, sw=5)
        lab = T("limites de la carte", 28, MUTED).move_to(P(4.0, -1.85))

        def view():
            return m.Rectangle(width=c.w / c.k * mk, height=c.h / c.k * mk, fill_color=INK, fill_opacity=.12, stroke_color=INK, stroke_width=6).move_to(mini.xy(c.c))
        vw = view()
        self.play(m.FadeIn(mini.base), m.FadeIn(lab), m.FadeIn(vw), run_time=.5)

        def drag(to, a, b, rt=1.5):
            f = finger().move_to(c.at + P(*a))
            self.play(m.FadeIn(f), run_time=.2)
            self.play(c.go(to, k), f.animate.move_to(c.at + P(*b)), vw.animate.move_to(mini.xy(to)), run_time=rt)
            self.add(f)
            return f
        self.cap("Léa fait glisser son doigt")
        f = drag((.3, .5), (1.2, .7), (-.9, 0))
        self.play(m.FadeOut(f), run_time=.2)
        self.cap("La carte suit le doigt")
        f = drag((.3, -.8), (.6, -.9), (.6, .92))
        self.play(m.FadeOut(f), run_time=.2)
        self.cap("Au bord, la carte s'arrête", "X")
        edge = 4.4 - c.w / c.k / 2
        f = drag((edge, -.8), (2.4, 0), (2.4 - (edge - .3) * k, 0), 1.2)
        wall = m.Line(mini.frame.get_corner(m.UR), mini.frame.get_corner(m.DR), color=X, stroke_width=12)
        self.play(f.animate.shift(P(-1.6, 0)), m.FadeIn(wall), vw.animate.set_stroke(X), run_time=.8)
        self.play(m.FadeOut(f), run_time=.2)


class UC_CAR_30(Plan):
    uc, titre, api = "UC-CAR-30", "Filtrer la carte", ""

    def story(self):
        c = self.carte(x=-2.7, w=6.4, color=False)
        zs = G(*c.zone)
        self.play(m.FadeIn(zs), run_time=.3)
        self.add(c.frame)
        ev = self.drop_pins(c, EVENTS, EV)
        sh = self.drop_pins(c, [SHOPS[0], SHOPS[1]], SH)
        sw = {}
        for n, col, y in (("quartiers", DG, 1.2), ("événements", EV, 0), ("commerces", SH, -1.2)):
            t = T(n, 34).move_to(P(0, y)).align_to(P(1.3, 0), m.LEFT)
            rail = box(1.1, .58, col, col, 0, .28).move_to(P(5.3, y))
            kn = m.Dot(P(5.58, y), radius=.21, color="#FFFFFF")
            sw[n] = (rail, kn, col, y)
            self.add(t, rail, kn)
        self.wait(.4)

        def flip(n, on, *an):
            rail, kn, col, y = sw[n]
            self.touch(P(5.3, y - .1))
            self.play(rail.animate.set_fill(col if on else GREY), kn.animate.move_to(P(5.58 if on else 5.02, y)), *an, run_time=.5)
            self.wait(.3)
        self.cap("Léa masque les commerces")
        flip("commerces", False, *[m.FadeOut(q) for q in sh])
        self.cap("Elle masque tout le reste")
        flip("événements", False, *[m.FadeOut(q) for q in ev])
        flip("quartiers", False, m.FadeOut(zs))
        self.cap("Seul le fond de plan demeure")
        self.wait(.4)
        self.cap("Elle réaffiche les événements")
        flip("événements", True, *[m.FadeIn(q, shift=m.DOWN * .3) for q in ev])
