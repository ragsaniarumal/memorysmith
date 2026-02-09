from __future__ import annotations
import re

TOKEN_RE=re.compile(r"[A-Za-z0-9']+")
MONTHS={"january","february","march","april","may","june","july","august","september","october","november","december"}
STATE_WORDS={
    "like","likes","love","loves","prefer","prefers","want","wants","plan","planning",
    "work","works","study","studies","moved","move","started","stopped","married",
    "single","family","friend","friends","job","career","birthday","kids","children",
}
EVENT_WORDS={"went","visited","attended","joined","met","bought","read","painted","camping","trip","race","conference","meeting","workshop"}

def tokens(text):
    return [x.lower() for x in TOKEN_RE.findall(text)]

def importance_score(text):
    t=tokens(text); s=set(t)
    score=1.0
    if {"i","my","we","our"} & s: score+=0.6
    if STATE_WORDS & s: score+=0.7
    if EVENT_WORDS & s: score+=0.6
    if MONTHS & s or any(x.isdigit() for x in t): score+=0.5
    if len(t)>=12: score+=0.15
    return score

def jaccard_novelty(text, retained_texts):
    a=set(tokens(text))
    if not a or not retained_texts: return 1.0
    best=0.0
    for other in retained_texts:
        b=set(tokens(other))
        union=len(a|b)
        sim=(len(a&b)/union) if union else 0.0
        best=max(best,sim)
    return 1.0-best
