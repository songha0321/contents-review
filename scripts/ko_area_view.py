import openpyxl,re,json,collections
s=openpyxl.load_workbook('output/backup_1227/영역열_작업전.xlsx',data_only=True)['지원서 DB']
C={r['번호']:r for r in json.load(open('output/insight/ko_coded.json'))}
g=collections.defaultdict(list)
for r in range(3,s.max_row+1):
    if s[f'K{r}'].value=='국어':
        i=int(s[f'C{r}'].value)
        if i in C: g[(C[i]['영역'],str(s[f'N{r}'].value))].append((i,re.sub(r'\s+',' ',' '.join(str(s[f'{c}{r}'].value or '') for c in 'OP'))))
P=re.compile(r'[<〈「『][^>〉」』]{2,18}[>〉」』]|고전 ?(?:시가|소설|산문|시)|현대 ?(?:시|소설|수필|산문)|수필|시조|가사|갈래 ?복합|(?:인문|철학|예술|법|경제|사회|과학|기술|융합|생명|윤리)[^ ]{0,3} ?(?:지문|제재)')
for k in sorted(g):
    L=g[k];w=collections.Counter(x for _,t in L for x in P.findall(t) if '보기' not in x)
    print('##',*k,[i for i,_ in L],dict(w.most_common(9)))
    if k[0]=='D' and re.search(r'2016.*A형|2017|LEET|2022학년도 9월|2023학년도 6월|2025학년도 6월|2026학년도 (6월|수능)|2027학년도 (6월|윤)',k[1]) or k[0]=='M':
        i,t=max(L,key=lambda x:len(x[1]));print('   ',t[60:200],'...',t[len(t)*3//5:len(t)*3//5+230])
