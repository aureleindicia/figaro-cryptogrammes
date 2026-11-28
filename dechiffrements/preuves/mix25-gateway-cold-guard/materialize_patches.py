"""Materialize only the four byte-identical synthetic-test corrections.
Source must match snapshot SHA-256; patch must match frozen 46150898606 log.
No Android files or protected catalogues are written.
"""
import hashlib,json,pathlib
from reproduce import snapshot,patch
P=pathlib.Path(__file__).resolve().parent
expected={
 "chatgpt_mix25e_fusion.py":"e6d40672c4bfcc6d82ecf1c14812df9987de556ae46b04bda3a858d590654d9b",
 "chatgpt_mix25e_gateway.py":"a5ddeb811c81a84faa67180cfc5e5fddc8b375b1bb0d0141f73079ac5efe98f8",
 "chatgpt_mix25f_gateway.py":"eda76b8b1855ed4c5e1a942ee043b8f85c434a5ccfb95186bf92e2dbedb82d22",
 "chatgpt_mix25i_gateway.py":"8cbbf1765c25367860eaeed96f9563fd187251de063bad17eaf74295cf55d8e8",
}
files=snapshot["files"]
assert set(files)==set(snapshot["hashes"])
for name,source in files.items():
 assert hashlib.sha256(source.encode()).hexdigest()==snapshot["hashes"][name],name
modified=patch(dict(files))
changed={name for name in modified if modified[name]!=files[name]}
assert changed==set(expected),changed
out=P/"patched-bundle"
out.mkdir(exist_ok=True)
manifest={"source_run":46150898606,"source_commit":"a98527060ab68301db117e6d7b8abf067b5a45ff","scope":"synthetic correction only, not Android production certification","files":{}}
for name in sorted(changed):
 s=modified[name];data=s.encode();digest=hashlib.sha256(data).hexdigest()
 assert digest==expected[name],(name,digest)
 (out/name).write_bytes(data)
 manifest["files"][name]={"source_sha256":snapshot["hashes"][name],"corrected_sha256":digest,"corrected_bytes":len(data)}
(out/"MANIFEST.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n")
print("PATCH_BUNDLE="+json.dumps(manifest,sort_keys=True),flush=True)
