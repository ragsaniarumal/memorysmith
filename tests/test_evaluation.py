from memorysmith.evaluation import evaluate_sample,summarize

def test_evaluation_generates_three_strategy_families():
    sample={"sample_id":"x","qa":[{"question":"Where is Mira?","answer":"Mumbai","evidence":["D1:2"],"category":4}],
            "conversation":{"speaker_a":"A","speaker_b":"Mira","session_1_date_time":"today",
            "session_1":[{"speaker":"A","dia_id":"D1:1","text":"hello"},{"speaker":"Mira","dia_id":"D1:2","text":"I live in Mumbai now."}]}}
    df=evaluate_sample(sample,budgets=(1,),k=1)
    assert set(df.strategy)=={"full","recency","selective"}
    assert df["memory_coverage"].between(0,1).all()
