import pytest
from ai.failure_diagnosis import FailureDiagnoser

def test_known_failure_codes():
    reasons = ["INSUFFICIENT_FUNDS", "NETWORK_TIMEOUT", "BANK_SERVER_DOWN", "AUTHENTICATION_FAILED", "EXPIRED_CARD"]
    for reason in reasons:
        res = FailureDiagnoser.diagnose({"failure_reason": reason})
        assert res["confidence"] >= 0.80
        assert "diagnosis" in res

def test_unknown_failure_code():
    res = FailureDiagnoser.diagnose({"failure_reason": "SOME_RANDOM_ERROR"})
    assert res["confidence"] == 0.60
    assert res["recommended_strategy"] == "MANUAL_REVIEW"