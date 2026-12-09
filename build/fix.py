p='clips/base.py'; s=open(p,encoding='utf8').read()
a=s.index('        a, b = self._at(src), self._at(dst)\n        tok = self._tok(label, GREY, src)'); b=s.index('    def _send(')
s=s[:a]+'''        tok = self._tok(label, GREY, src)
        a = tok.get_center()
        if isinstance(dst, Table):
            left, y = dst.x, dst.ry(max(0, len(dst.rows) - 1))
        elif isinstance(dst, np.ndarray):
            left, y = dst[0], dst[1]
        else:
            g = dst.body if isinstance(dst, Device) else self._g(dst)
            left, y = g.get_left()[0], g.get_center()[1]
        edge = P(left - tok.width / 2 - .15, y)
        self.play(tok.animate.move_to(edge), run_time=.6)
        stop = edge + P(-.45, 0)
        red = pill(label, X, 26).move_to(edge)
        self.play(m.FadeOut(tok), m.FadeIn(red), run_time=.15)
        cr = cross(X, .24, 10).move_to(stop + P(0, .75))
        self.play(red.animate.move_to(stop), m.FadeIn(cr, scale=1.6), run_time=.4)
        if why:
            w = T(why, 26, X, bold=True).move_to(stop + P(0, -.65))
            self.play(m.FadeIn(w), run_time=.3)
        self.wait(.6)

'''+s[b:]
s=s.replace('why : raison en deux ou trois mots','Le jeton rouge et la croix restent jusqu\'au wipe() suivant. src doit être à gauche de dst.\n        why : raison en deux ou trois mots')
s=s.replace("k = pill(label, color, 26).move_to(self._at(src))","k = pill(label, color, 26).move_to(src.slot(len(src.rows)) if isinstance(src, Table) else self._at(src))")
s=s.replace("            tok = self._tok(label, R, t.slot(i))","            tok = self._tok(label, R, t.slot(len(t.rows)))")
open(p,'w',encoding='utf8',newline='\n').write(s)
p='clips/make.py'; s=open(p,encoding='utf8').read().replace('ThreadPoolExecutor(3)','ThreadPoolExecutor(2)'); open(p,'w',encoding='utf8',newline='\n').write(s)
