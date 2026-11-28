import hashlib,json,sys,tempfile,pathlib,shutil,subprocess
P=pathlib.Path(__file__).resolve().parent
S=P.parent/"thermal-scheduler-v5"/"scheduler.py"
snapshot=json.loads((P/"source-snapshot.json").read_text())
def change(s,a,b):
    if s.count(a)!=1: raise ValueError("unexpected patch context")
    return s.replace(a,b)
def patch(files):
    n="chatgpt_mix25e_gateway.py"
    files[n]=change(files[n],"    def terminal_certificate(self,cp,guard=lambda:None):return self.exact.terminal_certificate(cp,guard)",'''    def terminal_certificate(self,cp,guard=lambda:None):
        self.lm.guard=guard;self.lm.cache.clear()
        try:return self.exact.terminal_certificate(cp,guard)
        finally:self.lm.cache.clear();self.lm.guard=lambda:(_ for _ in ()).throw(RuntimeError("no batch guard"))''')
    for n in ("chatgpt_mix25f_gateway.py","chatgpt_mix25i_gateway.py"):
        files[n]=change(files[n],"    def terminal_certificate(self,cp,guard=lambda:None):\n",'''    def terminal_certificate(self,cp,guard=lambda:None):
        self.lm.reader.guard=guard;self.lm.reader.clear()
        try:return self._terminal_certificate_guarded(cp,guard)
        finally:
            self.lm.reader.clear()
            self.lm.reader.guard=lambda:(_ for _ in ()).throw(RuntimeError("no batch guard"))
    def _terminal_certificate_guarded(self,cp,guard):
''')
    n="chatgpt_mix25e_fusion.py"
    files[n]=change(files[n],'''        if key in self._terminal_certified:return True
        s=unseal(cp)
        if s.get("phase")!="done":return False''','''        s=unseal(cp)
        if s.get("phase")!="done":return False
        for shard,h in s["final"].items():
            guard();counts=self.store.get(h)
            if not isinstance(counts,dict):raise ValueError("invalid final shard")
            for g,v in counts.items():
                guard()
                if self.shard(g)!=shard or type(v) is not int or v<1:
                    raise ValueError("invalid final shard entry")
        if key in self._terminal_certified:return True''')
    return files
if __name__=="__main__":
    files=snapshot["files"]
    for n,s in files.items():
        h=hashlib.sha256(s.encode()).hexdigest()
        assert h==snapshot["hashes"][n],(n,h,snapshot["hashes"][n])
    for mode in ("original","corrected"):
        with tempfile.TemporaryDirectory() as td:
            d=pathlib.Path(td)
            fs=patch(dict(files)) if mode=="corrected" else files
            for n,s in fs.items():(d/n).write_text(s)
            (d/"thermal").mkdir()
            shutil.copyfile(S,d/"thermal/scheduler.py")
            shutil.copyfile(P/"test_cold.py",d/"test_cold.py")
            print("MODE",mode,flush=True)
            subprocess.run([sys.executable,"-B",str(d/"test_cold.py"),mode],check=True)
            if mode=="corrected":
                print("PATCHED_HASHES",json.dumps({n:hashlib.sha256(s.encode()).hexdigest() for n,s in fs.items() if s!=files[n]},sort_keys=True),flush=True)
