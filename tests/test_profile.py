from memorysmith.profile import UpdateAwareProfile

def test_new_fact_supersedes_old_value():
    p=UpdateAwareProfile()
    p.remember("city","Pune","D1")
    p.remember("city","Mumbai","D2")
    assert p.current("city").value=="Mumbai"
    history=p.history("city")
    assert history[0].active is False
    assert history[0].superseded_by=="D2"
