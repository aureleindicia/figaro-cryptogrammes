"""Sparse smoothed conditional model. Fit explicit authorized documents only."""
from collections import Counter
import math
from chatgpt_mix25_scope import canon

class HistoricalLM:
    def __init__(self,rows,scope,excluded_ids=(),alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ",order=4,alpha=8.):
        if not alphabet or len(set(alphabet))!=len(alphabet) or order<1 or alpha<=0:
            raise ValueError("invalid model")
        self.alphabet=alphabet;self.order=order;self.alpha=alpha
        self.count=[Counter() for _ in range(order)]
        self.total=[Counter() for _ in range(order)]
        self.ids=[];seen=set();self.characters=0
        # Reject, rather than silently include, any blocked training input.
        excluded=set(excluded_ids)
        for row in rows:
            if scope.blocked(row) or row.get("image") in excluded:
                raise ValueError("excluded training document")
            if not row.get("image"):raise ValueError("document ID required")
            s="".join(c for c in canon(row["texte_clair"]) if c in alphabet)
            if not s or s in seen:continue
            seen.add(s);self.ids.append(row["image"]);self.characters+=len(s)
            for i in range(len(s)):
                for n in range(1,min(order,i+1)+1):
                    g=s[i-n+1:i+1]
                    self.count[n-1][g]+=1;self.total[n-1][g[:-1]]+=1
        if not self.characters:raise ValueError("empty training set")
    def probability(self,window):
        s="".join(window)[-self.order:]
        if not s or any(c not in self.alphabet for c in s):raise ValueError("bad window")
        p=(self.count[0][s[-1]]+1)/(self.characters+len(self.alphabet))
        for n in range(2,len(s)+1):
            g=s[-n:];p=(self.count[n-1][g]+self.alpha*p)/(self.total[n-1][g[:-1]]+self.alpha)
        return p
    def step(self,window):return math.log(self.probability(window))
