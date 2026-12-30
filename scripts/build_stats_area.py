# 통계 탭 13, 14번(국어 영역, 수학 영역) 만들기 → output/paste/stats_area.html, B61에 붙인다. O=국어 영역, P=수학 영역
import html
r=lambda c:f"'지원서 DB'!${c}$3:${c}"
SUB,KIND=r('K'),r('L'); S0=61
HD='font-weight:bold;background-color:#eeeeee;'; B='font-weight:bold;'
Y,BL,PU,GR,OR=['background-color:%s;'%x for x in ('#ffe5a0','#bfe1f6','#e6cff2','#d4edbc','#ffc8aa')]
KO=[('문학',Y,['현대시','고전시가','현대소설','고전산문','수필','갈래 복합']),('독서',BL,['인문/예술','과학/기술','법/경제','사회/문화']),('언어와 매체',PU,[])]
MA=[('수1',GR,['지수/로그','수열','삼각함수']),('수2',OR,[]),('미적분',PU,[])]
grid={}
def panel(cols,title,subj,area,groups):
    b,c,d,e,f=cols; A=r(area); row=S0
    grid[row,b]=(title,B); row+=1
    for col,h in zip(cols,['영역','건수','비율','기출','사설/보류']): grid[row,col]=(h,HD)
    row+=1; first=row; n=sum(1+len(k) for *_,k in groups)+1; tot=first+n; tops=[]
    def line(name,cf,ef,st):
        nonlocal row
        grid[row,b]=(name,st); grid[row,c]=(cf,st); grid[row,d]=(f'=IFERROR({c}{row}/{c}${tot},0)',st+'%'); grid[row,e]=(ef,st); grid[row,f]=(f'={c}{row}-{e}{row}',st); row+=1
    for g,col,kids in groups:
        tops.append(row); m=len(kids)
        if m:
            line(g+' (소계)',f'=SUM({c}{row+1}:{c}{row+m})',f'=SUM({e}{row+1}:{e}{row+m})',B+col)
        for k in kids or [g]:
            line(('    ' if m else '')+k,f'=COUNTIFS({SUB},"{subj}",{A},"{k}")',f'=COUNTIFS({SUB},"{subj}",{A},"{k}",{KIND},"기출")','' if m else B+col)
    s=lambda x:'-'.join(f'{x}{t}' for t in tops)
    line('확인 필요, 미입력',f'=COUNTIFS({SUB},"{subj}")-{s(c)}',f'=COUNTIFS({SUB},"{subj}",{KIND},"기출")-{s(e)}',''); tops.append(row-1)
    assert row==tot
    p=lambda x:'='+'+'.join(f'{x}{t}' for t in tops)
    line('합계',p(c),p(e),B)
panel('BCDEF','13. 국어 영역별 (색 = 드롭다운 색)','국어','O',KO)
panel('HIJKL','14. 수학 영역별 (색 = 드롭다운 색)','수학','P',MA)
o='<meta charset="utf-8"><google-sheets-html-origin><table style="font-size:10pt;border-collapse:collapse">'
last=max(k[0] for k in grid)
for i in range(S0,last+1):
    o+='<tr>'
    for c in 'BCDEFGHIJKL':
        v,st=grid.get((i,c),('','')); pc=st.endswith('%')
        o+=f'<td style="font-size:10pt;vertical-align:top;white-space:pre;{st.rstrip("%")}"'+(""" data-sheets-numberformat='{"1":3,"2":"0.0%","3":1}'""" if pc else '')+f'>{html.escape(v).replace("    ","&nbsp;&nbsp;&nbsp;")}</td>'
    o+='</tr>'
o+='</table>'; open('output/paste/stats_area.html','w').write(o); print('마지막 행',last)
