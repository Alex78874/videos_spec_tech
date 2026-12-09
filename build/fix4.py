p='clips/base.py'; s=open(p,encoding='utf8').read()
import re
n=re.sub(r"src\.slot\(len\(src\.rows\)\) if isinstance\(src, Table\) else\n\s+src\.btn.*?else self\._at\(src\)\)","src.slot(len(src.rows)) if isinstance(src, Table) else self._at(src))",s)
assert n!=s
open(p,'w',encoding='utf8',newline='\n').write(n)
