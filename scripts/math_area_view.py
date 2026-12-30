import openpyxl,re,collections
s=openpyxl.load_workbook('output/backup_1227/빨간표시최종.xlsx',data_only=True)['지원서 DB']
KW={'1':'수열|등차|등비|사인|코사인|로그|지수함수|삼각함수|시그마|귀납|외접원','2':'도함수|미분|적분|극한|연속|삼차함수|사차함수|극값|접선|속도','미':'급수|합성함수|역함수|음함수|초월함수|매개변수|치환|부분적분|변곡|자연상수','확':'확률|경우의 수|순열|조합|정규분포|이항','기':'벡터|포물선|타원|쌍곡선|공간도형|정사영'}
g=collections.defaultdict(list)
for r in range(3,s.max_row+1):
    if s[f'K{r}'].value=='수학':
        t=' '.join(str(s[f'{c}{r}'].value or '') for c in 'OP')
        g[str(s[f'N{r}'].value)].append((int(s[f'C{r}'].value),t,{k:len(re.findall(v,t)) for k,v in KW.items()}))
for k in sorted(g):
    print('##',k)
    big=len(g[k])>2
    for i,t,c in g[k]:
        t=re.sub(r'\s+',' ',t)
        print(' ',i,c, '' if big and i!=max(g[k],key=lambda x:len(x[1]))[0] else t[:260])
