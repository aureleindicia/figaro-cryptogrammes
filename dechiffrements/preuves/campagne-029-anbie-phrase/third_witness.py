"""Fixed 30 April OCR windows; screen only, never proof. Preregistered 65b59f59."""
import collections as C, gzip, hashlib, itertools, json, random, re, resource, string, tempfile, unicodedata as U, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path
P=Path(__file__).parent
source=P/'april1882-excerpts.jsonl'
rows=[json.loads(line) for line in source.read_text().splitlines()]
assert len(rows)==30 and len({r['date'] for r in rows})==30
prefix='ALICEESTBIENMONGENTIL';alpha=string.ascii_uppercase[:21]
url='https://github.com/myersm0/deep-littre/releases/download/v0.3.0/littre.tei.xml.gz'
sha='15a0ab63de23743e3071a25428b9dd715bcfbde9778f8bbeed9eb9417a314aa4'
def norm(s):return ''.join(c for c in U.normalize('NFKD',s.upper().replace('Œ','OE').replace('Æ','AE')) if not U.combining(c))
head=set()
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'littre.xml.gz';urllib.request.urlretrieve(url,p)
    assert hashlib.sha256(p.read_bytes()).hexdigest()==sha and p.stat().st_size==37342810
    ns='{http://www.tei-c.org/ns/1.0}'
    with gzip.open(p,'rb') as f:
        for _,e in ET.iterparse(f,events=('end',)):
            if e.tag!=ns+'entry':continue
            for form in e.findall(ns+'form'):
                if form.get('type') not in ('lemma','variant'):continue
                for orth in form.findall(ns+'orth'):
                    h=norm(''.join(orth.itertext()).strip())
                    if 2<=len(h)<=12 and set(h)<=set(string.ascii_uppercase):head.add(h)
            e.clear()
lex=head|{w+'S' for w in head if len(w)<12}
plainletters=set(alpha)
def table(pre):
    f=dict(zip(alpha,pre));z=C.defaultdict(list)
    for w in sorted(lex):
        if set(w)<=plainletters:z[''.join(f[c] for c in w)].append(w)
    return z
# Each run is a contiguous OCR sequence separated only by whitespace;
# allow 5..12 words, retain punctuation and numbers as boundaries.
segments=[]
for r in rows:
    s=norm(r['excerpt'])
    for m in re.finditer(r'(?<![A-Z])[A-Z]{2,12}(?:\s+[A-Z]{2,12}){4,}(?![A-Z])',s):
        ws=m.group().split()
        for start in range(len(ws)):
            for n in range(5,min(12,len(ws)-start)+1):
                group=ws[start:start+n]
                length=sum(map(len,group))
                if length<20:continue
                cover=sum(c in set(prefix) for w in group for c in w)/length
                if cover<.85:continue
                segments.append((r['date'],r['page'],r['source'],m.start(),start,group,cover))
def test(pre,collect):
    t=table(pre)
    hits=[];n=0;counts=C.Counter()
    for date,page,url,offset,start,ws,cover in segments:
        enc=[w for w in ws if w in t];long=sum(len(w)>=4 for w in enc)
        if len(enc)<4 or long<2:continue
        n+=1;counts[date]+=1
        if collect:
            p=sum(w in lex for w in ws)
            hits.append({'date':date,'page':page,'source':url,'excerpt_offset':offset,'word_offset':start,'cipher':' '.join(ws),'coverage':cover,'encoded_words':len(enc),'encoded_long':long,'plain_lexicon_words':p,'candidate_word_counts':[len(t.get(w,[])) for w in ws],'candidate_words':[t.get(w,[])[:15] for w in ws]})
    return n,dict(counts),hits
n,counts,hits=test(prefix,True)
random.seed(18820407)
controls=[]
for i in range(20):
    p=list(prefix);random.shuffle(p);m,c,_=test(''.join(p),False);controls.append(m)
# All qualifying windows archived, with flags (not a proof). Best windows are
# shown separately; overlapping windows are NOT independent witnesses.
hits.sort(key=lambda h:(h['encoded_words']-h['plain_lexicon_words'],h['encoded_long'],h['coverage']),reverse=True)
best={}
for h in hits:
    if h['date'] not in best:best[h['date']]=h
out={'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'source_bytes':source.stat().st_size,'lexicon_sha256':sha,'eligible_windows':len(segments),'hits':n,'counts_by_date':counts,'negative_permutations':controls,
     'known_control_hits':{d:counts.get(d,0) for d in ['18820402','18820407']},'best_per_date':best,'all_hits':hits,'rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
     'limits':'Only first 3000 OCR characters after Avis utiles in each of 30 issues; cannot exclude other locations, OCR misreadings, or other phrase-key variants. Threshold uses headwords and regular S, not all inflections. No independent plaintext or material witness until an actual image is checked.'}
(P/'third-witness-results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('ANBIE_THIRD_JSON='+json.dumps({k:v for k,v in out.items() if k!='all_hits'},ensure_ascii=False,sort_keys=True))
