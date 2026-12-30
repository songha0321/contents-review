# 통계 탭(수식) 만들기 → output/paste/stats.html. 열 위치는 2026-12-27 '지원서 DB' 기준(머리글 2행)
import html
r=lambda c:f"'지원서 DB'!${c}$3:${c}"
ID,FIN,SUB,PASS,SEL,RAW,STD,PCT,SRC,KIND,VID,MISS=[r(c) for c in 'CEFGHIJKNLTU']
SJ=['국어','수학']
def cnt(*kv):
    a=','.join(f'{x},"{y}"' for x,y in kv)
    return [f'COUNTIFS({SUB},"{s}"'+(','+a if a else '')+')' for s in SJ]
grid={};style={}
def put(row,col,v,st=''): grid[row,col]=v; style[row,col]=st
HD='font-weight:bold;background-color:#eeeeee;'; TT='font-weight:bold;'
L='BCDEF'; RR='HIJKL'
class Panel:
    def __init__(s,cols,row): s.c=cols; s.r=row
    def title(s,t,heads):
        put(s.r,s.c[0],t,TT); s.r+=1
        for c,h in zip(s.c,heads): put(s.r,c,h,HD)
        s.r+=1
    def table(s,t,rows,first='구분',rest=None,share='비율'):
        """rows: (이름,[국어식,수학식]). rest=이름이면 전체에서 뺀 나머지. 맨 아래 합계"""
        s.title(t,[first,'국어','수학','합계',share]); a=s.r; n=len(rows)+(1 if rest else 0); tot=a+n
        b,c,d,e,f=s.c
        for name,ex in rows:
            put(s.r,b,name); put(s.r,c,'='+ex[0]); put(s.r,d,'='+ex[1]); s.r+=1
        if rest:
            put(s.r,b,rest[0])
            for k,col in enumerate((c,d)): put(s.r,col,f'={rest[1][k]}-SUM({col}{a}:{col}{s.r-1})')
            s.r+=1
        for i in range(a,tot):
            put(i,e,f'=SUM({c}{i}:{d}{i})'); put(i,f,f'=IFERROR({e}{i}/{e}${tot},0)','%')
        put(tot,b,'합계',TT)
        for col in (c,d,e): put(tot,col,f'=SUM({col}{a}:{col}{tot-1})',TT)
        put(tot,f,f'=SUM({f}{a}:{f}{tot-1})','%'+TT); s.r=tot+2; return a,tot
put(1,'B',"통계: '지원서 DB' 탭을 고치면 자동으로 바뀝니다. 한 행 = 지원자 1명의 과목 1개입니다.",TT)
p=Panel(L,3)
p.title('1. 최종 합격 인원 (사람 기준)',['구분','인원','비율']); a=p.r
for n in ['국어','수학','국어+수학']:
    put(p.r,'B',{'국어':'국어만','수학':'수학만','국어+수학':'국어, 수학 둘 다'}[n])
    put(p.r,'C',f'=IFERROR(COUNTUNIQUE(FILTER({ID},{FIN}="{n}")),0)'); put(p.r,'D',f'=IFERROR(C{p.r}/C${a+3},0)','%'); p.r+=1
put(p.r,'B','합계',TT);put(p.r,'C',f'=SUM(C{a}:C{p.r-1})',TT);put(p.r,'D',f'=SUM(D{a}:D{p.r-1})','%'+TT);p.r+=2
p.table('2. 지원과목 합불',[(x,cnt((PASS,x))) for x in ['합격','불합격']])
p.table('3. 문항 출처: 기출/사설',[(x,cnt((KIND,x))) for x in ['기출','사설','보류']])
G=(KIND,'기출');g=cnt(G)
su=[f'{x}-{y}' for x,y in zip(cnt(G,(SRC,'*수능*')),cnt(G,(SRC,'*예시문항*')))]
p.table('4. 기출: 시험별',[('수능',su),('6월 모의평가',cnt(G,(SRC,'*6월 모의평가*'))),('9월 모의평가',cnt(G,(SRC,'*9월 모의평가*')))],'시험',('기타 (학력평가, LEET, 사관학교 등)',g))
p.table('5. 기출: 학년도별',[(f'{y}학년도',cnt(G,(SRC,f'{y}학년도*'))) for y in range(2027,2021,-1)],'학년도',('그 외 (2021 이전, 학년도 미확인 등)',g))
q=Panel(RR,3)
for i,s in enumerate(SJ):
    q.title(f'{6+i}. 많이 고른 기출 문항 상위 10개: {s}',['문항','건수'])
    put(q.r,'H',f'=QUERY({{{SRC},{SUB},{KIND}}},"select Col1, count(Col2) where Col2=\'{s}\' and Col3=\'기출\' and not Col1 contains \'미기재\' and not Col1 contains \'확인 필요\' group by Col1 order by count(Col2) desc, Col1 desc limit 10 label count(Col2) \'\'",0)')
    q.r+=11
