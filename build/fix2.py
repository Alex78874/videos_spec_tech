p='clips/base.py'; s=open(p,encoding='utf8').read()
k='    def _send(self, mob'
assert s.count(k)==1
s=s.replace(k,'''    def put(self, t, i, j, v, color=U):
        row = t.rows[i]
        old, new = row.cells[j], t.cell(i, j, v)
        row.cells[j] = new
        w = t.cols[j][1]
        x0 = t.x + sum(c[1] for c in t.cols[:j])
        fl = box(w - .06, kit.ROW - .05, color, color, 3, .06, .6).move_to(P(x0 + w / 2, t.ry(i)))
        return [m.FadeOut(old, shift=m.UP * .18), m.FadeIn(new, shift=m.UP * .18), m.FadeOut(fl, run_time=1.1)]

'''+k)
open(p,'w',encoding='utf8',newline='\n').write(s)
