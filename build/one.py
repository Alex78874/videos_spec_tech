import openpyxl,sys
sys.stdout.reconfigure(encoding='utf8')
wb=openpyxl.load_workbook('spec/spec.xlsx',data_only=True)
for ws in wb.worksheets[3:]:
    on=False
    for r in ws.iter_rows(values_only=True):
        if r[0]=='ID unique': on=r[1] in sys.argv[1:]
        if on: print([ (i,str(x)[:60]) for i,x in enumerate(r) if x])
