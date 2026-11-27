# Reprise thermique légère de MIX25 — ordonnanceur coopératif

L'utilisateur a communiqué une température batterie de 37,6 °C après 41 °C, et indiqué que Codex est momentanément absent. La reprise des opérations légères est autorisée par la consigne précédente (<=39 °C); cette mesure humaine ne constitue pas un capteur renouvelable. Ne pas solliciter Codex pendant son absence, ne pas réassigner ses tâches, et ne pas assimiler son absence à une revue indépendante ou à un arrêt vérifié de ses processus.

## Réalisations

experiments/thermal/scheduler.py : bibliothèque sans CLI, boucle résidente ni adaptateur de capteur réel. Un verrou flock non bloquant limite les traitements qui coopèrent avec ce même verrou à un seul lot. Un marqueur PAUSE interdit tout lot intensif. Chaque lot exige une nouvelle mesure <=39 °C au début, <40 °C aux contrôles, et une mesure renouvelée avant commit; refus des valeurs non finies, périmées, futures ou manquantes. Pause persistante après chaque lot ou incident, délai de refroidissement par défaut 20 s, durée coopérative par défaut 2 s. Les seuils de prudence peuvent rendre l'exécution plus lente; aucune réduction du domaine cryptanalytique. Aucun arrêt forcé de processus existant.

Les checkpoints JSON incluent l'identité du manifeste, un compteur de lots et les données de reprise. Le worker doit enregistrer notamment le curseur/frontière de recherche et l'état du générateur pseudo-aléatoire, ne pas publier de résultats externes avant commit, et appeler guard() à intervalles courts. Écriture par remplacement atomique et fsync; un changement de manifeste bloque la reprise. En cas d'interruption, le dernier checkpoint validé est repris; le lot non validé peut être rejoué. Les paramètres et budgets scientifiques doivent demeurer identiques pour comparer une exécution séquentielle à la version originale.

## Vérification réellement effectuée

Commande : (ulimit -t 1; PYTHONDONTWRITEBYTECODE=1 nice -n 15 timeout 4 python experiments/thermal/test_scheduler.py)

Retour 0 : Scheduler: synthetic lock, pause, sensor failure, stale sample, hysteresis, cooldown, checkpoint, manifest, crash and renewal checks OK.

Les tests utilisent une horloge et des températures simulées, un répertoire temporaire, deux minuscules checkpoints et un travail fictif. Aucun solveur, benchmark de cryptanalyse, capteur Android ou lot intensif n'a été exécuté. Le verrou et les écritures ont été testés dans le répertoire temporaire, pas sur le stockage partagé Android. Pas de nouvelle mesure automatique. Le fichier natif précédemment observé est vide. Aucun résultat scientifique ni décompte modifié.

## Limites et prochaine intégration

Le verrou ne couvre que les processus qui l'utilisent effectivement; aucun contrôle global des autres applications. La limite de durée est coopérative, non une préemption; un worker bloqué dans un calcul ou un appel de capteur peut dépasser la durée. L'adaptateur réel doit être borné, mesurer la batterie (pas le CPU), horodater à l'acquisition et ne pas fabriquer de fraîcheur. Valider le verrou interprocessus sur le stockage partagé, la résistance aux interruptions et la durabilité des écritures avant activation. Vérifier la priorité basse et l'exécution séquentielle; aucune surveillance discontinue ne garantit le plafond physique entre les mesures.

Le marqueur PAUSE reste présent pour les charges intensives. Ne le lever qu'après validation physique du capteur et intégration des checkpoints/contrôles dans les véritables moteurs. Les tâches MIX25-BENCH et MIX25-FAMILIES restent ouvertes; protocole scientifique dans experiments/chatgpt_mix25b_deferred.md. VTA et Valentin toujours exclus du généraliste, archive originale préservée; 295 confirmations de référence. NUM1900-MATIN et KEY15-BOOK restent réservées à Codex. Revue indépendante des candidats toujours en attente.

## Annexes reproductibles

### experiments/thermal/scheduler.py

````python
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

