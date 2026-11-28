"""Acquire public 1861 Landais and material images, never use OCR as evidence."""
import base64, hashlib, json, pathlib, re, subprocess, tempfile, urllib.request
URL='https://www.kardecpedia.com/obras-de-kardec/filosofia-e-historia/petit-dictionnaire-des-dictionnaires-francais/download/154'
pages=[102,184,400,532,565,575]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(*a):return subprocess.check_output(a)
with tempfile.TemporaryDirectory() as td:
    d=pathlib.Path(td);pdf=d/'landais1861.pdf'
    with urllib.request.urlopen(URL,timeout=60) as response:
        print('HTTP',response.status,response.headers.get('Content-Type'),response.geturl(),flush=True)
        pdf.write_bytes(response.read())
    print('ACQUISITION',pdf.stat().st_size,repr(pdf.read_bytes()[:16]),sha(pdf),flush=True)
    assert pdf.read_bytes()[:4]==b'%PDF', 'Public download did not return a PDF; stop'
    info=run('pdfinfo',str(pdf)).decode()
    print('PDFINFO',info,flush=True)
    raw=run('pdftotext','-layout',str(pdf),'-').decode('utf-8','replace')
    split=raw.split('\f')
    # OCR only locates likely printed page; actual images decide.
    loc={}
    for p in pages:
        matches=[]
        for i,s in enumerate(split):
            if i< p-3 or i>p+60:continue
            head=' '.join(s.splitlines()[:8])
            if re.search(r'(?<!\d)'+str(p)+r'(?!\d)',head):
                matches.append((i+1,head[:160]))
        loc[p]=matches
    print('LOCATOR_JSON='+json.dumps(loc,ensure_ascii=False),flush=True)
    offsets={}
    for p,ls in loc.items():
        for i,_ in ls:offsets[i-p]=offsets.get(i-p,0)+1
    # In absence of searchable header, count from final page only as a locator.
    assert offsets, 'No page headers in embedded text; require visual locator instead'
    offset=max(offsets,key=offsets.get)
    assert offsets[offset]>=3,offsets
    print('SOURCE_JSON='+json.dumps(dict(url=URL,size=pdf.stat().st_size,sha256=sha(pdf),pdf_pages=len(split)-1,offset=offset,locator=loc)),flush=True)
    out={}
    for p in pages:
        n=p+offset;prefix=d/f'page-{p}'
        subprocess.check_call(['pdftoppm','-f',str(n),'-l',str(n),'-scale-to','1050','-gray','-jpeg','-jpegopt','quality=82','-singlefile',str(pdf),str(prefix)])
        img=prefix.with_suffix('.jpg')
        b64=base64.b64encode(img.read_bytes()).decode()
        out[p]=dict(pdf_page=n,bytes=img.stat().st_size,sha256=sha(img))
        for i in range(0,len(b64),6000):
            print(f'IMG {p} {i//6000} {b64[i:i+6000]}',flush=True)
    print('IMAGES_JSON='+json.dumps(out),flush=True)
