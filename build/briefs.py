import openpyxl,sys,re
wb=openpyxl.load_workbook('spec/spec.xlsx',data_only=True)
L={i+1:[] for i in range(9)}
for li,ws in enumerate(wb.worksheets[3:12],1):
    cur=None; api=False
    for r in ws.iter_rows(values_only=True):
        r=list(r)+[None]*20
        g=lambda i,n=600: re.sub(r'\s*\n\s*',' ; ',str(r[i]).strip())[:n] if r[i] else ''
        if r[0]=='ID unique':
            cur=[r[1].strip(),[f'## {r[1]}'],[],[]]; L[li].append(cur); api=False; continue
        if not cur: continue
        if str(r[0] or '').startswith('Fonctionnalité'): cur=None; continue
        if str(r[8] or '').startswith('Opérations API'): api=True; continue
        if api and r[8] and r[8]!='Opération':
            cur[3].append(f"- {g(8,90)} | accès: {g(10,120)} | erreurs: {g(14,300)} | conséquences: {g(15,350)}")
        elif not api:
            if r[0] and r[0]!='Scénario nominal': cur[1].append(f"{g(0)}: {g(1,9000)}")
            if r[4]: cur[2].append(f"{g(4,1500)} → {g(6,2000)} [{g(7,1500)}] tables: {g(8,120)} op: {g(12,60)}")
for k,v in L.items():
    v_=v
    for c in ([v] if k!=8 else [v[:20],v[20:40],v[40:]]):
        n=f'L{k}' if k!=8 else f'L8{"abc"[[0,20,40].index(v.index(c[0]))]}'
        open(f'briefs/{n}.md','w',encoding='utf8').write('\n\n'.join('\n'.join(x[1]+['ÉTAPES']+x[2]+(['API']+x[3] if x[3] else ['API: aucune'])) for x in c))
        print(n,len(c))
open('briefs/ids.txt','w').write('\n'.join(f'L{k} {x[0]}' for k,v in L.items() for x in v))
