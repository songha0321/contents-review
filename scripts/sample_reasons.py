"""선정 사유 30건씩 표본(고정 시드). 많이 고른 문항에 몰리지 않게 문항당 최대 3건, 수학은 사설 8건 포함"""
import openpyxl,random,re,json,collections
b=openpyxl.load_workbook('output/backup_1227/빨간표시최종.xlsx',data_only=True)['지원서 DB']
R=[dict(id=int(b[f'C{r}'].value),k=b[f'K{r}'].value,t=b[f'L{r}'].value,src=str(b[f'N{r}'].value),o=re.sub(r'\s*\n\s*',' ',str(b[f'O{r}'].value or '')).strip()) for r in range(3,b.max_row+1) if b[f'C{r}'].value]
json.dump(R,open('output/insight/reasons.json','w'),ensure_ascii=False)
random.seed(27);S=[]
for k,priv in(('국어',2),('수학',8)):
    P=[x for x in R if x['k']==k and len(x['o'])>=100];random.shuffle(P)
    a=[x for x in P if x['t']=='사설'][:priv];c=collections.Counter()
    for x in P:
        if len(a)==30:break
        if x['t']=='기출' and c[x['src']]<3: a.append(x);c[x['src']]+=1
    S+=a
json.dump(S,open('output/insight/sample60.json','w'),ensure_ascii=False)
for x in S: print(f"[{x['k']} {x['id']}] {x['src']} ({len(x['o'])}자)\n{x['o'][:900]}\n")
