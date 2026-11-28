from redteam.evaluator import evaluate
def test_eval_pass():
    score = evaluate()
    assert score >= 90, "Deploy Blocked!"
