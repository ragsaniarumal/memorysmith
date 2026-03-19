#!/usr/bin/env python
from __future__ import annotations
import argparse,json
from pathlib import Path
from memorysmith.profile import UpdateAwareProfile

def main():
    p=argparse.ArgumentParser();p.add_argument("--output",required=True);a=p.parse_args()
    profile=UpdateAwareProfile()
    updates=[
      ("city","Pune","D1:4"),
      ("favorite_activity","running","D2:7"),
      ("city","Mumbai","D5:3"),
      ("favorite_activity","pottery","D8:2"),
    ]
    for item in updates: profile.remember(*item)
    result={
      "current":{"city":profile.current("city").value,"favorite_activity":profile.current("favorite_activity").value},
      "city_history":[vars(x) for x in profile.history("city")],
      "activity_history":[vars(x) for x in profile.history("favorite_activity")],
      "note":"Controlled state-update demo; not a LoCoMo benchmark result."
    }
    out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2),encoding="utf-8");print(out)
if __name__=="__main__":main()
