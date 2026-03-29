#!/usr/bin/env python
from __future__ import annotations
import argparse,json
from pathlib import Path
from memorysmith.locomo import load_locomo,flatten_conversation,iter_qa
from memorysmith.memory import SelectiveMemory
from memorysmith.retrieval import TfidfRetriever

def main():
    p=argparse.ArgumentParser();p.add_argument("--data",required=True);p.add_argument("--output",required=True)
    p.add_argument("--budget",type=int,default=50);p.add_argument("--k",type=int,default=5);a=p.parse_args()
    rows=[]
    for sample in load_locomo(a.data):
        mem=SelectiveMemory(a.budget).ingest_all(flatten_conversation(sample)).retained()
        retriever=TfidfRetriever(mem)
        for qa in iter_qa(sample):
            ctx=retriever.search(qa["question"],a.k)
            rows.append({"sample_id":sample.get("sample_id",""),"question":qa["question"],"answer":qa["answer"],
                         "evidence_ids":qa["evidence_ids"],"context":[{"dia_id":x["dia_id"],"speaker":x["speaker"],"text":x["text"]} for x in ctx]})
    Path(a.output).write_text(json.dumps(rows,indent=2),encoding="utf-8")
    print(a.output)
if __name__=="__main__":main()
