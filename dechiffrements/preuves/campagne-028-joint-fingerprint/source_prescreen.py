"""Evidence-based source prescreen. No lexeme is inferred from volume size."""
from pathlib import Path
import csv,re,json,collections,hashlib
P=Path(__file__).parent;D=P.parent/'campagne-026-affine-historique'
def corpus(names,pair):
    out=[]
    for f in names:
        for r in csv.DictReader((D/f).open(),delimiter='\t'):
            s=r['chiffre']
            if r['image']=='18860719-90':s=s.replace('Le 17 lis 64835, non 64325','')
            if r['image']=='18860717-90':s=s.replace('64325','64835')
            for t in re.findall(r'(?<!\d)\d+,\d+(?!\d)' if pair else r'\b\d{4,5}\b',s):
                c=tuple(map(int,t.split(','))) if pair else divmod(int(t),100)
                out.append((r['image'],c,t))
    return out
sources=json.loads((P/'source-profiles.json').read_text())
latent=json.loads((P/'latent-results-run-46148637079.json').read_text())
def classify(name,rows,source):
    cs={c for _,c,_ in rows};m=collections.defaultdict(lambda:1)
    for p,q in cs:m[p]=max(m[p],q)
    pmax=max(m);rankmax=max(m.values());slots=sum(m[p] for p in range(1,pmax+1))
    out=dict(source=source['name'],physical=source['physical'],features=source['features'],source_url=source['source'],tests={})
    raw=source.get('raw')
    if raw:
        def valid(c):
            v=c[0]*100+c[1]
            return source['raw_min']<=v<=source['raw_max'] and (raw!='base9-5' or '0' not in f'{v:05d}')
        invalid=sorted(c for c in cs if not valid(c))
        out['tests']['printed_identity_after_concatenation']=dict(status='excluded' if invalid else 'range_only',invalid_distinct=len(invalid),first_counterexamples=invalid[:8])
    else:out['tests']['printed_identity_after_concatenation']=dict(status='not_applicable_or_unknown')
    beyond=sorted(c for c in cs if source['printed_pages'] is not None and c[0]>source['printed_pages'])
    rowfail=sorted(c for c in cs if str(c[0]) in source['sample_pages'] and c[1]>sum(source['sample_pages'][str(c[0])]))
    colfail=sorted(c for c in cs if str(c[0]) in source['sample_pages'] and c[1]>max(source['sample_pages'][str(c[0])]))
    out['tests']['direct_page_row']=dict(status='excluded' if beyond or rowfail else 'not_established',beyond_pages=len(beyond),sample_row_failures=rowfail,sample_column_failures=colfail)
    cap=source.get('capacity')
    out['tests']['reblock_capacity']=dict(status='excluded' if cap is not None and slots>cap else 'capacity_only' if cap is not None else 'unknown',minimum_required=slots,source_capacity=cap)
    if source['name']=='Brachet 1851':
        out['tests']['latent_reblock']=dict(status='conditional_feasible_not_identified',orientations=[{'orientation':z['orientation'],'max_anchors':z['maximum_anchors'],'survivors':z['surviving_held_capacity']} for z in latent[name] if z['source_start']==12111])
    # Select pages by exact required ranks, not by similarity in page count.
    if source['printed_pages'] is None:
        eligible=[]
    else:eligible=[(p,q) for p,q in m.items() if p<=source['printed_pages']]
    out['inspection_queue_if_accessible']=sorted(eligible,key=lambda x:(-x[1],x[0]))[:5] if not beyond else []
    out['rank_61_required']=rankmax>=61
    return out
families={'numeric':corpus(['5225-444-transcriptions.tsv','77-90-transcriptions.tsv'],False),'no1':corpus(['livre-1892-1893.tsv'],True)}
assert len(families['numeric'])==316 and len(families['no1'])==574
result={k:[classify(k,v,s) for s in sources] for k,v in families.items()}
result['source_profiles_sha256']=hashlib.sha256((P/'source-profiles.json').read_bytes()).hexdigest()
result['limits']='Unobserved page capacities unknown. No positive source attribution based on range or page count. Metadata-only sources remain unassessed. The inspection queue is a capacity filter, not a lexical score.'
print('PRESCREEN_JSON='+json.dumps(result,ensure_ascii=False))
