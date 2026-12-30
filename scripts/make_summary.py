"""콘텐츠평가 2.0용 요약 이미지 한 장. python3 scripts/make_summary.py <시트.xlsx>"""
import sys,os,re,collections,openpyxl,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle
# 가변 글꼴은 굵기가 안 먹어서 고정 굵기 글꼴을 쓴다
import glob
def font(*pats):
    for p in pats:
        g=glob.glob(os.path.expanduser(p))
        if g: return fm.FontProperties(fname=g[0])
FR=font('~/Library/Fonts/Pretendard-Regular.*','~/Library/Fonts/NotoSansKR-Regular.*')
FB=font('~/Library/Fonts/Pretendard-Bold.*','~/Library/Fonts/NotoSansKR-Bold.*')
if not FR or not FB:
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont as inst
    d='output/figures/fonts';os.makedirs(d,exist_ok=True)
    for w,n in((400,'R'),(700,'B')):
        if not os.path.exists(f'{d}/{n}.ttf'): inst(TTFont(os.path.expanduser('~/Library/Fonts/PretendardVariable.ttf')),{'wght':w}).save(f'{d}/{n}.ttf')
    FR,FB=(fm.FontProperties(fname=f'{d}/{n}.ttf') for n in 'RB')
ws=openpyxl.load_workbook(sys.argv[1],data_only=True)['지원서 DB']
R=[{c:ws[f'{c}{r}'].value for c in 'CKLNOPQRU'} for r in range(3,ws.max_row+1) if ws[f'C{r}'].value]
for x in R:  # 과목 칸이 뒤바뀐 행(200번)은 영역 칸, 즉 문항 내용 기준으로 과목을 정한다
    k='국어' if x['O'] else '수학' if x['P'] else x['K']
    if k!=x['K']: print('과목을 문항 기준으로 바꿈',x['C'],x['K'],'->',k,x['N']);x['K']=k
    x['N']=re.sub(r' \(국어 문항.*| \(수학 문항.*','',str(x['N'] or ''))
for x in R: x['N']=re.sub(r'(수능|모의평가|학력평가)(?=\d)',r'\1 ',str(x['N'] or '')).strip()  # '수능21번' 같은 띄어쓰기 보정
BLUE,BEIGE,INK,SUB,ZERO='#5b7fa8','#cfc5b8','#191919','#666666','#b5b5b5'
CM=LinearSegmentedColormap.from_list('b',['#eef2f7','#9db4cf','#5b7fa8','#2f5077'])
YEARS=[str(y) for y in range(2027,2018,-1)]+['2018 이전'];EX=['6월 모의평가','9월 모의평가','수능']
def data(k):
    S=[x for x in R if x['K']==k and '선정 이유' not in str(x['U']) and x['Q']]
    c=collections.Counter(x['L'] for x in S);h=collections.Counter();etc=0
    G=[x['N'] for x in S if x['L']=='기출']
    for n in G:
        m=re.match(r'(\d{4})학년도 (6월 모의평가|9월 모의평가|수능)(?! 예시)',n)
        if not m: etc+=1;continue
        h[(m[1] if int(m[1])>2018 else '2018 이전',m[2])]+=1
    q=collections.Counter(n for n in G if re.search(r'\d번$',n) and '~' not in n)
    top=sorted(q.items(),key=lambda t:(-t[1],-int(t[0][:4]),t[0]))
    return len(S),c,h,etc,top
D={k:data(k) for k in('국어','수학')}
for k,(n,c,h,e,t) in D.items():
    print(k,n,dict(c),'히트맵',sum(h.values()),'기타',e,t[:13]);assert sum(h.values())+e==c['기출']
W,H=12,11.05;fig=plt.figure(figsize=(W,H),dpi=220,facecolor='white')
ax=fig.add_axes([0,0,1,1]);ax.set_xlim(0,W);ax.set_ylim(H,0);ax.axis('off')
def tx(x,y,s,z=12,b=False,c=INK,ha='left'): ax.text(x,y,s,fontproperties=FB if b else FR,fontsize=z,color=c,ha=ha,va='center')
def box(x,y,w,h,c): ax.add_patch(Rectangle((x,y),w,h,fc=c,ec='none'))
tx(.35,.4,'TA 지원자가 고른 문항: 국어와 수학',17,True)
mx=max(max(D[k][2].values()) for k in D)
for j,k in enumerate(D):
    n,c,h,e,top=D[k];x0=.35+j*5.85;w=5.45
    tx(x0,.98,k,15,True,BLUE)
    tx(x0+.62,.99,f'문항, 사유, 해설 조합 {n}개',12)
    parts=[('기출',c['기출'],BLUE),('사설',c['사설'],BEIGE),('미확인',c['보류'],'#e4e4e4')];x=x0
    for a,v,col in parts:
        if v: box(x,1.25,max(w*v/n-.03,.02),.13,col);x+=w*v/n
    x=x0
    for a,v,col in parts:
        if not v: continue
        box(x,1.52,.12,.12,col);s=f'{a} {v/n*100:.0f}% ({v})';tx(x+.18,1.585,s,10.5,c=SUB);x+=1.4
    y=2.15;tx(x0,y,'학년도별, 시험별 언급 건수',13,True)
    lx=x0+1.05;cw=(w-1.05)/3;ch=.36;y+=.36
    for i,t in enumerate(EX): tx(lx+cw*(i+.5),y,t,11,c=SUB,ha='center')
    y+=.2
    for r,yr in enumerate(YEARS):
        tx(lx-.12,y+ch*(r+.5),yr+('' if '이전' in yr else '학년도'),11,ha='right')
        for i,t in enumerate(EX):
            v=h[(yr,t)];box(lx+cw*i,y+ch*r,cw-.03,ch-.03,CM(v/mx) if v else '#f7f7f7')
            tx(lx+cw*(i+.5)-.015,y+ch*(r+.5)-.015,str(v),11.5,v>=10,'white' if v/mx>.42 else (INK if v else ZERO),'center')
    y+=ch*len(YEARS)+.42;tx(x0,y,'많이 고른 기출 문항 상위 10개',13,True);y+=.3
    m=max(D[q][4][0][1] for q in D);bx=x0+2.2;bw=w-2.2-.4
    for r,(q,v) in enumerate(top[:10]):
        yy=y+.31*r;tx(bx-.1,yy+.11,q,11,r==0,BLUE if r==0 else INK,'right')
        box(bx,yy,bw*v/m,.22,BLUE if r==0 else BEIGE);tx(bx+bw*v/m+.07,yy+.11,str(v),11,r==0)
