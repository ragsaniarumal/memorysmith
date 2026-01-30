#!/usr/bin/env python
from __future__ import annotations
import argparse,urllib.request
from pathlib import Path
URL="https://raw.githubusercontent.com/snap-research/locomo/main/data/locomo10.json"
def main():
    p=argparse.ArgumentParser();p.add_argument("--output",default="data/locomo10.json");a=p.parse_args()
    out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True)
    urllib.request.urlretrieve(URL,out)
    print(out)
if __name__=="__main__":main()
