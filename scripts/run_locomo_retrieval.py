#!/usr/bin/env python
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
from memorysmith.locomo import load_locomo
from memorysmith.evaluation import evaluate_sample,summarize

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--data",required=True);p.add_argument("--output-dir",required=True)
    p.add_argument("--budgets",nargs="+",type=int,default=[25,50,100]);p.add_argument("--k",type=int,default=5)
    a=p.parse_args()
    dataset=load_locomo(a.data)
    frames=[evaluate_sample(s,a.budgets,a.k) for s in dataset]
    results=pd.concat(frames,ignore_index=True)
    summary=summarize(results,a.k)
    out=Path(a.output_dir);out.mkdir(parents=True,exist_ok=True)
    results.to_csv(out/"qa_results.csv",index=False);summary.to_csv(out/"summary.csv",index=False)
    print(summary.to_string(index=False))
if __name__=="__main__":main()
