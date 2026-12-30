import sys,glob,os;sys.path.insert(0,'scripts')
import openpyxl
from area_columns import rows
f=max(glob.glob(os.path.expanduser('~/.claude/projects/-Users-bagsongha/fc9af7d8-d779-42bd-a402-a5e28e99db08/tool-results/*.xlsx')),key=os.path.getmtime)
A=openpyxl.load_workbook('output/backup_1227/영역열_작업후.xlsx',data_only=True);W=openpyxl.load_workbook(f,data_only=True)
a,b=A['지원서 DB'],W['지원서 DB']
want={x[0]:x for x in rows}
for r in range(1,max(a.max_row,b.max_row)+1):
    for c in range(1,25):
        if c in(15,16) and r>2:
            if r in want and (b.cell(r,c).value or '')!=want[r][c-11]: print('영역',r,c,want[r],b.cell(r,c).value)
        elif a.cell(r,c).value!=b.cell(r,c).value: print('변경',r,c,b.cell(r,3).value,str(a.cell(r,c).value)[:90],'=>',str(b.cell(r,c).value)[:90])
for c in 'OP': print(c,[(r,b[f'{c}{r}'].fill.fgColor.rgb) for r in range(3,498) if b[f'{c}{r}'].fill.fgColor.rgb!='00000000'][:8])
for d in b.data_validations.dataValidation: print(d.sqref,d.formula1)
s=W['통계']
for r in range(61,s.max_row+1): print([s.cell(r,c).value for c in range(2,13)])
