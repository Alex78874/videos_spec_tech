import re
b=open('clips/l8b.py',encoding='utf8').read()
fn=re.search(r'def lock\(.*?(?=\n\n\n)',b,re.S)[0]; print(fn)
p='clips/base.py'; s=open(p,encoding='utf8').read()
s=re.sub(r'def lock\(.*?(?=\n\n\n)',lambda _:fn,s,count=1,flags=re.S)
open(p,'w',encoding='utf8',newline='\n').write(s)
