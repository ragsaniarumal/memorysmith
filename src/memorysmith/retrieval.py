from __future__ import annotations
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

class TfidfRetriever:
    def __init__(self,items):
        self.items=list(items)
        self.vectorizer=TfidfVectorizer(lowercase=True,ngram_range=(1,2),sublinear_tf=True,stop_words="english")
        docs=[f'{x.get("speaker","")} {x.get("text","")}' for x in self.items]
        self.matrix=self.vectorizer.fit_transform(docs) if docs else None
    def search(self,query,k=5):
        if not self.items:return []
        q=self.vectorizer.transform([query])
        scores=(self.matrix@q.T).toarray().ravel()
        order=np.argsort(-scores,kind="stable")[:min(k,len(scores))]
        return [{**self.items[int(i)],"_score":float(scores[int(i)])} for i in order]