S=(KIND,'사설')
q.table('8. 사설: 종류별',[(n,cnt(S,(SRC,f'*{k}*'))) for n,k in [('서바이벌 모의고사','서바이벌'),('김현우 스탠다드','김현우'),('Vertex 모의고사','Vertex'),('시대인재N 월례고사','월례고사'),('김범찬 모의고사','김범찬'),('이해원','이해원')]],'종류',('기타',cnt(S)))
q.table('9. 수능 선택과목',[(x,cnt((SEL,x))) for x in ['언어와매체','화법과작문','미적분','확률과통계','기하','미확인']],'선택과목')
q.table('10. 수능 백분위 분포',[(str(x),cnt((PCT,x))) for x in [100,99,98,97]]+[('96 이하',cnt((PCT,'<=96'))),('미확인',cnt((PCT,'미확인')))],'백분위')
# 성적 요약, 채움 현황은 왼쪽 아래
p.title('11. 수능 성적 요약 (미확인 제외)',['구분','국어','수학'])
for n,c in [('원점수',RAW),('표준점수',STD),('백분위',PCT)]:
    for fn,f in [('평균','ROUND(AVERAGE({}),1)'),('중앙값','MEDIAN({})')]:
        put(p.r,'B',f'{n} {fn}')
        for col,s in zip('CD',SJ): put(p.r,col,'='+f.format(f'FILTER({c},{SUB}="{s}",ISNUMBER({c}))'))
        p.r+=1
p.r+=1
p.title('12. 지원서 채움 현황 (겹칠 수 있음)',['구분','국어','수학','합계','전체 대비'])
for n,k in [('영상 링크 있음',(VID,'http*')),('해설: 글 대신 영상 제출',(MISS,'*글 대신 영상*')),('해설: 글로 못 뽑음, 지원서 확인',(MISS,'*글로 못 뽑음*')),('문항 출처 없음',(MISS,'*문항 출처*')),('선정 이유 없음',(MISS,'*선정 이유*')),('학습 Flow 없음',(MISS,'*학습 Flow*')),('못 뽑은 칸 없음',(MISS,'없음'))]:
    x=cnt(k);put(p.r,'B',n);put(p.r,'C','='+x[0]);put(p.r,'D','='+x[1]);put(p.r,'E',f'=C{p.r}+D{p.r}')
    put(p.r,'F',f'=IFERROR(E{p.r}/COUNTIFS({SUB},"?*"),0)','%');p.r+=1
W=dict(A=20,B=230,C=70,D=70,E=70,F=80,G=30,H=230,I=70,J=70,K=70,L=80)
o='<meta charset="utf-8"><google-sheets-html-origin><table style="font-size:10pt;border-collapse:collapse"><colgroup>'+''.join(f'<col width="{w}">' for w in W.values())+'</colgroup>'
for i in range(1,max(k[0] for k in grid)+1):
    o+='<tr>'
    for c in W:
        st=style.get((i,c),'');pc=st.startswith('%')
        o+=f'<td style="font-size:10pt;vertical-align:top;{st.lstrip("%")}"'+(""" data-sheets-numberformat='{"1":3,"2":"0.0%","3":1}'""" if pc else '')+f'>{html.escape(str(grid.get((i,c),"")))}</td>'
    o+='</tr>'
open('output/paste/stats.html','w').write(o+'</table>')
print(p.r,q.r,len(o))
