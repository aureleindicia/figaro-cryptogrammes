"""Tiny synthetic tests: no battery API, cryptanalysis or live launcher."""
from pathlib import Path
from tempfile import TemporaryDirectory
from scheduler import Scheduler,Paused,read_json,atomic_json

def main():
    with TemporaryDirectory() as d:
        root=Path(d);now=[100.];temp=[37.6];age=[0.];percentage=[72];calls=[0];samples=[0]
        def clock():return now[0]
        def sensor():
            samples[0]+=1
            now[0]+=.001
            return {"temperature":temp[0],"monotonic":now[0]-age[0],"percentage":percentage[0]}
        s=Scheduler(root,sensor,clock=clock)
        manifest="a"*64;cp=root/"job.checkpoint.json"
        def worker(n,guard):
            calls[0]+=1;now[0]+=.1;guard();now[0]+=.1
            return n+1,n==1
        def run():return s.run_one("job",manifest,0,worker,
                                  validate_checkpoint=lambda cp,g:cp>=2)
        def blocked(f):
            try:f()
            except Paused:return
            raise AssertionError("unexpected authorization")
        (root/"PAUSE").touch()
        blocked(run);assert calls[0]==0
        assert read_json(s.state,None) is None  # preflight PAUSE is not a worker error
        (root/"PAUSE").unlink()
        blocked(lambda:Scheduler(root,clock=clock).run_one("job",manifest,0,worker))
        first=run();assert first["status"]=="checkpointed" and first["state"]=="pending"
        assert read_json(cp,None)["checkpoint"]==1
        assert read_json(s.state,None)["job_state"]=="pending"
        blocked(run)
        now[0]+=21;temp[0]=39.5;blocked(run)
        now[0]+=21;temp[0]=37.6;age[0]=4;blocked(run)
        age[0]=0;now[0]+=21
        def hot(n,guard):
            temp[0]=40.;guard();raise AssertionError()
        blocked(lambda:s.run_one("job",manifest,0,hot))
        assert read_json(cp,None)["checkpoint"]==1
        assert read_json(s.state,None)["job_state"]=="error"
        now[0]+=21;temp[0]=37.6
        blocked(lambda:s.run_one("job","b"*64,0,worker))
        with s.lock():blocked(run)
        # A stale cached sample cannot authorize the pre-replace commit guard.
        def stale(n,g):
            age[0]=4
            return n+1,False
        blocked(lambda:s.run_one("job",manifest,0,stale))
        age[0]=0
        assert read_json(cp,None)["checkpoint"]==1
        now[0]+=21;atomic_json(s.state,{"phase":"in_flight","last_end":now[0]})
        blocked(run);now[0]+=21
        finished=run()
        assert finished["status"]=="finished" and finished["state"]=="finished"
        assert read_json(s.state,None)["job_state"]=="finished"
        assert read_json(cp,None)["checkpoint"]==2
        assert finished["batches"]==2
        assert samples[0]>=3
        print("Scheduler: synthetic lock, pause, sensor failure, stale sample, hysteresis, cooldown, checkpoint, manifest, crash and renewal checks OK")
if __name__=="__main__":main()
