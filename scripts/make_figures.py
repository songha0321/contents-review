"""통계 탭(xlsx 내보내기) → 노션용 그래프 PNG. python3 scripts/make_figures.py <시트.xlsx>"""
import sys,os,openpyxl,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch,Rectangle
p=os.path.expanduser('~/Library/Fonts/PretendardVariable.ttf');fm.fontManager.addfont(p)
plt.rcParams.update({'font.family':fm.FontProperties(fname=p).get_name(),'font.size':12,'axes.unicode_minus':False})
s=openpyxl.load_workbook(sys.argv[1],data_only=True)['통계']
K,M,A,T,T2,G='#257de0','#f47230','#00b894','#191919','#666666','#e6e6e6'
def rows(a,b,*c): return [[s[f'{x}{r}'].value for x in c] for r in range(a,b+1)]
def find(col,text):
    for r in range(1,120):
        if str(s[f'{col}{r}'].value or '').startswith(text): return r
    raise SystemExit('없음: '+text)
def bars(name,title,labels,series,left=2.3,w=9):
    """가로 막대. series=[(이름,색,값들)]"""
    n,k=len(labels),len(series); step=.5 if k==1 else .78
    H=n*step+1.0+(.35 if k>1 else 0); fig=plt.figure(figsize=(w,H),dpi=200,facecolor='white')
    top=.62+(.35 if k>1 else 0); ax=fig.add_axes([left/w,.15/H,(w-left-.75)/w,(H-top-.15)/H])
    mx=max(max(v) for *_,v in series); ax.set_xlim(0,mx); ax.set_ylim(n-.5,-.5); ax.axis('off')
    bh=.23/step*((H-top-.15)/n/step*step)/((H-top-.15)/n) if k==1 else .22/step
    ux=(w-left-.75)/mx; uy=(H-top-.15)/n
    for i in range(n):
        for j,(_,c,v) in enumerate(series):
            y=i+(j-(k-1)/2)*(bh+.03); x=v[i]
            if x:
                ln=x*ux; ht=bh*uy; r=min(.055,ln/2)
                X=lambda d:d/ux
                Y=lambda d:d/uy
                from matplotlib.path import Path
                from matplotlib.patches import PathPatch
                q=.45
                P=[(0,y-bh/2),(x-X(r),y-bh/2),(x,y-bh/2),(x,y-bh/2+Y(r)),(x,y+bh/2-Y(r)),(x,y+bh/2),(x-X(r),y+bh/2),(0,y+bh/2),(0,y-bh/2)]
                ax.add_patch(PathPatch(Path(P,[1,2,3,3,2,3,3,2,79]),fc=c,ec='none'))
            ax.text(x+mx*.012,y,str(x),va='center',ha='left',color=T if x else '#aaaaaa',fontsize=11.5,clip_on=False)
        ax.text(-mx*.018,i,labels[i],va='center',ha='right',color=T,fontsize=12)
    ax.plot([0,0],[-.5,n-.5],color='#cccccc',lw=1,clip_on=False)
    fig.text(.12/w,1-.32/H,title,fontsize=15,fontweight='bold',color=T,va='center')
    if k>1:
        x=.14
        for nm,c,_ in series:
            fig.add_artist(Rectangle((x/w,1-(.70+.065)/H),.13/w,.13/H,fc=c,transform=fig.transFigure))
            fig.text((x+.2)/w,1-.70/H,nm,fontsize=11.5,color=T2,va='center'); x+=.75
    fig.savefig(f'output/figures/{name}.png',facecolor='white');plt.close(fig)
def two(name,title,rr,**k): bars(name,title,[str(r[0]) for r in rr],[('국어',K,[int(r[1]) for r in rr]),('수학',M,[int(r[2]) for r in rr])],**k)
r=find('B','1. ')+2; x=rows(r,r+2,'B','C'); bars('1_합격인원','최종 합격 인원 (명)',[a for a,_ in x],[('인원',A,[int(b) for _,b in x])])
r=find('B','3. ')+2; two('2_기출사설','고른 문항의 출처 (건)',rows(r,r+2,'B','C','D'))
r=find('B','4. ')+2; x=rows(r,r+3,'B','C','D'); x[3][0]='기타 (학평, LEET 등)'; two('3_시험별','기출: 시험별 (건)',x)
r=find('B','5. ')+2; x=rows(r,r+6,'B','C','D'); x[6][0]='2021 이전, 미확인'; two('4_학년도별','기출: 학년도별 (건)',x)
for t,n,ti,c in (('6. ','5_상위국어','많이 고른 기출 문항: 국어 상위 10개 (건)',K),('7. ','6_상위수학','많이 고른 기출 문항: 수학 상위 10개 (건)',M)):
    r=find('H',t)+2; x=rows(r,r+9,'H','I'); bars(n,ti,[a for a,_ in x],[('건수',c,[int(b) for _,b in x])],left=2.9)
r=find('H','8. ')+2; two('7_사설','사설: 종류별 (건)',rows(r,r+6,'H','I','J'))
r=find('H','10. ')+2; x=rows(r,r+5,'H','I','J')
for a in x: a[0]=str(int(a[0])) if isinstance(a[0],float) else a[0]
two('8_백분위','수능 백분위 분포 (건)',x)
