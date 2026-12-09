import re,sys,glob
import openpyxl
wb=openpyxl.load_workbook('spec/spec.xlsx',data_only=True)
for i,ws in enumerate(wb):
    if i<3: continue
    out=open(f'spec/digest_L{i-2}.txt','w',encoding='utf8')
    uc=None;hdr=None
    for r in ws.iter_rows(min_row=1,max_col=18):
        v=[('' if x.value is None else str(x.value).replace('\n',' ; ')) for x in r]
        a,b=v[0],v[1]
        if a.startswith('Fonctionnalité'): out.write('\n### '+a+'\n')
        if a=='ID unique': uc=b
        if a=='Nom': out.write(f'\n== {uc} {b}\n')
        if a.startswith('Post') : out.write('POST: '+b[:700]+'\n')
        if v[8] and v[8] not in('—','Table cible') and not re.match(r'(GET|POST|PUT|PATCH|DELETE) ',v[8]):
            if v[12] and not v[12].startswith('GET'): out.write(f'  step {v[3]} [{v[8]}] {v[12][:110]}\n')
        # operations rows
        if v[8].startswith(('POST','PUT','PATCH','DELETE')) or (len(v)>9 and v[9].startswith(('POST','PUT','PATCH','DELETE'))):
            out.write('  OP '+' | '.join(x[:600] for x in v[8:] if x)+'\n')
