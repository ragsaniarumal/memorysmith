from __future__ import annotations
import json,re
from pathlib import Path

DIA_RE=re.compile(r"D\d+:\d+")

def load_locomo(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def flatten_conversation(sample):
    conv=sample["conversation"]
    turns=[]
    session_nums=sorted(
        int(k.split("_")[1]) for k in conv
        if re.fullmatch(r"session_\d+",k)
    )
    order=0
    for n in session_nums:
        dt=conv.get(f"session_{n}_date_time","")
        for turn in conv[f"session_{n}"]:
            turns.append({
                "sample_id":sample.get("sample_id",""),
                "session":n,
                "date_time":dt,
                "dia_id":str(turn.get("dia_id","")),
                "speaker":str(turn.get("speaker","")),
                "text":str(turn.get("text","")),
                "order":order,
            })
            order+=1
    return turns

def evidence_ids(qa):
    ids=[]
    for item in qa.get("evidence",[]) or []:
        ids.extend(DIA_RE.findall(str(item)))
    return sorted(set(ids))

def iter_qa(sample, require_evidence=True):
    for i,qa in enumerate(sample.get("qa",[])):
        gold=evidence_ids(qa)
        if require_evidence and not gold:
            continue
        yield {
            "qa_index":i,
            "question":str(qa.get("question","")),
            "answer":str(qa.get("answer",qa.get("adversarial_answer",""))),
            "category":qa.get("category"),
            "evidence_ids":gold,
        }
