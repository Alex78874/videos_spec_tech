p='clips/l1.py'; s=open(p,encoding='utf8').read()
s=s.replace('[None, None], "M", cw=3.2, size=22)','[None, None], "M", cw=3.15, size=21)')
open(p,'w',encoding='utf8',newline='\n').write(s)
p='clips/rec.py'; s=open(p,encoding='utf8').read()
a='''        t = Rec(name, recs, side, **kw)
        self.play'''
assert a in s
s=s.replace(a,'''        t = Rec(name, recs, side, **kw)
        # la table ne mord jamais sur l'appareil de gauche : elle rétrécit
        left = [d.body.get_right()[0] + .2 for d in getattr(self, "_devs", []) if any(d.body is x for x in self.mobjects)
                and d.at[0] < 0] if side == "R" else []
        while left and t.x < max(left):
            z = t.size - .5
            if z < 20:
                raise ClipError(f"{name} : ne tient pas à côté de l'appareil")
            t = Rec(name, recs, side, cols=kw.get("cols"), size=z, cw=kw["cw"] * z / kw.get("size", t0(name, recs, kw)) if "cw" in kw else None)
        self.play''')
s=s.replace('''class RClip(Clip):
''','''def t0(name, recs, kw):
    return Rec(name, recs, "R", **kw).size


class RClip(Clip):
    def device(self, *a, **k):
        d = super().device(*a, **k)
        self._devs = getattr(self, "_devs", []) + [d]
        return d

''')
open(p,'w',encoding='utf8',newline='\n').write(s)
