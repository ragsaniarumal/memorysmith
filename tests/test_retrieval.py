from memorysmith.retrieval import TfidfRetriever

def test_tfidf_retrieves_matching_memory():
    items=[
      {"dia_id":"a","speaker":"Mira","text":"I moved to Mumbai last week."},
      {"dia_id":"b","speaker":"Mira","text":"I enjoy pottery classes."},
      {"dia_id":"c","speaker":"Kabir","text":"The weather is nice."}]
    out=TfidfRetriever(items).search("Where did Mira move?",k=1)
    assert out[0]["dia_id"]=="a"
