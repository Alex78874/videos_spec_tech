import pathlib
p=pathlib.Path("clips/rec.py"); s=p.read_text("utf8")
s=s.replace('''        return super()._tok(label, color, src)
''','''        elif isinstance(src, Actor):
            src = P(src.g.get_right()[0] + pill(label, color, 26).width / 2 + .1, src.at[1])
        return super()._tok(label, color, src)

    def mail(self, src, dst, color=R):
        """L'e-mail arrive chez son destinataire sans survoler la table."""
        if isinstance(dst, Actor):
            at, d = P(dst.g.get_left()[0] - .8, dst.at[1]), P(0, .8)
        elif isinstance(src, np.ndarray) and abs(src[0]) < .1:
            at, d = self._at(dst) if isinstance(dst, Device) else dst.get_center(), P(0, .8)
        else:
            return super().mail(src, dst, color)
        e = envelope(color, 1.5).move_to(at)
        self.play(m.FadeIn(e, shift=-d), run_time=.6)
        self.wait(.8)
        self.play(m.FadeOut(e), run_time=.3)

    def actor(self, *a, **k):
        self._who = super().actor(*a, **k)
        return self._who
''',1)
s=s.replace('''        w = pill(label, X, 26).width
        self.refuse(''','''        w = pill(label, X, 26).width
        # la personne s'écarte pour que le jeton rouge ne la touche pas
        over = self._who.g.get_right()[0] - (t.x - w - .75)
        if over > 0:
            self.play(self._who.g.animate.shift(P(-over, 0)), run_time=.35)
        self.refuse(''',1)
p.write_text(s,"utf8")
p=pathlib.Path("clips/l1.py"); s=p.read_text("utf8")
a='''w, label="lien")
        self.mail(P(0, 0), w)'''
assert s.count(a)==1
s=s.replace(a,a.replace("        self.mail","        self.blank(w)\n        self.mail"))
p.write_text(s,"utf8")
for f in ("contradictions.md","clips/contradictions_L1.md"):
    p=pathlib.Path(f); s=p.read_text("utf8"); a="Le clip montre les données personnelles effacées, sans nommer de colonne technique."
    assert a in s; p.write_text(s.replace(a,"Le clip suit le MLD : il vide les données personnelles et date `anonymized_at`."),"utf8")
p=pathlib.Path("clips/join.py"); s=p.read_text("utf8")
s=s.replace("for n in range(1, 10):","for n in map(int, sys.argv[1:]) if sys.argv[1:] else range(1, 10):  # ex. join.py 1")
p.write_text(s,"utf8")
