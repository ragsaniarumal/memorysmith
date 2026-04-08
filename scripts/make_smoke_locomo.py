#!/usr/bin/env python
from __future__ import annotations
import argparse,json
from pathlib import Path

def main():
    p=argparse.ArgumentParser();p.add_argument("--output",required=True);a=p.parse_args()
    sample={
      "sample_id":"smoke_1",
      "qa":[
        {"question":"Where does Mira live now?","answer":"Mumbai","evidence":["D3:2"],"category":4},
        {"question":"What hobby does Mira enjoy?","answer":"Pottery","evidence":["D1:2"],"category":4},
        {"question":"When did Mira start her new job?","answer":"June","evidence":["D2:2"],"category":2},
      ],
      "conversation":{
        "speaker_a":"Mira","speaker_b":"Kabir",
        "session_1_date_time":"1 May 2023",
        "session_1":[
          {"speaker":"Kabir","dia_id":"D1:1","text":"How have you been?"},
          {"speaker":"Mira","dia_id":"D1:2","text":"I still love pottery and go every weekend."},
          {"speaker":"Kabir","dia_id":"D1:3","text":"That sounds relaxing."}],
        "session_2_date_time":"12 June 2023",
        "session_2":[
          {"speaker":"Kabir","dia_id":"D2:1","text":"Anything new with work?"},
          {"speaker":"Mira","dia_id":"D2:2","text":"I started my new design job in June."},
          {"speaker":"Kabir","dia_id":"D2:3","text":"Congratulations."}],
        "session_3_date_time":"20 July 2023",
        "session_3":[
          {"speaker":"Kabir","dia_id":"D3:1","text":"Are you still in Pune?"},
          {"speaker":"Mira","dia_id":"D3:2","text":"No, I moved to Mumbai last week."},
          {"speaker":"Kabir","dia_id":"D3:3","text":"Hope the move went well."}],
      }
    }
    out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps([sample],indent=2),encoding="utf-8");print(out)
if __name__=="__main__":main()
