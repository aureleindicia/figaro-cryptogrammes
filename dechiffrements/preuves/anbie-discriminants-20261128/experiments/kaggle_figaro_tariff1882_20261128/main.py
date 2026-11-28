import re,json,zipfile,unicodedata as U
from pathlib import Path
root=Path('/kaggle/input')
def files():
    direct=sorted(root.rglob('*.metadata.fulltext.json'))
    if direct:
        for p in direct:yield p.name,p.read_bytes()
    else:
        for p in root.rglob('*.zip'):
            with zipfile.ZipFile(p) as z:
                for n in z.namelist():
                    if n.endswith('.metadata.fulltext.json'):yield n,z.read(n)
def norm(s):return ''.join(c for c in U.normalize('NFKD',s.upper()) if not U.combining(c))
out=[];front=[];dates=set()
for name,raw in files():
    m=re.search(r'1882\d{4}',name)
    if not m:continue
    date=m.group();dates.add(date);j=json.loads(raw);pages=j['contentAsText']
    if isinstance(pages,str):pages=[pages]
    source=next((x for x in j.get('source',[]) if 'gallica.bnf.fr/ark:' in x),'')
    for i,pg in enumerate(pages,1):
        s=norm(pg)
        for m in re.finditer(r'CORRESPON[D]?AN[CG][EES]{1,3}|CORRESPON[D]?ANCE',s):
            a=max(0,m.start()-160);b=min(len(s),m.end()+190);w=s[a:b]
            if re.search(r'LIGN[EES]|QUARANTE|40\s*LETTRES',w) and re.search(r'FRANCS|\bFR\.?\b|\b(?:SIX|HUIT|[68])\b',w):
                out.append(dict(date=date,page=i,source=source,text=w))
        if i==1 and date in ('18820101','18820402','18820407','18820701','18821231'):
            front.append(dict(date=date,source=source,text=s[:2200]))
assert len(dates)==365
Path('/kaggle/working/tariff1882.json').write_text(json.dumps(dict(issues=len(dates),hits=out,front=front),ensure_ascii=False,indent=2))
print('issues',len(dates),'hits',len(out))
for x in out[:35]:print(x)
