p='clips/base.py'; s=open(p,encoding='utf8').read()
a="        self.clear(*[self._g(k) for k in keep], rt=.45)"
assert a in s
s=s.replace(a,'''        ids = {id(x) for k in keep for x in self._g(k).get_family()} | {id(x) for x in self._fixed}
        self._cap = None
        out = [x for x in self.mobjects if not any(id(y) in ids for y in x.get_family())]
        if out:
            self.play(*[m.FadeOut(x) for x in out], run_time=.45)''')
open(p,'w',encoding='utf8',newline='\n').write(s)
