from __future__ import annotations
import pandas as pd
from .locomo import flatten_conversation,iter_qa
from .memory import RecencyMemory,SelectiveMemory
from .retrieval import TfidfRetriever

def evaluate_sample(sample,budgets=(25,50,100),k=5):
    turns=flatten_conversation(sample)
    all_ids={t["dia_id"] for t in turns}
    rows=[]
    strategies=[("full",None)]
    for b in budgets:
        strategies.extend([("recency",b),("selective",b)])
    for strategy,budget in strategies:
        if strategy=="full":
            mem=turns
        elif strategy=="recency":
            mem=RecencyMemory(budget).ingest_all(turns).retained()
        else:
            mem=SelectiveMemory(budget).ingest_all(turns).retained()
        retained_ids={t["dia_id"] for t in mem}
        retriever=TfidfRetriever(mem)
        for qa in iter_qa(sample,require_evidence=True):
            gold=set(qa["evidence_ids"])
            retrieved={x["dia_id"] for x in retriever.search(qa["question"],k=k)}
            rows.append({
                "sample_id":sample.get("sample_id",""),
                "qa_index":qa["qa_index"],
                "category":qa["category"],
                "strategy":strategy,
                "budget":len(mem) if budget is None else budget,
                "question":qa["question"],
                "gold_evidence_count":len(gold),
                "memory_coverage":len(gold&retained_ids)/len(gold),
                f"evidence_hit@{k}":float(bool(gold&retrieved)),
                f"evidence_recall@{k}":len(gold&retrieved)/len(gold),
            })
    return pd.DataFrame(rows)

def summarize(results,k=5):
    keys=["strategy","budget"]
    return (
        results.groupby(keys)[["memory_coverage",f"evidence_hit@{k}",f"evidence_recall@{k}"]]
        .mean().reset_index()
    )