def atomic_json(path, data):
    raw=json.dumps(data,sort_keys=True,allow_nan=False).encode()
    fd,tmp=tempfile.mkstemp(prefix=".checkpoint-",dir=path.parent)
    try:
        with os.fdopen(fd,"wb") as stream:
            stream.write(raw);stream.flush();os.fsync(stream.fileno())
        os.replace(tmp,path)
        # Shared Android storage support must be verified before live use.
        d=os.open(path.parent,os.O_RDONLY)
        try:os.fsync(d)
        finally:os.close(d)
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
    def run_one(self,job,manifest_sha,initial,worker):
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
            if cp["finished"]:return {"status":"finished","batches":cp["batches"]}
            previous=read_json(self.state,{"phase":"paused","last_end":None})
            def persist(phase):
                atomic_json(self.state,{"phase":phase,"last_end":self.clock()})
            last=previous["last_end"];now=self.clock()
            # Crash/in-flight state or clock reset: impose a fresh cooldown.
            if previous["phase"]!="paused" or (last is not None and (not finite(last) or now<last)):
                persist("paused");raise Paused("interrupted state; new cooldown")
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
                if not isinstance(sample,dict):raise Paused("missing battery sample")
                temp=sample.get("temperature");stamp=sample.get("monotonic")
                if not finite(temp) or not finite(stamp) or not -10<=temp<=80 or not 0<=now-stamp<=self.max_age:
                    raise Paused("invalid, stale or future battery sample")
                if last_stamp is not None and (stamp<last_stamp or renewed and stamp<=last_stamp):
                    raise Paused("battery sample not renewed")
                if temp>=40 or (start and temp>39):raise Paused("thermal threshold")
                if deadline is not None and now>=deadline:raise Paused("batch deadline")
                last_stamp=stamp
            try:
                check(start=True)
                persist("in_flight")
                deadline=self.clock()+self.batch_seconds
                def guard():check()
                result,finished=worker(cp["checkpoint"],guard)
                if type(finished) is not bool:raise ValueError("finished must be boolean")
                # Require a renewed sample before commit. No stale start-only
                # reading can authorize a completed batch.
                check(renewed=True)
                atomic_json(cp_path,{"manifest":manifest_sha,"checkpoint":result,
                                    "finished":finished,"batches":cp["batches"]+1})
                persist("paused")
                return {"status":"finished" if finished else "checkpointed","batches":cp["batches"]+1}
            except BaseException:
                persist("paused")
                raise
````

### experiments/thermal/test_scheduler.py

````python
"""Tiny synthetic tests: no battery API, cryptanalysis or live launcher."""
from pathlib import Path
from tempfile import TemporaryDirectory
from scheduler import Scheduler,Paused,read_json,atomic_json

def main():
    with TemporaryDirectory() as d:
        root=Path(d);now=[100.];temp=[37.6];age=[0.];calls=[0]
        def clock():return now[0]
        def sensor():return {"temperature":temp[0],"monotonic":now[0]-age[0]}
        s=Scheduler(root,sensor,clock=clock)
        manifest="a"*64;cp=root/"job.checkpoint.json"
        def worker(n,guard):
            calls[0]+=1;now[0]+=.1;guard();now[0]+=.1
            return n+1,n==1
        def run():return s.run_one("job",manifest,0,worker)
        def blocked(f):
            try:f()
            except Paused:return
            raise AssertionError("unexpected authorization")
        (root/"PAUSE").touch()
        blocked(run);assert calls[0]==0
        (root/"PAUSE").unlink()
        blocked(lambda:Scheduler(root,clock=clock).run_one("job",manifest,0,worker))
        assert run()["status"]=="checkpointed"
        assert read_json(cp,None)["checkpoint"]==1
        blocked(run)
        now[0]+=21;temp[0]=39.5;blocked(run)
        now[0]+=21;temp[0]=37.6;age[0]=4;blocked(run)
        age[0]=0;now[0]+=21
        def hot(n,guard):
            temp[0]=40.;guard();raise AssertionError()
        blocked(lambda:s.run_one("job",manifest,0,hot))
        assert read_json(cp,None)["checkpoint"]==1
        now[0]+=21;temp[0]=37.6
        blocked(lambda:s.run_one("job","b"*64,0,worker))
        with s.lock():blocked(run)
        # A non-renewed sample cannot commit.
        blocked(lambda:s.run_one("job",manifest,0,lambda n,g:(n+1,False)))
        assert read_json(cp,None)["checkpoint"]==1
        now[0]+=21;atomic_json(s.state,{"phase":"in_flight","last_end":now[0]})
        blocked(run);now[0]+=21
        assert run()["status"]=="finished"
        assert read_json(cp,None)["checkpoint"]==2
        assert run()["batches"]==2
        print("Scheduler: synthetic lock, pause, sensor failure, stale sample, hysteresis, cooldown, checkpoint, manifest, crash and renewal checks OK")
if __name__=="__main__":main()
````

### reports/chatgpt-mix25-thermal-reprise.sha256

````text
4ce220b6d94f6e2e8392594a8deeac47d89af884ac3f2366192545cc2f944769  experiments/thermal/scheduler.py
5e4fdb4fe6b96b462682b8c37bf0b0548d9c86cf4491eb874d9e688f749bf94b  experiments/thermal/test_scheduler.py
08115d349dc4ae35788dd3faeb949ca65d71c53c289a930dfd250ce1cf7e4432  reports/chatgpt-mix25-thermal-reprise.md
````

