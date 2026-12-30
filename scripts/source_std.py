"""문항 출처 원문 → (통일 양식, 구분). 규칙으로 안 되는 것은 None."""
import re
KICE = {'6': '6월 모의평가', '9': '9월 모의평가', '11': '수능'}
yr = lambda y: '20' + y[-2:]
PRIV = re.compile(r'서바|vertex|버텍스|브릿지|드릴|drill|이해원|킬링캠프|스탠다드|강K|월례|모의고사 \d+ ?회|박종민|김범찬|이동선|강철중|Bricks|ERACLE|강기원|불도저', re.I)
def norm(s):
    s = s.replace('(본문에서 찾음)', '')
    s = re.sub(r'(?<=\d) (?=[년학월번회평모])', '', s)
    return re.sub(r'\s+', ' ', s).strip(' .꞉:')
def rule(src):
    s = norm(src)
    if not s or PRIV.search(s): return None
    m = re.search(r'(?<!\d)(\d\d)[./]?(06|09|11)[./]?(\d\d)(?!\d)', s)     # 270924, 24.11.22
    if m: return f"{yr(m[1])}학년도 {KICE[str(int(m[2]))]} {int(m[3])}번", '기출', '코드'
    m = re.search(r'(?<!\d)(\d\d)(06|09|11)(?!\d)\s*(?:[^\d]*?(\d{1,2})번)?', s)   # 2709 13번
    if m and '학년도' not in s and '년' not in s: 
        return f"{yr(m[1])}학년도 {KICE[str(int(m[2]))]}" + (f" {int(m[3])}번" if m[3] else ''), '기출', '코드'
    m = re.search(r"(?<!\d)((?:20)?[012]\d)(학년도|년도|년)?", s)
    if not m: return None
    y, unit, rest = yr(m[1]), m[2] or '', s[m.end():]
    if '교육청' in s or '학력평가' in s or '사관' in s or re.search('leet|리트|예시', s, re.I) or '&' in rest and '학년도' in rest: return None
    e = re.search(r'([69])\s*(?:월|평|모)|수능|대학수학능력시험|대수능|대학수능능력시험', rest)
    mo = re.search(r'([69])\s*/?\s*(?:월|평|모)', rest)
    if mo: ex = KICE[mo[1]]
    elif re.search('수능|대학수학능력시험|대수능', rest): ex = '수능'
    else: return None
    typ = re.search(r'([가나AB])\s*형', rest)
    after = rest[mo.end():] if mo else rest
    q = re.search(r'\[?(\d{1,2})\s*[-~]\s*(\d{1,2})\]?', after)
    one = re.search(r'(\d{1,2})번', after) or re.search(r'#\s*(\d{1,2})', after)
    n = f' {int(one[1])}번' if one and not (q and q.end() >= one.end()-1) else f' {q[1]}~{q[2]}번' if q else ''
    sub = ' 미적분' if '미적' in rest and int(one[1] if one else 0) > 22 else ''
    return f"{y}학년도 {ex}" + (f" {typ[1]}형" if typ else '') + n, '기출', unit or '무단위'
