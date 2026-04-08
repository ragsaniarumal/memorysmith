from memorysmith.locomo import flatten_conversation,evidence_ids,iter_qa

def sample():
    return {"sample_id":"x","qa":[{"question":"q","answer":"a","evidence":["D1:2; D3:4"],"category":1}],
            "conversation":{"speaker_a":"A","speaker_b":"B","session_1_date_time":"today",
            "session_1":[{"speaker":"A","dia_id":"D1:1","text":"hi"},{"speaker":"B","dia_id":"D1:2","text":"fact"}]}}
def test_flatten_and_evidence():
    turns=flatten_conversation(sample())
    assert [x["dia_id"] for x in turns]==["D1:1","D1:2"]
    qa=list(iter_qa(sample()))[0]
    assert qa["evidence_ids"]==["D1:2","D3:4"]
