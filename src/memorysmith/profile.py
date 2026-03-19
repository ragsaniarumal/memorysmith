from __future__ import annotations
from dataclasses import dataclass

@dataclass
class ProfileFact:
    key:str
    value:str
    source_id:str
    active:bool=True
    superseded_by:str|None=None

class UpdateAwareProfile:
    """Tiny explicit state-memory layer for facts that change over time."""
    def __init__(self):
        self.facts=[]
    def remember(self,key,value,source_id):
        key=key.strip().lower()
        for fact in reversed(self.facts):
            if fact.key==key and fact.active:
                fact.active=False
                fact.superseded_by=source_id
                break
        self.facts.append(ProfileFact(key,value,source_id))
    def current(self,key):
        key=key.strip().lower()
        for fact in reversed(self.facts):
            if fact.key==key and fact.active:return fact
        return None
    def history(self,key):
        key=key.strip().lower()
        return [x for x in self.facts if x.key==key]
