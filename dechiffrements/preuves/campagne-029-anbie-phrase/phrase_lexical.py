"""Lexical follow-up, frozen 8f590b7. Historical headwords are a filter, not evidence of a key."""
from pathlib import Path
import collections as C, itertools as I, json, string, unicodedata as U, gzip, hashlib, urllib.request, xml.etree.ElementTree as ET, tempfile, resource
P=Path(__file__).parent
scope={'__file__':str(P/'phrase_key.py'),'__name__':'anbie_phrase_lexical'}
exec(compile((P/'phrase_key.py').read_text().split('random.seed(18820402)')[0],str(P/'phrase_key.py'),'exec'),scope)
alpha,prefix,need,words,marks,hyp,inv,crib_constraints,natural_tail=(scope[x] for x in ('alpha','prefix','need','words','marks','hyp','inv','crib_constraints','natural_tail'))
prior=json.loads((P/'phrase-results-46170231394.json').read_text())
URL='https://github.com/myersm0/deep-littre/releases/download/v0.3.0/littre.tei.xml.gz'
SHA='15a0ab63de23743e3071a25428b9dd715bcfbde9778f8bbeed9eb9417a314aa4'
def norm(s):
    s=U.normalize('NFKD',s.upper().replace('Œ','OE').replace('Æ','AE'))
    return ''.join(c for c in s if not U.combining(c))
head=set(); count=0; variants=0
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'littre.xml.gz'
    urllib.request.urlretrieve(URL,p)
    assert p.stat().st_size==37342810
    assert hashlib.sha256(p.read_bytes()).hexdigest()==SHA
    ns='{http://www.tei-c.org/ns/1.0}'
    with gzip.open(p,'rb') as f:
        for event,e in ET.iterparse(f,events=('end',)):
            if e.tag!=ns+'entry':continue
            count+=1
            for form in e.findall(ns+'form'):
                if form.get('type') not in ('lemma','variant'):continue
                for orth in form.findall(ns+'orth'):
                    h=norm(''.join(orth.itertext()).strip())
                    if h and set(h)<=set(alpha):head.add(h);variants+=1
            e.clear()
assert count>70000 and all(w in head for w in ('LIGNE','COEUR','BIJOU','AMOUR','ANGE','CHOU')), (count,len(head),[w for w in ('LIGNE','COEUR','BIJOU','AMOUR','ANGE','CHOU') if w not in head])
def lexmatches(ws):
    return {'headwords':sorted(set(ws)&head),'regular_s_plural_candidates':sorted(w for w in ws if w.endswith('S') and w[:-1] in head and w not in head)}
def tails_for(pre,abc):
    n=len(abc)-len(pre); missing=list((need-C.Counter(pre)).elements())
    if len(missing)>n:return set()
    return {''.join(s) for x in I.product(alpha,repeat=n-len(missing)) for s in I.permutations(missing+list(x))}
def prefix_ascending_ok(pre,abc):
    f=dict(zip(abc,pre));b=inv(f)
    for i in range(5):
        for j,(c,m,p) in enumerate(zip(words[i],marks[i],hyp[i])):
            if (i,j)==(1,4) or p not in f:continue
            if f[p]!=c or m and (len(b[c])<m or b[c][m-1]!=p):return False
    return True
out=[]
for d in prior['tails']:
    abc=d['alphabet']
    tails=tails_for(prefix,abc)
    cond=[t for t in sorted(tails) if crib_constraints(dict(zip(abc,prefix+t)),inv(dict(zip(abc,prefix+t))),'arbitrary',True)]
    assert len(tails)==d['material_tail_count'] and len(cond)==d['counts']['arbitrary_leave_V_unlabelled']
    new=[]
    for p in prior['new_predictions']:
        i=abc.index(p)
        for c in alpha:
            if c==prefix[i]:continue
            pre=prefix[:i]+c+prefix[i+1:]
            if not prefix_ascending_ok(pre,abc):continue
            tt=tails_for(pre,abc)
            survivors=[]
            for t in sorted(tt):
                f=dict(zip(abc,pre+t))
                if crib_constraints(f,inv(f),'ascending',True):survivors.append(t)
            if survivors:new.append({'changed_plain_letter':p,'old_cipher':prefix[i],'new_cipher':c,'prefix':pre,'tail_count':len(survivors),'headword_tails':lexmatches(survivors),'examples':survivors[:8]})
    out.append({'alphabet':abc,'material_tail_lexicon':lexmatches(tails),'conditional_tail_lexicon':lexmatches(cond),
                'conditional_word_lexicon':{w:lexmatches(ws) for w,ws in d['conditional_arbitrary_candidates'].items()},
                'single_change_prefix_ascending_survivors':new})
print('ANBIE_LEX_JSON='+json.dumps({'lexicon_url':URL,'lexicon_sha256':SHA,'entry_count':count,'normalized_headword_count':len(head),'retained_variants':variants,'results':out,'new_chou_tail':natural_tail(alpha.replace('W',''),'CHOU'),'rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'limits':'Headword intersections only; not exhaustive for inflections, names, initials or abbreviations. No independent newspaper witness; no new confirmed key.'},ensure_ascii=False,sort_keys=True))
