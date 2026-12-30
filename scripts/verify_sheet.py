import openpyxl,csv,collections
B='output/backup_1227/'
def load(f):
    ws=openpyxl.load_workbook(B+f)['지원서 DB']
    return ws,[[('' if c.value is None else str(c.value)).replace('\r','').strip() for c in r] for r in ws.iter_rows()]
wo,o=load('반영직전.xlsx'); wn,n=load('반영후.xlsx')
print(o[0]);print(n[0]);print(len(o),len(n),wn.auto_filter.ref,wn.freeze_panes)
# 원본 열 불변
new=set(['TA 합격 여부 (해당 과목)','수능 선택과목','수능 원점수 (자기기입)','수능 표준점수','수능 백분위','문항 출처 (통일)','기출/사설 구분'])
for i,h in enumerate(o[0]):
    if not h: continue
    j=n[0].index(h); d=[r+1 for r in range(min(len(o),len(n))) if o[r][i]!=n[r][j]]
    print(h,'다른 행',len(d),d[:8])
# 새 열
t=list(csv.reader(open('output/paste/columns.tsv'),delimiter='\t'));t.insert(0,['일련번호','과목','TA 합격 여부 (해당 과목)','수능 선택과목','수능 원점수 (자기기입)','수능 표준점수','수능 백분위','문항 출처 (통일)','기출/사설 구분','영상 링크','못 뽑은 칸']);print(len(t)-1,set(map(len,t)))
norm=lambda s:' '.join(s.split()).removesuffix('.0')
key={}
for r in t[1:]: key[tuple(r[:2])]=r
si,su=n[0].index('일련번호'),n[0].index('과목'); bad=0;seen=0
for r in n[1:]:
    if not r[si]: continue
    k=key.get((norm(r[si]),r[su])); seen+=1
    if not k: print('키 없음',r[si],r[su]);bad+=1;continue
    for h in t[0][2:]:
        a,b=norm(r[n[0].index(h)]),norm(k[t[0].index(h)])
        if a!=b: bad+=1; print(r[si],r[su],h,repr(a[:60]),repr(b[:60])) if bad<15 else 0
print('행',seen,'불일치',bad)
for h in ['TA 합격 여부 (해당 과목)','기출/사설 구분']: print(collections.Counter(r[n[0].index(h)] for r in n[1:]))
print(collections.Counter(wn.cell(r,c).font.sz for r in range(1,497) for c in range(1,20)))
for a in('A1','B1'): print(a,wn[a].comment and wn[a].comment.text)
