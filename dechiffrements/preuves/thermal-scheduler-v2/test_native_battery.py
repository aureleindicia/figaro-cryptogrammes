"""Fake sensor tests only. Never accesses the battery API or real PAUSE."""
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import json
from native_battery import NativeBattery,NativeScheduler
from scheduler import Paused,read_json

def main():
    now=[100.];temp=[38.];mode=["ok"];calls=[0];root_holder=[None];percentage=[72]
    def clock():return now[0]
    def runner(args,**kw):
        assert args==["termux-battery-status"] and kw["check"] is True
        calls[0]+=1;now[0]+=.05
        if mode[0]=="fail":raise TimeoutError("synthetic")
        if mode[0]=="slow":now[0]+=3
        if mode[0]=="pause":(root_holder[0]/"PAUSE").touch()
        raw={"present":True,"temperature":temp[0],"percentage":percentage[0]}
        return SimpleNamespace(stdout=b"?" if mode[0]=="bad" else json.dumps(raw).encode())
    b=NativeBattery(clock=clock,runner=runner)
    a=b();assert calls[0]==1 and b()==a and calls[0]==1
    b.force_next();assert b()["monotonic"]>a["monotonic"] and calls[0]==2
    for m in ("fail","bad","slow"):
        mode[0]=m;b.force_next()
        try:b()
        except (ValueError,TimeoutError):pass
        else:raise AssertionError("sensor failure accepted")
        assert b.sample is None
    mode[0]="ok";temp[0]=39.;b.force_next();assert b()["temperature"]==39.
    for level in (20,0,None,True,101):
        percentage[0]=level;b.force_next()
        try:b()
        except ValueError:pass
        else:raise AssertionError("invalid/low battery percentage accepted")
        assert b.sample is None
    percentage[0]=72
    with TemporaryDirectory() as d:
        root=Path(d);root_holder[0]=root
        s=NativeScheduler(root,battery=b,clock=clock)
        manifest="a"*64;cp=root/"job.checkpoint.json";workers=[0]
        def work(n,g):
            workers[0]+=1;now[0]+=.2;g();now[0]+=.1
            return n+1,False
        def run():return s.run_one("job",manifest,0,work)
        def blocked():
            try:run()
            except Paused:return
            raise AssertionError("unexpected authorization")
        (root/"PAUSE").touch();prev=calls[0];blocked()
        assert workers[0]==0 and calls[0]==prev
        (root/"PAUSE").unlink()  # isolated temporary test root only
        temp[0]=39.1;blocked();assert workers[0]==0 and not cp.exists()
        now[0]+=21;temp[0]=38.;mode[0]="pause";blocked()
        assert workers[0]==0 and not cp.exists()
        (root/"PAUSE").unlink()
        now[0]+=21;mode[0]="ok";prev=calls[0]
        assert run()["status"]=="checkpointed" and calls[0]>=prev+3
        assert read_json(cp,None)["checkpoint"]==1
        now[0]+=21;mode[0]="fail";blocked()
        assert read_json(cp,None)["checkpoint"]==1
        now[0]+=21;mode[0]="ok";temp[0]=40.;blocked()
        assert read_json(cp,None)["checkpoint"]==1
        now[0]+=21;temp[0]=38.;percentage[0]=72
        def drops(n,g):
            now[0]+=.2;g();percentage[0]=20
            return n+1,False
        try:s.run_one("job",manifest,0,drops)
        except Paused:pass
        else:raise AssertionError("low battery commit accepted")
        assert read_json(cp,None)["checkpoint"]==1
    print("NativeBattery: cache, forced renewal, failure, freshness, PAUSE race and thresholds OK")
if __name__=="__main__":main()
