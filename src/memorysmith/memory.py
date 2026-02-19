from __future__ import annotations
from .scoring import importance_score,jaccard_novelty

class RecencyMemory:
    def __init__(self,budget):
        self.budget=int(budget); self.items=[]
    def ingest(self,turn):
        self.items.append(dict(turn))
        if len(self.items)>self.budget:
            self.items=self.items[-self.budget:]
    def ingest_all(self,turns):
        for t in turns:self.ingest(t)
        return self
    def retained(self): return list(self.items)

class SelectiveMemory:
    def __init__(self,budget,importance_weight=.60,novelty_weight=.30,recency_weight=.10):
        self.budget=int(budget); self.iw=importance_weight; self.nw=novelty_weight; self.rw=recency_weight
        self.items=[]; self.seen=0
    def ingest(self,turn):
        self.seen+=1
        existing=[x["text"] for x in self.items]
        novelty=jaccard_novelty(turn["text"],existing)
        importance=importance_score(turn["text"])
        item=dict(turn)
        item["_importance"]=importance
        item["_novelty_at_ingest"]=novelty
        item["_ingest_order"]=self.seen
        self.items.append(item)
        self._trim()
    def _priority(self,item):
        recency=item["_ingest_order"]/max(self.seen,1)
        return self.iw*item["_importance"]+self.nw*item["_novelty_at_ingest"]+self.rw*recency
    def _trim(self):
        if len(self.items)<=self.budget:return
        self.items.sort(key=lambda x:(self._priority(x),x["_ingest_order"]))
        self.items=self.items[-self.budget:]
        self.items.sort(key=lambda x:x["_ingest_order"])
    def ingest_all(self,turns):
        for t in turns:self.ingest(t)
        return self
    def retained(self):
        return [{k:v for k,v in x.items() if not k.startswith("_")} for x in self.items]