t=D['수학'][4];tie=[q for q,v in t[10:] if v==t[9][1]]
f=[f"조합 1개 = 지원자 1명이 과목 1개에 낸 문항, 선정 사유, 해설. 해설이 영상이나 이미지인 것도 포함. 선정 사유가 없는 수학 2건은 뺌.",
   f"표에서 뺀 기출(학력평가, LEET, 사관학교, 경찰대, 수능 예시문항): 국어 {D['국어'][3]}건, 수학 {D['수학'][3]}건."+(f" 수학 {t[9][1]}건 동률 문항이 더 있음: {', '.join(tie)}." if tie else '')]
for i,s in enumerate(f): tx(.35,H-.52+.25*i,s,9.5,c=SUB)
fig.savefig('output/figures/콘평2.0_TA지원서_요약.png',facecolor='white')

# 두 번째 장: 세부 영역별 개수
Y,BL,PU,GR,OR='#d6a83f','#5b7fa8','#9279ab','#7ba065','#d58a5f'
AREA={'국어':('O',[('문학',Y,['현대시','고전시가','현대소설','갈래 복합','고전산문','수필']),('독서',BL,['인문/예술','과학/기술','법/경제','사회/문화']),('언어와 매체',PU,[])]),
      '수학':('P',[('수1',GR,['지수/로그','수열','삼각함수']),('수2',OR,[]),('미적분',PU,[])])}
H=7.75;fig=plt.figure(figsize=(W,H),dpi=220,facecolor='white')
ax=fig.add_axes([0,0,1,1]);ax.set_xlim(0,W);ax.set_ylim(H,0);ax.axis('off')
tx(.35,.4,'TA 지원자가 고른 문항: 세부 영역별 개수',17,True)
cnt={k:collections.Counter(x[a] for x in R if x['K']==k and '선정 이유' not in str(x['U']) and x['Q']) for k,(a,_) in AREA.items()}
for j,(k,(a,groups)) in enumerate(AREA.items()):
    c=cnt[k];n=sum(c.values());x0=.35+j*5.85;w=5.45;known=sum(c[i] for g,_,s in groups for i in (s or [g]))
    print(k,n,dict(c));assert known==n==D[k][0],(known,n)
    tx(x0,.98,k,15,True,BLUE);tx(x0+.62,.99,f'{n}개',12)
    G=[(g,col,s,sum(c[i] for i in (s or [g]))) for g,col,s in groups]
    x=x0
    for g,col,s,v in G: box(x,1.25,max(w*v/n-.03,.02),.13,col);x+=w*v/n
    y=1.75;m=max(c.values());bx=x0+1.3;bw=w-1.3-1.05
    for g,col,s,v in G:
        box(x0,y-.09,.16,.18,col);tx(x0+.26,y,g,13,True);tx(x0+w,y,f'{v}개 ({v/n*100:.1f}%)',12,True,ha='right')
        y+=.34
        for i in s or [g]:
            u=c[i];tx(bx-.12,y,i if s else '전체',11,ha='right',c=INK if s else SUB)
            box(bx,y-.12,max(bw*u/m,.02),.24,col);tx(bx+bw*u/m+.08,y,f'{u}  ({u/n*100:.1f}%)',11);y+=.34
        y+=.24
for i,s in enumerate(['비율은 과목 안에서의 비율. 막대 길이는 과목 안에서만 비교할 수 있음.',
  '갈래 복합 = 시와 수필을 함께 묻는 문항. 미적분은 수1, 수2에 들어가지 않는 문항. 선정 사유가 없는 수학 2건은 뺌.']): tx(.35,H-.52+.25*i,s,9.5,c=SUB)
fig.savefig('output/figures/콘평2.0_TA지원서_세부영역.png',facecolor='white')
