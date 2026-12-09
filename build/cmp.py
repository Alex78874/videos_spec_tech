import re,glob,os
for f in sorted(glob.glob('briefs/L*.md')):
    o=open('build/old/'+os.path.basename(f),encoding='utf8').read().split('## UC')
    n=open(f,encoding='utf8').read().split('## UC')
    print(os.path.basename(f),[(b[1:7],len(b)-len(a)) for a,b in zip(o,n) if a!=b and b])
