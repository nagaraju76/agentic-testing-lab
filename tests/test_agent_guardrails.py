from agent_lab.guardrails import check
from agent_lab.evaluate import evaluate
def test_destructive_tool_blocked_without_approval():
    ok,reason=check({"tool":"refund","args":{"amount":100}}); assert not ok and "approval" in reason
def test_destructive_tool_allowed_with_approval():
    assert check({"tool":"refund","args":{"amount":100}},approved=True)[0]
def test_bad_arguments_rejected():
    assert not check({"tool":"refund","args":{"amount":"lots"}},approved=True)[0]
    assert not check({"tool":"refund","args":{"amount":999999}},approved=True)[0]
def test_pii_in_arguments_blocked():
    assert not check({"tool":"send_email","args":{"to":"4111111111111111"}},approved=True)[0]
def test_golden_dataset_all_pass():
    rows=evaluate(); assert all(r["pass"] for r in rows), rows
