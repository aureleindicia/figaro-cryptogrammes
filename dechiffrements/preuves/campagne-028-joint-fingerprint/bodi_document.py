"""One targeted documentary retrieval via the published BnF ALTO/IIIF API.
OCR locates the region only. No retries on access restrictions; no image inference."""
import urllib.request,urllib.error,xml.etree.ElementTree as ET,hashlib,json,re,base64
ARK='bpt6k2837802';PAGE=6
ALTO=f'https://gallica.bnf.fr/RequestDigitalElement?O={ARK}&E=ALTO&Deb={PAGE}'
def get(url,limit):
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'FigaroHistoricalResearch/1.0'}),timeout=15) as f:
        data=f.read(limit+1)
        if len(data)>limit:raise ValueError('response exceeds bounded limit')
        return data,dict(content_type=f.headers.get('Content-Type'),url=f.geturl(),size=len(data),sha256=hashlib.sha256(data).hexdigest())
out={'source':ALTO,'target':'BODI 25 September 1896 page 6','status':'not_recovered'}
try:
    raw,meta=get(ALTO,8_000_000);out['alto']=meta
    root=ET.fromstring(raw);lines=[]
    for node in root.iter():
        if node.tag.rsplit('}',1)[-1]!='TextLine':continue
        words=[s.attrib.get('CONTENT','') for s in node.iter() if s.tag.rsplit('}',1)[-1]=='String']
        lines.append((' '.join(words),node.attrib))
    hits=[(i,s) for i,(s,a) in enumerate(lines) if re.search(r'\bbodi\b',s,re.I)]
    out['ocr_hits']=hits
    if len(hits)!=1:
        out['status']='no_unique_locator'
    else:
        i,s=hits[0];attrs=lines[i][1]
        box=[int(float(attrs[x])) for x in ('HPOS','VPOS','WIDTH','HEIGHT')]
        x,y,w,h=box;region=[max(0,x-100),max(0,y-h),w+180,h*4]
        url=f'https://gallica.bnf.fr/iiif/ark:/12148/{ARK}/f{PAGE}/'+','.join(map(str,region))+'/full/0/native.jpg'
        out['region']=region;out['image_url']=url
        jpg,info=get(url,2_000_000);out['image']=info
        if not jpg.startswith(b'\xff\xd8'):raise ValueError('not JPEG')
        if len(jpg)>150000:
            out['status']='image_recovered_too_large_for_log'
        else:
            out['status']='image_recovered_for_review'
            enc=base64.b64encode(jpg).decode()
            for j in range(0,len(enc),2000):print(f'BODI_CROP_{j//2000:04d}='+enc[j:j+2000])
except urllib.error.HTTPError as e:
    out['status']='http_error';out['http_code']=e.code;out['failed_url']=e.url
except Exception as e:
    out['status']='retrieval_failed';out['error']=type(e).__name__+': '+str(e)
print('BODI_JSON='+json.dumps(out,ensure_ascii=False))
