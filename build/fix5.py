p='clips/base.py'; s=open(p,encoding='utf8').read()
s=s.replace("def clock(","def lock(color=INK, s=1.0):\n    sh = m.AnnularSector(inner_radius=.11, outer_radius=.18, angle=m.PI, start_angle=0, fill_color=color, fill_opacity=1, stroke_width=0)\n    sh.move_to(P(0, .33))\n    legs = [box(.07, .14, color, color, 0, .01).move_to(P(x, .21)) for x in (-.145, .145)]\n    return G(sh, *legs, box(.5, .38, color, color, 0, .05)).scale(s)\n\n\ndef clock(",1)
open(p,'w',encoding='utf8',newline='\n').write(s)
