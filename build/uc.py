import openpyxl,sys
sys.stdout.reconfigure(encoding='utf8')
wb=openpyxl.load_workbook('spec/spec.xlsx',data_only=True)
for ws in wb.worksheets[3:]:
    on=False
    for r in ws.iter_rows(max_col=13,values_only=True):
        if r[0]=='ID unique': on=r[1] in sys.argv[1:]; 
        if on and r[0] and str(r[0]).startswith('Fonctionnalité'): on=False
        if on:
            a=[str(x).replace('\n',' ; ')[:700] for x in (r[0],r[1],r[4],r[6],r[7],r[8]) if x]
            if r[0] or r[4]: print(' | '.join(a))
