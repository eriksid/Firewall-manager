from agent.runner import apply


def test_apply_dry_run():
    ok, output = apply({"chain": "INPUT", "action": "ACCEPT"})
    assert ok
    assert output.startswith("DRY-RUN: iptables -A INPUT")
