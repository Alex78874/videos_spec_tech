p='clips/base.py'; s=open(p,encoding='utf8').read()
a="k = pill(label, color, 26).move_to(src.slot(len(src.rows)) if isinstance(src, Table) else self._at(src))"
assert a in s
s=s.replace(a,"k = pill(label, color, 26).move_to(src.slot(len(src.rows)) if isinstance(src, Table) else\n                                           src.btn.get_center() if isinstance(src, Device) and src.btn is not None else self._at(src))")
a="self.play(m.Indicate(mob, color=color, scale_factor=1.2), run_time=.45)"
assert a in s
s=s.replace(a,"self.play(mob.animate.scale(1.2), run_time=.2)\n        self.play(mob.animate.scale(1 / 1.2), run_time=.2)")
open(p,'w',encoding='utf8',newline='\n').write(s)
