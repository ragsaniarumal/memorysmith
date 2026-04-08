from memorysmith.memory import RecencyMemory,SelectiveMemory

def turns():
    return [{"dia_id":f"D1:{i}","speaker":"A","text":text,"order":i} for i,text in enumerate([
        "okay","nice","I moved to Mumbai last week","cool","I love pottery and painting","bye"
    ],1)]
def test_recency_budget():
    mem=RecencyMemory(2).ingest_all(turns()).retained()
    assert [x["dia_id"] for x in mem]==["D1:5","D1:6"]
def test_selective_respects_budget_and_keeps_salient_items():
    mem=SelectiveMemory(2).ingest_all(turns()).retained()
    assert len(mem)==2
    texts=" ".join(x["text"] for x in mem)
    assert "Mumbai" in texts or "pottery" in texts
