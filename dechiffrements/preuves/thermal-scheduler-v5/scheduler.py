"""Cooperative single-batch scheduler; no live sensor adapter or daemon.
PAUSE blocks all intensive jobs. Only use with validated battery acquisition,
a worker that cooperatively checkpoints, and a verified shared lock filesystem.
A supplied mock sensor is for tests, not evidence of physical safety.
"""
import contextlib
import fcntl
import json
import math
import os
from pathlib import Path
import tempfile
import time

class Paused(RuntimeError):
    pass

def finite(x):
    return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)

def read_json(path, default):
    try:
        return json.loads(path.read_text())
    except FileNotFoundError:
        return default

def atomic_json(path, data, before_replace=None, after_replace=None):
    raw=json.dumps(data,sort_keys=True,allow_nan=False).encode()
    fd,tmp=tempfile.mkstemp(prefix=".checkpoint-",dir=path.parent)
    try:
        with os.fdopen(fd,"wb") as stream:
            stream.write(raw);stream.flush();os.fsync(stream.fileno())
        if before_replace is not None:before_replace()
        os.replace(tmp,path)
        # Shared Android storage support must be verified before live use.
        d=os.open(path.parent,os.O_RDONLY)
        try:os.fsync(d)
        finally:os.close(d)
        if after_replace is not None:after_replace()
    finally:
        if os.path.exists(tmp):os.unlink(tmp)

class Scheduler:
    def __init__(self,root,sensor=None,*,clock=time.monotonic,
                 cooldown=20.,max_age=3.,batch_seconds=2.):
        if not all(finite(v) and v>0 for v in (cooldown,max_age,batch_seconds)):
            raise ValueError("invalid scheduler bounds")
        if cooldown<10 or max_age>5 or batch_seconds>5:
            raise ValueError("unsafe bounds")
        self.root=Path(root);self.sensor=sensor;self.clock=clock
        self.cooldown=cooldown;self.max_age=max_age;self.batch_seconds=batch_seconds
        self.state=self.root/"scheduler-state.json"
    @contextlib.contextmanager
    def lock(self):
        # Shared lock for cooperating jobs; never delete the lock inode.
        with (self.root/"intensive.lock").open("a+b") as f:
            try:fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except OSError as e:raise Paused("lock unavailable or held") from e
            try:yield
            finally:fcntl.flock(f,fcntl.LOCK_UN)
    def renew_sensor(self):
        """Hook for adapters which cache samples."""
        pass

    def run_one(self,job,manifest_sha,initial,worker,*,validate_checkpoint=None):
        """One batch. worker(checkpoint, guard) -> (new_checkpoint, finished).
        Worker must call guard frequently and not publish side effects before
        durable commit. Include RNG state, frontier and exact input/parameter
        fingerprint in checkpoint/manifest. An interrupted batch is replayable.
        No forced preemption: a non-cooperating worker is NOT safe to run here.
        """
        if not job or not all(c.isascii() and (c.isalnum() or c in "-_") for c in job):
            raise ValueError("invalid job ID")
        if len(manifest_sha)!=64 or any(c not in "0123456789abcdef" for c in manifest_sha):
            raise ValueError("invalid manifest hash")
        with self.lock():
            if (self.root/"PAUSE").exists():raise Paused("administrative pause")
            if self.sensor is None:raise Paused("no validated battery adapter")
            cp_path=self.root/(job+".checkpoint.json")
            cp=read_json(cp_path,{"manifest":manifest_sha,"checkpoint":initial,
                                  "finished":False,"batches":0})
            if cp["manifest"]!=manifest_sha:raise Paused("manifest changed; preserve checkpoint")
            if type(cp["finished"]) is not bool or type(cp["batches"]) is not int or cp["batches"]<0:
                raise ValueError("invalid scheduler checkpoint metadata")
            if cp["finished"] and validate_checkpoint is None:
                raise ValueError("terminal checkpoint requires solver validation")
            previous=read_json(self.state,{"phase":"paused","last_end":None})
            def persist(phase,job_state=None):
                data={"phase":phase,"last_end":self.clock()}
                if job_state is not None:data.update(job=job,job_state=job_state)
                atomic_json(self.state,data)
            last=previous["last_end"];now=self.clock()
            # Crash/in-flight state or clock reset: impose a fresh cooldown.
            if previous["phase"]!="paused" or (last is not None and (not finite(last) or now<last)):
                persist("paused","error");raise Paused("interrupted state; new cooldown")
            if last is not None and now-last<self.cooldown:
                raise Paused("cooldown not elapsed")
            deadline=None;last_stamp=None
            def check(start=False,renewed=False):
                nonlocal last_stamp
                if (self.root/"PAUSE").exists():raise Paused("administrative pause")
                now=self.clock()
                if deadline is not None and now>=deadline:raise Paused("batch deadline")
                try:sample=self.sensor()
                except Exception as e:raise Paused("battery acquisition failed") from e
                now=self.clock()
                # PAUSE may have been created while the sensor was blocking.
                if (self.root/"PAUSE").exists():raise Paused("administrative pause during acquisition")
                if not isinstance(sample,dict):raise Paused("missing battery sample")
                temp=sample.get("temperature");stamp=sample.get("monotonic")
                percentage=sample.get("percentage")
                if type(percentage) is not int or not 20<percentage<=100:
                    raise Paused("invalid battery percentage or reserve reached")
                if not finite(temp) or not finite(stamp) or not -10<=temp<=80 or not 0<=now-stamp<=self.max_age:
                    raise Paused("invalid, stale or future battery sample")
                if last_stamp is not None and (stamp<last_stamp or renewed and stamp<=last_stamp):
                    raise Paused("battery sample not renewed")
                if temp>=40 or (start and temp>39):raise Paused("thermal threshold")
                if deadline is not None and now>=deadline:raise Paused("batch deadline")
                last_stamp=stamp
            try:
                check(start=True)
                persist("in_flight","pending")
                deadline=self.clock()+self.batch_seconds
                def guard():check()
                if validate_checkpoint is not None:
                    if validate_checkpoint(cp["checkpoint"],guard)!=cp["finished"]:
                        raise ValueError("checkpoint terminal state mismatch")
                if cp["finished"]:
                    persist("paused","finished")
                    return {"status":"finished","state":"finished","batches":cp["batches"]}
                result,finished=worker(cp["checkpoint"],guard)
                if type(finished) is not bool:raise ValueError("finished must be boolean")
                if validate_checkpoint is not None and validate_checkpoint(result,guard)!=finished:
                    raise ValueError("worker terminal state mismatch")
                # Require a renewed sample before commit. No stale start-only
                # reading can authorize a completed batch.
                def commit_guard():
                    self.renew_sensor()
                    check(renewed=True)
                def final_guard():
                    # The directory entry is now durable.  Renew once more
                    # before reporting the batch complete or starting cooldown.
                    self.renew_sensor()
                    check(renewed=True)
                atomic_json(cp_path,{"manifest":manifest_sha,"checkpoint":result,
                                    "finished":finished,"batches":cp["batches"]+1},
                            before_replace=commit_guard,after_replace=final_guard)
                job_state="finished" if finished else "pending"
                persist("paused",job_state)
                return {"status":"finished" if finished else "checkpointed","state":job_state,"batches":cp["batches"]+1}
            except BaseException:
                persist("paused","error")
                raise
