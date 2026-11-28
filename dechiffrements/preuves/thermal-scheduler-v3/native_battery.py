"""Native Termux battery adapter for the existing cooperative Scheduler.
PAUSE is never removed. No daemon, no forced process termination.
Timestamps bound acquisition age, not physical telemetry refresh cadence.
"""
import json
import math
import subprocess
import time
from scheduler import Scheduler, finite

class NativeBattery:
    def __init__(self, *, clock=time.monotonic, runner=subprocess.run,
                 timeout=2., poll_interval=.75, max_age=3.):
        if not all(finite(v) and v>0 for v in (timeout,poll_interval,max_age)):
            raise ValueError("invalid sensor limits")
        if timeout>2.5 or max_age>5 or timeout+poll_interval>=max_age:
            raise ValueError("unsafe sensor limits")
        self.clock=clock; self.runner=runner; self.timeout=timeout
        self.poll_interval=poll_interval; self.max_age=max_age
        self.sample=None; self.completed=None; self.forced=True
    def force_next(self):
        self.forced=True
    def __call__(self):
        now=self.clock()
        if (not self.forced and self.sample is not None
                and 0<=now-self.completed<self.poll_interval
                and 0<=now-self.sample["monotonic"]<=self.max_age):
            return dict(self.sample)
        # Clear cache before attempting acquisition: no fallback on failure.
        self.sample=None; self.completed=None; self.forced=True
        started=self.clock()
        result=self.runner(["termux-battery-status"],capture_output=True,
                           timeout=self.timeout,check=True)
        ended=self.clock()
        if not 0<=ended-started<=self.timeout:
            raise ValueError("battery acquisition exceeded age budget")
        if len(result.stdout)>4096:raise ValueError("oversized battery response")
        raw=json.loads(result.stdout)
        if not isinstance(raw,dict) or raw.get("present") is not True:
            raise ValueError("battery unavailable")
        temp=raw.get("temperature")
        if not finite(temp) or not -10<=temp<=80:
            raise ValueError("invalid battery temperature")
        percentage=raw.get("percentage")
        if type(percentage) is not int or not 0<=percentage<=100:
            raise ValueError("invalid battery percentage")
        if percentage<=20:
            raise ValueError("battery reserve reached; no batch authorized")
        self.sample={"temperature":temp,"monotonic":started,"percentage":percentage}
        self.completed=ended;self.forced=False
        return dict(self.sample)

class NativeScheduler(Scheduler):
    """Force actual acquisition at entry and before commit. Guard calls
    may reuse a short-lived sample; the base scheduler enforces deadlines,
    thresholds, PAUSE, locks, freshness and renewed commit timestamp.
    No guarantee between samples or against other non-cooperating processes.
    """
    def __init__(self,root,*,battery=None,clock=time.monotonic,**kwargs):
        age=kwargs.get("max_age",3.)
        self.battery=battery if battery is not None else NativeBattery(clock=clock,max_age=age)
        super().__init__(root,self.battery,clock=clock,**kwargs)
    def run_one(self,job,manifest_sha,initial,worker,*,validate_checkpoint=None):
        self.battery.force_next()
        return super().run_one(job,manifest_sha,initial,worker,validate_checkpoint=validate_checkpoint)

    def renew_sensor(self):
        self.battery.force_next()

if __name__=="__main__":
    # Explicit read only; never launches a scheduler job.
    print(json.dumps(NativeBattery()()))
