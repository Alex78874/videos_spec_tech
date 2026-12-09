s=open('build/l1_v1.py',encoding='utf8').read()
h=s[:s.index('class UC_CPT_01')].replace('OUV, FER = ("ouverte", C), ("fermée", GREY)\n\n\n','\n').replace('from base import *','from rec import *')
open('clips/l1.py','w',encoding='utf8',newline='\n').write(h+open('build/l1body.py',encoding='utf8').read())
